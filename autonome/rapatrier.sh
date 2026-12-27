#!/bin/bash
# Côté Claude, au retour après une coupure : recopie dans /mnt/project-files ce que GitHub a produit
# pendant l'absence (relevés PMU, v8 du matin), puis compte ces jours dans les tests à blanc qui n'ont
# besoin que de la v8 et des relevés (scripts de suivi officiels, règles figées inchangées).
# Usage : bash autonome/rapatrier.sh            (jours terminés seulement : aujourd'hui exclu)
set -e; shopt -s nullglob; P=/mnt/project-files; T=/tmp/donnees_gh; rm -rf $T
git clone -q --depth 1 --branch donnees https://github.com/toro52/pronostics-hippiques $T
AUJ=$(TZ=Europe/Paris date +%Y%m%d); JOURS=""; COMPTES=""
ajoute() { case " $JOURS " in *" $1 "*) ;; *) JOURS="$JOURS $1";; esac; }
# Claude reste maître : on ne recopie que ce qui manque, et on ne recompte que ces jours-là.
# shortcut: un fichier de relevés Claude partiel (coupure en pleine journée) est gardé tel quel ; le fusionner si ça arrive souvent.
for f in $T/sorties/ia_v7/*.json; do c=$P/etudes/ia_v7/direct/$(basename "$f")
  if [ ! -e "$c" ]; then cp "$f" "$c"; echo "v8 reprise : $(basename "$c")"; j=$(basename "$f" .json); ajoute ${j: -8}; fi; done
for f in $T/collecte/cloud/*.json.xz; do j=$(basename "$f" .json.xz); c=$P/collecte/cloud/$j.json
  if [ ! -e "$c" ]; then xz -dc "$f" > "$c"; echo "relevés repris : $j"; ajoute $j; fi; done
# 27/12 : avis Equidia collectés par GitHub (jours absents ici) ; avant, ils restaient sur la branche donnees
for a in $T/collecte/equidia/2*.tar.xz; do for f in $(tar -tJf "$a" | grep '\.jsonl$'); do
  [ -e $P/collecte/equidia/$f ] || { tar -xJf "$a" -C $P/collecte/equidia "$f" "$f.done" 2>/dev/null || tar -xJf "$a" -C $P/collecte/equidia "$f"; echo "Equidia repris : $f"; }; done; done
(cd $P/automatisation && python3 historique_pmu.py $(date -d '30 days ago' +%F) $(date -d yesterday +%F) | tail -2)
for j in $JOURS; do
  [ "$j" -lt "$AUJ" ] && [ -e $P/etudes/ia_v7/direct/pronos_v8_$j.json ] && [ -e $P/collecte/cloud/$j.json ] || continue
  d=${j:0:4}-${j:4:2}-${j:6:2}; COMPTES="$COMPTES $d"
  python3 -I $P/etudes/equipe_2711/retro/argent_tot/suivi_argent_tot.py $d >/dev/null 2>&1 || echo "argent tôt $d : erreur"
  python3 -I $P/etudes/ia_externes_0512/suivi_faute.py $d >/dev/null 2>&1 || echo "faute des favoris $d : rien (avant début ou erreur)"
  python3 -I $P/etudes/retro_outsiders/suivi_cache.py $d >/dev/null 2>&1 || echo "💎 $d : erreur"
  python3 -I $P/etudes/retro_outsiders/suivi_surcote.py $d >/dev/null 2>&1 || echo "sans sur-cotés $d : erreur"
done
echo "RAPATRIE_OK jours comptés :$COMPTES"
