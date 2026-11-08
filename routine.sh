#!/bin/bash
# Exécution quotidienne : mise à jour de l'historique, pronostic quinté du jour, page HTML.
# Usage : bash routine.sh [AAAA-MM-JJ]   → écrit /mnt/project-files/hippisme/page/quinte.html
set -euo pipefail
JOUR=${1:-$(TZ=Europe/Paris date +%F)}
VEILLE=$(date -d "$JOUR -1 day" +%F)
SRC=/mnt/project-files/hippisme
RUN=/home/user/run_hippisme
python3 -c "import lightgbm, pyarrow, sklearn, scipy" 2>/dev/null || pip install -q lightgbm pyarrow scikit-learn scipy pandas requests
mkdir -p $RUN/data/predictions $RUN/data/predictions_jour
cp $SRC/*.py $SRC/page_style.css $RUN/
cp -u $SRC/data/partants.parquet $SRC/data/rapports.parquet $SRC/data/masses.parquet $RUN/data/
cp -u $SRC/data/outsider_lgb.txt $SRC/data/outsider_cols.json $RUN/data/ 2>/dev/null || true
cp -n $SRC/data/predictions/*.json $RUN/data/predictions/ 2>/dev/null || true
cp -n $SRC/data/predictions_jour/*.json $RUN/data/predictions_jour/ 2>/dev/null || true
cd $RUN
python3 mise_a_jour.py --jusqu_a $VEILLE
timeout 900 python3 collect_commentaires.py --jours 5 >/dev/null 2>&1 || true
python3 pronostic_jour.py --date $JOUR
python3 page_jour.py $SRC/page/quinte.html
cp data/partants.parquet data/rapports.parquet data/masses.parquet $SRC/data/
cp data/predictions_jour/*.json $SRC/data/predictions_jour/
python3 -c "import json;d=json.load(open('data/pronostic_du_jour.json'));q=[c for c in d['courses'] if c['quinte']];print('DEPART_MS', q[0]['heure'] if q else 'aucun')"
echo ROUTINE_OK
