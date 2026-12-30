# Cartas: hardware, energia e pirataria — PROPOSTA DE NÚMEROS

**Status:** os 4 pontos estruturais (§8) estão **FECHADOS PELO LÍDER** (capacidade da bateria igual em todos os modos, decisão de 23/12/2026; vírus homebrew 55% fixo, `urandom` pirata backfire = 1/3 exato, crédito Gus Dragon, e desconto pirata×original escala por dificuldade, decisões de 2026-07-18). O restante do documento (números de fundo/derivação) segue **PROPOSTA `//PLAYTEST`** do `economy-designer`, preenchendo os `[calcular]` de [`cartas-hardware-pirataria-energia.md`](cartas-hardware-pirataria-energia.md). Todo número não marcado como FECHADO é **FRAMEWORK**: a PROPORÇÃO/lógica de derivação é o que se fixa agora; o valor exato pode mexer ±10-20% no playtest N=3, sem quebrar a estrutura.

**Atualização 2026-09-05 (decisão do líder):** os três blocos de números acrescentados nesta data (§9, §10 e §11), e a revisão adversarial que os auditou (§12), NÃO avançam para canon, nem por playtest N=3. Verbatim do líder: *"sobre os valores de cartas, baterias etc, guarde e deixe pendente para quando tivermos batalhas no jogo para poder fazer medicoes."* A partir de hoje, a fonte de verdade sobre estes três blocos é a MEDIÇÃO contra combate jogável, nunca a proposta escrita a seguir: o que está registrado em §9-§11 é ponto de partida para calibrar contra dado real quando houver batalha para medir, não valor a copiar direto para o jogo. A revisão do §12 encontrou nove defeitos estruturais nas três propostas, razão adicional, e não a única, para o adiamento. O §13 (SigKill), acrescentado depois, segue a mesma regra: proposta pendente de medição.

**Método:** nenhum número foi inventado solto — cada um deriva de um número canônico já fechado (ver "Deriva de" em cada tabela). Onde não havia âncora direta, usei a escada numérica já empregada no projeto (`8, 13, 21, 34, 55, 89, 144`) como grade de valores — o padrão de origem continua **velado**, nunca nomeado em texto de jogo. Exceção declarada: os pesos do `urandom` pirata (§4, 7/2/1/0/5, base 15), reponderados para o backfire dar 1/3 exato, ponto fechado pelo líder.

**Cross-ref:** [`cartas-hardware-pirataria-energia.md`](cartas-hardware-pirataria-energia.md) (o sistema), [`economia.md`](economia.md) (crédito canônico), [`cartas-technomagik.md`](cartas-technomagik.md) §2.2-2.3 (ChargeCost/Power), [`deck-mao-sistema.md`](deck-mao-sistema.md) (deck/mão), [`capacitor-item.md`](capacitor-item.md) (item de energia elétrica já desenhado, mesma família conceitual).

---

## 0. Resumo executivo (tabela única de consulta)

| # | Número | Valor proposto | Deriva de |
|---|---|---|---|
| 1a | **Capacidade de bateria: FECHADO PELO LÍDER, igual em todos os modos** (decisão de 23/12/2026; ver §1a e §8.1). **5ª classe `PirataEspecialFalso` fechada pelo `economy-designer` em 2026-07-19 (AMB-DADOS-01).** | 8/21/34/55/144 em todos os modos, os números do perfil Médio (Homebrew/Pirata comum/**Pirata especial falso**/Comum original/Especial) | escada numérica. PirataEspecialFalso = 34, o degrau que já faltava entre 21 e 55 |
| 1a | Drain por uso ("recurso Y") | **= ChargeCost da carta** (1/2/3 nas comuns, 5 nas especiais, este por decisão do líder de 23/12/2026), não escala por dificuldade | ChargeCost canônico (cartas-technomagik §2.2-2.3) |
| 1b | Degradação por ciclo de recarga | **−13 p.p. de SoH por recarga** | escada numérica |
| 1b | Piso de descarte (SoH mínimo) | **21% SoH** | escada numérica |
| 1b | Preço de recarga (base) | **8 cr** (decisão do líder de 23/12/2026; entra pela folha de orçamento, `economia.md` §2.3) | decisão do líder: a recarga fica mais cara para a bateria pesar no bolso |
| 1b | Multiplicador de recarga (degradação) | **1,2×–2,0×** linear com SoH entregue | já fixado no doc-fonte |
| 1c | Troca de bateria IN-BATTLE | **2 AP** | Gambito-Reordenar (combat.md, 2 AP) |
| 2 | Memória — Comum original | **5 MR** | 1 MR por Token-fonte (3 Tokens) arredondado |
| 2 | Memória — Especial original | **21 MR** | escada numérica |
| 2 | Memória — Homebrew (EPROM) | **13 kR** (teto) | tamanho de script = 5kR × ChargeCost |
| 2 | Ciclos de regravação homebrew antes de queimar | **8 regravações** | escada numérica |
| 2 | Tempo de upload homebrew | **1 beat narrativo** (gate, não timer) | precedente Hospital (economia.md §3.2) |
| 3 | Contaminação — Especial (original) | **0%** | canon fixo |
| 3 | Contaminação — Comum (original) | **1%** | escada numérica |
| 3 | Contaminação — Pirata especial | **8%** | escada numérica |
| 3 | Contaminação — Pirata comum | **21%** | escada numérica |
| 3 | Contaminação — Homebrew | **55% FIXO — FECHADO PELO LÍDER, não escala por dificuldade** (§8.2) | escada numérica |
| 3 | Propagação por cast (carta já infectada) | **13%** | escada numérica |
| 4 | `urandom` original — pesos (fraco/médio/forte/especial) | **21 / 34 / 21 / 8** (inalterado) | escada numérica |
| 4 | **`urandom` pirata — pesos — FECHADO PELO LÍDER: backfire = 1/3 exato** (§8.3, crédito **Gus Dragon**) | **7 / 2 / 1 / 0 / 5** (fraco/médio/forte/jackpot/backfire, base 15) = 46,7% / 13,3% / 6,7% / 0% / **33,3%** | reponderação exata pra backfire = 1/3 |
| 5 | Adware Sterling — tempo até o X | **5 segundos** | escada numérica |
| 6 | Cura do Turing: sucesso / queima | **62% / 38%** | split φ já usado em economia.md §3.3.2 |
| 7 | Carregador solar | **55 cr** | escada numérica |
| 7 | Powerbank c/ visor LED | **34 cr** | escada numérica |
| 7 | Carregador rápido | **21 cr** | escada numérica |
| 7 | Multímetro | **13 cr** (ou grátis, missão do Volta) | escada numérica |
| 7 | Pirata comum (preço) | escala com o desconto por dificuldade (linha abaixo); em qualquer modo, sai em média mais cara que a original, somado o vírus (decisão do líder de 23/12/2026, §7.2) | comum original 12-18cr (`deck-mao-sistema.md` §8c) |
| 7 | **Desconto mercado negro — FECHADO PELO LÍDER: escala por dificuldade** (§8.4) | Fácil 30% · Médio 50% · Difícil 70% · Hardcore 70% | ver §7.3 — quanto mais difícil, maior o desconto (mais tentador) |

---

## 1. Bateria CR2032

### 1a. Capacidade e "recurso Y" (drain premium): FECHADO PELO LÍDER (23/12/2026), IGUAL EM TODOS OS MODOS

**Modelo proposto (mantido):** a bateria não guarda "N usos" genéricos: guarda **unidades de carga**, e cada cast consome carga **igual ao `ChargeCost` da carta** (1/2/3 para COMUM, 5 para ESPECIAL, este por decisão do líder de 23/12/2026, `cartas-technomagik.md` §2.2-2.3). Isso implementa "recurso Y drena mais rápido" **sem inventar um eixo novo**: o "efeito premium" já É o ChargeCost mais alto. **Nem o `ChargeCost` nem a capacidade da bateria escalam por dificuldade** (decisão do líder de 23/12/2026). Para as **Híbridas** (Faraday/Maxwell/Newton/von Neumann/John Dee, cartas-technomagik §2.3): a face **passiva** (ChargeCost 0, sempre ligada) **não drena carga**; só a face **ativa**, quando disparada, consome as 5 unidades.

**Decisão do líder de 23/12/2026 (§8.1): a capacidade da bateria é igual em todos os modos**, com os números do perfil Médio (opção A); na economia de crédito, a dificuldade mexe no teto de vitórias pagas (`economia.md` §2.2):

| Dificuldade | Perfil | Homebrew | Pirata comum | **Pirata especial (clone-falso)** | Comum original | Especial (selada) |
|---|---|---|---|---|---|---|
| **Fácil** | igual em todos os modos (opção A) | 8 | 21 | **34** | 55 | 144 |
| **Médio** | igual em todos os modos (opção A) | 8 | 21 | **34** | 55 | 144 |
| **Difícil** | igual em todos os modos (opção A) | 8 | 21 | **34** | 55 | 144 |
| **Hardcore** | igual em todos os modos (opção A) | 8 | 21 | **34** | 55 | 144 |

**Racional específico do `PirataEspecialFalso` (AMB-DADOS-01, fechado pelo `economy-designer` em 2026-07-19):** a hipótese de partida da spec era "mesma capacidade do Pirata comum" (só o disfarge muda, o hardware por baixo é igual). Contra-argumento aceito: a própria tabela de contaminação (§3, já fechada) já trata o clone-falso como hardware de **qualidade intermediária**, não igual ao pirata genérico: 8% de risco, entre o Comum original (1%) e o Pirata comum (21%), porque o vendedor que fabrica um clone convincente o bastante pra enganar o display/scanner do jogador precisa de componentes/blindagem melhores que o pirata de fundo de quintal. Aplicando a MESMA lógica à bateria: o clone-falso fica um degrau ACIMA do Pirata comum, não igual a ele. Isso cai de graça na escada numérica já em uso: as outras 4 classes são 8/21/55/144, saltando o **34** que fica exatamente entre 21 e 55; nenhum número novo foi inventado, só o degrau que já estava faltando na sequência 8,13,21,**34**,55,89,144. Ordem monotônica preservada: Homebrew < Pirata comum < Pirata especial falso < Comum original < Especial.

**Racional:** na economia de crédito, a dificuldade mexe no teto de vitórias pagas (`economia.md` §2.2), e a capacidade da bateria fica igual em todos os modos (decisão do líder de 23/12/2026). A bateria pesa no bolso pelo preço da recarga (§1b), igual em todo modo, não pela capacidade.

**Sink de crédito (recalculado; consequência da base 8 da §1b, não decisão):** mesma metodologia do sanity check original: ~180 casts por carta comum ativa ao longo da campanha inteira (ChargeCost médio ~2), ~5 comuns ativos na mão, preço médio de recarga **~12,8 cr** (meio da faixa 9,6 a 16 cr, §1b).

| Dificuldade | Capacidade comum | Casts/carga (÷ChargeCost médio 2) | Trocas por carta (÷180 casts) | Trocas totais (×5 comuns) | **Sink de crédito total (× ~12,8 cr)** |
|---|---|---|---|---|---|
| Fácil | 55 | 27,5 | ~6,5 | ~33 | **~420 cr** |
| Médio | 55 | 27,5 | ~6,5 | ~33 | **~420 cr** |
| Difícil | 55 | 27,5 | ~6,5 | ~33 | **~420 cr** |
| Hardcore | 55 | 27,5 | ~6,5 | ~33 | **~420 cr** |

O sink de bateria de **~420 cr** fica perto do preço de uma subida de tier T2→T3 (~400 cr, `economia.md` §7.6). É teto, não média: recarregar você mesmo com o Carregador (§1b, §7.1) troca crédito por tempo, e quem usa o Carregador gasta menos. O número entra pela folha de orçamento da campanha (`economia.md` §2.3).

**Nota sobre a ESPECIAL:** capacidade/`ChargeCost` (144 ÷ 5) ≈ **~28 batalhas** até esgotar, em qualquer modo. Numa campanha com ~30-40 encontros elite/boss, uma especial MUITO usada (ex.: a Gaiola de Faraday, primeira especial obtida, usada o jogo inteiro, canon §9 do doc-fonte) pode precisar de **cerca de 1 troca de bateria**, reforçando a nota já canônica ("[a bateria selada] ainda exige cuidado no endgame").

### 1b. Degradação por ciclo de recarga + preço de recarga

**Não escala por dificuldade**, como a capacidade da §1a: degradação e preço de recarga seguem o mesmo valor em todo modo (decisão do líder de 23/12/2026).

- **Degradação:** cada recarga tira **13 pontos percentuais de State-of-Health (SoH)** da bateria (começa em 100%). Bateria abaixo de **21% SoH** é considerada morta — não seve mais pra recarregar (só vender/reciclar no ferro-velho, mesma regra de descarte-obrigatório do canon §5). Isso dá **6 recargas com a bateria saudável e uma 7ª, a última, que a deixa abaixo do piso**: depois de gastar essa carga, ela só serve pro ferro-velho, e a estação avisa antes de fazer a 7ª (100 → 87 → 74 → 61 → 48 → 35 → 22 → abaixo do piso).
- **Preço de recarga na estação:** base **8 cr** (decisão do líder de 23/12/2026: a recarga fica mais cara; entra pela folha de orçamento, `economia.md` §2.3), multiplicado por **1,2× a 2,0×** conforme o SoH da bateria que você entrega na troca (já fixado no doc-fonte, aqui só a fórmula):
  - `preço = 8 × (1,2 + 0,8 × (1 − SoH_normalizado))`, onde `SoH_normalizado = (SoH_entregue − 21%) / (100% − 21%)`, clamp [0,1].
  - Bateria quase nova entregue (SoH ~95%) → ~10 cr. Bateria quase morta (SoH ~25%) → ~15,7 cr.
- **Recarregar você mesmo** (fora da estação, com item Carregador — §7): grátis, mas custa **tempo de espera diegético** (já fixado no doc-fonte como trade-off; proponho: 1 beat narrativo de espera passiva, mesmo padrão da cura grátis do Hospital §3.2 — sem inventar um relógio novo).

### 1c. Troca IN-BATTLE

**2 AP, não escala por dificuldade** (`AP = 3 fixo/turno` também não escala, combat.md §5 — manter a troca em 2 AP em todo modo preserva a mesma "sensação tática" da ação, o aperto vem da CAPACIDADE §1a, não do custo da troca em si). Ancorado no `AP=3 fixo/turno` (combat.md §5) e na régua de custo já canônica: ações leves (Scan, Gambito-Prever, gadgets, usar Ampola) custam **1 AP**; reposicionamento tático pesado (Gambito-Reordenar) custa **2 AP**. Trocar bateria em combate é uma ação de emergência do mesmo peso que reordenar a fila — cara o bastante pra ser uma decisão real (deixa só 1 AP de sobra no turno), mas não consome o turno inteiro (3 AP), preservando a "válvula" que o doc-fonte pede.

---

## 2. Memória (Runa)

| Tipo | Capacidade | Deriva de |
|---|---|---|
| **Comum original** | **5 MR** | arredondamento de "1 MR por Token" (carta = 3 Tokens compilados, cartas-technomagik §2.2) + folga de firmware |
| **Especial original** | **21 MR** | ~4× a comum — script legendário pré-compilado, mais complexo |
| **Homebrew (EPROM vazia)** | **13 kR** (teto de capacidade) | ver fórmula abaixo |

**Por que o teto de homebrew é MUITO menor (kR, não MR) mesmo pra copiar a MESMA função:** a ROM original de fábrica é "bloatada" de propósito (diagnóstico, anti-tamper, certificação, redundância — o excesso burocrático-corporativo, sátira do Sterling/DRE já canônica em `project_axiologia_canonica`). Uma cópia homebrew magra tem só o payload funcional puro, sem nenhuma dessas camadas — daí caber em muito menos espaço, ao custo de ser instável (ligação direta com §3, risco de vírus).

- **Fórmula do tamanho do script comum (aplica a homebrew e a original por igual, unidade kR):** `tamanho ≈ 5 kR × ChargeCost`. Mana 1 → 5kR · Mana 2 → 10kR · Mana 3 → 15kR.
- **Com teto de homebrew = 13kR:** cabe copiar Jab (5kR) e Golpe+status (10kR), **NÃO cabe** copiar Assinatura tier-3 (15kR > 13kR). **Isso é um gate de design deliberado, não um bug:** pirataria/homebrew serve pro básico; o efeito mais forte de cada família continua sendo prestígio de canal legítimo (loja/loot/craft). Reforça a lição Bastiat — "o barato serve pro simples, não pro que importa de verdade".
- **Ciclos de regravação antes de queimar (canon §3: "regravável, mas desgasta até queimar"):** proponho **8 regravações** por carta homebrew antes do EPROM morrer de vez (vira sucata, só ferro-velho). Eixo INDEPENDENTE da bateria (§1) — um é energia, outro é desgaste de escrita física.
- **Tempo de upload homebrew ("muito lento"):** proponho **gate narrativo, não timer de espera real** — reusa o padrão já canônico da cura grátis do Hospital (economia.md §3.2: "1 beat narrativo"). Você deixa a carta na bancada do mercado negro (§14 do doc-fonte) e ela fica pronta ao cruzar o próximo beat/nó de mapa. **Zero UI nova** (sem barra de progresso, sem contagem de segundos) — barato pra dev solo e mecanicamente honesto com "muito lento" sem irritar o jogador com espera real. *(Ver AMB-01 abaixo — alternativa de UX existe, é decisão leve.)*

---

## 3. Contaminação por vírus (%) — FECHADO PELO LÍDER (2026-07-18): 55% FIXO, NÃO ESCALA POR DIFICULDADE

**Decisão do líder (§8.2, opção A):** o risco de contaminação da homebrew fica em **55% fixo em todos os modos de dificuldade** (Fácil/Médio/Difícil/Hardcore); ao contrário do desconto (§7.3), este número **não** ganhou um eixo de escala. O vírus morde igual em qualquer modo; é o desconto (§7.3) e a economia geral (mais magra no Difícil) que fazem a MESMA mordida doer mais forte quando o modo é mais difícil, o que reforça exatamente o racional do líder para o §8.4 ("como o vírus morde igual, a lição bate mais forte no hard").

Tabela respeitando a ordem canônica **especial(0) < comum < pirata especial < pirata comum ≪ homebrew** (doc-fonte §9):

| Tipo | Risco de contaminação (na aquisição/exposição) |
|---|---|
| Especial (original) | **0%** (canon fixo — só a arma dedicada da Sterling no clímax, nunca RNG) |
| Comum (original) | **1%** |
| Pirata especial (clone-falso) | **8%** |
| Pirata comum | **21%** |
| **Homebrew (EPROM)** | **55%** |

**Quando rola:** 1 vez, no momento de AQUISIÇÃO da carta (loot/compra/upload homebrew) — fica marcada como `IsInfected` oculto (canon: vírus é sempre oculto até o Turing diagnosticar ou o payload disparar). Escada 1/8/21/55: de 8 em diante cada degrau pula um termo da sequência (razão ~2,6×); o salto 1→8 é maior de propósito, porque a procedência original é uma diferença de qualidade, não de grau.

**Propagação secundária (carta JÁ infectada, ao ser conjurada — doc-fonte §9, vetor "worm de deck"):** proponho **13%** de chance de contágio por cast de uma carta infectada, diagnosticada ou não, nas 3 direções descritas no doc-fonte (deck inimigo / ecossistema / próprio deck). Número secundário, menos crítico que a tabela principal — ajustável livremente no playtest sem afetar a ordem estrutural acima.

### 3a. Qual payload, dado que infectou — AMB-07 FECHADA PELO LÍDER (2026-07-20): ponderado por classe //PLAYTEST

**Decisão do líder (AMB-07, `cartas-spec-logica.md` §5.1):** quando a rolagem de §3 acima marca a carta como infectada, o TIPO de payload (dos **4 disparáveis hoje**: `Worm`, `LogicBomb`, `Backdoor`, `ZipBomb` — Falso-benigno bloqueado, Adware fora da rolagem por ser opt-in, arma-scriptada da Sterling fora) **não é uniforme**: é ponderado pela classe de origem da carta, seguindo o princípio "pirata puxa payload pior" — quanto mais suja a proveniência (mesma ordem já fechada em §3: Comum ≪ Pirata especial falso < Pirata comum ≪ Homebrew), mais o payload sorteado tende pro lado destrutivo.

**Ranking de severidade dos 4 payloads** (mais brando → mais destrutivo, base pra ponderar):

| Payload | Por quê nessa posição |
|---|---|
| **Backdoor** (mais brando) | passivo, sem dano funcional na carta — só vazamento de informação contínuo pra IA inimiga (`cartas-spec-logica.md` §4.2). Incômodo, não destrutivo. |
| **Worm** | soma espera extra à ação de jogar a própria carta, enquanto ela estiver infectada, + 13% de chance de espalhar (§3, propagação secundária) — pior que Backdoor porque também contamina outras cartas, mas o dano imediato é só um debuff de status. |
| **LogicBomb** | condicional (só dispara em turno crítico/boss/HP baixo — `cartas-spec-logica.md` §4.1.1), mas quando dispara inverte o efeito nominal contra o próprio caster no pior momento possível. Mais grave que Worm por causa do timing adversarial. |
| **ZipBomb** (mais destrutivo) | dispara sempre, todo cast, sem condição — "entope memória" (efeito exato em `cartas-spec-logica.md` §4.1.3). O único dos 4 sem nenhum gate de disparo, por isso o mais temido. |

**Tabela de pesos por classe** (pesos relativos da escada numérica — 1/3/5/8/13 — convertidos em % dividindo pelo total da linha; cada classe é um sorteio independente, só roda depois que §3 já confirmou infecção):

| Classe | Backdoor | Worm | LogicBomb | ZipBomb | Total |
|---|---|---|---|---|---|
| Comum (original) — 1% risco | **13 (52,0%)** | 8 (32,0%) | 3 (12,0%) | 1 (4,0%) | 25 |
| Pirata especial (clone-falso) — 8% risco | 8 (33,3%) | 8 (33,3%) | 5 (20,8%) | 3 (12,5%) | 24 |
| Pirata comum — 21% risco | 3 (12,5%) | 5 (20,8%) | 8 (33,3%) | 8 (33,3%) | 24 |
| **Homebrew (EPROM)** — 55% risco | 1 (4,0%) | 3 (12,0%) | 8 (32,0%) | **13 (52,0%)** | 25 |

**Racional por classe:**

- **Comum (original):** quase-legítima (só 1% infecta pra começo de conversa). O pouco que vaza costuma ser resíduo de fábrica leve — sensor de telemetria mal removido (Backdoor domina, 52%) ou otimização preguiçosa (Worm) — quase nunca algo desenhado pra destruir (ZipBomb, 4%, é o piso da tabela inteira).
- **Pirata especial (clone-falso):** hardware de segunda mão bom o bastante pra enganar o scanner (mesmo racional de §1a/AMB-DADOS-01), mas já sem a blindagem da fábrica. Distribuição quase equilibrada (Backdoor/Worm ainda levemente à frente) — é o primeiro degrau puxando pro lado ruim, sem dominância ainda.
- **Pirata comum:** fundo de quintal, zero controle de qualidade. **Espelho exato** do clone-falso (mesmos 4 pesos, ordem invertida) — LogicBomb/ZipBomb já dominam 2/3 da rolagem.
- **Homebrew (EPROM):** ROM caseira magra, sem NENHUMA camada de proteção (mesmo racional de §7 do doc-fonte: "só o payload funcional puro"). **Espelho exato** da linha Comum — o vírus mais provável já nasce destrutivo: ZipBomb sozinho é 52% (o mesmo peso que Backdoor tem lá em cima), LogicBomb+ZipBomb somam 84%.

A simetria (Comum ↔ Homebrew espelhados; Pirata especial ↔ Pirata comum espelhados) não é coincidência de planilha — é a MESMA escada de "quanto mais suja a proveniência, pior o payload" de §3, agora aplicada a um segundo eixo. Nenhum peso novo fora da grade numérica (1, 3, 5, 8, 13) foi inventado.

---

## 4. Carta `urandom` (pirata × original) — backfire da PIRATA FECHADO PELO LÍDER (2026-07-18): 1/3 EXATO

**Crédito:** a carta `urandom` em si é **ideia do Gus Dragon** (playtester, filho do líder — já registrado no doc-fonte §13). **O balanceamento do backfire pirata em exatamente 1/3 (33,3%) também é decisão do Gus Dragon**, registrada aqui pelo mesmo motivo que o doc-fonte credita as ideias dele: é conteúdo do playtester, não do economy-designer.

**Ponderação por peso relativo** (converte pra probabilidade dividindo pelo total). Estrutura de 4 faixas (fraco/médio/forte/jackpot-especial) para a ORIGINAL; a PIRATA troca o jackpot por um bucket de **backfire** (efeito ruim/no próprio caster):

### Original (prêmio da RunaDex — ponderação generosa, inalterada)

| Faixa | Peso | Probabilidade |
|---|---|---|
| Fraco (Jab-tier) | 21 | 25,0% |
| Médio (Golpe+status) | 34 | 40,5% |
| Forte (Assinatura/Control) | 21 | 25,0% |
| **Jackpot (efeito de uma ESPECIAL)** | 8 | **9,5%** |

### Pirata (mercado negro — caótica, azarada) — REPONDERADA pro backfire = 1/3 exato

| Faixa | Peso | Probabilidade |
|---|---|---|
| Fraco | 7 | 46,7% |
| Médio | 2 | 13,3% |
| Forte | 1 | 6,7% |
| Jackpot (efeito de ESPECIAL) | **0** | **0% — nunca puxa uma especial de verdade** |
| **Backfire** (efeito ruim, aplicado no próprio caster) | 5 | **33,3% (= 1/3 exato, 5/15)** |

**Como cheguei em 7/2/1/0/5 (total 15):** o pedido do líder é backfire **exatamente** `1/3`, não um arredondamento (diferente do 50% da minha proposta original, ou de um 25% mais suave). Um total divisível por 3 com backfire = total/3 resolve isso de forma exata: escolhi **total = 15, backfire = 5** (`5/15 = 1/3` cravado), e distribuí os 10 pesos restantes entre fraco/médio/forte preservando a MESMA forma da proposta original (fraco dominante, forte raro) com números pequenos e limpos (7/2/1). Resultado: a pirata fica **menos brutal que a minha proposta original** (33,3% de backfire em vez de 50%) mas segue **claramente mais arriscada que a original de RunaDex** (que tem 0% de backfire) — o meio-termo exato que o líder pediu, não a opção B "suave ~25%" nem a A "brutal 50%" das minhas alternativas.

**Racional (mantido):** a pirata NUNCA acerta o jackpot de especial (reforça "a cópia não é o original" — canon §2.3, clone-falso não conta como a especial de verdade) e tem **1 em cada 3 vezes** um resultado ruim pro próprio jogador. A original inverte completamente: nunca tem bucket de backfire, e o jackpot vira realista (quase 1 em 10) — condizente com ser o troféu de completar a RunaDex inteira.

---

## 5. Adware Sterling: timing

**5 segundos** de propaganda intransponível, então o **X** aparece (pequeno, canto superior direito, quase invisível — já descrito no doc-fonte), clica, efeito da carta dispara. 5 é da mesma escada numérica e curto o bastante pra não roubar o tempo real do jogador (dev solo, respeito ao público a partir de 14 anos) mas longo o bastante pra ser genuinamente irritante — a piada É a irritação, sátira do adware real. **Refinamento opcional (não obrigatório agora):** depois da 3ª exposição na mesma sessão, o X já aparece desde o início (skip imediato) — reduz fadiga de repetição sem remover o incômodo na primeira vez. Fica registrado como ideia, não como escopo fechado.

---

## 6. Cura do Turing

**62% de sucesso / 38% de queima do chipset** (a carta vira sucata: fica na coleção, inutilizável, e vende no ferro-velho, menos a pirata, que ninguém compra (§7.2); AMB-T1, `cartas-spec-logica.md` §6). Escolhi reusar literalmente o split **φ (62%/38%)** que já é canon em `economia.md` §3.3.2 (planos de quitação 62/50/38%): não é número novo, é o MESMO padrão numérico do projeto reaproveitado num contexto novo (o binário sucesso/queima soma 100%, sem 3º resultado neutro: **é aposta real**, sem espaço pra "tentar de novo de graça", o que evita grind degenerado de retry infinito).

---

## 7. Preços (itens de energia + curva pirata×original)

### 7.1 Itens de energia (novos)

| Item | Preço | Racional |
|---|---|---|
| **Carregador solar** (recarga passiva) | **55 cr** | maior investimento, payback em ~4 recargas evitadas (55 ÷ ~12,8 cr médio, §1a) |
| **Powerbank c/ visor LED** | **34 cr** | conveniência+informação, sem economia direta de crédito |
| **Carregador rápido** | **21 cr** | só reduz o tempo de espera do autorrecarregamento |
| **Multímetro** | **13 cr** (ou grátis via missão do Volta, já canônico) | ferramenta de diagnóstico simples, preço-de-entrada baixo |

Escada 13/21/34/55, todos dentro da faixa "pequeno investimento" já usada em `deck-mao-sistema.md` §8c (comum 12-18cr) e em `economia.md` §2 (achado pequeno vendido por 13 a 34 cr): nenhum desses itens compete de preço com craft de tier 2/3 (~150-400cr).

Os quatro itens são bens comuns com análogo nos EUA, e entram na âncora de 1 crédito por dólar com a pesquisa de 26/12/2026 para a lista inteira (`economia.md` §1). Os valores não mudam com a âncora.

### 7.2 Pirata × original (preço direto) — desconto FECHADO PELO LÍDER (2026-07-18): ESCALA POR DIFICULDADE

**Decisão do líder (§8.4):** ao contrário da minha proposta original (50% flat em todo modo), o desconto **escala por dificuldade, na direção "mais difícil = MAIOR desconto"**, o oposto do que se faria "pra facilitar o modo fácil": aqui é o **modo difícil que fica mais tentador**, de propósito. **Exceção declarada (decisão do líder de 23/12/2026):** o desconto continua por modo, a única exceção à regra de que a dificuldade mexe num botão de dinheiro só, o teto de vitórias pagas (`economia.md` §2.2). **Regra (decisão do líder de 23/12/2026):** em qualquer modo, a carta pirata sai **em média mais cara** que a original, somado o custo do vírus; os números do vírus são acertados à mão para cumprir a regra, antes do código da economia. No modo de desconto maior, a pirata comum poupa uns 9 cr (15 menos 6, o valor de 2 tokens) e vem contaminada 21% das vezes (§3), então cada infecção tem de custar mais de ~43 cr (9 ÷ 0,21).

O mercado negro só aceita token-rádio, e o preço da comum pirata é em token (decisão do líder de 30/12/2026, a testar). A 3 cr por token e contra uma original de 15 cr na média, o desconto que sai dele é:

| Dificuldade | Desconto de partida (18/07/2026) | Comum original | **Comum pirata** | Desconto que sai do preço em token |
|---|---|---|---|---|
| Fácil | 30% | 12-18 cr (canon, não escala) | **3 tokens** (vale 9 cr) | cerca de 40% |
| Médio | 50% | 12-18 cr | **3 tokens** (vale 9 cr) | cerca de 40% |
| Difícil | 70% | 12-18 cr | **2 tokens** (vale 6 cr) | cerca de 60% |
| Hardcore | 70% (igual ao Difícil) | 12-18 cr | **2 tokens** (vale 6 cr) | cerca de 60% |

**Sem revenda:** ninguém compra carta pirata usada, nem loja, nem personagem, nem ferro-velho (decisões do líder de 30/12/2026). O motivo dentro do mundo, nas palavras dele: "Opcao 1: todos sabem que a qualidade é baixa e é escolha de quem não tem outra opção e não vale a pena pra loja. É como comprar roupa velha usada e com buracos de volta".

### 7.3 A curva ao longo do arco (Bastiat) — DOIS EIXOS agora, ambos sem sistema novo de preço dinâmico

Com a decisão do líder, o arco Bastiat passa a ter **dois eixos independentes**, nenhum deles exigindo um sistema de preço dinâmico caro de manter (dev solo, escopo barato):

1. **Eixo INTER-dificuldade (novo, fixo por modo, decisão do líder §8.4):** o desconto-base do modo escolhido no início da campanha (tabela do §7.2) — reflete "em qual dificuldade o jogador está jogando" e fica constante a campanha inteira naquele modo.
2. **Eixo INTRA-campanha (CAIU com a renda fixa, decisão do líder de 07/12/2026, `economia.md` §2.2):** a renda por luta deixou de crescer com a zona (era `8cr × mult(zona)`), então o desconto ABSOLUTO em crédito (ex.: ~9 cr no Difícil) não encolhe frente à renda sozinho. A tentação deixa de se dissolver de graça ao longo do arco e fica constante: o eixo INTER segura o ensino sozinho, sem regra nova (decisão do líder de 23/12/2026).

**Por que "mais difícil = desconto maior" reforça o Bastiat em vez de quebrá-lo (racional do líder, registrado):** no Difícil/Hardcore, três coisas acontecem ao MESMO TEMPO, todas apontando pra mesma lição:

- A renda é mais magra: o teto de vitórias pagas é menor (`economia.md` §2.2), e o jogador tem menos crédito sobrando.
- O desconto pirata é o MAIOR de todos os modos (cerca de 60%) — a tentação de comprar pirata é a mais forte justamente quando o jogador está mais apertado.
- O vírus da homebrew **morde igual em todo modo** (55% fixo, §3/§8.2) — **não afrouxa** pra compensar o aperto.

A combinação é deliberadamente dura: é precisamente no modo onde o jogador MAIS precisa economizar que a pirataria fica MAIS tentadora e o risco continua o MESMO, o que reforça o ensino Bastiat com mais força justamente pro público que já busca desafio (Difícil/Hardcore), sem punir o público casual do modo Fácil (desconto menor, cerca de 40%).

---

## 8. PONTOS-CHAVE: DECISÃO DO LÍDER, **FECHADOS EM 2026-07-18** (o 8.1 em 23/12/2026)

Os 4 pontos abaixo mudam a SENSAÇÃO do sistema inteiro, não só um número. Abaixo: a decisão FINAL do líder primeiro, depois a tabela de opções original (mantida como registro do raciocínio/contraste).

### 8.1 Quão punitiva é a gestão de bateria: **DECISÃO FINAL (23/12/2026): opção A, IGUAL EM TODOS OS MODOS**

A capacidade da bateria é a da opção A em todos os modos (decisão do líder de 23/12/2026); na economia de crédito, a dificuldade mexe no teto de vitórias pagas (`economia.md` §2.2). Números finais e sink recalculado: **ver §1a**.

| Opção (registro) | Descrição | Efeito | Decisão |
|---|---|---|---|
| **A (Tensa): ESCOLHIDA** | capacidades 8/21/55/144, drain = ChargeCost | ~33 trocas na campanha, ~420 cr de sink total com a recarga de base 8 (§1a) | todo modo |
| B (Relaxada) | dobrar (16/42/110/288) | bateria quase nunca é gargalo | não escolhida |
| C (Apertada) | metade (4/10/27/72) | trocas ~2× mais frequentes | não escolhida |

### 8.2 Quão perigoso é o vírus (contaminação da homebrew) — **DECISÃO FINAL: opção A, 55%, FIXO EM TODO MODO**

Diferente do desconto, o líder confirmou a opção A **sem escalar por dificuldade**: o vírus morde igual em todo modo (ver racional cruzado em §7.3: é o desconto+economia magra que fazem a MESMA mordida doer mais no Difícil, não o vírus ficando mais perigoso).

| Opção (registro) | Descrição | Efeito | Decisão |
|---|---|---|---|
| **A — Alta, 55% — ESCOLHIDA** | homebrew é genuinamente arriscada; ~1 em cada 2 cartas piratas caseiras vem contaminada | pirataria = escolha de risco real, não farol de conveniência disfarçado | fixo, todo modo |
| B — Moderada, ~35% | mais permissivo | não escolhida | — |
| C — Baixa, ~20% | esvazia a lição Bastiat | não escolhida | — |

### 8.3 O custo da `urandom` pirata (quão azarada) — **DECISÃO FINAL: backfire = 1/3 exato (33,3%), nenhuma das 3 opções listadas — decisão própria do Gus Dragon**

O líder (repassando a decisão do **Gus Dragon**, playtester) não escolheu A (50%) nem B (~25%) nem C (sem backfire) — pediu um valor **exato e específico, 1 em 3**, entre a minha opção A e B. Pesos recalculados exatos em **§4**: fraco 7 / médio 2 / forte 1 / jackpot 0 / backfire 5 (base 15).

| Opção (registro) | Descrição | Decisão |
|---|---|---|
| A — Brutal, 50% backfire | minha recomendação original | não escolhida (perto, mas não é) |
| B — Suave, ~25% backfire | mais jogável | não escolhida |
| C — Sem backfire dedicado | só zera jackpot | não escolhida |
| **Escolhida: 1/3 exato (33,3%)** | meio-termo exato pedido pelo Gus Dragon | **ver §4 pra reponderação completa** |

### 8.4 A relação pirata×original de preço (quão grande é o desconto) — **DECISÃO FINAL: ESCALA POR DIFICULDADE, mais difícil = MAIOR desconto**

O líder não escolheu A/B/C isolado — escolheu as 3 réguas como uma escada por dificuldade: Fácil=B(30%), Médio=A(50%, minha recomendação original), Difícil=C(70%), Hardcore=C(igual ao Difícil). Racional do líder, registrado: "como o vírus morde igual, a lição bate mais forte no hard" (ver desenvolvimento completo em **§7.3**).

| Opção (registro) | Descrição | Efeito | Onde caiu |
|---|---|---|---|
| A — 50% flat | era minha recomendação single-valor | mais barato de implementar | **virou o perfil Médio** |
| B — 30% (modesto) | pirata quase não compensa desde o início | **virou o perfil Fácil** |
| C — 70% (agressivo) | pirata MUITO tentadora | **virou o perfil Difícil e Hardcore** |

---

## 9. Passivas: gasto de standby e disparo das dez cartas (PROPOSTA `//PLAYTEST`, PENDENTE DE MEDIÇÃO, adicionada 2026-09-05)

Cobre o ponto aberto de `cartas-hardware-pirataria-energia.md` §5 ("Passiva tem dois gastos: standby e disparo") e o item `D41` do `TODO.md`: as cinco passivas puras (Ada, Haineck, Mises, Planck, Pythagoras) mais a face passiva das cinco Híbridas (Faraday, Maxwell, Newton, von Neumann, John Dee).

| Carta | Gasto de standby | Gasto de disparo |
|---|---|---|
| Ada | 1 | 5 |
| Haineck | 1 | 2 |
| Mises | 1 | 2 |
| Planck | 1 | 3 |
| Pythagoras | 1 | 8 |
| Maxwell | 1 | 2 |
| Newton | 1 | 3 |
| von Neumann | 1 | 5 |
| John Dee | 1 | 2 |
| Faraday | 1 | 3 |

**Racional declarado da proposta:** o gasto de standby é 1 para as dez, sem distinção entre elas; o gasto de disparo segue a escada 2, 3, 5, 8, escolhida pela frequência esperada com que cada carta dispara o próprio gatilho. Nenhum critério de frequência foi anexado carta a carta na proposta. Ver §12, achados 6, 7 e 8, para os furos que a revisão encontrou nesta régua.

## 10. Camada pirata de carta especial e super: craft e mercado negro (PROPOSTA, PENDENTE DE MEDIÇÃO, adicionada 2026-09-05)

Cobre `cartas-hardware-pirataria-energia.md` §15 (craft de cópia pirata de ESPECIAL/SUPER; os três graus de falha já estavam fechados pelo líder em 25/08/2026, ver §15.3 daquele documento) e o item `D42` do `TODO.md`.

| Eixo | Especial | Super |
|---|---|---|
| Grau de falha: funciona pior | 53,3% | 53,3% |
| Grau de falha: faz outra coisa | 33,3% | 33,3% |
| Grau de falha: só o nome, sem função | 13,3% | 13,3% |
| Cópia pronta por craft na bancada do mercado negro | 55 token-rádio + 1 componente raro | 144 token-rádio + 1 componente de chefe |
| Comprada pronta no mercado negro | 89 token-rádio | 233 token-rádio |
| Taxa de bancada do mercado negro, por uso | 5 token-rádio | 5 token-rádio |
| Reparo no mercado negro | 3 token-rádio | 3 token-rádio |

**De onde vem o token-rádio** (decisão do líder de 30/12/2026): da venda do achado no Mercado da Sucata Honesta, a 1 token para cada 3 créditos de valor, arredondado para baixo, da patrulha da FIR (3 tokens) e do prêmio de missão (13 tokens). As moedas não se trocam direto, a não ser com a Gargi, que vende 1 token por 5 cr e compra 1 token por 2 cr, até 13 tokens por dia (`economia.md` §2.4; decisões do líder de 30/12/2026, a testar). Quem deve ao Hospital só vende: não compra token dela com crédito até pagar (`economia.md` §3.3.2). A folha de orçamento confere se estes preços são alcançáveis (`economia.md` §2.3).

**Carta comum pirata:** 3 tokens no Fácil e no Médio, 2 no Difícil e no Hardcore, e ninguém a compra de volta (§7.2; decisões do líder de 30/12/2026, a testar).

**Moeda:** as cartas piratas, a taxa de bancada e o reparo do mercado negro são pagos em token-rádio, 1 token-rádio = 3 créditos (decisões do líder de 26/12/2026, 10:16 e 10:51). Os preços de crédito anteriores (craft 150 e 400 cr; compra pronta 233 e 610 cr) saem desta tabela.

**Tabela aprovada pelo líder em 26/12/2026 (12:29 e 13:29): provisória, a recalcular se preciso.** Os valores são degraus da sequência de Fibonacci. A medição contra combate (`D42`) segue como a fonte para recalcular, conforme a decisão de 05/09/2026.

## 11. Bateria caseira: capacidade, refino e riscos (PROPOSTA, PENDENTE DE MEDIÇÃO, adicionada 2026-09-05)

Cobre `cartas-hardware-pirataria-energia.md` §5, subseção "Bateria de baixa qualidade (craftada)" (mecanismo, herança de risco e a escada de três degraus por insumo já fechados pelo líder; a exigência dos dois insumos juntos e o mentor que ensina a filtrar fecharam em 05/09/2026), e o item `D43` do `TODO.md`.

- **Capacidade (igual em todos os modos, como a do §1a):** muito ruim 3; ruim ou aceitável, por sorteio, 5; boa 8.
- **Refino:** degrau do meio 13; degrau bom 21; taxa de sucesso do refino 89%.
- **Riscos herdados da bateria pirata comprada (subseção "Bateria pirata / genérica", já fechada):** perda de 21 pontos de saúde do personagem por recarga malsucedida; 13% de chance de estrago na bateria pirata comprada contra 8% na bateria caseira.
- **Matriz das nove combinações** dos três degraus por insumo (suco de limão x água, cada um em comum, refinado ou bom): a proposta preenche a matriz a partir dos três cantos que o próprio líder fixou (os dois insumos no degrau comum = muito ruim; um bom e o outro não = ruim ou aceitável por sorteio; os dois no degrau bom = boa).

**Nota sobre a matriz:** o líder fixou três resultados nomeados, um para cada um de três cantos das nove combinações; a proposta preencheu as seis restantes por extrapolação própria, não por decisão nova dele. Ver §12, achado 5: duas dessas seis ficaram sem regra que a proposta, de fato, tenha decidido.

## 12. Revisão adversarial de 2026-09-05: por que estes números não viram canon

A revisão que auditou §9-§11 encontrou nove defeitos, cada um registrado abaixo como propriedade da PROPOSTA, não como correção a aplicar agora (a correção espera medição, ver o aviso no topo deste documento). Nenhum destes achados revoga o que o líder já fechou (as três decisões estruturais da bateria caseira, os três graus de falha do §15.3, o mecanismo dos dois gastos da passiva): eles atacam só os NÚMEROS que o `economy-designer` anexou por cima desse canon já fechado.

1. **O multiplicador sozinho não gera os números publicados (§10).** Uma vez e meia o custo de craft dá 150 x 1,5 = 225 e 400 x 1,5 = 600, não 233 e 610; os dois valores publicados são os degraus da régua numérica logo acima do resultado da fórmula, como o §10 declara.

2. **O piso de comparação da bateria caseira não existe mais.** O valor usado, na proposta, como referência da capacidade do pior tipo comprado remonta à tabela de capacidade de bateria do §1a deste mesmo documento, indexada por CLASSE DE CARTA (Homebrew, Pirata comum, Pirata especial falso, Comum original, Especial). O líder separou os dois eixos em 02/09/2026 (`cartas-hardware-pirataria-energia.md:359`: "capacidade é propriedade da BATERIA, nunca da classe da carta"), e nenhuma tabela nova de capacidade por TIPO DE BATERIA foi fechada depois disso. A régua contra a qual a bateria caseira se compara está, portanto, vencida.

3. **O número de degradação por recarga colide com o sentido que ele já tem.** O valor 21, usado na proposta como perda de saúde do personagem por recarga malsucedida, é no canon já fechado o LIMIAR em que a bateria (não o personagem) é considerada morta (§1b deste documento e `cartas-hardware-pirataria-energia.md:407`, piso de descarte 21% SoH). O mesmo documento de energia registra, em decisão do líder de 05/09/2026, que "a degradação por uso não tem número próprio" (`cartas-hardware-pirataria-energia.md:99` e `:286`). A proposta atribuiu número a algo que o canon, no mesmo dia, decidiu não ter número ainda, e reaproveitou um valor com significado já ocupado.

4. **A equivalência entre os dois níveis de pirataria (especial e super) é inferência não confirmada.** A fonte (`cartas-hardware-pirataria-energia.md:862`) marca textualmente esta extensão como inferência por simetria, "sinalizado no relatório para confirmação", não como decisão fechada do líder. A proposta do §10 tratou os mesmos três graus de falha para os dois níveis como premissa firme, sem carregar a ressalva.

5. **Duas das nove combinações do craft da bateria caseira ficaram sem regra.** Os três cantos que o líder fixou (os dois insumos no degrau comum, um bom e o outro não, os dois no degrau bom) não cobrem os casos em que um insumo está no degrau comum e o outro no degrau do meio, nas duas ordens. A proposta do §11 apresenta a matriz como preenchida; o próprio doc-fonte já registrava isto como não decidido (`cartas-hardware-pirataria-energia.md:698-700`).

6. **A régua declarada da escada de disparo não fecha para duas cartas.** A proposta do §9 diz precificar só por frequência esperada do gatilho, mas duas cartas de frequência muito diferente entre si receberam o mesmo valor de disparo. A revisão não nomeou o par; registro aqui, como observação factual da própria tabela do §9, que quatro das dez cartas (Haineck, Mises, Maxwell, John Dee) dividem o mesmo valor (2), o conjunto onde a colisão apontada mais provavelmente mora.

7. **Uma carta foi precificada como se o gatilho fosse raro quando ele é escolha do jogador, sem sorteio nenhum, e portanto repetível à vontade por quem jogar focando nela.** A revisão não nomeou a carta; registro aqui, como observação factual e não como fato confirmado, que Pythagoras recebe o maior valor da escada (8), o perfil mais coerente com tratamento de gatilho raro, e por isso a candidata mais provável ao achado.

8. **Falta a unidade de cobrança do gasto de manter (standby).** A proposta do §9 não diz se o gasto de standby é cobrado por turno, por batalha, ou se corre também fora de combate. Sem essa unidade, o número 1 de standby não é verificável contra nenhuma capacidade de bateria (§1a, §11).

9. **Uma das dez cartas do §9 não tem face de combate sequer desenhada, e outra tem conceito mas nenhuma implementação; a proposta tratou as duas como equivalentes às demais oito.** Precificar gasto de disparo para uma face que ainda não existe em spec de combate (`cartas-technomagik.md` §2.3, `_EFEITOS-ESCOLHIDOS.md`) antecipa um número sobre um comportamento que o canon ainda não fechou.

> **Decisão do líder, 2026-09-05, verbatim:** *"sobre os valores de cartas, baterias etc, guarde e deixe pendente para quando tivermos batalhas no jogo para poder fazer medicoes."*

**O que isto fixa, sem inventar número novo:** as três propostas de §9-§11 ficam registradas como PONTO DE PARTIDA, não como canon. Quando existir combate jogável, a calibração parte da MEDIÇÃO contra o jogo real, usando estas propostas só como primeira hipótese de forma (a escada de valores, os três graus de falha, a estrutura da matriz de craft), nunca como número a copiar direto. Os nove achados acima não são bugs a corrigir agora: são a lista do que a próxima rodada de balanceamento, feita com dado medido, precisa resolver de fato, em vez de arbitrar de novo no papel.

---

## 13. SigKill: agravamento do modificador Stream (PROPOSTA, PENDENTE DE MEDIÇÃO)

Cobre `cartas-technomagik.md` §5.7 (o efeito `SigKill`, carta comum "Eco de Encerramento", atalho que mantém caído o zumbi do Pântano de Markov antes do teto de 2 reanimações) e o item `G28` do `TODO.md`.

| Eixo | Estado fechado hoje | Proposta (pendente de medição) |
|---|---|---|
| Custo base (`ChargeCost`) | 3, ancorado no teto da faixa COMUM (`cartas-technomagik.md` §2.2) | mantido em 3 |
| Modificador Stream (versão em área) | aceito nesta carta, sem exceção de elegibilidade (decisão do líder, `AskUserQuestion`) | incremento acima do `+2` padrão; total proposto de 6, um acima do custo da carta especial (5, `cartas-technomagik.md` §2.3) |

**Custo base mantido em 3 até a medição contra combate jogável:** com o teto de 2 reanimações (`02-selve-sombria.md` §11), o dano sozinho limpa o Pântano de Markov, e o `SigKill` é atalho opcional, a condição em que o custo foi ancorado em `cartas-technomagik.md` §5.7. O agravamento do Stream segue pendente de medição contra combate jogável.
---

## Ambiguidades registradas

- **AMB-01 (UX do upload homebrew):** proposto gate narrativo (1 beat, zero timer real) como default barato. Alternativa: barra de progresso em tempo real (~34 segundos, escada numérica canônica) na tela da bancada, mais "sentida" mas exige UI nova. Recomendo o gate narrativo; líder pode preferir o timer se quiser mais peso sensorial na cena de pirataria.
  - **RESOLVIDO (líder, 2026-07-28): BARRA DE PROGRESSO REAL, ~34s na tela da bancada.** O líder escolheu **contra** a recomendação do `economy-designer`, e o motivo é o que a própria proposta antecipou: **peso sensorial na cena de pirataria**. Esperar de verdade é parte da experiência de subir código pirata; um beat narrativo entregaria a informação sem entregar a espera. ⚠ **CONSEQUÊNCIA REGISTRADA:** isto **exige UI nova** (a barra na tela da bancada), que o gate narrativo não exigiria. Vira requisito da onda que implementar a bancada, não item invisível. O valor 34s é da mesma escada numérica, coerente com o que já está em uso no doc.
- **AMB-02 (drain de "recurso Y"):** interpretei como = ChargeCost da carta (reuso total do número já canônico). Alternativa não escolhida: um multiplicador extra fixo só pra cartas de Controle/DoT (achei redundante — o ChargeCost já capta isso, ChargeCost 2-3 já é o Control/DoT).
  - **RESOLVIDO (líder, 2026-07-28): drain = ChargeCost da carta.** Confirmada a leitura do `economy-designer`: reusa número que **já é canon**, sem introduzir parâmetro novo, e cartas de Controle/DoT já drenam mais porque já custam mais mana. Nenhum multiplicador extra entra no modelo.

---

**Rodada 2, 2026-07-18: os 4 pontos estruturais do §8 fechados pelo líder** (desconto pirata×original agora escala por dificuldade; vírus homebrew confirmado 55% fixo; `urandom` pirata reponderada pro backfire = 1/3 exato, decisão/crédito do Gus Dragon). Revisão anterior (rodada 1, mesma data): proposta inicial completa do `economy-designer`, preenchendo todos os `[calcular]` de `cartas-hardware-pirataria-energia.md`.

**Rodada 3, 2026-09-05: três propostas novas registradas (§9 gastos de standby/disparo das dez passivas, §10 craft e mercado negro da pirataria de ESPECIAL/SUPER, §11 bateria caseira), a revisão adversarial que auditou as três e achou nove defeitos (§12), e a decisão do líder de adiar todo o balanceamento numérico deste documento para depois de existir combate jogável para medir.** Os itens `D41`, `D42` e `D43` do `TODO.md` seguem bloqueados por essa decisão, apontando para cá. Nenhum número desta rodada, nem os das rodadas anteriores, vira canon nem é copiado para o jogo antes da medição. Próximo passo: nenhum, até existir combate jogável; quando existir, a calibração parte do dado medido, usando §1-§11 como hipótese de forma, nunca como valor pronto.

**Última revisão:** 2026-12-30: quem deve ao Hospital não compra token da Gargi com crédito (§10), pela decisão do líder de 30/12/2026. Revisão anterior: 2026-12-30, 11:50: ninguém compra carta pirata usada, com o motivo dentro do mundo (§6, §7.2, §10), pela decisão do líder de 30/12/2026. Revisão anterior: 2026-12-30, 11:00: a comum pirata a 3 e 2 tokens, sem revenda na loja, com o desconto e a conta do vírus refeitos (§7.2, §7.3), e a patrulha, a missão e o câmbio da Gargi (§10), pelas decisões do líder de 30/12/2026. Revisão anterior: 2026-12-30: de onde vem o token-rádio e o preço em token da comum pirata em aberto (§10), pela decisão do líder de 30/12/2026. Revisão anterior: 2026-12-26 (preços): §10 em token-rádio (cópia especial 55 e super 144; compra pronta 89 e 233; taxa de bancada 5; reparo 3), com 1 token-rádio = 3 créditos, pelas decisões do líder de 26/12/2026 (10:16, 10:51, 12:29 e 13:29); tabela provisória, a recalcular se preciso; §7.1 ancorado na pesquisa de 26/12/2026, sem mudança de valor. Revisão anterior: 2026-12-23: capacidade da bateria igual em todos os modos (§1a, §8.1, §11), recarga de base 8 cr (§1b, com o sink e o payback do §1a e do §7.1), carta especial a 5 de carga (§1a), a carta pirata em média mais cara que a original em qualquer modo e o desconto por modo como exceção declarada ao botão único da dificuldade (§7.2), pelas decisões do líder de 23/12/2026; derivação dos preços de mercado negro (§10, §12, achado 1); a nota do topo cobre também o §13; ponteiros do §12 realinhados; explicações da escada de contaminação, do payback e da vida da bateria corrigidas, sem mudar valor.
