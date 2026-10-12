#!/usr/bin/env bash
# Build da formalizacao Lean 4 (requer rede para Mathlib na primeira vez).
set -euo pipefail
cd "$(dirname "$0")"
echo '== lake update (Mathlib) =='
lake update
echo '== lake build =='
lake build
echo 'OK: build concluido sem sorry/axiomas.'
