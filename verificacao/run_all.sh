#!/usr/bin/env bash
# Reproduz TODOS os certificados computacionais em verificacao/certificados/.
# Python 3.10+ (pytest para o item 02). Somente biblioteca padrao nos demais.
set -euo pipefail
cd "$(dirname "$0")"
CERT="certificados"
TS="$(date '+%Y-%m-%d %H:%M:%S')"
PY="$(python --version 2>&1)"
hdr(){ printf '#== CERTIFICADO ==\n# Titulo: %s\n# Data: %s\n# Python: %s\n#===\n\n' "$1" "$TS" "$PY"; }

echo "[1/4] verify_equivariance.py (repo base)"
{ hdr "verify_equivariance.py (repositorio IA-Research-Cost-of-Equivariance)";
  ( cd ../repositorios/IA-Research-Cost-of-Equivariance && python verify_equivariance.py ); } > "$CERT/01_repo_verify_equivariance.log" 2>&1

echo "[2/4] Pareto n=2,3 (explore_tradeoff.py)"
{ hdr "Fronteira de Pareto n=2,3"; python src/explore_tradeoff.py; } > "$CERT/04_pareto_n2_n3.log" 2>&1

echo "[3/4] pytest n=4/5"
{ hdr "Suite pytest cost_equivariance_tests (n=4,5)";
  ( cd src/cost_equivariance_tests && python -m pytest -q ); } > "$CERT/02_pytest_n4_n5.log" 2>&1

echo "[4/4] busca estrutural Q4 (pode levar alguns minutos)"
{ hdr "Busca adversarial de reducao estrutural em Q4 (evidencia, nao prova)";
  ( cd src/structural_reduction/src && python run_experiments.py ); } > "$CERT/03_structural_reduction.log" 2>&1

echo "Pronto. Certificados em $CERT/."
echo "Resumo:"; tail -n1 "$CERT/02_pytest_n4_n5.log"; grep -h -E 'ALL PASS|Overall' "$CERT/01_repo_verify_equivariance.log" | tail -n1
