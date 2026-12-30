# Cartas, Poções e Itens do TechnoMagik (GusWorld)

**Status:** PROPOSTA (decisões do criador 2026-07-12, aguarda revisão). Consolida decisões fechadas do criador supremo sobre a taxonomia de cartas, poções e itens do sistema TechnoMagik. Documento de design, não de implementação: specs de engine (records, services) ficam para os agentes de implementação depois da revisão.

**Atualização 2026-07-12 (rodada 2):** fecha os 5 gadgets, a contagem de slots (deck/Codex, implantes do triângulo, companions, gadget, injetor, especial, ampolas em combate) e a dupla Força/peso (atributo de logística + tabela de pesos por item). Os números finos de preço em crédito e as magnitudes exatas dos 2 status novos seguem diferidos, agora apontados explicitamente para as ondas que os fecham (ver §9).

**Cross-ref (leia antes, este doc não duplica):**

- [`combat.md`](combat.md) §6 (5 famílias e roda de fraqueza), §7-8 (modelo de carta e modificadores), §9 (status framework), §10 (pipeline de 3 slots e combos), §11 (fórmula de dano). Este doc referencia esses números, não os redefine.
- [`../technomagik.md`](../technomagik.md): o guarda-chuva "TechnoMagik" (grafia canônica confirmada pelo líder em 25/08/2026, fechando o item `TECHMAGIC-CANON` para prosa/lore; o corpo daquele doc, renomeado de `techmagic.md`, foi reconciliado nesta data), a metafísica de 3 camadas, e o Tavus-Eco.
- [`economia.md`](economia.md) §4-5 (Bio-Ampola e Life Ampola já canônicas), §7 (sistema de craft F3-Alpha), §7.9 (pedágio de bancada de terceiro e rede grátis do Tusk).
- [`../pillars.md`](../pillars.md) Pillar 2 (magia é sistema formal computável) e Pillar 3 (triângulo de hardware Óculos/Matriz/Tavus-Drive).
- [`../narrative/lingua/02-lexico-semente.md`](../../narrative/lingua/02-lexico-semente.md): as 13 raízes Sylvarin usadas no naming (§8 abaixo).
- [`../roster-analogos/_IDS-CARTAS.md`](../roster-analogos/_IDS-CARTAS.md): os 21 IDs de domínio (`DOM-NN-R_vM.m`) dos 20 mestres + Tusk, base do naming ESPECIAL/SUPER.
- [`../gdd.md`](../gdd.md) §9, parágrafo final (carta não se fabrica, só se copia: decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 42).
- [`cartas-hardware-pirataria-energia.md`](cartas-hardware-pirataria-energia.md): a **camada física/hardware** da carta (ROM/EPROM, memória em **Runa** = r/R, conector **RSB**, bateria CR2032), o sistema de **pirataria / vírus / mercado negro / adware**, a **RunaDex** (índice estilo Pokédex) e o **arco econômico Bastiat** (brainstorm líder 2026-07-18). O anti-pillar acima é **preservado**: o homebrew COPIA um conjuro existente (pirataria = duplicação), nunca cria carta nova numa bancada. **PRINCÍPIO CANÔNICO (líder, 2026-08-08, §3 daquele doc): todo `EffectKind`/mecanismo de USO de carta futuro precisa responder à originalidade da carta (original × pirata × homebrew) E à degradação da bateria (SoH) — as duas variáveis juntas, nunca uma sozinha nem hardcoded para um efeito só.**

---

## 1. Mapa-mestre: magia é tecnologia, cada peça tem sua tech

TechnoMagik é o guarda-chuva que cobre várias tecnologias distintas, não uma coisa só. Cada peça do sistema de cartas/itens/poções mapeia para uma tecnologia diegética própria:

| Peça | Tecnologia diegética | Onde roda |
|---|---|---|
| **Conjuro / carta** | script compilado, na linguagem C-Arcane | Tavus-Drive (o executor de cartões, Pillar 3) |
| **Poção** | nanobots, nanomedicina | corpo do alvo (Injetor administra, §3) |
| **Item** | hardware | triângulo Óculos / Matriz / Tavus-Drive + gadgets (§7) |

Isso reforça Pillar 2 (nada de "magia misteriosa"): cada categoria de recurso do jogador tem uma explicação técnica coerente e distinta das outras duas.

---

## 2. Taxonomia de cartas: 3 tiers

Três tiers de carta, com identidade mecânica e narrativa distinta. Nenhum tier se sobrepõe a outro.

### 2.1 Visão geral

| Tier | O que é | Como se obtém | Onde vive |
|---|---|---|---|
| **COMUM** | conjuro compilado de 3 Tokens (5 famílias + roda de fraqueza, combat.md §6; modelo carta-base + modificador, combat.md §7) | **loja/loot(garantido+aleatório)/achado**, nunca fabricada numa estação (§2.2; a curadoria narrativa fica com as ESPECIAIS) | bolsa + mão-loadout (tamanho por personagem, `deck-mao-sistema.md` §3 e §8c), ao lado do espaço de especial do Gus |
| **ESPECIAL** | conjuro-assinatura lendário dos 20 mestres, pré-compilado e único (1 cópia no jogo inteiro) | entregue pelo Tavus-Eco do mestre, ao fim da missão dele, com o rádio do padre Landell sintonizado no artefato | o espaço único de especial do Gus, ao lado das cinco comuns; aceita ativa, passiva ou híbrida, uma por luta (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 41) |
| **SUPER** | "A Carta Perdida de Tusk", efeito Consórcio (passiva que potencia as 20 ESPECIAIS + ativa suprema) | **carta original, nunca forjada** (decisão do líder, 25/08/2026); as 20 ESPECIAIS já coletadas são pré-requisito de ACESSO à missão-capstone, não material de um ritual de criação — ver §2.4 | slot dedicado, fora das cinco comuns e do espaço de especial (§2.4; decisão do líder de 23/12/2026) |

### 2.2 COMUM

- **Composição:** 3 Tokens compilados. Cada Token é uma das 5 famílias elementais (Elétrico / Bioquímico / Sônico / Cinético / Criptográfico, combat.md §6) combinada com o modelo carta-base + modificador (combat.md §7-8: Object / Stream / Null).
- **"Compilar" = anexar o modificador no cast.** A compilação acontece em runtime, no momento de jogar a carta (combat.md §7: "modificadores são anexados em runtime, não pré-bakeados na carta"). Essa compilação-no-cast é a única montagem **da COMUM**: não existe uma segunda etapa de montagem da COMUM fora disso. **Existe um SEGUNDO craft, de outra natureza** — a forja de CÓPIAS PIRATAS de ESPECIAL e SUPER na bancada do mercado negro, sempre inferior ao original, nunca a própria original. Ver `cartas-hardware-pirataria-energia.md` §15 e §2.4 abaixo. Isso segue a decisão do líder de 07/12/2026 (carta não se fabrica, só se copia; `docs/decisoes-do-lider.md`, linha 42) no que toca às ORIGINAIS: o jogador nunca monta a ESPECIAL ou a SUPER original numa bancada; ele obtém a original pronta, por progresso narrativo, e ao jogá-la em combate (quando aplicável) o Tavus-Drive resolve a compilação do modificador. O que ele pode montar na bancada é sempre uma imitação inferior, nunca o original.
- **Obtenção (decisão de pillar do líder de 16/07/2026 e decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 42; ver pillars.md + `deck-mao-sistema.md` §6.1):** as COMUNS são um **pool bounded que o jogador MONTA e ADQUIRE** por três canais: **loja** (compra/venda), **loot de missão/luta** (garantido E aleatório) e **achados na exploração** (visível + grama-surpresa com pity). **Carta não se fabrica, só se copia:** nenhuma estação do grupo transforma material em carta (as estações fazem só poções, cartuchos, calibrações e implantes, `economia.md` §7), e a cópia caseira ou pirata fica na bancada do mercado negro, com os riscos dela (`cartas-hardware-pirataria-energia.md` §15). A distinção comum×especial é o eixo: a curadoria narrativa fica com as ESPECIAIS (§2.3). A coleção é um colecionável ENXUTO bounded (não TCG infinito), com a capacidade da bolsa em `deck-mao-sistema.md` §8c. _(As ESPECIAIS/SUPER mantêm o canon original: únicas, só progresso narrativo, nunca comércio/craft/drop — ver §2.3/§2.4.)_
- **Naming:** `cardExec-[efeito em Sylvarin]` (ver §8).
- **Baseline numérica (framework fechado pelo criador 2026-07-12, via economy-designer; ancorada em Trash 55 HP / Def 8, Atk médio de companion ~10, fórmula combat.md §11, TTK-alvo trash 3-5 turnos):**

  | Arquétipo | ChargeCost | Power / Magnitude | Nota |
  |---|---|---|---|
  | Dano single-target barato | 1 | Power **3** | a força multiplica o Atk de quem joga (`combat.md` §11) |
  | Dano single-target médio | 2 | Power **5** | o meio da escada |
  | Dano single-target forte | 3 | Power **8** | rende perto de três cartas de custo 1 (8/3; decisão do líder de 23/12/2026) |
  | DoT (Bioquímico, achatado) | 2 | Magnitude **5**/tick × 3 = 15 total | pago em paciência; o tick é fixo, sem Atk, e a comparação com o médio sai da medição |
  | Control (Stun/Disrupt/Break/Knockback) | 2-3 | Stun=pula turno; Disrupt=-30/50% Power; Break/Corrode=-3 Def | 0 dano direto, trade tático |
  | Buff/Utilitário (Shield/Regen/Haste) | 1-2 | Shield=Def do lançador; Regen=**3**/turno; Haste=+1 SPD | reusa mecanismo existente |

  A escala da multiplicação é 5 (a testar; decisão do líder de 30/12/2026; `combat.md` §11): contra a Def 8, o Gus (Atk 8) tira 4, 7 e 12 com as três forças. Quantos golpes de carta derrubam um trash sai da medição. Os Powers 3/5/8 caem na mesma escada numérica velada do HP 34/55/89/144. Modificadores continuam somando por cima (Object +1 / Stream +2 / Null +1, combat.md §8). **FRAMEWORK:** as 3 faixas de ChargeCost + a derivação de Power a partir do HP-Trash. **AJUSTE FINO (playtest N=3):** os valores 3/5/8 podem mexer ±1-2; a proporção entre tiers é o que se mantém.

### 2.3 ESPECIAL (as 20 cartas dos mestres)

- **O que é:** o conjuro-assinatura de cada um dos 20 mestres do roster de análogos (Faraday, Tesla, Euler, Gödel, Zweistein, Turing, von Neumann, Mises etc., ver `_IDS-CARTAS.md`). Cada uma é **única**: existe exatamente 1 cópia no jogo inteiro (decisão do líder de 26/12/2026, 14:06; sai o "lendária").
- **Pré-compilada, travada:** ao contrário da COMUM, a ESPECIAL **não recebe modificador**. Ela já vem pronta, sem Object/Stream/Null anexável. Isso a diferencia mecanicamente da COMUM além da raridade narrativa: é uma peça fixa, não um sistema aberto a runtime.
- **Ocupa o espaço de especial:** consome o espaço único de especial do Gus, ao lado das cinco comuns da mão-loadout (gdd.md §6.2; `deck-mao-sistema.md` §4 e §8c). O espaço aceita uma especial por luta, ativa, passiva ou híbrida (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 41). Não é bônus fora da mão; o jogador escolhe qual especial vale o espaço, e o playtest mede se alguém equipa passiva. **EXCETO as sub-categoria FORA-DE-COMBATE (§2.3, Euler/Menger/Turing), que NÃO ocupam slot de deck de combate.** (Faraday saiu desta lista em 2026-07-15 — virou Híbrida, ver nota abaixo.)
- **Custo de Mana premium (arcabouço fechado pelo criador 2026-07-12, via economy-designer):** **`ChargeCost` fixo 5** (decisão do líder de 23/12/2026: fica na régua numérica). Racional: `chargeDrawMax = 2 + turnoIndex`, então 5 destrava por volta da **rodada 3**, cabendo no fim de uma luta comum, e gasta todo o pool do turno (tensão real: jogar a especial = não sobra mana), sem virar troféu que nunca dispara. ⚠️ **Este racional foi calibrado sobre um teto de vazão fixo; com a decisão do líder de 02/09/2026, o teto passa a depender do CCA efetivo da bateria em uso, e a rodada em que a especial destrava também passa a depender dela: RECALIBRAÇÃO PENDENTE do economy-designer** (`cartas-hardware-pirataria-energia.md` §5). Anti-abuso já coberto por 3 travas independentes: 1×/batalha + sem modificador + mana sem carry-over (impossível bankar pra abrir com ela no turno 1). ⚠️ **Volta é exceção deliberada à trava 1×/batalha (decisão do líder, 31/08/2026):** a carta é 1×/**bateria**, não 1×/batalha: repetível na mesma batalha enquanto houver bateria disponível. Detalhe em `docs/design/mecanicas/cartas/volta.md`. Volta também é exceção no custo (decisão do líder de 11/10/2026): piso de ativação 6 e consumo da carga inteira, não os 5 fixos. Trunfos-fora-da-roda (Gödel etc.) NÃO recebem taxa de mana extra por padrão; só reavaliar (+1) se o playtest mostrar que a versão fora-da-roda supera sistematicamente a de-dentro contra Fraco.
- **Quatro sub-categorias (economy-designer + criador 2026-07-12; 4ª adicionada 2026-07-14 por PS-Y1):** ao statear as 20, elas se dividem, e o custo depende disso:
  - **ATIVA (paga o mana premium 5, 1×/batalha):** as que o jogador JOGA num turno (burst, invocação, control forte). Ocupam o espaço único de especial.
  - **PASSIVA (dois gastos de mana/bateria, equip-only):** sempre ligadas enquanto ocupam o espaço único de especial; nunca têm custo zero, carregam um gasto MENOR e contínuo para ficar ativas em standby, e um gasto MAIOR no momento em que o efeito é exercido (decisão do líder, 02/09/2026; números pendentes do `economy-designer`, ver `cartas-hardware-pirataria-energia.md` §5, "Passiva tem dois gastos: standby e disparo"). Além dos dois gastos, o "custo" delas também inclui o espaço de especial ocupado, que deixa de fora qualquer outra especial naquela luta. NÃO competem com o "1×/batalha". Fiel ao fenômeno real (a Gaiola de Faraday é proteção estrutural, não uma ação disparada). Ex.: Ada, Pythagoras, Haineck, Mises, Bastiat, Planck (lista atualizada 2026-07-14, achado PS-G3, e alinhada à decisão do líder de 03/09/2026, que põe o Turing entre as fora de combate; ver `_EFEITOS-ESCOLHIDOS.md` pra a classificação final das 20). **Gödel saiu desta lista em 2026-07-15** — virou ATIVA (ChargeCost 0, mas castável, não equip-only), ver nota abaixo.
  - **FORA-DE-COMBATE (utilitário de exploração/economia, NÃO ocupam slot de deck de combate):** guardadas à parte, agem no overworld/dungeon. **Euler** (revela o grafo/mapa da sala), **Menger** (revela valor real de loot + converte item em Crédito, 1×/encontro), **Turing** (revela cifras e destrava cadeados tipo cifra; mana 0, decisão do líder de 03/09/2026). Uma categoria leve, sem penalizar o deck de batalha. (**Faraday** tinha a face anti-PEM aqui até 2026-07-14; essa face segue existindo — habilita save onde há PEM, cross-ref `project_save_dungeon_pem_faraday` + FARADAY-DUNGEON-ITENS, ainda sem programa/wiring — mas a carta em si migrou pra Híbrida, ver linha abaixo.)
  - **HÍBRIDA (decisão do criador 2026-07-14, achado PS-Y1):** cartas com um efeito PASSIVO sempre-ligado + um efeito ATIVO no MESMO card. Ocupam o **espaço único de especial**, como as ativas e as passivas. O **passivo fica sempre ligado** enquanto equipada (NÃO sofre o limite de 1×/batalha); a **ativa** paga o mana premium 5 e obedece o **1×/batalha** normal. Modela as cartas de efeito duplo: **Maxwell, Newton, von Neumann, John Dee** (ver `_EFEITOS-ESCOLHIDOS.md`). No `Card` record isso é um flag/composição (passivo + ativo coexistem), não uma carta a mais. **A face passiva também carrega os dois gastos de mana/bateria, standby contínuo e disparo, como toda passiva (decisão do líder, 03/09/2026, `cartas-hardware-pirataria-energia.md` §5); números pendentes do `economy-designer`.**
    - **Faraday (ADR-016 Balde B, decisão do líder 2026-07-15, F-3) entrou nesta categoria com uma assimetria a registrar:** ao contrário das 4 acima (passivo DE COMBATE sempre-ligado + ativo), a Faraday tem só a face ATIVA implementada em combate (`OnCast` → BlindagemEM, §5.5); a face "sempre-ligada" dela é a fora-de-combate ORIGINAL (anti-PEM, overworld/dungeon), que não é um passivo de combate no sentido do `TriggerHook::Always` das outras 4 — é um contexto totalmente diferente (exploração, não turno). `CardCategory::Hibrida` aqui sinaliza "carta com duas faces mecânicas" de forma mais ampla que a definição original (dupla-face-EM-COMBATE); não é um erro de categorização, é a categoria se provando reusável pra um caso vizinho.
  - **Gödel (ADR-016 Balde B, decisão do líder 2026-07-15, PR3, G-1) saiu de PASSIVA e virou ATIVA:** o trunfo "Sentença Indecidível" deixou de ser só a flag fixa `IgnoresWeaknessWheel` (§2.3 abaixo) e ganhou um segundo componente castável: mana **0** (não paga o premium 5 das outras Ativas), `OnCast` concede um status novo (`NullProof`, §9) ao PORTADOR (a própria Gödel ou um aliado). 1×/batalha, mesmo gate das Ativas. A flag original continua intacta (item 11 genérico, ver §9); o status é o trunfo NOVO, guardado até o próximo hit relevante. **Alcance sobre status (decisão do líder de 22/12/2026, desenho de motor do CTO da mesma data):** o `NullProof` também fura o portão de aplicação de status (`combat.md` §9). Se o alvo bloqueia a aplicação (`BlindagemEM`, §5.5, ou imunidade de status do catálogo do inimigo) e o aplicador porta o `NullProof`, o status entra e a carga é consumida. Uma carga vale para UM alvo e cobre dano e status no mesmo golpe, com o consumo no fim da resolução daquele alvo; no Stream do "Eco de Encerramento" (§5.7), a carga fura só o primeiro alvo da ordem de resolução em que um dos dois portões bloqueia, e os alvos anteriores, que não bloqueiam nada, não a gastam; contra alvo que não bloqueia nada (Neutro ou Fraco no dano, sem bloqueio de status), a carga não se gasta (regra G-2 de 15/07/2026, que vale nos dois portões). Pela mesma regra, o Gödel fura, uma vez por batalha, a imunidade total a status do Fibortorrinco-Zeckendorf (`docs/narrative/diary/entries-fichas-bestiary.md` §5.5). A flag `IgnoresWeaknessWheel` vale só no dano.
- **Uso limitado por batalha:** 1× por batalha (vale pras ATIVAS). Reusa o mesmo flag mecânico da Análise Preditiva (combat.md §2.1: "não se acumula, não recarrega durante a batalha").
- **Relação com a roda de fraqueza (combat.md §6):**
  - **Regra geral:** a base da carta ESPECIAL fica DENTRO da roda de fraqueza (tem família, tem contra). O jogador ainda pode explorar fraqueza/resistência normalmente contra ela e com ela.
  - **Família das não-elementais (decisão do criador 2026-07-14, achado PS-R1):** só cinco cartas mapeiam limpo em Elétrico (Faraday, Maxwell, Tesla, Volta e Euler), e o Zweistein fica em Cinético (§9, DelayAction); as 14 restantes (matemáticos/computação/economistas/ocultistas) recebem a família **`Universal`** (valor novo do enum `CardFamily`, combat.md §17): FORA da roda de fraqueza, `multFraqueza` sempre 1.0, sem Fraco/Resistente/Imune. Resolve o campo obrigatório `Card.Family` que antes não tinha valor pra elas.
  - **Exceção (trunfo fora da roda):** cartas cuja assinatura NARRATIVA já quebra a regra do sistema (ex.: Gödel, cuja "Sentença Indecidível" ignora imunidade por design temático, um teorema de incompletude não se deixa resolver por classificação de família) ficam marcadas como **trunfo fora da roda**: não seguem `multFraqueza`, resolvem por regra própria. Esse comportamento vive como uma **flag no Card record** (ex.: `IgnoresWeaknessWheel: bool`), não como exceção hardcoded no resolvedor da roda. No Gödel, o status `NullProof` que a carta concede também fura o portão de aplicação de status, pela regra de consumo do item do Gödel acima (decisão do líder de 22/12/2026); a flag `IgnoresWeaknessWheel` vale só no dano.
- **Entrega:** o Tavus-Eco do mestre (ver `technomagik.md`, canon 2026-07-12) entrega a carta ao fim da missão, em pessoa (projeção compilada), condicionado ao rádio do padre Landell já sintonizado no artefato (sem ele, o eco não roda). Nunca é loot de baú, nunca é compra.
- **Naming:** `cardExec-[figura]`, nome real do mestre, NÃO traduzido (ex.: `cardExec-Tesla`, `cardExec-Einstein`, `cardExec-Gödel`).

### 2.4 SUPER (Tusk)

- **O que é:** "A Carta Perdida de Tusk" (`CAP-01-L`, `_IDS-CARTAS.md`), a carta-capstone do Codex. Efeito Consórcio: **passiva** que potencia as 20 cartas ESPECIAIS já obtidas, mais uma **ativa suprema** própria.
- **Carta ORIGINAL, nunca forjada (correção 25/08/2026, decisão do líder):** a SUPER não é criada nem montada por ninguém, nem pela party, nem por Tusk **na bancada**. Ela é a peça original, escrita em **asmódico puro**, num **compilador próprio que se perdeu ao longo do tempo**. Nenhuma bancada a gera: a party não a fabrica combinando as 20 ESPECIAIS como componente de um ritual de criação. **As 20 ESPECIAIS coletadas continuam sendo pré-requisito duro**, mas como condição de **acesso** à missão-capstone, não como matéria-prima que vira a carta.
- **Autoria (fechada 25/08/2026, rodada 3, decisão do líder):** foi o próprio **Helion Tusk quem escreveu a carta**, em asmódico puro, e quem escreveu o **compilador** dela, em asmódico e C-Arcane. O compilador não se "perdeu" por acidente: **Tusk mesmo o apagou**, ato deliberado, ao medir o perigo que ele seria pro GusWorld se caísse nas mãos de **Patch-Zero** ou de **Sterling Locke**. Isso fecha o "compilador próprio que se perdeu ao longo do tempo" do bullet acima como ato do próprio autor, não como perda por desgaste. **Não muda nada do resto**: lugar e caminho da carta escondida seguem abertos (bullet seguinte; o mecanismo de entrega foi fechado depois, mesmo bullet), e Tusk **não é longevo**: a menção do líder à poção de Brunus Vetorial nesta mesma rodada foi tema ("ética acima da fama"), não mecanismo biológico compartilhado; a regra de que Brunus foi a única cobaia do próprio experimento continua intacta. Detalhe completo em `docs/design/roster-analogos/21-helion-tusk.md` §"O clímax"; tema registrado em `docs/narrative/arco-principal.md` §"Theme central".
- **Foi Tusk quem a escondeu, e não é na Forja do Vértice (princípio fechado 25/08/2026, rodada 2, decisão do líder):** perguntado entre "na Forja do Vértice", "escondida pelo próprio Tusk em outro lugar" e "o líder diz onde", a resposta foi a segunda opção, verbatim: "opcao dois, mas ainda precisamos pensar onde, como chega etc". Isso fecha que o esconderijo é ato deliberado do próprio Tusk, e que a Forja do Vértice está descartada como local. **O lugar exato e o caminho até lá continuam em aberto por decisão explícita do líder.** Nenhum agente deve preencher lugar ou caminho por conta própria. Detalhe completo do princípio e do que segue aberto em `roster-analogos/21-helion-tusk.md`, seção "O clímax: a chegada até a Carta 21".
- **O mecanismo pelo qual a party recebe a carta foi fechado em 03/09/2026, decisão do líder por `AskUserQuestion`:** manter o canon já escrito, as vinte peças especiais são a chave, a carta está inteira. As vinte peças que dão acesso à missão-capstone são a CHAVE que abre o caminho até a SUPER, nunca matéria-prima que a compõe. A carta é original, inteira, escrita de próprio punho por Helion Tusk num compilador que ele mesmo apagou; ninguém jamais a teve em punho tempo bastante para examiná-la, a mesma razão que trava a engenharia reversa dela (bullet "Cópias piratas", abaixo). Mecanismo completo, com a cena do encaixe das vinte peças na bancada emprestada de Helion Tusk, em `docs/narrative/deep/characters/mestre-cap-21-helion-tusk.md` §6 (não repetido aqui, GW-30/GW-37 do projeto) e em `cartas-hardware-pirataria-energia.md` §15.6.
- **Cópias piratas existem, e são sempre inferiores (decisão do líder, 25/08/2026):** quem tenta copiar a SUPER produz sempre algo pior que o original — qualidade inferior, efeitos trocados, ou só o nome sem função nenhuma. Engenharia reversa da SUPER é impossível: a carta original nunca esteve disponível para exame, então não há mecanismo a entender e imitar. As melhores cópias piratas não passam de **20% de fidelidade**. Tratamento completo em `cartas-hardware-pirataria-energia.md` §15.
- **Slot dedicado, fora das cinco comuns e do espaço de especial (decisão do líder de 23/12/2026):** não compete pela mão-loadout. Existe numa posição própria, exclusiva, separada da pipeline normal de montagem de deck.
- **Naming:** herda o nome in-world já canônico, "A Carta Perdida de Tusk"; não segue o padrão `cardExec-` (é a única exceção; ver §8, nota).

### 2.5 Nota de reconciliação (raridade visual de frame vs tier de taxonomia)

O `card-frame-spec.md` e `_IDS-CARTAS.md` já usam um marcador de raridade visual no rodapé do frame (comum / rara / lendária), explicitamente **provisório** (pendente do item `CARTAS-BALANCEAMENTO`). Esse marcador é um **eixo independente** do tier COMUM/ESPECIAL/SUPER definido aqui: por exemplo, algumas das 20 cartas ESPECIAIS estão hoje marcadas `C` (comum) no frame provisório (Faraday, Volta, Ada Lovelace, Turing), mas são ESPECIAL nesta taxonomia (únicas, pré-compiladas, entregues por Tavus-Eco). A sincronização entre os dois eixos (o frame deveria refletir o tier real: COMUM→comum, ESPECIAL→rara/lendária, SUPER→lendária/prismático) é trabalho do item `CARTAS-BALANCEAMENTO` (INBOX), não decidido aqui.

---

## 3. Poções (nanobots): Injetor + Ampolas

### 3.1 Diegese

Poção = **nanobots**, nanomedicina. Um enxame programável entra no corpo (ou sistema) do alvo e executa uma rotina específica: religar um processo travado, recarregar um buffer de energia, neutralizar uma subrotina hostil, ou fazer overclock temporário. Anti-body-horror deliberado (tom segue o pilar de temas dark calibrados, `docs/design/pillars.md`, Pilar 4, "Temas dark calibrados"): a forma visual e narrativa do enxame é benigna e limpa (ampola, brilho, dissolução suave), nunca inseto/víscera/invasão explícita.

### 3.2 Injetor (equipamento permanente, obrigatório)

- **O que é:** o hardware que administra as Ampolas. Sem Injetor equipado, Ampolas não podem ser usadas.
- **Permanente:** achado ou comprado; uma vez obtido, fica no stash.
- **Zero durability:** consistente com a regra dura de `economia.md` §7.5 ("hardware nunca quebra por uso normal"). O Injetor nunca desgasta, nunca precisa reparo por uso.
- **Como se perde:** só por dívida (economia.md §3.3.2, cura completa a crédito com plano de quitação), roubo (evento narrativo pontual) ou venda voluntária. Nunca por desgaste, nunca por falha aleatória.

### 3.3 Ampolas (consumíveis)

Nome canônico em pt-br: **"Ampola de X"**. Consumidas ao usar (diferente do Injetor, que é permanente). É o único tipo de consumível do jogo que efetivamente se gasta (reforça a regra dura de zero durability em equipamento: só a Ampola gasta).

| Ampola | Efeito mecânico | Diegese (por que funciona) |
|---|---|---|
| **Ampola de Religação** | cura (HP) | os nanobots RELIGAM o processo travado. HP é lido como integridade do sistema vivo, não ferida física: coerente com o framing "vencer = colapso de pilha, corpo intacto" já usado no combate (combat-flavor.md, BUILD FAILED / BUILD SUCCEEDED) |
| **Ampola de Recarga** | mana | os nanobots recarregam o buffer de energia do Tavus-Drive |
| **Ampola de Antídoto** | remove status hostil (dispel) | os nanobots matam a subrotina hostil, ou seja, o status em si (equivalente mecânico ao já-canônico P2 "Ampola de Antídoto", economia.md §7.2, que hoje dispela Poison/Corrode; este doc generaliza a diegese pra "qualquer subrotina hostil", cabendo os novos status do §5) |
| **Ampola de Overclock** | buff | os nanobots forçam o sistema a rodar acima do normal por um tempo limitado |

**Cross-ref economia.md:** a Bio-Ampola (§4) e a Life Ampola (§5) já canônicas em `economia.md` se encaixam nesta família como casos específicos de Ampola de Religação (a Bio-Ampola cura HP em campo; a Life Ampola reativa companion incapacitado, que é a forma mais forte de "religar o processo"). Este doc não redefine os números de `economia.md` §4-5, só situa a diegese das 4 famílias de Ampola dentro do TechnoMagik.

---

## 4. Inventário híbrido: Mochila × Força da party

Dois eixos distintos, propositalmente separados:

- **Mochila (espaços):** número de espaços de loot/consumível que a party consegue carregar. **Comprável**: Mochila maior = mais espaços.
- **Força da party (peso):** quanto peso total a party aguenta carregar, derivado do atributo Força somado/combinado da party ativa. O Bento "Requiem" (tanque) carrega mais; o Gus (frágil, Pillar 4) carrega pouco sozinho.

| Regra | Detalhe |
|---|---|
| Equipamento | fica em **slots próprios**, não conta peso nem espaço de Mochila |
| Cartas | **sem peso, sem espaço de Mochila** (são dados, não objetos físicos, coerente com Pillar 2: um conjuro compilado não é um item de inventário) |
| Loot bruto / consumível | é o ÚNICO tipo de item que pesa e ocupa espaço de Mochila |

Isso cria uma decisão tática dupla e não-redundante: **espaço** (quanto cabe, resolve comprando Mochila maior) é diferente de **peso** (quanto a party consegue levar, resolve com a composição da party em campo; trade-off tático real, Pillar 1: decisão interessante, não conveniência).

### 4.1 Zero durability (reforço)

Regra dura já canônica em `economia.md` §7.5 e reafirmada aqui: **equipamento é permanente, sem desgaste**. As Ampolas (§3.3) são o único tipo de consumível do sistema inteiro que efetivamente se gasta com o uso. Nenhum item de hardware (Injetor incluso) tem barra de durabilidade, taxa de manutenção por uso normal, ou degradação passiva. Consertos existem só como consequência narrativa pontual e scriptada (economia.md §7.5), nunca como sistema de desgaste.

### 4.2 Força e pesos (fechado, decisão do criador 2026-07-12)

**Força é atributo de logística, não stat de combate.** Não entra na fórmula de dano (combat.md §11), não escala Atk/Def/SPD: governa só quanto a party consegue carregar. Cada personagem tem um valor fixo de Força:

| Personagem | Força |
|---|---|
| Gus | 13 |
| Companion comum (Cauã, Iara, Linda, Dante, Jaci) | 21 |
| Bento "Requiem" | 34 |

A **capacidade de carga da party** é a soma da Força dos 3 personagens ativos em campo (§2.1 combat.md: party = Gus + 2 companions). Exemplos:

- Gus + 2 companions comuns: 13 + 21 + 21 = **55**.
- Gus + Bento + 1 companion comum: 13 + 34 + 21 = **68**.
- Levar o Bento na party ativa aumenta diretamente o quanto a party consegue saquear: trade-off tático real (Pillar 1), não conveniência de menu.

**Peso por item** (o que conta contra a capacidade de carga, §4 acima já isola loot/consumível como o único tipo que pesa):

| Item | Peso |
|---|---|
| Carta | 0 |
| Equipamento equipado | 0 |
| Ampola (qualquer das 4, §3.3) | 1 |
| Ingrediente comum | 1 |
| Ingrediente raro | 2 |
| Componente-boss / épico | 3 |
| Injetor de reserva (não equipado) | 5 |

**Estouro de peso = hard-stop.** Ao atingir a capacidade de carga, a party simplesmente não pega mais loot até soltar, usar ou vender algo. Sem penalty de stat, sem degradação: é um limite de logística, não uma punição de combate (consistente com a regra dura de zero durability, §4.1, e com "sem hardware inútil" dos anti-pillars).

---

## 5. Status framework: os status novos (camada 1, anti-body-horror)

O set canônico de `combat.md` §9 (Stun / Poison / Corrode / Disrupt / Silence / Knockback / Break / Expose / Decrypt / Shield / Regen / Haste / Slow) **fica intacto**, sem alteração. Os status novos entram ligados à metáfora "magia é tecnologia" (Pillar 2, camada 1 da metafísica de `technomagik.md`), evitando body-horror: Sobrecarga térmica (§5.1), Resfriamento (§5.2), BlindagemEM (§5.5) e SigKill (§5.7); o NullProof do Gödel vive em §2.3 e §9.

### 5.1 Sobrecarga térmica ("fogo")

- **Família origem:** Elétrico. É o **2º status do Elétrico** (o 1º continua sendo Stun, combat.md §6/§9).
- **Efeito:** DoT front-loaded (dano concentrado nos primeiros ticks, decaindo) **mais** throttle leve de **SPD apenas** (Slow) enquanto o alvo está superaquecido.
- **Diegese:** o sistema do alvo está rodando quente demais; ele fica mais LENTO (throttle) enquanto dissipa o calor, igual um processador real sob carga.
- **Arcabouço fechado (criador 2026-07-12, via economy-designer):**
  - **Throttle = SÓ SPD** (reusa 1:1 o mecanismo Slow: `SPD ±= Magnitude`, aditivo, clamp 0, entra no reset do `next_action_at`, combat.md §4). **NÃO mexe em Power** — reduzir Power já é o papel canônico do Disrupt (Sônico); dar isso ao Elétrico furaria a regra "sem sobreposição de papéis" (combat.md §6). Slow sugerido -1 SPD.
  - **Forma do DoT = 3 turnos, front-load 8 / 5 / 2** (cerca de 53/33/13% do total da magnitude: mais da metade no 1º tick, depois decai). Dá ritmo de leitura (o Scan mostra quanto falta) e fica distinto do Poison (achatado/sustentado), reforçando o burst do Elétrico.
  - **StackRule = Refresh** (reaplicar renova a Duration e a curva, NÃO empilha magnitude nem soma um 2º DoT concorrente — trava anti-degeneração, combat.md §15).
  - **Magnitude (ancorada na baseline COMUM, §2.2, Power-médio 5):** DoT total **~15** (equivale a uma carta média espalhada em 3 turnos), em ticks inteiros de **8 / 5 / 2**. FRAMEWORK; o valor exato segue AJUSTE FINO no playtest (pode mexer ±1-2 junto com a baseline).

### 5.2 Resfriamento ("gelo/frio")

- **Categoria:** BUFF utilitário (não é debuff, distinto do padrão "status ruim" que domina a lista de combat.md §9).
- **Efeito:** `+SPD` **mais** a 1ª carta jogada no turno custa menos mana (efetivamente um overclock defensivo: "computador funciona melhor no frio").
- **Diegese:** reduzir a temperatura do sistema aumenta a margem de operação seguro, permitindo rodar acima do normal por um turno: o inverso lógico da Sobrecarga térmica (§5.1), lá o sistema sofre por rodar quente, aqui o sistema ganha por rodar frio.
- **Arcabouço fechado (criador 2026-07-12, via economy-designer):**
  - **`+1 SPD`** (reusa o mecanismo aditivo de Haste; +1 é a granularidade que o jogo já usa pra SPD em ambiente, combat.md §18 T8).
  - **Desconto de mana: -1 na 1ª carta do turno**, com **clamp de custo mínimo 1** (uma carta nunca fica a 0 mana).
  - **Duration = 3 turnos** (mesma janela dos gadgets Drone-Vigia/Torre-Autômata, §7.1).
  - **StackRule = Refresh** (recastar renova Duration, não empilha SPD nem desconto).
  - **Trava anti-loop (framework, combat.md §15):** `ChargeCost(carta de Resfriamento) ≥ desconto × Duration`, ou seja, o card custa no mínimo o que economiza ao longo da própria vida (senão recastar em loop viraria lucro líquido de mana). Com -1 × 3 = 3, **o card custa 4** (não o breakeven exato 3: +1 garante que reforjar em loop nunca é neutro nem lucro). Mana sem carry-over já impede bankar.
  - **Nota de consistência (não bloqueia):** o terreno Gelo (combat.md §18) hoje PENALIZA +1 mana na 1ª carta; o status Resfriamento PREMIA -1. Polaridades opostas do mesmo elemento, defensável (ambiente frio hostil emperra vs resfriamento ATIVO do próprio sistema turbina). Registrado, não é conflito.
  - **Kit-Morenh** (gadget, §7.1) aplica Resfriamento de graça 1×/batalha: aceitável, já gated pelo próprio limite do gadget.
  - **Ajuste fino (playtest):** se +1 SPD / -1 mana é sentido como impactante o bastante, e o `ChargeCost` exato do card (3 vs 4).

### 5.3 Mapa família → status (atualizado)

| Família | Status existentes (combat.md §9) | Status novo |
|---|---|---|
| Elétrico | Stun | **Sobrecarga térmica** (2º status do Elétrico) |
| Bioquímico | Poison / Corrode | (nenhum novo; Poison Bioquímico já é o "veneno" canônico) |
| Sônico | Disrupt, Silence | (nenhum novo) |
| Cinético | Knockback, Break | (nenhum novo) |
| Criptográfico | Expose, Decrypt | (nenhum novo) |
| Utilitário (qualquer família via carta própria) | Shield, Regen, Haste, Slow | **Resfriamento** (utilitário, buff) |

### 5.4 Nota de esclarecimento: "veneno"

O termo "veneno" não introduz um status novo: é o nome coloquial já usado para o **Poison** existente (Bioquímico, combat.md §9). Este doc não cria um status de veneno adicional.

### 5.5 BlindagemEM (EM-Shield, carta Faraday — ADR-016 Balde B, decisão do líder 2026-07-15)

- **Categoria:** BUFF de imunidade (não é debuff; entra na mesma classe utilitária de Shield/Regen/Haste/Resfriamento, §5.3).
- **Família origem:** Elétrico (é o **3º status do Elétrico**, junto de Stun e Sobrecarga térmica).
- **Efeito:** enquanto ativa, bloqueia a aplicação de qualquer **debuff** de `family_origin` Elétrico no portador (ex.: Stun elétrico, Sobrecarga térmica). Buffs elétricos (ex.: um Shield concedido por carta Elétrica) e debuffs de qualquer OUTRA família passam direto — o portão só trava a combinação exata "debuff + Elétrico" (decisão F-1, `_EFEITOS-ESCOLHIDOS.md` AMB-03).
- **"Previne + limpa" (F-2):** ao ser conjurada, além de prevenir os próximos, remove imediatamente os debuffs elétricos JÁ ativos no alvo (ex.: uma Sobrecarga térmica em andamento é limpa no cast).
- **Portão de aplicação (decisão do líder de 22/12/2026):** a `BlindagemEM` é uma das duas fontes de bloqueio do mesmo portão de aplicação de status (`combat.md` §9); a outra é a imunidade de status do catálogo do inimigo (o zumbi-elite do Pântano de Markov, §5.7, e o Fibortorrinco-Zeckendorf, `docs/narrative/diary/entries-fichas-bestiary.md` §5.5). O `NullProof` no aplicador fura as duas fontes pela regra de §2.3.
- **Duração:** 3 turnos do portador, `StackRule = Refresh` (recastar renova a duração, não empilha).
- **Carta-fonte:** Faraday (§8, única, 1 cópia). A carta passou de ForaDeCombate (posse-only) para **Híbrida** (§2.3): ganhou uma face de combate castável (`OnCast` aplica BlindagemEM, mana 5, alvo só ALIADO/self; cast em inimigo dissipa, F-4) além da face fora-de-combate original (anti-PEM, posse-only), que segue como feat futura sem programa.
- **Diegese:** a gaiola de Faraday, além de anular pulsos eletromagnéticos externos (a face fora-de-combate), agora também pode ser "vestida" num aliado em combate — um escudo estrutural contra descarga elétrica hostil, coerente com o fenômeno real (proteção passiva, não uma arma).

### 5.6 Mapa família → status (atualizado, pós-BlindagemEM)

| Família | Status existentes | Status novo |
|---|---|---|
| Elétrico | Stun, Sobrecarga térmica | **BlindagemEM** (3º status do Elétrico, buff de imunidade) |

### 5.7 SigKill (efeito de interrupção do loop de reanimação, carta do Pântano de Markov, decisão do líder de 05/09/2026, item `G28` do `TODO.md`)

- **Categoria:** efeito condicional de desfecho (não é dano, não é CC; não entra em nenhuma das classes anteriores desta seção).
- **Família origem:** Sônico (é o **3º status do Sônico**, junto de Disrupt e Silence; a identidade mecânica do Sônico ("controle de área, interrupção", `combat.md` §6) é o motivo do encaixe: a marca é literalmente um sinal que interrompe um processo, não um dano nem um controle de turno).
- **Efeito:** marca o alvo por uma janela de turnos. A marca só vale depois de **1 turno completo do próprio alvo** (`//PLAYTEST`) desde que foi aplicada, para que marcar logo após uma queda não seja a jogada sempre dominante. Se o alvo chegar a HP 0 enquanto a marca está ativa e já vale, o resolvedor trata a queda como morte real (removido do relógio de ação, `combat.md` §3/§4.2), em vez de disparar a rotina de reanimação que os zumbis do Pântano de Markov usam para se levantar de novo (`docs/narrative/environments/02-selve-sombria.md` §11). Se a janela expirar antes do alvo cair, a marca dissipa sem nenhum outro efeito: não causa dano, não reduz stat, não impede ação. Contra qualquer inimigo que já morre normalmente a HP 0 (a esmagadora maioria do jogo), o `SigKill` não muda nada: só interage com a exceção de reanimação do Pântano de Markov, hoje o único caso conhecido. Para o portão de aplicação de status (`combat.md` §9), a marca conta como debuff, porque não é buff (a mesma classificação que a `BlindagemEM` usa, §5.5): contra um alvo imune à aplicação de status Sônico (o zumbi-elite do Pântano de Markov, Lacuna (2) abaixo), a marca não gruda, salvo com `NullProof` no aplicador (§2.3).
- **Duração:** proposta **3 turnos do próprio alvo**, `StackRule = Refresh` (reaplicar renova a janela, não empilha). Marcado como calibrável quando houver cena jogada do Pântano de Markov (nível design, playtest), não fechado com número definitivo hoje. Com o turno de espera do Efeito e sem reaplicação, a marca vale nos 2 turnos finais da janela.
- **Espera e reaplicação (decisão do CTO de 22/12/2026, a ratificar pelo líder):** o turno completo é um turno do próprio alvo, a mesma unidade da janela e do tick de status (`combat.md` §9), nunca a rodada de `combat.md` §4.2. Conta o primeiro turno do alvo que começa depois da aplicação, e a marca passa a valer no `TurnEnd` desse turno; o turno em curso no momento da aplicação não conta, e um turno sob Stun conta, porque o atordoado também tem o turno (`combat.md` §4.2). Reaplicar a marca ainda ativa (`Refresh`) renova só a janela: a espera conta desde a aplicação da marca viva, e uma marca que já vale segue valendo. Uma marca que expirou e é aplicada de novo é aplicação nova, com espera nova. No zumbi-elite, a reaplicação sem `NullProof` é bloqueada no portão de aplicação e não toca a marca viva.
- **Custo (`ChargeCost`):** **3**, ancorado no teto da faixa COMUM já fechada em §2.2 acima ("Dano single-target forte" e "Control" ocupam 2-3; 3 é o topo desse degrau, um degrau abaixo do território ESPECIAL, 5). Justificativa da ancoragem: o efeito não causa dano nem tira turno no momento em que é aplicado (pode desperdiçar, se a janela expirar sem a queda acontecer), então um custo baixo destruiria a decisão de quando aplicá-lo; o teto do comum preserva a tensão sem empurrar a carta para o patamar de trunfo de mestre.
  - Custo mantido em 3 até a medição contra combate jogável; o agravamento do Stream segue em `cartas-numeros-proposta.md` §13.
- **Alcance base:** alvo único. Cada zumbi carrega a própria rotina travada (`docs/narrative/environments/02-selve-sombria.md` §11: "os zumbis são a cadeia que parou de transitar", propriedade individual de cada um).
- **Modificador Stream, aceito com preço agravado só nesta carta** (decisão do líder, 05/09/2026, `AskUserQuestion`): a regra geral de `combat.md` §8 fica intacta, nenhuma exceção de elegibilidade nasce, esta carta aceita os 3 modificadores como qualquer outra. A compensação entra no preço, acima do incremento fixo padrão da tabela geral. **O valor exato do agravamento é balanceamento de carta, pendente de medição contra combate jogável:** ver `docs/design/mecanicas/cartas-numeros-proposta.md` §13.
- **Carta que traz o efeito:** carta COMUM nova, família Sônico, `base_type` `eco` (a sintaxe `eco.sônico`, `combat.md` §7, já é a combinação canônica da família). Nome de trabalho em pt-br: **"Eco de Encerramento"**. O nome final em Sylvarin (`cardExec-[efeito]`, §8 abaixo) não é fixado aqui — fica para quem cunha o léxico (`docs/narrative/lingua/02-lexico-semente.md`).
- **Diegese:** a rotina de decomposição-reanimação do zumbi trata o dano normal como um erro recuperável, um sinal que ela intercepta e da qual se recupera reiniciando o próprio loop. O `SigKill` é o sinal que nenhuma rotina pode capturar nem ignorar: o processo termina, sem chance de handler.
- **Lacuna (1), fechada em 22/12/2026, decisão do líder:** cada zumbi do Pântano de Markov que reanima reanima no máximo **2 vezes** (`//PLAYTEST`), e a cada reanimação volta com o HP cheio de novo; não existe fração residual. Depois do teto, a queda seguinte é definitiva, e o resolvedor a trata como morte real, igual à queda sob `SigKill`. O `SigKill` (ou equivalente futuro) é o atalho que encerra o zumbi antes de ele gastar as reanimações. Detalhe em `docs/narrative/environments/02-selve-sombria.md` §11.
- **Lacuna (2), fechada em 22/12/2026, decisão do líder ("Gödel mantém o papel"):** o caso do Gödel no Pântano de Markov é o zumbi-elite, a Coruja-Kernbrot que chefia a corrupção, variante da linha dela no Bestiário (`docs/narrative/diary/entries-fichas-bestiary.md` §5.2), no máximo 1 por encontro. Ela é imune só à aplicação de status Sônico do tipo debuff, e o dano Sônico é neutro contra ela. Sem o Gödel, o `SigKill` não gruda nela, e ela só cai de vez por dano depois do teto: são três barras cheias, cada uma com HP 55 na escala de `combat.md` §17 (`//PLAYTEST`, decisão do CTO de 22/12/2026, a ratificar pelo líder), à parte do stat da espécie no Bestiário, a medir pelo `economy-designer` dentro da janela de 3 a 5 rodadas de `combat.md` §15.1, contada no encontro inteiro. Com o `NullProof` no aplicador, a marca gruda, a carga é consumida, a marca vale depois de um turno completo do alvo e a queda seguinte dentro da janela é definitiva: é o único atalho contra ela. Nenhum zumbi comum exige o Gödel, porque o dano sozinho encerra cada um depois do teto. Regra de consumo do `NullProof` em §2.3; detalhe em `docs/narrative/environments/02-selve-sombria.md` §11.

### 5.8 Mapa família → status (atualizado, pós-SigKill)

| Família | Status existentes | Status novo |
|---|---|---|
| Sônico | Disrupt, Silence | **SigKill** (3º status do Sônico, efeito de interrupção de desfecho) |

---

## 6. Dano: fórmula não muda

A fórmula de dano canônica (combat.md §11, cadeia divisiva UseCard + sorteio de canal FALHA/CRIT/COMUM) **não é alterada** por este documento. Os dois primeiros status novos (§5.1 e §5.2) plugam nela pelos mecanismos já existentes:

- **Sobrecarga térmica:** o componente DoT resolve como tick de status padrão (combat.md §9, "tick processado no TurnStart do ator afetado"), fora da cadeia divisiva de UseCard. O componente de throttle mexe só em `SPD`, pelo mesmo mecanismo de Haste/Slow (combat.md §9), que entra no reset do `next_action_at` (combat.md §4); nunca em `Power`, que é papel do Disrupt (§5.1).
- **Resfriamento:** o `+SPD` usa o mesmo mecanismo aditivo de Haste (combat.md §9: `SPD ±= Magnitude`, que entra no reset do `next_action_at`, combat.md §4). O desconto de mana na 1ª carta do turno é um efeito novo de categoria (redução de `ChargeCost`), não uma alteração da fórmula de dano em si.

Nenhum fator novo entra em `multFraqueza`, `multMod`, `multCombo`, `multExpose` ou `multAmbiente` (combat.md §11) por causa deste documento — **exceção pontual:** o status `NullProof` (Gödel/Null-Proof, §9, ADR-016 Balde B PR3) INTERCEPTA `multFraqueza` no início da cadeia, ANTES do curto-circuito de imunidade: se o atacante porta o status e o multiplicador calculado é `< 1.0` (Resistente OU Imune), o resolvedor força `multFraqueza = 1.0`, e a carga é consumida no fim da resolução daquele alvo (regra de consumo de §2.3 e de `combat.md` §9). Não é um fator multiplicativo a mais na cadeia — é uma reescrita condicional do próprio `multFraqueza` antes dele entrar na fórmula, mesma família mecânica do trunfo `IgnoresWeaknessWheel` já existente (que também reescreve `multFraqueza` para 1.0, incondicionalmente).

O `SigKill` (§5.7) não toca a cadeia de dano nenhuma: não é um fator de `combat.md` §11, é uma reescrita condicional da resolução de HP 0 (`combat.md` §3/§4.2, "ator que chega a HP 0 é resolvido conforme regra de morte/incapacitação"), na mesma família de "flag que reescreve uma regra do motor" que o `NullProof` já usa, só que aplicada ao desfecho da queda, não ao cálculo do dano que a causa.

O `NullProof` também age no portão de aplicação de status (`combat.md` §9), fora da cadeia de dano, como o `SigKill` já age no desfecho da queda: um status que o alvo bloquearia entra quando o aplicador porta o `NullProof`, pela regra de consumo de §2.3: a carga cobre os dois portões no mesmo alvo e só é consumida no fim da resolução dele. O portão não consome sorteio, e a ordem de consumo do RNG de `combat.md` §11 fica intacta.

---

## 7. Itens = hardware (visão geral)

Item é hardware, mapeado no triângulo do Pillar 3 (Óculos Táticos / Matriz Ortodôntica / Tavus-Drive) mais gadgets acessórios que não são vértice do triângulo, mas ferramentas de campo.

| Categoria | Exemplos de forma (conceitual) | Vértice / natureza |
|---|---|---|
| Upgrade de triângulo | módulos que plugam em Óculos, Matriz ou Tavus-Drive | um dos 3 vértices canônicos (Pillar 3) |
| Gadget acessório | drones, torres, escudos | NÃO é vértice novo (Pillar 3 é fechado em 3); gadget é ferramenta de campo separada, equipável em slot próprio |

Preços e pesos do Injetor + Ampolas seguem em aberto: ver §9 PENDENTE. Gadgets concretos e a contagem de slots (deste §7 e do resto do inventário) fecham abaixo (§7.1, §7.2).

### 7.1 Gadgets (5 fechados, decisão do criador 2026-07-12)

Todos os gadgets custam **1 AP**, são **1x por batalha** (mesmo flag mecânico da Análise Preditiva e das cartas ESPECIAL, combat.md §2.1: "não se acumula, não recarrega durante a batalha") e **reusam mecanismos já canônicos de combat.md**, sem inventar sistema novo:

| Gadget | AP | Uso | Efeito | Mecanismo reusado |
|---|---|---|---|---|
| **Drone-Vigia** | 1 | 1x/batalha | orbita por 3 turnos, revelando a intenção do inimigo a cada turno | `IntentPreview` (combat.md §12/§13) + modificador Object (combat.md §7-8) |
| **Torre-Autômata** | 1 | 1x/batalha | planta uma torre que ataca sozinha 1x/turno, por 3 turnos | modificador Object (combat.md §7-8) |
| **Escudo de Emergência** | 1 | 1x/batalha | aplica Shield instantâneo em si ou num aliado ao lado | status Shield (combat.md §9) |
| **Baliza de Redirecionamento** | 1 | 1x/batalha | joga 1 inimigo pra trás na fila de iniciativa, sem gastar o Gambito | `ReorderActor` (combat.md §4/§12), sem consumir a ação de Gambito-Reordenar |
| **Kit-Morenh** | 1 | 1x/batalha | aplica Resfriamento (§5.2 deste doc) num aliado | status novo Resfriamento (§5.2); nome herda a palavra Sylvarin `Morenh` já cunhada em §8.2 |

Gadgets são **universais**: qualquer um dos 5 pode ser equipado por qualquer personagem. Não há gadget exclusivo de companion.

### 7.2 Slots (fechado, decisão do criador 2026-07-12)

Mapa completo de slots do jogador, consolidando cartas + implantes + gadgets + consumíveis num único lugar:

| Categoria | Regra de slot |
|---|---|
| Deck / Codex | coleção na bolsa, com a capacidade de `deck-mao-sistema.md` §8c; **em campo, a mão-loadout do Gus: cinco comuns e um espaço único de especial** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 41; gdd.md §6.2) |
| Módulos vestíveis do triângulo (Gus, ligados por pink-thumb) | **Óculos e Matriz: uma peça cada.** **Tavus-Drive: vagas**, 2, 3, 5 e 8, que a história abre, e função e ajuste disputam as mesmas vagas: a lanterna, o Módulo de Rastro, a filmadora, o Cache de Pulso, os três cartuchos e as cinco peças de mestria (`deck-mao-sistema.md` §5). O Gus só troca fora da dungeon. O Emissor do Tesla não ocupa vaga: vai com o rádio, na mesma placa. Quando cada vaga abre: `../pillars.md`, Pillar 3 (decisões do líder de 26/12/2026 e de 30/12/2026) |
| Companions | **1 slot de hardware-análogo cada.** Peça própria, distinta do triângulo do Gus: assimetria proposital, o triângulo (Pillar 3) é regra exclusiva do Gus, companions não herdam os 3 vértices |
| Gadget | **1 por personagem ativo em campo** = 3 gadgets equipados simultaneamente na party (§7.1) |
| Injetor | **1** (equipado ou não; ver §3.2) |
| Carta ESPECIAL (ATIVA, PASSIVA ou HÍBRIDA) | ocupa o espaço único de especial do Gus, uma por luta, ao lado das cinco comuns (decisão do líder de 07/12/2026). **EXCEÇÃO:** as ESPECIAIS FORA-DE-COMBATE (Euler/Menger/Turing) **NÃO ocupam o espaço de especial** (§2.3, categoria leve, guardadas à parte). Correção 2026-07-14 (achado PS-R2) |
| Carta SUPER | **slot dedicado, fora das cinco comuns e do espaço de especial** (§2.4; decisão do líder de 23/12/2026) |
| Ampolas em combate | **sem slot separado**: qualquer Ampola carregada na Mochila (§4) é usável em combate; o limite real é o peso da Mochila, não um slot de "quickbar" à parte |

### 7.3 O último nível das peças: dois jeitos (decisões do líder de 30/12/2026)

Os dois saltos de nível dão força; no último, pago com componente raro, o jogador também escolhe um de dois jeitos. Vale para as onze peças de `economia.md` §7.3 e §7.4. Quanto cada jeito dá, onde a tabela não traz número, sai da folha de números, a testar.

| Peça | Um jeito | O outro jeito |
|---|---|---|
| Cartucho de Foco | uma família de cartas bem mais forte | duas famílias um pouco mais fortes |
| Cartucho de Cadência | desconto maior na primeira carta do turno | desconto também na segunda |
| Cartucho de Eco | combo de três cartas mais forte | combo que devolve 1 de mana (a testar) |
| Calibragem de ataque | bônus nas cartas | bônus no golpe básico |
| Calibragem de defesa | bônus sempre | bônus maior, só quando se defende |
| Calibragem de velocidade | mais rápido sempre | começa a luta na frente |
| Lente de Varredura Profunda | vê os detalhes de mais de um inimigo por vez | vê o básico de todos do mesmo tipo |
| Antena de Longo Alcance | prevê um inimigo mais longe | prevê dois inimigos |
| Co-processador de Gambito | empurra o inimigo mais para o fim da fila | a primeira troca de ordem é de graça |
| Amplificador Ortodôntico | examina de graça mais um tipo comum | examina de graça um tipo de elite |
| Cache de Pulso | guarda 2 de mana (a testar) | devolve em dobro, na primeira vez, a mana guardada |

**Cache de Pulso:** guarda a mana que sobrou. Até 1 de mana não usada (a testar) passa ao turno seguinte. É a única exceção à regra de que a vazão não acumula (`combat.md` §2 e §5).

---

## 8. Naming: prefixo `cardExec-` + vocabulário Sylvarin

### 8.1 Padrão de nome

Prefixo **`cardExec-`** (camelCase, `card` + `exec`, reforça a metáfora "conjuro = script executável", Pillar 2).

| Tier | Padrão de nome | Exemplo |
|---|---|---|
| COMUM | `cardExec-[efeito em Sylvarin]` | `cardExec-Tavusa` (carta Elétrico) |
| ESPECIAL | `cardExec-[figura]`, nome real do mestre, NÃO traduzido | `cardExec-Tesla`, `cardExec-Einstein`, `cardExec-Gödel` |
| SUPER | herda o nome in-world já canônico, sem prefixo `cardExec-` | "A Carta Perdida de Tusk" |

#### 8.1.1 Três camadas de nome por carta — regra de convivência (decisão do criador 2026-07-14, achado PS-Y13)

Cada carta ESPECIAL tem 3 nomes; a regra de qual serve pra quê:

| Camada | Papel | i18n? | Exemplo |
|---|---|---|---|
| **Título** | Nome descritivo que o jogador lê na prosa dos mestres e na UI | **SIM, chave `tr()` desde o começo** (PT e EN já na 1.0, corte `C-09` alterado pelo líder em 25/08/2026, coerente com o i18n canônico) | "Dilatação Temporal" |
| **Alcunha EN** | Codinome techno curto, mostrado como flavor de combate | **NÃO se traduz** — fica fixa em inglês em todo locale (tech é inglês universalmente; trata-se como nome próprio de produto/tech) | "Time-Dilate" |
| **ID de código** | Identificador interno | **irrelevante à língua** (é só código) | `cardExec-einstein` |

- O **título** é a única camada traduzível; a **alcunha EN** é constante entre idiomas (não vira chave de tradução); o **ID** nunca aparece ao jogador.
- Consequência pros 20 diálogos de encontro (Tavus-Eco/Morlhin): o mestre nomeia o **título** (traduzível) e pode cravar a **alcunha EN** como o "nome de guerra" da carta; o `narrative-writer` segue esse molde pra as 20 cenas não divergirem.

### 8.2 Léxico Sylvarin dos efeitos comuns

Cada efeito de carta COMUM (as 5 famílias + os conceitos utilitários relevantes) recebe uma palavra Sylvarin (raiz + sufixo, conforme `docs/narrative/lingua/02-lexico-semente.md`), usada no `Id` interno (`cardExec-[palavra]`):

| Efeito | Palavra Sylvarin | Raiz-base (lexico-semente) |
|---|---|---|
| Elétrico | **Tavusa** | `tavus-` (o pulso que executa) |
| Fogo / Sobrecarga térmica | **Vyrin** | `vyr-` (fogo draconico, poder sagrado) + `-in` (adjetivo) |
| Frio / Resfriamento | **Morenh** | variante de `mor-` (sombra/escuro), nota abaixo |
| Bioquímico / veneno | **Erynin** | `eryn-` (mata, crescimento) + `-in` (adjetivo) |
| Sônico | **Lhinin** | `lhin-` (canto, fala, som) + `-in` (adjetivo) |
| Cinético | **Ondha** | `ondh-` (pedra, construção, alicerce) + `-a` (substantivo concreto) |
| Criptográfico | **Rimin** | `rime-` (número, ordem, cômputo) + `-in` (adjetivo) |
| Luz / Scan | **Cala** | `cale-` (luz, claridade) |
| Tempo | **Anhin** | `anh-` (tempo, ciclo lunar) + `-in` (adjetivo) |
| Escudo | **Ondhesse** | `ondh-` (pedra, alicerce) + `-esse` (abstrato/coletivo) |
| Cura / Regen | **Sylvesse** | `sylva-` (a mata viva) + `-esse` (abstrato/coletivo) |

> **Nota sobre "Morenh":** a raiz-semente `mor-` (lexico-semente #7) é "sombra, escuro", não "frio" literal. O criador definiu "Morenh" diretamente como a palavra para Resfriamento/frio; a reconciliação formal (se `mor-` ganha um sentido secundário de "frio" via associação sombra↔frio, ou se "Morenh" na verdade deriva de raiz nova a formalizar) é trabalho do léxico Sylvarin, fora do escopo deste doc, sinalizado aqui só para não perder o fio. Não bloqueia o uso do nome `cardExec-Morenh` nas cartas.

O léxico Sylvarin completo (regras de derivação, tabela de mutação consonantal etc.) é mantido em `docs/narrative/lingua/`; este documento só consome as palavras já fornecidas pelo criador, não abre novo trabalho de linguística.

---

## 9. PENDENTE (diferido para ondas de balanceamento)

**Fechado na rodada 2026-07-12 (rodada 2), não é mais brainstorm aberto:** gadgets concretos (§7.1, os 5 estão nomeados e especificados), contagem de slots (§7.2, mapa completo), Força e peso por item (§4.2, tabela fechada). O que resta abaixo não é esquecido nem em aberto sem dono: é **diferido de propósito** para as ondas dedicadas de números finos, listadas explicitamente por item.

- **Preços em crédito (diferido para a onda de ECONOMIA, `economia.md`):**
  - Preço do Injetor (achado vs comprado: os dois caminhos existem, valor de compra não definido).
  - Preços das 4 Ampolas (Religação / Recarga / Antídoto / Overclock): hoje só a Bio-Ampola e a Life Ampola têm número em `economia.md` §4-5; Recarga e Overclock ainda não têm valor.
- **Custo de Mana premium das cartas ESPECIAIS** (§2.3): **ARCABOUÇO FECHADO 2026-07-12** (via economy-designer) = `ChargeCost` fixo 5 (decisão do líder de 23/12/2026; destrava por volta da rodada 3). A taxa dos trunfos-fora-da-roda fica pra playtest.
- **Magnitude/duração da Sobrecarga térmica e do Resfriamento** (§5): **FECHADO 2026-07-12** (§5.1: throttle SÓ SPD, DoT 3 turnos em ticks **8/5/2**, total 15; §5.2: +1 SPD, -1 mana 1ª carta clamp min 1, Duration 3, **card custa 4**, trava anti-loop). Números destravados pela baseline COMUM (§2.2); AJUSTE FINO ±1-2 no playtest.
- **Baseline numérica das cartas COMUNS** (§2.2): **FECHADA 2026-07-12** (via economy-designer) = ChargeCost 1/2/3 → Power 3/5/8 + arquétipos DoT/control/buff, ancorada em Trash 55 HP. É a régua que destrava tudo. AJUSTE FINO no playtest.
- **Statlines das 20 cartas ESPECIAIS:** o ARCABOUÇO está fechado (§2.3: 4 sub-categorias: ativa mana 5 / passiva com dois gastos de mana/bateria, standby + disparo, equip-only (decisão do líder, 02/09/2026) / híbrida, face passiva com os mesmos dois gastos (decisão do líder, 03/09/2026) / fora-de-combate Turing+Euler+Menger, mana 0). Os 20 efeitos foram escolhidos pelo criador em 2026-07-12 (`_EFEITOS-ESCOLHIDOS.md`, 20/20), e o **statline final por-carta** segue aberto no balanceamento. Existe uma tabela-rascunho provisória do economy-designer (2026-07-12, assumindo as opções recomendadas) como ponto de partida, NÃO canônica.
  - **Volta (regra de recurso) — RESOLVIDO POR COMPLETO em 31/08/2026** (efeito escolhido em `_EFEITOS-ESCOLHIDOS.md`, 2026-07-14 achado PS-Y4; especificação numérica fechada pelo líder em 31/08/2026, por `AskUserQuestion`, verbatim: *"o volta fica como decidi agora, achei melhor"*): o Volta é **leech termodinâmico** — dreno de **21% da energia do ALVO por uso** (porcentagem do alvo, não valor absoluto), **55% do drenado convertido à party**, os outros **45% perdidos como calor** (2ª lei); no uso, o jogador escolhe se o retorno vira mana ou vida, escolha cronometrada por dificuldade (Fácil 13s / Médio 8s / Difícil 5s / Hardcore 3s), e se o tempo esgota sem escolha a energia dissipa e ele não recebe nada. NÃO fura o "sem carry-over" (é dreno do inimigo, não retenção de mana própria). O exemplo antigo "mana não-gasta vira Shield" está DESCARTADO. **`VOLTA-LEECH-%` fecha aqui** — especificação completa em `_EFEITOS-ESCOLHIDOS.md` linha 14. ⚠️ **O mecanismo canônico é o leech sobre a energia do ALVO descrito acima, não o lido no código do projeto anterior** (`docs/design/mecanicas/cartas/volta.md`, `resources/cards/volta.gw.card`, GW-01): o gatilho `OnDamageDealt` sobre fração do DANO CAUSADO e `kVoltaLeechPercent = 50` pertencem a essa fonte antiga e não devem ser reintroduzidos.
  - **Gap Bioquímico:** nenhuma das 20 cai na família da Jaci (os mestres skewam pra info/lógica); aceito como honesto (a Jaci é servida pelo kit próprio + comuns DoT). Reavaliar só se o playtest pedir.
- **Dados faltantes (bloqueiam número fino, não a forma):** Atk/SPD do Elite (Daemon-Guard) e demais inimigos (TBD combat.md §17); tag de inimigo "comando central" (efeito do Mises) — o CAMPO/motor está **ENTREGUE** (ver `ApEfficiency (Mises)` abaixo); a CURADORIA de quais inimigos canônicos levam a tag segue pendente como design/lore do criador (fora do motor).
  - **Como a "quantização" do Planck pluga na variância `v` de §11 — RESOLVIDO** (ADR-016 addendum "manifesto item 5", decisões do líder 2026-07-15, A1/A2/A5/A6): 3 degraus da PRÓPRIA faixa de `v` (piso/centro/teto), chances fixas 25%/50%/25%, zero mudança de balance (média = base). Ver `combat.md` §11 ("Quantum-Lock (Planck)") e `_EFEITOS-ESCOLHIDOS.md` (AMB-06).
- **Primitivas de engine que os efeitos escolhidos EXIGEM (achado PS-Y2, decisões do criador 2026-07-14):** os efeitos de `_EFEITOS-ESCOLHIDOS.md` pedem 3 primitivas ainda ausentes do motor; entram no backlog de `gameplay_engineer`:
  - **Status `Reflect` (Newton / Force-Law) — ENTREGUE (ADR-016 addendum, Balde B PR2, decisões do líder 2026-07-15, N-1..N-4):** o Poço Gravitacional virou **AoE** — `OnCast`, `side_filter EnemyOnly`: aumenta a gravidade e deixa lentos (Slow, 3 turnos, a testar) **TODOS os inimigos vivos** do grupo, sem prender e sem causar dano (o `power` da carta é 0; decisão do líder de 30/12/2026). A magnitude do Slow é decisão do líder, ainda não tomada. Mirar um **ALIADO** vira o modo-benefício (N-3, mesmo padrão do Zweistein/Faraday): a carta não ataca ninguém, concede **Reflect 30%/3 turnos** ao aliado alvo (`side_filter AllyOnly`, `ApplyStatus` sobre o `StatusId::Reflect` ordinal 15 — já existia como marcador da passiva `OnDamageReceived`, agora também aplicável como STATUS comum). Em inimigo, o Reflect-status dissipa; em aliado, o Slow dissipa (mesmo racional F-4 do Faraday). Se o dono da passiva-própria (`OnDamageReceived → Reflect`, equipada, intocada) **também** tiver o Reflect-status ativo, as duas fontes **SOMAM** (N-4, ex. 30%+30% = 60% — cada fonte dispara num ponto separado do código, sem dedup). Todo reflexo (equipado OU por status) é `take_damage` **PURO** (anti-recursão) e **nunca** entra no ledger de combos (`round_hits_`) nem no `RepeatLastAction` (`last_action_`).
  - **Regra geral "fogo amigo desligado" — ENTREGUE junto do PR2 (achado de auditoria, não scope creep):** nenhuma carta causa dano-base num alvo do **PRÓPRIO time** do conjurador (o dano zera nesse alvo, 0% de RNG consumido, sem aplicar status ofensivo); só o efeito declarativo da carta (`OnCast`, status) roda normalmente. Zweistein e Faraday em modo-aliado não causam dano no beneficiário. `resolve_targets` de uma carta **Grupo** resolve sempre para o lado **OPOSTO ao ator que joga a carta**, nunca hardcoded para "os inimigos da party": um INIMIGO castando uma carta Grupo acerta a party, não o próprio time dele.
  - **Combo CROSS-ATOR (Pythagoras):** `√(a²+b²)` quando **2 aliados** batem no mesmo alvo no mesmo round. O pipeline de combos de `combat.md` §10 hoje só resolve combo de **1 ator**. Precisa de um combo que agregue os hits de atores diferentes no mesmo alvo/round.
  - **RepeatLastAction (Kernbrot/Fractal-Echo + Ada/Re-Run) — ENTREGUE 2026-07-14 (ADR-016 addendum, MVP step 5):** eco do RESULTADO de uma ação de dano (reaplica o dano já causado, na % da carta, via `take_damage` puro — sem novo sorteio/crítico/mana/status). Kernbrot (`OnCast`, sempre dispara, 0% consumo de RNG) e Ada (`OnAllyTurnEnd`, chance 34%, eco 100%) compartilham o handler. Exigiu ligar `OnAllyTurnEnd` a um ponto de disparo real (estava só declarado desde o step 2). A janela de memória é "última ação de dano de QUALQUER aliado NESTA RODADA" (zerada na fronteira de rodada) — ver AMB-01 em `_EFEITOS-ESCOLHIDOS.md` (a redação original tinha a largura da janela ambígua).
  - **ChainDamage (Tesla / Chain-Arc) — ENTREGUE (ADR-016 addendum, MVP step 6):** descarga em cadeia. `OnCast`: depois que o dano-base atinge o alvo primário, a corrente **salta** pros próximos inimigos VIVOS na ordem da fila (lado oposto ao caster, excluindo o primário), **2 saltos = 3 alvos no total**. Cada salto **retém 62%** do anterior (decaimento multiplicativo: salto _k_ = `lround(danoPrimário × 0,62^k)`; ex.: dano 10 → 2º alvo 6, 3º alvo 4). Para quando faltam alvos vivos ou o salto arredonda pra 0; primário imune (dano 0) = a cadeia não propaga. Dano dos saltos é PURO (`take_damage`, não redispara hooks nem entra no ledger de combos), 0% de RNG. **Exceção de catálogo:** a Tesla e o Maxwell são as duas especiais com **dano-base próprio** (`power`: Tesla 8, Maxwell 5); a cadeia da Tesla escala do dela. Esse dano-base é **turbinável por item futuro** — ver o **capacitor** (trade-off série/paralelo: mais tensão de pico por menos saltos, ou vice-versa), feat de item SEPARADA, ainda não implementada.
  - **NullProof (Gödel / Null-Proof) — ENTREGUE (ADR-016 addendum, Balde B PR3, decisões do líder 2026-07-15, G-1..G-3):** Gödel virou **castável mana-0**: `OnCast` concede o status `NullProof` ao PORTADOR (`side_filter AllyOnly`, inclui self — a própria Gödel ou um aliado). No PRÓXIMO hit ofensivo do portador, se o alvo é **Resistente OU Imune** (`multFraqueza < 1,0` — os dois tiers, sem distinção, G-3), o resolvedor força `multFraqueza = 1,0` e **CONSOME** (remove) o status no fim da resolução daquele alvo; contra Neutro/Fraco o status fica **intacto** (G-2: só consome quando há algo a furar, não é um "consome sempre que ativo"). Duração-sentinela alta (99 turnos, `//PLAYTEST`) porque a saída real é por consumo, não por tick. O trunfo ORIGINAL (`IgnoresWeaknessWheel`, sempre-1.0 incondicional na própria carta Gödel) ganhou wiring genérico ao mesmo tempo — qualquer carta futura com a flag herda o mesmo comportamento, via totalmente INDEPENDENTE do status `NullProof`. `estimate_card_damage` (preview da UI) espelha a MESMA regra sem consumir (contrato puro do preview). **Alcance sobre status (decisão do líder de 22/12/2026):** o mesmo status fura o portão de aplicação de status (`combat.md` §9), com uma carga por alvo que cobre dano e status no mesmo golpe, pela regra de consumo de §2.3 e de `combat.md` §9; a G-2 vale nos dois portões. A entrega registrada neste item cobre o portão de dano; o portão de status é desenho, sem entrega registrada.
  - **DelayAction (Zweistein / Time-Dilate) — ENTREGUE (ADR-016 addendum, MVP step 7, decisão do líder 2026-07-15 + addendum modo-aliado assimétrico 2026-07-15):** dilatação temporal, com efeito ASSIMÉTRICO por lado do alvo. `OnCast`, alvo **INIMIGO** (lado oposto ao caster): empurra a **ação do alvo** para o **FIM da fila da rodada corrente**, via a MESMA primitiva do Gambito-Reordenar (`InitiativeQueue::reorder_actor`) — a leitura original, ambígua sobre o "turno da party", foi traduzida no motor como "fim da fila da rodada" (ver AMB-02 em `_EFEITOS-ESCOLHIDOS.md`). `OnCast`, alvo **ALIADO** (mesmo lado do caster): **espelho benéfico** — o aliado AVANÇA, indo agir no **primeiro slot ainda-não-agido logo após o ator atual** ("dilata o tempo A FAVOR dele"), clampado pra nunca ultrapassar esse limite (invariante anti turno-duplo: o alvo nunca pode ocupar o slot de quem está em resolução agora). Regra de dissipação IDÊNTICA nos dois lados: um alvo que **JÁ AGIU nesta rodada** faz a carta se **dissipar** (no-op, não banca pra próxima rodada); alvo morto, fora da fila, ou sendo o `current()` também dissipa. Sem dano, 0% de RNG. A reordenação é **apagável por recomputação de SPD** (`recompute_by_speed`) — igual ao Gambito: se um status que muda SPD expira antes do alvo chegar no destino, a reordenação pode sumir (comportamento intencional, não bug). Família **Cinético** (não Universal — mesma família mecânica das cartas COMUNS de reordenar/knockback).
  - **RevealIntent (John Dee / Black-Mirror, "Scrying") — ENTREGUE (ADR-016 addendum, MVP step 8, manifesto item 6, decisões do líder 2026-07-15, D1-D4; ver AMB-07 em `_EFEITOS-ESCOLHIDOS.md`):** carta **Híbrida/Universal**, `TargetShape::Self`, mana `kActiveChargeCost` (D4). `OnCast` aplica um buff (`StatusId::Scrying`, dur 3, `Refresh`) no PRÓPRIO conjurador e faz um **dump read-only** do `IntentPreview` de cada inimigo vivo (1 linha de log por inimigo — regra "todo efeito loga"). Enquanto QUALQUER aliado vivo portar Scrying, a FSM **RE-DUMPA na fronteira de rodada** (D3) — status-based, NÃO carta equipada (`execute_equipped` nunca despacha isto); expira normal por tick de duração, sem código dedicado de expiração. **D2 (não fura o caos do Patch-Zero):** se o brain do alvo é o CAÓTICO, a Scrying retorna RUÍDO — nunca revela os campos previstos, preservando a one-way door do boss. **D1, as duas faces do design original entram:** (i) a face de MUNDO ("Espelho Negro" — revela ocultos/passagens na exploração) fica STUB posse-only (zero código de combate, sem sistema de ocultos no overworld ainda); (ii) o **Scan de combate melhorado** — com a carta equipada, `resolve_scan` revela também status ativos + posição na fila + intent previsto do alvo, usando SÓ dados que já existem no modelo (nenhum atributo oculto novo). **Fail-soft assimétrico** no brain ausente (loga "sem sinal", nunca lança) — diferente do Gambito-Prever manual, que continua fail-fast: a Scrying roda em contextos automáticos/bônus opcional, não pode derrubar o combate. **TESTE-REI:** dois combates com a mesma seed, com e sem Scrying ativo, produzem HP/dano/ordem-de-fila/contagem-de-RNG byte-idênticos — prova 0% de RNG e read-only total.
  - **Maxwell / Spectra-Wave ("Onda Unificada") — ENTREGUE (ADR-016 addendum, manifesto item 12, decisão AUTÔNOMA do orquestrador 2026-07-16; ver AMB-08 em `_EFEITOS-ESCOLHIDOS.md`):** dano elétrico/luminoso em ÁREA — **NENHUM `EffectKind` novo**, a carta reusa PURO o caminho `TargetShape::Grupo` já entregue pelo Newton (mesmo `resolve_targets`/`resolve_use_card`): todos os inimigos vivos do lado oposto ao conjurador tomam dano-base (`power=5`/`kMaxwellPower`, `//PLAYTEST`, que multiplica o ATK do conjurador na cadeia divisiva, `combat.md` §11). **`effects` VAZIO** — nenhum `EffectSpec`, o dano-base sozinho é o efeito inteiro. Modo-aliado é **no-op PURO** (regra geral "fogo amigo desligado" zera o dano; sem `EffectSpec` não há nada além do log de dissipação — diferente do Newton, que ainda concede Reflect-status no modo-aliado). A face irmã fora-de-combate ("iluminar áreas escuras") fica **STUB posse-only, ZERO código** (mesmo padrão do Faraday/Euler/Menger) — feat MAXWELL-AREAS-ESCURAS segue como design pendente do criador, fora deste executor.
  - **DiversityBonus (Haineck / Free-Order, "ordem espontânea") — ENTREGUE (ADR-016 addendum, CARD-ENGINE-MANIFESTO item 7, decisões do líder 2026-07-16; ver AMB-09 em `_EFEITOS-ESCOLHIDOS.md`):** passiva (dois gastos de mana/bateria, standby + disparo, números pendentes, decisão do líder, 02/09/2026), equip-only, Universal, **NUNCA pune, só premia** (mult de dano ≥ 1.0; limiar de falha só diminui, piso 0). MARCADOR fora do dispatcher (mesmo padrão `DamageQuantize`/Planck): a carta é 1 `EffectSpec` por DEGRAU (`magnitude`=limiar de assinaturas distintas, `percent`=bônus% de dano, `duration`=redução pp do limiar de falha), lidos DIRETO pelo resolvedor via `combat_state_machine.cpp::diversity_spec_of`. **Métrica de "ação diferente" (M2):** `CombatActionType` da ação, mas `UseCard` é REFINADO pela `CardFamily` da carta jogada (2 cartas da mesma família = 1 assinatura; famílias diferentes = 2). **Ledger novo `round_actions_`** (`techMagic::RoundActionEntry`, granularidade de AÇÃO via `resolve_action` — NÃO de golpe, primo do `round_hits_` do Pythagoras), zerado na mesma fronteira de rodada. **Forward-only:** a ação em resolução conta as assinaturas distintas já registradas pelo lado dela ANTES dela mesma, e SÓ DEPOIS entra no ledger (anti auto-inflação — a 1ª ação da rodada nunca se autobeneficia). **Degraus (`//PLAYTEST`):** 2 distintas = +5% dano / −1pp falha; 3 = +8% / −2pp; 4+ = +13% / −3pp (cap automático). **Beneficia o LADO INTEIRO** enquanto o dono estiver vivo e com a carta equipada, não só o dono. `mult_hayek` entra como o ÚLTIMO fator da cadeia divisiva (§6/combat.md §11); ataque básico usa `lround(raw × mult_hayek)`. Gêmeo preview↔real (`estimate_card_damage`/`preview_basic_attack_damage`) e determinismo de RNG (a passiva NUNCA sorteia nada) comprovados por teste. Catalogação em `MasterCards`/i18n diferida pra leva futura.
  - **ApEfficiency (Mises / Calc-Edge) — ENTREGUE (ADR-016 addendum, CARD-ENGINE-MANIFESTO item 9, decisões do líder 2026-07-16; ver AMB-10 em `_EFEITOS-ESCOLHIDOS.md`):** passiva **DUPLA** (dois gastos de mana/bateria, standby + disparo, números pendentes, decisão do líder, 02/09/2026), equip-only, Universal, num **ÚNICO `EffectKind`** (a 2ª face é comportamento detectado por PRESENÇA — carta equipada × tag no ator —, não um 2º kind). MARCADOR fora do dispatcher (mesmo padrão `DamageQuantize`/Planck e `DiversityBonus`/Haineck): `handle_ap_efficiency` é no-op; as duas faces plugam DIRETO no motor. O `EffectSpec` único carrega os dois parâmetros: `magnitude`=+AP da face 1; `percent`=desconto% de dano da face 2 (`kMisesAimError`=13, `//PLAYTEST`). **Face 1 ("party aloca melhor") = +1 AP só pro DONO** (não party-wide — seria forte demais), concedido em `begin_turn` DEPOIS de `refresh_resources_for_turn` (via `CombatActor::grant_bonus_ap`); NÃO muta `max_ap_`, o bônus NÃO persiste (o próximo `begin_turn` reseta). **Tag "comando central" = campo booleano no ATOR** (`CombatActor::central_command()` ↔ `EnemyTemplate::central_command`, aditivo no FINAL da struct), não um `EffectKind`/status — é PROPRIEDADE do ator (mesmo padrão de `is_boss`). A curadoria de quais inimigos canônicos levam a tag é design/lore do criador (bate na axiologia: "comando central" = lado ruim); o bestiário fica intocado, só templates de TESTE ganham a tag. **Face 2, atraso = reordenação de fila** (não perda de ação): 2ª `stable_partition` em `regroup_round_by_side` (mesma primitiva `regroup_stable` do regroup-por-lado) empurra os taggeados pro FIM do bloco do próprio lado, SÓ quando algum vivo do lado OPOSTO porta a Mises equipada; determinístico, na fronteira de rodada, não briga com Gambito/Zweistein/Knockback. **Face 2, erro de mira = desconto FIXO determinístico, NÃO "chance de errar"** (chance% consumiria RNG e quebraria a paridade de contagem do canal COMUM): `mult_mises = max(0, 1 − percent/100)` entra como o ÚLTIMO fator da cadeia divisiva (por cima do `mult_hayek`) e escala o `raw` no ataque básico — gêmeo preview↔real nos dois. Determinismo de RNG idêntico com/sem Mises comprovado por `CountingRandom`. **NOTA DE RISCO (serializer):** `central_command` é o 1º campo do manifesto a tocar o formato binário `.gdt` (`u8` append-only no fim do payload, padrão do `EnemyKind::kind`); o formato NÃO tem discriminador de versão no envelope — gap sistêmico pré-existente, seguro HOJE porque não há nenhum `.gdt` persistido em disco/repo, mas quando o jogo persistir `.gdt` real (assets moddáveis `user://`) vai precisar de campo de versão + migrator antes do próximo campo aditivo. **Catalogação JÁ FEITA** (diferente do Haineck): `master_cards.cpp::mises` (registry 16→17), `master_cards_test.cpp`, i18n `CARD_EXEC_MISES_NAME` = "Calc-Edge" (pt_br/en_intl) — "não deixar a carta fora do jogo".
  - **Clone (von Neumann/Fork + Giordano Bruno/Echo-Self) — ENTREGUE, STATUS-DRIVEN** (CARD-ENGINE-MANIFESTO item 8, ultimo item do manifesto; ver AMB-11 em `_EFEITOS-ESCOLHIDOS.md` e o addendum "CARD-ENGINE-MANIFESTO item 8" em `ADR-016`): `StatusId::Eco` aplicado no ALIADO clonado (self incluso — Bruno é self-only), **sem nenhum ator novo na fila** (Party=3 fixo, §2, continua intacto — respeita o canon do líder sobre a fila de turnos). Ao FIM de CADA turno PRÓPRIO do portador do Eco, o motor reaplica os hits da ÚLTIMA AÇÃO DE DANO dele mesmo nesta rodada, a uma % fixa (`von Neumann` 50%/3 turnos; `Bruno` 62%/2 turnos, `//PLAYTEST`), via `take_damage` PURO (mesma anti-recursão de `RepeatLastAction`/`Reflect`/`HypotenuseCombo` — testado em composição com Ada, `techmagic_clone_test.cpp` seção 6, sem dobrar/recursar). **DECISÃO AUTÔNOMA A CONFIRMAR retroativamente:** se o líder entender "entidade-Objeto" (um 4º ator/objeto na fila) como alvo-atacável LITERAL, e não como metáfora de invocação, esta implementação status-driven precisa de revisão. O **visual continua OBRIGATÓRIO** (sprite-eco/fantasma translúcido num slot de batalha, atrelado à presença de `StatusId::Eco` no ator) — responsabilidade da camada de apresentação (glintfx), NÃO implementado no domain/ (vira prompt pro dev do glintfx). Cai no bug conhecido **HUD-STATUS-ICONS-STALE** (INBOX) pro ícone de status — não corrigido nesta leva, só registrado. Von Neumann também porta `EffectKind::TokenRefund` ("Construtor Universal" — refund automático 1x/batalha da 1ª especial Ativa/Híbrida jogada, marcador fora do dispatcher, mesmo padrão de `DamageQuantize`/`DiversityBonus`/`ApEfficiency`).
- **Sincronização do marcador de raridade visual do frame** (comum/rara/lendária) com os 3 tiers desta taxonomia (§2.5): depende de `CARTAS-BALANCEAMENTO`.
- **Reconciliação da grafia "techMagic" → "TechnoMagik" — CONCLUÍDA (líder, 25/08/2026):** grafia canônica confirmada como **TechnoMagik**; corpo de `technomagik.md` (renomeado de `techmagic.md`) e o restante do corpus vivo normalizados nesta data (item `TECHMAGIC-CANON` fechado para prosa/lore). O nome do símbolo de código do executor segue pendente, fora de escopo desta rodada (não há código ainda, GW-01).
- **Reconciliação da raiz Sylvarin de "Morenh"** (§8.2, nota) com o léxico-semente formal.

---

**Última revisão:** 2026-12-30, 09:40: escala 5 na multiplicação da carta (§2.2); o Poço Gravitacional do Newton passa a lentidão em todos, sem prender e sem dano (§9); os dois jeitos do último nível das onze peças e o Cache de Pulso que guarda mana (§7.3, nova); e o Emissor do Tesla sem vaga própria (§7.2), pelas decisões do líder de 30/12/2026. Revisão anterior: 2026-12-30: a força da carta multiplica o Atk (§2.2 e §9), pela decisão do líder de 23/12/2026 (12:54); vagas do Tavus-Drive disputadas por função e ajuste, com Óculos e Matriz em uma peça cada (§7.2), pelas decisões do líder de 26/12/2026 e de 30/12/2026 (07:58). Revisão anterior: 2026-12-26: raridade das cartas dos mestres só "única", sem "lendária" (decisão do líder de 26/12/2026, 14:06). Revisão anterior: 2026-12-23: custo das ESPECIAIS em 5, que destrava por volta da rodada 3 (§2.3, §5.5, §5.7, §9), pela decisão do líder de 23/12/2026; quatro sub-categorias das ESPECIAIS (§2.3, ativa/passiva/híbrida/fora-de-combate); status novos de §5 (Sobrecarga em ticks 8/5/2, Resfriamento card 4, BlindagemEM, SigKill) e o NullProof (§2.3, §9); baseline COMUM fechada (§2.2, ChargeCost 1/2/3 → Power 3/5/8). Statlines por-carta das 20 = rascunho provisório (`cartas-statlines-rascunho.md`), números pendentes até haver batalha para medir (decisão do líder de 05/09/2026).
