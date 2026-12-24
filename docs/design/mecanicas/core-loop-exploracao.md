# Core Loop de Exploração — Spec de Design (Vertical Slice)
**Status:** Canônico. Ratificado Sprint 2 W2 2026-06-03. F2-D.5.
**Cross-ref:** GDD §4/§5/§6.1/§6.3, combat.md (§12 Scan/Gambito, §18 Scan-ambiente), puzzle-gambito.md (a criar, F2-D.2).

**Convenção:** pt-br. Termos de game-dev no original (core loop, overworld, trigger, telegraph, first-strike). Sem em-dash.

> **Nota de canon (não-passiva):** combat.md §12 já estabelece que Scan existe fora de combate e vira passivo após N kills. Esta spec NÃO reabre isso: Scan no overworld é gratuito (AP só existe em combate). A unica DECISÃO ABERTA sobre Scan é se há limite/cooldown anti-spam, não se custa recurso.

---

## 1. Visão e o verb fora de combate

Fora de combate, o verb dominante (**decifrar**) continua sendo o motor. O jogador não "anda até o objetivo": ele **lê o espaço como sistema**. Aesthetic alvo na exploração, em ordem: **Discovery** (a cidade é rede de segredos a hackear), **Challenge** (ler padrão antes de agir), **Expression** (escolher o que investigar). Pillar 4: Gus se move por curiosidade e lógica, nunca por poder. Nada de open-world (GDD §9): a área-cidade do VS é um grafo curto de nós conectados, navegável de ponta a ponta.

## 2. Gramática da área-cidade (tipos de nó)

A área não é level design (isso é F2-G.1 do level-designer); é a **gramática** que ele instancia. 5 tipos de nó:

| Nó | Função | Como o jogador descobre | Manifestação hardware |
|---|---|---|---|
| **Combate** | encontro turn-based | silhueta de inimigo visível no overworld + ping de Scan | Óculos: contorno hostil no HUD |
| **Puzzle (Gambito)** | puzzle de patrulha/trajetória | obstáculo de movimento (patrulha, projétil ambiental) bloqueando passagem | Óculos: tabuleiro holográfico sobreponível |
| **NPC** | diálogo / quest stub | NPC com indicador de fala flutuante (`...`) | nenhuma (social, não técnico) |
| **Lore** | fragmento decifrável (in-world-doc, terminal, glifo) | brilho sutil + ping de Scan ao alcance | Óculos + Matriz: mostram o texto ou o glifo como ele está; decifrar é do jogador (GW-38) |
| **Terminal** | hack ambiental (porta, ponte, energia) | painel inerte que Scan revela como interativo | Tavus-Drive: joga carta ambiental (GDD §6.2) |

Navegação entre nós: caminho curto e legível (hub + ramos, alinhado a Pillar 5 "hub + radiais"). O VS tem ~1 nó de cada tipo.

## 3. Scan no overworld (GDD §6.1)

Scan é **passivo-ambiente contínuo** fora de combate (não consome AP, que só existe em combate). Materializa o triângulo: **Óculos** captam, **Matriz** amplifica alcance.

- **Regra do scan (lei do enigma, GW-38; decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, "Lei vence, textos ajustados"):** sobre objetos e elementos de enigma, o scan mostra só o que existe: que o objeto é interativo, o estado dele e a silhueta. Nunca mostra a regra, a fórmula nem o método. A leitura de inimigo não é enigma e segue o §8 e `knowledge-progression.md`. O realce de interativo é uniforme para todo elemento de um enigma, nunca filtrado pelo acerto (decisão técnica do CTO de 07/12/2026, objeto interativo do mapa, `docs/tech/contrato-mapa-glintfx.md`).
- **Alcance:** raio fixo ao redor de Gus (proposta: ~8m em escala de blockout; calibrar em F2-G.EXPLORE). Fora do raio, nós aparecem como silhueta neutra; dentro do raio, revelam o tipo, se são interativos e o estado.
- **O que revela por tipo de nó:** combate = fraqueza-âncora prevista (se já scaneado antes em batalha, herda Knowledge); puzzle = vetor da patrulha/projétil (direção atual, estado observável; o ciclo e a janela segura o jogador lê, `puzzle-gambito.md`); lore = que o fragmento é decifrável, sem dica de método; terminal = que o painel é interativo e o estado dele (ligado, desligado, travado), sem dizer qual carta resolve.
- **Padrão matemático do bioma (GDD §6.1):** o padrão está no próprio mundo, à vista (sequência numérica recorrente nas fachadas, grade ortogonal do circuito), e quem o lê é o jogador. O scan marca os elementos interativos e o estado deles, sem expor o padrão. Decifrar o padrão abre passagem ou expõe um "bug" escondido (nó de combate oculto), e o jogo confere só o acerto.
- **Efeito do ruído como enfeite:** o efeito visual de ver o gradiente de ruído por trás do caos aparente continua existindo, só onde nenhuma passagem depende dele (`pillars.md` Pillar 2).
- **Frase-guarda:** qualquer solução em que o jogo aponte a resposta contradiz esta decisão.
- **Onboarding (F2-D.6):** o 1º nó de lore ensina Scan-overworld antes de qualquer combate. "Aponte o olhar, leia o padrão" via affordance visual, sem wall-of-text (anti-pillar).

## 4. Gatilho de combate

Aproximação física ao nó de combate dentro de um raio de contato dispara a transição para a FSM de combate (combat.md §3, `SetupPhase`). Feedback de transição < 150ms (flash de HUD + congelamento + wipe para a arena); com a opção "reduzir clarões e movimento" ligada, o flash de HUD vira um escurecimento suave (decisão do líder de 23/12/2026; regra geral em `docs/design/pillars.md`, Pilar 4, seção "Acessibilidade"). Regra de vantagem é DECISÃO ABERTA (ver §10).

- Inimigo tem **cone de detecção visível** (Óculos pintam o cone no chão). O cone se abre em leque, com as casas diagonais à frente, e aponta sempre para onde o desenho do inimigo olha (§4.1). Entrar no cone = inimigo investe; contornar = combate evitável (stealth opcional, coerente com GDD §6.3 patrulhas).
- Inimigo já derrotado naquela sessão **não respawna** (anti-grind, §8).

### 4.1 Contrato de detecção (o que o jogo espera enxergar)

**Escopo.** Esta subseção fixa o que a lógica do GusWorld pergunta e recebe sobre detecção de inimigos no overworld. Como a visibilidade é calculada, e como a colisão por célula é resolvida, pertencem ao GlintFx (decisão do líder de 22/08/2026, `ESCOPO.md` do GlintFx). Aqui se define só o contrato entre a lógica do jogo e o framework.

**Tensão que o contrato resolve.** Este documento descreve a detecção em espaço contínuo (§4 "raio de contato" e "cone pintado no chão"; §7, o indicador de presença), enquanto o mapa é uma grade de células. A lógica do jogo decide sempre sobre células: a posição contínua é apresentação, não critério.

| Parte | Quem | O que é |
|---|---|---|
| **1. Declaração de alcance** | GusWorld | Por tipo de inimigo, o conjunto de células de detecção, expresso como deslocamentos relativos à orientação atual do inimigo (frente, trás, lados). Ex.: "frente até 3 células" é dado de design, não geometria. |
| **2. Pergunta ao framework** | GusWorld pergunta, GlintFx responde | "Dado o inimigo na célula C com orientação O, quais células do conjunto de detecção estão visíveis a partir de C neste passo?" Resposta esperada: uma resposta booleana por célula consultada. Oclusão por parede é resposta do framework, nunca cálculo do jogo. |
| **3. Uso da resposta** | GusWorld | Se a célula ocupada pelo Gus está entre as respostas positivas, há detecção. A lógica compara célula com célula; não recalcula visão, não usa distância em metros nem ângulo em graus. |

**Regras do contrato:**

- **Contato (§4):** o "raio de contato" vira um conjunto de células de contato, declarado na parte 1. A escala de metros (§3, ~8m) pertence ao Scan e não entra na detecção.
- **Cone (§4, §7):** o cone pintado no chão é a apresentação do mesmo conjunto que a lógica consultou. Lógica e apresentação consomem a mesma resposta do mesmo passo; não existem dois cones com formas diferentes.
- **Consequência:** detecção positiva no overworld dispara o investimento do inimigo (§4); no Gambito, o mesmo evento é a falha do puzzle (`puzzle-gambito.md` §2, reset suave D2).
- **Forma já usada no Gambito:** `puzzle-gambito.md` §2 e §8 descrevem o cone como uma célula à frente. É caso particular do mesmo contrato (um conjunto de células declarado por tipo), com conjunto de tamanho um, e não do leque do overworld; se o Gambito herda o leque fica em aberto, abaixo. Este contrato o generaliza sem mudar o puzzle.

**Caso em diagonal (exposto pela GW-26).** Quando o Gus está em célula diagonal ao inimigo, essa célula é perguntada como qualquer outra célula do conjunto, e a resposta continua booleana. O fato de o Gus ter chegado por movimento diagonal não muda a pergunta.

**Decididas (antes abertas neste documento):**

- **Forma do conjunto (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, "Leque seguindo o boneco"):** o conjunto se abre em leque e inclui as casas diagonais à frente do inimigo, além das casas em linha reta à frente. O alcance, e com ele a largura do leque em cada fileira, é dado de design por tipo de inimigo (parte 1) e se ajusta no playtest; este documento não fixa número.
- **Orientação (mesma decisão):** o conjunto aponta sempre para onde o desenho do inimigo olha, numa das quatro direções cardeais. Quem anda em diagonal mostra o cardeal mais próximo do vetor de movimento (GW-26), e é esse mesmo cardeal que orienta o conjunto: o que o jogador vê no boneco concorda com o que está pintado no chão. Não existe orientação em oito para a detecção.
- **Frequência da consulta (decisão técnica do CTO de 07/12/2026, orçamento de desempenho, `docs/decisoes-do-lider.md`):** a pergunta é refeita a cada passo de célula, do Gus ou do inimigo, nunca a cada quadro. O cone pintado muda no mesmo passo, porque lógica e apresentação leem a mesma resposta.

Com isto fica respondida a parte do jogo da pergunta (1) do `D64`: o jogo espera enxergar um leque de células, orientado pelo cardeal do desenho, consultado por passo de célula. Como a visibilidade e a oclusão são calculadas continua sendo do GlintFx (LEI ZERO); se a consulta da parte 2 ainda não existe no framework, ela vira pedido ao GlintFx pelo bus, sem contorno no jogo.

**Ainda em aberto:**

- **Empate na diagonal pura:** quando o vetor de movimento fica exatamente entre dois cardeais, qual deles o desenho mostra (e, por consequência, para onde o leque aponta). `locomotion.md` não fixa o desempate. Decisão pendente do líder.
- **Cone do Gambito:** `puzzle-gambito.md` §2 e §8 usam cone de uma célula à frente, que deixa de ser caso particular do leque com diagonais. Se o tabuleiro do Gambito herda o leque ou guarda a forma própria é decisão pendente do líder, junto da pergunta (2) do `D64`.

## 5. Gatilho do puzzle Gambito

O puzzle está **integrado à exploração**, não em zona separada (decisão de coerência: o mesmo tabuleiro de combat.md §12 lê patrulhas no overworld). O nó-puzzle é um **bloqueio de passagem**: uma patrulha ou um projétil ambiental cíclico que impede o caminho. O jogador:

1. Aproxima e o tabuleiro holográfico fica disponível (verb prever, GDD §6.3).
2. Lê o ciclo da patrulha/trajetória (vetor telegrafado, mesma leitura de `IntentPreview`).
3. Resolve cruzando na janela segura, ou usando uma carta ambiental para alterar o vetor.

Sem combate obrigatório no puzzle: é teste de leitura, não de dano. Detalhamento de layout/regras = `puzzle-gambito.md` (F2-D.2); esta spec só define o **acoplamento à exploração**.

## 6. Integração hardware-triad fora de combate (Pillar 3)

Os 3 vértices têm papel ativo no overworld; sem isto a spec violaria Pillar 3.

| Vértice | Papel na exploração |
|---|---|
| **Óculos Táticos** | input/scan contínuo: revela tipo de nó, cone de detecção inimiga, tabuleiro de patrulha, e o que é interativo no bioma, com o estado e a silhueta; o padrão do bioma fica à vista do jogador, sem leitura feita pelos óculos (§3, GW-38) |
| **Matriz Ortodôntica** | amplifica alcance do Scan-overworld e filtra ruído da cidade (combat.md §12 "sonar maxilar"); destaca anomalias com o mesmo realce uniforme do §3, nunca filtrado pelo acerto de um enigma |
| **Tavus-Drive** | executa cartas ambientais em nós-terminal (GDD §6.2 duplo-uso: a mesma carta resolve combate e puzzle) |

## 7. Feedback visual ≤150ms (HUD diegético)

GDD §4 exige reação < 150ms. Na exploração:

- **Mapa/HUD holográfico:** minimapa diegético dos Óculos; nós aparecem como ícones por tipo ao entrar no alcance do Scan.
- **Ping de Scan:** ao revelar um nó, pulso visual + som curto (< 150ms do cruzamento do alcance ao ícone aparecer).
- **Indicador de presença:** cone de detecção inimiga pintado no chão, em leque, atualizado a cada passo de célula pela mesma resposta que a lógica usa (§4.1); a animação da pintura entre um passo e outro é apresentação, desenhada pelo GlintFx.
- **Notificação de decifração:** ao decifrar lore/padrão, micro-toast diegético (`PADRÃO IDENTIFICADO`) + entrada no Diário do Gus.
- Multimodal (Pillar 4 a11y): ícone + cor + som, nunca só cor.

## 8. Conexão com Knowledge Progression

Quando o jogador scaneia um inimigo no overworld **antes** do combate:

- **Proposta (recomendada):** Scan-overworld concede **meia-revelação** (revela fraqueza-âncora se o tipo já foi morto antes em batalha; caso contrário, só silhueta + HP estimado). **NÃO** incrementa `KnowledgeKills` (kill-count só sobe matando, combat.md §11) e **NÃO** dá first-strike por si só (isso é §10). Apenas adianta informação que o jogador já teria direito por histórico.
- Racional: separa "saber" (Scan) de "dominar" (kills). Preserva a curva de variância de combat.md §11 sem atalho de farm.

## 9. Anti-grind no overworld

- **Encontros finitos e não-respawnáveis na sessão:** inimigo derrotado não reaparece (sem círculos de farm). No VS, número fixo de nós de combate (MVV).
- **Respawn só por condição narrativa** (beat de capítulo), nunca por tempo/circular, coerente com economia.md §3.2 (cura grátis = beat, nunca N encontros).
- **XP differential** (combat.md §11) já pune farmar zona baixa; a exploração herda isso sem regra nova.
- Curiosidade é recompensada por **conteúdo único** (lore, carta, fragmento de hardware), não por repetição (GDD §5: sem grind).

## 10. Decisões Canonizadas

Itens ratificados pelo criador supremo Sprint 2 W2 2026-06-03.

| # | Decisão | Canon (ratificado 2026-06-03) |
|---|---|---|
| **DA-1** | Câmera e navegação no overworld | **3/4 top-down fixa + controle direto** — WASD/stick move Gus livremente, inclusive na diagonal; o sprite exibido é sempre o cardeal (north/south/east/west) mais próximo do vetor de movimento (GW-26); câmera acompanha o personagem, sem girar. |
| **DA-2** | First-strike por Scan prévio | **Sem vantagem mecânica** — Scan no overworld só adianta info. Nenhum bônus em combate. Preserva Pillar 1: "info, não poder". |
| **DA-3** | Limite/cooldown do Scan-overworld | **Contínuo, sem cooldown** — passivo permanente. AP só existe em combate. Coerente com combat.md §12. |

**Cross-docs confirmados (Sprint 2 W2):** `puzzle-gambito.md` §8 (caminho único VS, reset suave, sem custo) e `knowledge-progression.md` §8 (Scan-overworld = meia-revelação, zero kill-count) criados no mesmo sprint. Cross-refs casam.

---
**Última revisão:** 2026-12-23 (opção "reduzir clarões e movimento" no gatilho de combate, §4, pela decisão de acessibilidade do líder de 23/12/2026). Revisão anterior: 2026-12-22 (`D74`: scan pela GW-38 no §3 e no §6, cone em leque e frequência por passo no §4.1 e no §7, pelas decisões de 07/12/2026). Decisões DA-1/DA-2/DA-3 canonizadas pelo criador supremo 2026-06-03.
