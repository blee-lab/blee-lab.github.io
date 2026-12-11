#!/bin/bash
# Rebuild the research figures from the TikZ sources in this folder.
# Requires XeLaTeX (TeX Live or MiKTeX) and the Fira Sans font (free: https://github.com/mozilla/Fira),
# plus poppler-utils (pdftocairo, pdftoppm) for the SVG/PNG exports.
#   SVG  -> used on the web pages (sharp at any zoom)
#   PNG  -> 250 dpi raster for uploading elsewhere (Google Sites, slides)
#   PDF  -> vector original for papers and posters
set -e
cd "$(dirname "$0")"
OUT=${1:-../figures}
mkdir -p "$OUT"
for f in fig-*.tex; do
  b=${f%.tex}
  xelatex -interaction=nonstopmode -halt-on-error "$f" > /dev/null
  pdftocairo -svg "$b.pdf" "$OUT/$b.svg"
  pdftoppm -png -r 250 -singlefile "$b.pdf" "$OUT/$b"
  echo "built $b"
done
rm -f fig-*.aux fig-*.log
