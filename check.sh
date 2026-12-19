#!/bin/sh
set -eu
cd -- "$(dirname -- "$0")"
LEAN="${LEAN:-lean}"
"$LEAN" --version
"$LEAN" -t 0 -DwarningAsError=true OptimalDesign.lean
python3 check_exact.py
if [ "${1:-}" = "--pdf" ]; then
  : "${SOURCE_DATE_EPOCH:=1797638400}"
  export SOURCE_DATE_EPOCH
  cd paper
  if command -v tectonic >/dev/null 2>&1; then
    tectonic paper.tex
  else
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
  fi
fi
