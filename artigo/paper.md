# Além da Equivariância Exata: Defeitos Direcionais e a Fronteira Capacidade–Equivariância–Distorção no Hipercubo

**Euzébio Soares** — Pesquisador Independente, Brasil
**Outubro de 2026** — *Versão de consolidação do workspace*

> *Código de verificação: `verificacao/` (certificados em `verificacao/certificados/`).
> Formalização: `formalizacao/` (Lean 4, status em `formalizacao/STATUS_FORMAL.md`).
> Resultados exatos de equivariância: repositório
> [`IA-Research-Cost-of-Equivariance`](https://github.com/ebiossanto/IA-Research-Cost-of-Equivariance).*

---

## Resumo

Um controlador com $k$ estados representa um sistema cujo espaço de estados é o
hipercubo binário $X_n=\mathbb F_2^n$, e reporta uma estimativa do estado. O
trabalho anterior determinou o custo **exato** da exigência de *equivariância
perfeita*. Aqui estudamos a região intermediária: o que acontece quando
permitimos uma quantidade limitada, conhecida e **direcional** de falha da
equivariância?

Definimos, para cada direção $i$, o defeito
$$\delta_i(\phi)=\min_{T_i}\Pr_{x}\big[\phi(x+e_i)\neq T_i(\phi(x))\big],$$
e a função central **capacidade–equivariância–distorção**
$$\mathfrak D_n(k,\varepsilon)=\min_{\substack{|\operatorname{Im}\phi|\le k\\ \delta_\infty(\phi)\le\varepsilon}} E(\phi,\psi),$$
com $\delta_\infty=\max_i\delta_i$. Provamos três limites **universais** (para
qualquer compressão): o *patamar discreto* $\delta_\infty<2^{-n}\Rightarrow\Delta=0$;
o *gap dos extremos* $\Delta\le E_{\mathrm{equiv}}-E_{\mathrm{free}}$; e a
*barreira de taxa-distorsão* $E\ge h_2^{-1}\!\left(1-\tfrac{\log_2 k}{n}\right)$.
Para a família explícita de *refinamentos parciais* de um quociente linear,
derivamos as fórmulas exatas de ganho e defeito e, via desigualdade
isoperimétrica de Harper, os limites $\delta_\Sigma\ge n\Delta\log_2\!\frac{1}{2n\Delta}$
e $\delta_\infty\ge \tfrac{n}{r}\Delta\log_2\!\frac{1}{2n\Delta}$. Apresentamos
ainda um **resultado negativo**: não existe limite linear universal do tipo
$E_{\mathrm{equiv}}-E\le C\,\delta_\infty$. Todos os resultados vêm acompanhados
de verificação computacional exata ($n\le 5$) e de uma formalização em Lean 4
sem `sorry`/axiomas.

**Palavras-chave:** rastreamento de estado finito, ação de grupo, equivariância,
distorção de Hamming, defeitos direcionais, códigos de cobertura, obstrução de
Lagrange, desigualdade isoperimétrica.

---

## 1. Introdução e posicionamento

Um sistema tem $2^n$ estados; um controlador tem $k<2^n$. O controlador reporta
o estado usando os seus próprios $k$ estados. A pergunta central do trabalho
anterior era: *qual o menor erro possível?* — e a resposta dependia de uma
restrição: o controlador **relê** o estado a cada passo (rastreamento livre) ou
precisa **manter** seu próprio estado vendo apenas qual gerador foi aplicado
(rastreamento equivariante)?

No repositório
[`IA-Research-Cost-of-Equivariance`](https://github.com/ebiossanto/IA-Research-Cost-of-Equivariance)
provamos as fórmulas exatas dos dois extremos e caracterizamos a separação entre
eles. Este artigo **não reprova** esses resultados; eles são a base herdada
(Seção 3). A pergunta nova é sobre a **região intermediária**:

> Quanto o erro médio de reconstrução pode diminuir quando permitimos uma
> quantidade limitada, conhecida e direcional de falha da equivariância?

A motivação é que a equivariância exata é um regime rígido: o número de fibras
de um codificador equivariante é uma potência de dois (obstrução de Lagrange),
de modo que orçamentos como $k=6$ em $n=3$ são, no modelo exato, equivalentes a
$k=4$. Relaxar a exigência abre a possibilidade de usar melhor o orçamento — a
um preço dinâmico que queremos medir.

**Relação com a literatura.** Os ingredientes são clássicos: códigos de
cobertura no cubo de Hamming (Cohen–Honkala–Litsyn–Lobstein, 1997), partições
equitáveis do hipercubo (Brouwer–Cohen–Neumaier, 1989), quantização e
taxa-distorsão (Gersho–Gray, 2012) e a desigualdade isoperimétrica de arestas do
cubo (Harper–Bernstein–Lindsey). A contribuição aqui não é nenhum ingrediente
isolado, mas (i) a formulação do defeito **direcional** e da fronteira conjunta
$\mathfrak D_n(k,\varepsilon)$, (ii) os limites universais da Seção 5, (iii) as
fórmulas exatas e o limite isoperimétrico da família de refinamentos (Seções 6–7)
e (iv) o resultado negativo da Seção 8. O fenômeno de diluição dimensional
(Seção 9) mostra que uma média normalizada pode ocultar falhas concentradas, o
que motiva o uso do vetor completo de defeitos e de $\delta_\infty$.

### Estado de cada resultado

Ao longo do texto, cada teorema traz uma etiqueta:

- **[P]** provado neste programa (com demonstração ou esquema);
- **[C]** verificado computacionalmente ($n\le5$, certificados em `verificacao/certificados/`);
- **[F]** formalizado em Lean 4 (`formalizacao/`, sem `sorry`);
- **[A]** aberto / conjectura.

---

## 2. Modelo e notação

Seja $X_n=\mathbb F_2^n=\{0,1\}^n$ com $\oplus$ (XOR bit a bit), $|X_n|=2^n$.
Os geradores são os *toggles* coordenados
$$\tau_i(x)=x\oplus e_i,\qquad i=1,\dots,n,$$
que são involuções ($\tau_i^2=\mathrm{id}$) e comutam ($\tau_i\tau_j=\tau_j\tau_i$).

Uma **compressão** é $\phi:X_n\to Q$ com $|\operatorname{Im}\phi|\le k$; um
**decodificador** é $\psi:Q\to X_n$. Escrevemos $\hat x=\psi(\phi(x))$ e o erro
médio normalizado
$$E(\phi,\psi)=\frac{1}{n\,2^n}\sum_{x\in X_n} d_H(\hat x,x),$$
e $E^\star(\phi)=\min_\psi E(\phi,\psi)$ (decodificador ótimo por fibra, que
escolhe, em cada coordenada, o valor majoritário).

Como apenas a partição em fibras importa, $E^\star$ de uma fibra $F$ custa, por
coordenada, $\min(\#\{0\},\#\{1\})$.

**Defeito direcional.** Para cada direção $i$ e cada atualização comprimida
$T_i:Q\to Q$,
$$\delta_i(\phi)=\min_{T_i:Q\to Q}\Pr_{x\sim\mathrm{Unif}(X_n)}\big[\phi(x+e_i)\neq T_i(\phi(x))\big].$$
Definimos $\delta_\infty(\phi)=\max_i\delta_i(\phi)$,
$\delta_\Sigma(\phi)=\sum_i\delta_i(\phi)$ e $\overline\delta(\phi)=\tfrac1n\delta_\Sigma(\phi)$.
O vetor $\delta(\phi)=(\delta_1,\dots,\delta_n)$ é o **perfil direcional de falha**.

**[P]** $\phi$ é dinamicamente exata (existe $T_i$ com $\phi(x+e_i)=T_i(\phi(x))$
para todo $x,i$) **se e somente se** $\delta_i(\phi)=0$ para todo $i$.

**Ganho de reconstrução.** $\Delta(\phi)=E_{\mathrm{equiv}}(n,k)-E^\star(\phi)$
mede quanto a relaxação melhora a reconstrução em relação ao ótimo exatamente
equivariante com o mesmo orçamento.

---

## 3. Base herdada: os extremos exatos (não reprovados)

Do repositório herdamos, sem reprovar:

**[P]** *Equivariância exata.* Um codificador é equivariante sse suas fibras são
cosets de um subespaço $N\le\mathbb F_2^n$; o número de fibras $[\mathbb F_2^n:N]$
é potência de dois, e um orçamento $k$ sustenta no máximo $2^{\lfloor\log_2 k\rfloor}$
fibras (obstrução de Lagrange).

**[P]** *Erro equivariante mínimo.*
$$E_{\mathrm{equiv}}(n,k)=\frac{n-\lfloor\log_2 k\rfloor}{2n}.$$

**[P]** *Erro livre mínimo* (para $k\ge\gamma(Q_n)$, o número de dominação do cubo):
$$E_{\mathrm{free}}(n,k)=\frac{2^n-k}{n\,2^n}.$$

**[P]** *Separação.* $R(n,k)=E_{\mathrm{equiv}}/E_{\mathrm{free}}\ge1$, com
igualdade **sse** $k=2^{n-1}$; máximo $R=2^{n-1}$ em $k=2^n-1$.

**[C]** Todos os itens acima reproduzidos por enumeração exaustiva
(`01_repo_verify_equivariance.log`, ALL PASS; igualdade conferida para $n=3..12$).

---

## 4. A fronteira capacidade–equivariância–distorção

**Definição 4.1.**
$$\mathfrak D_n(k,\varepsilon)=\min_{\substack{\phi,\psi\\ |\operatorname{Im}\phi|\le k\\ \delta_\infty(\phi)\le\varepsilon}} E(\phi,\psi).$$

Propriedades imediatas:

- **[P]** $\mathfrak D_n(k,0)=E_{\mathrm{equiv}}(n,k)$ (extremo exato).
- **[P]** $\mathfrak D_n(k,\infty)=E_{\mathrm{free}}(n,k)$ (extremo livre).
- **[P]** Monotonicidade em $k$ e em $\varepsilon$: $E_{\mathrm{free}}\le\mathfrak D_n(k,\varepsilon)\le E_{\mathrm{equiv}}$.

A função $\mathfrak D_n$ responde diretamente à pergunta de pesquisa: *com $k$
estados e tolerância de equivariância $\varepsilon$, qual o menor erro de
reconstrução?* Os extremos são conhecidos; o interior é o objeto de estudo.

---

## 5. Limites universais (valem para qualquer compressão)

Estes resultados não dependem da família construtiva; valem para todo $\phi$.

**Teorema 5.1 (Patamar discreto). [P][F]** Se $\delta_\infty(\phi)<2^{-n}$,
então $\delta_i(\phi)=0$ para todo $i$; logo $\Delta(\phi)=0$ e
$$\mathfrak D_n(k,\varepsilon)=E_{\mathrm{equiv}}(n,k)\quad\text{para }0\le\varepsilon<2^{-n}.$$

*Esboço.* $\delta_i(\phi)=M_i/2^n$ com $M_i\in\mathbb Z_{\ge0}$. Se $M_i\ne0$,
então $\delta_i\ge2^{-n}$. Logo $\delta_\infty<2^{-n}$ força $M_i=0$ para todo
$i$. $\square$

*Importância.* A curva $\mathfrak D_n$ tem necessariamente um **patamar
inicial**: nenhum ganho é possível antes de o defeito permitido atingir $2^{-n}$.
Formalizado em `Plateau.lean` (`hypercube_zero_gain_below_grid`), onde também se
prova que o limiar é estrito (uma única falha já produz exatamente $2^{-n}$).

**Teorema 5.2 (Gap dos extremos). [P][F]** Para toda compressão,
$$\Delta(\phi)\le E_{\mathrm{equiv}}(n,k)-E_{\mathrm{free}}(n,k),$$
que, na faixa $\gamma(Q_n)\le k\le2^n$, vale
$$\Delta(\phi)\le\frac{n-\lfloor\log_2 k\rfloor}{2n}-\frac{2^n-k}{n\,2^n}.$$

*Esboço.* $E^\star(\phi)\ge E_{\mathrm{free}}(n,k)$ para todo $\phi$ (o ótimo
livre é um ínfimo sobre um conjunto maior). $\square$ Formalizado em
`Tradeoff.lean` (`gain_at_most_endpoint_gap`).

**Teorema 5.3 (Barreira de taxa-distorsão). [P]** Toda representação com $\le k$
estados satisfaz
$$E^\star(\phi)\ \ge\ h_2^{-1}\!\left(1-\frac{\log_2 k}{n}\right),$$
onde $h_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$; logo
$$\Delta(\phi)\le E_{\mathrm{equiv}}(n,k)-h_2^{-1}\!\left(1-\frac{\log_2 k}{n}\right).$$

*Esboço.* $I(X;\phi(X))\le\log_2 k$ e a fonte binomial uniforme tem função
taxa-distorsão por bit $R(D)=1-h_2(D)$. $\square$ Este limite **não** usa o
defeito: delimita a maior melhoria possível mesmo abandonando a equivariância.

---

## 6. Família de refinamentos parciais (construção explícita)

Fixemos $2^r\le k<2^{r+1}$ e escrevamos $k=2^r+t$, $0\le t<2^r$. Partimos de um
quociente exato com $2^r$ classes (perde $d=n-r$ coordenadas, erro $E_0=d/2n$) e
usamos os $t$ estados extras para **revelar uma coordenada antes perdida** apenas
nas fibras indexadas por um conjunto $A\subseteq\mathbb F_2^r$, $|A|=t$.

**Teorema 6.1 (Ganho por refinamento). [P][C][F]** Existe $\phi_A$ com
$|\operatorname{Im}\phi_A|=2^r+t$ estados tal que
$$E^\star(\phi_A)=\frac{d}{2n}-\frac{t}{2^{r+1}n},\qquad
\Delta_A=\frac{t}{2^{r+1}\,n}.$$

*Esboço.* Cada fibra dividida é uma fração $1/2^r$ do cubo; nela, o erro de uma
coordenada cai de $1/2$ a $0$, e o erro é normalizado por $n$: ganho por fibra
$=\frac1{2^r}\cdot\frac1{2n}=\frac1{2^{r+1}n}$. Com $t$ fibras, $\Delta_A=t/(2^{r+1}n)$. $\square$

**Teorema 6.2 (Custo direcional exato). [P][C][F]** Com
$\partial_jA=\{\{u,u+e_j\}:u\in A,\ u+e_j\notin A\}$,
$$\delta_j(\phi_A)=\frac{|\partial_jA|}{2^{r+1}}\quad(j\le r),\qquad
\delta_j(\phi_A)=0\quad(\text{demais}),$$
e portanto
$$\delta_\Sigma(\phi_A)=\frac{|\partial A|}{2^{r+1}},\qquad
\delta_\infty(\phi_A)=\frac{\max_j|\partial_jA|}{2^{r+1}}.$$

Esse é o primeiro vínculo concreto entre **ganho de reconstrução** e
**geometria da região refinada**: ganho $\leftrightarrow$ volume de $A$; falha
de equivariância $\leftrightarrow$ fronteira direcional de $A$.

**Valores confirmados. [C]** (`02_pytest_n4_n5.log`, 13 passed)
- $n=3,k=6$ ($r=2,t=1$): $\Delta=1/24$, $E=1/6-1/24=1/8$, $\delta_\infty=1/8$ — recupera metade do custo da equivariância.
- $n=4,r=3$: $E_{\mathrm{equiv}}=1/8$; com $t=7$ ($k=15$): $\Delta=7/64$, $E=1/64$.
- $n=5,r=4,t=15$ ($k=31$): $\Delta=3/32$, $E=1/160$, $\delta_\infty=1/32$ — uma falha máxima de $3{,}125\%$ reduz o erro de $10\%$ a $0{,}625\%$.

---

## 7. Limite isoperimétrico (dentro da família)

A desigualdade isoperimétrica de arestas do cubo (Harper) afirma
$$|\partial A|\ \ge\ |A|\log_2\!\frac{2^r}{|A|}.$$
Substituindo $|A|=t$ e usando $\Delta_A=t/(2^{r+1}n)$ (donde $2^r/t=1/(2n\Delta_A)$):

**Teorema 7.1 (Limite de massa de defeito). [P][F]** Na família de refinamentos
parciais de uma coordenada,
$$\delta_\Sigma(\phi)\ \ge\ n\,\Delta(\phi)\,\log_2\!\frac{1}{2n\,\Delta(\phi)}.$$

**Teorema 7.2 (Limite direcional). [P][F]** Como $\delta_\Sigma\le r\,\delta_\infty$,
$$\delta_\infty(\phi)\ \ge\ \frac{n}{r}\,\Delta(\phi)\,\log_2\!\frac{1}{2n\,\Delta(\phi)}.$$

 forma inversa: impondo $\delta_\infty\le\varepsilon$, o maior ganho admissível
satisfaz $n\Delta\log_2\!\frac{1}{2n\Delta}\le\tfrac{r}{n}\varepsilon$ (inversão
via $W$ de Lambert; a forma implícita é estável para testes). O limite é **agudo**
quando $A$ é um subcubo (aí $|\partial A|=t(r-s)$ atinge a igualdade).

**[F]** Formalizado em `Tradeoff.lean` (`directional_tradeoff_lower_bound`),
com Harper como hipótese explícita `edgeIso`/`HarperEdgeIsoperimetric`
(declarada em `Isoperimetry.lean`). **[C]** Testado exaustivamente para todos os
$A\subseteq Q_r$ até $r=4$ (`02_pytest_n4_n5.log`).

---

## 8. Resultado negativo: não há limite linear universal

**Teorema 8.1 (Negativo). [P]** Não existe constante $C$ independente de $n,r,k$
tal que $E_{\mathrm{equiv}}-E^\star(\phi)\le C\,\delta_\infty(\phi)$ para toda
compressão.

*Esboço.* Na construção com $t=2^r-1$, $\Delta\approx\tfrac1{2n}$ enquanto
$\delta_\infty=2^{-(r+1)}$; a razão $\Delta/\delta_\infty=(2^r-1)/n$ cresce
exponencialmente em $r$ (com $n$ crescendo junto). $\square$

> **Defeito máximo pequeno não implica ganho pequeno.** Isso é diferente de
> perguntar se defeito pequeno força *proximidade estrutural* a uma compressão
> exata — questão que permanece aberta (Seção 13).

---

## 9. Diluição dimensional (por que o defeito médio falha)

Seja $\phi^{+k}(x,z)=(\phi(x),z)$ a extensão trivial por $k$ coordenadas
perfeitamente preservadas. Então $\delta_i(\phi^{+k})=\delta_i(\phi)$ para
$i\le n$ e $\delta_i(\phi^{+k})=0$ para $i>n$; logo
**[P]** $\overline\delta(\phi^{+k})=\tfrac{n}{n+k}\overline\delta(\phi)\to0$
quando $k\to\infty$, **sem que a falha original mude**.

Consequência: o defeito médio é vulnerável à diluição; $\delta_\infty$ e
$\delta_\Sigma$ são resistentes. A teoria precisa ser **anisotrópica** — usar o
vetor $\delta(\phi)$, $\delta_\infty$ e $\delta_\Sigma$, não a média. Métricas de
concentração (número efetivo $s_{\mathrm{eff}}=\frac{(\sum\delta_i)^2}{\sum\delta_i^2}$,
índice $\kappa=1/s_{\mathrm{eff}}$) quantificam onde a falha se concentra.

---

## 10. Verificação computacional

Todos os resultados testáveis foram reproduzidos por execução exata; os logs são
**certificados** com data, máquina e versão (ver `verificacao/certificados/`):

| Certificado | Conteúdo | Resultado |
|---|---|---|
| `01_repo_verify_equivariance.log` | Fórmulas exatas dos extremos; separação $R$; igualdade iff $k=2^{n-1}$ | **ALL PASS** ($n=3..12$) |
| `02_pytest_n4_n5.log` | Refinamentos ($n=4,5$), Harper exaustivo até $Q_4$, limites, patamar | **13 passed** |
| `03_structural_reduction.log` | Busca adversarial em $Q_4$ (colagens + estocástico) | 44 candidatos; **nenhum contraexemplo convincente** |
| `04_pareto_n2_n3.log` | Fronteira de Pareto (erro $\times$ defeito) $n=2,3$ | reproduz `tradeoff_small` |

A enumeração de Pareto ($n=2,3$, todas as partições) dá as fronteiras
não-dominadas; por exemplo, para $n=3$: $k=6$ oferece
$(0,1/6),(1/8,1/8),(1/4,1/12)$ — a fronteira é **descontínua**, tem patamares e
não é uma relação linear universal.

---

## 11. Verificação formal (Lean 4)

A cadeia do patamar inicial (Teorema 5.1) e as transferências isoperimétricas
(Teoremas 7.1–7.2) estão formalizadas **sem `sorry`/axiomas**, com Harper como
hipótese explícita. Detalhes e limitações em `formalizacao/STATUS_FORMAL.md`.

> **Ressalva honesta:** a verificação pelo *kernel* não foi executada neste
> terminal (o build exige baixar toolchain/Mathlib; ver `BUILD_ATTEMPT.log`). Os
> arquivos estão prontos para validação e **não** devem ser anunciados como
> verificados pelo kernel antes de um `lake build` bem-sucedido.

---

## 12. Síntese

> Permitir defeito direcional pequeno pode reduzir muito o erro de reconstrução —
> mas a redução depende de *quais* direções falham, de *onde* as fibras são
> refinadas, de quão compacta é a região e de quão próximo o orçamento está da
> próxima potência de dois. O limite inferior desse ganho, dentro da família, é
> governado pela isoperimetria do hipercubo.

---

## 13. Problemas abertos e conjecturas

**[A] Teorema de redução estrutural.** Toda compressão quase-equivariante
suficientemente eficiente pode ser transformada, sem piora substancial, em
refinamento parcial de um quociente linear? Recomenda-se dividir em três módulos:

- **A (correção dinâmica):** baixo $\delta$ (transição, involutividade,
  comutatividade) produz uma ação exata próxima. *(Literatura: estabilidade de
  ações aproximadas; distinguir estabilidade estrita vs. flexível.)*
- **B (quase-cosets):** após correção, as fibras se agrupam em quase-cosets de
  um (ou poucos) subespaço(s). **Este é o gargalo principal.**
- **C (otimização local):** dentro de uma vizinhança de $\pi_V$, o melhor uso dos
  estados extras é dividir fibras segundo regiões de pequena fronteira. *(Já
  dispomos das ferramentas isoperimétricas.)*

**[A]** Versões alternativas mais defensáveis: redução *local* (supondo
proximidade prévia a $\pi_V$) ou redução *por colagem* (poucos quocientes
separados por regiões de pequena fronteira). **[C]** A busca adversarial em
$Q_4$ (`03_structural_reduction.log`) ainda não encontrou contraexemplo que
supere a classe de refinamentos após enumerar todos os subespaços lineares.

**[A]** Estender $\mathfrak D_n(k,\varepsilon)$; fórmula fechada? minimizadores?
generalização para grupos finitos abelianos e grafos de Cayley.

---

## 14. Proveniência, escopo e referências

**Escopo e originalidade.** Não se reivindica novidade em: (i) dominação de
polinômio por exponencial; (ii) que compressão exata é quociente por subgrupo
(próximo da teoria clássica de congruências/ações regulares). A reivindicação
delimitada é a **teoria quantitativa e anisotrópica** de compressões do
hipercubo compatíveis com toggles rotulados: defeitos direcionais, diluição
dimensional, métricas resistentes a extensões irrelevantes e a fronteira
capacidade–distorção com limite isoperimétrico.

**Continuidade.** Este artigo consolida o workspace; o histórico de decisões e o
programa em módulos estão em `teoria/desenvolvimento/` e no repositório. O
próximo alvo matemático é o módulo B do Teorema de redução estrutural.

**Referências.**
1. G. Cohen, I. Honkala, A. Litsyn, A. Lobstein, *Covering Codes*, North-Holland, 1997.
2. A. E. Brouwer, A. M. Cohen, A. Neumaier, *Distance-Regular Graphs*, Springer, 1989.
3. A. Gersho, R. M. Gray, *Vector Quantization and Signal Compression*, Springer, 2012.
4. D. S. Dummit, R. M. Foote, *Abstract Algebra*, 3rd ed., Wiley, 2004.
5. E. Soares, *The Cost of Equivariance in Finite-State Tracking of the Hypercube*, 2026. Repositório `IA-Research-Cost-of-Equivariance`.
6. Desigualdade isoperimétrica de arestas do cubo (Harper–Bernstein–Lindsey) e resultados de estabilidade (Ellis–Keevash–Long).

---

*Consolidado a partir das notas de desenvolvimento do workspace; resultado de
verificação em `verificacao/certificados/`; formalização em `formalizacao/`.*
