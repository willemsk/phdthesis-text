#!/usr/bin/env bash
# Build thesis.pdf from scratch: the same chain as run.py, without Python.
# Usage: tools/build.sh            (run from the repository root)
set -euo pipefail
cd "$(dirname "$0")/.."

main=thesis
latex() { pdflatex -shell-escape -interaction=nonstopmode -halt-on-error "$main.tex" >/dev/null \
            || { tail -n 40 "$main.log"; exit 1; }; }

echo "pdflatex (1/3)"; latex
echo "biber";          biber --quiet "$main"
echo "glossary";       makeindex -q "$main.glo" -s "$main.ist" -t "$main.glg" -o "$main.gls"
echo "nomenclature";   makeindex -q "$main.nlo" -s nomencl.ist -o "$main.nls"
echo "pdflatex (2/3)"; latex
echo "pdflatex (3/3)"; latex

if grep -qE "There were undefined (references|citations)|Citation .* undefined|Reference .* undefined" "$main.log"; then
  echo "Undefined references or citations:" >&2
  grep -E "undefined" "$main.log" | sort -u | head -n 20 >&2
  exit 1
fi
echo "Built $main.pdf ($(du -h "$main.pdf" | cut -f1))"
