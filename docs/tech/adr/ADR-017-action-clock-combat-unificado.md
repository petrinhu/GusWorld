# ADR-017 — Combate unificado por Action-Clock (pedido do Gus + velocidade-por-carta)

**Status:** ACEITO (decisão do líder 2026-07-16), emendado em 2026-12-22 (seção "Alinhamento de 22/12/2026"; pontos técnicos do CTO pendentes de ratificação, ver `ADR-028`). Constrói ISOLADO agora; cutover do motor DEPOIS do M7 fechar. One-way-door de feel de combate.
**Origem:** pedido do Gus Dragon (`docs/design/mecanicas/pedido-arceus-battle-engine.md`) + a velocidade-por-carta compilada/interpretada já canônica (`combat-flavor.md §1-2`). Decisão de UNIFICAR os dois num sistema só (são a mesma camada: timing de ação). Pareceres: `software-architect` (técnico) + `lead-game-designer` (feel), convergentes.

## Decisão

Substituir a `InitiativeQueue` (fila CTB por array+cursor) por um **`ActionClock`** (escalonador por ticks, min-heap por `next_action_at`), unificando três coisas:
- **Motor de ordem** = o action-clock por-ator (estilo Pokémon Legends: Arceus).
- **Velocidade-base da carta** = a linguagem (compilada = rápida, `speedMult < 1`; interpretada = lenta, `speedMult > 1`) — a decisão de `combat-flavor.md §2` pluga NATIVO como o `cardSpeedMult`.
- **Alavanca do jogador por-cast** = os 3 estilos Normal/Ágil/Forte (modificam action-time + dano).

### D1 — Ritmo: HÍBRIDO (clock por-ator + proteção do Gus) [decisão do líder]
Cada ator compete no relógio individualmente (intercalação real entre os dois lados — honra o pedido literal do Gus, "P2 pode agir várias vezes seguidas"), **MAS com uma trava anti-starvation que protege o Gus (o mais frágil, HP 34)**:
- **Starvation-guard (//PLAYTEST):** nenhum membro da party pode ficar mais que `MAX_STARVE_TICKS` (ou N ações inimigas) sem agir; ao estourar, o `next_action_at` dele recebe um catch-up bump pra agir logo. Mata a dor #3 do Arceus que o próprio Gus listou ("preso sem jogar em multi").
- Redes de segurança já-existentes que continuam valendo: Análise Preditiva 1×/batalha (absorve golpe fatal, qualquer estilo), Gambito-Reordenar 2 AP (já força mudança de alvo do inimigo, `combat.md §12`), escalonamento de letalidade por MODOS-MORTE.
- _(Rejeitado: Arceus puro sem proteção — reabre o "preso sem jogar" + ameaça o Gus. Rejeitado: conservador puro — não entrega o dinamismo que o Gus pediu.)_

### Comando da party (decisão do líder 2026-07-16): escolher entre os PRONTOS + segurar
O relógio decide QUANDO cada membro fica pronto (não é mais o free-order do 1B). Quando 1+ membro da party está pronto, o jogador **escolhe qual joga** (ação + alvo) e **pode SEGURAR** um membro pronto pra sequenciar (esperar outro ficar pronto e decidir a ordem dos dois). O jogador **sempre escolhe o ALVO** da ação (single/AoE) — isso é ortogonal ao motor e nunca muda. O que se perde vs 1B: forçar um membro a agir ANTES do relógio dele deixar. _(Rejeitado: "banco" total de turnos = afrouxa a pressão do relógio; mínimo sem-segurar = menos controle de ordem.)_

### Indicador de prontidão — barra de carga + LED sobre a cabeça (decisão do líder 2026-07-16, camada de UI/battle-screen)
Cada personagem exibe, **sobre a cabeça**, uma **barra de carga** (fração = quanto falta pro `next_action_at`, lida direto do action-clock — dado nativo, sem sistema novo) com um **LED na ponta direita da barra**:
- **PRONTO (pode ser escolhido):** LED **verde vivo**, aceso, leve glow.
- **CARREGANDO:** LED **verde escuro** (apagado) + um **pontinho branco** de brilho especular (parece LED físico desligado pegando luz ambiente).
É a leitura "quem posso escolher AGORA" por-personagem; complementa a fila/clock visível (`battle-screen.md D4`). Entra no **cutover/battle-screen** (o build isolado do ActionClock é só lógica).

**Ancoragem = HOST-DRAWN (render2d), decisão do líder 2026-07-16 pós-parecer do glintfx (bus, thread `combate-action-clock`):**
- **Host-drawn, não glintfx.** O host é dono da câmera/projeção/posição do sprite na arena; ancorar via glintfx só adicionaria um round-trip `set_property` por-frame (lookup por string ~1.3µs/chamada × N atores) sem eliminar o world→screen. Quad com fill proporcional + LED de 2 estados é arte trivial no pipeline de sprite que já existe. **Não precisa de nada do glintfx pra isso.**
- **SEMPRE VISÍVEL (always-on-top, ignora depth-test) [decisão do líder].** A função é gameplay-legibilidade ("quem posso escolher AGORA"); não pode sumir atrás de geometria/personagem no meio da luta (convenção de health-bar). _(Rejeitado: LED world-space que oclui como sprite — mais imersivo, mas arrisca perder a leitura num momento ruim.)_
- **Brilho = pontinho especular MANUAL host-drawn [decisão do líder], não glow RCSS.** Mantém o "verde vivo aceso / verde escuro apagado + pontinho branco especular" já especificado. _(Rejeitado: glow real via `filter: drop-shadow` do glintfx — obrigaria o LED a X-ray e criaria dependência cross-camada; se um dia quiser mais brilho, um quad pré-blurado no render2d resolve host-drawn, preservando oclusão e sem depender da lib.)_
Viável: confirmado (glintfx mediu perf e oclusão antes de recomendar).

## Alinhamento de 22/12/2026 (emenda do software-architect)

Esta emenda alinha o ADR ao que o líder decidiu em 07/12/2026 (`docs/decisoes-do-lider.md`, "ações por vez na luta") e ao canon de `docs/design/mecanicas/combat.md` §3 e §4. A decisão de mecânica é do líder; os pontos técnicos vêm do CTO e estão pendentes de ratificação (GW-13, ver `ADR-028`).

- **Até três ações por vez, espera somada (decisão do líder).** O relógio reseta uma vez por turno, no `TurnEnd`, e não a cada ação. A espera até a próxima vez do ator é a soma do custo de espera de cada ação do turno. "Passar" custa 0 AP e não soma espera. Substitui o reset pós-ação do texto original.
- **Piso de espera (pendente do líder).** `PISO_DE_ESPERA` impede que um turno sem ação devolva o mesmo ator ao mesmo instante. O valor e se o turno perdido por Stun paga só o piso ficam para o playtest.
- **Aritmética inteira (ponto técnico do CTO).** Fatores como razões inteiras, uma única regra de arredondamento, ordem de operações fixa. O replay byte a byte do D13 é o detector permanente.
- **Desempate completo.** A cadeia termina no identificador único do ator, além da preferência do jogador (`combat.md` §4).
- **Resolução atrasada (ponto técnico do CTO).** Só a transição que resolve a carta enfileira a pendência. Stun, Disrupt, Silence ou dano ao lançador cancelam as pendências dele, com evento tipado de erro. Cancela quem chega em instante estritamente menor; no mesmo instante, a pendência resolve antes de qualquer turno eleito ali. Entre pendências, a ordem é instante, id do lançador e id da pendência, sem consumir sorteio.
- **Sorteio do relógio.** O relógio nunca consome sorteio. Consomem a mira do inimigo (com refazimento por firewall, provocação ou Gambito), a fórmula de dano e a fuga (`combat.md` §4).
- **Pendências do líder mantidas abertas:** o formato exato da trava anti-inanição (ticks ou contagem de ações) e os números marcados `//PLAYTEST`.

## Arquitetura

```
struct ActionClockEntry { CombatActor* actor; int next_action_at; int last_acted_at; };
// escalonador = heap por next_action_at; pop() = próximo a agir.
// desempate: (last_acted_at asc → SPD desc → preferência do jogador)  [segue o pedido do Gus, D3]

// reset no TurnEnd (emenda de 22/12/2026, ver "Alinhamento" abaixo):
espera(acao) = inteiro_de( BASE_CLOCK, SPD_efetivo, fator_da_acao(acao), fator_do_estilo(estilo, cadeiaAgil) )
next_action_at = instante_corrente + max( PISO_DE_ESPERA, soma das espera(acao) do turno )
```
- **Ticks INTEIROS** (não float) — consistência com a §11 (tudo int/lround), preview determinístico trivial, zero risco de não-determinismo cross-compiler (CI Windows MSVC + Linux já validado). [D2 arch] Os fatores entram como razões inteiras (por exemplo 85/100), com uma única regra de arredondamento declarada; a fórmula de ponto flutuante original foi retirada pelo risco de divergência entre plataformas (`combat.md` §4).
- **Cast interpretado ("resolve N casas à frente") = resolução AGENDADA num tick futuro** (`PendingResolution{efeito, alvo, resolve_at}`, evento one-shot no mesmo clock; cancelável por Stun/Disrupt/Silence/dano antes de `resolve_at` → RUNTIME ERROR, já canon). Nunca foi implementado em código (só doc) → nasce direto no modelo novo, sem clamp de array.
- **Estilo NÃO toca a fórmula de dano na ordem de RNG:** `multEstilo` entra na cadeia divisiva §11 como fator novo (padrão `multExpose`/`multAmbiente`), ANTES do sorteio de canal — zero mudança no consumo de RNG, zero mudança no Planck/average-preserving. **Nunca toca `multFraqueza`** (a roda de fraqueza continua o eixo dominante; o estilo AMPLIFICA a leitura certa: Forte na fraqueza 1.5×1.5=2.25×; Forte na resistência 0.66×1.5≈0.99× — reforça "vence por lógica").

## Números baseline (//PLAYTEST — parecer do lead-game-designer, N=3 afina)
- `BASE_CLOCK` = 1000 (constante de calibração).
- **cardSpeedMult:** compilada **0.85** · interpretada **1.35** · ataque básico 1.00.
- **styleMult (tempo / dano):** Normal 1.00/1.00 · **Ágil 0.55/0.50** (dano −50% FIXO) · **Forte 1.60/1.50**. [D2 game = "fiel ao Gus"]
- **Ágil consecutivo = decaimento suave** (não hard cap): 1ª ×0.55, 2ª ×0.75, 3ª+ ×0.90 (dano sempre ×0.50); loga o decaimento no terminal. Mata o double-turn infinito por anti-economia, sem trava de UI. [D3]
- **IA:** Trash (`ScriptedBrain`) sempre Normal (previsível, `combat.md §13.1`); estilo esperto só no `UtilityBrain` (Elite/boss, fase posterior), por heurística DETERMINÍSTICA, **nunca por sorteio** (fura o pillar). [D4]
- **Especiais/Super = FORA da alavanca de estilo** (Normal-only, no valor canônico fechado) — são classe curada (2 camadas, 2026-07-16); não triplicar a superfície de teste adversarial de cada EffectKind.

## Transparência (a dor #1 do Gus — já 90% resolvida)
O contrato `IEnemyBrain::PreviewIntent` já é OBRIGATÓRIO e legível (§13; só o Patch-Zero é caótico, one-way-door dele). Estender o record `IntentPreview` (`combat.md:814`) com **`EstiloProjetado` + `TicksProjetados`** (vira "ver o action-clock"). **REGRA DURA (gate de teste, igual ao gêmeo preview↔real do Planck/A2):** `PreviewIntent()` e `DecideAction()` do MESMO inimigo retornam o MESMO estilo pré-comprometido — senão reproduz o bug do Arceus (preview mente). Preview "rico" (variações se-inimigo-usar-X) = 2ª onda de UI, não bloqueia o motor.

## Migração (mapa do software-architect)
- **INTACTO (9 de 13 EffectKinds + §11 + CombatActor):** ApplyStatus, Leech, Reflect, HypotenuseCombo, CloneAlly, ChainDamage, RepeatLastAction, DamageQuantize/Planck, RevealIntent/Scrying, TokenRefund, ApEfficiency-face1. Fórmula de dano, roda de fraqueza, status, Shield — ortogonais, não mudam.
- **MIGRA (mais simples):** Einstein/DelayAction + Gambito-Reordenar (`reorder_pending`) + Knockback (`delay_current`) → viram `+N ticks` no `next_action_at` (já são "manipulação de timer" disfarçada de posição de array). Gambito-Reordenar fica MAIS legível ("atraso X ticks reais" vs "1 slot").
- **REWORK de fórmula (não de motor):** `turnoIndex`/`round_index` GLOBAL → contagem própria por-ator (`own_turn_count` p/ mana ramp `2+n`) + "rodada" = janela de N ticks (p/ ambientes T1/T2, Hayek/`round_actions_`, Mises-face2).
- **REWRITE:** `InitiativeQueue` → `ActionClock`; ~130 de ~465 testes de combate (os de ordem/cursor/round) reescrevem; ~335 (dano/status/roda) só recompilam. Ganho estrutural: "tempo só anda pra frente" no clock ELIMINA a classe de bug de cursor que o `COMBATE-FILA-CURSOR-FIX` consertou à mão.

## Plano [decisão do líder: isolado agora, cutover pós-M7]
1. **AGORA (zero risco pro M7):** construir o `ActionClock` ISOLADO (módulo próprio + harness), provando a fórmula de reset + os 3 estilos + o decaimento do Ágil + o desempate + o starvation-guard + a `PendingResolution` contra os **6 casos de exemplo do Gus** (Caso 1-6 do pedido = casos de teste prontos). NÃO tocar `CombatStateMachine`/`InitiativeQueue` de produção.
2. **Cutover (DEPOIS do M7):** onda dedicada `ARCEUS-CLOCK` — reescrever o turn-loop da FSM + os ~130 testes de ordem + o rework de "rodada", com auditoria-dominó (`qa-engineer`/`internal-auditor`). Sem flag de coexistência (abstração vazaria; ninguém pediu troca-de-motor em runtime).

### Caso 5 (Forte spammado): DECIDIDO manter suave [decisão do líder 2026-07-16]
O build isolado revelou que, com Forte fixo em 1.60× (sem decaimento próprio, ao contrário do Ágil) e SPD igual, a maior sequência consecutiva do oponente **trava em 2, nunca chega a 3** — mais "seguro" do que o esboço à mão do Gus (que ilustrava 3 P2 seguidos). O esboço é ilustração, não simulação. **Decisão do líder: MANTER suave (máx 2 consecutivas); Forte NÃO ganha decaimento próprio.** Razão: protege o Gus (HP 34) do "preso sem jogar" — que foi uma dor que o próprio Gus listou no Arceus. Revisitar SÓ se o N=3 mostrar que Forte-spam ficou dominante/seguro demais (aí o lever pronto = dar ao Forte um decaimento análogo ao do Ágil). Não é mais "achado a vigiar" — é comportamento canônico até prova em contrário no playtest.

## Pendências a confirmar retroativamente / vigiar no N=3
Números //PLAYTEST (multiplicadores, BASE_CLOCK, MAX_STARVE_TICKS); o "Golpe+status" das comuns piora com Forte (já no radar do N=3); a mecânica exata do starvation-guard (ticks vs contagem de ações). **Cobertura (achado do qa adversarial 2026-07-16, fechado antes do commit):** 4 buracos que o mutation testing pegou — cardSpeedMult dentro da fórmula, global_tick absoluto, desempate D3 com dimensões em conflito, PendingResolution no tick resolve_at−1 — viram TEST_CASE dedicados; no cutover pós-M7 revalidar com SPD/cartas reais de `CombatActor`. Cross-ref `CARTAS-CAST-TIME` (absorvido por este ADR), `COMBATE-TEORIA-JOGOS`, `MODOS-MORTE`, `battle-screen.md D4` (fila visível → clock visível).
