# Knowledge Progression — Spec de Design
**Status:** Canônico. Ratificado Sprint 2 W2 2026-06-03. Consolida F2-D.3 + F2-DSGN.KP.
**Cross-ref:** combat.md §11 (fórmula canônica), pillars.md.

> **Convenção:** pt-br, sem em-dash. Termos game-dev no original (variance, kill, threshold, crossover).

## 1. O que esta spec faz (e o que NÃO faz)

A fórmula em combat.md §11 JÁ está implementada e é canônica. Esta spec NÃO a altera: alimenta-a.
Ela define **os valores que o engine ainda não tem**: o que conta como kill,
o threshold do Scan passivo, e o gating do Diário de Campo. Serve Pillar 1 (lógica vence força:
conhecer o inimigo remove a incerteza, anti-grind GDD §5) e Pillar 4 (Diário com voz analítica de 11 anos).

### Dois eixos independentes (reconciliação canônica)

Há DOIS contadores de "conhecer o inimigo" que NÃO se confundem:

| Eixo | Contador | O que faz | Vive em |
|---|---|---|---|
| **A. Variância de combate** | `KnowledgeKills` por TIPO de inimigo (decisão do criador de 2026-06-03, §9) | decai ±30%→±5% (combat.md §11) | engine POCO + SaveSystem |
| **B. Bestiary do Diário** | progresso por 5 estágios de documentação | preenche entry narrativa + Knowledge categorial | diary/entries-fichas-bestiary.md §5 |

Eixo A é **mecânico** (controle de dano). Eixo B é **narrativo** (compreensão + ending-gate, knowledge-gates.md).
O modelo de progressão do bestiary (5 estágios de documentação por espécie, evento de domínio por estágio, decisão do
líder de 30/08/2026) é canônico em entries-fichas-bestiary.md §5; esta spec NÃO o toca. O que falta e é definido
aqui = a curva do Eixo A + o Scan passivo + a ponte entre os dois.

## 2. Kills por tier (Eixo A — proposta para ratificação)

`varianceFactor = max(0.05, 0.30 × e^(-knowledgeKills × 0.10))` (combat.md §11, canônica). Crossover natural ~18 kills.
A trava contra o farm é o teto de vitórias por tipo e dificuldade (economia.md §2.2), que vale só no encontro repetível
e é a única, também para o conhecimento; a luta marcada no mapa fica fora do teto e paga uma vez só. Invariante: o limiar de cada vantagem de conhecimento, como o do Scan passivo, fica menor ou igual ao teto de vitórias que o modo conta; o número que fecha isso em cada modo sai da folha de orçamento, economia.md §2.3, que decide antes do código o acerto entre as vitórias para dominar um tipo e o teto do Hardcore (decisões do líder de 23/12/2026).

| Tier | Kills p/ dominar (variância ±5%, "Vector mode") | Kills p/ Scan passivo | Brain (combat.md §13) |
|---|---|---|---|
| **Trash comum** | 30 (piso ±5% só assintótico; ver §5) | **8** (canon DA-1) | ScriptedBrain |
| **Elite** | limitado pelas aparições do tipo; no encontro repetível, para no teto do tipo (economia.md §2.2) | **6** (canon DA-1) | UtilityBrain |
| **Mini-boss** | limitado pelas aparições do tipo; no encontro repetível, para no teto do tipo (economia.md §2.2) | **3** (canon DA-1) | UtilityBrain |
| **Boss** | sempre ±30% (kill único) | nunca (1 encontro) | UtilityBrain (+Perlin = Patch-Zero) |

Leitura de design: nenhum tipo se "resolve" à base de repetição além do teto, porque depois dele o encontro
se resolve sozinho, sem tela de luta. Isto protege Pillar 1 (a curva não vira power-creep) sem catch-up artificial.

## 3. O que conta como "kill" para KnowledgeKills (proposta)

`KnowledgeKills` é "encontros resolvidos com aquele tipo via análise", não "corpos no chão". Proposta:

| Evento | Conta? | Racional (Pillar 1 / anti-grind) |
|---|---|---|
| Derrotar o inimigo em combate | **+1** | observação completa do padrão do início ao fim |
| Fugir do combate (Flee, combat.md §14) | **0** | não observou o ciclo completo; sem aprendizado |
| Scan do tipo (1 AP, combat.md §12) | **0** (DA-2 canon) | Scan revela dado; kill = ciclo completo em combate. KnowledgeKills continua int. |
| Vitória contra o mesmo tipo acima do teto por dificuldade (economia.md §2.2) | **0 Knowledge categorial** (Eixo B); o encontro repetível se resolve sozinho e paga zero crédito e zero XP, e só abate 3 cr da dívida do Hospital, se houver | knowledge-gates.md §8 (anti-grind: bestiary cap dá zero); decisões do líder de 07/12/2026 e de 23/12/2026 |

Nota: a variância (Eixo A) continua a decair com kills mesmo além do bestiary cap, mas depois do teto por
tipo e dificuldade (economia.md §2.2) o encontro se resolve sozinho, sem tela de luta, e o ponto é teórico.
Os encontros aleatórios (encontros-aleatorios.md §2) não têm fim, e o teto é a única trava contra o farm.

## 4. XP diferencial por zona × Knowledge (dois sinais convergentes anti-grind)

**Teto do líder (07/12/2026 e 23/12/2026):** o teto de vitórias por tipo (economia.md §2.2) também limita a XP. Depois do teto, o encontro paga zero crédito e zero experiência; enquanto o grupo deve ao Hospital, abate 3 créditos da dívida, e só dela. A experiência só adianta os pontos da árvore e some da tela quando a árvore fecha (arvores-de-habilidade.md §7). O diferencial por zona abaixo segue como está.

`xp = base_xp × max(0, 1 - (player_zone - enemy_zone) × 0.15)` (combat.md §11, canônica; vive em game/, F2-G.8).

Os dois sistemas convergem para o MESMO sinal anti-grind, por vetores opostos:

- Farmar inimigo fraco (zona baixa) -> **XP despenca** (chega a 0 com 7 zonas de gap).
- Farmar o mesmo tipo -> **variância despenca** (combate fica trivial e sem surpresa) E **Knowledge categorial satura** (bestiary cap = 0 ganho).

Resultado: repetir não dá poder (XP), não dá tensão (variância mínima), não dá compreensão (Knowledge cap).
O jogo "não responde a esforço repetitivo" (knowledge-gates.md §8). Progressão é linear-narrativa (GDD §5).

## 5. Curva visual (Eixo A — valores calculados para ratificação)

`varianceFactor = max(0.05, 0.30 × e^(-kills × 0.10))`. "% incerteza" = ±varianceFactor sobre o dano.
Esta curva é só do Eixo A (variância de combate); o Eixo B (Bestiary do Diário) tem o próprio modelo de
progressão, canônico em entries-fichas-bestiary.md §5, e não é indexado por esta tabela.

| kills | varianceFactor | % incerteza | Scan passivo (Trash)? |
|---|---|---|---|
| 0 | 0.300 | ±30.0% | não |
| 1 | 0.271 | ±27.1% | não |
| 3 | 0.222 | ±22.2% | não |
| 4 | 0.201 | ±20.1% | não |
| 6 | 0.165 | ±16.5% | não |
| **8** | **0.135** | **±13.5%** | **SIM (proposta Trash)** |
| 12 | 0.090 | ±9.0% | sim |
| 18 (crossover) | 0.050 (≈) | ±5.0% | sim |
| 30+ | 0.050 (piso) | ±5.0% | sim |

Observação numérica: o piso ±5% só é atingido formalmente por volta de kills≈18 (`0.30 × e^(-1.8) ≈ 0.0496` -> clamp 0.05).
Até onde cada tipo chega depende do teto de vitórias do tipo na dificuldade (economia.md §2.2).
A tabela acima é a fonte-de-verdade para os testes de balance (F2-D.1) e para o tuning do threshold de Scan passivo.

## 6. O Diário de Campo (Bestiário leve) — ponte Eixo A↔B

O Diário JÁ existe como sistema narrativo (diary/, 8 docs canônicos Bloco H) e como UI (diary/ui-spec.md:
caderno escolar desenhado layer 1 + texto limpo layer 2). Esta spec só fixa a regra de **quando a entry aparece e cresce**,
alinhada à curva §5, e confirma o tom (Pillar 4).

- **Trigger de abertura:** stub aparece **após o 1º combate** com o tipo (não após Scan), conforme
  entries-fichas-bestiary.md §5.1. Scan isolado revela HP+fraqueza no HUD, mas não cria a entry narrativa.
- **Estágios de documentação (DA-3, canon 2026-06-03, resolvido em 05/09/2026):** o modelo de 5 estágios de
  documentação vale igual para toda espécie (exceção: 5 espécies travam no estágio 2 e 1 trava no estágio 4, sem
  nunca alcançar o estágio 5; lista completa em entries-fichas-bestiary.md §5), canonizado em
  entries-fichas-bestiary.md §5. Decisão do líder em 05/09/2026:
  a profundidade de documentação NÃO varia por tier, os 5 estágios valem igual para Trash/Elite/Mini-boss/Boss;
  o que varia entre tiers é só a capacidade de cada espécie de alcançá-los (o teto de vitórias por tipo e dificuldade, economia.md §2.2;
  encontro único de missão ou clímax trava mais cedo por estrutura de reencontro, não por desenho de documentação
  menor).
- **Tom (DA-4 canon 2026-06-03):** híbrido. Stats técnicos (HP/fraqueza/counter) SEMPRE; lore/origem só na
  última página em voz analítica de Gus (prodígio 11 anos). Serve Knowledge categorial sem virar lore-dump.
- **Conteúdo por página (tom Pillar 4, prodígio 11 anos):** stub = observação crua, hipótese ("hipótese:
  vulnerável a ultrassom?"); pág2-3 = confirmação técnica ("confirmado após 3 testes"); pág4 = exploit +
  companion-counter ("Cauã abre janela em 2 turnos; Linda finaliza em 1"). Voz analítica, "mostre não conte"
  (entries-fichas-bestiary.md §Princípio). Patch-Zero é exceção: a entry NUNCA estabiliza (glitch tipográfico).
- **O número não aparece no Diário:** `KnowledgeKills` é técnico (HUD); o Diário mostra ESTADO (borrado/parcial/
  cristalino), não o inteiro (knowledge-gates.md §6.1). Coerência de UX já canônica.

## 7. Anti-degeneração (como a curva protege os pillars)

| Risco de degeneração | Trava nesta spec |
|---|---|
| Grind por repetição | Teto de vitórias por tipo e dificuldade (economia.md §2.2), a única trava, limita crédito, XP e Knowledge do encontro repetível; a luta marcada no mapa fica fora do teto e paga uma vez só (decisões do líder de 23/12/2026). Os encontros aleatórios não têm fim (encontros-aleatorios.md §2), então o teto é o que segura o farm. XP↓ + variância↓ + Knowledge-cap convergem (§4). |
| Hiper-especialista trivializa TODOS de um tipo cedo demais | Cada tipo para no teto de vitórias por tipo e dificuldade (economia.md §2.2). Boss SEMPRE ±30% (kill único). |
| Scan passivo vira "Scan grátis pra tudo" | Threshold POR TIPO (não global): cada novo tipo recomeça em "Scan custa 1 AP". Conhecimento não transfere. |
| Catch-up / pity artificial | NENHUM. A curva é monotônica e determinística; não há rubber-band. Pillar 1 (sem aleatoriedade punitiva, mas também sem muleta). |
| Fugir pra farmar variância sem risco | Flee = 0 kills (§3): não há atalho sem enfrentar o ciclo completo. |

## 8. Integração com o Vertical Slice (F2-E.5)

O VS de combat.md §17 entrega 2 inimigos: **Sentinela-Bit** (Trash, HP 33, `combat.md` §17) + **Daemon-Guard** (Elite, HP144),
ambos tipo Cinético / fraqueza Elétrica (Cauã é o DPS natural).

- **No slice, `KnowledgeKills` vem fixo** (combat.md §17 "Fora do slice": alimentação real pelo SaveSystem = jogo posterior).
  Para o VS, propõe-se demonstrar a curva com 2 valores plugados: `KnowledgeKills=0` (1º encontro, ±30%) e
  `KnowledgeKills=8` (encontro "dominado", ±13.5%, Scan passivo ativo) para validar o sinal em playtest.
- **Primeiras ~10 batalhas (manifestação esperada):** encontros 1-2 com Sentinela-Bit = surpresa (±30%, Scan custa AP,
  stub no Diário). Encontros 3-6 = padrão lido (variância caindo, pág2-3, jogador percebe que Elétrico é a chave).
  Encontros 7-10 = Scan passivo do Sentinela-Bit ativa (±13.5%), liberando o AP do Scan para ataque/Gambito.
  O Daemon-Guard (Elite, menos aparições) permanece com mais incerteza: ensina o contraste entre tiers.
- **Métrica de playtest (N=3 familiar, GDD §8):** observar se o jogador NOTA o Scan virar grátis (feedback claro
  de "dominei este tipo") e se a queda de variância é SENTIDA como controle, não como tédio. Hipótese falseável:
  "o jogador troca o AP de Scan por ofensiva assim que o Scan passivo ativa". Se não trocar, o threshold (8) está alto.

## 9. Notas de implementação (delegado Fase 2, não-bloqueante do VS)

- Thresholds = data-driven (tabela por tipo, não hardcoded), para tuning em playtest sem recompilar.
- Scan passivo: quando `KnowledgeKills >= scanPassiveThreshold[tipo]`, o custo de AP do Scan daquele tipo = 0
  (combat.md §12 já prevê o passivo permanente; falta só o número, fixado aqui como proposta §2).
- A ponte para o Diário (Eixo B) é via `PlayerBus.CombatResultReceived` (combat.md §16); o engine POCO de combate
  não referencia o Diário (mantém-se reutilizável).

> **Implementação canônica (2026-06-03, F2-E.9/G.XP).** KnowledgeKills é **por TIPO de inimigo** (não por personagem da party): mora em `SaveDataV1.EnemyKnowledge` = `Dictionary<string,int>` (chave = enemyTypeId, valor = kills do player contra o tipo). É essa fonte que `CharacterRepository.LoadEnemyActor` lê para setar `CombatActor.KnowledgeKills` do alvo, alimentando a variância (combat.md §11). Save `save_version` v2→v3 + `MigrateV2ToV3` (forward-only, CONTRACT §7). POCOs testáveis: `EnemyKnowledgeTracker` (incremento puro: só Victory + inimigo derrotado conta; Flee/Defeat=0, §3) e `XpDifferential` (fórmula §11, fator clamp **[0,1]** — sem bônus por enfrentar acima do nível, anti-grind §7, decisão criador 2026-06-03). `CharacterSaveState.KnowledgeKills` (Sprint 8) ficou **vestigial** (não alimenta variância; reservado para eventual "maestria per-character"). **Wiring ao vivo** (persistir o incremento após a luta + XP com dado real de zona) = F2-G.8/G.5 (precisa da cena de combate).

---

## Decisões Canonizadas (Sprint 2 W2 2026-06-03)

| ID | Decisão | Escolha |
|---|---|---|
| DA-1 | Threshold Scan passivo por tier | **Trash 8 / Elite 6 / Mini-boss 3** — ±13.5% Trash quando ativa; padrão lido mas incerteza residual |
| DA-2 | Scan sem derrota conta como kill? | **Não conta (0)** — kill = ciclo completo em combate; KnowledgeKills permanece int |
| DA-3 | Estágios de documentação do Diário por tier | **5 estágios de documentação, igual para toda espécie** (entries-fichas-bestiary.md §5); **resolvido em 05/09/2026:** a profundidade não varia por tier, só a capacidade de cada espécie alcançar os 5 estágios varia, ver §6 |
| DA-4 | Tom do Diário | **Híbrido** — stats técnicos sempre; lore/origem só na última página, voz analítica de Gus (Pillar 4) |

---

**Última revisão:** 26/12/2026: a UI do Diário é o caderno escolar desenhado, layer 1, mais o texto limpo, layer 2 (§6), pela decisão do líder de 26/12/2026 sobre o Diário, caderno escolar do Gus sobre a tela de jogo em pausa (`docs/decisoes-do-lider.md`, entradas das 09:06 e 09:07 de 26/12/2026).
