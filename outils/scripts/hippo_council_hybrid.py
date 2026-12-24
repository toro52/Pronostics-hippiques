#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hippo-Council HYBRID v1 — Orchestrateur Qwen/Kimi/DeepSeek automatique,
Claude en Architecte via le chat (pas d'appel API Anthropic).

Phase 1 : Qwen + Kimi + DeepSeek en parallèle (gratuit via OpenRouter)
          → produit un BUNDLE à coller dans le chat Claude.

Phase 2 : reçoit le CADRAGE CLAUDE (JSON), appelle Analyse (Qwen Coder)
          → génère le code + écrit le log final + la boîte commune.

Usage :
  # Phase 1
  python3 hippo_council_hybrid.py --id H-047 \
      --question "Tester le signal BTR IFCE sur trot 2026"

  # Phase 2 (après retour Claude dans le chat)
  python3 hippo_council_hybrid.py --id H-047 --phase2 \
      --cadrage-claude "$(cat cadrage_h047.json)"

  # Dry-run
  python3 hippo_council_hybrid.py --id H-TEST --question "test" --dry-run
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path


# ============================================================
# 1. HTTP
# ============================================================

def http_post_json(url, headers, payload, timeout=90):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} sur {url} : {body[:400]}")
    except urllib.error.URLError as e:
        raise RuntimeError(f"URL error : {e}")


# ============================================================
# 2. Appel OpenRouter
# ============================================================

DERNIER_MODELE = None


def call_role(cfg, role_name, system_prompt, user_prompt):
    role_cfg = cfg["roles"][role_name]
    if not role_cfg["model"].endswith(":free"):
        # règle de Salut (24/12) : modèles gratuits seulement, jamais de crédit dépensé
        raise RuntimeError(f"Modèle payant refusé : {role_cfg['model']} (seuls les :free sont permis)")
    gw = cfg["gateways"]["openrouter"]
    api_key = os.environ.get(gw["api_key_env"])
    if not api_key:
        raise RuntimeError(
            f"Clé API manquante : export {gw['api_key_env']}=sk-or-v1-..."
        )
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    headers.update(gw.get("extra_headers", {}))
    payload = {
        "model": role_cfg["model"],
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": role_cfg.get("temperature", 0.5),
        "max_tokens": role_cfg.get("max_tokens", 3000),
    }
    print(f"  → {role_name} ({role_cfg['model']})")
    resp = http_post_json(gw["base_url"], headers, payload,
                          timeout=cfg["limits"]["timeout_s"])
    if "choices" not in resp:
        raise RuntimeError(f"Réponse inattendue : {json.dumps(resp)[:400]}")
    global DERNIER_MODELE
    DERNIER_MODELE = resp.get("model", role_cfg["model"])  # modèle réellement servi
    return resp["choices"][0]["message"]["content"]


# ============================================================
# 3. Parsing roles.md (même format que v1)
# ============================================================

def parse_roles_md(path):
    text = Path(path).read_text(encoding="utf-8")
    sections = {}
    current = None
    buf = []
    for line in text.splitlines():
        if line.startswith("## ") and not line.startswith("### "):
            if current:
                sections[current] = "\n".join(buf).strip()
            buf = []
            upper = line.upper()
            if "CONTEXTE" in upper: current = "context"
            elif "CLAUDE" in upper: current = "claude"
            elif "QWEN" in upper: current = "qwen"
            elif "KIMI" in upper: current = "kimi"
            elif "ANALYSE" in upper: current = "analyse"
            elif "RED" in upper or "DEEPSEEK" in upper: current = "deepseek"
            else: current = None
        elif current:
            buf.append(line)
    if current:
        sections[current] = "\n".join(buf).strip()
    return sections


# ============================================================
# 4. Extraction JSON depuis réponse LLM
# ============================================================

def extract_json(text):
    if not text:
        return {"_parse_error": True, "_raw": ""}
    try:
        return json.loads(text.strip())
    except Exception:
        pass
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if m:
        try:
            return json.loads(m.group(1))
        except Exception:
            pass
    m = re.search(r"\{.*\}", text, re.DOTALL)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            pass
    return {"_parse_error": True, "_raw": text[:600]}


# ============================================================
# 5. Garde-fous
# ============================================================

def check_reseuillage(cfg, question):
    q = question.lower()
    for pat in cfg["guardrails"]["reseuillage_patterns"]:
        if re.search(pat, q):
            return pat
    return None


def hash_rules(obj):
    payload = json.dumps(obj, sort_keys=True, ensure_ascii=False)
    return "sha256:" + hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


# ============================================================
# 6. PHASE 1 — Qwen + Kimi + DeepSeek → bundle
# ============================================================

def phase1(cfg, question, h_id, dry_run=False):
    roles = parse_roles_md(cfg["paths"]["roles_md"])
    context = roles["context"]

    pat = check_reseuillage(cfg, question)
    if pat:
        return {
            "id": h_id, "phase": 1,
            "date": datetime.now().isoformat(),
            "statut": "RE-SEUILLAGE_REFUSE",
            "pattern": pat, "question": question,
        }

    user_prompt = (
        f"#H-NNN: {h_id}\n\n"
        f"## Question de l'utilisateur\n{question}\n\n"
        f"## Contexte partagé\n{context}"
    )

    results = {}
    for role_name in ("qwen", "kimi", "deepseek"):
        if dry_run:
            results[role_name] = {"_dry_run": True, "role": role_name}
        else:
            try:
                raw = call_role(cfg, role_name, roles[role_name], user_prompt)
                results[role_name] = extract_json(raw)
            except Exception as e:
                results[role_name] = {"_error": str(e)}
            time.sleep(cfg["limits"]["sleep_between_calls_s"])

    return {
        "id": h_id, "phase": 1,
        "date": datetime.now().isoformat(),
        "statut": "EN_ATTENTE_CLAUDE",
        "question": question,
        "roles": results,
    }


def build_bundle(cfg, phase1_result):
    maxc = cfg["limits"]["bundle_max_chars_per_role"]
    h_id = phase1_result["id"]
    q = phase1_result["question"]
    roles = phase1_result.get("roles", {})

    def fmt(obj):
        s = json.dumps(obj, ensure_ascii=False, indent=2)
        if len(s) > maxc:
            s = s[:maxc] + "\n... [tronqué]"
        return s

    lines = [
        f"=== HIPPO-COUNCIL BUNDLE #{h_id} ===",
        f"DATE: {phase1_result['date']}",
        f"ID: {h_id}",
        f"QUESTION: {q}",
        "",
        "--- QWEN (Mathématicien) ---",
        fmt(roles.get("qwen", {})),
        "",
        "--- KIMI (Stratège) ---",
        fmt(roles.get("kimi", {})),
        "",
        "--- DEEPSEEK (Red Team) ---",
        fmt(roles.get("deepseek", {})),
        "",
        f"=== FIN BUNDLE #{h_id} ===",
        "",
        "Instruction pour Claude (ce chat) :",
        "1. Vérifie que la question ne rouvre pas un angle clos (annexe A).",
        "2. Attrape les bugs de configuration (ex: BF sur signal fermé, "
        "odds inversés, mu_global sur l'année de test, fuites).",
        "3. Produis un bloc JSON CADRAGE_CLAUDE prêt à coller en phase 2, "
        "avec : statut (OK / ANGLE_CLOS / RE-SEUILLAGE_REFUSE / CORRECTION_REQUISE), "
        "reformulation, règle_proposee, corrections, hash_rules.",
    ]
    return "\n".join(lines)


# ============================================================
# 7. PHASE 2 — Analyse + écritures finales
# ============================================================

def phase2(cfg, cadrage_json_str, h_id, dry_run=False):
    roles = parse_roles_md(cfg["paths"]["roles_md"])
    try:
        cadrage = json.loads(cadrage_json_str)
    except Exception as e:
        raise RuntimeError(f"Cadrage Claude invalide (JSON) : {e}")

    statut = cadrage.get("statut", "OK")
    if statut in ("ANGLE_CLOS", "RE-SEUILLAGE_REFUSE"):
        return {
            "id": h_id, "phase": 2,
            "date": datetime.now().isoformat(),
            "statut": statut,
            "cadrage_claude": cadrage,
        }

    user_prompt = (
        f"#H-NNN: {h_id}\n\n"
        f"## Cadrage Claude (validé)\n"
        f"{json.dumps(cadrage, ensure_ascii=False, indent=2)}\n\n"
        f"## Contexte partagé\n{roles['context']}"
    )

    if dry_run:
        analyse_res = {"_dry_run": True, "role": "analyse"}
    else:
        try:
            raw = call_role(cfg, "analyse", roles["analyse"], user_prompt)
            analyse_res = extract_json(raw)
        except Exception as e:
            analyse_res = {"_error": str(e)}

    return {
        "id": h_id, "phase": 2,
        "date": datetime.now().isoformat(),
        "statut": "PRET_POUR_VALIDATION_HUMAINE",
        "cadrage_claude": cadrage,
        "hash_regles": hash_rules(cadrage.get("regle_proposee", {})),
        "analyse": analyse_res,
    }


# ============================================================
# 8. Écritures
# ============================================================

def write_log(cfg, result, h_id, phase):
    logs_dir = Path(cfg["paths"]["logs_dir"])
    logs_dir.mkdir(parents=True, exist_ok=True)
    date_short = datetime.now().strftime("%Y%m%d")
    suffix = "_phase1" if phase == 1 else "_final"
    path = logs_dir / f"{date_short}_{h_id}{suffix}.json"
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def write_bundle_file(cfg, bundle_text, h_id):
    logs_dir = Path(cfg["paths"]["logs_dir"])
    logs_dir.mkdir(parents=True, exist_ok=True)
    path = logs_dir / f"bundle_{h_id}.md"
    path.write_text(bundle_text, encoding="utf-8")
    return path


def write_rapport(cfg, result, h_id, phase):
    rapports_dir = Path(cfg["paths"]["rapports_dir"])
    rapports_dir.mkdir(parents=True, exist_ok=True)
    date_short = datetime.now().strftime("%Y%m%d")
    suffix = "_phase1" if phase == 1 else ""
    path = rapports_dir / f"hippo_council_{date_short}_{h_id}{suffix}.md"

    def esc(x):
        return json.dumps(x, ensure_ascii=False, indent=2)

    content = f"""# Hippo-Council Hybrid — {h_id} ({date_short}, phase {phase})

## Statut
{result.get('statut', '')}

## Question
{result.get('question', '(phase 2 — voir log phase 1)')}

"""
    if phase == 1:
        content += "## Réponses des rôles (phase 1)\n"
        for r in ("qwen", "kimi", "deepseek"):
            content += f"### {r.upper()}\n```json\n{esc(result.get('roles', {}).get(r, {}))}\n```\n\n"
    else:
        content += f"## Cadrage Claude\n```json\n{esc(result.get('cadrage_claude', {}))}\n```\n\n"
        content += f"## Hash des règles\n`{result.get('hash_regles', 'N/A')}`\n\n"
        content += f"## Analyse (code généré, non exécuté)\n```json\n{esc(result.get('analyse', {}))}\n```\n"

    content += "\n---\n*Hippo-Council Hybrid — 0 € via OpenRouter :free + Claude via chat.*\n"
    path.write_text(content, encoding="utf-8")
    return path


def write_boite(cfg, result, h_id):
    boite = Path(cfg["paths"]["boite"])
    if not boite.exists():
        raise RuntimeError(f"Boîte introuvable : {boite}")
    now = datetime.now()
    date_str = now.strftime("%d/%m %H:%M")
    cadrage = result.get("cadrage_claude", {})
    analyse = result.get("analyse", {})

    entry = f"""

{date_str} · hippisme · #{h_id} / Hippo-Council Hybrid : cadrage validé Claude + code Analyse / {result.get('statut')} / Réponse à #A-xxx

Hash des règles : {result.get('hash_regles', 'N/A')}

Cadrage Claude (validé) :
{json.dumps(cadrage, ensure_ascii=False, indent=2)[:2500]}

Analyse (statut) : {analyse.get('statut', 'N/A')}
Code à coder : {analyse.get('fichiers_a_creer', [])}
Hypothèses à écrire dans HYPOTHESES.md : {analyse.get('hypotheses', [])}

Statut global : PRÊT POUR VALIDATION HUMAINE. Aucun backtest lancé.
"""
    with boite.open("a", encoding="utf-8") as f:
        f.write(entry)
    return boite


# ============================================================
# 9. CLI
# ============================================================

def main():
    p = argparse.ArgumentParser(description="Hippo-Council Hybrid v1")
    p.add_argument("--id", required=True, help="Identifiant #H-NNN (sans le #)")
    p.add_argument("--question", help="Question (phase 1 uniquement)")
    p.add_argument("--phase2", action="store_true", help="Exécute la phase 2")
    p.add_argument("--cadrage-claude", help="JSON cadrage Claude (phase 2)")
    p.add_argument("--config", default="outils/scripts/hippo_council_hybrid_config.json")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--validate-boite", action="store_true",
                   help="Écrit dans la boîte commune (phase 2 seulement)")
    args = p.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))

    if args.phase2:
        if not args.cadrage_claude:
            raise SystemExit("--phase2 exige --cadrage-claude <JSON>")
        result = phase2(cfg, args.cadrage_claude, args.id, dry_run=args.dry_run)
        log_path = write_log(cfg, result, args.id, phase=2)
        rapport_path = write_rapport(cfg, result, args.id, phase=2)
        if args.validate_boite and result.get("statut") == "PRET_POUR_VALIDATION_HUMAINE":
            boite_path = write_boite(cfg, result, args.id)
            print(f"Écrit dans la boîte : {boite_path}")
        print(f"Log     : {log_path}")
        print(f"Rapport : {rapport_path}")
        print(f"Statut  : {result.get('statut')}")
        if result.get("hash_regles"):
            print(f"Hash    : {result['hash_regles']}")
        return

    # Phase 1
    if not args.question:
        raise SystemExit("--question requis en phase 1 (ou utiliser --phase2)")
    result = phase1(cfg, args.question, args.id, dry_run=args.dry_run)
    log_path = write_log(cfg, result, args.id, phase=1)
    rapport_path = write_rapport(cfg, result, args.id, phase=1)
    bundle = build_bundle(cfg, result)
    bundle_path = write_bundle_file(cfg, bundle, args.id)

    print()
    print("=" * 72)
    print(bundle)
    print("=" * 72)
    print()
    print(f"Log     : {log_path}")
    print(f"Rapport : {rapport_path}")
    print(f"Bundle  : {bundle_path}")
    print()
    print("→ Copie le BUNDLE ci-dessus dans le chat Claude.")
    print("→ Claude te renverra un bloc JSON CADRAGE_CLAUDE.")
    print(f"→ Puis : python3 hippo_council_hybrid.py --id {args.id} "
          f"--phase2 --cadrage-claude \"$(cat cadrage_{args.id}.json)\" --validate-boite")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrompu.", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"ERREUR : {e}", file=sys.stderr)
        sys.exit(1)
