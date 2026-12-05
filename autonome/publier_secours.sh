#!/bin/bash
# Sur GitHub Actions, dans le dépôt (branche main) : publie la v8 du jour pour l'appli
# SEULEMENT si Claude ne l'a pas déjà publiée (quinte-expert/ia-v7/AAAAMMJJ.json absent de main).
set -e; D=$1; D8=${D//-/}; F=/mnt/project-files/etudes/ia_v7/direct/ia_v7_$D8.json
[ -f "$F" ] || { echo PAS_DE_V8; exit 1; }
git fetch -q --depth 1 origin main && git checkout -q -B main FETCH_HEAD
if [ -f quinte-expert/ia-v7/$D8.json ]; then echo DEJA_PUBLIE_PAR_CLAUDE; exit 0; fi
mkdir -p quinte-expert/ia-v7 && cp "$F" quinte-expert/ia-v7/$D8.json && git add quinte-expert/ia-v7/$D8.json
git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -q -m "IA v8 du $D (secours GitHub, sans Claude)"
for i in 1 2 3 4; do git push -q origin HEAD:main && { echo PUBLIE_SECOURS_OK; exit 0; }; sleep $((i*5)); git pull -q --rebase origin main; done
echo PUBLICATION_ECHEC; exit 1
