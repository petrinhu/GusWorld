# PEDIDO REGISTRADO — Engine de batalha dinâmica estilo Pokémon Legends: Arceus (Action Speed / ticks)

**Status:** ACEITO EM PARTE pelo líder em 16/07/2026 (`docs/tech/adr/ADR-017-action-clock-combat-unificado.md`; `docs/decisoes-do-lider.md`, linha 303). O ADR adotou o relógio de ação por ator com a trava que protege o Gus, os três estilos Normal, Ágil e Forte, o decaimento do Ágil consecutivo, o desempate do pedido, o preview com o estilo projetado e os casos 1 a 6 como casos de teste do relógio isolado. O que o ADR não adotou segue registrado como ideia do Gus Dragon, aguardando o líder. Origem: pedido/dúvida do próprio **Gus Dragon** (relay do líder), endereçado ao dev de gusworld.

**Flag de escopo:** isto é uma **decisão one-way-door de FEEL de combate** (muda a ordem de turnos de CTB-clássico pra action-clock dinâmico com 3 estilos). Tratar como brainstorm CUIDADOSO com o líder (não autônomo). Cruza com o combate (`combat.md` §4, `combat-flavor.md` cast-time/interpretada-lenta, item `CARTAS-CAST-TIME`, `COMBATE-TEORIA-JOGOS`, `battle-screen.md` D4, faixa do relógio de ação) e com a proteção do Gus central (threat modeling). Reconciliar com o que já existe antes de virar canon.

## Texto integral do pedido (verbatim, preservado)

```
para o dev de gusworld, um pedido/dúvida do PRÓPRIO Gus:

Crie uma engine de batalha turn-based dinâmica (não estritamente alternada 1x1) inspirada no sistema de Pokémon Legends: Arceus (2022), adaptada para um RPG com foco em estratégia profunda, agency do jogador e fluidez. O sistema usa Action Speed (velocidade de ação) baseada em um "action clock" / sistema de ticks/timers internos por participante. Cada Pokémon/personagem tem um timer de ação que diminui com o tempo/passagem de "ticks"; quando chega a zero (ou abaixo), ele age e o timer é resetado com base na sua Speed efetiva + modificadores da ação escolhida.

Descrição exaustiva do sistema core:
- Base inicial: A Speed stat determina o action time/ticks iniciais de cada combatente (Speed baixa = mais ticks para agir; Speed alta = menos ticks). O primeiro a chegar a zero age (desempates por "quem não agiu há mais tempo", depois Speed mais alta, depois preferência do player em empate total).
- A cada ação: A ação escolhida subtrai um valor do action time do usuário (ou adiciona delay). Depois da ação, o timer é resetado/ajustado para o próximo ciclo.
- Estilos de ataque (3 opções por movimento) — o jogador (e idealmente a IA) escolhe no momento do turno:
  - Normal: Dano/poder base. Modificador neutro de action speed. Ordem padrão.
  - Ágil (Agile): Dano reduzido (~50% ou configurável), status enfraquecidos. Aumenta action speed (reduz action time) -> age mais cedo. Pode gerar double-turn (com diminishing returns em consecutivos, pra evitar infinito). Em batalhas múltiplas, Ágil contra um alvo geralmente não acelera você antes dos outros inimigos.
  - Forte (Strong): Dano aumentado (+50% ou mais), melhor acerto/efeitos. Diminui action speed (aumenta delay) -> age mais devagar, dando brecha pro oponente ter mais turnos.

Exemplos de sequências (referência para impl e testes):
- Caso 1 (ambos Normal): P1 -> P2 -> P1 -> P2 -> P1 -> P2.
- Caso 2 (P1 Forte): P1-Forte -> P2 -> P2 -> P1-Forte -> P2 -> P2.
- Caso 3 (P1 Ágil): P1-Ágil -> P1 -> P2 -> P1-Ágil -> P1 -> P2 (double-turn controlado, com limite).
- Caso 4 (ambos Forte): P1-Forte -> P2-Forte -> P1 -> P2 -> P1 -> P2.
- Caso 5 (P1 Forte x2): P1-Forte -> P2 -> P2 -> P1-Forte -> P2 -> P2 -> P2 -> P1.
- Caso 6 (P1 Forte + P2 Ágil): P1-Forte -> P2-Ágil -> P2 -> P2 -> P1 -> P2.

O sistema mostra visualmente a ordem de ações atual/futura (barra/lista no canto, atualizada dinamicamente). MAS o preview original é impreciso porque assume que o inimigo usa ataque genérico sem modifiers. Na realidade, buffs (Calm Mind, Sword Dance), moves com priority (Quick Attack, Mach Punch) e estilos do inimigo alteram tudo de última hora.

Trade-offs centrais (balanceáveis via parâmetros):
- Mais dano por hit (Forte) = menos ações = risco de ficar "preso" vendo o oponente agir.
- Mais frequência (Ágil) = menos dano = bom pra setup/chain/pressão/limpar fraquezas, ruim pra burst ou tanques.
- Normal = equilíbrio seguro sem vantagem clara.
- 1x1: boa tensão estratégica. Multi/selvagens: mais complexidade e risco de player sem agency.
- Agency vs dinâmica: recompensa gerenciar Speed + estilo + previsão; pune falta de info ou Speed baixa.

Problemas identificados (críticas da comunidade a endereçar/mitigar):
- Previsibilidade baixa -> "o jogo decide quando eu posso jogar".
- Preview nem sempre confiável (ignora estilos/buffs/moves especiais do inimigo).
- Multi/alfas: player travado sem turnos por muito tempo.
- Inconsistências (turnos extras após miss, KO, buff).
- Letalidade alta -> frustração.

Opções de resolução (priorizar as que mantêm o core dinâmico, não voltar pra turnos fixos):
1. Transparência drástica do preview + UI: mostrar ordem atual + variações ("se inimigo usar Ágil/Forte/buff -> ordem X"); ícones/tooltips de modifiers; indicar double-turn e quando o preview é "incerto". ALTA PRIORIDADE. Camada extra de simulação leve. Aumenta agency via informação.
2. Padronizar e tornar explícitos os modifiers de speed: buffs sempre contam como "+Action Speed" com indicador; moves priority com modifier fixo/claro; reduzir casos ocultos que quebram o preview.
3. Mais ferramentas de controle/agency: moves com prioridade intrínseca; itens/abilidades que manipulam action time; "focar"/threat pra priorizar alvos em multi; limitar/sinalizar turnos extras pós-KO. Game theory (payoff matrices), evitar overbuff.
4. Letalidade e multi: scaling de threat por level; reduzir dano de fracos; mecânicas de foco/área em multi; retirada tática ou preview de threat. Priorizar proteção do "Gus" central.
5. Parâmetros configuráveis: modos "clássico dinâmico" / "alta transparência" / "híbrido"; expor damage multipliers por estilo, speed modifiers, limite de Ágil consecutivo, diminishing returns, desempates, comportamento da IA. Começar em alta transparência + boa agency. IA via Expectiminimax/MCTS.
6. Edge cases: ticks robusto (múltiplos participantes, switches, KOs — próximo herda modifiers?); limite de Ágil consecutivo (ex.: máx 2); ties + "quem não agiu há mais tempo"; integração com buffs/status que afetam speed; performance (pré-calcular / atualizar só quando muda); testes 1x1 vs multi vs boss. Modularidade: cada estilo/move com parâmetros claros.

Requisitos: Action Speed/action clock nativo; UI clara e atualizável (atual + previsão); IA que escolhe estilos inteligentemente; fácil iterar balance (multipliers/regras expostos); preservar fluidez/estratégia do original mas mitigar frustração de perda de agency; objetivo: dinâmico, recompensador pra quem gerencia Speed+estilos, justo e transparente pro jogador nunca se sentir "sem jogar".

Entregar: arquitetura inicial (classes/estruturas), pseudocódigo de cálculo de ordem + aplicação de estilos, e quais opções priorizar pra Gusworld. Funcionar em 1x1 e escalar pra multi sem frustrar; profundidade tática (game theory, threat modeling protegendo Gus, variance controlada).

Gus Dragon (continue o bom trabalho)
```

## Onde o pedido vive hoje
- O combate usa o relógio de ação (`combat.md` §4, ADR-017): cada ator tem o seu `next_action_at`, faz até três ações na sua vez (decisão do líder de 07/12/2026), e a espera até a próxima vez é a soma do custo delas. A faixa de 5 atores da tela de batalha (`battle-screen.md` D4) mostra esse relógio.
- Os casos 1 a 6 do pedido são casos de teste do relógio isolado (ADR-017, Plano, passo 1); como eles supõem uma ação por vez, a conta deles com até três ações na vez segue o alinhamento de 22/12/2026 do ADR.
- Cruza com `CARTAS-CAST-TIME` (absorvido pelo ADR-017), `COMBATE-TEORIA-JOGOS`, `MODOS-MORTE` (letalidade) e a proteção do Gus central.
