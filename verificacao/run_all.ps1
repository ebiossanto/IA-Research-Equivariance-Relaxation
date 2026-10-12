# Reproduz TODOS os certificados computacionais em verificacao\certificados\.
# Python 3.10+ (pytest para o item 02). Somente biblioteca padrao nos demais.
$ErrorActionPreference = 'Continue'
$root = $PSScriptRoot                       # ...\verificacao
$absCert = (Resolve-Path (Join-Path $root 'certificados')).Path
$TS = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
$PY = (python --version 2>&1)
function Hdr($t){ @("#== CERTIFICADO ==","# Titulo: $t","# Data: $TS","# Python: $PY","#===","") -join "`n" }

Write-Host '[1/4] verify_equivariance.py (repo base)'
Set-Content -LiteralPath (Join-Path $absCert '01_repo_verify_equivariance.log') -Value (Hdr 'verify_equivariance.py (repositorio IA-Research-Cost-of-Equivariance)')
Push-Location (Join-Path $root '..\repositorios\IA-Research-Cost-of-Equivariance')
python verify_equivariance.py *>&1 | Add-Content -LiteralPath (Join-Path $absCert '01_repo_verify_equivariance.log')
Pop-Location

Write-Host '[2/4] Pareto n=2,3'
Set-Content -LiteralPath (Join-Path $absCert '04_pareto_n2_n3.log') -Value (Hdr 'Fronteira de Pareto n=2,3')
python (Join-Path $root 'src\explore_tradeoff.py') *>&1 | Add-Content -LiteralPath (Join-Path $absCert '04_pareto_n2_n3.log')

Write-Host '[3/4] pytest n=4/5'
Set-Content -LiteralPath (Join-Path $absCert '02_pytest_n4_n5.log') -Value (Hdr 'Suite pytest cost_equivariance_tests (n=4,5)')
Push-Location (Join-Path $root 'src\cost_equivariance_tests')
python -m pytest -q *>&1 | Add-Content -LiteralPath (Join-Path $absCert '02_pytest_n4_n5.log')
Pop-Location

Write-Host '[4/4] busca estrutural Q4 (pode levar alguns minutos)'
Set-Content -LiteralPath (Join-Path $absCert '03_structural_reduction.log') -Value (Hdr 'Busca adversarial de reducao estrutural em Q4 (evidencia, nao prova)')
Push-Location (Join-Path $root 'src\structural_reduction\src')
python run_experiments.py *>&1 | Add-Content -LiteralPath (Join-Path $absCert '03_structural_reduction.log')
Pop-Location

Write-Host 'Pronto. Certificados em verificacao\certificados\.'
Get-Content -LiteralPath (Join-Path $absCert '02_pytest_n4_n5.log') | Select-Object -Last 1
Select-String -LiteralPath (Join-Path $absCert '01_repo_verify_equivariance.log') -Pattern 'ALL PASS' | ForEach-Object { $_.Line }
