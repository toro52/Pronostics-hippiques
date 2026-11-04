#!/bin/bash
# Sauvegarde hebdomadaire vers GitHub (toro52/pronostics-hippiques).
# main : code, page, prédictions (avec historique). Les gros parquets (données brutes) ne sont mis à jour
# que le premier dimanche du mois sur main, pour ne pas gonfler le dépôt.
set -euo pipefail
SRC=/mnt/project-files/hippisme; R=/home/user/pronostics-hippiques
[ -d $R/.git ] || git clone --depth 1 https://github.com/toro52/pronostics-hippiques $R
cd $R && git fetch -q origin main && git reset -q --hard FETCH_HEAD
(cd $SRC && tar --exclude='__pycache__' --exclude='data/raw' --exclude='data/*.parquet' -cf - .) | tar -xf - --no-same-owner
if [ $((10#$(date +%d))) -le 7 ] || [ "${1:-}" = "--donnees" ]; then cp $SRC/data/*.parquet data/; fi
chown -R $(id -u):$(id -g) .
git add -A
if git diff --cached --quiet; then echo "SAUVEGARDE_RIEN"; exit 0; fi
git -c user.name="toro52" -c user.email="toro52@users.noreply.github.com" commit -q -m "Sauvegarde du $(date +%d/%m/%Y)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DEYCqxbRpL8nGvCM9GQoTL"
git push -q origin main && echo SAUVEGARDE_OK
