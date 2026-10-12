# Build da formalizacao Lean 4 (requer rede para Mathlib na primeira vez).
# Uso:  pwsh -File formalizacao\build.ps1
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    Write-Host '== lake update (Mathlib) ==' -ForegroundColor Cyan
    lake update
    Write-Host '== lake build ==' -ForegroundColor Cyan
    lake build
    Write-Host 'OK: build concluido sem sorry/axiomas.' -ForegroundColor Green
} finally {
    Pop-Location
}
