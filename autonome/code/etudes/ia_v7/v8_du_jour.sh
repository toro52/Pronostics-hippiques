#!/bin/bash
# IA v8 du jour (21/11/2026) : comme v7_du_jour.sh + Equidia du jour + N2 + temps. Sortie direct/pronos_v8_AAAAMMJJ.json ([v7,v8]) et direct/ia_v7_AAAAMMJJ.json (format appli, valeurs v8).
set -e
D=${1:-$(TZ=Europe/Paris date +%F)}; D8=${D//-/}
O=/mnt/project-files/etudes/ia_v7; T=/tmp/claude-0/k; mkdir -p $T $O/direct
python3 -c "import lightgbm" 2>/dev/null || pip install -q lightgbm >/dev/null 2>&1
python3 -I $O/fetch_jour.py $D $T/jour.jsonl
NEQ=0  # 28/12/2026 (choix de Toro) : plus aucune lecture d'Equidia (robots.txt). Retour : v8_du_jour.sh.avant_2812
node $O/build_live.js $T/jour.jsonl $T/live_ia.jsonl
export EXTRA=$T/jour.jsonl
OUT=$T/live_turf.npz python3 -I $O/sig_elo.py >/dev/null &
OUT=$T/live_mus.npz python3 -I $O/sig_mus.py >/dev/null &
OUT=$T/live_extra.npz python3 -I $O/signaux_extra_v7.py >/dev/null &
wait
OUT=$T/live_tt.npz python3 -I $O/sig_temps_terrain.py >/dev/null 2>&1 &
python3 -I $O/eq_v8.py $T/live_eq.npz >/dev/null &  # archive locale seulement (aucune requête), gardé pour les scripts qui lisent live_eq.npz
python3 -I $O/n2_v8.py $T/live_n2.npz >/dev/null &
wait
python3 -I $O/modele_v8.py score $O/direct/pronos_v8_$D8.json 2>&1 | grep -v Warn
rm -f $O/direct/pronos_v8se_brut_$D8.json; python3 -I $O/pmu_couche.py $D || echo PMU_COUCHE_ERREUR  # 28/12 : couche pronos officiels PMU (sans eux : v8 sans Equidia seule)
python3 - "$O/direct/pronos_v8_$D8.json" "$O/direct/ia_v7_$D8.json" "$D8" "$NEQ" <<'PY'
import json,sys,datetime
S=json.load(open(sys.argv[1]))
out={'date':sys.argv[3],'modele':'v8_20261121','maj':datetime.datetime.now(datetime.timezone.utc).isoformat(),'courses':{k:{n:round(v[1]*1000) for n,v in c.items()} for k,c in S.items()},'equidia':int(sys.argv[4])}  # 27/12 : nb de courses avec avis Equidia (0 = v8 sans Equidia)
json.dump(out,open(sys.argv[2],'w'),separators=(',',':')); print('courses v8 :',len(out['courses']))
PY
echo V8_OK
