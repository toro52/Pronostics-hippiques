#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hippo-Council DÉBAT — Qwen, Kimi et DeepSeek échangent entre eux, sans copier-coller.

Tour 1      : chacun répond seul à la question (comme la phase 1 du script hybrid).
Tours 2..N  : chacun lit les dernières réponses des deux autres et réagit.

Sorties (dans paths.logs_dir de la config) :
  debat_<ID>.md    échange complet, lisible, que Claude lit pour faire le cadrage
  debat_<ID>.json  même contenu en JSON
  bundle_<ID>.md   bundle au format inchangé (=== HIPPO-COUNCIL BUNDLE #... ===)

La phase 2 ne change pas : hippo_council_hybrid.py --phase2 --cadrage-claude ...

Usage :
  python3 outils/scripts/hippo_council_debat.py --id H-047 --question "..." [--tours 2] [--dry-run]
"""

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hippo_council_hybrid as hc  # noqa: E402  (réutilise appels, parsing et garde-fous)

ROLES = ("qwen", "kimi", "deepseek")
# Les clés qwen/kimi/deepseek ne sont que des noms de rôles : le vrai modèle est noté à chaque réponse.
NOMS = {
    "qwen": "Mathématicien",
    "kimi": "Philosophe",
    "deepseek": "Expert hippique / Red Team",
}

REACTION = """## Tour {tour} du débat
Voici les dernières réponses des deux autres membres du conseil :

{autres}

Lis-les et réagis, toujours dans ton rôle. Dis avec quoi tu es d'accord, ce que tu contestes
(avec une raison vérifiable), puis donne ta proposition révisée : ta meilleure réponse concrète
à la question, améliorée par ce que les autres ont apporté. Ne juge pas la question, réponds-y. Réponds avec UN SEUL objet JSON :
{{"role": "{role}", "d_accord_avec": ["..."], "desaccords": ["..."],
 "questions_aux_autres": {{"<qwen|kimi|deepseek>": "..."}},
 "proposition_revisee": "...", "idee_retenue_des_autres": "..."}}"""


def prompt_tour(h_id, question, context, tour, role, precedent):
    base = (
        f"#H-NNN: {h_id}\n\n"
        f"## Question de l'utilisateur\n{question}\n\n"
        f"## Contexte partagé\n{context}"
    )
    if tour == 1:
        return base
    autres = "\n\n".join(
        f"### {NOMS[o]}\n{json.dumps(precedent[o], ensure_ascii=False, indent=2)}"
        for o in ROLES if o != role
    )
    mienne = json.dumps(precedent[role], ensure_ascii=False, indent=2)
    return (
        f"{base}\n\n## Ta réponse au tour précédent\n{mienne}\n\n"
        + REACTION.format(tour=tour, autres=autres, role=role)
    )


ATTENTES_429 = (20, 60)  # les :free sont souvent saturés : deux nouveaux essais par modèle


def appel_avec_reprise(cfg, role, system_prompt, user):
    """Essaie le modèle du rôle puis ses secours (liste, autres familles si possible).
    Chaque modèle saturé (429) ou introuvable (404) est réessayé puis abandonné.
    Le modèle réellement servi est noté dans la réponse (_modele)."""
    sec = cfg["roles"][role].get("secours") or []
    modeles = [cfg["roles"][role]["model"]] + ([sec] if isinstance(sec, str) else list(sec))
    err = ""
    for m in modeles:
        cfg2 = {**cfg, "roles": {**cfg["roles"], role: {**cfg["roles"][role], "model": m}}}
        for attente in ATTENTES_429 + (None,):
            try:
                res = hc.extract_json(hc.call_role(cfg2, role, system_prompt, user))
                return {"_modele": hc.DERNIER_MODELE or m, **res}
            except Exception as e:
                err = str(e)
                if '"code": 404' in err or "HTTP 404" in err:
                    break  # modèle retiré : secours suivant tout de suite
                if "429" not in err or attente is None:
                    break
                print(f"    {role} ({m}) saturé, nouvel essai dans {attente} s")
                time.sleep(attente)
        print(f"    {role} : {m} indisponible, secours suivant")
    return {"_error": err, "_modeles_essayes": modeles}


def debat(cfg, question, h_id, tours=2, dry_run=False):
    roles_md = hc.parse_roles_md(cfg["paths"]["roles_md"])
    base = {"id": h_id, "phase": 1, "date": datetime.now().isoformat(), "question": question}

    pat = hc.check_reseuillage(cfg, question)
    if pat:
        return {**base, "statut": "RE-SEUILLAGE_REFUSE", "pattern": pat, "tours": []}

    historique = []
    for tour in range(1, tours + 1):
        precedent = historique[-1] if historique else None
        res = {}
        for role in ROLES:
            if dry_run:
                res[role] = {"_dry_run": True, "role": role, "tour": tour}
                continue
            user = prompt_tour(h_id, question, roles_md["context"], tour, role, precedent)
            res[role] = appel_avec_reprise(cfg, role, roles_md[role], user)
            time.sleep(cfg["limits"]["sleep_between_calls_s"])
        historique.append(res)

    return {
        **base,
        "statut": "EN_ATTENTE_CLAUDE",
        "tours": historique,
        # pour build_bundle : chaque rôle avec toutes ses prises de parole
        "roles": {r: {f"tour_{i}": t[r] for i, t in enumerate(historique, 1)} for r in ROLES},
    }


def ecrire_debat(cfg, res):
    logs_dir = Path(cfg["paths"]["logs_dir"])
    logs_dir.mkdir(parents=True, exist_ok=True)
    h_id = res["id"]
    lignes = [
        f"# Débat Hippo-Council #{h_id}",
        "",
        f"- Date : {res['date']}",
        f"- Question : {res['question']}",
        f"- Statut : {res['statut']}",
        "",
    ]
    for i, tour in enumerate(res["tours"], 1):
        lignes += [f"## Tour {i} — " + ("réponses seules" if i == 1 else "réactions"), ""]
        for r in ROLES:
            lignes += [f"### {NOMS[r]} — {tour[r].get('_modele', 'aucune réponse')}", "```json",
                       json.dumps(tour[r], ensure_ascii=False, indent=2), "```", ""]
    lignes += [
        "## Pour Claude (le cerveau)",
        "Lis tout l'échange, vérifie qu'aucun angle clos n'est rouvert, attrape les fuites et les",
        "erreurs de configuration, puis écris le CADRAGE_CLAUDE (JSON : statut, reformulation,",
        f"regle_proposee, corrections, hash_rules) dans cadrage_{h_id}.json, à côté de ce fichier.",
        "",
    ]
    md = logs_dir / f"debat_{h_id}.md"
    md.write_text("\n".join(lignes), encoding="utf-8")
    js = logs_dir / f"debat_{h_id}.json"
    js.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return md, js


def main():
    p = argparse.ArgumentParser(description="Hippo-Council : débat automatique Qwen/Kimi/DeepSeek")
    p.add_argument("--id", required=True, help="Identifiant #H-NNN (sans le #)")
    p.add_argument("--question", required=True)
    p.add_argument("--tours", type=int, default=2, help="Nombre de tours (1 = sans réaction)")
    p.add_argument("--config", default="outils/scripts/hippo_council_hybrid_config.json")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    if args.tours < 1:
        raise SystemExit("--tours doit valoir au moins 1")

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    res = debat(cfg, args.question, args.id, tours=args.tours, dry_run=args.dry_run)
    md, js = ecrire_debat(cfg, res)
    bundle_path = hc.write_bundle_file(cfg, hc.build_bundle(cfg, res), args.id)

    print(f"Statut  : {res['statut']}" + (f"  (motif : {res['pattern']})" if res.get("pattern") else ""))
    print(f"Débat   : {md}")
    print(f"JSON    : {js}")
    print(f"Bundle  : {bundle_path}")
    if res["statut"] == "EN_ATTENTE_CLAUDE":
        print(f"→ Claude lit {md} et écrit cadrage_{args.id}.json, puis phase 2 :")
        print(f"  python3 outils/scripts/hippo_council_hybrid.py --id {args.id} --phase2 "
              f"--cadrage-claude \"$(cat {Path(cfg['paths']['logs_dir']) / ('cadrage_' + args.id + '.json')})\" --validate-boite")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrompu.", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"ERREUR : {e}", file=sys.stderr)
        sys.exit(1)
