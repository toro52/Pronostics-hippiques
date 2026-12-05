#!/bin/bash
# Côté Claude : recopie dans autonome/code/ la version actuelle des scripts de /mnt/project-files (liste : fichiers.txt).
# À relancer (puis commit) chaque fois qu'un de ces scripts ou modèles change.
set -e; A=$(cd "$(dirname "$0")" && pwd); P=/mnt/project-files
grep -v '^#' "$A/fichiers.txt" | while read -r f; do [ -n "$f" ] || continue; mkdir -p "$A/code/$(dirname "$f")"; cp "$P/$f" "$A/code/$f"; done
echo CODE_A_JOUR
