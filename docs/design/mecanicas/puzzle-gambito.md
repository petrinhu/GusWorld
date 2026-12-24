# Puzzle Vetor do Gambito — Spec de Design
**Status:** Canônico. Ratificado Sprint 2 W2 2026-06-03.
**Cross-ref:** GDD §6.3, combat.md §12, pillars.md.

Materializa GDD §6.3 ("mesmo tabuleiro decifra movimento de patrulhas... e prevê trajetória de projéteis ambientais") fora do combate. Serve Pillar 1 (lógica vence força), Pillar 2 (sistema determinístico legível), Pillar 3 (triângulo de hardware), Pillar 4 (prodígio de 11, vence por predição). Convenção: pt-br; sem em-dash.

---

## 1. Verb, vértice e diegese

- **Verb:** **prever** (idêntico ao Gambito-combate) aplicado ao ESPAÇO + ao TEMPO, não ao relógio de ação do combate. Sub-verbo: **planejar a própria rota** (o jogador move o Gus, não o adversário).
- **Vértice primário:** Óculos Táticos projetam o **mini-board holográfico** sobre o cenário real.
- **Manifestação diegética:** Gus para, ativa os Óculos, e o mundo ganha sobreposição em wireframe ciano (grid ortogonal, Pillar 5 cidade). As patrulhas viram peças com vetor de movimento previsto. Gus traça sua travessia como um problema de xadrez resolvido no papel antes de mexer a peça (Pillar 4: não age por reflexo, planeja).

## 2. Regras formais

- **Estado inicial:** grade de células discretas (cidade = grid ortogonal). Gus em célula de entrada; objetivo em célula de saída; N entidades patrulhando em **ciclo fixo conhecido** (loop determinístico, sem RNG: Pillar 2).
- **Transição:** o tempo do puzzle é **discreto por passos** ("ticks"). 1 passo do Gus = 1 passo de cada patrulha no seu ciclo. Tudo se move em lockstep e é totalmente previsível.
- **Win-condition:** Gus alcança a célula-saída sem ser detectado (entrar na **célula-de-detecção** de uma patrulha = fail). Detecção = célula ocupada pela patrulha + leque de visão dela naquele tick: a casa à frente e as duas diagonais à frente, como a visão dos outros inimigos (`core-loop-exploracao.md` §4.1; forma e conferência em §8).
- **Fail-condition:** ser detectado. Consequência mecânica = **reset suave** (D2 canon 2026-06-03): volta à entrada, patrulhas resetam, Gus sem dano. Puzzle 100% cognitivo.
- **Solução única ou múltiplas rotas:** projetado para **múltiplas rotas válidas** (≥2 caminhos), com 1 rota "elegante" mais curta. Solução única vira tentativa-e-erro; múltiplas rotas premiam leitura de sistema (Pillar 1).

## 3. Mini-board holográfico (lookahead)

- Ativar projeção mostra os próximos **K passos** de cada patrulha como rastro numerado (1, 2, 3, 5...).
- **K (D1 canon 2026-06-03): K=2 base; K=3 via upgrade da Matriz Ortodôntica** (Pillar 3). K=2 no VS: simples e legível. K=3 como recompensa de upgrade de hardware mid-game. A dificuldade segue o público de 14 anos: o puzzle pode pedir mais passos de previsão, ajustados no teste com jogadores (decisão do líder de 24/12/2026).
- A projeção **não move o Gus**: é leitura. O movimento é input separado (verb "planejar a rota"). Isto separa cognitivamente leitura (Óculos) de ação (Tavus-Drive), Pillar 3.
- Sem timer no planejamento (Pillar 1: sem twitch). A pressão é espacial/lógica, não de reflexo.

## 4. Tipos de entidade previsível

| Tipo | Setting | Comportamento | No VS? |
|---|---|---|---|
| **Patrulha** (NPC guarda/drone) | cidade | ciclo de ronda fixo + leque de visão | **SIM (VS usa este)** |
| Projétil ambiental | Selve | trajetória balística periódica (esporo/pólen-vírus) | fase posterior |
| Hazard físico | cidade | feixe/porta/prensa em cadência fixa | fase posterior (camada de tempero) |

O VS entrega **só patrulha** (área-cidade canônica). Os outros tipos reusam o mesmo motor de "entidade com trajetória determinística previsível"; dados já preparados, não implementados.

## 5. Dificuldade e escalabilidade

- **Eixo de complexidade:** (1) 1 patrulha → (2) 2 patrulhas independentes → (3) 2 patrulhas cujos ciclos se cruzam (janela de passagem curta) → (4) patrulha + hazard de cadência → (5) entidade que **reage** ao Gus (fase posterior; quebra determinismo puro com cuidado).
- **Curva:** crescer por **adição de entidades, estreitamento de janela e mais passos de previsão**, estes ajustados no teste com jogadores, e nunca por velocidade. Mantém skill-floor baixo, skill-ceiling alto.
- **No VS:** **nível 1-2** (1 patrulha de ensino → 1 puzzle real com 2 patrulhas e janela legível). 1 layout jogável (§8).

## 6. Distinção de combate (anti-sobreposição cognitiva)

| Eixo | Gambito-COMBATE (combat.md §12) | Gambito-PUZZLE (este doc) |
|---|---|---|
| Domínio | relógio de ação (quem fica pronto quando, `combat.md` §4) | espaço (células) + tempo (passos) |
| Operações | Prever intent + Reordenar (`ReorderActor`) | Prever rota das patrulhas + mover o Gus |
| Recurso | AP (1 / 2) dentro do turno | sem custo (D3 canon: puzzle 100% cognitivo) |
| Quem se move | o adversário (manipulado) | o próprio Gus (planejado) |
| Falha | dano / KO | detecção → reset suave (D2 canon) |

Design anti-confusão: vocabulário de UI distinto ("rota" / "ronda" / "passos", nunca "turno"/"relógio"); board ortogonal do puzzle x faixa do relógio de ação do combate; o puzzle nunca cobra AP nem mana. Mesmo verb (prever), contextos visualmente e mecanicamente separados.

## 7. Ensino diegético (time-to-fun ≤ 5min)

- **Just-in-time, zero wall-of-text** (anti-pillar). 1ª patrulha = sandbox protegido: 1 guarda, ronda curta, sem fail real (se detectado, NPC só resmunga e Gus recua 1 célula).
- A projeção dos Óculos **liga sozinha na primeira vez** (Gus narra 1 linha: "Padrão de ronda... previsível."). O jogador descobre que mover-no-tempo-certo evita o cone. Ensina por fazer, não por ler.
- Encadeado ao onboarding do VS (F2-D.6): scan → compilar → prever-combate → **prever-puzzle** reforça o verb "decifrar" num 2º contexto, barateando o aprendizado.

## 8. Layout jogável de referência (blockout)

Grid 7×5. `G`=Gus entrada, `X`=saída, `#`=parede, `.`=livre, `P1/P2`=patrulhas, `→/↑`=sentido inicial do ciclo. Ciclos: P1 vai-e-volta horizontal (cols 2-4, row 2); P2 vai-e-volta vertical (col 5, rows 1-3), começando em (5,3) olhando para cima, em vez de (5,1) olhando para baixo (proposta do C-level de 22/12/2026, a ratificar pelo líder). Casas em (col,row). Leque de visão (decisão do líder de 24/12/2026, o mesmo leque dos outros inimigos, `core-loop-exploracao.md` §4.1): a casa à frente e as duas diagonais à frente, apontando para onde o desenho do guarda olha, numa das quatro direções cardeais. A largura do leque por fileira é dado de design e se ajusta no playtest (decisão do líder de 07/12/2026); a conferência abaixo vale para alcance 1, que é este leque de uma fileira. Convenção de passo (proposta do C-level de 22/12/2026, a ratificar pelo líder): a detecção é conferida depois do passo simultâneo de todos, troca de casas entre Gus e guarda conta como detecção, e o guarda olha para onde vai, inclusive na ponta da ronda, onde já olha para o passo seguinte.

```
col→  0   1   2   3   4   5   6
row0  #   #   #   #   #   #   #
row1  G   .   .   .   .   .   X
row2  #   .  P1→ .   .   .   #
row3  #   .   .   .   .  P2↑  #
row4  #   #   #   #   #   #   #
```

Rota elegante (proposta do C-level de 22/12/2026, a ratificar pelo líder): esperar dois passos em (1,1) e então andar sem parar pela row1 até X, em cinco passos, chegando no 8º passo. A janela é uma só: Gus pisa em (4,1) quando P1 está logo abaixo, em (4,2), entra em (5,1) no passo em que P2 acaba de descer dela para (5,2) e pisa em X quando P2 chega a (5,3). Correr direto, sem esperar, é visto em (5,1) no 5º passo. Rota alternativa, pela row3: (1,1), (1,2), (1,3), (2,3), (3,3), (4,3), (4,2), (4,1), recuar a (3,1), voltar a (4,1), (5,1) e X, chegando no 12º passo. Level-designer pode reusar a grade trocando ciclos/janela para escalar (§5).

Conferência de 24/12/2026, à mão, com o leque de alcance 1 (casa à frente e as duas diagonais à frente) e a convenção de passo acima: a rota elegante continua válida (nenhuma casa dela cai no leque do guarda no passo em que Gus está nela, e não há troca de casas), a rota pela row3 também continua válida, e a corrida direta continua sendo vista em (5,1) no 5º passo. O tabuleiro segue com solução. Não foi conferido alcance maior: se o playtest aumentar a largura do leque, esta conferência precisa ser refeita antes de o layout ser dado como resolvível.

## 9. Integração com o triângulo de hardware (Pillar 3)

- **Óculos Táticos:** projetam o board e o rastro de K passos (input/leitura). Sem Óculos = sem puzzle (coerência Pillar 3).
- **Matriz Ortodôntica:** amplifica **range** (quantas patrulhas o board mostra de uma vez) e **detalhe** (revela cone de visão exato; upgrade revela K+1). Espelha o papel da Matriz no combate (range/amplificação).
- **Tavus-Drive:** executa o **passo planejado** (confirma a rota traçada) e habilita interação com 1 célula-objeto (ex: terminal que pausa 1 patrulha por 1 passo) usando carta ambiental (GDD §6.2 duplo-uso). Sem custo de recurso (D3 canon 2026-06-03): puzzle 100% cognitivo, coerente com "sem AP fora de combate".
- T6 Anomalia Perlin (combat.md §18.4) é o **anti-puzzle** canônico: onde o board retorna ruído, a predição falha. Reservado pós-VS / Selve profunda.

## 10. Restrições honradas

Determinístico, sem RNG punitivo (Pillar 2). Sem twitch (Pillar 1: pressão é lógica). Hardware-triad presente (Pillar 3). Dificuldade pelo público de 14 anos (janelas legíveis; o puzzle pode pedir mais passos de previsão, ajustados no teste com jogadores). Stealth aqui é **modo de puzzle pontual, não sistema obrigatório** (respeita corte GDD §9). No VS, caminho único (D4 canon 2026-06-03): todos N=3 testadores validam o Gambito-puzzle. Rota alternativa de combate no jogo final. Sem open-world. **"Sem crafting profundo" aqui descreve só este módulo de puzzle** (ele não usa crafting) — não é corte de escopo do jogo: o jogo TEM crafting, inclusive de cartas (ver `docs/design/gdd.md` §9 e `cartas-technomagik.md` §2.2-2.4).

## 11. Fronteira com a GW-38 (enigma versus vigilância)

O que os Óculos Táticos projetam aqui é ESTADO do mundo: onde cada patrulha está, para onde ela anda no seu ciclo, e o que o cone de visão dela alcança naquele tick. Isto nunca é a RESPOSTA de um enigma. A GW-38 (nenhum enigma cede por ferramenta do jogo em vez do jogador) continua valendo integralmente na Casa do Gambito, o Festival do Setor Mirage (`docs/design/mundo-topologia.md` §4, conceito 3), e no corredor de ensaio dos Distritos Inferiores, que não é dungeon (`docs/design/levels/blockout-distritos-inferiores.md`, R17), para qualquer enigma de lógica que eles venham a ter.

A linha que separa as duas coisas: mostrar estado observável é ferramenta legítima; resolver o raciocínio pelo jogador é o que a GW-38 proíbe. O Gambito-puzzle exige que o próprio jogador calcule, a partir do estado mostrado, a janela de passagem e a rota; os Óculos não calculam essa janela por ele, não indicam qual rota é a elegível, e não anunciam o passo certo. Decisão do líder, 12/09/2026, verbatim: "Prever patrulha é o verbo daquela dungeon, como apertar um botão é o verbo de outra. A lei nova proíbe apontar a resposta de um enigma de lógica, e ali não há enigma: há vigilância."

---

## Decisões Canonizadas (Sprint 2 W2 2026-06-03)

| ID | Decisão | Escolha |
|---|---|---|
| D1 | Lookahead K e custo | **K=2 base; K=3 via upgrade da Matriz Ortodôntica** (Pillar 3) |
| D2 | Consequência de falha (detecção) | **Reset suave** — volta à entrada, sem dano, patrulhas resetam |
| D3 | Custo do verb em exploração (Tavus-Drive) | **Sem custo** — puzzle 100% cognitivo |
| D4 | Stealth no caminho dourado | **Caminho único no VS** (jogo final: rota alternativa de combate) |
