#!/bin/bash
# Côté Claude, au retour après une coupure : recopie dans /mnt/project-files ce que GitHub a produit
# pendant l'absence (relevés PMU, fichiers v8 du jour), SANS jamais écraser un fichier déjà présent,
# puis rattrape l'historique PMU et les temps des 30 derniers jours (jours déjà faits sautés).
set -e; P=/mnt/project-files; T=/tmp/donnees_gh; rm -rf $T
git clone -q --depth 1 --branch donnees https://github.com/toro52/pronostics-hippiques $T
n=0; for f in $T/collecte/cloud/*.json.xz; do c=$P/collecte/cloud/$(basename "$f" .xz); [ -e "$c" ] || { xz -dc "$f" > "$c"; n=$((n+1)); echo "relevés repris : $(basename "$c")"; }; done
for f in $T/sorties/ia_v7/*.json; do c=$P/etudes/ia_v7/direct/$(basename "$f"); [ -e "$c" ] || { cp "$f" "$c"; n=$((n+1)); echo "v8 reprise : $(basename "$c")"; }; done
(cd $P/automatisation && python3 historique_pmu.py $(date -d '30 days ago' +%F) $(date -d yesterday +%F) | tail -3)
echo "RAPATRIE_OK ($n fichiers repris)"
