#!/usr/bin/env bash
# Prepara l'ambiente per costruire i post (da lanciare all'inizio di ogni sessione nuova: il container è temporaneo).
set -e
cd "$(dirname "$0")"
pip install -q sympy numpy pillow 2>&1 | tail -1 || true
[ -d node_modules/katex ] || npm install --silent 2>&1 | tail -1
echo "ambiente pronto: sympy, numpy, pillow, katex"
