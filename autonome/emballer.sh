#!/bin/bash
# Compresse les données de /mnt/project-files vers le dossier de la branche « donnees » ($1).
# Ne réécrit un fichier que si son contenu a changé (le commit reste petit).
# Usage : bash autonome/emballer.sh <dossier donnees> <quoi...>   quoi = historique historique_hf equidia temps cloud:AAAAMMJJ sorties:AAAAMMJJ
#         mois limités avec MOIS="202612 202611" (défaut : tous)
set -e; D=$(cd "$1" && pwd); shift; P=/mnt/project-files
mois_de() { if [ -n "$MOIS" ]; then echo $MOIS; else ls "$1" | grep -oE '^2[0-9]{5}' | sort -u; fi; }
xz_si_change() { # source cible.xz
  local s=$1 c=$2; mkdir -p "$(dirname "$c")"
  if [ -f "$c" ] && cmp -s <(xz -dc "$c") "$s"; then return; fi
  xz -c -6 -T0 "$s" > "$c.tmp" && mv "$c.tmp" "$c"; }
tar_mois() { (cd "$1" && ls | grep -E "^$2" | sort | tar -cf - --no-recursion --sort=name --mtime='2026-01-01 00:00Z' --owner=0 --group=0 --numeric-owner --mode='u=rw,go=r' -T -); }
tar_si_change() { # dossier mois cible.tar.xz
  local s=$1 m=$2 c=$3; mkdir -p "$(dirname "$c")"
  if [ -f "$c" ] && cmp -s <(xz -dc "$c") <(tar_mois "$s" "$m"); then return; fi
  tar_mois "$s" "$m" | xz -6 -T0 > "$c.tmp" && mv "$c.tmp" "$c"; }
for q in "$@"; do case $q in
  historique) for m in $(mois_de $P/historique); do [ -f $P/historique/$m.jsonl ] && xz_si_change $P/historique/$m.jsonl "$D/historique/$m.jsonl.xz"; [ -f $P/historique/$m.done ] && cp $P/historique/$m.done "$D/historique/"; done ;;
  historique_hf) for f in $P/historique_hf/20{16,17,18,19,20,21,22,23}??.jsonl; do xz_si_change "$f" "$D/historique_hf/$(basename "$f").xz"; done ;;
  equidia) for m in $(mois_de $P/collecte/equidia); do tar_si_change $P/collecte/equidia $m "$D/collecte/equidia/$m.tar.xz"; done ;;
  temps) for m in $(mois_de $P/collecte/temps); do tar_si_change $P/collecte/temps $m "$D/collecte/temps/$m.tar.xz"; done ;;
  cloud:*) j=${q#cloud:}; [ -f $P/collecte/cloud/$j.json ] && xz_si_change $P/collecte/cloud/$j.json "$D/collecte/cloud/$j.json.xz"
           # 25/12 (accord Salut) : journal horodaté avant départ du test « Placé désaccord » (traçabilité seule, règle figée inchangée)
           # journal_pd doit être dans le sparse-checkout, sinon « git add -A » de pousser_donnees.sh échoue et AUCUN relevé n'est poussé (bug du 25/12)
           V8=$P/etudes/ia_v7/direct/pronos_v8_$j.json
           if [ ! -s $V8 ]; then { git -C "$D" fetch -q --depth 1 origin donnees && git -C "$D" show FETCH_HEAD:sorties/ia_v7/pronos_v8_$j.json > $V8; } 2>/dev/null || rm -f $V8; fi
           if [ -s $V8 ] && git -C "$D" sparse-checkout add journal_pd >/dev/null 2>&1; then mkdir -p "$D/journal_pd"; python3 $P/etudes/desaccord_h023/journal/journal_pd.py $V8 "$D/journal_pd/$j.jsonl" $j >&2 || echo JOURNAL_PD_ERREUR >&2; fi ;;
  sorties:*) j=${q#sorties:}; mkdir -p "$D/sorties/ia_v7"; for f in $P/etudes/ia_v7/direct/*_$j.json; do [ -f "$f" ] && cp "$f" "$D/sorties/ia_v7/"; done ;;
esac; done
echo EMBALLE_OK
