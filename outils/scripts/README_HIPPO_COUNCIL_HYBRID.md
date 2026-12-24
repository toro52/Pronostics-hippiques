# Hippo-Council Hybrid v1 — Mode 0 €

Claude (Architecte) reste dans le chat. Qwen/Kimi/DeepSeek/Analyse sont
automatisés via OpenRouter :free. Coût total : 0 €.

Toutes les commandes se lancent depuis la racine du dépôt.

## Workflow en 6 étapes

### 1. Setup (une fois)
```bash
export OPENROUTER_API_KEY=sk-or-v1-...
# (clé gratuite sur https://openrouter.ai/keys)
```

Le fichier `outils/scripts/hippo_council_roles.md` doit exister, avec des
sections `## CONTEXTE`, `## QWEN`, `## KIMI`, `## RED TEAM` (ou `## DEEPSEEK`)
et `## ANALYSE`.

### 2. Dry-run (sans appel API)
```bash
python3 outils/scripts/hippo_council_hybrid.py --id H-TEST --question "test" --dry-run
```

### 3. Phase 1 : Qwen + Kimi + DeepSeek → bundle
```bash
python3 outils/scripts/hippo_council_hybrid.py --id H-047 \
  --question "Tester le signal BTR IFCE sur trot 2026"
```
Le bundle s'affiche entre `=== HIPPO-COUNCIL BUNDLE #H-047 ===` et
`=== FIN BUNDLE #H-047 ===`, et est écrit dans
`direct/hippo_council_logs/bundle_H-047.md`.

### 4. Coller le bundle dans le chat Claude
Claude renvoie un bloc JSON CADRAGE_CLAUDE.

### 5. Copier le JSON dans un fichier
```bash
cat > cadrage_H-047.json <<'EOF'
{ ... le JSON du cadrage ... }
EOF
```

### 6. Phase 2 : Analyse + boîte commune
```bash
python3 outils/scripts/hippo_council_hybrid.py \
  --id H-047 --phase2 \
  --cadrage-claude "$(cat cadrage_H-047.json)" \
  --validate-boite
```

## Garde-fou
Une question de re-seuillage (ex. « change le seuil de 3 à 2,5 ») est
refusée avec le statut `RE-SEUILLAGE_REFUSE`, sans aucun appel API.

## Sorties
- Logs : `direct/hippo_council_logs/`
- Rapports : `rapports/`
- Boîte commune (phase 2 avec `--validate-boite`) : `echanges/boite-hippisme.md`

## Mode débat (sans copier-coller)

Les trois IA se répondent entre elles : au tour 1 chacune répond seule, puis à
chaque tour suivant elle lit les réponses des deux autres et réagit.
```bash
python3 outils/scripts/hippo_council_debat.py --id H-047 \
  --question "Tester le signal BTR IFCE sur trot 2026" --tours 2
```
Tout l'échange est dans `direct/hippo_council_logs/debat_H-047.md`. Le bundle
(`bundle_H-047.md`) garde exactement le même format. Coût : 3 requêtes par tour
(2 tours = 6 requêtes ; le quota gratuit OpenRouter est de 50 requêtes par jour).

Qui joue quel rôle : la section `QWEN` de `hippo_council_roles.md` est le
mathématicien, `KIMI` le philosophe, `RED TEAM` l'expert hippique et contradicteur.
Le modèle appelé pour chacun se change dans `hippo_council_hybrid_config.json`
(champ `model`), sans toucher au reste.

Pour que Claude lise le débat sans copier-coller :
- soit le débat tourne directement dans le projet Claude (clé OpenRouter enregistrée
  dans les réglages du projet) ;
- soit tu le lances sur ton Mac, puis tu pousses le résultat :
  `git add direct/hippo_council_logs && git commit -m "Débat H-047" && git push`,
  et tu dis à Claude « lis le débat H-047 ». Claude écrit `cadrage_H-047.json` dans
  le même dossier ; après `git pull`, tu lances la phase 2.

## Dans le projet Claude « Analyse » (depuis le 24/12/2026)

- Claude lance le débat lui-même dans le cloud : la clé OpenRouter y est déjà branchée
  (le réseau du projet l'ajoute), il suffit de `OPENROUTER_API_KEY=sk-or-v1-proxy`.
  Salut n'a aucune clé à coller nulle part.
- **Modèles gratuits seulement** (règle de Salut, 24/12) : tout modèle sans `:free` est refusé
  avant l'appel.
- Chaque rôle a un modèle principal et une liste `secours` d'autres familles (Nvidia, Google,
  Z-ai, Prime Intellect). Le modèle réellement servi est écrit à chaque réponse (`_modele`) :
  les noms qwen/kimi/deepseek du code ne sont que des noms de rôles.
- Saturation fréquente des `:free` : deux nouveaux essais par modèle (20 s, 60 s), puis secours.
