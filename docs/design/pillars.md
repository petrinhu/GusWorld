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
- **Modo sem pressa** (acessibilidade; decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 33): com o modo ligado, toda escolha com tempo espera o jogador, inclusive a escolha da carta do Volta entre mana e vida (`TODO.md` P5; `roster-analogos/_EFEITOS-ESCOLHIDOS.md`, linha 14) e o relógio de missão na batalha (`TODO.md` G5 e F4; `mecanicas/missoes-cronometradas.md`); o resto da dificuldade continua igual. O jogador liga e desliga o modo: num jogo novo, o jogo pergunta ao começar, e a escolha muda depois nas opções (decisão do líder de 23/12/2026). Se os timed inputs opcionais da linha acima contam como escolha com tempo é decisão pendente do líder.
- **Compilação do Codex** em duas camadas (evolução de pillar 2026-07-16): especiais únicas curadas (só narrativa, protegidas) + comuns num pool bounded que o jogador monta/adquire; deck em campo + mão-loadout, mestria por uso.
- **Telegrafia em duas camadas** (decisão do líder de 07/12/2026): de graça, sobre cada inimigo, o tipo da próxima ação, o alvo e o dano aproximado; pela leitura dos óculos, que custa uma ação, o número exato, a área, se o golpe é rápido ou forte, quanto falta para ele agir e a sequência do turno. Vetor do Gambito complementa.
- **RNG calibrado**: hit/dodge/crit com % visível; Gambito permite forçar re-roll ou cancelar; RNG **decai com knowledge** (Knowledge Progression).
- **Puzzles ambientais** que ensinam o sistema.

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
  - **Caos novo por tentativa** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`): contra o Patch-Zero, o comportamento caótico sai diferente a cada nova luta, mesmo que o jogador repita as escolhas depois de recarregar. É a única exceção à regra de que recarregar repete o resultado, e a gravação da partida continua reproduzindo tudo exatamente (`combat.md` §13).
  - **Contraste no combate:** o Sterling é a fechadura que se decora; o Patch-Zero é o caos que não se decora (`combat.md` §13).

### Antagonista coerente

**Sterling Locke** opera em arco A→B: começa como **exploit** (joga dentro do sistema buscando bugs) → evolui pra **reescritor de compilador** (reescreve regras). Perde o controle de **Patch-Zero** (caos genuíno), que achou e tentou domar, e ele escapa para a rede internacional.

### Anti-mecânicas

"Magia misteriosa" sem regra; RNG opaco; fauna com comportamento arbitrário; lore místico sem analogia computacional; "fé" como mecânica.

---

## Pillar 3 — Triângulo de hardware é a interface

**Frase-âncora:** Toda habilidade do Gus passa por **Óculos Táticos** (input/scan), **Matriz Ortodôntica** (range/amplificação) ou **Tavus-Drive** (executor). Mecânica nova encaixa no triângulo ou justifica exceção explícita.

### Mecânicas que servem

- **Upgrades plugados em um dos três vértices**.
- **Sinergias entre vértices** (ex: Óculos + Matriz = scan de longo alcance).
- **UI diegética** que reflete o hardware ativo.
- **Companions B+C híbrido:**
  - Alguns sem hardware (habilidades inatas/treinadas — Cauã reflexos, Iara psicologia)
  - Outros com 1 vértice próprio / hardware análogo individual (Bento relojoaria, Jaci bio-ampolas)
  - **Dante exceção Pillar 3 invertida (meta-hardware)**: NÃO tem vértice próprio. Opera root nos vértices dos outros (instala componentes alheios + manipula hardware dos companions). Paralelo embrionário do 4º elemento Sterling (Locke Core + Rede). Foreshadow estrutural traição canon (D.1 rootkit). Cross-ref lore-bible:188.
- **7 árvores de skill paralelas** (Gus + 6 companions), cada uma alinhada à tech/perfil do dono:
  - **Auto-mode**: IA sobe upgrade conforme arquétipo do personagem
  - **Manual**: jogador escolhe ramo
  - **XP individual** por participação em combate + **boost narrativo offscreen** quando companion está fora da party (volta pra cidade dele e ganha XP automático — não defasa)

### Antagonista coerente

**Sterling Locke tem 4º elemento proprietário (Locke Core + Rede Distribuída)** que Gus NÃO TEM nem terá. Vantagem corporativa: implante neural cortical (Locke Core) + enxame de drones/proxies (Rede). Gus combate **decodificando**, não copiando — coerência etimológica "Locke = fechadura". Boss final 2 fases: derrota Rede → expõe Locke Core → decodifica via knowledge farming.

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

A morte de Gus tem consequência mecânica distinta por nível (default = **Médio**; dificuldade **fixa por save**; detalhe canônico em `docs/design/mecanicas/modos-morte.md`, decisões do líder 2026-07-03/10):

- **Fácil**: HP=0 → reload do último save (game over JRPG clássico).
- **Médio** *(default)*: HP=0 → whiteout no Hospital com perdas (economia Fibonacci, `economia.md` §3).
- **Difícil**: HP=0 → respawn deslocado + stats quase-zero (Selve Sombria se criatura matou / casa destruída se humano), recuperação por marcos. Enquadramento **técnico** (fail-safe corrompido, log glitchado, sem testemunha nem reconhecimento de "quase-morte") — protege a exclusividade do Dragon Victory.
- **Hardcore/Hell** *(unlock pós-zerar o Difícil, preso à máquina)*: HP=0 → **kernel panic puzzle** como ÚLTIMA CHANCE (resolve = sobrevive; falha = **permadeath** real). Save isolado, cifrado+selado, destruído de forma irrecuperável na morte (wipe seguro).

### Companions — imortais com incapacitação

- HP=0 do companion = **incapacitado** (não morto).
- Gus **carrega/leva** companion pro **hospital**.
- **Cura gratuita demora** (tempo de jogo passa); **cura paga é rápida** (gasta moeda).
- Implica economia/moeda como sistema obrigatório (ver §Sistemas-âncora).

### Temas dark calibrados

**SIM:** morte de NPCs off-screen ou estilizada (compila erro + dissolve); vício digital não-glorificado; exploração corporativa de crianças órfãs (subtema Sterling); traição íntima (Dante); bullying / isolamento como backstory. **Sangue:** **pouco** em batalha (gota leve, não jato) + indicador "ferido" andando (postura, mancando).

**NÃO:** suicídio; abuso físico explícito; sexualidade entre crianças; drogas reais; gore; **linguagem profana zero** (nem "droga"/"merda" — limpa total); fan-service edgy.

### Acessibilidade (P4 estende WCAG)

Indicador de HP baixo é **multimodal**: sangue + animação de postura + ícone + barra HP. Sangue NÃO é único marker (daltônicos não veem vermelho contra cenário).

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
| 8 | **Catedrais de Silício + Cúpula Sterling** (ato 3) (canon Pillar 5 setting 8 = climax ato 3 Sterling, NÃO confundir com environments/08-selve-profunda.md que é setting Selve Profunda Jaci) | Sterling Locke | **Mesmo setting, 2 zonas opostas**: exterior = híbrido corrompido (Sterling tentou fundir cidade+Selve, falhou); interior = estéril euclidiano perfeito (santuário negacionista). |

### Mecânicas que servem

- **Setting = arena mecânica do companion** ou antagonista. Cada cenário tem features que favorecem habilidade do dono.
- **Hub + radiais**: cidade GusWorld é hub navegável persistente; missões companion são incursões radiais (vai → cumpre → volta).
- **Hub evolui visualmente** conforme jogo progride: Sterling expande controle → neon vira frio, drones aumentam, NPCs somem.
- **Capítulos seguem arcos de recrutamento dos companions** (D de C.1 narrativo): cada companion tem cidade própria + missão pessoal pré-recrutamento + arc convergente com Gus.
- **Companion sai da party** quando arco dele finaliza (volta pra cidade dele); **todos reconvergem no ato 3**.

### Estrutura de capítulos

- **Ato 1**: cidade (Gus solo + introdução ao mundo + 1-2 recrutamentos).
- **Ato 2**: incursões radiais (recruta resto dos companions, explora 5-7 settings).
- **Ato 3**: Catedrais de Silício corrompidas → Cúpula Sterling estéril (todos reconvergem; Dante revela traição; combate final em 2 fases — Rede + Locke Core).

### Paletas e soundscape

Decidido pelo líder em 07/12/2026 (`docs/decisoes-do-lider.md`, linha 29): uma paleta por área, agrupadas nas oito famílias de cenário, e oito ambientes sonoros com variação por área; o guia de arte (`docs/art/style-guide.md`, hoje com 2 paletas, cidade e Selve) se reescreve por essa regra no item `D77`. Cada paleta e cada ambiente se definem em **modo colaborativo com `art-director` + `audio-designer-composer`**. Os oito ambientes sonoros foram aprovados pelo líder em 23/12/2026, alinhados às famílias do guia de arte (`docs/art/style-guide.md` §4.5), e o desenho de cada um está em `docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §4.

### Anti-mecânicas

Zona híbrida genérica; reuso de assets entre settings sem propósito narrativo; bioma intermediário "para variar"; setting como decoração desconectada de mecânica.

---

## Sistemas-âncora derivados (referência cruzada)

Decisões colaterais que emergiram da revisão dos pillars e merecem doc próprio em `docs/design/mecanicas/`:

### Knowledge Progression System (anti-grind real)

Cada kill de inimigo rende **menos XP** mas **mais conhecimento**.

- **XP por kill**: decrescente, escalonado por N apariçoes do inimigo no jogo inteiro
  - Inimigo comum (~20 apariçoes designadas) → -5% XP por kill, +5% lore, +5% previsibilidade
  - Mestre raro (4 apariçoes) → -25% por kill, +25% lore, +25% previsibilidade
  - Boss único (1 apariçao) → 100% nos 3 contadores no kill único
- **Previsibilidade**: +X% por kill (até 100% = RNG zerado pra esse inimigo)
- **Wiki/Lore**: +X% por kill no **Diário do Gus** (max 1 pág comum / 4 pág mestre-chave)
- **Carta mestria**: ortogonal — cresce por **uso da carta**, não por kill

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

Uma por personagem da party (Gus + 6 companions). Auto-mode + manual. XP individual em combate + boost narrativo offscreen.

Desenho proposto, a ratificar pelo líder (item `D81`, pela decisão do líder de 07/12/2026): `docs/design/mecanicas/arvores-de-habilidade.md`.

### Dificuldade — 4 modos (Fácil / Médio / Difícil / Hardcore)

- **4 níveis**, cada um com consequência de morte própria (default = **Médio**; **fixa por save**). Detalhe canônico: `docs/design/mecanicas/modos-morte.md` + seção "Game over — 4 modos" acima.
- **Hardcore/Hell** (unlock pós-zerar o Difícil, preso à máquina): kernel panic puzzle última chance → permadeath; save cifrado/selado destruído irrecuperável na morte.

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

**Última revisão:** 23/12/2026. Próxima revisão prevista: após vertical slice (três testadores da família, sem ajuda, pela decisão do líder de 07/12/2026 sobre a primeira fatia, + dados de perf).
