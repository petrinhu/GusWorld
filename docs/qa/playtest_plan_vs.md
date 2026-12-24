# Plano de Playtest: Vertical Slice
**Status:** Proposta para ratificação. Sprint solo 2026-06-04. F2-QA.4/F2-D.7.
**Cross-ref:** gdd.md §8, onboarding-vs.md §2/§7/§8, `docs/design/primeira-fatia-jogavel.md` (§5), `docs/decisoes-do-lider.md` (linhas 32 e 48).

**Convenção:** pt-br. Termos de game-dev no original (time-to-fun, telemetria, facilitador, gargalo, gate, telegraph). Sem em-dash.

---

## 1. Charter

**Objetivo:** validar a métrica primária do GDD §8: **time-to-fun ≤ 5min, até a primeira dedução que funciona, ainda em casa** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 48). Provar que um jogador novato, com o scan nos objetos do quarto e o teste da carta, chega sozinho à primeira dedução certa, sem briefing e sem nenhum modal de texto (anti-pillar wall-of-text). O primeiro combate é meta secundária, medida à parte (§3).

**Escopo (o VS):** a primeira fatia jogável, definida em `docs/design/primeira-fatia-jogavel.md`: o quarto do Gus, ligado à descida por uma passagem curta (decisão do líder de 23/12/2026), e a missão de abertura em qualidade final, da descida dos Distritos Inferiores até os Dutos, com investigação pelo scan, o enigma de energia em três circuitos com o Cauã, o primeiro combate em dupla, um ponto de save e morte só no modo Médio; ficam fora a floresta, o hospital completo, a loja, as outras dificuldades e a música final. Build de release exportado (M.4), não editor.

**O que NÃO é:** não é teste de bug nem QA funcional (zero crash já é exit-criterion do M.1, fora daqui). Não é teste de balance numérico (D.1) nem de perf (M.2). Este é teste de **fun e onboarding**: o objeto medido é o tempo e o ponto de fricção do aprendizado, não a corretude do código.

## 2. Perfil dos testadores (N=3 familiar, GDD §8)

Time fixo canônico (memória project_inspiracoes_pessoais). **Sem briefing prévio**: cada um joga frio, como jogador novato. O facilitador NÃO ensina.

| Testador | Papel | Por que importa |
|---|---|---|
| **Gus Dragon** (filho) | jogador-alvo | referência de tom e de skill-floor real |
| **[Iagows](https://github.com/iagows)** (irmão, eng. sênior) | jogador analítico | testa se o sistema "lê" para quem decompõe rápido; risco oposto (otimiza cedo demais) |
| **Petrus** (criador) | jogador + facilitador | conhece o design; roda por último para não enviesar; útil como baseline de teto |

Ordem sugerida: Gus Dragon e [Iagows](https://github.com/iagows) primeiro (frios de verdade), Petrus por último. Cada um joga isolado (sem assistir os outros antes da própria run).

## 3. Métrica primária

**time-to-fun** = tempo do `SESSION_START` até `FIRST_DEDUCTION_RESOLVED`, **tendo escaneado ao menos um objeto do quarto e testado a carta** (`FIRST_SCAN_ROOM`, `FIRST_CARD_TEST`). Cronômetro de **gameplay real** (exclui pausas, menus, leitura fora de fluxo).

- **Alvo primário:** ≤ **5:00** (GDD §8, onboarding §7, timeline de 0:00 a 5:00).
- **Meta secundária, medida à parte:** o tempo de `COMBAT_STARTED` até `FIRST_COMBAT_WON` no primeiro combate da fatia, com os verbs de combate executados (compilar, scan-combate, prever, combo). Alvo provisório de 3 a 5 minutos, com teto de 8, conferido neste teste. O inimigo é o Sentinela-Bit, com a aparência e a história do autômato corrompido da saída dos Dutos, medido de novo para a dupla. Os dois pontos são decisões do líder de 23/12/2026.

Secundárias não bloqueantes (GDD §8): "would play again" ≥ 70% (2/3 já satisfaz).

## 4. Instrumentação (contrato de medição para G.5/G.8)

A medição NÃO pode depender de cronômetro manual no relógio: o facilitador observa comportamento, mas o **tempo é instrumentado**. O jogo emite eventos com `timestamp` (ms de gameplay, exclui pausa) para um log da sessão. **Isto é um contrato:** quando o `CombatManager` (G.5) e o `ExploreController`/save (G.8) forem construídos, eles JÁ devem emitir estes eventos. Ancorados nos buses que o combat.md §16 já define (`CombatBus`/`PlayerBus`), portanto custo de implementação baixo.

### 4.1 Eventos de telemetria automática (o entregável)

Formato: **1 CSV por sessão** (`docs/qa/runs/<testador>_<data>.csv`), 1 linha por evento, append-only. Colunas: `timestamp_ms_gameplay, event, payload`. Emitir via um `TelemetrySink` simples plugado nos buses (debug-build / flag de playtest; nunca em release final do jogador).

| Evento | Quando dispara | Fonte (bus/sistema) | Marca |
|---|---|---|---|
| `SESSION_START` | 1º input do jogador no quarto do Gus | ExploreController (G.EXPLORE) | t=0 do cronômetro |
| `FIRST_SCAN_ROOM` | 1º scan num objeto do quarto (onboarding §2, degrau 1) | ExploreController / scan fora da luta | verb-raiz aprendido |
| `FIRST_CARD_TEST` | 1º teste da carta sem alvo, na bancada (degrau 2) | ExploreController | teste da carta feito |
| `FIRST_DEDUCTION_RESOLVED` | o jogo confere a primeira dedução certa do jogador no quarto (degrau 3) | regra da dedução do beat 1 (desenho em aberto em `gus-abertura.md` §2) | **stop do time-to-fun primário** |
| `COMBAT_STARTED` | entra no primeiro combate da fatia (wipe) | `CombatBus.CombatStarted` (já existe) | start da meta secundária |
| `FIRST_CARD_COMPILED` | 1ª carta jogada com sucesso (degrau 5) | `CombatBus.ActionResolved` (action=UseCard) | verb compilar |
| `FIRST_SCAN_COMBAT` | 1º Scan em combate, revela fraqueza (degrau 6) | `CombatBus.ActionResolved` (action=Scan) | verb scan + trade-off AP |
| `FIRST_GAMBIT_PREVIEW` | 1º Prever, lê IntentPreview (degrau 7) | `CombatBus.ActionResolved` (action=Predict) | verb prever |
| `FIRST_COMBO` | 1ª receita casada `COMPILADO: X` (degrau 8) | `CombatBus.ActionResolved` (comboId != null) | verb combo (composição) |
| `COMPILE_ERROR` | cada `ERRO DE COMPILAÇÃO` (combat.md §10) | `CombatBus.ActionResolved` (rejeitada) | payload = tipo do erro; conta repetição |
| `FIRST_COMBAT_WON` | o primeiro combate da fatia termina em vitória | `CombatBus.CombatEnded` (outcome=Victory) | stop da meta secundária, medida à parte |
| `SESSION_END` | save manual ou fim da sessão | save/load (G.8) / `PlayerBus` | encerra log |

**Regras do contrato:** (a) todo evento carrega `timestamp_ms_gameplay` que NÃO avança durante pausa/menu; (b) eventos `FIRST_*` disparam **uma única vez** por sessão (o 1º contato é o que mede aprendizado); (c) `COMPILE_ERROR` é o único repetível e seu payload distingue o tipo (mana/AP/alvo/Null-sem-Scan/pipeline-cheia, §10) para detectar "regra não ensinada pelo erro" (onboarding §8); (d) os nomes de `action` no payload (`UseCard`/`Scan`/`Predict`/`Reorder`) seguem a §12/§16 do combat.md, não inventar.

### 4.2 Observação manual do facilitador (complementar, não substitui)

A telemetria dá **quando**; o facilitador registra **por quê** travou (§5). Os dois juntos fecham o diagnóstico. Sem a telemetria, "achei que demorou" não é falseável; sem a observação, um CSV não diz onde o jogador olhou perdido.

## 5. Roteiro de observação (observar, NÃO perguntar durante)

Regra de ouro (GDD §8 / onboarding §8): durante a run, **não interferir, não ensinar, não perguntar**. Intervenção verbal do facilitador = run falha. Registrar por degrau (folha de observação):

- **Trava (>30s parado sem ação significativa)** em qualquer degrau -> marcar o degrau. Esse é o gargalo do onboarding.
- **Pede ajuda verbal** ("e agora?", "o que eu faço?") -> marcar degrau + transcrever a frase.
- **Passa pelos objetos do quarto sem escanear** (nenhum `FIRST_SCAN_ROOM` muito depois do `SESSION_START`) -> o espaço do quarto não convida ao scan (onboarding §3).
- **Trava na dedução** (escaneou e testou a carta, mas nenhum `FIRST_DEDUCTION_RESOLVED`) -> marcar o que ele leu e o que tentou; o ajuste é de espaço, nunca dica que aponte a resposta (GW-38).
- **Ataca neutro a batalha inteira sem nunca scanear** (nenhum `FIRST_SCAN_COMBAT` antes de `FIRST_COMBAT_WON`) -> o gate borrado (onboarding §3) falhou.
- **Trata a investigação ou o enigma dos circuitos como mecânica nova** (hesita, não reconhece que é "o mesmo decifrar", onboarding §6) -> carga cognitiva mal-encadeada.
- **Spam de `COMPILE_ERROR` do mesmo tipo** -> a regra não está sendo ensinada pelo erro, precisa de affordance melhor (não de texto).

**Acessibilidade no primeiro teste (decisão do líder de 23/12/2026; régua em `docs/design/pillars.md`, Pilar 4, seção "Acessibilidade"):** um dos três testadores joga um trecho com uma mão só e outro trecho sem som, e as telas passam por um filtro de daltonismo.

## 6. Hipótese falseável + critério de REFAZER onboarding (GDD §8, onboarding §8)

**Hipótese primária (falseável):** "Um jogador novato (Gus Dragon / [Iagows](https://github.com/iagows) / Petrus, sem briefing) chega à primeira dedução que funciona, ainda em casa, com o scan nos objetos do quarto e o teste da carta, em ≤ 5:00 de gameplay real, sem que nenhum modal de texto seja necessário."

**Dispara REFAZER o onboarding (qualquer um dos dois):**
1. time-to-fun **> 5:00 em ≥ 2 dos 3** testadores, OU
2. algum dos degraus da casa (onboarding §2, degraus 0 a 3) é **gargalo (>30s travado) para ≥ 2 dos 3**.

**Sinais do combate (meta secundária, medida à parte):** **≥ 1 testador vence o combate sem nunca ter scaneado** (gate borrado falhou), ou algum degrau do combate é gargalo para ≥ 2 dos 3. Cada sinal dispara revisão dos gates do combate (onboarding §3), não o refazer da meta principal.

**Resposta ao fail:** revisar a **ordem das mecânicas** (onboarding §2) e/ou os **gates diegéticos** (§3). **NUNCA adicionar tutorial-texto / pop-up / modal** (anti-pillar wall-of-text, Pillar 4). O fix é de design de espaço, não de instrução.

## 7. Pós-sessão (não bloqueante)

Só DEPOIS de encerrada a run (nunca durante):
- 1 pergunta aberta: **"O que você achou que precisava fazer e não conseguiu?"** (revela o modelo mental do jogador vs o pretendido).
- **"Would play again?"** (sim/não) -> alimenta a secundária ≥70%.

**Consentimento:** Gus Dragon é menor de idade -> consentimento do responsável, que é o próprio Petrus (criador e pai). Registrar uma linha de consentimento no log da sessão de Gus Dragon. Sem gravação de rosto; captura de tela do gameplay (OBS) e CSV bastam.

## 8. Cadência e registro

- **Gate de disparo:** rodar quando **F2-M.3** estiver pronto para teste, ou seja, M.1 fechado (VS coeso, save/load) + onboarding diegético D.6 implementado + build M.4 distribuível. Exige a fatia em qualidade final, arte inclusive, como pede a decisão do líder sobre a primeira fatia (`docs/decisoes-do-lider.md`, linha 32; `primeira-fatia-jogavel.md` §5.4).
- **Quantas sessões:** 1 rodada de 3 sessões (1 por testador) por iteração de onboarding. Se a hipótese falhar (§6) e o onboarding for refeito, **nova rodada de 3** após o ajuste. Repetir até 3/3 dentro do alvo.
- **Registro:** CSV por sessão em `docs/qa/runs/`; 1 nota-resumo por rodada em `docs/qa/playtest_results_<data>.md` (time-to-fun de cada um, degrau-gargalo se houver, veredito pass/refazer, decisão de ajuste). Vídeo OBS opcional anexado/linkado, não obrigatório.

---

## Decisões Abertas

| ID | Questão | Recomendação |
|---|---|---|
| **PT-1** | `timestamp_ms_gameplay` deve excluir pausa via clock próprio do jogo, ou registra wall-clock e o facilitador anota as pausas? | **Clock de gameplay no engine** (pausa não avança). Mais barato medir e impossível de enviesar; o `TelemetrySink` lê o mesmo relógio do loop. Confirmar com G.8. |
| **PT-2** | O `TelemetrySink` (flag de playtest) entra já no M.1 ou só num build dedicado de M.3? | **Plugar cedo (M.1)** atrás de flag desligada por default: o contrato §4.1 guia G.5/G.8 desde a construção e evita retrofit. Decisão de engenharia (flag opt-in), levar ao criador se houver custo de escopo. |

---

**Última revisão:** 23/12/2026, item `D71`: quarto do Gus na fatia, alvo da meta secundária e inimigo da luta, pelas decisões do líder de 23/12/2026; trecho com uma mão só, trecho sem som e filtro de daltonismo (§5), pela decisão de acessibilidade do líder de 23/12/2026. Revisão anterior: 22/12/2026, item `D71`: métrica primária até a primeira dedução em casa, primeiro combate como meta secundária medida à parte e qualidade final no gate de disparo, pelas decisões do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linhas 32 e 48).
