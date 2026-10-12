# Resumo em Linguagem Simples

> *Padrão do projeto: todo repositório/workspace deve ter este resumo separado,
> escrito para qualquer leitor, sem matemática pesada.*

## A ideia em uma frase

Um "sistema" pode ter muitíssimos estados possíveis, enquanto um "controlador"
(ou um modelo de IA) tem pouquíssimos estados internos. Este estudo mede
**o quanto dessa estrutura sobrevive** quando comprimimos o sistema para caber
no controlador — e **o preço** de exigir que o controlador "acompanhe" o sistema
com perfeição.

## A analogia do semáforo

| Luzes no cruzamento | Estados possíveis | Botões do controlador |
|---|---|---|
| 1 | 2 | 2 |
| 2 | 4 | 4 |
| 10 | 1.024 | 20 |
| 20 | 1.048.576 | 40 |

Com 20 luzes, o controlador "enxerga" só **0,004%** dos estados. Quanto maior o
sistema, mais o controlador fica para trás.

## O resultado básico (nossa base)

 quando exigimos que o controlador acompanhe o sistema **com perfeição** (sem
nunca errar qual mudança aconteceu), a matemática só permite certos tamanhos de
controlador — potências de 2. Um controlador de "6 estados", nessa régua rígida,
não é melhor que um de 4: dois estados ficam parados, sem uso.

Isso está provado no repositório
[`IA-Research-Cost-of-Equivariance`](https://github.com/ebiossanto/IA-Research-Cost-of-Equivariance)
(fórmulas exatas do erro nos dois modelos e a "separação" entre eles).

## A pergunta nova deste workspace

E se a gente **relaxar** um pouco a exigência de perfeição? Se permitirmos que o
controlador erre **de vez em quando**, e só um pouquinho, ele consegue usar
melhor os estados que já tem?

**Resposta curta:** sim — e o ganho pode ser **muito maior do que se espera**
pelo tamanho da falha permitida. Exemplo real (verificado no computador): no
sistema de 31 estados de controle sobre um cubo de 32, permitir uma falha
máxima de apenas **3,125%** derruba o erro de reconstrução de **10% para 0,625%**.

## A descoberta mais interessante

O ganho **não depende só do tamanho da falha**. Depende de **onde** a falha
acontece. Uma falhinha concentrada num único lugar compra uma melhora enorme;
espalhada, compra pouco. Por isso usamos o **vetor de falhas por direção**, não
uma média — a média pode "esconder" falhas quando adicionamos direções
perfeitas (o que chamamos de *diluição dimensional*).

Há também um **piso**: se a falha permitida for muito, muito pequena, ela é
**zero** na prática (não dá para melhorar nada). E há um **teto**: a melhoria
nunca passa da distância entre o modelo perfeito e o modelo livre.

## O que está pronto e o que falta

- **Pronto e verificado:** as fórmulas exatas (base); os limites universais
  (piso, teto, barreira informacional); as fórmulas da família de refinamentos;
  o limite que liga ganho e "fronteira" (isoperimetria); um resultado negativo
  (não existe regra linear universal). Tudo isso tem **certificados de
  computador** e uma **formalização em Lean 4**.
- **Em aberto:** provar que *toda* boa compressão "quase perfeita" pode ser
  transformada numa dessas famílias bem comportadas (o "teorema de redução
  estrutural", dividido em 3 partes). É o próximo alvo.

## Onde está cada coisa

- `artigo/` — o artigo que junta tudo (PDF + fontes).
- `verificacao/` — os testes que **comprovam** os casos pequenos (certificados).
- `formalizacao/` — a prova formal em Lean 4.
- `teoria/desenvolvimento/` — as notas de como a ideia evoluiu e o plano de
  continuidade.
- `repositorios/` — o repositório com o resultado exato (nossa base).

*Escrito por Euzébio Soares — Outubro de 2026.*
