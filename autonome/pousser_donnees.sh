#!/bin/bash
# Commit + push du dossier de la branche « donnees » ($1), message $2. Réessaie 4 fois.
set -e; cd "$1"; git add -A
git diff --cached --quiet && { echo RIEN_A_POUSSER; exit 0; }
git config user.name "github-actions[bot]"; git config user.email "41898282+github-actions[bot]@users.noreply.github.com"   # aussi pour pull --rebase
git commit -q -m "$2"
for i in 1 2 3 4; do git push -q origin HEAD:donnees && { echo DONNEES_OK; exit 0; }; sleep $((i*5)); git pull -q --rebase origin donnees; done
echo DONNEES_ECHEC; exit 1
