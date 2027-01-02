# Sistema de mapa / mini-mapa (GusWorld)

> **Status:** PROPOSTA do brainstorm interativo do criador (2026-07-13/14), com as partes decididas pelo líder em 25/12/2026 e 26/12/2026 listadas na linha abaixo. Design; implementação é feat seguinte (consome o `.gmap`/tile_map do domínio de mapa). **O criador pediu VÁRIOS brainstorms de detalhe** para os pontos abaixo; este doc CAPTURA as decisões e marca o que falta.
>
> **Decididos pelo líder em 25/12/2026 e 26/12/2026:** o Módulo de Rastro, sem o qual não há mini-mapa nem mapa grande, o lugar dele, na sucata do Pátio, e a revelação só pela exploração, fora a cidade inicial, que é o Núcleo Metropolitano e os Distritos Inferiores (§0); o baú das dungeons extras (§0.1); a ordem do Tab e o mini-mapa em lugar fixo, ligado por padrão (§1); a caneta, o teclado, a borracha, as 8 cores e os desenhos prontos do mapa grande (§1.1); o lugar do Mestre, que não brilha (§4); e, dentro das dungeons, o mini-mapa apagado, o mapa grande com ruído visual e os gastos de bateria (§6). Decididos pelo líder em 01/01/2027: a ordem do Tab, de três passos fora da dungeon e de quatro dentro dela (§1); o caminho andado antes do Módulo, que não entra no mapa (§0); o Fácil, que também precisa do Módulo (§0); o mapa grande dentro da dungeon, com a Gaiola e com a interferência (§6); o que o implante dá e o que se perde ao vendê-lo (§0, §7); as anotações e os desenhos prontos do mapa grande (§1.1); e o Fácil dentro da dungeon, com só o caminho andado (§6). Decididos pelo líder em 01/01/2027, às 20:10 e 20:11: o baú do Hardcore (§0.1), as 8 cores e o texto das anotações (§1.1), e os dois mapas grandes de dentro da dungeon (§1). O resto segue proposta.
>
> **Filtro de produção (dev solo, ver `gus-abertura.md` §filtro de produção):** faseável se o escopo apertar.
>
> **Âncora canônica:** o mapa real é o `.gmap` selado (`reference_formato_mapa_gmap`); o mini-mapa é uma REPRODUÇÃO em escala menor do mesmo tilemap. Cross-ref topologia (`mundo-topologia.md`), gdd §7.1 (sem gate-hard), sistema de dificuldade (`modos-morte.md`), Pillar 2 (magia = software, anomalia = bug), Pillar 3 (loop de hardware: óculos/matriz/Tavus-Drive), save por PEM/Faraday (`save-por-local.md`).

## 0. Princípio central: o mini-mapa é DIEGÉTICO e CONQUISTADO (decisão do criador 2026-07-14)

**O mini-mapa NÃO existe no início do jogo — mesmo com a config LIGADA.** Ele é montado peça por peça via hardware/software que a party encontra, cada camada com uma causa diegética real (Pillar 3 levado ao extremo).

**A primeira peça é o Módulo de Rastro, do Tavus-Drive (decisões do líder de 25/12/2026 e 26/12/2026).** Sem ele não há mini-mapa nem mapa grande (verbatim: "Também só tem mapa grande se encontrar o mesmo item do mini-mapa."). Ele fica na sucata do Pátio (decisão do líder de 26/12/2026, verbatim: "Sucata do Pátio."), e o jogador o acha ainda no começo, antes ou depois da primeira dungeon, conforme o caminho que fizer (verbatim: "ainda no início (antes ou depois da 1a dungeon, depende do jogador)"). O Módulo de Rastro, de nome técnico Trás-Trace, ocupa uma vaga do Tavus-Drive (decisões do líder de 30/12/2026; `economia.md` §7.3). Ele grava o rastro do próprio Gus, e por isso **o mapa só se revela à medida que o jogador explora, exceto a cidade inicial, onde o Gus já mora**, que o mapa já traz inteira (verbatim: "o mapa so vai se revelando à medida da exploração, exceto a cidade inicial onde ele já mora"). A cidade inicial é o Núcleo Metropolitano e os Distritos Inferiores (decisão do líder de 26/12/2026). O caminho andado antes de achar o Módulo não entra no mapa: o rastro vale só dali em diante (decisão do líder de 01/01/2027, 16:48, verbatim: "Só dali em diante (Recomendado)").

Por cima do módulo, são **3 missões paralelas**, e cada uma destrava uma camada:

| Missão | O que encontra | O que destrava | Distância da origem | Dificuldade |
|---|---|---|---|---|
| **1** | **O implante** (implante removível de visão) | **um mini-mapa maior** (decisão do líder de 01/01/2027, 17:45, verbatim: "Um mini-mapa maior (Recomendado)"; o mini-mapa em si vem do Módulo de Rastro, decisão do líder de 25/12/2026) | menor | menor |
| **2** | Um **repositório perdido** (ver §0.1) com código compilável | a **skill de marcar pontos** no mapa (os marcadores/POIs) | média | média |
| **3** | **VRAM extra** (chip minúsculo, montado a partir do repositório) | acaba o **OOM** da GPU que renderiza o mapa → **desliga o glitch/fog** de área distante | **média** (filial da Montadora) | maior |

- **Todas já destravadas (corte C-02 em `GODS_LAWS.md`: não há mundo aberto; o motivo do destrave ainda não está decidido):** a ordem 1→2→3 tem distância+dificuldade crescentes, mas NÃO é obrigatório seguir a ordem.
- **Lotação nos repositórios existentes (decisão do criador 2026-07-14):** as 3 são a recompensa especial de 3 pontos do mapa (reuso, barato):
  - **M1 (implante) → Ferrovelhos** (T2): ferro-velho onde se cata hardware usado; um implante de visão salvado. **É um LUGAR SECRETO do Ferrovelhos (puzzle de reparo + diálogo), NÃO a dungeon de batalha "reduto do Dante" (achado PS-Y10):** a dungeon principal do Ferrovelhos é só-batalhas; o M1 fica à parte, coerente com "repositório leve = lugar secreto".
  - **M2 (código dos marcadores) → Zona do Silêncio** (T3): zona morta/abandonada = repositório de código perdido, silencioso e corrompido.
  - **M3 (VRAM) → FILIAL da Montadora (decisão do criador 2026-07-14, achado PS-Y9):** NÃO na Montadora principal (Tier 4, quase-fim), mas numa **filial de distância MÉDIA**, nos **Ferrovelhos** (uma das frentes do consórcio do Tusk, sem o nome dele na porta), cuja função é **fabricar chips para a fábrica principal**. Assim o conserto do fog chega mais cedo (o Médio+ não navega o jogo todo com névoa). Para **montar o chip de VRAM**, a party precisa de UMA de duas vias (gate dado pelo **gerente da filial**):
    - **(a) Pagar** pela fabricação: **CARO** para o momento do jogo (valor exato = economy-designer; ver `LOOT-REPOSITORIOS` / TODO), OU
    - **(b) Mini-missão de sucata:** buscar **materiais de sucata com sobra** que justifiquem o gasto da empresa (a filial fabrica de graça se a party traz o insumo excedente). Casa com o Pillar econômico ("faz-se dinheiro/valor com trabalho").
- **Reconciliação 13-vs-14 dungeons — RESOLVIDA (decisão do criador 2026-07-14, achados PS-R4+PS-R5):** as 3 missões do mini-mapa são **repositórios LEVES** (tier "lugar secreto": 1-2 salas + 1 puzzle), **NÃO dungeons principais**. Consequências:
  - As **dungeons de `mundo-topologia.md` §4 não ganham vaga com elas** (são 21 na primeira partida e mais 1 no Novo Jogo+, decisão do líder de 30/12/2026). Os 3 ficam **dentro dos 21 lugares secretos** do §5 de `mundo-topologia.md`, em vagas já contadas: M1 e M3 nas 2 dos Ferrovelhos, M2 numa das 3 da Zona do Silêncio; a soma 21 + 34 = 55 fica inteira.
  - A **Zona do Silêncio mantém suas 2 dungeons** (#1 puzzle acústico / #2 mista); o **M2** é um **repositório leve** ao lado delas, não um 3º slot de dungeon.
  - A **filial da Montadora**, nos Ferrovelhos, ganha **1 repositório leve visitável** (o M3), sem virar dungeon; a **Montadora principal** segue "lore/quest, não-dungeon" (encontro do Tusk, endgame).
- **Fog por marco NÃO — a VRAM segue sendo o conserto de vez (PS-Y9):** o criador escolheu ADIANTAR a VRAM (filial média) em vez de fatiar o raio da névoa por marco. O fog continua binário (liga/desliga), só que a chave chega mais cedo.
- **Mapa da ÁREA ATUAL por dificuldade (decisão do criador 2026-07-14, achado PS-Y11; as diferenças por dificuldade do mini-mapa foram mantidas pelo líder em 23/12/2026):**
  - **Fácil:** **zero mapa até achar o Módulo de Rastro** (decisão do líder de 01/01/2027, 16:48, verbatim: "Precisa do módulo (Recomendado)"); achado o módulo, o mapa da área aparece inteiro de uma vez (nota da mesma resposta, 16:48).
  - **Médio, Difícil e Hardcore:** **zero mapa até achar o Módulo de Rastro** — a conquista diegética vale integral; depois, a área se revela só conforme o jogador anda (§2). Consistente com o resto da escala de dificuldade (ex.: névoa só no Médio+).
- **O implante e o Gus (Pillar 3):** os membros da party usam o implante real; o **Gus faz reverse-engineering (RE) no hardware dos implantes da party e cria um app que EMULA a função do implante nos óculos dele.** (O Gus não põe implante; ele hackeia/emula, coerente com os óculos táticos + o triângulo de hardware.)

### 0.1. "Não existem tesouros; existem REPOSITÓRIOS PERDIDOS" (insight canônico, expandido 2026-07-14)

Baús/tesouros clássicos não existem. Detalhamento canônico (nesta seção, §0.1):
- **TODAS as dungeons SÃO repositórios perdidos / corrompidos** (as de `mundo-topologia.md` §4).
- **O loot nunca é dinheiro/joia, com uma exceção só:** o bilhete do baú do altar da Catedrais #2 traz um código que o Tavus-Drive lê, e de 0 a 5 cr caem na conta (decisão do líder de 30/12/2026; `economia.md` §2). Fora ele, o loot é **peça de hardware**, **código compilável** (mais barato) ou **algoritmo** (mais caro), **gravado no SSD da party** até ser **vendido** (vira Crédito na loja, ou token-rádio no Mercado da Sucata Honesta, `economia.md` §2.4) ou **usado**. Preço de venda (decisão do líder de 23/12/2026): o achado pequeno vale **13 a 34 cr**; o objeto grande de masmorra, **55, 89 ou 144 cr**; o preço é o mesmo em qualquer loja (`economia.md` §2).
- **O baú da única dungeon extra que tem baú dá uma peça de valor, não créditos** (decisões do líder de 25/12/2026). O preço de venda dela segue as faixas que o líder aprovou para o baú, pela dificuldade: **21 a 55 cr no Fácil, 13 a 34 no Médio, 8 a 21 no Difícil**. No Hardcore, a peça vale **5 a 13 cr** (decisão do líder de 01/01/2027, 20:10, verbatim: "De 5 a 13 créditos (Recomendado)"; §8, item 11).
- **Dois pools distintos de drop (decisão do criador 2026-07-14, achado PS-R3):** não confundir os dois sistemas canônicos:
  - **Pool A — loot de repositório/dungeon:** hardware/código/algoritmo grande, **só-pra-vender** (Pillar "faz-se dinheiro com trabalho"), exceto os 3 do mini-mapa. É o que este doc descreve.
  - **Pool B — insumos de craft:** os **18 ingredientes** dropáveis de `economia.md` (§ craft F3-Alpha) que **entram em receita** e são **usáveis via compilação**. Não são "loot de repositório vendável"; são matéria-prima de craft.
  - Regra prática: se um drop **entra numa receita**, é Pool B (craft); senão, é Pool A (vender). Os 3 do mini-mapa são a exceção nomeada do Pool A (usáveis, não vendáveis por padrão).
- **Quase tudo do Pool A é pra vender.** Os **ÚNICOS itens do Pool A usáveis pela party** são os **3 componentes do mini-mapa: o implante, a VRAM e a skill de marcadores**. Todo o resto do Pool A (demais hardware/código/algoritmo) é ativo só-pra-vender.
- **Vender/recomprar vale pra implantes E skills.**
- **Axiologia econômica canon:** *"não se acha dinheiro, se faz dinheiro com esforço e trabalho duro"* — o jogador acha ATIVOS e os converte em Crédito ou token-rádio por trabalho (explorar/decifrar/vender); a única exceção é o bilhete do baú do altar da Catedrais #2 (acima). Reforça `ESCOPO.md`, princípio 1.

Casa com Pillar 2 (magia = software) e a compilação-no-cast das cartas.

### 0.2. Conteúdo das 3 missões (coração de cada, decidido 2026-07-14; detalhe fino depois)

- **M1 (implante, Ferrovelhos): reparar / RE um implante quebrado.** A party acha um implante de visão DANIFICADO no ferro-velho; o Gus faz o **reverse-engineering** dele (mini-puzzle de reparo/decifração) e então **emula a função nos óculos** (Pillar 3, RE, software>hardware, a cara do Gus). Barato: 1 puzzle + diálogo.
- **M2 (código dos marcadores, Zona do Silêncio): missão em 3 camadas, e só as duas últimas ficam no lugar secreto.** (1) **atravessar** as ruínas da zona morta (mecânica de silêncio/som-não-propaga) até o servidor, pela superfície aberta da Zona, fora do lugar secreto; (2) **religar o sinal** (a zona é sinal-morto) e (3) **decifrar e compilar** o repositório corrompido são as duas etapas de um enigma só, na sala do servidor (1-2 salas + 1 puzzle, como pede o tier); o resultado é a skill de marcadores. O servidor é o único ponto da Zona onde o sinal volta. Casa com "repositório = código a compilar" + as cartas-lente (Turing).
- **M3 (VRAM, filial da Montadora nos Ferrovelhos): FORJAR o chip.** A VRAM não é achada pronta: a party opera a forja/linha do Tusk pra **fabricar** o chip, com **sucata + materiais de ponta cedidos pelo Tusk + equipamento emprestado**. Amarra na axiologia "não se acha, se FAZ com trabalho" + conecta Ferrovelhos→Montadora.
  - **Clarificação canônica (criador):** as fábricas do Tusk usam sucata pra **baratear a produção E ser eco-friendly**, MAS **não usam só sucata** (são indústrias de tecnologia de PONTA; combinam sucata reciclada + materiais de ponta).
  - **Beat cômico (criador):** em algum ponto aqui, o **Gus se queima de leve na solda elétrica** (perde só **1 HP**, diebegético/humor) e solta uma **rage-line** de hardware (ex.: *"Ai! Viu? É por isso que eu CODO. Software não queima o dedo de ninguém."*; cross-ref o banco de rage em `vozes-party.md`).

## 1. Forma + comportamento visual (decidido 2026-07-14; Tab e mini-mapa, decisões do líder de 25/12/2026)

**Ambos**, com config no menu (mas ver §0: nada aparece antes do Módulo de Rastro):
- **O Tab tem três passos fora da dungeon e quatro dentro dela, e volta ao primeiro** (decisão do líder de 01/01/2027, 17:00, verbatim: "Tab; mapa pequeno, grande do mundo, grande do dungeon se estiver em uma e nada"). Fora da dungeon: mapa pequeno, mapa grande do mundo, nada. Dentro: mapa pequeno, mapa grande do mundo, mapa grande da dungeon, nada. Dentro da dungeon, o mapa pequeno só aparece com a Gaiola ligada ou com a fonte destruída (§6). O mapa pequeno desligado nas opções é pulado (decisão do líder de 01/01/2027, 16:57, verbatim: "Pula o pequeno (Recomendado)"). O mini-mapa é o estado de partida, porque vem ligado por padrão.
- **Mini-mapa em lugar fixo da tela de jogo, NORTE-FIXO** (o canto, proposta de 2026-07-14), raio pequeno ao redor da party (party = ponto/seta no centro). Norte sempre pra cima (mais legível + mais barato que rotacionar). Ligado por padrão; liga e desliga pelo Tab ou nas opções (decisão do líder de 25/12/2026, verbatim: "quero mini-mapa em lugar fixo da tela de jogo, que ativa/desativa com tab ou nas configs (ligado por default)").
- **Mapa grande — DOIS NÍVEIS:** o "grande do mundo" do Tab abre na **ÁREA onde o Gus está** (tilemap real em escala menor); um botão/scroll afasta pro **mapa-múndi das 13 áreas** (nós conectados + distância-dificuldade visível) (decisão do líder de 01/01/2027, 17:02, verbatim: "A área onde o Gus está (Recomendado)"). A aba de mapas do Diário (`docs/narrative/diary/entries-mapas-timeline.md`) mostra o mesmo mapa grande (decisão do líder de 01/01/2027, 16:57, verbatim: "O mesmo mapa (Recomendado)"). O mapa-múndi é barato (nós+linhas, não tiles). As anotações do jogador ficam no mapa grande (§1.1). Dentro de uma dungeon, os dois mapas grandes mostram coisas diferentes. O do mundo mostra a área do lado de fora, como ela já estava revelada, com o Gus marcado na porta por onde entrou, e afasta para as 13 áreas. O da dungeon mostra só os corredores e as salas por onde o grupo andou com a Gaiola ligada, ou depois de destruída a fonte, com o Gus no lugar exato. O nome do lugar aparece no alto de cada um. Com o sinal ligado e sem a Gaiola ligada, os dois abrem com ruído (§6). (Decisão do líder de 01/01/2027, 20:11, verbatim: "Pode (Recomendado)", sobre o texto proposto para os mapas grandes de dentro da dungeon.)
- **Faseável:** se o escopo apertar, mapa grande primeiro, mini-mapa depois.

## 1.1. Anotações no mapa grande: caneta, teclado e borracha (decisões do líder de 25/12/2026)

O mapa grande tem quatro botões:

1. **Caneta:** abre a caneta para desenho livre sobre o mapa, com **8 cores** simples (decisão do líder de 25/12/2026, verbatim: "8").
2. **Teclado:** muda para o modo de posicionar um cursor no mapa e escrever, nas mesmas 8 cores da caneta (verbatim: "botao de teclado que muda para posicionar cursor e escrever [mesmas cores a escolher de texto que a caneta]").
3. **Borracha:** apaga, de uso livre com o mouse ou com as setas do teclado (verbatim: "Deve ter um terceiro botao, de borracha de apagar para uso livre com mouse ou teclas de seta do teclado").
4. **Desenhos prontos:** botão próprio, separado da caneta, do teclado e da borracha (decisão do líder de 01/01/2027, 17:43, verbatim: "Num botão próprio (Recomendado)").

As 8 cores da caneta e do teclado (decisão do líder de 01/01/2027, 20:11, verbatim: "Pode (Recomendado)", sobre a tabela proposta pelo CTO em 01/01/2027). Quatro são claras, com contorno escuro; quatro são escuras, com contorno claro. O contorno é o segundo sinal, além da cor, e aparece em qualquer fundo. O seletor mostra o nome de cada cor escrito, para quem não distingue cores.

| Cor | Tom | Contorno |
|---|---|---|
| branco | `#FFFFFF` | escuro, `#0A0E1A` |
| amarelo | `#FFE135` | escuro |
| azul-claro | `#5CC8FF` | escuro |
| rosa | `#F06AB0` | escuro |
| preto | `#000000` | claro, `#FFFFFF` |
| vermelho | `#8F0F1A` | claro |
| azul | `#1F3FBF` | claro |
| verde | `#1A9650` | claro |

O traço, o texto e o desenho pronto levam sempre o contorno da cor. No traço, o contorno são duas passadas do mesmo caminho: a de baixo mais larga, na cor do contorno, e a de cima na cor da caneta. Enquanto o jogador desenha, o traço em andamento é redesenhado inteiro, as duas passadas, e só entra na camada guardada quando ele solta; senão, o contorno de um pedaço novo cobriria a cor do pedaço anterior. No desenho pronto, o contorno já vem na arte. No texto, vem do GlintFx (`R2D-TEXT-OUTLINE`), e o jogo espera por ele. As larguras se escolhem na primeira cena com o mapa grande. (Decisão técnica do CTO de 02/01/2027, a ratificar.) O laranja fica de fora, porque é reservado ao Gus (`docs/art/style-guide.md` §4.3).

A caneta e o cursor do teclado também andam pelas setas (decisão do líder de 01/01/2027, 17:43, verbatim: "Sim, os dois (Recomendado)").

**Desenhos prontos, como feitos à mão (lista fechada pelo líder):** X, O, setas nas 4 direções, interrogação, exclamação, caveira, casa, cadeado, chave, baú, estrela, círculo grande, linha tracejada, pessoa e moeda. Eles ganham botão próprio, o quarto, como está no item 4 acima.

**Onde valem as anotações:** em todos os mapas grandes, cada um com as suas: o da área, o do mundo (as 13 áreas) e o da dungeon (decisão do líder de 01/01/2027, 17:43, verbatim: "Em todos os grandes (Recomendado)"). O texto escrito no mapa tem o tamanho base da letra, ou o dobro dele com a opção "letra grande" (`docs/design/pillars.md`, Pilar 4), e não muda de tamanho quando o mapa aproxima ou afasta. Cada anotação é uma linha de até 34 letras; Enter termina. O jogo guarda o ponto do mapa onde o texto começa, e não o tamanho; se a linha passar da borda da tela, ela é puxada para dentro. O teclado aceita as letras do português e do inglês, com acentos, os números, o espaço e a pontuação que a fonte do jogo desenha; sinal que a fonte não tem não entra, e o cursor não anda. A lista é fechada, com 128 sinais: os 95 do teclado básico, com o espaço; Á À Â Ã É Ê Í Ó Ô Õ Ú Ü Ç e as minúsculas delas; e “ ” ‘ ’ – — …. A fonte do jogo tem todos (medido em 02/01/2027). Se a fonte mudar, confere-se a lista de novo. O jogo não pergunta ao GlintFx se a fonte tem o sinal. (Decisão técnica do CTO de 02/01/2027, a ratificar.) Emoji não entra: para isso há os desenhos prontos. (Decisão do líder de 01/01/2027, 20:11, verbatim: "Pode (Recomendado)", sobre o texto no mapa.) Quem joga só com controle não escreve até o teclado na tela do GlintFx existir (`SCREEN-KEYBOARD`, depois da 1.0 dele); ele usa caneta, borracha e desenhos prontos. É a mesma situação da resposta secreta (`docs/design/mecanicas/trava-dos-pais.md` §11).

**Dependência do GlintFx (LEI ZERO, GW-05):** o desenho livre, o texto digitado com cursor, os desenhos prontos posicionados e a borracha dependem de funções do framework, e a borracha é feita pelo GlintFx (decisão do líder de 25/12/2026). O pedido está no barramento, em `inbox/glintfx`, na conversa `mapa-anotacoes`; nada disso se contorna no jogo enquanto a função não existir.

## 1.2. Data do jogo, junto do mini-mapa (decisão do líder de 01/01/2027, 21:58)

- **O que aparece:** uma linha pequena no canto, junto do mini-mapa, com a data do jogo no formato `21 / 02 / 0`.
- **Quando aparece:** sempre, enquanto o Gus anda pelo mapa.
- **Quando some:** nas lutas e nas conversas.

## 2. Revelação + fog (com causa diegética)

- **Fog of war (revela ao andar):** área não-visitada = escondida; revela conforme a party caminha, gravada pelo Módulo de Rastro. A exceção é a cidade inicial, que o mapa já traz inteira (decisão do líder de 25/12/2026; §0).
- **Fog/névoa de área distante = OOM de VRAM:** a GPU dos implantes/óculos tem **pouca VRAM** e sofre **OOM** ao renderizar o mapa longe → o distante aparece **corrompido** (ver §3). **A missão 3 (VRAM extra) resolve o OOM e desliga esse fog distante.**
- **Gate por dificuldade:** no **Fácil**, a **VRAM extra vem JUNTO com o implante na missão 1**, confirmado pelo líder em 01/01/2027, 17:45, verbatim: "Continua junto (Recomendado)" (sem animação extra — é só citado em diálogo, algo como *"Veja, tem uns chips de vram aqui, podemos usar nos nossos implantes e você no seu óculos, Gus."*). Logo, no Fácil não há glitch/fog distante desde cedo. Do **Médio pra cima**, a VRAM é a missão 3 separada, então o fog distante persiste até achá-la. (A MESMA fala de diálogo aparece nos outros níveis quando a party enfim encontra a VRAM extra.)

## 3. Estética do fog: DADO CORROMPIDO por OOM (não nuvem) — decisão do criador

O fog distante **não é nuvem**: é **ruído de imagem corrompida** — pixels mal-posicionados/mal-gerados, como um **bitmap/arquivo corrompido** (glitch art / datamoshing / pixel-sorting), **porque é literalmente um OOM de VRAM** na GPU do implante. Tematiza Pillar 2 (magia = software; anomalia = bug) com causa mecânica real.
- **Transição ao descobrir (decidido 2026-07-14):** ao revelar/achar a VRAM, o glitch faz um **de-glitch rápido tipo "compilar/carregar"** — os pixels corrompidos se assentam no lugar em ~0.5s, como um arquivo terminando de descomprimir (o dado "compila" e vira a imagem real, Pillar 2). Barato: um lerp curto de shader / poucos frames.
- **Custo:** BARATO-MÉDIO — shader de corrupção ou overlay de pixels embaralhados sobre os tiles distantes (glintfx pode ajudar no efeito de tela). Sem partícula/animação pesada.

## 4. Marcadores (skill destravada pela missão 2)

Depois de compilar o repositório (missão 2), aparecem no mapa:
- **Sempre:** party; entradas/saídas entre áreas; objetivo atual; **save points / zonas PEM-Faraday**.
- **Pontos de interesse JÁ descobertos:** dungeons, os 20 interiores de mestre, atalhos (pontes do Euler).
- **Segredos "?" — EARNED:** um "?" só aparece num local quando **uma carta/poder/NPC avisa** que há algo ali (ex.: cartas-lente Turing/Dee/Bastiat). NÃO há "?" de todos os segredos por padrão. Ao descobrir, o "?" some. Sinergia com as cartas-lente.
- **Missões (principal/paralela):** **glow neon** ao redor da **área próxima** do objetivo, **sem** o local exato. O lugar do Mestre não brilha (decisão do líder de 25/12/2026): o interior dele só aparece no mapa depois de achado, como os demais pontos de interesse.
- **Config:** o jogador escolhe o que aparece no mini-mapa, mas **NUNCA** há opção de ligar TODOS os segredos (sem cheat "revelar tudo").
- **Estilo dos ícones (decidido 2026-07-14): glífos tech/software minimalistas** (monocromáticos, estilo símbolo de terminal/app; ex.: dungeon = colchetes, save = disquete, mestre = glífo de código, "?" = query). Legíveis por FORMA (não só cor → acessível a daltônicos), baratos (sprites pequenos/vetoriais), coerentes com magia=software e a estética do cockpit.
- **Igual em todos os modos:** a skill de marcar pontos funciona do mesmo jeito em toda dificuldade e não gasta Créditos (decisão do líder de 23/12/2026).

## 5. VRAM: item, slot e peso (decisão do criador)

- **Slot específico no inventário pra a VRAM**, com **arte de trilhas de cobre se interligando** no slot (estética PCB).
- **Peso da VRAM extra = 0** (chip minúsculo, tecnologia avançadíssima).

## 6. Interferência nas dungeons e a carta Gaiola de Faraday (decisões do líder de 25/12/2026 e 26/12/2026)

Dentro de qualquer dungeon, enquanto o sinal está ligado, **não há mini-mapa** (decisão do líder de 25/12/2026, verbatim: "E também não tem mini-mapa! So com a carta gaiola de faraday."; `save-por-local.md` §1.2). **O mapa grande, com o sinal ligado e sem a Gaiola ligada, abre numa tela com ruído visual** (decisão do líder de 26/12/2026, verbatim: "tela com ruído visual"; 01/01/2027, 16:58, verbatim: "Também fica com ruído durante a interferência."). **Com a Gaiola ligada, o mapa grande abre limpo e mostra só o trecho andado com ela ligada** (decisão do líder de 01/01/2027, 16:56, verbatim: "Limpa os dois (Recomendado)"; 16:58, verbatim: "O mapa grande na dungeon mostra o mapa da dungeon por onde se passou depois de usar a carta faraday."). O mapa do mundo, aberto dentro da dungeon com o sinal ligado e sem a Gaiola ligada, também fica com ruído (decisão do líder de 01/01/2027, 17:02, verbatim: "Também fica (Recomendado)"). O mini-mapa volta com a carta **Gaiola de Faraday (EM-Shield)** equipada e ligada, ou depois que o jogador acha e destrói a fonte da interferência daquela dungeon (`save-por-local.md` §2; a fonte só se destrói com o Emissor do Tesla, §2.1). A carta protege o save e o mini-mapa ao mesmo tempo, o que reforça o valor dela. O Módulo de Rastro grava o caminho dentro da dungeon só com a Gaiola ligada (decisão do líder de 01/01/2027, 16:57, verbatim: "Não grava (Recomendado)", para o caso sem a Gaiola ligada, com a interferência ativa). Depois de destruída a fonte da interferência, ele grava sem a Gaiola (17:02, verbatim: "Sim, passa a gravar (Recomendado)"). Com a Gaiola ligada, os marcadores dentro da dungeon mostram só o que já foi visto (decisão do líder de 01/01/2027, 17:43, verbatim: "Só do que já foi visto (Recomendado)"). O chip de VRAM não muda o mapa da dungeon, que só desenha o trecho andado e abre limpo com a Gaiola ligada ou com a fonte destruída. No mapa do mundo, aberto lá dentro, a falha de imagem da área distante segue a regra de fora (§2), com chip ou sem ele. (Decisão do CTO de 01/01/2027, a ratificar pelo líder.) No Fácil, o mapa grande dentro da dungeon mostra só o caminho andado (decisão do líder de 01/01/2027, 17:42, verbatim: "Só o caminho andado (Recomendado)"). Cross-ref `_EFEITOS-ESCOLHIDOS.md` (Faraday).

**Bateria lá dentro (decisões do líder de 26/12/2026; regra completa em `save-por-local.md` §2.3):** salvar gasta carga da bateria, um valor fixo, e o mapa gasta carga por segundo que fica aberto (verbatim: "carga da bateria, valor fixo. Usar mapa gasta valor por segundo que o mapa fica aberto"), e o gasto de cada aparelho é o nominal dele mais o da carta (verbatim: "tudo gasta mais bateria, pois tem o gasto nominal do aparelho + o gasto da carta"). Bateria zerada desliga todos os aparelhos, o do mapa inclusive (verbatim: "Todos os aparelhos."). Esses gastos valem só dentro da dungeon, e os dois mapas, o pequeno e o grande, gastam por segundo enquanto estão abertos; fechar o pequeno com o Tab faz ele parar de gastar (decisões do líder de 01/01/2027, 16:41 e 16:43). Seguem pendentes os números, que são do `economy-designer` (`save-por-local.md` §6, item 8).

## 7. Economia (handoff economy-designer)

- **Vender os implantes:** a party PODE vender os implantes, com **trade-off de perder a feature do mini-mapa**. Com o mini-mapa vindo do Módulo de Rastro (§0), o que se perde ao vender o implante é só o que ele dá (decisão do líder de 01/01/2027, 17:45, verbatim: "Só o que o implante dá (Recomendado)"). O mapa, os marcadores e o chip de VRAM continuam; recomprando, o que o implante dá volta (§8, item 10).
- **Recompra:** depois dá pra comprar de volta no **comércio de um bairro específico**, por **preço alto o bastante pra ser impossível comprar no início do jogo**. **Handoff `economy-designer`** pra achar esse preço (ancorado na curva de Crédito).

## 7.5. Persistência no save (requisito FORTE do criador 2026-07-14: "o engine de save deve ser muito robusto!")

**TODO o progresso do mini-mapa/loot fica no save do jogador — nada se perde** (exceto a penalidade intencional de morte, ex.: Hardcore permadeath). Campos que o schema do save passa a guardar:
- **Hardware/skills:** o Módulo de Rastro; implante por membro da party + o app emulado do Gus; VRAM; skill de marcadores (compilada); implantes/skills vendidos ou recomprados.
- **Exploração:** fog-of-war por área (bitmap de tiles descobertos, o rastro que o Módulo de Rastro gravou); "?" de segredos já resolvidos; POIs achados.
- **Anotações do mapa grande (§1.1):** os traços da caneta, os textos escritos e os desenhos prontos postos, com a cor e a posição de cada um, por mapa. Elas se guardam como lista, na ordem em que foram feitas, e a borracha entra na lista como um traço que apaga. Nunca se guarda a imagem. Só o mapa que está aberto tem camada desenhada na memória de vídeo; ao fechar, ela é solta. (Decisão do CTO de 01/01/2027, a ratificar pelo líder.)
- **Inventário:** conteúdo do SSD (loot de hardware/código/algoritmo em posse); Créditos.
- **Config:** mini-mapa on/off, o que os marcadores mostram, nível de zoom preferido.
- **Estado:** modo de dificuldade.

**Fundação robusta que já existe (herdada, não reinventar):** envelope **AEAD** (cifra+autentica, primitiva vinda do GlintFx — `GODS_LAWS.md` GW-25); `save_version` versionado com **migrators** desde o D1 (campo novo = bump + migrator); **recuperação por backup** + aviso de save danificado/versão-incompatível (commit `db9a185`); **fail-secure** (save duvidoso nunca carrega silenciosamente). Feat do `backend-engineer`: estender o schema do save-domain com estes campos (bump de `save_version` + migrator + teste de roundtrip/tamper).

## 8. Fios abertos — VÁRIOS brainstorms pedidos pelo criador

Fios VISUAIS resolvidos 2026-07-14: mapa grande em dois níveis (§1); mini-mapa de canto norte-fixo (§1); transição do glitch = de-glitch "compilar" ~0.5s (§3); ícones = glífos tech minimalistas (§4); persistência no save (§7.5).

Fios das 3 MISSÕES resolvidos 2026-07-14: lotação (M1 Ferrovelhos / M2 Zona do Silêncio / M3 filial da Montadora nos Ferrovelhos, §0) + coração de cada (§0.2) + **reconciliação 13-vs-14 dungeons** (RESOLVIDA — missões do mini-mapa = repositórios leves fora das dungeons principais, ver §0). Resta: puzzle fino de cada, NPCs envolvidos, blocking.

Restam:
- O **repositório perdido** + **loot** como mecânica geral (o que é, como se compila; tipos+valores de hardware; inventário de códigos/algoritmos: quantos, quais, nomes, efeitos).
- Números (economy-designer): preço de recompra do implante/skills.
- Arte concreta: os glífos de cada marcador + o slot de VRAM (trilhas de cobre); paleta acessível (daltonismo).
- Diálogo canônico da fala da VRAM ("uns chips de vram aqui…") — redação final via `narrative-writer`.
- Feat de código (`backend-engineer`): estender o schema do save com os campos de §7.5 (bump `save_version` + migrator + teste roundtrip/tamper).
- Funções do GlintFx para as anotações do mapa grande (§1.1): pedido no barramento, conversa `mapa-anotacoes`, sem contorno.

Abertos pelas decisões do líder de 25/12/2026 e 26/12/2026, cada um uma decisão do líder:

1. **O caminho feito antes do módulo:** respondido em 01/01/2027 (16:48): o rastro vale só dali em diante (§0).
2. **O Fácil:** respondido em 01/01/2027 (16:48): o Fácil também precisa do Módulo de Rastro (§0).
3. **O M1, o implante:** respondido em 01/01/2027, 17:45: o implante dá um mini-mapa maior (§0), e a VRAM do Fácil continua junto com ele (§2). A conquista "Mapa Montado" conta as três peças do mini-mapa (`docs/design/mecanicas/conquistas.md`, conquista 65).
4. **O que fica lá dentro da dungeon sobre o mapa:** o rastro, o mapa grande e o mini-mapa com a Gaiola estão respondidos (§6). Os marcadores dentro da dungeon, com a Gaiola ligada, estão respondidos em 01/01/2027, 17:43: só do que já foi visto (§6). A VRAM dentro da dungeon: decisão do CTO de 01/01/2027, a ratificar pelo líder (§6).
5. **O Tab com o mini-mapa desligado nas opções:** respondido em 01/01/2027 (16:57): o Tab pula o mini-mapa (§1).
6. **Os desenhos prontos:** respondido em 01/01/2027, 17:43: ganham botão próprio, o quarto (§1.1).
7. **A caneta e o cursor do teclado pelas setas:** respondido em 01/01/2027, 17:43: os dois andam pelas setas, como a borracha (§1.1).
8. **As 8 cores:** respondido pelo líder em 01/01/2027, 20:11 (tabela na §1.1). A medição de contraste e de daltonismo é do CTO, em simulação fora do repositório. A conferência na tela, com filtro de daltonismo, fica para a primeira cena com o mapa grande.
9. **As anotações:** respondido em 01/01/2027, 17:43, quanto a onde valem: em todos os mapas grandes, cada um com as suas (§1.1). O tamanho do texto e as letras: respondido pelo líder em 01/01/2027, 20:11 (§1.1).
10. **Os implantes na economia:** respondido em 01/01/2027, 17:45: ao vender o implante, perde-se só o que ele dá (§7). O Módulo de Rastro não se vende, como toda peça principal do Tavus-Drive (decisão do líder de 30/12/2026; `economia.md` §7.3).
11. **O baú no Hardcore:** respondido pelo líder em 01/01/2027, 20:10: 5 a 13 créditos (§0.1).
12. **O mapa grande e a aba de mapas do Diário:** respondido em 01/01/2027 (16:57): é o mesmo mapa grande (§1).
13. **Dentro da dungeon, o "grande do mundo" e o "grande da dungeon":** o Tab os separa (17:00), e o "grande do mundo" abre na área onde o Gus está (17:02). No Fácil, o mapa grande dentro da dungeon mostra só o caminho andado (respondido em 01/01/2027, 17:42; §6). Em que os dois se diferenciam: respondido pelo líder em 01/01/2027, 20:11 (§1).

---

**Última revisão:** 01/01/2027, 20:11: as 8 cores e a sua tabela (§1.1), o texto das anotações de até 34 letras (§1.1), os mapas grandes de dentro da dungeon (§1), o baú no Hardcore de 5 a 13 créditos (§0.1), a VRAM dentro da dungeon como decisão do CTO (§6, §8) e as anotações guardadas como lista (§7.5), pelas decisões do líder de 01/01/2027, às 20:10 e 20:11, e a forma técnica do CTO. **Revisão anterior:** 01/01/2027, por volta das 17:45: o implante com mini-mapa maior e a VRAM do Fácil junto (§0, §2), as anotações em todos os mapas grandes, a caneta e o cursor pelas setas e os desenhos prontos em botão próprio (§1.1), os marcadores dentro da dungeon e o Fácil com só o caminho andado (§6), e o que se perde ao vender o implante (§7), pelas decisões do líder de 01/01/2027. **Revisão anterior:** 01/01/2027, por volta das 17:02: a ordem do Tab, de três passos fora da dungeon e de quatro dentro (§1), o mapa grande do mundo que abre na área onde o Gus está (§1), a aba de mapas do Diário como o mesmo mapa (§1), o Fácil com o Módulo de Rastro (§0), o caminho andado antes do Módulo fora do mapa (§0), e o mapa grande dentro da dungeon com a Gaiola e com a interferência, o rastro e o gasto de bateria (§6), pelas decisões do líder de 01/01/2027. **Revisão anterior:** 30/12/2026: a conta das dungeons, 21 na primeira partida e mais 1 no Novo Jogo+ (§0, §0.1, §6), pela quinta leva de decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: o nome técnico do Módulo de Rastro (§0), que não se vende (§8, item 10), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: o Módulo de Rastro ocupa uma vaga do Tavus-Drive (§0) e o achado também se vende por token-rádio (§0.1), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: a única exceção à regra do achado, o bilhete do baú do altar da Catedrais #2 (§0.1), pela decisão do líder de 30/12/2026. Revisão anterior: 26/12/2026: o lugar do Módulo de Rastro, na sucata do Pátio, e a cidade inicial, o Núcleo Metropolitano e os Distritos Inferiores (§0); o mapa grande com ruído visual dentro das dungeons com o sinal ligado e os gastos de bateria lá dentro (§6); e a lista de fios abertos da §8, com a VRAM e os marcadores dentro das dungeons e o Emissor do Tesla diante da fonte em aberto (§6, §8), pelas decisões do líder de 26/12/2026.
