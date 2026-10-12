O trabalho já possui uma base exata consistente, mas a pergunta atual exige uma mudança importante: em vez de comparar apenas os extremos “livre” e “perfeitamente equivariante”, precisamos estudar toda a região intermediária. Fiz uma primeira análise teórica e uma enumeração exaustiva das partições dos hipercubos de dimensões 222 e 333, o que permite apresentar resultados falsificáveis e alguns valores exatos.

# **1\. Pergunta de pesquisa**

Queremos determinar:

> Quanto o erro médio de reconstrução pode diminuir quando permitimos uma quantidade limitada, conhecida e direcional de falha da equivariância?

No repositório IA-Research-Cost-of-Equivariance, os dois extremos são:

Eequiv(n,k)=n−min⁡{n,⌊log⁡2k⌋}2n,E\_{\\mathrm{equiv}}(n,k) \= \\frac{n-\\min\\{n,\\lfloor\\log\_2 k\\rfloor\\}}{2n},Eequiv​(n,k)=2nn−min{n,⌊log2​k⌋}​,

para equivariância exata, e

Efree(n,k)=2n−kn2n,E\_{\\mathrm{free}}(n,k) \= \\frac{2^n-k}{n2^n},Efree​(n,k)=n2n2n−k​,

no intervalo em que kkk é pelo menos o número de dominação do hipercubo. 【1-f6e4e0】【2-87424a】

O problema novo é compreender os valores intermediários.

---

# **2\. Modelo formal**

Considere:

Xn=F2n,∣Xn∣=2n.X\_n=\\mathbb F\_2^n, \\qquad |X\_n|=2^n.Xn​=F2n​,∣Xn​∣=2n.

Uma representação usa:

ϕ:Xn⟶Q,∣Im⁡ϕ∣≤k,\\phi:X\_n\\longrightarrow Q, \\qquad |\\operatorname{Im}\\phi|\\leq k,ϕ:Xn​⟶Q,∣Imϕ∣≤k,

e um decodificador:

ψ:Q⟶Xn.\\psi:Q\\longrightarrow X\_n.ψ:Q⟶Xn​.

O erro médio normalizado é:

E(ϕ,ψ)=1n2n∑x∈XndH(x,ψ(ϕ(x))).E(\\phi,\\psi) \= \\frac{1}{n2^n} \\sum\_{x\\in X\_n} d\_H\\bigl(x,\\psi(\\phi(x))\\bigr).E(ϕ,ψ)=n2n1​x∈Xn​∑​dH​(x,ψ(ϕ(x))).

Para uma compressão ϕ\\phiϕ fixa, denote por

E⋆(ϕ)=min⁡ψE(ϕ,ψ)E^\\star(\\phi)=\\min\_\\psi E(\\phi,\\psi)E⋆(ϕ)=ψmin​E(ϕ,ψ)

o erro do melhor decodificador.

---

# **3\. Defeito direcional de equivariância**

Os movimentos fundamentais são os toggles:

τi(x)=x+ei,i=1,…,n.\\tau\_i(x)=x+e\_i, \\qquad i=1,\\ldots,n.τi​(x)=x+ei​,i=1,…,n.

Para cada direção iii, queremos saber se existe uma atualização comprimida

Ti:Q→QT\_i:Q\\to QTi​:Q→Q

que reproduza corretamente o toggle.

Definimos:

δi(ϕ)=min⁡Ti:Q→QPr⁡x∼Unif(Xn)\[ϕ(x+ei)≠Ti(ϕ(x))\]\\boxed{ \\delta\_i(\\phi) \= \\min\_{T\_i:Q\\to Q} \\Pr\_{x\\sim\\mathrm{Unif}(X\_n)} \\bigl\[ \\phi(x+e\_i)\\neq T\_i(\\phi(x)) \\bigr\] }δi​(ϕ)=Ti​:Q→Qmin​x∼Unif(Xn​)Pr​\[ϕ(x+ei​)=Ti​(ϕ(x))\]​

O vetor

δ(ϕ)=(δ1(ϕ),…,δn(ϕ))\\delta(\\phi) \= \\bigl(\\delta\_1(\\phi),\\ldots,\\delta\_n(\\phi)\\bigr)δ(ϕ)=(δ1​(ϕ),…,δn​(ϕ))

é o **perfil direcional de falha**.

Usaremos principalmente:

δ∞(ϕ)=max⁡iδi(ϕ),\\delta\_\\infty(\\phi)=\\max\_i\\delta\_i(\\phi),δ∞​(ϕ)=imax​δi​(ϕ), δΣ(ϕ)=∑iδi(ϕ),\\delta\_\\Sigma(\\phi)=\\sum\_i\\delta\_i(\\phi),δΣ​(ϕ)=i∑​δi​(ϕ),

e

δ‾(ϕ)=1n∑iδi(ϕ).\\overline{\\delta}(\\phi) \= \\frac1n\\sum\_i\\delta\_i(\\phi).δ(ϕ)=n1​i∑​δi​(ϕ).

## **Caracterização exata**

δi(ϕ)=0para todo i\\delta\_i(\\phi)=0 \\quad\\text{para todo }iδi​(ϕ)=0para todo i

se, e somente se, ϕ\\phiϕ é exatamente equivariante.

Nesse caso, as fibras de ϕ\\phiϕ são cosets de um subespaço:

ϕ(x)=ϕ(y)  ⟺  x−y∈V,\\phi(x)=\\phi(y) \\iff x-y\\in V,ϕ(x)=ϕ(y)⟺x−y∈V,

e o sistema comprimido é um quociente:

F2n/V.\\mathbb F\_2^n/V.F2n​/V.

Essa é a estrutura exata usada no repositório. 【1-f6e4e0】【2-87424a】

---

# **4\. A função central da continuação**

Definimos agora:

Dn(k,ε)=min⁡ϕ,ψ∣Im⁡ϕ∣≤kδ∞(ϕ)≤εE(ϕ,ψ)\\boxed{ \\mathfrak D\_n(k,\\varepsilon) \= \\min\_{\\substack{ \\phi,\\psi\\\\ |\\operatorname{Im}\\phi|\\leq k\\\\ \\delta\_\\infty(\\phi)\\leq\\varepsilon }} E(\\phi,\\psi) }Dn​(k,ε)=ϕ,ψ∣Imϕ∣≤kδ∞​(ϕ)≤ε​min​E(ϕ,ψ)​

Essa é a **função capacidade-equivariância-distorção**.

Ela responde diretamente à pergunta proposta.

## **Propriedades imediatas**

### **Extremo exato**

Dn(k,0)=Eequiv(n,k).\\mathfrak D\_n(k,0) \= E\_{\\mathrm{equiv}}(n,k).Dn​(k,0)=Eequiv​(n,k).

### **Extremo livre**

Quando a restrição sobre δ∞\\delta\_\\inftyδ∞​ é removida:

Dn(k,∞)=Efree(n,k).\\mathfrak D\_n(k,\\infty) \= E\_{\\mathrm{free}}(n,k).Dn​(k,∞)=Efree​(n,k).

### **Monotonicidade**

Se k1≤k2k\_1\\leq k\_2k1​≤k2​, então:

Dn(k2,ε)≤Dn(k1,ε).\\mathfrak D\_n(k\_2,\\varepsilon) \\leq \\mathfrak D\_n(k\_1,\\varepsilon).Dn​(k2​,ε)≤Dn​(k1​,ε).

Se ε1≤ε2\\varepsilon\_1\\leq\\varepsilon\_2ε1​≤ε2​, então:

Dn(k,ε2)≤Dn(k,ε1).\\mathfrak D\_n(k,\\varepsilon\_2) \\leq \\mathfrak D\_n(k,\\varepsilon\_1).Dn​(k,ε2​)≤Dn​(k,ε1​).

Logo:

Efree(n,k)≤Dn(k,ε)≤Eequiv(n,k),E\_{\\mathrm{free}}(n,k) \\leq \\mathfrak D\_n(k,\\varepsilon) \\leq E\_{\\mathrm{equiv}}(n,k),Efree​(n,k)≤Dn​(k,ε)≤Eequiv​(n,k),

sempre que o extremo livre estiver no intervalo coberto pela fórmula conhecida.

---

# **5\. Primeiro teorema construtivo de troca**

A seguir está a primeira resposta quantitativa geral obtida.

## **Situação inicial**

Suponha:

2r≤k\<2r+1,2^r\\leq k\<2^{r+1},2r≤k\<2r+1,

e escreva:

k=2r+t,0≤t\<2r.k=2^r+t, \\qquad 0\\leq t\<2^r.k=2r+t,0≤t\<2r.

Começamos com um quociente exato que preserva rrr coordenadas e perde

d=n−rd=n-rd=n−r

coordenadas.

Seu erro é:

E0=d2n.E\_0=\\frac{d}{2n}.E0​=2nd​.

Agora escolhemos uma das coordenadas inicialmente perdidas e passamos a revelá-la apenas em um subconjunto

A⊆F2r,∣A∣=t.A\\subseteq\\mathbb F\_2^r, \\qquad |A|=t.A⊆F2r​,∣A∣=t.

Cada elemento de AAA corresponde a uma fibra que será dividida em duas, conforme o valor da coordenada adicional. Isso usa exatamente ttt novos estados comprimidos.

---

## **Teorema 1: ganho parcial por refinamento**

Existe uma compressão com no máximo

k=2r+tk=2^r+tk=2r+t

estados tal que:

E⋆(ϕA)=d2n−t2r+1n\\boxed{ E^\\star(\\phi\_A) \= \\frac{d}{2n} \- \\frac{t}{2^{r+1}n} }E⋆(ϕA​)=2nd​−2r+1nt​​

Portanto, a redução obtida em relação à compressão exatamente equivariante de 2r2^r2r classes é:

ΔEA=t2r+1n\\boxed{ \\Delta E\_A \= \\frac{t}{2^{r+1}n} }ΔEA​=2r+1nt​​

### **Interpretação**

Cada estado adicional é usado para dividir uma fibra e revelar uma coordenada antes completamente desconhecida.

Cada fibra dividida representa uma fração

12r\\frac1{2^r}2r1​

do hipercubo.

Nessa fibra, o erro de uma coordenada diminui de 1/21/21/2 para zero. Como o erro é normalizado por nnn, o ganho por fibra é:

12r⋅12n=12r+1n.\\frac1{2^r}\\cdot\\frac1{2n} \= \\frac1{2^{r+1}n}.2r1​⋅2n1​=2r+1n1​.

Com ttt fibras divididas:

ΔEA=t2r+1n.\\Delta E\_A \= \\frac{t}{2^{r+1}n}.ΔEA​=2r+1nt​.

---

# **6\. Custo direcional exato dessa construção**

Para cada uma das rrr coordenadas já preservadas, defina a fronteira direcional:

∂jA={{u,u+ej}:u∈A,  u+ej∉A}.\\partial\_j A \= \\left\\{ \\{u,u+e\_j\\}: u\\in A,\\; u+e\_j\\notin A \\right\\}.∂j​A={{u,u+ej​}:u∈A,u+ej​∈/A}.

Então a construção satisfaz:

δj(ϕA)=∣∂jA∣2r+1,j=1,…,r\\boxed{ \\delta\_j(\\phi\_A) \= \\frac{|\\partial\_j A|}{2^{r+1}}, \\qquad j=1,\\ldots,r }δj​(ϕA​)=2r+1∣∂j​A∣​,j=1,…,r​

Para:

* a nova coordenada parcialmente revelada;  
* as coordenadas ainda perdidas;

o defeito é zero:

δj(ϕA)=0.\\delta\_j(\\phi\_A)=0.δj​(ϕA​)=0.

Consequentemente:

δ∞(ϕA)=max⁡1≤j≤r∣∂jA∣2r+1\\boxed{ \\delta\_\\infty(\\phi\_A) \= \\frac{ \\max\_{1\\leq j\\leq r}|\\partial\_j A| }{ 2^{r+1} } }δ∞​(ϕA​)=2r+1max1≤j≤r​∣∂j​A∣​​

e:

δΣ(ϕA)=∣∂A∣2r+1,\\boxed{ \\delta\_\\Sigma(\\phi\_A) \= \\frac{|\\partial A|}{2^{r+1}}, }δΣ​(ϕA​)=2r+1∣∂A∣​,​

onde:

∣∂A∣=∑j=1r∣∂jA∣.|\\partial A| \= \\sum\_{j=1}^r|\\partial\_jA|.∣∂A∣=j=1∑r​∣∂j​A∣.

Isso produz a primeira relação concreta entre:

* ganho de reconstrução;  
* número de estados adicionais;  
* geometria da região refinada;  
* defeito em cada direção.

---

# **7\. Por que aparece a geometria isoperimétrica**

Para obter muito ganho com pouco defeito, devemos escolher AAA com:

* muitos vértices;  
* pouca fronteira;  
* fronteira distribuída de modo equilibrado entre as direções.

O problema passa a ser:

minimizar ∣∂A∣sujeito a∣A∣=t.\\text{minimizar }|\\partial A| \\quad \\text{sujeito a} \\quad |A|=t.minimizar ∣∂A∣sujeito a∣A∣=t.

Esse é precisamente o problema isoperimétrico de arestas no hipercubo.

Uma desigualdade clássica fornece:

∣∂A∣≥∣A∣log⁡2(2r∣A∣).|\\partial A| \\geq |A| \\log\_2\\left(\\frac{2^r}{|A|}\\right).∣∂A∣≥∣A∣log2​(∣A∣2r​).

A igualdade ocorre para subcubos quando ∣A∣|A|∣A∣ é potência de dois. Trabalhos de estabilidade também mostram que conjuntos com fronteira próxima do mínimo precisam estar próximos de uniões de subcubos. 【3-942873】【4-f64cfc】

Resultados atuais continuam estudando versões agudas e generalizações isoperimétricas do hipercubo e de grafos produto. 【5-19c741】【6-c9819c】【7-3740cd】

Portanto, a continuação correta do projeto encontra uma conexão nova e útil:

troca reconstruc¸a˜o-equivariaˆncia⟷isoperimetria do hipercubo\\boxed{ \\text{troca reconstrução-equivariância} \\longleftrightarrow \\text{isoperimetria do hipercubo} }troca reconstruc¸​a˜o-equivariaˆncia⟷isoperimetria do hipercubo​

---

# **8\. Caso em que AAA é um subcubo**

Suponha que:

∣A∣=t=2s|A|=t=2^s∣A∣=t=2s

e que AAA seja um subcubo de dimensão sss dentro de F2r\\mathbb F\_2^rF2r​.

Então AAA varia livremente em sss direções e é fixo nas outras r−sr-sr−s. Sua fronteira total é:

∣∂A∣=(r−s)2s=(r−s)t.|\\partial A| \= (r-s)2^s \= (r-s)t.∣∂A∣=(r−s)2s=(r−s)t.

Logo:

δΣ(ϕA)=(r−s)t2r+1.\\delta\_\\Sigma(\\phi\_A) \= \\frac{(r-s)t}{2^{r+1}}.δΣ​(ϕA​)=2r+1(r−s)t​.

Como:

ΔEA=t2r+1n,\\Delta E\_A \= \\frac{t}{2^{r+1}n},ΔEA​=2r+1nt​,

obtemos:

ΔEA=δΣ(ϕA)n(r−s)\\boxed{ \\Delta E\_A \= \\frac{\\delta\_\\Sigma(\\phi\_A)} {n(r-s)} }ΔEA​=n(r−s)δΣ​(ϕA​)​​

Esse resultado deve ser entendido como uma fórmula construtiva, não como limite ótimo universal.

Ele mostra que o ganho é mais barato quando AAA possui dimensão elevada, isto é, quando a região refinada ocupa uma estrutura grande e compacta.

---

# **9\. Fenômeno surpreendente perto da próxima potência de dois**

Escolha:

t=2r−1.t=2^r-1.t=2r−1.

Isso significa que todas as fibras, exceto uma, são divididas.

O ganho é:

ΔE=2r−12r+1n.\\Delta E \= \\frac{2^r-1}{2^{r+1}n}.ΔE=2r+1n2r−1​.

Esse valor está muito próximo do ganho completo:

12n.\\frac1{2n}.2n1​.

Por outro lado, se a fibra não dividida corresponde a um único vértice u0u\_0u0​, então:

∣∂jA∣=1|\\partial\_jA|=1∣∂j​A∣=1

para cada uma das rrr direções.

Portanto:

δ∞=12r+1\\boxed{ \\delta\_\\infty \= \\frac1{2^{r+1}} }δ∞​=2r+11​​

mesmo que quase todo o ganho da próxima potência de dois já tenha sido obtido.

Isso significa:

> É possível obter uma redução quase completa de uma coordenada de erro, mantendo uma falha direcional máxima exponencialmente pequena em rrr.

Quando o último estado é acrescentado, isto é, quando:

t=2r,t=2^r,t=2r,

a nova coordenada passa a ser revelada em todas as fibras e a equivariância volta a ser exata:

δ∞=0.\\delta\_\\infty=0.δ∞​=0.

Portanto, a fronteira não precisa ser monotônica antes do limite. Ela pode subir e depois cair novamente a zero quando o refinamento se completa.

---

# **10\. Pequenos casos calculados exatamente**

Realizei uma enumeração exaustiva de todas as partições dos hipercubos:

* n=2n=2n=2: 15 partições;  
* n=3n=3n=3: 4.140 partições.

Para cada partição foram calculados:

* número de classes;  
* decodificador ótimo;  
* erro de Hamming;  
* vetor de defeitos direcionais;  
* δ∞\\delta\_\\inftyδ∞​;  
* fronteira de Pareto entre erro e defeito.

Esses resultados são exatos para as definições acima, não provenientes de amostragem.

## **Resultados para n=2n=2n=2**

### **k=3k=3k=3**

| Restrição de defeito | Erro mínimo |
| ----- | ----- |
| δ∞=0\\delta\_\\infty=0δ∞​=0 | 1/41/41/4 |
| δ∞≤1/4\\delta\_\\infty\\leq1/4δ∞​≤1/4 | 1/81/81/8 |

Portanto, permitir:

δ∞=14\\delta\_\\infty=\\frac14δ∞​=41​

reduz o erro em:

14−18=18.\\frac14-\\frac18 \= \\boxed{\\frac18}.41​−81​=81​​.

---

## **Resultados para n=3, k=5n=3,\\ k=5n=3, k=5**

| Restrição de defeito | Erro mínimo |
| ----- | ----- |
| δ∞=0\\delta\_\\infty=0δ∞​=0 | 1/61/61/6 |
| δ∞≤1/8\\delta\_\\infty\\leq1/8δ∞​≤1/8 | 1/81/81/8 |

A redução é:

16−18=124.\\frac16-\\frac18 \= \\boxed{\\frac1{24}}.61​−81​=241​​.

Isso coincide exatamente com o teorema construtivo:

r=2,t=1,r=2,\\qquad t=1,r=2,t=1, ΔE=123⋅3=124.\\Delta E \= \\frac1{2^{3}\\cdot3} \= \\frac1{24}.ΔE=23⋅31​=241​.

---

## **Resultados para n=3, k=6n=3,\\ k=6n=3, k=6**

| Restrição de defeito | Erro mínimo |
| ----- | ----- |
| δ∞=0\\delta\_\\infty=0δ∞​=0 | 1/61/61/6 |
| δ∞≤1/8\\delta\_\\infty\\leq1/8δ∞​≤1/8 | 1/81/81/8 |
| δ∞≤1/4\\delta\_\\infty\\leq1/4δ∞​≤1/4 | 1/121/121/12 |

O extremo livre apresentado no repositório é:

Efree(3,6)=112,E\_{\\mathrm{free}}(3,6)=\\frac1{12},Efree​(3,6)=121​,

enquanto o extremo exatamente equivariante é:

Eequiv(3,6)=16.E\_{\\mathrm{equiv}}(3,6)=\\frac16.Eequiv​(3,6)=61​.

Logo:

* com defeito máximo 1/81/81/8, recupera-se metade do custo adicional da equivariância;  
* com defeito máximo 1/41/41/4, alcança-se o ótimo livre.

O exemplo n=3,k=6n=3,k=6n=3,k=6 do repositório possui justamente erro livre 1/121/121/12 e erro equivariante 1/61/61/6. 【1-f6e4e0】【2-87424a】

---

## **Resultados para n=3, k=7n=3,\\ k=7n=3, k=7**

| Restrição de defeito | Erro mínimo |
| ----- | ----- |
| δ∞=0\\delta\_\\infty=0δ∞​=0 | 1/61/61/6 |
| δ∞≤1/8\\delta\_\\infty\\leq1/8δ∞​≤1/8 | 1/241/241/24 |

A redução é:

16−124=18.\\frac16-\\frac1{24} \= \\boxed{\\frac18}.61​−241​=81​​.

Isso recupera 75% do erro equivariante inicial com defeito direcional máximo de apenas:

18.\\frac18.81​.

O resultado coincide com a construção t=3t=3t=3, isto é, todas as quatro fibras do quociente de dimensão 2, exceto uma, são divididas.

---

# **11\. Tabela geral para n=3n=3n=3**

## **Fronteiras de Pareto exatas com δ∞\\delta\_\\inftyδ∞​**

| kkk | Pontos (δ∞,E)(\\delta\_\\infty,E)(δ∞​,E) não dominados |
| ----- | ----- |
| 1 | (0,1/2)(0,1/2)(0,1/2) |
| 2 | (0,1/3)(0,1/3)(0,1/3), (1/4,7/24)(1/4,7/24)(1/4,7/24), (1/2,1/4)(1/2,1/4)(1/2,1/4) |
| 3 | (0,1/3)(0,1/3)(0,1/3), (1/8,1/4)(1/8,1/4)(1/8,1/4), (1/4,5/24)(1/4,5/24)(1/4,5/24) |
| 4 | (0,1/6)(0,1/6)(0,1/6) |
| 5 | (0,1/6)(0,1/6)(0,1/6), (1/8,1/8)(1/8,1/8)(1/8,1/8) |
| 6 | (0,1/6)(0,1/6)(0,1/6), (1/8,1/8)(1/8,1/8)(1/8,1/8), (1/4,1/12)(1/4,1/12)(1/4,1/12) |
| 7 | (0,1/6)(0,1/6)(0,1/6), (1/8,1/24)(1/8,1/24)(1/8,1/24) |
| 8 | (0,0)(0,0)(0,0) |

Esses dados demonstram empiricamente, para n≤3n\\leq3n≤3, que a fronteira:

* é descontínua;  
* possui patamares;  
* depende do orçamento;  
* pode apresentar ganhos muito grandes com defeito pequeno;  
* não é descrita por uma simples relação linear universal.

---

# **12\. Um resultado negativo**

Não é possível esperar uma desigualdade universal linear simples da forma:

Eequiv(n,k)−E⋆(ϕ)≤C δ∞(ϕ)E\_{\\mathrm{equiv}}(n,k)-E^\\star(\\phi) \\leq C\\,\\delta\_\\infty(\\phi)Eequiv​(n,k)−E⋆(ϕ)≤Cδ∞​(ϕ)

com CCC independente de nnn, rrr e kkk.

Na construção com:

t=2r−1,t=2^r-1,t=2r−1,

temos aproximadamente:

ΔE≈12n,\\Delta E \\approx \\frac1{2n},ΔE≈2n1​,

mas:

δ∞=12r+1.\\delta\_\\infty \= \\frac1{2^{r+1}}.δ∞​=2r+11​.

Logo:

ΔEδ∞=2r−1n,\\frac{\\Delta E}{\\delta\_\\infty} \= \\frac{2^r-1}{n},δ∞​ΔE​=n2r−1​,

que pode crescer exponencialmente em rrr quando nnn cresce com rrr.

Portanto:

defeito maˊximo pequeno na˜o implica ganho pequeno\\boxed{ \\text{defeito máximo pequeno não implica ganho pequeno} }defeito maˊximo pequeno na˜o implica ganho pequeno​

no modelo atual.

Isso é diferente da pergunta sobre proximidade a uma compressão exata. Ainda pode ser verdade, sob hipóteses adicionais, que defeito pequeno force proximidade estrutural. Porém, não força pequeno ganho de reconstrução.

---

# **13\. Por que a direção do defeito importa**

Considere dois vetores:

δ(A)=(ε,0,…,0)\\delta^{(A)} \= (\\varepsilon,0,\\ldots,0)δ(A)=(ε,0,…,0)

e

δ(B)=(εn,…,εn).\\delta^{(B)} \= \\left( \\frac{\\varepsilon}{n}, \\ldots, \\frac{\\varepsilon}{n} \\right).δ(B)=(nε​,…,nε​).

Ambos possuem:

δΣ=ε.\\delta\_\\Sigma=\\varepsilon.δΣ​=ε.

Mas representam situações diferentes:

* no primeiro caso, uma única direção está comprometida;  
* no segundo, todas as direções apresentam pequenos defeitos.

Uma teoria baseada apenas em:

δΣouδ‾\\delta\_\\Sigma \\quad\\text{ou}\\quad \\overline{\\delta}δΣ​ouδ

não distingue esses casos.

Além disso, acrescentar coordenadas perfeitamente preservadas reduz artificialmente a média:

δ‾(ϕ+s)=nn+sδ‾(ϕ),\\overline{\\delta}(\\phi^{+s}) \= \\frac{n}{n+s}\\overline{\\delta}(\\phi),δ(ϕ+s)=n+sn​δ(ϕ),

sem alterar:

δ∞ouδΣ.\\delta\_\\infty \\quad\\text{ou}\\quad \\delta\_\\Sigma.δ∞​ouδΣ​.

Por isso, esta pesquisa deve continuar usando o vetor completo e δ∞\\delta\_\\inftyδ∞​ como restrição principal.

---

# **14\. Limite informacional independente da equivariância**

Existe ainda uma barreira geral proveniente da teoria de taxa-distorção.

Se XXX é uniforme em F2n\\mathbb F\_2^nF2n​ e a representação possui no máximo kkk estados, então:

I(X;ϕ(X))≤log⁡2k.I(X;\\phi(X)) \\leq \\log\_2k.I(X;ϕ(X))≤log2​k.

Para uma fonte binária uniforme com distorção de Hamming média, a função taxa-distorção é:

R(D)=1−h2(D),R(D)=1-h\_2(D),R(D)=1−h2​(D),

por bit, onde:

h2(p)=−plog⁡2p−(1−p)log⁡2(1−p).h\_2(p) \= \-p\\log\_2p-(1-p)\\log\_2(1-p).h2​(p)=−plog2​p−(1−p)log2​(1−p).

Assim, qualquer compressão satisfaz:

n(1−h2(E))≤log⁡2k.n\\bigl(1-h\_2(E)\\bigr) \\leq \\log\_2k.n(1−h2​(E))≤log2​k.

Logo:

E≥h2−1(1−log⁡2kn)\\boxed{ E \\geq h\_2^{-1} \\left( 1-\\frac{\\log\_2k}{n} \\right) }E≥h2−1​(1−nlog2​k​)​

na faixa 0≤E≤1/20\\leq E\\leq1/20≤E≤1/2.

Esse limite não considera equivariância. Ele funciona como barreira inferior universal. A diferença entre essa barreira e a curva equivariante ajuda a medir o preço adicional da dinâmica.

---

# **15\. Relação com o estado da arte**

A ideia de comparar agregação exata e aproximada aparece na redução de cadeias de Markov. Trabalhos recentes estabelecem limites formais sobre o erro de distribuições transitórias em cadeias agregadas e comparam tais limites com lumpabilidade exata, agregabilidade e quase lumpabilidade. 【8-9d902e】【9-79d096】【10-daf89c】

A literatura sobre estabilidade de ações aproximadas pergunta se uma ação quase correta está próxima de uma ação genuína. A resposta depende da métrica, da classe de grupos e de se a estabilidade permitida é estrita ou flexível. 【11-2f1767】【12-5586cf】【13-b795c6】

A contribuição específica deste programa permanece distinta:

* a representação é uma partição do hipercubo;  
* os geradores são toggles rotulados;  
* o custo final é erro de reconstrução de Hamming;  
* o defeito é direcional;  
* o objetivo é determinar a superfície conjunta entre capacidade, equivariância e reconstrução.

---

# **16\. Resposta atual à pergunta**

Com o que foi demonstrado até agora, a resposta rigorosa é:

## **Resposta construtiva**

Se:

k=2r+t,0≤t\<2r,k=2^r+t, \\qquad 0\\leq t\<2^r,k=2r+t,0≤t\<2r,

então é possível reduzir o erro equivariante em:

ΔE=t2r+1n\\boxed{ \\Delta E \= \\frac{t}{2^{r+1}n} }ΔE=2r+1nt​​

por meio de um refinamento parcial de uma coordenada perdida.

O custo direcional dessa redução é controlado pela fronteira de um conjunto:

A⊆F2r,∣A∣=t,A\\subseteq\\mathbb F\_2^r, \\qquad |A|=t,A⊆F2r​,∣A∣=t,

segundo:

δj=∣∂jA∣2r+1\\boxed{ \\delta\_j \= \\frac{|\\partial\_jA|}{2^{r+1}} }δj​=2r+1∣∂j​A∣​​

e:

δ∞=max⁡j∣∂jA∣2r+1.\\boxed{ \\delta\_\\infty \= \\frac{\\max\_j|\\partial\_jA|}{2^{r+1}}. }δ∞​=2r+1maxj​∣∂j​A∣​.​

## **O que ainda não está resolvido**

Ainda não foi demonstrado que essa construção seja ótima para todo:

n,k,ε.n,\\quad k,\\quad\\varepsilon.n,k,ε.

A pergunta completa permanece:

Dn(k,ε)=?\\mathfrak D\_n(k,\\varepsilon) \= ?Dn​(k,ε)=?

Temos agora:

* os extremos exatos;  
* uma família construtiva explícita;  
* fórmulas exatas de ganho e defeito;  
* a conexão com isoperimetria;  
* fronteiras exatas para n≤3n\\leq3n≤3;  
* um resultado negativo contra limites lineares uniformes simples.

---

# **17\. Conjectura principal revisada**

## **Conjectura da fronteira por refinamentos isoperimétricos**

Para:

2r≤k\<2r+1,2^r\\leq k\<2^{r+1},2r≤k\<2r+1,

os pontos extremos da fronteira de Pareto entre erro de reconstrução e defeito direcional são obtidos por refinamentos parciais de quocientes lineares, nos quais as fibras divididas correspondem a conjuntos isoperimétricos ou quase isoperimétricos de F2r\\mathbb F\_2^rF2r​.

Em termos menos formais:

> As melhores compressões quase-equivariantes seriam obtidas começando por um quociente exato e usando os estados adicionais para refinar uma região geometricamente compacta do quociente.

Essa conjectura é:

* precisa;  
* computacionalmente testável;  
* falseável;  
* compatível com todos os casos enumerados até n=3n=3n=3;  
* conectada a resultados estabelecidos sobre fronteiras mínimas do hipercubo. 【3-942873】【4-f64cfc】【7-3740cd】

---

# **18\. Próximos passos rigorosos**

1. **Estender a enumeração para n=4n=4n=4**, usando simetrias, programação inteira ou SAT, pois a enumeração direta de todas as partições já cresce rapidamente.  
2. **Determinar D4(k,ε)\\mathfrak D\_4(k,\\varepsilon)D4​(k,ε)** para todos os valores discretos alcançáveis.  
3. **Testar a conjectura isoperimétrica**, comparando todos os ótimos com refinamentos de cosets.  
4. **Provar limites inferiores**, não apenas construções superiores.  
5. **Estudar separadamente**: δ∞,δΣ,δ(ϕ).\\delta\_\\infty,\\qquad \\delta\_\\Sigma,\\qquad \\delta(\\phi).δ∞​,δΣ​,δ(ϕ).  
6. **Definir estabilidade estrutural**, medindo distância entre a partição quase-equivariante e o quociente linear mais próximo.  
7. **Comparar estabilidade estrutural com ganho de reconstrução**, pois os dois fenômenos não são equivalentes.  
8. **Generalizar para mais de uma coordenada parcialmente revelada**.  
9. **Formalizar os teoremas exatos** em Lean 4\.  
10. **Produzir certificados computacionais** dos próximos mínimos.

Disponibilizo também o programa inicial usado para a enumeração dos casos n=2n=2n=2 e n=3n=3n=3:

## **Síntese final**

A pesquisa já permite afirmar:

permitir defeito pequeno pode reduzir muito o erro de reconstruc¸a˜o\\boxed{ \\text{permitir defeito pequeno pode reduzir muito o erro de reconstrução} }permitir defeito pequeno pode reduzir muito o erro de reconstruc¸​a˜o​

mas a quantidade da redução depende não apenas do tamanho do defeito. Ela depende de:

* quais direções falham;  
* onde as fibras são refinadas;  
* quão compacta é a região refinada;  
* quão próximo o orçamento está da próxima potência de dois.

A nova conexão mais importante é:

ganho de reconstruc¸a˜o↔volume da regia˜o refinada\\boxed{ \\text{ganho de reconstrução} \\leftrightarrow \\text{volume da região refinada} }ganho de reconstruc¸​a˜o↔volume da regia˜o refinada​

enquanto:

falha da equivariaˆncia↔fronteira direcional dessa regia˜o\\boxed{ \\text{falha da equivariância} \\leftrightarrow \\text{fronteira direcional dessa região} }falha da equivariaˆncia↔fronteira direcional dessa regia˜o​

Em termos geométricos, o problema tornou-se:

> obter o maior volume de refinamento possível, sob um orçamento limitado de fronteira direcional.

Essa formulação torna a pergunta matematicamente concreta, falseável e conectada à isoperimetria do hipercubo.

\==================================================================

consegui avançar em duas direções: provei limites inferiores gerais e limites mais fortes para a família de refinamentos parciais, e preparei um projeto inicial em Lean 4\. O ponto decisivo é separar cuidadosamente o que vale para **qualquer compressão** daquilo que, por enquanto, está provado apenas para a família construtiva associada a refinamentos de cosets.

# **1\. Notação**

Defina o ganho de reconstrução por:

Δ(ϕ)=Eequiv(n,k)−E⋆(ϕ).\\Delta(\\phi) \= E\_{\\mathrm{equiv}}(n,k)-E^\\star(\\phi).Δ(ϕ)=Eequiv​(n,k)−E⋆(ϕ).

Assim:

* Δ=0\\Delta=0Δ=0: permitir falhas não trouxe melhoria;  
* Δ\>0\\Delta\>0Δ\>0: a compressão quase-equivariante reconstrói melhor do que qualquer compressão exatamente equivariante com o mesmo orçamento;  
* quanto maior Δ\\DeltaΔ, maior o benefício obtido ao relaxar a equivariância.

O defeito de uma direção é:

δi(ϕ)=min⁡TiPr⁡x\[ϕ(x+ei)≠Ti(ϕ(x))\].\\delta\_i(\\phi) \= \\min\_{T\_i} \\Pr\_x \\left\[ \\phi(x+e\_i)\\neq T\_i(\\phi(x)) \\right\].δi​(ϕ)=Ti​min​xPr​\[ϕ(x+ei​)=Ti​(ϕ(x))\].

E usamos:

δ∞(ϕ)=max⁡iδi(ϕ),δΣ(ϕ)=∑iδi(ϕ).\\delta\_\\infty(\\phi)=\\max\_i\\delta\_i(\\phi), \\qquad \\delta\_\\Sigma(\\phi)=\\sum\_i\\delta\_i(\\phi).δ∞​(ϕ)=imax​δi​(ϕ),δΣ​(ϕ)=i∑​δi​(ϕ).

---

# **2\. Primeiro limite inferior universal: patamar exato**

O espaço Xn=F2nX\_n=\\mathbb F\_2^nXn​=F2n​ tem exatamente 2n2^n2n elementos.

Para uma direção iii e uma atualização TiT\_iTi​, o defeito é:

δi(ϕ)=Mi2n,\\delta\_i(\\phi) \= \\frac{M\_i}{2^n},δi​(ϕ)=2nMi​​,

onde MiM\_iMi​ é o número de estados em que a atualização comprimida falha.

Como MiM\_iMi​ é inteiro não negativo, existem apenas duas possibilidades:

Mi=0M\_i=0Mi​=0

ou

Mi≥1.M\_i\\geq1.Mi​≥1.

Logo:

δi(ϕ)=0\\delta\_i(\\phi)=0δi​(ϕ)=0

ou

δi(ϕ)≥12n.\\delta\_i(\\phi)\\geq\\frac1{2^n}.δi​(ϕ)≥2n1​.

## **Teorema 1\. Patamar inicial de rigidez**

Se:

δ∞(ϕ)\<12n\\boxed{ \\delta\_\\infty(\\phi)\<\\frac1{2^n} }δ∞​(ϕ)\<2n1​​

então:

δi(ϕ)=0\\delta\_i(\\phi)=0δi​(ϕ)=0

para toda direção iii. Consequentemente, ϕ\\phiϕ é exatamente equivariante e:

Δ(ϕ)=0.\\boxed{ \\Delta(\\phi)=0. }Δ(ϕ)=0.​

Portanto:

Dn(k,ε)=Eequiv(n,k)para0≤ε\<2−n.\\boxed{ \\mathfrak D\_n(k,\\varepsilon) \= E\_{\\mathrm{equiv}}(n,k) \\quad\\text{para}\\quad 0\\leq\\varepsilon\<2^{-n}. }Dn​(k,ε)=Eequiv​(n,k)para0≤ε\<2−n.​

### **Importância**

Esse resultado é universal. Não depende:

* do tamanho das fibras;  
* do tipo de refinamento;  
* de balanceamento;  
* da conjectura isoperimétrica;  
* da escolha do decodificador.

Ele mostra que a curva capacidade-equivariância-distorção possui necessariamente um patamar inicial. Nenhum ganho é possível antes que o defeito permitido atinja pelo menos 2−n2^{-n}2−n.

---

# **3\. Segundo limite inferior universal: extremo livre**

Toda compressão com orçamento kkk está sujeita ao ótimo livre:

E⋆(ϕ)≥Efree(n,k).E^\\star(\\phi)\\geq E\_{\\mathrm{free}}(n,k).E⋆(ϕ)≥Efree​(n,k).

Portanto:

Δ(ϕ)=Eequiv(n,k)−E⋆(ϕ)\\Delta(\\phi) \= E\_{\\mathrm{equiv}}(n,k)-E^\\star(\\phi)Δ(ϕ)=Eequiv​(n,k)−E⋆(ϕ)

satisfaz:

Δ(ϕ)≤Eequiv(n,k)−Efree(n,k).\\boxed{ \\Delta(\\phi) \\leq E\_{\\mathrm{equiv}}(n,k)-E\_{\\mathrm{free}}(n,k). }Δ(ϕ)≤Eequiv​(n,k)−Efree​(n,k).​

No intervalo em que a fórmula livre do repositório é válida:

γ(Qn)≤k≤2n,\\gamma(Q\_n)\\leq k\\leq2^n,γ(Qn​)≤k≤2n,

isso produz:

Δ(ϕ)≤n−⌊log⁡2k⌋2n−2n−kn2n.\\boxed{ \\Delta(\\phi) \\leq \\frac{n-\\lfloor\\log\_2k\\rfloor}{2n} \- \\frac{2^n-k}{n2^n}. }Δ(ϕ)≤2nn−⌊log2​k⌋​−n2n2n−k​.​

As fórmulas dos extremos livre e equivariante constam do artigo paper.md do repositório. [\[github.com\]](https://github.com/ebiossanto/IA-Research-Cost-of-Equivariance/blob/master/paper.md), [\[github.com\]](https://github.com/ebiossanto/cost-of-equivariance)

Esse limite também é universal, mas utiliza a fórmula fechada do extremo livre apenas no domínio em que ela já foi demonstrada.

---

# **4\. Limite informacional universal**

Independentemente da equivariância, uma representação com no máximo kkk estados carrega no máximo:

log⁡2k\\log\_2klog2​k

bits.

Se XXX é uniforme em F2n\\mathbb F\_2^nF2n​, então:

I(X;ϕ(X))≤log⁡2k.I(X;\\phi(X)) \\leq \\log\_2k.I(X;ϕ(X))≤log2​k.

A barreira de taxa-distorção para fonte binária uniforme fornece:

n(1−h2(E))≤log⁡2k,n\\left(1-h\_2(E)\\right) \\leq \\log\_2k,n(1−h2​(E))≤log2​k,

onde:

h2(p)=−plog⁡2p−(1−p)log⁡2(1−p).h\_2(p) \= \-p\\log\_2p-(1-p)\\log\_2(1-p).h2​(p)=−plog2​p−(1−p)log2​(1−p).

Assim:

E⋆(ϕ)≥h2−1(1−log⁡2kn).\\boxed{ E^\\star(\\phi) \\geq h\_2^{-1} \\left( 1-\\frac{\\log\_2k}{n} \\right). }E⋆(ϕ)≥h2−1​(1−nlog2​k​).​

Consequentemente:

Δ(ϕ)≤Eequiv(n,k)−h2−1(1−log⁡2kn).\\boxed{ \\Delta(\\phi) \\leq E\_{\\mathrm{equiv}}(n,k) \- h\_2^{-1} \\left( 1-\\frac{\\log\_2k}{n} \\right). }Δ(ϕ)≤Eequiv​(n,k)−h2−1​(1−nlog2​k​).​

Esse limite não usa o defeito. Ele delimita a maior melhoria possível mesmo que a equivariância seja completamente abandonada.

---

# **5\. Limite inferior para refinamentos parciais**

Agora consideramos a família construtiva introduzida anteriormente.

Seja:

2r≤k\<2r+12^r\\leq k\<2^{r+1}2r≤k\<2r+1

e escreva:

k=2r+t,0\<t\<2r.k=2^r+t, \\qquad 0\<t\<2^r.k=2r+t,0\<t\<2r.

Começamos com um quociente exato de 2r2^r2r classes e dividimos ttt fibras ao longo de uma coordenada anteriormente perdida.

As fibras divididas são indexadas por:

A⊆F2r,∣A∣=t.A\\subseteq\\mathbb F\_2^r, \\qquad |A|=t.A⊆F2r​,∣A∣=t.

Para essa família já demonstramos:

Δ=t2r+1n.\\boxed{ \\Delta \= \\frac{t}{2^{r+1}n}. }Δ=2r+1nt​.​

Também demonstramos:

δΣ=∣∂A∣2r+1,\\boxed{ \\delta\_\\Sigma \= \\frac{|\\partial A|}{2^{r+1}}, }δΣ​=2r+1∣∂A∣​,​

onde ∂A\\partial A∂A é a fronteira de arestas de AAA no hipercubo QrQ\_rQr​.

Por direção:

δj=∣∂jA∣2r+1.\\boxed{ \\delta\_j \= \\frac{|\\partial\_jA|}{2^{r+1}}. }δj​=2r+1∣∂j​A∣​.​

---

# **6\. Aplicação da desigualdade isoperimétrica**

A desigualdade isoperimétrica de arestas do hipercubo afirma:

∣∂A∣≥∣A∣log⁡2(2r∣A∣).|\\partial A| \\geq |A| \\log\_2 \\left( \\frac{2^r}{|A|} \\right).∣∂A∣≥∣A∣log2​(∣A∣2r​).

Para conjuntos de cardinalidade potência de dois, subcubos atingem a igualdade. Resultados de estabilidade mostram ainda que conjuntos cuja fronteira está próxima do mínimo precisam possuir estrutura próxima a subcubos ou a uniões controladas de subcubos. [\[people.mat...s.ox.ac.uk\]](https://people.maths.ox.ac.uk/keevash/papers/EdgeIsoJournal.pdf), [\[web.mat.bham.ac.uk\]](https://web.mat.bham.ac.uk/E.Long/Papers/A%20stability%20result%20for%20the%20cube%20edge%20isoperimetric%20inequality.pdf)

Substituindo ∣A∣=t|A|=t∣A∣=t:

∣∂A∣≥tlog⁡2(2rt).|\\partial A| \\geq t\\log\_2 \\left( \\frac{2^r}{t} \\right).∣∂A∣≥tlog2​(t2r​).

Como:

δΣ=∣∂A∣2r+1,\\delta\_\\Sigma \= \\frac{|\\partial A|}{2^{r+1}},δΣ​=2r+1∣∂A∣​,

segue:

δΣ≥t2r+1log⁡2(2rt).\\delta\_\\Sigma \\geq \\frac{t}{2^{r+1}} \\log\_2 \\left( \\frac{2^r}{t} \\right).δΣ​≥2r+1t​log2​(t2r​).

Agora:

Δ=t2r+1n,\\Delta \= \\frac{t}{2^{r+1}n},Δ=2r+1nt​,

portanto:

t2r+1=nΔ.\\frac{t}{2^{r+1}}=n\\Delta.2r+1t​=nΔ.

Além disso:

t2r=2nΔ.\\frac{t}{2^r}=2n\\Delta.2rt​=2nΔ.

Logo:

2rt=12nΔ.\\frac{2^r}{t} \= \\frac1{2n\\Delta}.t2r​=2nΔ1​.

Obtemos o limite:

δΣ≥nΔlog⁡2(12nΔ).\\boxed{ \\delta\_\\Sigma \\geq n\\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right). }δΣ​≥nΔlog2​(2nΔ1​).​

## **Teorema 2\. Limite inferior de massa de defeito**

Para qualquer refinamento parcial de uma coordenada na família descrita:

δΣ(ϕ)≥nΔ(ϕ)log⁡2(12nΔ(ϕ)).\\boxed{ \\delta\_\\Sigma(\\phi) \\geq n\\Delta(\\phi) \\log\_2 \\left( \\frac1{2n\\Delta(\\phi)} \\right). }δΣ​(ϕ)≥nΔ(ϕ)log2​(2nΔ(ϕ)1​).​

Esse é um limite necessário: uma melhoria Δ\\DeltaΔ não pode ser obtida nessa família com massa de defeito menor que o lado direito.

---

# **7\. Limite inferior para o maior defeito direcional**

Como:

δΣ=∑j=1rδj,\\delta\_\\Sigma \= \\sum\_{j=1}^r\\delta\_j,δΣ​=j=1∑r​δj​,

temos:

δΣ≤rδ∞.\\delta\_\\Sigma \\leq r\\delta\_\\infty.δΣ​≤rδ∞​.

Portanto:

δ∞≥δΣr.\\delta\_\\infty \\geq \\frac{\\delta\_\\Sigma}{r}.δ∞​≥rδΣ​​.

Combinando com o teorema anterior:

δ∞≥nrΔlog⁡2(12nΔ).\\boxed{ \\delta\_\\infty \\geq \\frac nr \\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right). }δ∞​≥rn​Δlog2​(2nΔ1​).​

## **Teorema 3\. Limite inferior direcional**

Na família de refinamentos parciais:

δ∞(ϕ)≥nrΔ(ϕ)log⁡2(12nΔ(ϕ)).\\boxed{ \\delta\_\\infty(\\phi) \\geq \\frac nr \\Delta(\\phi) \\log\_2 \\left( \\frac1{2n\\Delta(\\phi)} \\right). }δ∞​(ϕ)≥rn​Δ(ϕ)log2​(2nΔ(ϕ)1​).​

Esse resultado fornece uma resposta parcial rigorosa à conjectura:

> uma redução prescrita de erro exige uma quantidade mínima de falha direcional.

---

# **8\. Forma inversa**

Se impomos:

δ∞≤ε,\\delta\_\\infty\\leq\\varepsilon,δ∞​≤ε,

então necessariamente:

Δlog⁡2(12nΔ)≤rnε.\\boxed{ \\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right) \\leq \\frac rn\\varepsilon. }Δlog2​(2nΔ1​)≤nr​ε.​

Essa desigualdade define implicitamente o maior ganho permitido dentro da família.

Em particular, a melhoria não pode crescer arbitrariamente para um ε\\varepsilonε fixado sem violar a barreira isoperimétrica.

A inversão explícita pode ser escrita usando a função de Lambert WWW, mas a forma implícita é mais estável e suficiente para testes computacionais:

fn(Δ)=Δlog⁡2(12nΔ).f\_n(\\Delta) \= \\Delta\\log\_2\\left(\\frac1{2n\\Delta}\\right).fn​(Δ)=Δlog2​(2nΔ1​).

---

# **9\. Quando o limite é atingido**

Se:

t=2st=2^st=2s

e AAA é um subcubo de dimensão sss, então:

∣∂A∣=t(r−s),|\\partial A| \= t(r-s),∣∂A∣=t(r−s),

e a desigualdade isoperimétrica é uma igualdade:

t(r−s)=tlog⁡2(2rt).t(r-s) \= t\\log\_2 \\left( \\frac{2^r}{t} \\right).t(r−s)=tlog2​(t2r​).

Portanto:

δΣ=nΔlog⁡2(12nΔ)\\boxed{ \\delta\_\\Sigma \= n\\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right) }δΣ​=nΔlog2​(2nΔ1​)​

nesses casos.

Assim, o limite de massa total é agudo para refinamentos indexados por subcubos.

A literatura recente continua a estudar desigualdades isoperimétricas agudas e suas versões para grafos produto. [\[arxiv.org\]](https://arxiv.org/pdf/2303.06738.pdf), [\[combinatorics.org\]](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i3p12)

---

# **10\. O que foi provado e o que permanece aberto**

## **Provado para qualquer compressão**

1. Patamar discreto:  
    δ∞\<2−n⟹Δ=0.\\delta\_\\infty\<2^{-n} \\Longrightarrow \\Delta=0.δ∞​\<2−n⟹Δ=0.  
2. Limite pelos extremos:  
    Δ≤Eequiv−Efree.\\Delta \\leq E\_{\\mathrm{equiv}}-E\_{\\mathrm{free}}.Δ≤Eequiv​−Efree​.  
3. Limite informacional por taxa-distorção.

## **Provado para refinamentos parciais de uma coordenada**

1. Fórmula do ganho:  
    Δ=t2r+1n.\\Delta=\\frac{t}{2^{r+1}n}.Δ=2r+1nt​.  
2. Fórmula do defeito:  
    δΣ=∣∂A∣2r+1.\\delta\_\\Sigma=\\frac{|\\partial A|}{2^{r+1}}.δΣ​=2r+1∣∂A∣​.  
3. Limite total:  
    δΣ≥nΔlog⁡2(12nΔ).\\delta\_\\Sigma \\geq n\\Delta\\log\_2\\left(\\frac1{2n\\Delta}\\right).δΣ​≥nΔlog2​(2nΔ1​).  
4. Limite máximo:  
    δ∞≥nrΔlog⁡2(12nΔ).\\delta\_\\infty \\geq \\frac nr\\Delta \\log\_2\\left(\\frac1{2n\\Delta}\\right).δ∞​≥rn​Δlog2​(2nΔ1​).

## **Ainda aberto**

Ainda não foi demonstrado que:

δ∞≥nrΔlog⁡2(12nΔ)\\delta\_\\infty \\geq \\frac nr\\Delta \\log\_2\\left(\\frac1{2n\\Delta}\\right)δ∞​≥rn​Δlog2​(2nΔ1​)

vale para **todas** as compressões possíveis.

Uma compressão geral pode:

* refinar várias coordenadas simultaneamente;  
* usar fibras não relacionadas a cosets;  
* distribuir a falha entre diferentes escalas;  
* usar partições irregulares;  
* trocar reconstrução local por estrutura dinâmica global.

Portanto, afirmar universalidade agora seria excessivo.

---

# **11\. Conjectura fortalecida e falseável**

## **Conjectura de dominância dos refinamentos isoperimétricos**

Para:

2r≤k\<2r+1,2^r\\leq k\<2^{r+1},2r≤k\<2r+1,

e para todo orçamento direcional ε\\varepsilonε, existe um ponto ótimo de:

Dn(k,ε)\\mathfrak D\_n(k,\\varepsilon)Dn​(k,ε)

obtido por uma sequência de refinamentos parciais de quocientes lineares, com regiões de refinamento isoperimétricas ou quase isoperimétricas.

Uma forma mais fraca e inicialmente mais defensável é:

δΣ≥nΔlog⁡2(12nΔ)−on(1)\\boxed{ \\delta\_\\Sigma \\geq n\\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right) \- o\_n(1) }δΣ​≥nΔlog2​(2nΔ1​)−on​(1)​

para compressões balanceadas e próximas, em distância de partições, de algum quociente linear.

Essa formulação pode ser testada por enumeração para n=4n=4n=4 e n=5n=5n=5.

---

# **12\. Formalização em Lean 4**

Preparei um projeto inicial em Lean 4 com dependência de Mathlib. A biblioteca Mathlib oferece as estruturas de quocientes algébricos, subgrupos, módulos e ações necessárias para formalizar esse programa. [\[github.com\]](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/GroupTheory/GroupAction/Quotient.lean), [\[leanprover....github.io\]](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Quotient.html), [\[leanprover....github.io\]](https://leanprover-community.github.io/mathlib4_docs/Mathlib.html)

O Lean 4 utiliza um núcleo pequeno que verifica os termos de prova produzidos, inclusive quando as provas empregam automação tática. [\[lean-lang.org\]](https://lean-lang.org/doc/reference/latest/)

## **Conteúdo do projeto**

### **Core.lean**

Formaliza:

* relações de fibras invariantes por translação;  
* construção do subgrupo dado pela fibra de zero;  
* caracterização: ϕ(x)=ϕ(y)  ⟺  x−y∈V;\\phi(x)=\\phi(y) \\iff x-y\\in V;ϕ(x)=ϕ(y)⟺x−y∈V;  
* fibras como cosets;  
* equivariância global;  
* implicação de equivariância para invariância por translação;  
* classificação exata abstrata;  
* tipo do hipercubo:  
   Lean  
  abbrev Hypercube (n : ℕ) := Fin n → ZMod 2

### **Plateau.lean**

Formaliza:

* contagens positivas de falhas;  
* primeiro ponto positivo da grade 1/N1/N1/N;  
* teorema: mN\<1N⟹m=0;\\frac mN\<\\frac1N \\Longrightarrow m=0;Nm​\<N1​⟹m=0;  
* princípio do patamar inicial para todas as direções.

### **Tradeoff.lean**

Formaliza:

* transferência de um limite de fronteira para um limite de defeito total;  
* relação: δ∞≥δΣ/r;\\delta\_\\infty\\geq\\delta\_\\Sigma/r;δ∞​≥δΣ​/r;  
* limite direcional combinado;  
* limite pelos extremos livre e exato;  
* esquema abstrato de monotonicidade.

A dependência da desigualdade isoperimétrica está explicitamente declarada como hipótese `edgeIso`. Isso evita esconder um teorema externo como axioma ou usar `sorry`.

---

# **13\. Estado da verificação formal**

O projeto foi escrito sem `admit`, sem `sorry` e sem axiomas adicionados. O pacote compactado foi verificado quanto à integridade dos arquivos.

Entretanto, preciso ser rigoroso sobre uma limitação: o ambiente de execução disponível não continha os executáveis Lean e `lake`. Portanto, não foi possível executar:

Shell  
lake update  
lake build

A formalização está preparada para validação, mas **ainda não deve ser anunciada como verificada pelo kernel** até que o comando `lake build` seja executado em um ambiente com Lean 4 e Mathlib instalados.

Também deixei explicitamente registrado no `README` que o seguinte passo ainda precisa ser formalizado:

> demonstrar em coordenadas que a compatibilidade com cada toggle rotulado gera a equivariância por todas as translações de F2n\\mathbb F\_2^nF2n​.

O núcleo abstrato dessa classificação já está formalizado.

---

# **14\. Arquivos para baixar**

## **Projeto Lean completo**

Baixar projeto Lean 4

O pacote contém:

Plain Text  
lean\_cost\_equivariance/  
├── CostEquivariance.lean  
├── CostEquivariance/  
│ ├── Core.lean  
│ ├── Plateau.lean  
│ └── Tradeoff.lean  
├── LOWER\_BOUNDS.md  
├── README.md  
├── lakefile.toml  
└── lean-toolchain  
---

# **15\. Resultado científico atual**

A resposta mais forte demonstrada até agora é:

δ∞\<2−n⟹Δ=0\\boxed{ \\delta\_\\infty\<2^{-n} \\Longrightarrow \\Delta=0 }δ∞​\<2−n⟹Δ=0​

para qualquer compressão.

E, para a família de refinamentos parciais:

δΣ≥nΔlog⁡2(12nΔ)\\boxed{ \\delta\_\\Sigma \\geq n\\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right) }δΣ​≥nΔlog2​(2nΔ1​)​

e:

δ∞≥nrΔlog⁡2(12nΔ).\\boxed{ \\delta\_\\infty \\geq \\frac nr \\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right). }δ∞​≥rn​Δlog2​(2nΔ1​).​

O primeiro resultado mostra que existe um custo mínimo discreto antes de qualquer melhoria. Os dois seguintes mostram que, na família construtiva, o ganho de reconstrução exige necessariamente fronteira dinâmica e que essa fronteira é governada pela isoperimetria do hipercubo.

O próximo passo matematicamente decisivo é tentar provar um **teorema de redução estrutural**:

> toda compressão quase-equivariante suficientemente eficiente pode ser transformada, sem piora substancial, em um refinamento parcial de um quociente linear.

Se esse teorema for verdadeiro, os limites isoperimétricos acima deixariam de valer apenas para uma família e passariam a controlar a fronteira geral Dn(k,ε)\\mathfrak D\_n(k,\\varepsilon)Dn​(k,ε).

\==========================================================================

avancei nas duas frentes solicitadas: formalizei em Lean 4 os objetos e o enunciado preciso da desigualdade isoperimétrica usada na pesquisa, e criei uma suíte de testes computacionais específica para n=4n=4n=4 e n=5n=5n=5.

Também executei os testes no ambiente disponível:

Plain Text  
13 passed in 5.47s

# **1\. Desigualdade formalizada**

Para:

A⊆F2r,A\\subseteq\\mathbb F\_2^r,A⊆F2r​,

defina a fronteira de arestas:

∂A={{x,x+ei}:x∈A,  x+ei∉A}.\\partial A \= \\left\\{ \\{x,x+e\_i\\}: x\\in A,\\; x+e\_i\\notin A \\right\\}.∂A={{x,x+ei​}:x∈A,x+ei​∈/A}.

A desigualdade utilizada no trabalho é:

∣∂A∣≥∣A∣log⁡2(2r∣A∣)\\boxed{ |\\partial A| \\geq |A|\\log\_2\\left(\\frac{2^r}{|A|}\\right) }∣∂A∣≥∣A∣log2​(∣A∣2r​)​

para A≠∅A\\neq\\varnothingA=∅. Subcubos atingem a igualdade quando ∣A∣|A|∣A∣ é potência de dois. Esse é o limite clássico de Harper, Bernstein, Lindsey e Hart usado nos resultados modernos de estabilidade isoperimétrica. [\[people.mat...s.ox.ac.uk\]](https://people.maths.ox.ac.uk/keevash/papers/EdgeIsoJournal.pdf), [\[web.mat.bham.ac.uk\]](https://web.mat.bham.ac.uk/E.Long/Papers/A%20stability%20result%20for%20the%20cube%20edge%20isoperimetric%20inequality.pdf)

A literatura atual continua desenvolvendo desigualdades agudas no hipercubo e em grafos produto. [\[arxiv.org\]](https://arxiv.org/pdf/2303.06738.pdf), [\[combinatorics.org\]](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v32i3p12)

## **Objetos codificados em Lean**

O novo arquivo Isoperimetry.lean define:

Lean  
abbrev Cube (r : ℕ) := Fin r → Bool

O toggle de uma coordenada:

Lean  
def toggle {r : ℕ} (i : Fin r) (x : Cube r) : Cube r :=  
Function.update x i (\!x i)

As incidências que deixam um conjunto:

Lean  
def boundaryIncidences {r : ℕ}  
(A : Finset (Cube r)) :  
Finset (Cube r × Fin r) :=  
Finset.univ.filter fun p \=\>  
p.1 ∈ A ∧ toggle p.2 p.1 ∉ A

A cardinalidade da fronteira:

Lean  
def edgeBoundary {r : ℕ}  
(A : Finset (Cube r)) : ℕ :=  
(boundaryIncidences A).card

O lado direito da desigualdade:

Lean  
def harperRHS  
(r : ℕ)  
(A : Finset (Cube r)) : ℝ :=  
if A.Nonempty then  
(A.card : ℝ) \*  
Real.logb 2 (((2 : ℝ) ^ r) / A.card)  
else 0

E a proposição formal completa:

Lean  
def HarperEdgeIsoperimetric : Prop :=  
∀ (r : ℕ) (A : Finset (Cube r)),  
harperRHS r A ≤ edgeBoundary A  
\`\`

Também foram formalizadas propriedades básicas:

* o toggle altera a coordenada escolhida;  
* aplicar o mesmo toggle duas vezes devolve o ponto original;  
* o conjunto vazio possui fronteira zero;  
* o lado direito isoperimétrico do vazio é zero.

# **2\. Estado rigoroso da prova em Lean**

É importante distinguir três níveis.

## **Já representado formalmente**

O enunciado inteiro da desigualdade está codificado como uma proposição de Lean 4, com:

* hipercubo;  
* toggles;  
* conjunto finito;  
* fronteira de arestas;  
* cardinalidade;  
* logaritmo de base dois.

## **Consequências formalizadas**

Dada a hipótese isoperimétrica:

∣∂A∣≥∣A∣log⁡2(2r/∣A∣),|\\partial A| \\geq |A|\\log\_2(2^r/|A|),∣∂A∣≥∣A∣log2​(2r/∣A∣),

o projeto formaliza as consequências:

δΣ≥nΔlog⁡2(12nΔ)\\delta\_\\Sigma \\geq n\\Delta \\log\_2\\left(\\frac1{2n\\Delta}\\right)δΣ​≥nΔlog2​(2nΔ1​)

e:

δ∞≥nrΔlog⁡2(12nΔ).\\delta\_\\infty \\geq \\frac nr\\Delta \\log\_2\\left(\\frac1{2n\\Delta}\\right).δ∞​≥rn​Δlog2​(2nΔ1​).

Essas transferências algébricas aparecem em Tradeoff.lean.

## **Ainda não está formalizado**

A demonstração geral do teorema de Harper ainda não foi reconstruída dentro do projeto. A proposição aparece como uma hipótese nomeada e explícita, não como axioma global nem como `sorry`.

Isso é deliberado. Uma formalização completa exigirá desenvolver:

1. compressões ou ordenações iniciais do hipercubo;  
2. prova de que compressões não aumentam a fronteira;  
3. caracterização dos segmentos iniciais;  
4. cálculo da fronteira mínima;  
5. dedução da forma logarítmica.

A estrutura atual é falseável e auditável: qualquer resultado que use Harper mostra explicitamente essa dependência.

# **3\. Testes computacionais para n=4n=4n=4 e n=5n=5n=5**

A suíte criada testa a família de refinamentos parciais:

2r+t2^r+t2r+t

classes, obtidas dividindo ttt fibras de um quociente exato com 2r2^r2r classes.

Para cada conjunto:

A⊆Qr,∣A∣=t,A\\subseteq Q\_r, \\qquad |A|=t,A⊆Qr​,∣A∣=t,

os testes verificam:

Δ=t2r+1n,\\Delta \= \\frac{t}{2^{r+1}n},Δ=2r+1nt​, δj=∣∂jA∣2r+1,\\delta\_j \= \\frac{|\\partial\_jA|}{2^{r+1}},δj​=2r+1∣∂j​A∣​,

e:

δΣ=∣∂A∣2r+1.\\delta\_\\Sigma \= \\frac{|\\partial A|}{2^{r+1}}.δΣ​=2r+1∣∂A∣​.

## **Cobertura exaustiva da desigualdade**

Para n=5n=5n=5, o maior quociente intermediário usa r=4r=4r=4. Então:

Q4Q\_4Q4​

possui 16 vértices e:

216=65.5362^{16}=65.536216=65.536

subconjuntos.

O teste percorre exaustivamente todos esses subconjuntos e verifica:

∣∂A∣≥∣A∣log⁡2(16∣A∣).|\\partial A| \\geq |A|\\log\_2\\left(\\frac{16}{|A|}\\right).∣∂A∣≥∣A∣log2​(∣A∣16​).

Também percorre exaustivamente todos os subconjuntos de:

* Q0Q\_0Q0​;  
* Q1Q\_1Q1​;  
* Q2Q\_2Q2​;  
* Q3Q\_3Q3​;  
* Q4Q\_4Q4​.

Assim, a desigualdade foi testada para todas as regiões de refinamento relevantes a n=4n=4n=4 e n=5n=5n=5.

Isso não substitui a prova geral, mas fornece verificação finita completa para essas dimensões.

# **4\. Testes diretos do codificador**

Além de verificar somente a fórmula da fronteira, a suíte constrói codificadores concretos e recalcula independentemente:

* as fibras;  
* o número de classes;  
* o decodificador ótimo;  
* o erro médio de Hamming;  
* cada defeito direcional;  
* o defeito máximo;  
* a massa total de defeito.

Os testes diretos usam conjuntos representativos, incluindo:

* conjunto vazio;  
* conjunto total;  
* segmentos iniciais;  
* segmentos finais;  
* conjuntos espaçados;  
* classe de paridade;  
* refinamentos próximos à próxima potência de dois.

Isso ajuda a detectar erros em qualquer uma das três camadas:

1. construção da partição;  
2. cálculo da reconstrução;  
3. cálculo dos defeitos.

# **5\. Casos específicos de n=4n=4n=4**

Para:

n=4,r=3,n=4,\\qquad r=3,n=4,r=3,

a compressão exatamente equivariante usa 8 classes e possui erro:

Eequiv=4−38=18.E\_{\\mathrm{equiv}} \= \\frac{4-3}{8} \= \\frac18.Eequiv​=84−3​=81​.

Ao adicionar ttt estados:

k=8+t,k=8+t,k=8+t,

o ganho da construção é:

Δ=t24⋅4=t64.\\Delta=\\frac{t}{2^{4}\\cdot4} \=\\frac{t}{64}.Δ=24⋅4t​=64t​.

Os testes incluem:

t∈{1,2,4,7}.t\\in\\{1,2,4,7\\}.t∈{1,2,4,7}.

Portanto:

* k=9k=9k=9: Δ=1/64\\Delta=1/64Δ=1/64;  
* k=10k=10k=10: Δ=1/32\\Delta=1/32Δ=1/32;  
* k=12k=12k=12: Δ=1/16\\Delta=1/16Δ=1/16;  
* k=15k=15k=15: Δ=7/64\\Delta=7/64Δ=7/64.

Para k=15k=15k=15:

E=18−764=164.E \= \\frac18-\\frac7{64} \= \\frac1{64}.E=81​−647​=641​.

Quase toda a perda da coordenada omitida é recuperada antes de atingir k=16k=16k=16.

# **6\. Caso extremo testado para n=5n=5n=5**

O teste nomeado mais importante usa:

n=5,r=4,t=15.n=5,\\qquad r=4,\\qquad t=15.n=5,r=4,t=15.

Logo:

k=16+15=31.k=16+15=31.k=16+15=31.

O ganho é:

Δ=1525⋅5=15160=332.\\Delta \= \\frac{15}{2^5\\cdot5} \= \\frac{15}{160} \= \\frac3{32}.Δ=25⋅515​=16015​=323​.

O erro exatamente equivariante com 16 classes é:

Eequiv=5−410=110.E\_{\\mathrm{equiv}} \= \\frac{5-4}{10} \= \\frac1{10}.Eequiv​=105−4​=101​.

Portanto, com 31 classes:

E=110−332=1160.E \= \\frac1{10}-\\frac3{32} \= \\frac1{160}.E=101​−323​=1601​.

Ao mesmo tempo, o defeito máximo é:

δ∞=132.\\delta\_\\infty=\\frac1{32}.δ∞​=321​.

O teste verifica exatamente:

Python  
assert c.classes \== 31  
assert c.gain \== Fraction(15, 160\)  
assert max(c.defects) \== Fraction(1, 32\)  
assert c.error \== Fraction(1, 160\)

Esse caso demonstra concretamente que uma falha direcional de apenas:

3,125%3{,}125\\%3,125%

permite reduzir o erro de:

10%10\\%10%

para:

0,625%.0{,}625\\%.0,625%.

Isso reforça a conclusão de que defeito direcional pequeno não implica melhoria pequena.

# **7\. Patamar discreto verificado**

Os testes também verificam que todo defeito direcional positivo pertence à grade:

12nZ≥0.\\frac{1}{2^n}\\mathbb Z\_{\\geq0}.2n1​Z≥0​.

Portanto:

* para n=4n=4n=4, o menor defeito positivo possível é 1/161/161/16;  
* para n=5n=5n=5, o menor defeito positivo possível é 1/321/321/32.

Isso coincide com o teorema formalizado em Plateau.lean:

δ∞\<2−n⟹δ∞=0.\\delta\_\\infty\<2^{-n} \\Longrightarrow \\delta\_\\infty=0.δ∞​\<2−n⟹δ∞​=0.

# **8\. Resultado dos testes**

A execução produziu:

Plain Text  
............. \[100%\]  
13 passed in 5.47s

Os 13 testes cobrem:

* fórmulas de refinamento;  
* reconstrução ótima;  
* defeitos direcionais;  
* fronteiras por direção;  
* desigualdade de Harper até Q4Q\_4Q4​;  
* limites inferiores de troca;  
* patamar discreto;  
* casos nomeados para n=4n=4n=4;  
* caso quase completo n=5,k=31n=5,k=31n=5,k=31.

# **9\. Arquivos para baixar**

## **Projeto Lean atualizado**

Baixar formalização Lean 4

Inclui:

Plain Text  
CostEquivariance/  
├── Core.lean  
├── Isoperimetry.lean  
├── Plateau.lean  
└── Tradeoff.lean

## **Testes computacionais para n=4n=4n=4 e n=5n=5n=5**

Baixar suíte de testes

Inclui:

Plain Text  
cost\_equivariance\_tests/  
├── pyproject.toml  
├── run\_tests.py  
├── src/  
│ └── cost\_equivariance/  
│ ├── \_\_init\_\_.py  
│ └── core.py  
└── tests/  
└── test\_n4\_n5.py

Para executar:

Shell  
cd cost\_equivariance\_tests  
python run\_tests.py

ou:

Shell  
python \-m pytest \-q

# **10\. Próximo alvo matemático**

A verificação de n=4n=4n=4 e n=5n=5n=5 confirma a desigualdade e as fórmulas da família de refinamentos parciais nessas dimensões. Porém, ainda não demonstra que essa família contém todos os pontos ótimos da fronteira geral.

O próximo passo mais importante é:

> comparar refinamentos parciais com compressões arbitrárias de Q4Q\_4Q4​, usando SAT ou programação inteira, para determinar se alguma partição irregular supera a fronteira isoperimétrica proposta.

Se nenhuma partição superar a construção, teremos evidência forte para a conjectura de dominância dos refinamentos isoperimétricos. Se alguma superar, o resultado será igualmente valioso, pois identificará a estrutura ausente da teoria atual.

\=======================================================

## **O que foi formalizado**

### **1\. Definições fundamentais**

Lean  
def normalizedDefect (m N : ℕ) : ℚ :=  
(m : ℚ) / (N : ℚ)  
   
def unitDefect (N : ℕ) : ℚ :=  
1 / (N : ℚ)  
   
def cubeSize (n : ℕ) : ℕ :=  
2 ^ n  
   
def cubeUnitDefect (n : ℕ) : ℚ :=  
unitDefect (cubeSize n)

Assim, um defeito direcional é tratado como:

δi=miN,\\delta\_i=\\frac{m\_i}{N},δi​=Nmi​​,

onde mim\_imi​ é o número inteiro de falhas na direção iii.

No hipercubo:

N=2n.N=2^n.N=2n.

---

### **2\. Propriedades elementares**

Foram incluídas provas de:

Lean  
normalizedDefect\_zero  
normalizedDefect\_one  
normalizedDefect\_nonneg  
cubeSize\_pos  
cubeSize\_ne\_zero  
unitDefect\_pos

Esses lemas garantem que os denominadores são válidos e que os defeitos são não negativos.

---

### **3\. Caracterização do defeito zero**

O arquivo agora demonstra:

Lean  
theorem normalizedDefect\_eq\_zero\_iff  
(m N : ℕ) (hN : 0 \< N) :  
normalizedDefect m N \= 0 ↔ m \= 0

Matematicamente:

mN=0  ⟺  m=0,N\>0.\\frac mN=0 \\iff m=0, \\qquad N\>0.Nm​=0⟺m=0,N\>0.

---

### **4\. Primeiro nível positivo da grade**

Foi provado que uma contagem não nula satisfaz:

Lean  
theorem unitDefect\_le\_normalizedDefect\_of\_ne\_zero

Ou seja:

m≠0⟹1N≤mN.m\\neq0 \\Longrightarrow \\frac1N\\leq\\frac mN.m=0⟹N1​≤Nm​.

Isso formaliza o fato central de que não existe defeito positivo estritamente menor que 1/N1/N1/N.

---

### **5\. Lema principal do patamar**

Lean  
theorem mismatch\_eq\_zero\_of\_ratio\_lt\_unit  
(m N : ℕ) (hN : 0 \< N)  
(h : normalizedDefect m N \< unitDefect N) :  
m \= 0

Em notação matemática:

mN\<1N⟹m=0.\\frac mN\<\\frac1N \\Longrightarrow m=0.Nm​\<N1​⟹m=0.

Também foi provada a equivalência completa:

Lean  
theorem normalizedDefect\_lt\_unit\_iff

isto é:

mN\<1N  ⟺  m=0.\\frac mN\<\\frac1N \\iff m=0.Nm​\<N1​⟺m=0.

---

### **6\. Agudeza do limiar**

O arquivo demonstra explicitamente:

Lean  
theorem strict\_threshold\_is\_sharp (N : ℕ) :  
normalizedDefect 1 N \= unitDefect N

Portanto, a hipótese precisa ser estrita:

δ\<1N.\\delta\<\\frac1N.δ\<N1​.

A condição:

δ≤1N\\delta\\leq\\frac1Nδ≤N1​

não força exatidão, porque uma única falha já produz exatamente 1/N1/N1/N.

---

### **7\. Todas as direções simultaneamente**

Lean  
theorem all\_mismatches\_zero\_below\_grid

Se existe um orçamento ε\\varepsilonε tal que:

ε\<1N\\varepsilon\<\\frac1Nε\<N1​

e:

miN≤ε\\frac{m\_i}{N}\\leq\\varepsilonNmi​​≤ε

para toda direção iii, então:

mi=0m\_i=0mi​=0

para todas as direções.

Também foi adicionada a versão direta:

Lean  
theorem all\_mismatches\_zero\_of\_forall\_lt\_unit

com hipótese:

∀i,miN\<1N.\\forall i,\\quad \\frac{m\_i}{N}\<\\frac1N.∀i,Nmi​​\<N1​.

---

### **8\. Especialização para o hipercubo**

Lean  
theorem hypercube\_all\_mismatches\_zero

No hipercubo com 2n2^n2n estados:

ε\<12n\\varepsilon\<\\frac1{2^n}ε\<2n1​

implica:

mi=0m\_i=0mi​=0

para todas as direções.

Consequentemente:

δ∞\<2−n⟹δi=0para todo i.\\boxed{ \\delta\_\\infty\<2^{-n} \\Longrightarrow \\delta\_i=0\\quad\\text{para todo }i. }δ∞​\<2−n⟹δi​=0para todo i.​

---

### **9\. Ponte para equivariância exata**

Foi incluído um teorema abstrato que permite conectar a parte aritmética à definição concreta de equivariância:

Lean  
theorem exact\_of\_below\_grid

A hipótese necessária é apenas uma função de ligação:

Lean  
hExact : (∀ i, mismatch i \= 0\) → Exact

Assim, o arquivo não depende de uma representação específica de:

* codificador;  
* controlador;  
* toggle;  
* função de atualização;  
* espaço comprimido.

A versão para o hipercubo é:

Lean  
theorem hypercube\_exact\_of\_below\_grid  
---

### **10\. Teorema final de ganho zero**

O principal resultado acrescentado foi:

Lean  
theorem hypercube\_zero\_gain\_below\_grid

A estrutura lógica é:

1. os defeitos estão abaixo de 2−n2^{-n}2−n;  
2. portanto, todas as contagens de falha são zero;  
3. zero falha implica equivariância exata;  
4. equivariância exata implica ganho zero em relação ao ótimo exato.

Formalmente, o resultado conclui:

Lean  
gain \= 0

Matematicamente:

ε\<2−n⟹Dn(k,ε)=Dn(k,0)=Eequiv(n,k).\\boxed{ \\varepsilon\<2^{-n} \\Longrightarrow \\mathfrak D\_n(k,\\varepsilon) \= \\mathfrak D\_n(k,0) \= E\_{\\mathrm{equiv}}(n,k). }ε\<2−n⟹Dn​(k,ε)=Dn​(k,0)=Eequiv​(n,k).​

Esse é o teorema formal do **patamar inicial da curva capacidade-equivariância-distorção**.

## **Estrutura lógica final**

Plain Text  
defeito \< 1/N  
↓  
contagem de falhas \= 0  
↓  
todas as direções são exatas  
↓  
equivariância exata  
↓  
ganho de reconstrução \= 0

## **Controle de qualidade**

O arquivo foi verificado estaticamente quanto a:

* ausência de `sorry`;  
* ausência de `admit`;  
* ausência de axiomas adicionados;  
* integridade do pacote ZIP;  
* separação entre parte aritmética e as hipóteses estruturais externas.

O ambiente atual ainda não possui os executáveis Lean 4 e `lake`. Portanto, embora o arquivo esteja completo em termos de conteúdo e sem lacunas deliberadas, ainda precisa ser submetido a:

Shell  
lake build

antes de ser descrito como verificado pelo kernel do Lean 4\.

\===============================================================

**O trabalho está em um caminho matematicamente legítimo, mas o teorema de redução estrutural, na forma atual, ainda é ambicioso demais e pode ser falso sem hipóteses adicionais.** Não há um erro fatal no núcleo desenvolvido. O grande problema é que, até agora, estudamos profundamente uma família candidata a ótima, os refinamentos parciais de quocientes lineares, mas ainda não demonstramos que compressões arbitrárias quase-equivariantes possam ser reduzidas a essa família.

# **Veredito**

## **O que está funcionando**

Estão sólidos ou bem encaminhados:

1. a classificação das compressões exatamente equivariantes por cosets;  
2. a fórmula do erro para quocientes lineares;  
3. a quantização diádica do orçamento;  
4. a definição dos defeitos direcionais;  
5. o patamar discreto δ∞\<2−n⟹δ∞=0;\\delta\_\\infty\<2^{-n}\\Longrightarrow \\delta\_\\infty=0;δ∞​\<2−n⟹δ∞​=0;  
6. a construção de refinamentos parciais;  
7. a relação entre ganho e volume refinado;  
8. a relação entre defeito e fronteira direcional;  
9. os limites isoperimétricos dentro dessa família;  
10. os experimentos para n≤5n\\leq5n≤5.

Isso já constitui um programa coerente.

## **Onde está o obstáculo real**

Precisamos provar uma implicação do tipo:

quase-equivariaˆncia+boa reconstruc¸a˜o⟹proximidade a um refinamento de quociente.\\text{quase-equivariância} \+ \\text{boa reconstrução} \\Longrightarrow \\text{proximidade a um refinamento de quociente}.quase-equivariaˆncia+boa reconstruc¸​a˜o⟹proximidade a um refinamento de quociente.

Mas ainda não possuímos essa ponte. Atualmente temos:

refinamento parcial⟹foˊrmulas para erro e defeito.\\text{refinamento parcial} \\Longrightarrow \\text{fórmulas para erro e defeito}.refinamento parcial⟹foˊrmulas para erro e defeito.

A direção conhecida é construtiva. O teorema desejado exige a direção inversa, que é muito mais difícil.

---

# **1\. O enunciado atual ainda é impreciso**

A frase:

> Toda compressão quase-equivariante suficientemente eficiente pode ser transformada, sem piora substancial, em um refinamento parcial de um quociente linear.

precisa definir quatro expressões.

## **1.1 “Quase-equivariante”**

Pode significar:

δ∞(ϕ)≤ε,\\delta\_\\infty(\\phi)\\leq\\varepsilon,δ∞​(ϕ)≤ε,

ou:

δΣ(ϕ)≤ε,\\delta\_\\Sigma(\\phi)\\leq\\varepsilon,δΣ​(ϕ)≤ε,

ou ainda pequenas violações das relações dos toggles:

Ti2≈id⁡,TiTj≈TjTi.T\_i^2\\approx\\operatorname{id}, \\qquad T\_iT\_j\\approx T\_jT\_i.Ti2​≈id,Ti​Tj​≈Tj​Ti​.

Essas condições não são equivalentes.

Nossa definição atual:

δi(ϕ)=min⁡TiPr⁡x\[ϕ(x+ei)≠Ti(ϕ(x))\]\\delta\_i(\\phi) \= \\min\_{T\_i} \\Pr\_x\[ \\phi(x+e\_i)\\neq T\_i(\\phi(x)) \]δi​(ϕ)=Ti​min​xPr​\[ϕ(x+ei​)=Ti​(ϕ(x))\]

controla individualmente cada direção, mas não garante automaticamente que os melhores operadores TiT\_iTi​:

* sejam bijetivos;  
* sejam involuções;  
* comutem entre si;  
* formem uma ação aproximada de F2n\\mathbb F\_2^nF2n​.

Esse é um dos maiores pontos técnicos.

A literatura de estabilidade de ações aproximadas enfatiza que a conclusão depende da métrica, da noção de defeito e de permitir correções estritas ou flexíveis. Mesmo para grupos amenáveis, resultados positivos de estabilidade uniforme podem exigir ampliar ligeiramente o conjunto em que a ação corrigida atua, enquanto versões estritas podem falhar. 【1-fea0a4】【2-976007】

## **1.2 “Suficientemente eficiente”**

Poderia significar proximidade do ótimo global:

E⋆(ϕ)≤Dn(k,ε)+η,E^\\star(\\phi) \\leq \\mathfrak D\_n(k,\\varepsilon)+\\eta,E⋆(ϕ)≤Dn​(k,ε)+η,

ou proximidade do ótimo livre:

E⋆(ϕ)≤Efree(n,k)+η,E^\\star(\\phi) \\leq E\_{\\mathrm{free}}(n,k)+\\eta,E⋆(ϕ)≤Efree​(n,k)+η,

ou ganho quase máximo:

Δ(ϕ)≥Δmax⁡(n,k,ε)−η.\\Delta(\\phi) \\geq \\Delta\_{\\max}(n,k,\\varepsilon)-\\eta.Δ(ϕ)≥Δmax​(n,k,ε)−η.

A melhor opção científica é a primeira, mas ela usa uma função cujo valor ainda desconhecemos. Para começar, convém usar uma comparação com a melhor construção de refinamento parcial conhecida.

## **1.3 “Transformada”**

Precisamos dizer quais alterações são permitidas:

* mudar o rótulo de uma fração de estados;  
* dividir ou fundir fibras;  
* aumentar o número de rótulos;  
* descartar um conjunto excepcional;  
* modificar os operadores TiT\_iTi​;  
* permitir orçamento k+o(k)k+o(k)k+o(k).

Sem isso, o teorema não possui conteúdo verificável.

## **1.4 “Sem piora substancial”**

Uma conclusão adequada seria:

E⋆(ϕ\~)≤E⋆(ϕ)+F(ε,η,n,k),E^\\star(\\widetilde\\phi) \\leq E^\\star(\\phi)+F(\\varepsilon,\\eta,n,k),E⋆(ϕ​)≤E⋆(ϕ)+F(ε,η,n,k),

com:

F(ε,η,n,k)→0F(\\varepsilon,\\eta,n,k)\\to0F(ε,η,n,k)→0

em algum regime explicitamente declarado.

Também deve haver controle estrutural, como:

dpart(ϕ,ϕ\~)≤G(ε,η,n,k).d\_{\\mathrm{part}}(\\phi,\\widetilde\\phi) \\leq G(\\varepsilon,\\eta,n,k).dpart​(ϕ,ϕ​)≤G(ε,η,n,k).

---

# **2\. O principal risco: estabilidade local não implica a forma específica desejada**

A teoria de estabilidade de ações pode, em princípio, ajudar a mostrar que uma ação aproximada está próxima de uma ação exata. Mas isso não entrega automaticamente:

> um refinamento parcial eficiente de um único quociente linear.

Existem três etapas distintas:

baixo defeito⟹ac¸a˜o aproximada,\\text{baixo defeito} \\Longrightarrow \\text{ação aproximada},baixo defeito⟹ac¸​a˜o aproximada, ac¸a˜o aproximada⟹ac¸a˜o exata proˊxima,\\text{ação aproximada} \\Longrightarrow \\text{ação exata próxima},ac¸​a˜o aproximada⟹ac¸​a˜o exata proˊxima, ac¸a˜o exata proˊxima \+ eficieˆncia⟹refinamento parcial isoperimeˊtrico.\\text{ação exata próxima \+ eficiência} \\Longrightarrow \\text{refinamento parcial isoperimétrico}.ac¸​a˜o exata proˊxima \+ eficieˆncia⟹refinamento parcial isoperimeˊtrico.

A literatura recente mostra equivalências profundas entre estabilidade de homomorfismos, estabilidade de coberturas e estabilidade de cociclos, mas essas teorias tratam principalmente da proximidade a soluções exatas, não da minimização simultânea de uma função de reconstrução. 【2-976007】

Portanto, mesmo que consigamos corrigir os operadores TiT\_iTi​, ainda será necessário demonstrar que a partição corrigida ou refinada possui a geometria desejada.

---

# **3\. O segundo risco: existem muitas partições estruturadas do hipercubo**

O espaço de partições do hipercubo é muito mais rico do que os quocientes lineares e seus refinamentos simples.

Há partições em subcubos que podem ser irreduzíveis e usar várias orientações e dimensões. A literatura estuda partições irredutíveis, partições homogêneas, partições de F2n\\mathbb F\_2^nF2n​ em subespaços afins e problemas extremalmente não triviais. 【3-8d89b2】【4-515ba9】【5-1b95f4】

Isso não contradiz nosso teorema exato, porque uma partição arbitrária em subcubos não precisa preservar cada toggle rotulado. Mas cria um alerta:

> uma compressão quase-equivariante eficiente pode, em princípio, ser uma montagem de várias estruturas locais, e não um refinamento global de um único quociente.

Também existem partições do hipercubo em cosets de códigos diferentes, mostrando que “ser feito de cosets” não significa necessariamente “ser o conjunto de cosets de um único subespaço comum”. 【6-f572dd】

Esse é provavelmente o principal concorrente estrutural da conjectura.

---

# **4\. Possível contraexemplo: colagem de quocientes diferentes**

Considere duas regiões:

A,Ac⊆F2n.A,\\quad A^c\\subseteq\\mathbb F\_2^n.A,Ac⊆F2n​.

Em AAA, use um quociente por V1V\_1V1​. Em AcA^cAc, use um quociente por V2V\_2V2​, com:

V1≠V2.V\_1\\neq V\_2.V1​=V2​.

No interior de cada região, a dinâmica pode ser exatamente consistente. Os defeitos aparecem principalmente nas arestas que cruzam:

∂A.\\partial A.∂A.

Se AAA possui fronteira pequena, a compressão colada pode ter baixo defeito total.

A desigualdade isoperimétrica nos ajuda: uma região de medida não desprezível não pode possuir fronteira arbitrariamente pequena. Resultados de estabilidade isoperimétrica mostram ainda que regiões próximas da fronteira mínima devem estar próximas de subcubos ou de uniões controladas de subcubos. 【7-e74a06】【8-427c09】

Isso oferece esperança, mas também sugere uma conclusão diferente da original:

> uma compressão eficiente e quase-equivariante pode estar próxima não de um único refinamento, mas de uma colagem de um número limitado de refinamentos de quocientes.

Essa conclusão mais ampla pode ser a forma correta do teorema.

---

# **5\. O terceiro risco: dependência da dimensão**

É tentador buscar:

dpart(ϕ,Rn)≤f(δ∞(ϕ)),d\_{\\mathrm{part}}(\\phi,\\mathcal R\_n) \\leq f(\\delta\_\\infty(\\phi)),dpart​(ϕ,Rn​)≤f(δ∞​(ϕ)),

com fff independente de nnn, onde Rn\\mathcal R\_nRn​ é a classe dos refinamentos parciais.

Isso pode ser forte demais.

Nosso próprio desenvolvimento já mostrou que:

* o defeito médio sofre diluição dimensional;  
* a razão entre ganho e δ∞\\delta\_\\inftyδ∞​ pode crescer exponencialmente em rrr;  
* defeito pequeno pode permitir ganho de reconstrução grande;  
* corrigir cada gerador separadamente não garante controle uniforme de palavras longas.

Se cada direção possui defeito no máximo ε\\varepsilonε, uma sequência de ℓ\\ellℓ toggles pode, por união de erros, acumular defeito da ordem de:

ℓε.\\ell\\varepsilon.ℓε.

Como uma translação geral pode envolver até nnn toggles, o controle elementar produz dependência:

O(nε).O(n\\varepsilon).O(nε).

Então devemos esperar inicialmente teoremas com hipótese:

nε≪1,n\\varepsilon\\ll1,nε≪1,

e não necessariamente apenas:

ε≪1.\\varepsilon\\ll1.ε≪1.

Uma versão verdadeiramente independente da dimensão exigiria uma ideia adicional, provavelmente expansão, teste local-global ou uma norma que controle simultaneamente todas as relações.

---

# **6\. O quarto risco: nossos testes ainda não testam a conjectura geral**

Os testes para n=4n=4n=4 e n=5n=5n=5 verificam:

* a construção de refinamento parcial;  
* as fórmulas de ganho;  
* os defeitos direcionais;  
* a desigualdade isoperimétrica;  
* os limites derivados.

Eles **não enumeram todas as compressões** de Q4Q\_4Q4​ ou Q5Q\_5Q5​.

O número de partições cresce extremamente rápido. Para Q4Q\_4Q4​, já seriam partições de um conjunto com 16 elementos; para Q5Q\_5Q5​, de um conjunto com 32 elementos. Uma enumeração ingênua é impraticável.

Portanto, os experimentos atuais provam que:

> a família proposta possui as propriedades afirmadas.

Mas ainda não mostram que:

> nenhuma partição fora da família possui uma troca melhor.

Essa distinção é crucial.

---

# **7\. O que considero mais provável**

Minha avaliação atual é a seguinte.

## **Versão forte**

> Toda compressão quase-equivariante eficiente é próxima de um refinamento parcial de um único quociente linear.

**Status:** plausível apenas com hipóteses fortes; risco significativo de ser falsa.

## **Versão intermediária**

> Toda compressão quase-equivariante eficiente é próxima de uma colagem de poucos refinamentos parciais de quocientes lineares, separados por regiões de pequena fronteira.

**Status:** mais plausível e alinhada com estabilidade isoperimétrica.

## **Versão local**

> Toda compressão quase-equivariante que já esteja suficientemente próxima de um quociente linear pode ser substituída, com pequena perda, por um refinamento parcial desse quociente.

**Status:** melhor alvo imediato; parece acessível.

## **Versão variacional**

> Para cada (n,k,ε)(n,k,\\varepsilon)(n,k,ε), existe um minimizador ou quase-minimizador da função Dn(k,ε)\\mathfrak D\_n(k,\\varepsilon)Dn​(k,ε) pertencente à classe dos refinamentos parciais.

**Status:** forte, clara e falseável, mas pode falhar por refinamentos múltiplos ou colagens.

---

# **8\. Reformulação recomendada do teorema**

Eu recomendo não tentar imediatamente a versão global original. O próximo alvo deveria ser:

## **Teorema de redução estrutural local**

Seja:

ϕ:F2n→Q,∣Im⁡ϕ∣≤k,\\phi:\\mathbb F\_2^n\\to Q, \\qquad |\\operatorname{Im}\\phi|\\leq k,ϕ:F2n​→Q,∣Imϕ∣≤k,

com:

2r≤k\<2r+1.2^r\\leq k\<2^{r+1}.2r≤k\<2r+1.

Suponha que:

1. δ∞(ϕ)≤ε\\delta\_\\infty(\\phi)\\leq\\varepsilonδ∞​(ϕ)≤ε;  
2. as fibras de ϕ\\phiϕ são KKK-balanceadas;  
3. existe um quociente linear πV\\pi\_VπV​ tal que: dpart(ϕ,πV)≤ρ;d\_{\\mathrm{part}}(\\phi,\\pi\_V)\\leq\\rho;dpart​(ϕ,πV​)≤ρ;  
4. ϕ\\phiϕ é η\\etaη-ótima entre compressões com o mesmo orçamento e defeito.

Então existe um refinamento parcial ϕ\~\\widetilde\\phiϕ​ de πV\\pi\_VπV​ tal que:

∣Im⁡ϕ\~∣≤k,|\\operatorname{Im}\\widetilde\\phi| \\leq k,∣Imϕ​∣≤k, δ∞(ϕ\~)≤C1(ε+ρ+η),\\delta\_\\infty(\\widetilde\\phi) \\leq C\_1(\\varepsilon+\\rho+\\eta),δ∞​(ϕ​)≤C1​(ε+ρ+η), E⋆(ϕ\~)≤E⋆(ϕ)+C2(ε+ρ+η),E^\\star(\\widetilde\\phi) \\leq E^\\star(\\phi) \+ C\_2(\\varepsilon+\\rho+\\eta),E⋆(ϕ​)≤E⋆(ϕ)+C2​(ε+ρ+η),

e:

dpart(ϕ,ϕ\~)≤C3(ε+ρ+η).d\_{\\mathrm{part}}(\\phi,\\widetilde\\phi) \\leq C\_3(\\varepsilon+\\rho+\\eta).dpart​(ϕ,ϕ​)≤C3​(ε+ρ+η).

Esse enunciado parece menos grandioso, mas é muito mais provável de ser demonstrável.

---

# **9\. Divisão recomendada em três teoremas**

Em vez de uma única prova enorme, sugiro três módulos.

## **Teorema A: correção dinâmica**

Mostrar que baixo defeito direcional, junto com relações aproximadas adequadas, produz uma ação exata próxima:

(T1,…,Tn)≈(T^1,…,T^n),(T\_1,\\ldots,T\_n) \\approx (\\widehat T\_1,\\ldots,\\widehat T\_n),(T1​,…,Tn​)≈(T1​,…,Tn​),

com:

T^i2=id⁡,T^iT^j=T^jT^i.\\widehat T\_i^2=\\operatorname{id}, \\qquad \\widehat T\_i\\widehat T\_j \= \\widehat T\_j\\widehat T\_i.Ti2​=id,Ti​Tj​=Tj​Ti​.

A literatura de estabilidade de ações aproximadas é diretamente relevante aqui, mas alerta que versões estritas e flexíveis diferem. 【1-fea0a4】【2-976007】

## **Teorema B: decomposição em quase-cosets**

Mostrar que, após remover ou corrigir um conjunto pequeno, as fibras se agrupam em blocos próximos a cosets de um mesmo subespaço, ou de poucos subespaços.

## **Teorema C: otimização dentro do bloco**

Mostrar que, dentro de uma vizinhança de um quociente linear, o melhor uso dos estados adicionais é dividir fibras segundo regiões de pequena fronteira.

É nesse terceiro passo que nossa análise isoperimétrica já fornece ferramentas reais.

---

# **10\. O que já temos para o Teorema C**

Esse é o estágio mais desenvolvido do projeto.

Para refinamentos de uma coordenada:

Δ=∣A∣2r+1n,\\Delta \= \\frac{|A|}{2^{r+1}n},Δ=2r+1n∣A∣​, δΣ=∣∂A∣2r+1.\\delta\_\\Sigma \= \\frac{|\\partial A|}{2^{r+1}}.δΣ​=2r+1∣∂A∣​.

A desigualdade isoperimétrica fornece:

δΣ≥nΔlog⁡2(12nΔ).\\delta\_\\Sigma \\geq n\\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right).δΣ​≥nΔlog2​(2nΔ1​).

E:

δ∞≥nrΔlog⁡2(12nΔ).\\delta\_\\infty \\geq \\frac nr \\Delta \\log\_2 \\left( \\frac1{2n\\Delta} \\right).δ∞​≥rn​Δlog2​(2nΔ1​).

Além disso, a estabilidade isoperimétrica sugere que, se a fronteira estiver próxima do mínimo, então AAA deve estar próximo de uma estrutura de subcubo. 【7-e74a06】【8-427c09】

Portanto, temos um esboço convincente para:

> refinamentos eficientes dentro de um quociente devem possuir regiões de refinamento geometricamente estruturadas.

Ainda não temos a redução de uma compressão arbitrária a esse caso.

---

# **11\. Estratégia para tentar refutar antes de provar**

Antes de investir numa prova global, devemos procurar contraexemplos com:

1. duas regiões grandes usando quocientes diferentes;  
2. refinamento simultâneo de duas coordenadas perdidas;  
3. fibras irregulares, mas balanceadas;  
4. partições em subcubos de orientações diferentes;  
5. partições afins que não sejam refinamentos de um único quociente;  
6. compressões com baixo δ∞\\delta\_\\inftyδ∞​, mas operadores TiT\_iTi​ fortemente não comutativos;  
7. compressões eficientes que exigem mais de um núcleo local.

A literatura mostra que partições em subcubos e partições afins possuem variedade estrutural substancial, inclusive exemplos irredutíveis. 【3-8d89b2】【4-515ba9】【5-1b95f4】

O teste decisivo não é mais enumerar todas as partições. Devemos formular uma busca SAT ou ILP para:

min⁡E⋆(ϕ)\\min E^\\star(\\phi)minE⋆(ϕ)

sujeita a:

∣Im⁡ϕ∣≤k,δ∞(ϕ)≤ε,|\\operatorname{Im}\\phi|\\leq k, \\qquad \\delta\_\\infty(\\phi)\\leq\\varepsilon,∣Imϕ∣≤k,δ∞​(ϕ)≤ε,

e acrescentar a restrição:

dpart(ϕ,Rn,k)≥ρ.d\_{\\mathrm{part}}(\\phi,\\mathcal R\_{n,k})\\geq\\rho.dpart​(ϕ,Rn,k​)≥ρ.

Se o solver encontrar uma solução, teremos um contraexemplo quantitativo à conjectura. Se provar inviabilidade em casos pequenos, teremos evidência muito mais relevante do que os testes atuais.

---

# **12\. Critério de progresso**

Eu classificaria o estado atual assim:

* **Núcleo exato:** forte;  
* **métricas aproximadas:** forte;  
* **família construtiva:** forte;  
* **limites isoperimétricos nessa família:** forte;  
* **testes da construção:** fortes;  
* **estabilidade de compressões arbitrárias:** inicial;  
* **redução global a refinamentos:** não demonstrada;  
* **originalidade potencial:** boa, mas condicionada ao teorema intermediário;  
* **risco de contraexemplo à versão forte:** moderado a alto.

# **Conclusão**

**Estamos no caminho, mas ainda não estamos próximos de provar a versão global do teorema.** O trabalho não possui um grande problema que invalide o que já foi feito. O grande problema é de escopo: os resultados atuais caracterizam e otimizam uma classe muito natural de compressões, mas ainda não justificam que essa classe seja universal.

A melhor decisão científica agora é:

1. enfraquecer temporariamente o alvo para um teorema local;  
2. formular uma versão por colagem de poucos quocientes;  
3. procurar contraexemplos por SAT/ILP;  
4. fortalecer a noção de quase-equivariância para incluir involutividade e comutatividade aproximadas;  
5. provar separadamente correção dinâmica, decomposição em quase-cosets e otimização isoperimétrica.

Minha opinião rigorosa é:

> **A intuição central continua boa, mas a forma correta do resultado provavelmente será uma redução para poucos refinamentos locais ou uma redução sob hipótese prévia de proximidade a um quociente, e não necessariamente uma redução global incondicional para um único refinamento parcial.**

Essa reformulação não enfraquece o trabalho. Pelo contrário, transforma uma conjectura ampla em uma sequência de problemas falsificáveis e com chances reais de demonstração.

\======================================================================

Executei a decisão científica em cinco frentes e transformei o objetivo global em um programa mais rigoroso, modular e falsificável. O resultado mais importante foi separar claramente o que já pode ser trabalhado como teorema local, o que permanece conjectural e o que precisa ser submetido a busca adversarial.

# **Resultado geral**

A versão forte:

> Toda compressão quase-equivariante eficiente é próxima de um refinamento parcial de um único quociente linear.

foi temporariamente substituída por dois alvos mais realistas:

1. **Redução estrutural local:** supondo proximidade prévia a um quociente linear, reduzir a compressão a um refinamento parcial desse quociente.  
2. **Redução por colagem:** sem proximidade global prévia, decompor o hipercubo em poucas regiões, cada uma governada por um refinamento de um quociente possivelmente diferente.

Essa divisão é compatível com a literatura de estabilidade de ações aproximadas. Resultados conhecidos distinguem estabilidade estrita de estabilidade flexível e mostram que, mesmo para grupos amenáveis, a correção pode exigir ampliar ou modificar ligeiramente o conjunto comprimido. [\[arxiv.org\]](https://arxiv.org/abs/2005.06652), [\[ems.press\]](https://ems.press/content/serial-article-files/32932), [\[ems.press\]](https://ems.press/journals/jems/articles/7498764)

Também há resultados que relacionam estabilidade de homomorfismos, coberturas e cociclos, o que fornece um possível enquadramento local-global para a etapa de correção dinâmica. [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/s40879-024-00803-8.pdf)

---

# **1\. Nova definição fortalecida de quase-equivariância**

A definição anterior controlava apenas:

δtr(i)=Pr⁡x\[ϕ(x+ei)≠Ti(ϕ(x))\].\\delta\_{\\mathrm{tr}}(i) \= \\Pr\_x\[ \\phi(x+e\_i)\\neq T\_i(\\phi(x)) \].δtr​(i)=xPr​\[ϕ(x+ei​)=Ti​(ϕ(x))\].

Isso é insuficiente, pois os melhores operadores TiT\_iTi​ podem ser individualmente bons, mas incompatíveis entre si.

Agora controlamos três famílias de relações.

## **Defeito de transição**

δtr(i)=Pr⁡x\[ϕ(x+ei)≠Ti(ϕ(x))\].\\delta\_{\\mathrm{tr}}(i) \= \\Pr\_x\[ \\phi(x+e\_i)\\neq T\_i(\\phi(x)) \].δtr​(i)=xPr​\[ϕ(x+ei​)=Ti​(ϕ(x))\].

## **Defeito de involutividade**

Como cada toggle satisfaz:

τi2=id⁡,\\tau\_i^2=\\operatorname{id},τi2​=id,

exigimos aproximadamente:

δinv(i)=Pr⁡x\[Ti2(ϕ(x))≠ϕ(x)\].\\delta\_{\\mathrm{inv}}(i) \= \\Pr\_x\[ T\_i^2(\\phi(x))\\neq\\phi(x) \].δinv​(i)=xPr​\[Ti2​(ϕ(x))=ϕ(x)\].

## **Defeito de comutatividade**

Como:

τiτj=τjτi,\\tau\_i\\tau\_j=\\tau\_j\\tau\_i,τi​τj​=τj​τi​,

definimos:

δcom(i,j)=Pr⁡x\[TiTj(ϕ(x))≠TjTi(ϕ(x))\].\\delta\_{\\mathrm{com}}(i,j) \= \\Pr\_x\[ T\_iT\_j(\\phi(x)) \\neq T\_jT\_i(\\phi(x)) \].δcom​(i,j)=xPr​\[Ti​Tj​(ϕ(x))=Tj​Ti​(ϕ(x))\].

## **Defeito de ação**

Def⁡act(ϕ,T)=max⁡{δtr,δinv,δcom}.\\boxed{ \\operatorname{Def}\_{\\mathrm{act}}(\\phi,T) \= \\max \\left\\{ \\delta\_{\\mathrm{tr}}, \\delta\_{\\mathrm{inv}}, \\delta\_{\\mathrm{com}} \\right\\}. }Defact​(ϕ,T)=max{δtr​,δinv​,δcom​}.​

Essa definição aproxima melhor uma ação de F2n\\mathbb F\_2^nF2n​. O estudo de permutações quase comutativas e ações aproximadas usa justamente métricas de Hamming e defeitos das relações definidoras do grupo. [\[alexis-mar....github.io\]](https://alexis-marchand.github.io/docs/lecture-notes/PartIII-ApproximateGroupActions.pdf), [\[maths.cam.ac.uk\]](https://www.maths.cam.ac.uk/postgrad/part-iii/files/misc/part-iii_analysis-and-pdes_approximate-group-actions-and-ulam-stability.pdf)

---

# **2\. Teorema local recomendado**

## **Conjectura L: redução local quantitativa**

Fixe K≥1K\\geq1K≥1. Procuramos funções:

FK(ε,ρ,η),GK(ε,ρ,η),F\_K(\\varepsilon,\\rho,\\eta), \\qquad G\_K(\\varepsilon,\\rho,\\eta),FK​(ε,ρ,η),GK​(ε,ρ,η),

tais que:

FK,GK⟶0F\_K,G\_K\\longrightarrow0FK​,GK​⟶0

quando:

(ε,ρ,η)⟶(0,0,0).(\\varepsilon,\\rho,\\eta)\\longrightarrow(0,0,0).(ε,ρ,η)⟶(0,0,0).

Suponha que:

1. ϕ:F2n→Q\\phi:\\mathbb F\_2^n\\to Qϕ:F2n​→Q tenha no máximo kkk classes;  
2. as fibras sejam KKK-balanceadas;  
3. exista uma família T1,…,TnT\_1,\\ldots,T\_nT1​,…,Tn​ com Def⁡act(ϕ,T)≤ε;\\operatorname{Def}\_{\\mathrm{act}}(\\phi,T)\\leq\\varepsilon;Defact​(ϕ,T)≤ε;  
4. exista um quociente linear πV\\pi\_VπV​ tal que dpart(ϕ,πV)≤ρ;d\_{\\mathrm{part}}(\\phi,\\pi\_V)\\leq\\rho;dpart​(ϕ,πV​)≤ρ;  
5. ϕ\\phiϕ seja η\\etaη-quase-ótima.

Então deve existir um refinamento parcial ϕ\~\\widetilde\\phiϕ​ de πV\\pi\_VπV​ tal que:

∣Im⁡ϕ\~∣≤k,|\\operatorname{Im}\\widetilde\\phi|\\leq k,∣Imϕ​∣≤k, E⋆(ϕ\~)≤E⋆(ϕ)+FK(ε,ρ,η),E^\\star(\\widetilde\\phi) \\leq E^\\star(\\phi)+F\_K(\\varepsilon,\\rho,\\eta),E⋆(ϕ​)≤E⋆(ϕ)+FK​(ε,ρ,η), Def⁡act(ϕ\~,T\~)≤FK(ε,ρ,η),\\operatorname{Def}\_{\\mathrm{act}}(\\widetilde\\phi,\\widetilde T) \\leq F\_K(\\varepsilon,\\rho,\\eta),Defact​(ϕ​,T)≤FK​(ε,ρ,η),

e:

dpart(ϕ,ϕ\~)≤GK(ε,ρ,η).d\_{\\mathrm{part}}(\\phi,\\widetilde\\phi) \\leq G\_K(\\varepsilon,\\rho,\\eta).dpart​(ϕ,ϕ​)≤GK​(ε,ρ,η).

Essa versão é local porque assume proximidade inicial a um quociente. O objetivo imediato deixa de ser provar simultaneamente estabilidade global e otimização.

---

# **3\. Versão por colagem de poucos quocientes**

## **Conjectura G: decomposição em modelos locais**

Se ϕ\\phiϕ é eficiente e:

Def⁡act(ϕ,T)≤ε,\\operatorname{Def}\_{\\mathrm{act}}(\\phi,T)\\leq\\varepsilon,Defact​(ϕ,T)≤ε,

então deve existir uma decomposição:

F2n=A1⊔⋯⊔AL⊔B,\\mathbb F\_2^n \= A\_1\\sqcup\\cdots\\sqcup A\_L\\sqcup B,F2n​=A1​⊔⋯⊔AL​⊔B,

onde:

* BBB é um conjunto excepcional pequeno;  
* em cada AℓA\_\\ellAℓ​, a compressão está próxima de um refinamento parcial de um quociente πVℓ\\pi\_{V\_\\ell}πVℓ​​;  
* a soma das fronteiras das regiões é pequena.

Uma conclusão quantitativa possível é:

∑ℓ=1L∣∂Aℓ∣n2n+μ(B)≤H(ε,η).\\boxed{ \\sum\_{\\ell=1}^L \\frac{|\\partial A\_\\ell|}{n2^n} \+ \\mu(B) \\leq H(\\varepsilon,\\eta). }ℓ=1∑L​n2n∣∂Aℓ​∣​+μ(B)≤H(ε,η).​

Essa formulação permite diferentes núcleos locais. A hipótese de poucos blocos é consistente com resultados de estabilidade isoperimétrica que aproximam conjuntos quase extremizantes por uniões controladas de subcubos. A literatura recente também mostra que o hipercubo admite numerosas partições em subcubos, então a possibilidade de múltiplas estruturas locais não pode ser ignorada. [\[people.mat...s.ox.ac.uk\]](https://people.maths.ox.ac.uk/keevash/papers/EdgeIsoJournal.pdf), [\[web.mat.bham.ac.uk\]](https://web.mat.bham.ac.uk/E.Long/Papers/A%20stability%20result%20for%20the%20cube%20edge%20isoperimetric%20inequality.pdf), [\[arxiv.org\]](https://arxiv.org/abs/2401.00299), [\[arxiv.org\]](https://arxiv.org/html/2401.00299v3)

---

# **4\. Programa dividido em três teoremas**

## **Teorema A: correção dinâmica**

### **Entrada**

δtr,δinv,δcom≪1.\\delta\_{\\mathrm{tr}}, \\delta\_{\\mathrm{inv}}, \\delta\_{\\mathrm{com}} \\ll1.δtr​,δinv​,δcom​≪1.

### **Saída desejada**

Operadores exatos próximos:

T^i2=id⁡,\\widehat T\_i^2=\\operatorname{id},Ti2​=id, T^iT^j=T^jT^i.\\widehat T\_i\\widehat T\_j \= \\widehat T\_j\\widehat T\_i.Ti​Tj​=Tj​Ti​.

Pode ser necessário permitir correção flexível, isto é, ampliar ligeiramente o conjunto comprimido. Resultados conhecidos para ações aproximadas de grupos amenáveis apoiam essa possibilidade, mas também alertam que estabilidade estrita pode falhar. [\[arxiv.org\]](https://arxiv.org/abs/2005.06652), [\[ems.press\]](https://ems.press/content/serial-article-files/32932), [\[ems.press\]](https://ems.press/journals/jems/articles/7498764)

## **Teorema B: decomposição em quase-cosets**

### **Entrada**

* ação comprimida corrigida;  
* proximidade entre a dinâmica de ϕ\\phiϕ e a ação corrigida;  
* balanceamento das fibras.

### **Saída desejada**

Uma decomposição em:

* um único subespaço dominante, no caso local;  
* ou poucos subespaços V1,…,VLV\_1,\\ldots,V\_LV1​,…,VL​, na versão por colagem.

Esse é agora o principal gargalo matemático.

## **Teorema C: otimização isoperimétrica**

### **Entrada**

Uma compressão já próxima de um quociente fixo:

πV:F2n→F2n/V.\\pi\_V:\\mathbb F\_2^n\\to\\mathbb F\_2^n/V.πV​:F2n​→F2n​/V.

### **Saída**

Um refinamento parcial cujo conjunto de fibras refinadas tenha fronteira próxima da mínima.

Essa é a etapa mais madura. Já possuímos:

Δ=∣A∣2r+1n,\\Delta \= \\frac{|A|}{2^{r+1}n},Δ=2r+1n∣A∣​, δΣ=∣∂A∣2r+1,\\delta\_\\Sigma \= \\frac{|\\partial A|}{2^{r+1}},δΣ​=2r+1∣∂A∣​,

e:

δΣ≥nΔlog⁡2(12nΔ).\\delta\_\\Sigma \\geq n\\Delta \\log\_2\\left(\\frac1{2n\\Delta}\\right).δΣ​≥nΔlog2​(2nΔ1​).

---

# **5\. Busca de contraexemplos**

Implementei uma busca adversarial em Q4Q\_4Q4​ com:

* erro ótimo de reconstrução;  
* defeito de transição;  
* defeito de involutividade;  
* defeito de comutatividade;  
* distância entre partições;  
* quocientes lineares;  
* refinamentos parciais por funcionais lineares;  
* colagens de quocientes;  
* busca estocástica com sementes fixas.

## **Correção metodológica importante**

A primeira implementação comparava os candidatos apenas com quocientes coordenados. Isso produzia falsos candidatos distantes, pois um subespaço linear não precisa ser gerado por um subconjunto da base canônica.

A implementação foi corrigida para enumerar todos os subespaços de:

F24\\mathbb F\_2^4F24​

e construir seus quocientes.

Também foram acrescentados refinamentos por funcionais lineares arbitrários, não apenas revelações de uma coordenada canônica.

Essa correção foi essencial. Sem ela, quocientes lineares exatos seriam classificados erroneamente como contraexemplos.

---

# **6\. Resultado provisório da busca**

A execução curta produziu 44 candidatos avaliados.

Alguns candidatos fora da classe de referência foram:

| Classes | Erro | δtr\\delta\_{\\mathrm{tr}}δtr​ | δinv\\delta\_{\\mathrm{inv}}δinv​ | δcom\\delta\_{\\mathrm{com}}δcom​ | Distância |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 6 | 7/167/167/16 | 1/161/161/16 | 1/161/161/16 | 000 | 1/81/81/8 |
| 5 | 3/83/83/8 | 1/81/81/8 | 1/81/81/8 | 000 | 7/607/607/60 |
| 8 | 13/6413/6413/64 | 3/163/163/16 | 3/163/163/16 | 1/81/81/8 | 19/12019/12019/120 |

## **Interpretação**

Nenhum candidato encontrado constitui um contraexemplo convincente.

Os candidatos com defeito menor apresentaram erro de reconstrução alto. Os candidatos com reconstrução melhor apresentaram defeitos de ação maiores.

Algumas colagens simples resultaram em distância zero da classe de referência após a classe ser corrigida para incluir todos os quocientes lineares. Isso significa que essas colagens não eram estruturas genuinamente novas.

Esse resultado é apenas exploratório. Ele não prova a conjectura local.

---

# **7\. Modelo SAT/CP-SAT**

Foi criado um modelo inicial para Google OR-Tools CP-SAT.

O modelo usa:

zxq∈{0,1}z\_{xq}\\in\\{0,1\\}zxq​∈{0,1}

para indicar:

ϕ(x)=q,\\phi(x)=q,ϕ(x)=q,

e:

uiqs∈{0,1}u\_{iqs}\\in\\{0,1\\}uiqs​∈{0,1}

para indicar:

Ti(q)=s.T\_i(q)=s.Ti​(q)=s.

Variáveis auxiliares representam a conjunção:

ϕ(x)=q,Ti(q)=s,ϕ(x+ei)=s.\\phi(x)=q, \\qquad T\_i(q)=s, \\qquad \\phi(x+e\_i)=s.ϕ(x)=q,Ti​(q)=s,ϕ(x+ei​)=s.

Os defeitos são contagens inteiras, o que se ajusta diretamente ao CP-SAT. A documentação do Google OR-Tools confirma que o CP-SAT trabalha com restrições inteiras e pode retornar certificados de otimalidade, viabilidade ou inviabilidade. [\[developers...google.com\]](https://developers.google.com/optimization/cp/cp_solver), [\[or-tools.github.io\]](https://or-tools.github.io/docs/pdoc/ortools/sat/python/cp_model.html), [\[developers...google.com\]](https://developers.google.com/optimization/reference/)

Também foi incluída uma alternativa conceitual por Z3, que oferece SAT modulo teorias, bit-vectors, aritmética e otimização por objetivos. [\[theory.stanford.edu\]](https://theory.stanford.edu/~nikolaj/programmingz3.html), [\[z3prover.github.io\]](https://z3prover.github.io/api/html/index.html), [\[z3prover.github.io\]](https://z3prover.github.io/api/html/classz3py_1_1_optimize.html)

## **Limitação de execução**

O ambiente disponível não possui os pacotes:

Plain Text  
ortools  
z3

Por isso:

* o modelo CP-SAT foi escrito;  
* a busca estocástica pura em Python foi executada;  
* a otimização certificada ainda não foi executada.

O código deixa essa dependência explícita.

---

# **8\. Próximas provas priorizadas**

## **Lema A1: propagação em palavras curtas**

Demonstrar que, se as relações geradoras têm defeito no máximo ε\\varepsilonε, então uma palavra de comprimento ℓ\\ellℓ possui erro controlado por:

O(ℓ2ε)O(\\ell^2\\varepsilon)O(ℓ2ε)

ou por limite melhor.

## **Lema A2: correção flexível**

Aplicar ou adaptar estabilidade de ações aproximadas para corrigir TiT\_iTi​ em uma ação exata próxima.

## **Lema B1: concentração de estabilizadores**

Definir o estabilizador aproximado local:

Vx={g:ϕ(x+g)≈ϕ(x)}.V\_x \= \\left\\{ g: \\phi(x+g)\\approx\\phi(x) \\right\\}.Vx​={g:ϕ(x+g)≈ϕ(x)}.

Tentar provar que a distribuição de VxV\_xVx​ concentra-se em poucos subespaços quando:

* o defeito de ação é pequeno;  
* as fibras são balanceadas;  
* a reconstrução é eficiente.

## **Lema B2: quase-cosets**

Se um único subespaço VVV domina os estabilizadores locais, provar que a relação de fibras está próxima da relação:

x∼Vy  ⟺  x−y∈V.x\\sim\_V y \\iff x-y\\in V.x∼V​y⟺x−y∈V.

## **Lema C1: redução ao problema de fronteira**

Dentro de uma vizinhança de πV\\pi\_VπV​, provar que o ganho depende do volume refinado e o defeito depende de sua fronteira.

## **Lema C2: estabilidade isoperimétrica**

Usar resultados de estabilidade da desigualdade de arestas do cubo para concluir que refinamentos quase ótimos estão próximos de subcubos ou uniões controladas de subcubos. [\[people.mat...s.ox.ac.uk\]](https://people.maths.ox.ac.uk/keevash/papers/EdgeIsoJournal.pdf), [\[web.mat.bham.ac.uk\]](https://web.mat.bham.ac.uk/E.Long/Papers/A%20stability%20result%20for%20the%20cube%20edge%20isoperimetric%20inequality.pdf)

---

# **9\. Documentos e código**

## **Pacote completo**

Baixar pacote de redução estrutural local

O pacote contém:

* documentos;  
* código da busca;  
* candidatos encontrados;  
* modelo CP-SAT;  
* gerador de quocientes lineares;  
* métricas fortalecidas;  
* implementação de colagens;  
* especificação de continuidade.

## **Programa matemático local**

**![docx file icon]()**

### **Programa\_Local\_Reducao\_Estrutural.docx**

Salvo no OneDrive de Euzebio Soares Dos Santos

Contém:

* definição fortalecida;  
* conjectura local;  
* versão por colagem;  
* programa em três teoremas;  
* lemas intermediários;  
* critérios de refutação;  
* enquadramento bibliográfico.

## **Caderno computacional**

**![docx file icon]()**

### **Caderno\_Computacional\_Falsificacao.docx**

Salvo no OneDrive de Euzebio Soares Dos Santos

Contém:

* resultados da busca em Q4Q\_4Q4​;  
* métricas implementadas;  
* correção sobre quocientes não coordenados;  
* especificação CP-SAT;  
* interpretação dos candidatos;  
* experimentos seguintes.

Os documentos foram renderizados e revisados visualmente.

---

# **Avaliação final**

A decisão científica foi produtiva. Agora o projeto possui:

* um alvo local plausível;  
* uma variante global por colagem;  
* uma definição adequada de ação aproximada;  
* um programa de prova modular;  
* critérios explícitos de refutação;  
* uma busca adversarial inicial;  
* um modelo para certificação por programação inteira.

O principal gargalo continua sendo o **Teorema B**, a passagem de uma ação corrigida para uma decomposição das fibras em um ou poucos sistemas de quase-cosets.

A melhor sequência agora é:

correc¸a˜o dinaˆmica→estabilizadores locais→quase-cosets→otimizac¸a˜o isoperimeˊtrica.\\boxed{ \\text{correção dinâmica} \\rightarrow \\text{estabilizadores locais} \\rightarrow \\text{quase-cosets} \\rightarrow \\text{otimização isoperimétrica}. }correc¸​a˜o dinaˆmica→estabilizadores locais→quase-cosets→otimizac¸​a˜o isoperimeˊtrica.​

Essa estrutura é menos ambiciosa do que o teorema global original, mas tem uma chance muito maior de produzir resultados demonstráveis, contraexemplos úteis e publicações separadas.

