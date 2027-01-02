# Design Pillars — GusWorld

**Status:** Revisão 1 — concluída em sessão colaborativa com criador supremo (2026-05-15). Validado ponto-a-ponto. **Canônico.**

Toda feature do jogo responde: "qual pillar serve?". Não serve = corta.

---

## Anti-pillars (boundaries — o que GusWorld NÃO é)

### Fundamentais (não-negociáveis)

- Não é action-RPG real-time. Combate é turn-based com prep livre.
- Não é open-world. Estrutura é hub central (GusWorld City) + radiais (missões de companion).
- Não é roguelike. Narrativa linear com escolhas curadas, sem run procedural.
- Não é multiplayer. Single-player puro, sem cooperativo ou competitivo.
- Não é dark gratuito. **Toda escuridão serve a propósito narrativo claro** — sem edgy pra ser edgy, sem grimdark sem esperança, sem body horror, sem exploração de trauma infantil pra impacto barato.
- Não é grind-fest com level cap 99. **Knowledge Progression** (ver §Sistemas-âncora) substitui grind — repetir inimigo reduz XP e aumenta conhecimento.
- Não é "Magic: The Gathering completo" — colecionável **ENXUTO**, não TCG expansível infinito. **Modelo de DUAS CAMADAS (evolução consciente de pillar, líder 2026-07-16 — a distinção comum×especial virou o eixo de design):** as **ESPECIAIS** (20 dos mestres + a SUPER de Tusk) são **únicas, curadas, adquiridas SÓ in-game por progresso narrativo** (Tavus-Eco, condicionado ao rádio do padre Landell sintonizado / forja; nunca compra/craft/drop) e formam uma **classe PROTEGIDA** (não podem ir pro deck morto). As **COMUNS** são um **pool FINITO e curado** (template de arquétipos × 5 famílias) que o jogador **MONTA e ADQUIRE** via loja (compra/venda), loot de missão/luta (garantido E aleatório) e achados na exploração; carta não se fabrica nas estações do grupo, só se copia, na cópia caseira ou pirata da bancada do mercado negro (decisão do líder de 07/12/2026). Deck em campo + mão como loadout, mestria por uso. Ver `docs/design/mecanicas/deck-mao-sistema.md`.

### Boundaries de gênero/forma

- Não é metroidvania. Sem mapa interconectado físico-gated; companions destravam settings narrativamente.
- Não é souls-like. Sem permadeath default, sem stamina-management, sem morte-como-progressão.
- Não é visual novel. Diálogo serve narrativa; combate/exploração são core.
- Não é tactics-grid (XCOM / Fire Emblem). Combate turn-based de party fixa, sem posicionamento em grid.
- Não é fotorrealista. Pixel-art 2D, paleta restrita (style guide define).
- Não é deck-builder roguelike (Slay the Spire). Deck é narrativo + cartas curadas, não randomized run-based.
- Não é tutorial wall-of-text. Onboarding orgânico via jogo, sem pop-ups explicativos.

### Boundaries comerciais/técnicas

- Não é IAP / microtransação. Single-player gratuito e de código aberto (FOSS), zero monetização in-game.
- Não é always-online. Sem requisito de conexão; save local.

---

## Pillar 1 — Lógica vence força

**Frase-âncora:** Combate e exploração são resolvidos por análise, predição e combinação — nunca por reflexo, dano bruto ou grind.

### Mecânicas que servem

- **Active turn-based** sem timer no turno do jogador; **timed inputs opcionais** dão bônus (skipável sem punição).
- **Modo sem pressa** (acessibilidade; decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 33): com o modo ligado, toda escolha com tempo espera o jogador, inclusive a escolha da carta do Volta entre mana e vida (`TODO.md` P5; `roster-analogos/_EFEITOS-ESCOLHIDOS.md`, linha 14) e o relógio de missão na batalha (`TODO.md` G5 e F4; `mecanicas/missoes-cronometradas.md`). Com o modo ligado, nenhuma pressa reprova nem tira prêmio, salvo o bônus da missão cronometrada (decisões do líder de 23/12/2026, "Acessibilidade, itens 1 a 4" e "Mini-mapa, id no mapa, parede falsa e modo sem pressa"): fora da batalha o relógio de missão continua correndo, mas estourar o tempo só perde o bônus da missão, em qualquer dificuldade, como no Médio, e o desafio de rota continua para quem quer esse bônus; o registro da luta só avança quando o jogador aperta; o bônus dos timed inputs opcionais da linha acima vem sem apertar; as anotações do Patch-Zero que somem em segundos esperam o jogador e só somem depois de lidas (decisão do líder de 30/12/2026); e os códigos de setas aceitam pausa. Fora disso, a dificuldade continua igual. O jogador liga e desliga o modo: num jogo novo, o jogo pergunta ao começar, e a escolha muda depois nas opções (decisão do líder de 23/12/2026). O modo é também uma das quatro escolhas da tela de proteções da primeira abertura (Pilar 4, seção "Acessibilidade").
- **Compilação do Codex** em duas camadas (evolução de pillar 2026-07-16): especiais únicas curadas (só narrativa, protegidas) + comuns num pool bounded que o jogador monta/adquire; deck em campo + mão-loadout, mestria por uso.
- **Telegrafia em duas camadas** (decisão do líder de 07/12/2026): de graça, sobre cada inimigo, o tipo da próxima ação, o alvo e o dano aproximado; pela leitura dos óculos, que custa uma ação, o número exato, a área, se o golpe é rápido ou forte, quanto falta para ele agir e a sequência do turno. Vetor do Gambito complementa.
- **RNG calibrado**: hit/dodge/crit com % visível; Gambito permite forçar re-roll ou cancelar; RNG **decai com knowledge** (Knowledge Progression).
- **Puzzles ambientais** que ensinam o sistema.
- **Quem pode mentir** (decisões do líder de 30/12/2026): os aparelhos do Gus, as anotações do Diário e a tela de luta nunca mentem. Pessoas, coisas e aparelhos dos outros podem enganar. O sinal aparece na tela antes da escolha e não depende de som sozinho. O prejuízo é de créditos, tempo, caminho ou item comum, nunca uma peça única, uma área, o jogo salvo ou um pedaço da história. Palpite errado do Gus não é mentira, e o Diário o escreve como palpite; anotação de outra mão no Diário traz sempre um sinal visível. As perdas que a história já decidiu ficam fora desta regra, como a carta do Faraday que queima e a perda no fim de cada arco, porque acontecem com todo jogador. Na luta, só o inimigo trapaceiro blefa, e a tela mostra o alvo verdadeiro (`combat.md` §13.3); a lista de quem engana está em `mecanicas/cartas-hardware-pirataria-energia.md` §14.

### Anti-mecânicas

QTE; real-time twitch; HP-sponge boss; dano inflacionado por level; "spam habilidade vence"; aleatoriedade que pune skill sem mitigação.

---

## Pillar 2 — Magia é sistema formal computável, natureza é matemática

**Frase-âncora:** Toda magia é diegética como sistema formal computável (em silício OU em substrato mecânico/analógico); todo bioma da Selve obedece padrão matemático observável pelo jogador.

> **Reformulação canônica:** o eixo agora é "sistema formal computável", para acomodar **Bento "Requiem"** (magia heráldica em relojoaria mecânica de latão) — relógio mecânico É state machine, só substrato diferente que silício.

### Mecânicas que servem

- **Sintaxe de cartas** legível e curada: tipo + modificador + alvo, gramática internamente consistente.
- **~200 combinações pré-planejadas** + **5-10 combos secretos** descobríveis por experimentação.
- **Inimigos especiais = bugs/vírus**; debug = puzzle.
- **Fractais e padrões numéricos recorrentes visíveis** na flora da Selve; o padrão está no próprio mundo, à vista, e quem o lê é o jogador. O scan dos óculos mostra só o que existe: que o objeto é interativo, o estado dele e a silhueta, nunca a regra, a fórmula nem o método (lei do enigma, GW-38; decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, "Lei vence, textos ajustados").
- **Ruído Coerente (Perlin/Simplex) como standard de RNG natural** — determinístico, seedable, multi-octave, fractal real. Usado em geração de bioma, padrões de spawn, comportamento de fauna passiva, textura procedural.
- **Diegético, como enfeite:** no modo scan, os óculos táticos do Gus podem mostrar o gradiente de ruído por trás do "caos aparente" como efeito visual, só em lugar onde nenhuma passagem depende dele. O efeito não carrega informação de enigma e nunca substitui a leitura do jogador (GW-38; decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`).
- **Caos calibrado em camadas:**
  - Maioria da Selve: **caos determinístico** (parece caos, é Mandelbrot).
  - **Fronteira final / Patch-Zero**: caos genuíno irredutível — limite do conhecimento, núcleo de terror narrativo.
  - **Caos novo por tentativa** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`): contra o Patch-Zero, o comportamento caótico sai diferente a cada nova luta, mesmo que o jogador repita as escolhas depois de recarregar. É uma das duas exceções à regra de que recarregar repete o resultado (a outra é a ordem dos golpes dos chefes, sorteada de novo a cada tentativa, `combat.md` §4 e §13), e a gravação da partida continua reproduzindo tudo exatamente (`combat.md` §13).
  - **Contraste no combate:** o Sterling, como todo chefe, repete a cada tentativa as mesmas fases e os mesmos golpes, com a ordem dos golpes sorteada de novo a cada tentativa, e a carta de prever continua valendo; o Patch-Zero é o caos que sai novo a cada tentativa (decisões do líder de 07/12/2026 e de 23/12/2026; `combat.md` §13).

### Antagonista coerente

**Sterling Locke** opera em arco A→B: começa como **exploit** (joga dentro do sistema buscando bugs) → evolui pra **reescritor de compilador** (reescreve regras). Perde o controle de **Patch-Zero** (caos genuíno), que achou e tentou domar, e ele escapa para a rede internacional.

### Anti-mecânicas

"Magia misteriosa" sem regra; RNG opaco; fauna com comportamento arbitrário; lore místico sem analogia computacional; "fé" como mecânica.

---

## Pillar 3 — Triângulo de hardware é a interface

**Frase-âncora:** Toda habilidade do Gus passa por **Óculos Táticos** (input/scan), **Matriz Ortodôntica** (range/amplificação) ou **Tavus-Drive** (executor). Mecânica nova encaixa no triângulo ou justifica exceção explícita.

**O hardware no corpo do Gus (decisões do líder de 26/12/2026):** tudo o que ele usa é vestível e foi criado por ele, e nada é implantado; o único fixo é o aparelho dentário, a Matriz Ortodôntica. O Tavus-Drive é um mini computador no antebraço esquerdo, montado sobre a placa Lemon-Gama dele, que ele modificou, e precisa de módulos para funcionar; a lanterna é um deles, e o Gus não começa com ela: acha a lanterna na sucata da cidade, antes da primeira dungeon. O Tavus-Drive tem vagas limitadas para módulos, que crescem 2, 3, 5 e 8; o jogador escolhe o que liga, e só troca fora da dungeon (decisão do líder de 26/12/2026, 09:55). Função e ajuste disputam as mesmas vagas: a lanterna, o Módulo de Rastro, a filmadora, o Cache de Pulso, os três cartuchos, o Realocador, que dá uma carta a mais na mão, e as cinco peças de mestria (`mecanicas/deck-mao-sistema.md` §5); os Óculos e a Matriz seguem com uma peça cada. A história abre as vagas: 2 no começo; 3 quando o rádio liga; 5 depois de três arcos de companheiro, quaisquer que sejam; 8 no começo do Ato 3 (a testar). Nas três aberturas, a de 3, a de 5 e a de 8 vagas, o Gus ajusta o aparelho numa cena curta na bancada, e as falas são com o líder. O Emissor do Tesla não ocupa vaga: vai com o rádio, na mesma placa. No último nível, cada uma das onze peças com nível deixa escolher um de dois jeitos (`mecanicas/economia.md` §7.6) (decisões do líder de 30/12/2026). Os óculos especiais, o aparelho dentário e o Tavus-Drive funcionam desde o começo do jogo, no básico (decisão do líder de 26/12/2026, 10:30). A antena no lado esquerdo da cabeça também é dele, e as exo-botas continuam como mais um aparelho vestível do Gus (decisão do líder de 26/12/2026, 12:51).

### Mecânicas que servem

- **Upgrades plugados em um dos três vértices**.
- **Sinergias entre vértices** (ex: Óculos + Matriz = scan de longo alcance).
- **UI diegética** que reflete o hardware ativo.
- **Companions B+C híbrido:**
  - Alguns sem hardware (habilidades inatas/treinadas — Cauã reflexos, Iara psicologia)
  - Outros com 1 vértice próprio / hardware análogo individual (Bento relojoaria, Jaci bio-ampolas)
  - **Dante exceção Pillar 3 invertida (meta-hardware)**: NÃO tem vértice próprio. Opera root nos vértices dos outros (instala componentes alheios + manipula hardware dos companions). Paralelo embrionário do 4º elemento Sterling (Locke Core + Rede). Foreshadow estrutural traição canon (D.1 rootkit). Cross-ref lore-bible:188.
- **7 árvores de skill paralelas** (Gus + 6 companions), cada uma alinhada à tech/perfil do dono:
  - **Auto-mode**: IA sobe upgrade conforme arquétipo do personagem; onde o caminho se divide, a personalidade dele escolhe o lado (decisão do líder de 30/12/2026)
  - **Manual**: jogador escolhe o ramo e, onde o caminho se divide, o lado; pode trocar de lado pagando, na Recompilação e fora da luta (decisões do líder de 23/12/2026 e de 30/12/2026)
  - **XP individual** por participação em combate + **boost narrativo offscreen** para o companion que não está na dupla da luta (ganha XP automático e não defasa)

### Antagonista coerente

**Sterling Locke tem 4º elemento proprietário (Locke Core + Rede Distribuída)** que Gus NÃO TEM nem terá. Vantagem corporativa: implante neural cortical (Locke Core) + enxame de drones/proxies (Rede). Gus combate **decodificando**, não copiando — coerência etimológica "Locke = fechadura". Luta do Sterling na Cúpula, em 2 fases: derrota Rede → expõe Locke Core → decodifica via knowledge farming. Quando ele cai, a última luta é contra o Patch-Zero, que o restaurou, com os cinco, na arena que vira floresta (decisões do líder de 23/12/2026).

### Anti-mecânicas

Habilidade "vinda do nada"; magia sem origem técnica; upgrade genérico "+10% dano"; inventário desconectado do corpo do Gus.

---

## Pillar 4 — Prodígio de 11 anos, não herói adulto

**Frase-âncora:** Gus resolve por inteligência, curiosidade e otimização — tom analítico, não power-fantasy. Mundo é sombrio; protagonista é luminoso (luminosidade reforjada, não ingênua).

### Mecânicas que servem

- **Diálogo técnico-precoce**, humor de nerd.
- **Vulnerabilidade física**: HP baixo, sem combate físico bruto, depende de hardware + companions.
- **Mentores adultos derrotados** que Gus ajuda; **adultos = antagonistas ou ausentes**.
- **Vitórias por descoberta**, não por força.
- **Companions peers 11-14**: todos crianças/adolescentes. Sem adultos ofuscando.

### Arc do Gus — multifase A+B+C+D

- **Ato 1**: A (puro otimista, inocência intacta).
- **Ato 2 progressivo**: B+C (perde inocência gradual, amadurece mantendo essência).
- **Pós-traição Dante (ato 3)**: D (trauma agudo, endurece).
- **Final**: reconcilia — luminosidade **reforjada** pela experiência, não destruída.

Arc clássica de iniciação heroica: perde → recupera → integra.

### Game over — 4 modos escalonados por dificuldade

A morte de Gus tem consequência mecânica distinta por nível (default = **Médio**; detalhe canônico em `docs/design/mecanicas/modos-morte.md`, decisões do líder 2026-07-03/10). O jogo nunca muda a dificuldade sozinho: o jogador a escolhe ao criar o save e pode baixá-la a qualquer hora, com aviso e confirmação, mas nunca subi-la, e no save Hardcore ela não muda (corte `C-06`; decisões do líder de 23/12/2026 e de 24/12/2026). Os quatro níveis:

- **Fácil**: HP=0 → reload do último save (game over JRPG clássico); o que se aprendeu do inimigo naquela luta fica, como única exceção (decisão do líder de 30/12/2026). Depois de três derrotas na mesma luta, o jogo oferece seguir a história como se o jogador tivesse vencido, sem prêmio, e essa vitória sem prêmio ainda entrega o que a história exige; quem recusa continua tentando, e as duas lutas finais ficam fora da oferta. Aceitar a oferta conta como luta pulada (decisões do líder de 23/12/2026 e de 24/12/2026; detalhe em `docs/design/mecanicas/modos-morte.md` §1, e o efeito nas conquistas em `docs/design/mecanicas/conquistas.md` §5.11). É uma oferta que o jogador aceita ou recusa, e a dificuldade não muda sozinha (corte `C-06`).
- **Médio** *(default)*: HP=0 → whiteout no Hospital com perdas (economia Fibonacci, `economia.md` §3).
- **Difícil**: HP=0 → respawn deslocado + stats quase-zero (Selve Sombria se criatura matou / casa destruída se humano), recuperação por marcos. Enquadramento **técnico** (fail-safe corrompido, log glitchado, sem testemunha nem reconhecimento de "quase-morte") — protege a exclusividade do Dragon Victory.
- **Hardcore/Hell** *(unlock pós-zerar o Difícil, preso à máquina)*: HP=0 → **kernel panic puzzle** como ÚLTIMA CHANCE (resolve = sobrevive; falha = **permadeath** real). Save isolado, cifrado+selado, apagado na morte: depois dela, o jogo não consegue mais carregar o save (decisão do líder de 24/12/2026).

### Companions — imortais com incapacitação

- HP=0 do companion = **incapacitado** (não morto).
- Gus **carrega/leva** companion pro **hospital**.
- **Cura gratuita demora** (tempo de jogo passa); **cura paga é rápida** (gasta moeda).
- Implica economia/moeda como sistema obrigatório (ver §Sistemas-âncora).

### Temas dark calibrados

**Classificação, numa frase só (decisões do líder de 23/12/2026 e de 30/12/2026):** indicado a partir de 16; protagonista de 11; feito para jogar junto. A dificuldade das lutas e dos enigmas é outra coisa e continua calibrada para 14. Quem tem menos de 16 joga no modo protegido até o responsável liberar o resto (`mecanicas/trava-dos-pais.md`). A regra do que se mostra se parte em duas listas.

**A proteção do Gus, fixa em qualquer idade:** não mata gente, não vira soldado, sem carne à mostra nele, sem romance, sem palavrão ("que horror" é o limite, `sinopse.md`).

**O que o mundo em volta mostra, que segue a classificação (hoje 16).** No modo protegido o fato é o mesmo, e 19 cenas mudam só no jeito de contar (`mecanicas/trava-dos-pais.md` §5):

**SIM:** morte de NPCs off-screen ou estilizada (compila erro + dissolve); a morte do Dante em cena e sem discurso: no tiro, a câmera vai para a mãe, ele entrega o cordão uma vez só, junto da quinta das cinco falas, sem ferida à mostra, e "executar" continua fora (decisões do líder de 23/12/2026 e de 25/12/2026); vício digital não-glorificado; exploração corporativa de crianças órfãs (subtema Sterling); traição íntima (Dante); bullying / isolamento como backstory. **Sangue:** **pouco** em batalha (gota leve, não jato), e nenhum no modo protegido, + indicador "ferido" andando (postura, mancando).

**NÃO:** suicídio; abuso físico explícito; sexualidade entre crianças; drogas reais; gore; **linguagem profana zero** (nem "droga"/"merda" — limpa total); fan-service edgy.

**A única exceção à lista do NÃO (decisões do líder de 30/12/2026):** os contos antigos da Biblioteca, no modo aberto. São histórias de verdade, de séculos atrás, contadas como foram escritas e com desenho detalhado e não realista. Algumas têm ferimento à mostra, morte de criança, o suicídio de uma mãe e um rei que quer casar com a própria filha. Antes dos 16 anos só abrem com a autorização do responsável, e nada da história do jogo depende delas (`docs/narrative/biblioteca-cintilante.md` §9). Conteúdo sexual e ataque a um povo ficam fora também ali.

### Acessibilidade (P4 estende WCAG)

Indicador de HP baixo é **multimodal**: sangue + animação de postura + ícone + barra HP. Sangue NÃO é único marker (daltônicos não veem vermelho contra cenário). No modo protegido não há sangue, e os outros três sinais dão a mesma informação.

Regras do jogo inteiro, decididas pelo líder em 23/12/2026 (`docs/decisoes-do-lider.md`, "Acessibilidade, itens 1 a 4", "Acessibilidade, itens 1 (confirmação), 6 a 8", "Acessibilidade, itens 10 a 13", "Som, itens 9, 10, 11, 13 e 14; duas conquistas" e "Dor auditiva, letra, glossário e frase do Cauã"):

- **Clarões e movimento:** por padrão, os efeitos ficam como estão desenhados. A opção "reduzir clarões e movimento" troca o clarão por um escurecimento suave e desenha o tremor de tela e a falha de imagem na versão calma, e um aviso curto sobre clarões aparece na primeira abertura do jogo, na tela de proteções. Onde o clarão mora: `mecanicas/battle-anim.md` §3.3, `mecanicas/battle-screen.md` §3.3, `mecanicas/core-loop-exploracao.md` §4 e `docs/art/vfx-combate-familias.md`, princípio 6.
- **Falha de luz do Tavus-Drive:** a luz falha devagar, e o jogador pode desligar essa falha nas opções (decisão do líder de 01/01/2027, 20:11, verbatim: "Pode (Recomendado)"). Sem a falha de luz, o chiado e a tela do Tavus-Drive continuam avisando. A luz nunca pisca mais de três vezes por segundo.
- **Som que informa:** todo som que informa tem par na tela, sempre ligado: uma onda, um ícone ou um texto curto, desenhado pelo GlintFx. Nenhuma pista depende de o som vir da esquerda ou da direita, e a Zona do Silêncio se resolve inteira pelo que se vê. O sussurro do Patch-Zero também tem par na tela, tão discreto quanto o som (decisão do líder de 23/12/2026; `docs/narrative/characters/patch-zero.md`, canal 2). No menu de opções, "descrever sons" serve à música e ao som de ambiente que só dão clima; o menu não tem "legendas", porque o jogo não tem voz humana (corte `C-04`); a única exceção, as gravações históricas, sempre tem tradução escrita na tela.
- **Dor auditiva de propósito:** a cena da revelação da traição do Dante tem dor auditiva de propósito, na sobreposição das duas versões do tema dele (`docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §2). Um aviso na abertura do jogo diz que há momentos de som desconfortável de propósito. Nas configurações, a opção de manter a dor auditiva vem ligada por padrão, e desligá-la suaviza a sobreposição.
- **Cor nos enigmas:** em todo enigma, nenhuma peça se distingue só pela cor; no vitral das quatro cores, cada cor de vidro tem também a sua textura gravada no próprio vidro (`docs/design/dungeons/areas-secretas/catedrais-vitral-quatro-cores.md` §1). O que distingue a peça é estado do mundo, à vista de todos, e não aponta a resposta (GW-38).
- **Letra:** na tela-base de 1920x1080, o tamanho base da letra é o dobro do tamanho natural da fonte, e todo texto fica nesse tamanho base ou no dobro dele, nunca menor. A opção "letra grande" dobra as falas, o Diário e o texto de carta.
- **Fácil:** a oferta depois de três derrotas na mesma luta está na seção "Game over", acima.
- **Tela de proteções da primeira abertura:** na primeira vez que o jogo abre, antes do logo e de qualquer efeito, uma tela curta traz quatro escolhas: tamanho da letra, reduzir clarões e movimento, modo sem pressa e descrever sons. As escolhas ficam guardadas para o computador (é configuração, GW-18 e GW-25), valem para todos os jogos salvos e mudam a qualquer hora, inclusive no meio da luta. Ao carregar um jogo antigo, o padrão é manter os controles atuais. Ela não pede senha e é separada da trava dos pais (`mecanicas/trava-dos-pais.md`).
- **Limites declarados:** o jogo segue sem voz humana (corte `C-04`), com uma única exceção: as gravações históricas, sempre com tradução escrita na tela. Uma página pública de acessibilidade, dentro do jogo e no site, lista o que o jogo tem e o que não tem.
- **Régua e teste:** a régua de acessibilidade do jogo é o nível básico da lista pública de acessibilidade em jogos (Game Accessibility Guidelines, nível "Basic"), mais os números de contraste e de clarões da norma de acessibilidade da web (WCAG 2.2). Um programa livre conta os clarões em gravações do jogo; ele só confere e não entra no jogo (LEI ZERO). No primeiro teste com a família, um dos três testadores joga um trecho com uma mão só e outro trecho sem som, e as telas passam por um filtro de daltonismo (`TESTES.md`, exceções, linha A3; `docs/qa/playtest_plan_vs.md` §5).

### Anti-mecânicas

Romance; gore explícito centrado no Gus; fan-service edgy; dilema moral cínico adulto; "kid soldier" treinado em armas; power-fantasy adulta.

---

## Pillar 5 — Contraste multipolar com 2 âncoras (cidade × Selve)

**Frase-âncora:** O mundo de GusWorld é organizado em **8 settings de identidade visual/sonora/mecânica distinta**, ancorados pelo contraste **megacidade ciber-gótica × Selve Sombria tecnorgânica**. Cada setting é arena dramática de um companion ou antagonista — nunca decoração genérica.

> **Reformulação canônica:** o mapa de poder agora é "multipolar com 2 âncoras" — o contraste cidade×Selve permanece **eixo temático fundador**, mas o mundo se expressa em 8 polos satélites que orbitam esse eixo.

### Os 8 settings

| # | Setting | Vínculo operacional | Identidade-síntese |
|---|---|---|---|
| 1 | **GusWorld City** (Núcleo Metropolitano) | Gus | Circuito impresso 3D, neon ciano, grid ortogonal pra xadrez holo. **Hub central** persistente. |
| 2 | **Catedrais de Neo-Sylvania** | Bento "Requiem" | Gótico arcaico, vitrais digitais, latão envelhecido, acústica reverberante solene. |
| 3 | **Dutos Infernais** (subterrâneo) | Cauã "Volt" | Catacumbas reconfiguradas, plasma luminescente, arcos voltaicos, navegação vertical. |
| 4 | **Periferia Industrial** (Ferrovelhos) | Dante "Grid" (traidor) | Sucata, fuligem carbono, hardware descartado, matéria-prima infinita. |
| 5 | **Setor Mirage** (entretenimento) | Iara "Lumen" | Holo-publicidade sobreposta, refração instável, desorientação espacial. |
| 6 | **Zona do Silêncio** (antenas mortas) | Linda "Siren" | Cânion tecnológico, silêncio gótico, ruído branco estático. |
| 7 | **Selve Sombria** (fronteira tecnorgânica) | Jaci "Proxy" | Biomassa programada, padrões numéricos recorrentes visíveis, esporos sintéticos, fauna biocibernética. |
| 8 | **Catedrais de Silício + Cúpula Sterling** (ato 3) (canon Pillar 5 setting 8 = a Cúpula, palco das duas últimas lutas do ato 3, a do Sterling e a do Patch-Zero; NÃO confundir com environments/08-selve-profunda.md, que é o setting Selve Profunda, o fim da viagem, sem dono) | Sterling Locke | **Mesmo setting, 2 zonas opostas**: exterior = híbrido corrompido (Sterling tentou fundir cidade+Selve, falhou); interior = estéril euclidiano perfeito (santuário negacionista). Na última luta, a arena da Cúpula vira floresta (decisões do líder de 23/12/2026). |

### Mecânicas que servem

- **Setting = arena mecânica do companion** ou antagonista. Cada cenário tem features que favorecem habilidade do dono.
- **Hub + radiais**: cidade GusWorld é hub navegável persistente; missões companion são incursões radiais (vai → cumpre → volta).
- **Hub evolui visualmente** conforme jogo progride: Sterling expande controle → neon vira frio, drones aumentam, NPCs somem.
- **O Ato 2 segue os arcos de recrutamento dos companions** (D de C.1 narrativo), e cada arco fecha com um fim de capítulo: cada companion tem cidade própria + missão pessoal pré-recrutamento + arc convergente com Gus.
- **Ninguém sai do grupo, fora o Dante** (decisão do líder de 30/12/2026): dois companions lutam com o Gus, e os outros continuam por perto e conversam nos pontos de save. O jogador monta a dupla que quiser, e na última luta entram os cinco.

### Estrutura por ato

**Capítulo** é o trecho da história entre duas viradas: acaba quando uma pergunta que o jogador já tinha se fecha e outra se abre, sempre onde se salva, com "salvar e sair" à mostra. São 13 fins de capítulo, um no Ato 1, oito no Ato 2 e quatro no Ato 3 (decisões do líder de 30/12/2026); a lista está em `docs/design/gdd.md` §7.2.

- **Ato 1**: cidade (o jogador controla só o Gus, e o Cauã entra na party na missão de abertura; introdução ao mundo + 1-2 recrutamentos).
- **Ato 2**: incursões radiais (recruta resto dos companions, explora 5-7 settings).
- **Ato 3**: Catedrais de Silício corrompidas (Dante revela traição) → masmorra final na Selve Profunda, o fim da viagem → ritual do Núcleo Kernbrot, clímax do arco Jaci → subida pelas drenagens → duas lutas seguidas na Cúpula Sterling: a do Sterling, em 2 fases (Rede + Locke Core), em chão de cidade, e, depois do ponto de retomada, a do Patch-Zero, a última, com os cinco, em chão de floresta. Os finais se escolhem na arena, depois da luta. A Caverna dos Perdidos vem antes da luta do Sterling na redenção bem-sucedida do Dante, e depois do clímax nos outros caminhos (decisões do líder de 05/09, 23/12 e 24/12/2026; `docs/narrative/arco-principal.md`, Ato 3).

### Paletas e soundscape

Decidido pelo líder em 07/12/2026 (`docs/decisoes-do-lider.md`, linha 29): uma paleta por área, agrupadas nas oito famílias de cenário, e oito ambientes sonoros com variação por área; o guia de arte (`docs/art/style-guide.md`, hoje com 2 paletas, cidade e Selve) se reescreve por essa regra no item `D77`. Cada paleta e cada ambiente se definem em **modo colaborativo com `art-director` + `audio-designer-composer`**. Os oito ambientes sonoros foram aprovados pelo líder em 23/12/2026, alinhados às famílias do guia de arte (`docs/art/style-guide.md` §4.5), e o desenho de cada um está em `docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §4.

### Anti-mecânicas

Zona híbrida genérica; reuso de assets entre settings sem propósito narrativo; bioma intermediário "para variar"; setting como decoração desconectada de mecânica.

---

## Sistemas-âncora derivados (referência cruzada)

Decisões colaterais que emergiram da revisão dos pillars e merecem doc próprio em `docs/design/mecanicas/`:

### Knowledge Progression System (anti-grind real)

Cada kill de inimigo rende **XP** e **conhecimento** até o teto de vitórias do tipo; depois do teto, não rende nenhum dos dois.

- **XP por kill** (decisões do líder de 23/12/2026): só adianta os pontos da árvore e some da tela quando a árvore fecha (`docs/design/mecanicas/arvores-de-habilidade.md` §7); o diferencial por zona segue (`docs/design/mecanicas/knowledge-progression.md` §4)
  - A única trava contra a repetição, também para o conhecimento, é o teto de vitórias por tipo e por dificuldade no encontro repetível (`docs/design/mecanicas/economia.md` §2.2)
  - Depois do teto, o encontro se resolve sozinho e paga zero crédito e zero experiência
  - A luta marcada no mapa fica fora do teto e paga uma vez só
- **Previsibilidade**: +X% por kill (até 100% = RNG zerado pra esse inimigo)
- **Wiki/Lore**: +X% por kill no **Diário do Gus** (max 1 pág comum / 4 pág mestre-chave)
- **Carta mestria**: ortogonal — cresce por **uso da carta**, não por kill; conta só o primeiro uso de cada carta por luta, por qualquer um do grupo; o máximo chega em 13 lutas (a testar), e três cartas comuns da mesma família no máximo dão a peça de mestria da família (decisões do líder de 30/12/2026; `docs/design/mecanicas/deck-mao-sistema.md` §5)

**Trade-off do jogador:** farmar = vira "Vector" analítico (RNG menor, mais opções táticas) MAS XP definha rápido. Quem não farma joga com mais mistério/risco.

Doc dedicado: `docs/design/mecanicas/knowledge-progression.md`.

### Hospital + Economia

Implicação direta de P4 (companions incapacitados).

- Companions HP=0 = incapacitado → Gus carrega pro hospital
- Cura gratuita (demora — tempo de jogo passa)
- Cura paga (rápida — gasta moeda)
- **Moeda do jogo necessária** → convoca `economy-designer` em modo colaborativo pra modelar sources/sinks/inflação

Doc dedicado: `docs/design/mecanicas/hospital-economia.md` (a criar).

### Diário do Gus (UI canônica)

Wiki in-game paginada que registra Knowledge Progression, nas quatro abas aprovadas de `docs/narrative/diary/ui-spec.md` §2. Sub-seções:
- **Bestiário** (inimigos, 5 estágios de documentação por espécie, `docs/narrative/diary/entries-fichas-bestiary.md` §5)
- **Combos:** a coleção e a mestria das cartas vivem na tela de montar o baralho, a bancada (`docs/design/mecanicas/deck-mao-sistema.md` §5), e o Diário só ganha uma página escrita pelo Gus, na aba 1, Manuscrito, a cada combo secreto descoberto por qualquer membro do grupo (estrutura em `docs/narrative/diary/ui-spec.md` §2.1.1; decisões do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 31, e de 23/12/2026).
- **Lore** (mundo, facções, settings, eventos)
- **Companions** (perfis, arcs, mini-quests)
- **Diagnóstico de hardware** (status do triângulo do Gus — vai mostrar degradação sutil pela sabotagem de Dante; foreshadowing)

### Skill Trees (7 paralelas)

Uma por personagem da party (Gus + 6 companions). Auto-mode + manual. XP individual em combate + boost narrativo offscreen. A árvore tem escolha de verdade: o caminho se divide uma vez em cada ramo, e há nós que mudam o que o personagem faz (decisões do líder de 23/12/2026 e de 30/12/2026). O jogador pode trocar de lado pagando 13 créditos (a testar) por divisão trocada, na Recompilação e fora da luta (decisões do líder de 30/12/2026).

Desenho proposto, a ratificar pelo líder (item `D81`, pela decisão do líder de 07/12/2026): `docs/design/mecanicas/arvores-de-habilidade.md`.

### Dificuldade — 4 modos (Fácil / Médio / Difícil / Hardcore)

- **4 níveis**, cada um com consequência de morte própria (default = **Médio**; escolhida ao criar o save; o jogador pode baixá-la, nunca subi-la; no Hardcore ela não muda; corte `C-06`). Detalhe canônico: `docs/design/mecanicas/modos-morte.md` + seção "Game over — 4 modos" acima.
- **Hardcore/Hell** (unlock pós-zerar o Difícil, preso à máquina): kernel panic puzzle última chance → permadeath; save cifrado/selado apagado na morte, que o jogo não consegue mais carregar.

### Foreshadow Dante traidor

D híbrido (P3 / narrative):
- Foreshadow narrativo: dialogue/comportamento estranho ao longo do jogo
- Foreshadow mecânico: stats do Gus degradam sutilmente (telemetria comprometida)
- Reveal climax explica retroativamente

---

## Como usar este documento

- **Toda feature proposta** responde explicitamente: "qual pillar serve?"
- **Decisões dos pillars são one-way doors** — só revisar com aprovação explícita do criador supremo.
- **Anti-pillars são checklist de rejeição** em design review.
- **Sistemas-âncora** ganham doc próprio assim que entrarem em produção; este aqui é o índice de referência.

**Última revisão:** 30/12/2026: quem pode mentir (Pillar 1), ninguém sai do grupo, fora o Dante (Pillar 3 e Pillar 5), e o que se aprendeu do inimigo fica no Fácil ("Game over"), pelas decisões do líder de 30/12/2026 sobre pessoas e telas. Revisão anterior: 30/12/2026: a classificação em 16, com a dificuldade em 14, o modo protegido e a exceção dos contos antigos (Pillar 4, "Temas dark calibrados" e "Acessibilidade"), pelas decisões do líder de 30/12/2026 (quinta leva). Revisão anterior: 30/12/2026: os 13 fins de capítulo e um sentido só para "capítulo" (Pillar 5, "Estrutura por ato"), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026, 09:40: a cena da bancada nas três aberturas de vaga, o Emissor do Tesla sem vaga própria e os dois jeitos do último nível das peças (Pillar 3); uma divisão em cada ramo da árvore, o lado do modo automático pela personalidade e o preço por divisão (Pillar 3 e Skill Trees); e a mestria no máximo em 13 lutas, só com cartas comuns para a peça (Knowledge Progression), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: o que ocupa as vagas do Tavus-Drive e quando a história abre cada uma, com Óculos e Matriz em uma peça cada (Pillar 3); árvore com bifurcação e troca de lado paga (Pillar 3 e Skill Trees); e mestria pelo primeiro uso de cada carta por luta, com uma peça por família (Knowledge Progression), pelas decisões do líder de 30/12/2026 (07:58). Revisão anterior: 26/12/2026: as exo-botas continuam como vestível do Gus, e a placa Lemon-Gama dele é modificada por ele (decisão do líder de 26/12/2026, 12:51); os óculos especiais, o aparelho dentário e o Tavus-Drive funcionam desde o começo do jogo, no básico (decisão do líder de 26/12/2026, 10:30); as vagas de módulo do Tavus-Drive (2, 3, 5 e 8), a troca só fora da dungeon, a lanterna que o Gus acha na sucata da cidade, antes da primeira dungeon (decisão do líder de 26/12/2026, 10:16), e o Cauã na party a partir da missão de abertura, pela decisão do líder de 26/12/2026 (09:55); o hardware do Gus é todo vestível e criado por ele, nada é implantado e só o aparelho dentário é fixo; o Tavus-Drive é um mini computador no antebraço esquerdo, sobre a placa Lemon-Gama e com módulos, a lanterna entre eles, e a antena no lado esquerdo da cabeça também é dele (Pillar 3), pelas decisões do líder de 26/12/2026 sobre os gadgets.

**Revisão anterior:** 25/12/2026: a morte do Dante em cena e sem discurso, com o cordão entregue uma vez só, junto da quinta fala (Temas dark), pela decisão do líder de 25/12/2026 sobre a morte do Dante; a Selve Profunda é o fim da viagem, sem dono, e a arena da Jaci é a Selve Sombria (Pillar 5, "Os 8 settings"), pela decisão do líder de 25/12/2026 sobre a arena da Jaci.

**Revisão anterior:** 24/12/2026: a dificuldade escolhida ao criar o save, que o jogador pode baixar e nunca subir e que no save Hardcore não muda ("Game over" e Sistemas-âncora), pelo corte `C-06` emendado em 24/12/2026 e pelas decisões do líder de 23/12/2026 e de 24/12/2026; as duas lutas finais fora da oferta do Fácil e a oferta aceita contando como luta pulada ("Game over"), pelas decisões do líder de 24/12/2026; o save Hardcore apagado na morte, que o jogo não consegue mais carregar ("Game over" e Sistemas-âncora), pela decisão do líder de 24/12/2026; o ritual do Núcleo Kernbrot como clímax do arco Jaci e a Caverna dos Perdidos antes da luta do Sterling na redenção bem-sucedida do Dante ("Estrutura por ato"), pelas decisões do líder de 24/12/2026 sobre os pontos em aberto do enredo.

**Revisão anterior:** 23/12/2026: decisões de acessibilidade do líder de 23/12/2026 no modo sem pressa (Pilar 1), na oferta do Fácil ("Game over") e nas regras da seção "Acessibilidade" do Pilar 4, com o tamanho base da letra no dobro do natural na tela-base de 1920x1080 e a opção de manter a dor auditiva, ligada por padrão; decisões de economia do líder de 23/12/2026 na XP e na trava contra a repetição do Knowledge Progression (Sistemas-âncora); a vitória sem prêmio da oferta do Fácil ainda entrega o que a história exige ("Game over"), pela decisão do líder de 23/12/2026; e, nas decisões do líder de 23/12/2026 da revisão da história (12:09) e do Idade 14 (15:15), a classificação em duas listas e a morte do Dante fora de cena (Temas dark), a virada da Cúpula com a última luta contra o Patch-Zero (Antagonista e Ato 3), e o sussurro do Patch-Zero com par visual tão discreto quanto o som (21:35, Acessibilidade). Próxima revisão prevista: após vertical slice (três testadores da família, sem ajuda, pela decisão do líder de 07/12/2026 sobre a primeira fatia, + dados de perf).
