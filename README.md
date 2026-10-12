# Dissipação da Informação — Compressões do Hipercubo e o Custo de Relaxar a Equivariância

Workspace de pesquisa de **Euzébio Soares** (pesquisador independente, Brasil).
Atualizado em **Outubro de 2026**.

> Versão em linguagem simples para qualquer leitor: **[`RESUMO_SIMPLES.md`](RESUMO_SIMPLES.md)**.

---

## O que é este workspace

Um programa de pesquisa sobre **compressão de espaços de estados exponenciais**
(o hipercubo binário $\mathbb F_2^n$) e sobre **quanto de estrutura e dinâmica
sobrevive** quando comprimimos o sistema para caber num controlador com $k$
estados. O fio condutor é medir o **custo da equivariância** (exigir que o
controlador acompanhe o sistema com perfeição) e, sobretudo, o que acontece
quando a **relaxamos** de forma limitada e direcional.

## As três camadas (e por que não há redundância)

| Camada | Onde | Papel |
|---|---|---|
| **1. Dimensão Estrutural** | `teoria/` | Intuição/base de *capacidade* ($\log$ de estados). Reduz-se a limites elementares; **não** é a contribuição principal. |
| **2. Equivariância exata** | `repositorios/IA-Research-Cost-of-Equivariance` | Resultados **exatos** e publicados: $E_{\mathrm{free}}$, $E_{\mathrm{equiv}}$, separação $R$. **Base herdada; não é reprovada aqui.** |
| **3. Relaxamento (novo)** | `artigo/` + `verificacao/` + `formalizacao/` | A contribuição atual: defeitos direcionais, fronteira $\mathfrak D_n(k,\varepsilon)$, limites universais, família de refinamentos, limite isoperimétrico, resultado negativo. **Cita a camada 2, não a repete.** |

> O artigo novo (`artigo/`) **constrói sobre** o repositório (camada 2) e o cita
> para tudo que é exato. Nada é reprovado: evita-se redundância e mantém-se
> rastreabilidade.

## Mapa de pastas

```
README.md ..................... este índice
RESUMO_SIMPLES.md ............. resumo em linguagem simples (padrão do projeto)
artigo/ ....................... paper.md, paper.tex, paper.pdf (contribuição nova, PT)
verificacao/ .................. código + certificados computacionais (reproduzíveis)
  certificados/ ............... logs com data/máquina/versão (ALL PASS / passed)
  src/ ....................... verify do repo, Pareto n=2/3, testes n=4/5, busca Q4
  run_all.ps1 / run_all.sh ... reproduz todos os certificados
formalizacao/ ................. projeto Lean 4 (Core/Plateau/Isoperimetry/Tradeoff)
  STATUS_FORMAL.md ............ o que está formalizado e as limitações (honesto)
  build.ps1 / build.sh ........ script de build (requer Mathlib)
teoria/ ....................... Dimensão Estrutural + notas de desenvolvimento
  desenvolvimento/ ............ evolução da ideia, análise do repo, plano/continuidade
repositorios/ .................. repositório git com o resultado exato (base)
_pacotes_originais/ ........... ZIPs de procedência (conteúdo já extraído e verificado)
```

## Como reproduzir

- **Certificados computacionais** (Python 3.10+; somente biblioteca padrão):
  ```bash
  verificacao/run_all.sh        # ou: pwsh verificacao/run_all.ps1
  ```
- **Prova formal** (Lean 4.19 + Mathlib; requer rede na 1ª vez):
  ```bash
  formalizacao/build.sh         # lake update && lake build
  ```

## Repositórios GitHub (contas `ebiossanto`)

- Base (resultado exato): <https://github.com/ebiossanto/IA-Research-Cost-of-Equivariance>
- Este programa (novo): *a definir — ver seção de push abaixo.*

## Estado resumido

- **Provado + verificado no computador:** limites universais (patamar
  $\delta_\infty<2^{-n}\Rightarrow\Delta=0$; gap dos extremos; taxa-distorção),
  fórmulas da família de refinamentos, limite isoperimétrico, resultado negativo.
- **Formalizado (Lean, sem `sorry`):** patamar inicial e transferências
  isoperimétricas. **Ressalva:** build pelo kernel ainda não executado aqui
  (ver `formalizacao/STATUS_FORMAL.md`).
- **Aberto:** teorema de redução estrutural (módulos A/B/C) — o próximo alvo.

## Citação

```bibtex
@misc{soares2026equivariancia_relaxamento,
  title={Al\'em da Equivari\^ancia Exata: Defeitos Direcionais e a Fronteira
         Capacidade--Equivari\^ancia--Distor\c{c}\~ao no Hipercubo},
  author={Soares, Euz\'ebio},
  year={2026}, note={Workspace de pesquisa}
}
```

## Licença

MIT.
