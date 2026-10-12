# Índice de Certificados Computacionais

Cada log abaixo foi gerado por execução real neste workspace e traz, no cabeçalho,
**data, máquina, versão do Python e SO**. São evidência reprodutível — não provas
formais, mas verificação exata dos casos pequenos.

| # | Arquivo | O que verifica | Resultado |
|---|---|---|---|
| 01 | `01_repo_verify_equivariance.log` | Fórmulas exatas dos extremos; separação $R$; igualdade iff $k=2^{n-1}$ (repo base) | **ALL PASS** ($n=3..12$) |
| 02 | `02_pytest_n4_n5.log` | Refinamentos ($n=4,5$), Harper exaustivo até $Q_4$, limites, patamar da grade | **13 passed** |
| 03 | `03_structural_reduction.log` | Busca adversarial em $Q_4$ (colagens + estocástico) | 44 candidatos; **sem contraexemplo convincente** |
| 04 | `04_pareto_n2_n3.log` | Fronteira de Pareto (erro $\times$ defeito direcional), $n=2,3$ | reproduz `tradeoff_small_pre-existente.txt` |

Artefato auxiliar: `../src/structural_reduction/results/candidates_reproduced.json`
(candidatos da busca 03; o caminho de saída foi corrigido de `/mnt/data/...` para local).

## Reproduzir tudo de uma vez

```bash
# Python 3.10+, somente biblioteca padrão (pytest para o item 02)
bash run_all.sh        # Linux/macOS
# ou, no Windows:
pwsh run_all.ps1
```

## Notas honestas de ambiente

- **Item 03** é *evidência exploratória*, não prova. A variante CP-SAT
  (`../src/structural_reduction/src/cpsat_template.py`) exige `ortools`, que
  **não** está instalado aqui; por isso a busca executada é a estocástica pura.
- **Item 02** depende de `pytest` (presente). Os demais usam apenas a stdlib.
- O **build do Lean 4** (formalização) é separado — ver `../../formalizacao/`.
