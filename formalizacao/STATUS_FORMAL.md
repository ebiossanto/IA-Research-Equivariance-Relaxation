# Status da Formalização em Lean 4 — `CostEquivariance`

**Data deste registro:** 2026-10-12
**Toolchain alvo:** `leanprover/lean4:v4.19.0` (ver `lean-toolchain`)
**Dependência:** Mathlib4 (`lakefile.toml`)

---

## 1. O que está formalizado (arquivos)

| Arquivo | Conteúdo formal | Teorema central |
|---|---|---|
| `CostEquivariance/Core.lean` | Fibras invariantes por translação = cosets de subgrupo; equivariância global ⇒ invariância; teorema de classificação em grupo aditivo abstrato; hipercubo como `Fin n → ZMod 2`. | `exact_classification`, `fibre_eq_coset` |
| `CostEquivariance/Plateau.lean` | Patamar da grade finita: defeito `< 1/N` implica zero; ponte abstrata para equivariância exata e ganho zero. | `mismatch_eq_zero_of_ratio_lt_unit`, `hypercube_zero_gain_below_grid` |
| `CostEquivariance/Isoperimetry.lean` | Objetos do cubo booleano, fronteira de arestas e o enunciado exato da desigualdade de Harper como proposição nomeada. | `HarperEdgeIsoperimetric` (hipótese), `toggle_involution` |
| `CostEquivariance/Tradeoff.lean` | Transferência algébrica de um limite de fronteira para limite de defeito total e máximo; limite do gap dos extremos; esquema de monotonicidade. | `boundary_lower_bound_to_total_defect`, `directional_tradeoff_lower_bound` |

## 2. Propriedades de qualidade (verificadas estaticamente)

- **Sem `sorry`, sem `admit`, sem axiomas adicionados.** A dependência do
  teorema de Harper aparece como **hipótese explícita** (`edgeIso`,
  `HarperEdgeIsoperimetric`), nunca como axioma global — a dependência é
  auditável.
- A cadeia lógica do patamar inicial está completa:
  `defeito < 1/N ⇒ contagem de falhas = 0 ⇒ todas as direções exatas ⇒ equivariância exata ⇒ ganho = 0`.

## 3. Limitações conhecidas (honestidade científica)

1. **Verificação de kernel NÃO executada neste terminal.** `lake build` foi
   tentado e excedeu o tempo limite (download da toolchain/Mathlib). Ver
   `BUILD_ATTEMPT.log`. Os arquivos estão *preparados* para validação, mas
   **não devem ser anunciados como verificados pelo kernel** até que
   `lake build` rode em ambiente com Lean 4.19 + Mathlib.
2. **Marcos ainda não formalizado:** demonstrrar, em coordenadas, que os `n`
   toggles rotulados geram todas as translações de `(Fin n → ZMod 2)`.
   `Core.lean` empacota a classificação sob a hipótese `GloballyEquivariant`;
   o manuscrito prova que a exatidão por toggles rotulados implica essa
   hipótese no hipercubo binário.
3. **Harper não é reprovado aqui.** `Isoperimetry.lean` apenas declara a
   proposição; a demonstração geral fica como trabalho futuro (compressões,
   segmentos iniciais, cálculo da fronteira mínima).

## 4. Como construir (quando houver rede/toolchain)

```bash
cd formalizacao
lake update      # busca Mathlib4
lake build       # compila e verificaa pelo kernel
```

Ou, no Windows PowerShell: `.\build.ps1`.

> Qualquer erro de build deve ser tratado como questão de engenharia e corrigido
> no fonte — **nunca** silenciado com `sorry`.
