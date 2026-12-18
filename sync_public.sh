#!/bin/bash
# Recopie le CODE de l'outil (pas les données, ni les paris réels, ni l'ancien projet) vers le dépôt public
# toro52/Pronostic-auto, qui fait tourner la page sans Claude (https://toro52.github.io/Pronostic-auto/).
# Lancé à la fin de routine.sh (et utilisable à la main : bash sync_public.sh). Ne pousse que si un fichier a changé.
# Ne casse jamais la routine : toute erreur est ignorée par l'appelant.
set -euo pipefail
SRC=/mnt/project-files/hippisme
R=/home/user/pronostic-auto-sync
URL=https://github.com/toro52/Pronostic-auto
if [ -d $R/.git ]; then git -C $R fetch -q --depth 1 origin main && git -C $R reset -q --hard FETCH_HEAD
else rm -rf $R; git clone -q --depth 1 $URL $R; fi
cd $SRC
for f in *.py page_style.css routine.sh ANALYSE_CLAUDE.md; do
  case $f in page_jour_dates_wip.py|sel_quinte.py|spe_quinte.py) continue;; esac
  cp "$f" "$R/$f"
done
cp data/outsider_lgb.txt data/outsider_cols.json "$R/data/" 2>/dev/null || true
cd $R
git add -A
if git diff --cached --quiet; then echo SYNC_RIEN; exit 0; fi
git -c user.name="toro52" -c user.email="toro52@users.noreply.github.com" commit -q -m "Synchronisation du code depuis le projet ($(TZ=Europe/Paris date '+%d/%m/%Y %H:%M'))"
git -c push.negotiate=true push -q origin HEAD:main && echo SYNC_OK
