# Missões cronometradas (tempo real)

> **Status:** Decisão de design fechada via AskUserQuestion (brainstorm líder, 2026-07-18). **Ideia do Gus Dragon** (playtester), referência: as missões cronometradas de *Hollow Knight: Silksong*. Números (minutos, margem) → `economy-designer`/balance. Spec de impl → `gameplay_engineer`.
>
> **Cross-ref:** `docs/design/pillars.md` (Pillar 4 — prodígio analítico), memória `project_morte_dificuldade_canon` (escada de dificuldade), `project_save_dungeon_pem_faraday` (save por local).

## Conceito

Uma missão de **aventura/exploração** (fora do core de combate): o player tem **X minutos de tempo REAL** para ir do **ponto A ao ponto B** do mapa e **fazer/levar algo** antes de o relógio zerar.

> **Suporte do framework (GlintFx, resposta de 30/12/2026, 21:00):** os timers entram no framework: avisos em marcas no meio da contagem, começo de um valor guardado, leitura do valor a qualquer momento, e vários timers ao mesmo tempo, cada um com a sua pausa. Cada timer escolhe se o tempo suspenso do computador conta: um prazo de relógio de parede usa "conta"; o limite diário de jogo usa "não conta". Vale igual no Linux e no Windows. **Ainda não existe: não dá para usar** até o aviso de pronto do framework, com o CI verde.

## Decisões fechadas

- **O relógio corre durante a batalha só a partir do Difícil** (decisão do líder, 24/08/2026, item `G5` — resolve a tensão com o Pilar 1, *"Active turn-based sem timer no turno do jogador"*):

| Dificuldade | Relógio na batalha | Por quê |
|---|---|---|
| **Fácil** | **congela** | nenhuma pressão de tempo sobre o turno |
| **Médio** *(default)* | **congela** | o jogador default nunca sente cronômetro no combate; o Pilar 1 é respeitado onde alcança mais gente |
| **Difícil** | corre, visível | a pressão passa a ser parte do desafio, e quem escolheu Difícil escolheu isso |
| **Hardcore** | corre, visível, prazo mais apertado | como esta spec já previa |

  Fora da batalha o relógio corre em **todos** os modos — a missão é cronometrada nos quatro. O que muda é só o que acontece quando o combate começa.

  **Custo assumido, nomeado em vez de silenciado:** no Fácil e no Médio, "encarar um inimigo custa tempo real" deixa de valer, e com ele o incentivo de desviar das lutas. A intenção original do Gus Dragon sobrevive nos dois modos superiores. Foi troca consciente: o Pilar 1 protege o jogador default, e o desafio de rota continua existindo pela distância e pelos atalhos, que não dependem do relógio correr na batalha.

- **Modo sem pressa** (decisões do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 33, e de 23/12/2026, "Acessibilidade, itens 1 a 4" e "Mini-mapa, id no mapa, parede falsa e modo sem pressa"; regra geral em `docs/design/pillars.md`, Pilar 1): com o modo ligado, o relógio de missão na batalha espera o jogador em qualquer dificuldade. Na tabela acima, isso só muda o Difícil e o Hardcore, porque o Fácil e o Médio já congelam o relógio na batalha. Fora da batalha o relógio continua correndo nos quatro modos, mas, com o modo ligado, estourar o tempo só perde o bônus, em qualquer dificuldade, como no Médio: nenhuma pressa reprova a missão. O prazo de cada dificuldade não muda, e o desafio de rota continua para quem quer o bônus.

  **Custo assumido:** no Difícil e no Hardcore com o modo ligado, "encarar um inimigo custa tempo real" deixa de valer, como já acontece no Fácil e no Médio; o desafio de rota continua pela distância e pelos atalhos.
- **Quando o limite de tempo por dia, posto pelos pais, acaba no meio da missão** (decisão do líder de 30/12/2026, verbatim: "Termina a cena ou a conversa; o relógio da missão congela (Recomendado)"; `docs/design/mecanicas/trava-dos-pais.md` §8): o relógio congela, e nada se perde. A missão continua no dia seguinte com o mesmo tempo que faltava, em qualquer dificuldade.
- **Desafio central = planejar a ROTA** (não reflexo). Há atalhos e caminhos a descobrir; o mérito é **achar a rota eficiente** (e talvez usar itens/cartas de mobilidade), não ter só dedo rápido. **Alinha o Pillar 4** (o Gus vence pensando). O relógio-corre-sempre reforça isso: a rota ótima desvia das lutas.
- **Consequência de falhar (tempo esgotado) por dificuldade:**
  - **Fácil:** igual ao Médio (só perde o bônus, completa).
  - **Médio:** só perde o **bônus** — a missão ainda se completa (nunca trava progresso).
  - **Difícil:** **falha + retry** — estourar é falha, mas dá pra tentar de novo.
  - **Hardcore:** igual ao Difícil (falha + retry), mas com **timer mais apertado**.
  - **Com o modo sem pressa ligado:** igual ao Médio em qualquer dificuldade (só perde o bônus, completa).
  - **Nota:** a falha **nunca é permanente** (sempre retry ou só perde bônus) — coerente com acessibilidade e o Pillar 4 (não punir reflexo). Deliberadamente **mais suave** que a escada de morte (que tem permadeath no Hardcore, `project_morte_dificuldade_canon`).

## Pontos abertos
- Números: X minutos, margem de folga, tamanho da rota → `economy-designer`/balance.
- Se há missões cronometradas recorrentes ou é um tipo pontual; onde a primeira aparece.

Ponteiro (GW-30): `TODO.md` item `F4` (o item que governa este documento inteiro; aceite final ainda não fechado); o modo sem pressa, `TODO.md` item `D71`.

---

**Última revisão:** 30/12/2026: o relógio da missão que congela quando o limite de tempo por dia, posto pelos pais, acaba (Decisões fechadas), pela decisão do líder de 30/12/2026.

**Revisão anterior:** 30/12/2026: as cinco partes do dia, a hora parada dentro da dungeon, os inimigos que mudam com a hora e as rotinas do Gus, da família dele e do Dante (seção do relógio, no fim), pelas decisões do líder de 30/12/2026.

**Revisão anterior:** 23/12/2026: com o modo sem pressa ligado, estourar o tempo fora da batalha só perde o bônus, em qualquer dificuldade, pelas decisões do líder de 23/12/2026 (`docs/decisoes-do-lider.md`, "Acessibilidade, itens 1 a 4" e "Mini-mapa, id no mapa, parede falsa e modo sem pressa").

**Revisão anterior:** 22/12/2026, item `D71`: o relógio de missão na batalha espera o jogador com o modo sem pressa ligado, pela decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 33).

## Relógio do jogo e passagem do tempo (decisões do líder de 26/12/2026, entradas das 08:55 e 09:06, e de 30/12/2026)

- **Como se lê a hora:** a cidade é de noite contínua. O relógio do jogo aparece na tela em formato digital antigo, com caracteres de 7 segmentos em forma de 8, em cor verde ou vermelha, a escolher.
- **As partes do dia** (30/12/2026): são cinco, aurora, manhã, tarde, noite e madrugada.
- **Passagem da hora:** a hora corre fora da luta e fora da dungeon, e o jogador pode esperar em ponto de descanso para ela passar. A regra da missão cronometrada na batalha, acima, não muda com isso.
- **Dentro da dungeon, a hora para** (30/12/2026): fica como estava quando o jogador entrou.
- **Avanço do dia:** o dia do calendário avança com a história; a duração do ato é o limite.
- **Rotinas dos moradores:** a rotina anda com a hora fora da luta, como a hora em si. Quem tem rotina está em aberto, com o líder.
- **Inimigos que mudam com a hora** (30/12/2026): quatro grupos, só fora das dungeons: os guardas da cidade, os trabalhadores noturnos dos Dutos, os bichos da floresta e os drones de madrugada. O que muda em cada parte do dia está por definir.
- **As tardes do Ato 1** (30/12/2026): depois da aula, o jogador escolhe uma entre três: a oficina com o Dante, o xadrez na praça ou a missão do bairro. A ida à oficina é visita de colega, com distância, porque a parceria com o Dante só nasce no Ato 2. A escola nos três atos está em `docs/design/mundo-topologia.md` §2.
- **A rotina da família do Gus** (30/12/2026): as visitas do Pyotor, o rádio das terças e as consultas no vilarejo só aparecem pelos sinais que deixam em casa: uma xícara a mais, o rádio ainda quente, uma cadeira fora do lugar. Nenhuma cena explica, e nenhum texto, marca ou entrada do Diário chama a atenção para o sinal (GW-38).
- **Espionar o Dante de madrugada** (30/12/2026): tem preço se o jogador for visto (`docs/narrative/characters/dante-grid.md`, "Espionar o Dante de madrugada").
