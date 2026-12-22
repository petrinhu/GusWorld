# Orçamento de conteúdo: as 13 áreas e as 13 dungeons

> **Status:** proposta, a ratificar pelo líder. Os tetos só valem depois da ratificação; os números medidos retratam o corpus de 22/12/2026.
>
> **Item:** `D66` da `TODO.md`.
>
> **Para que serve:** o corte `C-15` (`GODS_LAWS.md:249`) tirou da duração da campanha o papel de filtro e pôs a cerca contra escopo infinito no orçamento de conteúdo de cada uma das 13 áreas e de cada dungeon. Este documento é esse orçamento: o que existe hoje, medido no corpus, e o teto de cada coluna. Mecânica ou conteúdo novo só entra se couber na linha onde vive (seção 7); o que não couber é pedido de exceção ao líder (seção 8).
>
> **Cross-refs:** `docs/design/mundo-topologia.md` (§2 a §6), `docs/design/dungeons/` e `docs/design/dungeons/areas-secretas/`, o §7 de cada documento de `docs/narrative/environments/`, `docs/design/levels/blockout-distritos-inferiores.md`, `docs/design/gus-abertura.md` §13 e `GODS_LAWS.md` (GW-11, GW-29, GW-38).

## 1. Método

### 1.1 Medição

- Feita em 22/12/2026, por busca literal e leitura de linha, em: `mundo-topologia.md`; os documentos de `docs/design/dungeons/`, inclusive os 13 arquivos de áreas secretas; o §7 ("Ganchos mecânicos") dos oito documentos de ambiente; o blockout dos Distritos Inferiores; a missão de abertura; e os documentos de mecânica, de roster e de antagonistas que põem conteúdo numa área. A seção 4 cita arquivo:linha de cada número.
- Número sem texto que o sustente não entra como fato. Quando o texto dá só um piso (plural sem número, leitura parcial), a célula diz "≥".
- A área cifrada não foi lida. A metade final da dungeon da Selve Profunda é cifrada: as colunas que dependem dela ficam "não medida, cifrada", e o teto fica pendente.
- Onde ficam os arquivos citados pelo nome curto: os de ambiente (`01-cidade-cyber-gotica.md` a `08-selve-profunda.md`) em `docs/narrative/environments/`; os de área secreta (`01-dutos-aparato-abertura.md` a `13-area-faraday.md` e `areas-secretas/_INDEX.md`) em `docs/design/dungeons/areas-secretas/`; `kola` é `docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md`, e `subsolo` é `docs/design/dungeons/subsolo-vance-disco-de-ouro.md`; os demais documentos de design estão em `docs/design/` e nas subpastas `mecanicas/`, `levels/`, `roster-analogos/` e `dungeons/`; `arcontes.md` e `demiurgo.md` estão em `docs/narrative/deep/antagonists/`; `PLACES.md`, `TODO.md` e `GODS_LAWS.md` estão na raiz.

### 1.2 O que cada coluna conta

| Coluna | Conta | Não conta |
|---|---|---|
| Câmaras | Na dungeon: espaço distinto e nomeado (sala, câmara, salão, antecâmara, nível, ramal ou corredor nomeado); na D27, cada nível é uma câmara (subsolo `:39`, `:60-61`). Na área: interior ou espaço fechado de missão fora de dungeon, ou seja, os interiores dos mestres do §6, a cena de clímax do §4.2 e a casa do Gus. | Rua, praça e trilha abertas; área secreta e lugar secreto, que têm coluna própria. |
| Encontros | Luta desenhada em ponto fixo, obrigatória ou opcional, inclusive chefe e mini-chefe. Cada onda conta como um encontro; "ondas" sem número conta 2. | Encontro aleatório, que é dado por perfil de área (`encontros-aleatorios.md:140-150`); cena sem combate; luta dentro de área secreta. |
| Cartas concedidas | Carta entregue por desenho num ponto fixo: interior de mestre ou missão nomeada. | Token, item e item-chave; carta de loja, de craft ou de drop. O loot de dungeon é hardware, código ou algoritmo para vender (`mini-mapa.md:39-45`). |
| Áreas secretas | Na dungeon, as do §4.1 (`mundo-topologia.md:269-286`); na área, os lugares secretos do §5 (`mundo-topologia.md:331-346`). Cada uma é um pacote: o que ela tem dentro conta só nesta coluna. | O que fica fora delas. |
| Enigmas | Desafio de lógica que o jogador resolve, chamado de enigma, puzzle ou dedução no texto. Enigma em etapas conta 1. | Antecâmara de ensino, que conta como câmara; vigilância, como a do Gambito (`puzzle-gambito.md:94`); desafio de mira ou de combate; enigma dentro de área secreta. |

Pela GW-38, este documento só conta enigmas: não diz regra, padrão nem solução de nenhum.

### 1.3 Como o teto foi posto

- Régua: 1, 2, 3, 5, 8, 13, 21, 34. Zero fica zero onde o canon fixou zero.
- **Classe A**, número já fixado pelo líder ou pelo canon: dungeons por área (§4), áreas secretas (§4.1 e §5), cartas dos 20 mestres (§6), as 8 câmaras da D27 e o enigma de cada uma delas; e as colunas de superfície da Área faraday, que é a própria dungeon. O teto é o próprio número, com folga 0. Número fora da régua sobe para o próximo da régua, e a vaga a mais fica marcada "travada": a régua a abre, mas o elenco fechado não deixa usá-la sem decisão do líder.
- **Classe B**, coluna aberta: o teto é o maior entre a base da linha (1.4) e o menor número da régua acima do medido. Assim toda coluna aberta tem ao menos um degrau de folga.
- Leitura de cada célula: "medido / teto (+folga)". "≥N" é piso; "N a M" é faixa por leitura de dois textos; "pendente" depende da área cifrada.

### 1.4 Bases da classe B

Dungeon, por tipo (os tipos de `mundo-topologia.md:84-100`):

| Tipo | Câmaras | Encontros | Enigmas |
|---|---|---|---|
| tutorial | 3 | 2 | 2 |
| só batalhas | 3 | 5 | 0 |
| puzzle puro | 5 | 2 | 5 |
| mista | 5 | 5 | 3 |
| labirinto | 5 | 3 | 3 |

- Fora a D27, nenhuma dungeon passa de 5 câmaras, porque o canon a chama de "a maior das 13 (8 espaços)" (`mundo-topologia.md:289`).
- O tipo "só batalhas" fica sem enigma pela própria definição (`areas-secretas/_INDEX.md:50-52`).

Área: câmaras 2, encontros 3 e enigmas 3, iguais nas 13. A densidade do §3 não serve de base, porque os campi dos mestres nos Dutos, na Periferia e nos Ferrovelhos são áreas enxutas (`mundo-topologia.md:37`) com 2 a 4 interiores cada.

## 2. As 13 áreas (conteúdo fora das dungeons)

| Área | Tier | Dungeons | Câmaras | Encontros | Cartas | Lugares secretos | Enigmas |
|---|---|---|---|---|---|---|---|
| Distritos Inferiores | 1 | 0 / 0 | 0 / 2 (+2) | 3 / 5 (+2) | 0 / 0 | 0 / 0 | 1 / 3 (+2) |
| Núcleo Metropolitano | 1 | 1 / 1 | 6 / 8 (+2) | 0 / 3 (+3) | 5 / 5 | 1 / 1 | 6 / 8 (+2) |
| Dutos Infernais | 2 | 1 / 1 | 3 / 5 (+2) | 1 / 3 (+2) | 3 / 3 | 1 / 1 | 4 / 5 (+1) |
| Setor Mirage | 2 | 1 / 1 | 0 / 2 (+2) | 1 / 3 (+2) | 0 / 0 | 1 / 1 | 1 / 3 (+2) |
| Periferia | 2 | 1 / 1 | 2 / 3 (+1) | 0 / 3 (+3) | 2 / 2 | 1 / 1 | 2 / 3 (+1) |
| Ferrovelhos | 2 | 1 / 1 | 4 / 5 (+1) | 0 / 3 (+3) | 4 / 5 (+1 travada) | 2 / 2 | 4 / 5 (+1) |
| Zona do Silêncio | 3 | 2 / 2 | 0 / 2 (+2) | 1 / 3 (+2) | 0 / 0 | 3 / 3 | 0 / 3 (+3) |
| Orla Recursiva | 3 | 1 / 1 | 1 / 2 (+1) | 0 / 3 (+3) | 1 / 1 | 2 / 2 | 1 / 3 (+2) |
| Selve Sombria | 4 | 1 / 1 | 0 / 2 (+2) | 1 / 3 (+2) | 0 / 0 | 1 / 1 | 1 / 3 (+2) |
| Catedrais Neo-Sylvania | 4 | 2 / 2 | 4 / 5 (+1) | 1 / 3 (+2) | 4 / 5 (+1 travada) | 1 / 1 | 4 / 5 (+1) |
| Montadora Confluência | 4 | 0 / 0 | 0 / 2 (+2) | 0 / 3 (+3) | 0 / 0 | 2 / 2 | 0 / 3 (+3) |
| Selve Profunda | 5 | 1 / 1 | 1 / 2 (+1) | 2 / 3 (+1) | 0 / 0 | 5 / 5 | 1 / 3 (+2) |
| Área faraday | especial | 1 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 1 / 1 | 0 / 0 |
| **Total** | | **13 / 13** | **21 / 40** | **10 / 38** | **19 / 21** | **21 / 21** | **25 / 47** |

- A coluna "Dungeons" repete o número fixo do §4 (`mundo-topologia.md:50-65`) porque "mais uma dungeon boa" é a porta de escopo que o `D66` fecha; o conteúdo de cada dungeon tem linha própria na seção 3.
- Na Área faraday, a área é a própria dungeon (`mundo-topologia.md:26`, `:64`): as colunas de superfície ficam em 0 / 0, fixas pelo canon (classe A), e tudo o mais vive na linha 13 da seção 3. Conteúdo de superfície ali é pedido de exceção.
- As cartas dos 20 mestres (`mundo-topologia.md:352`) fecham em 19 nesta tabela e 1 na dungeon das vielas da Periferia (seção 3).

## 3. As 13 dungeons

| # | Dungeon (área) | Tipo | Câmaras | Encontros | Cartas | Áreas secretas | Enigmas |
|---|---|---|---|---|---|---|---|
| 1 | Aparato da abertura (Dutos Infernais) | tutorial | 2 / 3 (+1) | 1 / 2 (+1) | 0 / 0 | 1 / 1 | 1 / 2 (+1) |
| 2 | Subsolo do Edifício Vance, `D27` (Núcleo Metropolitano, com entrada pelos Dutos) | mista, exceção | 8 / 8 | ≥3 / 5 (≤+2) | 0 / 0 | 3 / 3 | 8 / 8 |
| 3 | O Festival (Setor Mirage) | puzzle puro | 2 a 5 / 5 (0 a +3) | 4 / 5 (+1) | 0 / 0 | 3 / 3 | 2 / 5 (+3) |
| 4 | Vielas (Periferia) | labirinto | 2 / 5 (+3) | 0 / 3 (+3) | 1 / 1 | 5 / 5 | 1 / 3 (+2) |
| 5 | Reduto do Dante (Ferrovelhos) | só batalhas | 2 / 3 (+1) | ≥2 / 5 (≤+3) | 0 / 0 | 1 / 1 | 0 / 0 |
| 6 | Zona do Silêncio #1 | puzzle puro | ≥2 / 5 (≤+3) | 0 / 2 (+2) | 0 / 0 | 3 / 3 | ≥1 / 5 (≤+4) |
| 7 | Zona do Silêncio #2 | mista | ≥2 / 5 (≤+3) | ≥1 / 5 (≤+4) | 0 / 0 | 2 / 2 | ≥2 / 3 (≤+1) |
| 8 | Orla Recursiva | labirinto | ≥4 / 5 (≤+1) | 0 / 3 (+3) | 0 / 0 | 5 / 5 | 1 / 3 (+2) |
| 9 | Selve Sombria | mista | 4 / 5 (+1) | 0 / 5 (+5) | 0 / 0 | 2 / 2 | 1 / 3 (+2) |
| 10 | Catedrais #1 | puzzle puro | 3 / 5 (+2) | 0 / 2 (+2) | 0 / 0 | 3 / 3 | 2 / 5 (+3) |
| 11 | Catedrais #2 | só batalhas | 2 / 3 (+1) | 1 / 5 (+4) | 0 / 0 | 1 / 1 | 0 / 0 |
| 12 | Kola-SG3-12262 (Selve Profunda); metade final não medida, cifrada | mista, clímax | ≥3 / pendente | ≥2 / pendente | 0 / pendente | 2 / 2 | 2 / pendente |
| 13 | Área faraday | puzzle puro | 2 / 5 (+3) | 0 / 2 (+2) | 1 / 1 | 3 / 3 | 1 / 5 (+4) |
| | **Total** | | **≥38 / 57 + Kola** | **≥14 / 44 + Kola** | **2 / 2 + Kola** | **34 / 34** | **≥22 / 42 + Kola** |

- Na linha 12, os números são só da metade pública (beats 1 a 8, kola `:9-15`); a metade final está não medida, cifrada, e o teto das quatro colunas abertas fica pendente.
- As áreas secretas fecham com o canon: 34 nas dungeons (`mundo-topologia.md:286`) e 21 nas áreas (`mundo-topologia.md:346`), 55 ao todo (`mundo-topologia.md:293-294`).

## 4. De onde sai cada número medido

### 4.1 Áreas

Tier e dungeons de todas as linhas: `mundo-topologia.md:21-26` e `:52-64`; lugares secretos: `mundo-topologia.md:333-345`; um enigma por interior de mestre: `mundo-topologia.md:318`, `:355`.

- **Distritos Inferiores.** Câmaras 0: nenhum interior de mestre (`mundo-topologia.md:359-366`) nem cena do §4.2 (`:316-319`). Encontros 3: o encontro da arena (`blockout-distritos-inferiores.md:68`), o segundo encontro na mesma arena (`:333`) e a patrulha opcional do pátio da FIR (`:72`, `:252`). Enigmas 1: a dedução da investigação de abertura (`gus-abertura.md:296`); o corredor do Gambito (`blockout-distritos-inferiores.md:70`) é vigilância (`puzzle-gambito.md:94`).
- **Núcleo Metropolitano.** Câmaras 6: os 5 interiores de mestre (`mundo-topologia.md:362`) e a casa do Gus, onde a campanha abre (`mundo-topologia.md:28`; `onboarding-vs.md:28`). Encontros 0. Cartas 5 (`mundo-topologia.md:362`). Enigmas 6: os 5 dos interiores e a primeira dedução em casa (`onboarding-vs.md:28`). A D27 tem linha própria.
- **Dutos Infernais.** Câmaras 3 e cartas 3: Faraday, Maxwell e Volta (`mundo-topologia.md:361`). Encontros 1: a patrulha da FIR com chefe nomeado (`04-dutos-infernais.md:130`). Enigmas 4: os 3 dos interiores e o de `04-dutos-infernais.md:128`.
- **Setor Mirage.** Câmaras 0. Encontros 1: o encontro forçado quando a travessia furtiva falha (`05-setor-mirage.md:180`). Enigmas 1 (`05-setor-mirage.md:175`).
- **Periferia.** Câmaras 2 e cartas 2: Tesla e Einstein (`mundo-topologia.md:364`); a carta do Euler sai da dungeon das vielas (`:208-209`, `:364`), e o interior dele é a colisão 8. Encontros 0. Enigmas 2, os dos interiores.
- **Ferrovelhos.** Câmaras 4 e cartas 4: Menger, Hayek, Mises e Bastiat (`mundo-topologia.md:363`); o teto de cartas vai a 5 pela régua, e a quinta vaga não serve a mestre, porque os 20 são fixos (`:352`). Encontros 0. Enigmas 4, os dos interiores.
- **Zona do Silêncio.** Câmaras 0. Encontros 1: o encontro de defesa (`07-zona-do-silencio.md:141`). Enigmas 0; dois espaços e um desafio desta área ficam sem classe (seção 6, itens 7 e 8).
- **Orla Recursiva.** Câmaras 1, cartas 1 e enigmas 1: o interior do Mandelbrot (`mundo-topologia.md:366`). Encontros 0.
- **Selve Sombria.** Câmaras 0. Encontros 1: o chefe do Pântano de Markov (`02-selve-sombria.md:86`). Enigmas 1 (`02-selve-sombria.md:85`).
- **Catedrais Neo-Sylvania.** Câmaras 4 e cartas 4: Giordano Bruno, John Dee, Pythagoras e Newton (`mundo-topologia.md:365`); teto de cartas 5, com a mesma vaga travada dos Ferrovelhos. Encontros 1: o mini-chefe opcional que vaga perto das Catedrais, decisão do líder de 11/10/2026 (`demiurgo.md:5`). Enigmas 4, os dos interiores.
- **Montadora Confluência.** Câmaras 0. Encontros 0: a cena do Tusk não tem luta (`21-helion-tusk.md:148-156`). Cartas 0: a carta 21 não é entregue ali (`21-helion-tusk.md:155`). Enigmas 0; o desafio de `21-helion-tusk.md:160` fica sem classe.
- **Selve Profunda.** Câmaras 1: a cena de clímax do ritual (`mundo-topologia.md:319`). Encontros 2: a arena do chefe (`08-selve-profunda.md:153`) e a defesa do vilarejo (`08-selve-profunda.md:163`). Enigmas 1: o acesso a uma das três rotas do ritual (`08-selve-profunda.md:161`).
- **Área faraday.** Lugar secreto 1 (`mundo-topologia.md:345`). Câmaras, encontros, cartas e enigmas de superfície 0, porque a área é a dungeon (`mundo-topologia.md:26`, `:64`).

### 4.2 Dungeons

Tipo de cada linha: `mundo-topologia.md:88-100`; áreas secretas: `areas-secretas/_INDEX.md:58-70`.

1. **Aparato da abertura.** Câmaras 2: a sala principal (`01-dutos-aparato-abertura.md:24`) e o corredor estreito da primeira luta (`gus-abertura.md:301`). Encontros 1 (`gus-abertura.md:301`). Enigmas 1, em 3 etapas (`gus-abertura.md:312-322`; `mundo-topologia.md:114`).
2. **D27.** Câmaras 8: os níveis N1 a N8 (subsolo `:93-96`; `mundo-topologia.md:115`, `:289`). Encontros ≥3: o combate concentrado perto do fim (subsolo `:42`) e as ondas de guardas do laboratório FIR (subsolo `:99-100`), contadas 2. Áreas secretas 3, uma escrita e duas pendentes (`areas-secretas/_INDEX.md:59`; `mundo-topologia.md:288-291`); a luta da área escrita fica no pacote (`02-dutos-laboratorio-fir.md:20-22`). Enigmas 8, um por câmara (subsolo `:39-40`).
3. **O Festival.** Câmaras 2 no conceito, o Salão do Tapete Perfeito e a antecâmara (`mundo-topologia.md:217`, `:227`); 5 pela leitura que junta o Caleidoscópio e os três níveis das Catacumbas, que o arquivo de áreas secretas põe nesta dungeon (`03-mirage-festival.md:6-7`; `PLACES.md:110-111`). Encontros 4, por leitura: a luta no Caleidoscópio com dois mini-chefes opcionais (`05-setor-mirage.md:176`) e a arena do nível -2 (`05-setor-mirage.md:177`). Enigmas 2 (`mundo-topologia.md:116`, `:215-263`).
4. **Vielas.** Câmaras 2: a malha e a antecâmara (`mundo-topologia.md:180-184`, `:188-190`). Cartas 1: a do Euler (`mundo-topologia.md:208-209`). Enigmas 1 (`mundo-topologia.md:117`, `:178-213`).
5. **Reduto do Dante.** Câmaras 2: a arena e o núcleo (`mundo-topologia.md:118`). Encontros ≥2: as ondas até o núcleo (`mundo-topologia.md:118`; `05-ferrovelhos-reduto-dante.md:16`); a luta da área secreta fica no pacote (`05-ferrovelhos-reduto-dante.md:29`). Enigmas 0 pelo tipo (`05-ferrovelhos-reduto-dante.md:14-17`).
6. **Zona do Silêncio #1.** Câmaras ≥2, por plural (`mundo-topologia.md:119`). Enigmas ≥1 (`mundo-topologia.md:119`).
7. **Zona do Silêncio #2.** Câmaras ≥2, os bolsões, por plural (`mundo-topologia.md:120`). Encontros ≥1 (`mundo-topologia.md:120`). Enigmas ≥2, por plural (`mundo-topologia.md:120`); as lutas e o enigma das duas áreas secretas ficam no pacote (`07-zona-silencio-mista.md:21`, `:35-39`).
8. **Orla Recursiva.** Câmaras ≥4, por leitura: uma sala repete outra vista 3 salas antes (`08-orla-recursiva.md:20-21`). Enigmas 1 (`mundo-topologia.md:121`).
9. **Selve Sombria.** Câmaras 4: a antecâmara, a câmara cheia e os dois ramais (`mundo-topologia.md:168`, `:170`). Encontros 0 fixos; a fauna-bug do ramal longo (`mundo-topologia.md:122`, `:170`) não diz se é encontro fixo ou aleatório. Enigmas 1 (`mundo-topologia.md:122`, `:164-176`).
10. **Catedrais #1.** Câmaras 3: nave, campanário e cripta (`mundo-topologia.md:123`). Enigmas 2: o que abre a cripta e o que guarda a subida ao campanário (`mundo-topologia.md:123`, `:128-149`); o enigma da área secreta B fica no pacote (`10-catedrais-liturgico.md:42-43`).
11. **Catedrais #2.** Câmaras 2: o claustro e o altar (`mundo-topologia.md:124`). Encontros 1: a onda principal (`mundo-topologia.md:124`; `11-catedrais-batalhas.md:26`); o guardião extra da área secreta fica no pacote (`11-catedrais-batalhas.md:26-27`). Enigmas 0 pelo tipo (`11-catedrais-batalhas.md:9-12`).
12. **Kola-SG3-12262.** Só a metade pública (kola `:9-15`). Câmaras ≥3: a camada mais funda da primeira descida, a porta do retorno e a sala do espelho (kola `:135-136`, `:153-154`, `:175-176`). Encontros ≥2: os pontos de combate da descida, opcionais no retorno (kola `:152-153`; `12-selve-profunda-kola.md:52`). Cartas 0 na metade pública: a carta ligada ao espelho vem de outra missão (kola `:128-133`), e o espelho não é carta (`espelho-obsidiana-artefato.md:98`). Enigmas 2 (kola `:77`, `:135-136`, `:153-154`).
13. **Área faraday.** Câmaras 2: a câmara blindada e a antecâmara (`mundo-topologia.md:126`, `:154`). Cartas 1: ela guarda carta ou item-chave (`mundo-topologia.md:126`, `:156`), e qual dos dois fica para a produção (`mundo-topologia.md:458`). Enigmas 1 (`mundo-topologia.md:126`, `:151-162`); o enigma da área secreta C fica no pacote (`13-area-faraday.md:67`).

## 5. O que a tabela mostra

- **Sem folga hoje:** a D27, em câmaras e em enigmas; todas as colunas de áreas secretas e de cartas; e, pela leitura cheia, as câmaras do Festival. Qualquer acréscimo nelas é pedido de exceção.
- **Folga curta:** os campi dos mestres (Núcleo, Dutos, Periferia, Ferrovelhos, Catedrais) gastam quase toda a folga de enigmas com os dos interiores. Enigma novo cabe com mais conforto nas áreas sem mestre: Mirage, Zona, Selve Sombria, Montadora e Selve Profunda.
- **Folga larga:** encontros, nas áreas e nas dungeons, porque o layout fino fica para a produção (`mundo-topologia.md:456`), e é ele que decide onde cada luta mora.
- **Pendente:** a dungeon final, até a metade cifrada ser medida.

## 6. Conteúdo sem casa ou sem classe

Conteúdo que o corpus já nomeia mas que não tem linha certa ou coluna certa. Nenhum deles foi contado nas seções 2 e 3; a última coluna diz se ele cabe na folga das linhas candidatas.

| # | Conteúdo | Fonte | Onde pode morar | Cabe na folga? |
|---|---|---|---|---|
| 1 | Enigma da Praça da Compilação | `01-cidade-cyber-gotica.md:88` | Distritos ou Núcleo (colisão 6) | Sim nas duas (+2 de enigma em cada) |
| 2 | Patrulha opcional da FIR na cidade; pode ser a do pátio da FIR dos Distritos, já contada (`blockout-distritos-inferiores.md:72`, `:252`) | `01-cidade-cyber-gotica.md:89` | Distritos ou Núcleo | Sim (+2 nos Distritos, +3 no Núcleo), ou nada a somar se for a mesma |
| 3 | Enigma opcional do arco do Dante | `06-periferia.md:205` | Periferia ou Ferrovelhos; o mesmo ambiente cobre as duas (`mundo-topologia.md:30`) | Sim, e zera a folga de enigmas da linha escolhida |
| 4 | Patrulha da FIR com mini-chefe possível | `06-periferia.md:206` | Periferia ou Ferrovelhos | Sim (+3 nas duas) |
| 5 | Enigma de `03-catedrais-neo-sylvania.md:124` | mesma linha | área das Catedrais ou Catedrais #1; pode ser o mesmo enigma de `mundo-topologia.md:123` | Sim (+1 na área, +3 na dungeon) |
| 6 | Cripta de Sementes e a câmara do eco na catedral menor | `03-catedrais-neo-sylvania.md:130`, `:132` | área das Catedrais ou uma das duas dungeons dela | Sim, uma na área (+1) e a outra numa dungeon |
| 7 | Câmara do Equinócio Acústico e Posto 7 | `07-zona-do-silencio.md:142`, `:143` | câmaras da Zona, ou dentro dos 3 lugares secretos dela | Sim (+2 de câmara, folga zera) |
| 8 | Desafio de `07-zona-do-silencio.md:140` | mesma linha | Zona; o texto mede mira e acerto, sem dizer se é enigma | Sim, se for enigma (+3) |
| 9 | Arquivo de retaguarda e central telefônica | `radio-padre-landell.md:31`, `:42`; `PLACES.md:39` | câmaras do Núcleo | Sim, e zera a folga de câmaras do Núcleo |
| 10 | Biblioteca Cintilante, parada obrigatória | kola `:169-173`; subsolo `:47-51`; `PLACES.md:127` | nenhuma área a contém (colisão 12) | Depende da casa |
| 11 | Caverna dos Perdidos | `PLACES.md:91`; `09-selve-sombria.md:10-13` | Selve Sombria, como câmara (cena do §4.2) ou como o lugar secreto dela | Sim como câmara (+2); como lugar secreto, só se for o único da área |
| 12 | Base Sterling abandonada | `08-selve-profunda.md:155` | câmaras da Selve Profunda | Sim (+1) |
| 13 | Cena do Tusk na linha de montagem | `21-helion-tusk.md:148-156` | câmaras da Montadora | Sim (+2) |
| 14 | Dungeon do arco do Tusk na Zona | `21-helion-tusk.md:140-145` | uma das 2 dungeons da Zona, cena do §4.2 ou 14ª dungeon (colisão 9) | Sim nas duas primeiras; a 14ª fura o total de 13 e é pedido de exceção ao C-15 |
| 15 | Desafio da Montadora no arco do Tusk | `21-helion-tusk.md:160` | Montadora; não diz se é enigma ou vigilância | Sim, se for enigma (+3) |
| 16 | Segundo desafio do arco do Tusk | `21-helion-tusk.md:161` | sem lugar escrito | Depende da casa |
| 17 | Enigma do clímax do arco do Tusk e a carta 21 | `21-helion-tusk.md:155`, `:165-167` | sem lugar escrito; o líder deixou o lugar em aberto (`:167`) | O enigma cabe em qualquer linha com folga; a carta 21 só nas vagas travadas dos Ferrovelhos ou das Catedrais, ou com teto novo |
| 18 | Terminais do laboratório FIR | subsolo `:100` | D27 | Não, se forem enigmas além dos 8 (folga 0) |
| 19 | Rota alternativa de combate do Gambito | `puzzle-gambito.md:88` | a linha onde o Gambito morar (colisão 4) | Sim (+2 nos Distritos; +2 na área da Mirage ou +1 no Festival) |
| 20 | Fauna-bug da trilha da Selve Sombria | `mundo-topologia.md:122`, `:170` | dungeon da Selve Sombria | Sim, se for encontro fixo (+5) |
| 21 | Os seis nomeados de combate da proposta dos arcontes | `arcontes.md:147`, `:175-183` | um em cada: Dutos, Mirage, Periferia, Zona, Orla e Montadora | Sim nas seis (+1 de encontro em cada) |
| 22 | M1, M2 e M3 do mini-mapa | `mini-mapa.md:21`, `:26-29` | dentro dos lugares secretos de Ferrovelhos, Zona e Montadora, ou fora deles (colisão 11) | Dentro, sim, numa vaga já contada; fora, fura o 55 |
| 23 | Missão de pagamento do Cronovisor e as cinco peças do rádio | `cronovisor.md:100`, `:104-106`; `radio-padre-landell.md:41-45` | vielas da Periferia; cinco áreas | Sim: busca de item não consome coluna (decisão 9) |
| 24 | Pontos de frase dos companheiros | `mundo-topologia.md:432`, `:436` | todas as áreas | Sem coluna (decisão 9) |

## 7. Regra de uso

1. Toda proposta de mecânica, sistema ou conteúdo declara a linha onde vive (uma das 13 áreas ou uma das 13 dungeons), as colunas que consome e a folga que sobra depois dela, com o valor medido de novo e citado por arquivo:linha.
2. Coube na folga: segue o fluxo normal de design, e o medido da linha é atualizado neste documento no mesmo commit do conteúdo.
3. Não coube: não entra. Vira pedido de exceção ao líder (seção 8).
4. Mecânica nova não tem orçamento próprio: consome, em cada linha onde aparece, as colunas do conteúdo que exige ali. A que não pede câmara, encontro, carta, área secreta nem enigma consome zero, mas declara a linha onde vive, e passa a consumir se o líder abrir uma coluna que a meça (decisão 9).
5. Conteúdo sem casa (seção 6) não vai à produção antes de ganhar linha.
6. Trocar um item por outro na mesma coluna da mesma linha não é exceção, porque o número não muda. A troca de item fixado pelo líder (carta de mestre, área secreta, as 8 câmaras da D27, dungeon por área) segue o rito da seção 8.
7. Área secreta é pacote: conteúdo novo dentro de uma que já existe não consome outra coluna, mas não pode transformá-la numa sequência de salas com desafios em série, que é o critério de dungeon (`mundo-topologia.md:313`).
8. Teto é limite, não meta: folga sobrando não é pedido de conteúdo.

## 8. Rito de exceção (corte C-15)

1. Quem precisa estourar um teto abre um **pedido de exceção ao corte C-15**, citado por esse número, como manda a GW-29 (`GODS_LAWS.md:233`), antes de produzir qualquer coisa.
2. O pedido diz: a linha e a coluna; o valor medido hoje, com arquivo:linha; o teto; quanto quer acrescentar; e por que as duas saídas sem exceção não servem (trocar dentro da coluna, mover para uma linha com folga).
3. O orquestrador leva o pedido ao líder por `AskUserQuestion` (GW-11), com a recomendada primeiro, e por padrão nesta ordem: trocar dentro da coluna; mover para outra linha com folga; subir o teto da linha para o próximo número da régua.
4. Nada do conteúdo entra antes da resposta, e falta de resposta não é sim.
5. Se o líder sobe o teto, o número novo substitui o antigo nas tabelas, e o rodapé registra a data da decisão, sem narrar o histórico (GW-24).
6. Os números da classe A só mudam pela palavra do líder, para cima ou para baixo, e a proteção contra baixar as áreas secretas continua valendo (`mundo-topologia.md:301`, `:303`).

## 9. Decisões do líder

Cada decisão traz a recomendada primeiro, como pede a GW-11.

1. **Método.** Recomendada: ratificar as definições de 1.2 e as classes de 1.3; ganho, o orçamento vale já; custo, definições escolhidas aqui viram regra. Alternativa: ajustar uma definição antes; ganho, regra mais fiel ao que ele quer; custo, medir de novo as colunas tocadas.
2. **Valor final de cada teto.** Recomendada: aceitar os tetos das seções 2 e 3 e revê-los quando cada área tiver blockout jogável, pelo rito da seção 8; ganho, cerca ativa hoje e ajuste com dado de playtest; custo, alguns tetos podem se mostrar largos. Alternativa: fixar outro valor linha a linha agora; ganho, controle fino; custo, decisão sem blockout que a meça.
3. **Áreas secretas no orçamento.** Recomendada: sim, com teto igual aos números já fixados (34 e 21, somando 55) e folga 0; ganho, nenhuma área secreta nova entra sem ele; custo, nenhum, porque os números já são dele. Alternativa: deixá-las fora; custo, uma porta de escopo sem cerca.
4. **Núcleo e D27.** Recomendada: a D27 conta inteira na linha própria (as duas entradas, inclusive a metade do laboratório FIR), e a linha do Núcleo conta só a superfície; ganho, nada contado duas vezes; custo, a linha do Núcleo parece menor do que a área é. Alternativa: somar a D27 à linha do Núcleo; ganho, uma linha só; custo, superfície e dungeon misturadas nas mesmas colunas.
5. **Cenas de clímax e interiores (§4.2).** Recomendada: contam como câmaras e enigmas da área onde ficam, como nas seções 2 e 4.1; ganho, os 20 interiores e o ritual ficam cercados; custo, os campi nascem com pouca folga. Alternativa: ficam fora, como categoria à parte; ganho, mais folga; custo, 21 espaços com enigma sem cerca.
6. **"A maior das 13".** Recomendada: leitura estrita, nenhuma outra dungeon passa de 5 câmaras, inclusive a final; ganho, a D27 segue a maior, como o canon diz; custo, labirintos e a final com espaço contado. Alternativa: permitir 8 nos labirintos e na final; ganho, mais espaço de orientação; custo, empate com a D27, contra `mundo-topologia.md:289`.
7. **Zeros.** Recomendada: zero fica zero (Distritos sem lugar secreto, só batalhas sem enigma, dungeon sem carta), e mudar é pedido de exceção; ganho, o canon fica como está. Alternativa: tratar zero como folga aberta; custo, abre conteúdo onde o canon fechou.
8. **Dungeon final.** Recomendada: autorizar um agente com acesso à área cifrada a medir as quatro colunas pendentes e devolver só números; ganho, teto medido sem expor o desfecho; custo, mais um despacho. Alternativa: fixar os tetos sem medir; custo, teto sem chão medido, contra a regra da seção 1.1.
9. **Colunas que faltam:** vigilância, pontos de frase (que `mundo-topologia.md:436` manda caber neste orçamento), item-chave e item de missão, carta de loja e de craft, entrada de perfil de encontro aleatório. Recomendada: não abrir agora, e cada uma ganha teto quando tiver número medido; ganho, orçamento enxuto; custo, o que consome só estas fica sem cerca. Alternativa: abrir já; custo, tetos sem nada medido.
10. **M1, M2 e M3.** Recomendada: dentro dos 21, cada um numa vaga já contada do §5 da sua área; ganho, 21 + 34 = 55 intacto; custo, menos vagas livres de lugar secreto nos Ferrovelhos, na Zona e na Montadora. Alternativa: fora dos 21; custo, pedido de exceção ao C-15 e soma nova.
11. **Dungeon do arco do Tusk na Zona.** Recomendada: é uma das duas dungeons da Zona; ganho, o total de 13 fica; custo, a escolhida recebe aquele conteúdo. Segunda: cena de clímax do §4.2; ganho, não toca dungeon; custo, o texto atual a descreve como dungeon. Terceira: 14ª dungeon; custo, pedido de exceção ao C-15, e o 13 deixa de fechar.
12. **Casa do conteúdo da seção 6**, inclusive a carta 21, a Biblioteca Cintilante e a Caverna dos Perdidos. Recomendada: decidir caso a caso, quando cada um for à produção, dentro da folga mostrada; ganho, decisão com contexto; custo, pendências vivas. Alternativa: decidir tudo agora; custo, decisões antes de existir blockout.
13. **O que a Área faraday guarda** (`mundo-topologia.md:126`, `:458`). Recomendada: manter a vaga de carta até a produção decidir; ganho, nada se perde; custo, uma vaga talvez vazia. Alternativa: fechar agora como item-chave e zerar a vaga; custo, decide conteúdo de produção antes da hora.
14. **Somas na régua.** Recomendada: a régua vale por linha, e a soma dos tetos é espaço de produção, não conteúdo; ganho, nenhuma amarra extra. Alternativa: fechar também as somas na régua; ganho, eco do desenho do §4 e do §4.1; custo, mexer em tetos só para a soma fechar.

## 10. Colisões com documentos existentes

Nenhum destes arquivos foi editado; a correção de cada um é trabalho à parte.

1. **D27 desatualizada no documento da Kola.** kola `:82-94`, `:213-217` e `:275-278` dizem que a D27 fica fora das 13 e sem decisão, e `:84` dá zero dungeons ao Núcleo; `mundo-topologia.md:53`, `:67`, `:323` e subsolo `:9-11`, `:65-74` a orçam no Núcleo desde 06/09/2026. kola `:310-312` diz que o veredito da Selve Profunda segue pendente, e o próprio kola `:268-273` e `mundo-topologia.md:75-80` o fecham. kola `:67`, `:74`, `:84` e `:90-92` citam linhas de `mundo-topologia.md` que mudaram.
2. **Redação antiga do C-15.** O teste vigente é caber no orçamento da área onde a coisa vive (`GODS_LAWS.md:249`); ainda aplicam o teste antigo, de caber num jogo com fim: kola `:289-293`, `espelho-obsidiana-artefato.md:119-122`, `traje-descida-kola.md:150-152` e `comidas-ingredientes-craft.md:185-186`.
3. **Áreas secretas da D27.** subsolo `:44-45` e `:132` e `mundo-topologia.md:115` falam em dois desvios ou duas áreas secretas; o número fixado é 3 (`mundo-topologia.md:282`, `:288-291`; `areas-secretas/_INDEX.md:37`, `:59`). A leitura que reconcilia (dois desvios do lado do Edifício Vance e a área escrita do lado dos Dutos) não está escrita em lugar nenhum.
4. **Casa do Gambito.** `TODO.md:298` o põe no Setor Mirage; `blockout-distritos-inferiores.md:70` o põe nos Distritos; `puzzle-gambito.md:92` fala em "nesta dungeon", e os Distritos têm 0 dungeons (`mundo-topologia.md:52`).
5. **Primeiro combate.** `blockout-distritos-inferiores.md:68-69` e `:333` põem duas lutas obrigatórias na arena dos Distritos, antes dos Dutos; `gus-abertura.md:301` diz que o primeiro combate do jogo é na saída dos Dutos. `primeira-fatia-jogavel.md:175` e `:199` já registram divergências parecidas.
6. **Praça da Compilação.** `PLACES.md:78` a põe no Núcleo; `PLACES.md:79` e `blockout-distritos-inferiores.md:61`, nos Distritos. Isso trava a casa do item 1 da seção 6.
7. **Pelicano Branco.** `PLACES.md:56` o põe na borda da Selve Sombria; `PLACES.md:95`, na Selve Profunda. Afeta a casa da defesa do vilarejo (`08-selve-profunda.md:163`), contada aqui na Selve Profunda pelo documento de ambiente.
8. **Euler.** `mundo-topologia.md:352` dá a cada mestre um interior na superfície, onde se ganha a carta, e `:368` conta 3 interiores na Periferia; `:208-209`, `:361` e `:364` tiram a carta dele da missão das vielas, que é dungeon.
9. **Dungeon do arco do Tusk.** `21-helion-tusk.md:140` e `:145` descrevem uma dungeon na Zona do Silêncio; `mundo-topologia.md:58` dá 2 dungeons à Zona, com conceitos próprios (`:119-120`), e `mini-mapa.md:28` diz que não há terceiro slot.
10. **Caverna dos Perdidos.** Sub-local com cena de enredo (`PLACES.md:91`), fora da dungeon da Selve Sombria (`09-selve-sombria.md:10-13`), fora da lista do §4.2 (`mundo-topologia.md:316-319`) e fora do §5.
11. **M1, M2 e M3.** `mini-mapa.md:21` e `:26` os tratam como lugares secretos; `mundo-topologia.md:62` põe o M3 fora do cômputo das 13; o §5 (`mundo-topologia.md:338`, `:339`, `:343`) não diz se eles estão dentro dos 21, e a soma 55 (`:293-294`) depende disso. `mini-mapa.md:54` descreve o M2 em três camadas, contra "1-2 salas + 1 puzzle" do próprio `:26`.
12. **Biblioteca Cintilante.** Parada obrigatória da cadeia da Kola (kola `:169-173`; subsolo `:47-51`), anexo da Catedral-Mãe (`PLACES.md:127`), cujo lugar é desconhecido (`PLACES.md:36`): nenhuma das 13 áreas a contém.
13. **Pontos de frase.** `mundo-topologia.md:436` entrega a este item quantos cabem por área, e nenhuma das cinco colunas pedidas os mede.
14. **Teto paralelo.** `arcontes.md:137`, que é proposta, limita a dois nomeados por área, somando combate e presença; presença não tem coluna aqui, e combate consome a coluna de encontros.
15. **Cronovisor.** `cronovisor.md:180` diz que a missão de pagamento cabe no orçamento da Periferia (área); `cronovisor.md:100` e `:104-106` a põem dentro da dungeon das vielas, que é linha própria.
16. **Orla como subseção.** `08-selve-profunda.md:152` chama a Orla Recursiva de subseção da Selve Profunda; `mundo-topologia.md:23` a trata como área própria, de tier 3. Afeta a casa do tutorial de Selve.

## 11. Guarda da GW-38

Este documento conta enigmas e nunca diz regra, padrão ou solução de nenhum; quem precisar do conteúdo de um enigma vai à linha citada. Frase-guarda: qualquer solução em que o jogo aponte a resposta contradiz esta decisão.

---

Última revisão: 22/12/2026.
