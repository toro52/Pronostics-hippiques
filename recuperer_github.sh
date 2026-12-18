#!/bin/bash
# Raccorde le projet Claude (hippisme) au code « Ajustement Claude » poussé sur GitHub.
# À lancer une fois depuis la session du projet : bash recuperer_github.sh
set -euo pipefail
SRC=/mnt/project-files/hippisme; BR=claude/awesome-sagan-0c7ol3; T=$(mktemp -d)
git clone -q --depth 1 --branch $BR https://github.com/toro52/Pronostics-hippiques $T
[ -f $SRC/page_jour.py.avant_claude ] || cp $SRC/page_jour.py $SRC/page_jour.py.avant_claude
cp $T/ajustement_claude.py $T/ANALYSE_CLAUDE.md $T/recuperer_github.sh $SRC/
# page_jour.py : on applique seulement le bloc Claude, pour garder les retouches faites dans le projet
if grep -q bloc_claude $SRC/page_jour.py; then echo "page_jour.py déjà raccordé";
else patch -s $SRC/page_jour.py < $T/page_jour_claude.patch || { cp $SRC/page_jour.py.avant_claude $SRC/page_jour.py; echo "RECUP_ECHEC patch page_jour.py"; exit 1; }; fi
mkdir -p $SRC/data/ajustements
rm -rf $T
cd $SRC && python3 ajustement_claude.py test && echo RECUP_OK
