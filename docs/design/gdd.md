# GusWorld — Game Design Document (1-page)

Versão: 0.2 (pré-produção, F1.12-REFRESH 2026-06-02; higienização de stack 2026-06-23). Escopo solo G1, engine própria C++23 sobre GlintFx, PC Linux v1 (Windows pós-v1), single-player.

---

## 1. Tagline

RPG turn-based de prodígio-hacker de 11 anos que compila feitiços como código e prevê inimigos como xadrez, entre uma metrópole ciber-gótica e uma floresta tecnorgânica regida por matemática.

---

## 2. Pillars

Detalhe completo em [[pillars]]. Resumo decisório:

1. **Lógica vence força** — SIM turn-based + predição; NÃO QTE/twitch/HP-sponge.
2. **Magia é sistema formal computável, natureza é matemática** — SIM cartas com sintaxe + fractais visíveis; NÃO RNG opaco / lore místico.
3. **Triângulo de hardware é a interface** — SIM upgrades em Óculos / Matriz / Tavus-Drive; NÃO habilidade sem origem técnica.
4. **Prodígio de 11 anos, não herói adulto** — SIM tom analítico / vulnerável / curioso; NÃO power-fantasy adulta / edgy.
5. **Contraste multipolar com 2 âncoras (cidade × Selve)** — SIM paleta/áudio/mecânica distintos por 8 settings; NÃO setting como decoração genérica.

---

## 3. Aesthetic alvo (MDA — LeBlanc)

Ordem de prioridade:

1. **Challenge** — puzzle/combat exigem leitura de sistema, não reflexo.
2. **Discovery** — Selve Sombria como espaço de leis matemáticas a decifrar; cidade como rede de segredos a hackear.
3. **Expression** — montagem do Codex de Conjuros e build de Gus é assinatura do jogador.

Secundárias toleradas (não decisórias): Narrative, Fantasy. Ignoradas: Sensation, Fellowship, Submission.

---

## 4. Core loop (30s-2min)

```
SCAN (óculos) → VER o que existe (objeto interativo, estado, silhueta); o padrão, quem deduz é o jogador
   ↓
PLANEJAR (matriz amplifica info: range, fraqueza, próximo movimento)
   ↓
EXECUTAR (Tavus-Drive: jogar carta, prever vetor, resolver puzzle)
   ↓
FEEDBACK visível (<150ms): grid holográfico atualiza, inimigo telegrafa, recurso muda
   ↓
PROGRESS (XP de análise, carta nova, fragmento de lore, upgrade de hardware)
   ↺ repeat
```

Verb dominante: **decifrar**. Sub-verbos: scanear, compilar, prever.

---

## 5. Meta loop

- **Sessão (30-60min):** atravessar 1-2 nós do bioma atual, resolver 1 puzzle-âncora + 2-3 encontros de combate, ganhar 1-2 cartas novas ou 1 fragmento de upgrade de hardware.
- **Sessão-a-sessão:** desbloquear nova carta-tipo, novo módulo de hardware (upgrade em 1 dos 3 vértices), nova área.
- **Long-term (fim da campanha):** atravessar os três atos, com os 13 fins de capítulo (§7.2), montar 2-3 decks especializados, decifrar a verdade-âncora da Selve Sombria, enfrentar boss final que exige uso coordenado dos três vértices do hardware.

Sem grind: progressão é linear-narrativa, não farmável. Replay opcional via builds alternativas de deck.

---

## 6. Mecânicas-âncora (3, integradas a combat + puzzle + aventura)

### 6.1 Sintonização Ortodôntica (scan/range)

**Verb:** scanear. **Vértice:** Matriz Ortodôntica amplifica os Óculos.

Em **combate turn-based**, o jogador já vê de graça, sobre cada inimigo, o tipo da próxima ação, o alvo e o dano aproximado. Gastar 1 ponto de ação ativa o scan pago: o número exato, a área, se o golpe é rápido ou forte, quanto falta para ele agir, a sequência do turno no inimigo de várias ações, o HP e a fraqueza elemental e, com upgrades, os buffs e debuffs ativos (decisão do líder de 07/12/2026). Trade-off: ação gasta em scan é ação não gasta em ataque.

Em **puzzle/aventura**, o scan mostra só o que existe: que um objeto é interativo, o estado dele e a silhueta, nunca a regra, a fórmula nem o método (GW-38; decisão do líder de 07/12/2026). O padrão do bioma (a sequência nos galhos das árvores, o pulso bioluminescente, o canto de criatura) está no mundo para o jogador observar e deduzir; decifrá-lo é trabalho dele, e é isso que abre passagem, identifica caminho seguro ou expõe o "bug" (inimigo-vírus) escondido. O efeito visual de ver o ruído por trás do caos fica como enfeite, sem passagem que dependa dele.

Upgrade-tree no vértice Matriz: ganho de range (escuta ecolocalização de longe), filtros (ignora ruído eletromagnético da cidade), e modo "sonar maxilar" passivo que destaca anomalias no minimapa. Pillar servido: 1, 2, 3.

### 6.2 Compilação do Codex (TCG-style combat)

**Verb:** compilar/jogar. **Vértice:** Tavus-Drive executa.

Em **combate turn-based**, o Gus leva para a luta uma mão-loadout montada fora do combate: **cinco cartas comuns e um espaço único de especial**, que aceita uma especial ativa, passiva ou mista (híbrida), uma por luta (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 41; detalhe em `mecanicas/deck-mao-sistema.md` §4 e §8c). As cinco comuns são o ponto de partida do tamanho da mão, que cresce pela árvore de habilidade e pelo equipamento (decisão do líder de 23/12/2026). A coleção fica no bolso da roupa, com capacidade que cresce quando a Inácia costura bolsos novos (decisões do líder de 30/12/2026; `deck-mao-sistema.md` §8c). Cada carta = `tipo + modificador + alvo` (sintaxe diegética legível: ex. `RAIZ.elétrica → área-3x3`). Não há compra nem sorteio de carta em combate: a mão inteira fica disponível a luta toda, e por turno o jogador joga o que a mana (recurso de compilação) e a recarga permitem (`deck-mao-sistema.md` §2). O playtest mede se alguém equipa especial passiva no espaço único. Cartas combinam: `Código de Raiz` + `Pulso Elétrico` = armadilha elétrica em área; combos são receitas determinísticas, não RNG.

A mão é montada fora de combate, na bancada (`deck-mao-sistema.md` §5). Carta não se fabrica, só se copia (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 42): a especial vem só por progresso narrativo, a comum vem de loja, saque e achado (`deck-mao-sistema.md` §6.1), e a cópia caseira ou pirata fica na bancada do mercado negro, com os riscos dela (`mecanicas/cartas-hardware-pirataria-energia.md` §15). Trade-off: deck especializado (4 cópias da mesma carta) vs versátil (variedade).

Em **puzzle/aventura**, cartas têm uso ambiental: `Código de Raiz` abre caminho em parede orgânica, `Pulso Elétrico` ativa terminal corrompido. Mesma carta resolve combate e puzzle — recompensa duplo-uso.

Anti-degeneração: sem carta "win-button"; mana cresce no turno limitando combos premium ao mid-late. Pillar servido: 1, 2, 3.

### 6.3 Vetores do Gambito (predição xadrez tática)

**Verb:** prever. **Vértice:** Óculos Táticos projetam.

Em **combate turn-based**, após scan, o jogador pode gastar 1 ponto de ação para sobrepor um tabuleiro holográfico no campo: vê trajetória prevista do inimigo no próximo turno (alvo, dano, área). Com upgrade, vê 2-3 turnos à frente para um inimigo escolhido. Alternativa: gastar 1 ponto para **forçar recuo** ou **redirecionar vetor** de um inimigo, sacrificando dano no turno atual.

Em **puzzle/aventura**, mesmo tabuleiro decifra movimento de patrulhas (stealth opcional na cidade) e prevê trajetória de projéteis ambientais na Selve (pólen-vírus, esporos balísticos).

Sinergia com 6.1 e 6.2: scan dá input, gambito dá output, deck é a ferramenta. Os três vértices do hardware se manifestam aqui em ciclo. Anti-degeneração: prever 100% destrói desafio — predição custa AP, falha contra inimigos com "intent caótico" (mini-bosses específicos), e party de 3 personagens limita micro-controle. Pillar servido: 1, 3.

---

## 7. Estrutura geral

- **Duração total:** escopo fechado e definido por conteúdo (campanha principal + puzzles opcionais); sem número de horas fixado — a duração se mede quando houver cena jogável.
- **Capítulos:** 13 fins de capítulo, em três atos (§7.2). Depois do último vem a subida à Cúpula e o final do jogo.
- **Biomas:** 2 macro-biomas (Megacidade ciber-gótica, Selve Sombria tecnorgânica); **8 settings de identidade visual/sonora/mecânica distinta** distribuídos entre eles. Detalhe completo: [[pillars]] §Pillar 5.
- **Party:** Gus + **6 companions canônicos**: Cauã "Volt" Berenger, Iara "Lumen" Koslov, Bento "Requiem" Chevalier, Linda "Siren" Neumann, Dante "Grid" Alencar (traidor), Jaci "Proxy" Vanderbist. Em combate: Gus + 2 ativos rotativos. Detalhe: `docs/narrative/characters/party.md`.
- **Progressão qualitativa** (os três vértices, Óculos, Matriz e Tavus-Drive, funcionam desde o começo, no básico; decisão do líder de 26/12/2026, 10:30):
  - Ato 1: o jogador controla só o Gus, e o Cauã entra na party na missão de abertura; os três vértices no básico, ~10 cartas. Tutorial diegético.
  - Primeira metade do Ato 2: 2 companions, ~20 cartas, primeiros upgrades de hardware.
  - Da segunda metade do Ato 2 em diante: deck-building real, boss exige coordenação dos três vértices + party.

Sem level numérico estilo "Gus Lv 47". Progressão por **módulos de hardware** + **cartas desbloqueadas** + **fragmentos de lore decifrados**. Curva de poder: sigmoid (lenta-rápida-platô) para evitar power-creep no late.

### 7.1 Topologia de acesso ao mundo (princípio canônico, criador 2026-07-12)

**O mundo não tem barreiras artificiais hard.** Nada de parede de pedra sem explicação, hitbox invisível, ou mensagem quebra-4ª-parede tipo "área liberada no nível X": os personagens nunca sabem que estão num jogo. O acesso a cada área é sempre por dois mecanismos, nunca por trava dura:

- **Gating por DIFICULDADE:** áreas mais distantes da origem são mais perigosas (ecossistema + inimigos mais duros), não trancadas. O jogador pode tentar chegar a qualquer área desde o início; o risco escala com a distância, não uma porta fechada.
- **Gating por ÁREA ESPECIAL CONTORNÁVEL:** algumas passagens só se abrem com algo diferenciado (item/carta/habilidade). Uma vez destravadas, essas passagens viram **atalhos** entre dois pontos: elas NUNCA são o único caminho pra alcançar o resto do mundo, só encurtam ou facilitam uma rota que já era alcançável de outro jeito.

Cross-ref: seed `MUNDO-TOPOLOGIA-AREAS` #7 (`docs/design/brainstorm-backlog.md`, "Topologia de acesso: tudo acessível desde o começo, dificuldade por distância"). Aplica a toda área principal do jogo (cf. §7 acima); exemplo em uso: a dungeon da Zona do Silêncio no arco Helion Tusk (`docs/design/roster-analogos/21-helion-tusk.md`) soft-gateia por dificuldade, e o lockdown estilo Faraday dentro dela é contornável por item, não trava dura de progresso. **A única trava de acesso do jogo fica dentro da última masmorra** (decisão do líder de 23/12/2026): a cadeia de idas e vindas da Kola-SG3-12262, na Selve Profunda, tranca o avanço dentro daquela masmorra, nunca o acesso a uma área. Cada fechadura da cadeia é mostrada antes da chave, e cada perna concluída ganha um atalho permanente (`docs/design/mundo-topologia.md` §1 e §9). As listas de encontros obrigatórios de cada ato são travas de história: a história espera, e nenhuma porta fecha (decisão do líder de 25/12/2026, entrada das 17:53; `docs/design/mundo-topologia.md` §6.1). A porta soterrada entre os Dutos Infernais e a masmorra sob o Edifício Vance tranca só um atalho: a masmorra de oito níveis se entra pelo alçapão do subsolo, sob o tapete da bancada pesada (decisão do líder de 23/12/2026; `docs/design/dungeons/subsolo-vance-disco-de-ouro.md`).

### 7.2 Os 13 fins de capítulo (decisões do líder de 30/12/2026)

**Capítulo** quer dizer uma coisa só em todo o projeto: o trecho da história entre duas viradas. Ele acaba quando uma pergunta que o jogador já tinha se fecha e outra se abre ("Fecha uma e abre outra (Recomendado)"; "Valem os 13 (Recomendado)"). Capítulo não é ato, nem área, nem tipo de lugar.

Regras de todo fim de capítulo:

1. Fecha uma pergunta que o jogador já tinha e abre uma só.
2. Só abre pergunta que este jogo responde.
3. Acontece onde se salva, nunca no meio de uma masmorra.
4. Deixa "salvar e sair" à mostra, sem pressa.
5. A conversa do grupo, quando houver, vem antes.
6. Nunca abre nem fecha com a solução de um enigma (GW-38: qualquer solução em que o jogo aponte a resposta contradiz esta decisão).
7. Os seis do meio, um por arco do Ato 2, funcionam em qualquer ordem.

Os nós são os de `docs/narrative/caminho-do-jogador.md`.

| # | Nó | Fecha | Abre | Onde a nova se responde | Onde se salva |
|---|---|---|---|---|---|
| 1 | CJ1.09 | O que fazia os aparelhos dos vizinhos agirem errado? | Por que o artefato fala e não escuta? | fim 2 | porta da masmorra |
| 2 | CJ2.00a | Por que o artefato fala e não escuta? | Quem mais espera para falar? | os encontros com os Mestres | casa do Mestre que falou primeiro, ou porta da masmorra, se for o Faraday |
| 3 | CJ2.CAU | O que aconteceu na Subestação 7? | Aonde leva a porta que acabou de se abrir? | andando por ela, e CJ3.06 | quartel dos runners |
| 4 | CJ2.IAR | Quem é o homem por trás do selo do bilhete? | O que a empresa faz com o que aprende sobre cada pessoa? | o catálogo, no Ato 3 (CJX.08) | Setor Mirage |
| 5 | CJ2.BEN | Por que a Ordem rachou? | O que ficou atrás do lacre da catedral? | a missão da chave, no Ato 2 | uma catedral em uso |
| 6 | CJ2.LIN | O que dizia a mensagem? | De onde a empresa vai transmitir? | fim 9 | ponto fixo na Zona do Silêncio |
| 7 | CJ2.DAN | Para quem a FIR trabalha de verdade? | O que aconteceu com o doutor do aparelho do Gus? | o esconderijo do Dante, depois da traição (CJ3.01a) | Ferrovelhos ou Periferia |
| 8 | CJ2.JAC | O que adoeceu o vilarejo? | A recusa da Jaci segurou mesmo o Patch-Zero? | os sinais no vilarejo, dias depois | vilarejo do Pelicano Branco |
| 9 | CJ2.99 | De onde a empresa vai transmitir? | Quem, perto do Gus, está do lado dela? | fim 10 | Núcleo, na saída da torre |
| 10 | CJ3.03 | Quem, perto do Gus, estava do lado dela? | Por que ele fez isso? | a Caverna dos Perdidos, em todos os caminhos (CJ3.08 ou CJ3.16) | apartamento dos Vance |
| 11 | CJ3.06 | Por que o Brunus sumiu? | O que a floresta precisa para sarar? | fim 12 | porta da masmorra |
| 12 | CJ3.07 | O que a floresta precisa para sarar? | Aonde levam as três pedras? | as saídas da arena (CJ3.15) | ponto fixo no coração da floresta |
| 13 | CJ3.10 | Como se chega à Cúpula? | O que espera lá em cima, sem volta? | CJ3.12 | último ponto fixo antes da subida, com o aviso |

- **O fim 7 não aponta o traidor:** a pergunta sobre o doutor é do jogador, e nada na cena olha para o Dante.
- **Dependem de texto por escrever:** os fins 1 e 2, da confirmação de que é o rádio que deixa o Gus responder ao Faraday (`docs/narrative/misterios.md`, MI-103); e o fim 11, do motivo do sumiço do Brunus (MI-05).
- **Os lugares de salvar** seguem a proposta da tabela de ligações (`mecanicas/proposta-tabela-de-ligacoes.md`), que espera a aprovação do líder.

---

## 8. Métrica de sucesso

**Meta principal: time-to-fun ≤ 5 minutos, até a primeira dedução que funciona, ainda em casa** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 48). Em playtest interno com os três testadores da família (Petrus, Gus Dragon e [Iagows](https://github.com/iagows)), o jogador novo, sem briefing, precisa chegar em até 5 minutos de gameplay real à primeira dedução que funciona, no quarto do Gus, com o scan nos objetos do quarto e o teste da carta que a abertura já prevê (`gus-abertura.md` §2). A dedução é do jogador: o scan mostra só o que existe, o estado e a silhueta, e o jogo confere só a resposta certa (GW-38). Qual é essa dedução segue em aberto no desenho do beat 1 (`gus-abertura.md` §2, "A BRAINSTORMAR"). Se a meta falhar, o onboarding é refeito (`onboarding-vs.md` §8).

**Meta secundária, medida à parte: o primeiro combate.** O tempo até a primeira vitória em combate se registra separado da meta principal e não decide sozinho o refazer do onboarding. Alvo provisório para o combate: de 3 a 5 minutos, com teto de 8, conferido no playtest (decisão do líder de 23/12/2026).

Outras secundárias (não bloqueantes): "would play again" ≥70%, taxa de conclusão da campanha ≥40% em primeira run.

Plano de medição: `docs/qa/playtest_plan_vs.md`.

---

## 9. Cortes explícitos (NÃO está no escopo G1)

- Multiplayer / co-op / PvP.
- Open-world / mundo persistente.
- Romance / morality system / múltiplos finais (1 final + variantes mínimas).
- Voice acting (apenas texto).
- Mocap / cutscenes pré-renderizadas (usar in-engine).
- Dynamic difficulty adjustment (corte `C-06` do GW-29): o jogo nunca muda a dificuldade sozinho. O jogador escolhe a dificuldade, um dos quatro modos de `mecanicas/modos-morte.md` (G3, decisão do líder de 25/08/2026), ao criar o save, e pode baixá-la a qualquer hora, com aviso e confirmação, mas nunca subi-la; no save Hardcore ela não muda. Fora a consequência que cada dificuldade dá à derrota, a única ajuda que depende de quantas vezes o jogador perdeu é a oferta do Fácil, depois de três derrotas na mesma luta e fora das duas lutas finais (decisões do líder de 23/12/2026 e de 24/12/2026). O modo sem pressa é opção à parte e não muda a dificuldade.
- **Companions com afinidade:** banidos o simulador de namoro e o medidor de afeto romântico (corte `C-12` do GW-29). Fora da cerca, e dentro do jogo, fica o morador com nome que lembra do que o jogador fez: até três fatos por pessoa (a testar), sem número nem aviso na tela, e três jeitos de tratar o Gus, fechado, normal ou amigo. Toda mágoa tem um gesto que conserta, e nada fecha área, loja, hospital nem história. Quem insiste num assunto que o Gus não escolheu também muda de jeito. Os companheiros ficam fora da regra, porque a relação deles anda pela história (decisões do líder de 04/08/2026 e de 30/12/2026). A regra inteira e as 21 pessoas estão em `mecanicas/pessoas-que-lembram.md`.
- Mais de 2 macro-biomas.
- DLC / season pass / live-service.
- Console port no MVP (Linux v1; Windows export template preparado mas ship pós-v1).
- **Tradução:** inglês entra no lançamento; conteúdo em pt-br e inglês na 1.0, com a estrutura de internacionalização (de pé desde F2-S.11) já em uso pleno. Ver `B9`/`D19` no `TODO.md`.
- Mod support / in-game editor.
- **Achievements:** o jogo tem conquistas (`mecanicas/conquistas.md`), e **placar e ranking entre jogadores continuam cortados** (`C-08`, `GODS_LAWS.md`; o jogo é single-player, `C-01`). A conquista ganha fica no álbum da máquina, no jogo salvo e na Steam. Quem fala com a Steam é uma ponte separada: um programa fora do jogo e fora do GlintFx, que vai só no pacote da loja; uma chave nas opções desliga o envio (decisões do líder de 23/12/2026).
- Tutorial wall-of-text / cinemática de abertura > 90s.
- Número de horas fixado para a campanha: o escopo se fecha por conteúdo, no orçamento de cada área e de cada dungeon, e a campanha é longa por desenho, na ordem de meses de jogo (corte C-15 do GW-29).

Crafting não é corte, mas carta não se fabrica, só se copia (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 42): as estações do grupo fazem só poções, cartuchos, calibrações e implantes (`mecanicas/economia.md` §7), carta vem de loja, saque e achado (`mecanicas/deck-mao-sistema.md` §6.1), e a cópia caseira ou pirata de carta fica na bancada do mercado negro (`mecanicas/cartas-hardware-pirataria-energia.md` §15; `mecanicas/cartas-technomagik.md` §2.2 a §2.4). Economia de cidade também não é corte, mas é conteúdo a especificar, não prometido no escopo (`economia.md` §0.3).

---

**Última revisão:** 30/12/2026: as pessoas que lembram, sem número (§9), pela decisão do líder de 30/12/2026. Revisão anterior: 30/12/2026: os 13 fins de capítulo e um sentido só para "capítulo" (§5, §7, §7.2), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: os três vértices funcionam desde o começo, no básico (§7), pela decisão do líder de 26/12/2026 (10:30). Revisão anterior: 26/12/2026: no Ato 1, o jogador controla só o Gus e o Cauã entra na party na missão de abertura, pela decisão do líder de 26/12/2026 (09:55). Revisão anterior: 24/12/2026: §9, linha da dificuldade: o jogo nunca muda a dificuldade sozinho, o jogador pode baixá-la e nunca subi-la, ela não muda no save Hardcore, e a oferta do Fácil, fora das duas lutas finais, é a única ajuda que depende de derrotas, pelo corte `C-06` emendado em 24/12/2026 e pelas decisões do líder de 23/12/2026 e de 24/12/2026.

**Revisão anterior:** 23/12/2026: §9, linha das conquistas: álbum da máquina, jogo salvo e Steam, com a ponte separada e a chave que desliga o envio, pelas decisões do líder de 23/12/2026; §7.1, a porta soterrada tranca só um atalho e a masmorra sob o Edifício Vance se entra pelo alçapão, pela decisão do líder de 23/12/2026.
