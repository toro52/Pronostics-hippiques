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
import concurrent.futures
import json
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hippo_council_hybrid as hc  # noqa: E402  (réutilise appels, parsing et garde-fous)

ROLES = ("qwen", "kimi", "deepseek")
NOMS = {
    "qwen": "QWEN (Mathématicien)",
    "kimi": "KIMI (Philosophe)",
    "deepseek": "DEEPSEEK (Expert hippique / Red Team)",
}

REACTION = """## Tour {tour} du débat
Voici les dernières réponses des deux autres membres du conseil :

{autres}

Lis-les et réagis, toujours dans ton rôle. Dis avec quoi tu es d'accord, ce que tu contestes
(avec une raison vérifiable), pose une question précise à un autre membre si besoin, puis
donne ta position révisée. Réponds avec UN SEUL objet JSON :
{{"role": "{role}", "d_accord_avec": ["..."], "desaccords": ["..."],
 "questions_aux_autres": {{"<qwen|kimi|deepseek>": "..."}},
 "position_revisee": "...", "verdict": "..."}}"""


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


DUREE_MAX_S = 900  # urlopen ne borne que chaque lecture : un modèle gratuit peut « répondre » sans fin
ATTENTES_429 = (30, 90)  # les modèles :free sont souvent saturés quelques minutes


def appel_borne(cfg, role, system_prompt, user):
    ex = concurrent.futures.ThreadPoolExecutor(max_workers=1)
    fut = ex.submit(hc.call_role, cfg, role, system_prompt, user)
    try:
        brut = fut.result(timeout=DUREE_MAX_S)
        res = hc.extract_json(brut)
        if res.get("_parse_error"):
            res["_raw"] = brut  # garder tout le texte : extract_json le coupe à 600 caractères
        return res
    except concurrent.futures.TimeoutError:
        raise RuntimeError(f"pas de réponse après {DUREE_MAX_S} s")
    finally:
        ex.shutdown(wait=False)


def appel_avec_reprise(cfg, role, system_prompt, user):
    """Réessaie après une saturation (HTTP 429), puis passe au modèle "secours" du rôle s'il existe.
    Toute autre erreur est rendue telle quelle."""
    secours = cfg["roles"][role].get("secours")
    for attente in ATTENTES_429 + (None,):
        try:
            return appel_borne(cfg, role, system_prompt, user)
        except Exception as e:
            err = str(e)
            if "HTTP 429" not in err:
                return {"_error": err}
            if attente is None:
                break
            print(f"    {role} saturé, nouvel essai dans {attente} s")
            time.sleep(attente)
    if not secours:
        return {"_error": err}
    print(f"    {role} toujours saturé → modèle de secours {secours}")
    cfg2 = {**cfg, "roles": {**cfg["roles"], role: {**cfg["roles"][role], "model": secours}}}
    try:
        res = appel_borne(cfg2, role, system_prompt, user)
    except Exception as e:
        return {"_error": str(e)}
    return {"_modele_secours": secours, **res}


def sauver_partiel(cfg, h_id, historique):
    """Garde les réponses déjà obtenues si le débat est interrompu."""
    d = Path(cfg["paths"]["logs_dir"])
    d.mkdir(parents=True, exist_ok=True)
    (d / f"debat_{h_id}_partiel.json").write_text(
        json.dumps(historique, ensure_ascii=False, indent=2), encoding="utf-8")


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
        sauver_partiel(cfg, h_id, historique)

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
            lignes += [f"### {NOMS[r]} — {cfg['roles'][r]['model']}", "```json",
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
