#!/usr/bin/env bash
# Extract plain text from the full-text PDFs (not distributed: copyright).
# Usage: bash 01_extract_text.sh /path/to/pdfs  ../work/txt
set -euo pipefail
SRC="${1:?folder with PDFs}"; OUT="${2:-../work/txt}"; mkdir -p "$OUT"
find "$SRC" -name "*.pdf" -print0 | xargs -0 -P 8 -I{} sh -c 'f="{}"; b=$(basename "$f" .pdf); timeout 120 pdftotext -q "$f" "'"$OUT"'/$b.txt"'
echo "Extracted $(ls "$OUT" | wc -l) text files to $OUT"
