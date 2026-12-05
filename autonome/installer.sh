#!/bin/bash
# Sur GitHub Actions : recrée /mnt/project-files (mêmes chemins que dans le cloud Claude, scripts inchangés)
# à partir du code (autonome/code) et des données compressées de la branche « donnees » (dossier $1).
# Usage : bash autonome/installer.sh <dossier donnees> [historique|releves|tout]
set -e; A=$(cd "$(dirname "$0")" && pwd); D=$(cd "$1" && pwd); QUOI=${2:-tout}; P=/mnt/project-files
sudo mkdir -p $P && sudo chown "$(id -u):$(id -g)" $P
cp -r "$A/code/." $P/
mkdir -p $P/historique $P/historique_hf $P/collecte/equidia $P/collecte/temps $P/collecte/cloud $P/etudes/ia_v7/direct
if [ "$QUOI" != releves ]; then
  for f in "$D"/historique/*.jsonl.xz; do xz -dc -T0 "$f" > $P/historique/$(basename "$f" .xz); done
  cp "$D"/historique/*.done $P/historique/
fi
if [ "$QUOI" = tout ]; then
  for f in "$D"/historique_hf/*.jsonl.xz; do xz -dc -T0 "$f" > $P/historique_hf/$(basename "$f" .xz); done
  for f in "$D"/collecte/equidia/*.tar.xz; do tar -xJf "$f" -C $P/collecte/equidia; done
  for f in "$D"/collecte/temps/*.tar.xz; do tar -xJf "$f" -C $P/collecte/temps; done
fi
for f in "$D"/collecte/cloud/*.json.xz; do [ -e "$f" ] && xz -dc "$f" > $P/collecte/cloud/$(basename "$f" .xz); done
echo INSTALLE_OK
