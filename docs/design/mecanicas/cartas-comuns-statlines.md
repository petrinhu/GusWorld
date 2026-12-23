# Statlines das cartas COMUNS (baseline //PLAYTEST)

**Status:** BASELINE aprovado pelo líder 2026-07-16 como ponto de partida do playtest N=3 (proposta do `lead-game-designer`, ancorada no canon). Números `//PLAYTEST` afináveis. **Nomes = PROVISÓRIOS** (passada de naming pelo `narrative-writer` pendente; o líder lê antes de aprovar). Cross-ref: `deck-mao-sistema.md` (§8b catálogo, §8c números), `cartas-technomagik.md` §2.2, `combat.md` §6/§7/§9/§11.

**Dante e valores que faltam (item `D80`):** as seis comuns do Dante (decisão do líder de 07/12/2026: torres e coberturas, família `Universal`, fora da roda) e os valores de combate que faltam ficam em duas seções seladas logo depois do Criptográfico, como **proposta, a ratificar pelo líder**. Não entram nas 30 nem no placar canônico.

> ## ⚠ VELOCIDADE = CANON PÉTREO (não é `//PLAYTEST`)
>
> **A velocidade das 30 comuns foi aprovada pelo líder CARTA A CARTA em 2026-07-17.** Não é baseline afinável, não é decisão autônoma de agente, não é número de balance.
>
> **Motivo:** o eixo compilado × interpretado é **definição pessoal do Gus original** e uma **promessa do líder ao menino**. Isso a coloca **acima dos pillars** na hierarquia de canon: um pillar pode ser revisado em brainstorm, este eixo não.
>
> **Regra de alteração:** qualquer mudança de velocidade de qualquer carta exige **autorização explícita do líder**, naquele contexto, carta a carta. Aprovação anterior não vale pra frente. Nenhum agente inverte uma linha "por balance".
>
> **Se o playtest N=3 acusar problema:** o remédio é mexer em **Power / mana / duração de status / quantas casas a lenta anda na fila**, nunca na velocidade. A velocidade é premissa, o resto se ajusta em volta dela.

## Fundamentos (do canon)
- **Comuns NÃO passam pelo executor techMagic (ADR-016)**, isso é exclusivo de ESPECIAL/SUPER. Comuns usam o record-base de carta (`combat.md §7`, `StatusApplied`) + a fórmula divisiva §11 + `StatusId` já existentes. **Zero EffectKind novo.**
- Curva **mana→power: 1→3, 2→5, 3→8** (canon §2.2/§11).
- Status por família só os 2 canônicos de `combat.md §6`. Identidade não-sobreposta (anti feature-creep).
- Template de 6 arquétipos por família (30 comuns).

## Decisões do líder 2026-07-16 (ajustes sobre a proposta)
- **Finalizador-sinérgico = OPÇÃO A (extensão de engine):** campo `SynergyStatus` no record da comum + checagem no `resolve_use_card` (generaliza o `multExpose` que já existe só pro Expose) → `+40%` dano se o alvo já tem o status da família. NÃO é EffectKind novo, mas é engine além de dados → **item CARTAS-COMUNS-ENGINE (SynergyStatus)**.
- **Elétrico-utilidade = RECARGA DE AP/MANA (engine novo):** o líder escolheu a versão forte (não o fallback Haste). Devolver AP ou mana via carta comum não existe hoje → **item CARTAS-COMUNS-ENGINE (recarga-recurso)**; mexe na economia de recurso do combate (vigiar balance).

---

## Elétrico (Cauã "Volt"): burst single-target, Stun

| Arquétipo | Nome provisório | Mana | Power | Efeito/status | Intenção |
|---|---|---|---|---|---|
| Jab | Tavusa-Pulso | 1 | 3 | (nenhum) | spam barato |
| Golpe+status | Tavusa-Choque | 2 | 5 | Stun 1 turno //PT | dano + trava (1 AP) |
| Assinatura | Tavusa-Arco | 3 | 8 | (nenhum) | burst puro, identidade |
| Status-puro | Tavusa-Trava | 1 //PT | 0 | Stun 1 turno | trava barata |
| Utilidade | Tavusa-Overclock | 2 //PT | 0 | **RECARGA de AP/mana (engine novo)** //PT | overclock de recurso (forte, o líder escolheu esta) |
| Finalizador | Tavusa-Fulminante | 3 | 8 | +40% se alvo tem Stun (SynergyStatus) //PT | execute em alvo travado |

## Bioquímico (Jaci "Proxy"): DoT/degradação, Poison/Corrode

| Arquétipo | Nome provisório | Mana | Power | Efeito/status | Intenção |
|---|---|---|---|---|---|
| Jab | Erynin-Espinho | 1 | 3 | (nenhum) | picada barata |
| Golpe+status | Erynin-Infecção | 2 | (n/a) | Poison DoT 5/tick×3 = 15 (CANON) | a DoT é o golpe |
| Assinatura | Erynin-Toxina | 3 | (n/a) | Poison DoT 8/tick×3 = 24 //PT | DoT forte |
| Status-puro | Erynin-Ferrugem | 2 //PT | 0 | Corrode, Def −4, 4t //PT | controle (Def down) |
| Utilidade | Sylvesse-Religação | 2 //PT | 0 | Regen +3/turno (CANON), 3t //PT self/aliado | cura de aliado (não exclusiva — a Raiz Curativa cura o próprio conjurador; decisão do líder, 02/09/2026) |
| Finalizador | Erynin-Epidemia | 3 | 8 | +40% se alvo tem Poison/Corrode (SynergyStatus) //PT | recompensa manter doente |

## Sônico (Linda "Siren"): área-CC/interrupção, Disrupt/Silence

| Arquétipo | Nome provisório | Mana | Power | Efeito/status | Intenção |
|---|---|---|---|---|---|
| Jab | Lhinin-Estalo | 1 | 2 | (nenhum) | hit barato //PT: poder baixado de 3 para 2, decisão do líder de 02/09/2026, junto do ajuste de mana da `eco_sonico` (a contraparte de família no vertical slice) |
| Golpe+status | Lhinin-Ruído | 2 | 5 | Disrupt −30% Power próxima ação, 1t //PT | dano + sabotagem |
| Assinatura | Lhinin-Onda | 3 | 5/alvo //PT | AoE (Grupo/Área), Disrupt em cada, 1t | área-CC de verdade |
| Status-puro | Lhinin-Estático | 2 //PT | 0 | Disrupt −50% (teto canon), 2t //PT | controle forte |
| Utilidade | Lhinin-Silêncio | 2 //PT | 0 | Silence (bloqueia cartas), 2t //PT | trava o kit do alvo |
| Finalizador | Lhinin-Ressonância | 3 | 8 | +40% se alvo tem Disrupt/Silence (SynergyStatus) //PT | pune quem foi calado |

## Cinético (Bento "Requiem"): impacto/deslocamento, Knockback/Break

| Arquétipo | Nome provisório | Mana | Power | Efeito/status | Intenção |
|---|---|---|---|---|---|
| Jab | Ondha-Impacto | 1 | 3 | (nenhum) | soco barato |
| Golpe+status | Ondha-Empurrão | 2 | 5 | Knockback (DelayCurrent 1, one-shot) | dano + adia o alvo na fila |
| Assinatura | Ondha-Terremoto | 3 | 5/alvo //PT | Linha (2-3 alvos), Knockback em cada | reposiciona múltiplos |
| Status-puro | Ondha-Fratura | 2 //PT | 0 | Break, Def −6, 4t //PT | debuff de Def puro |
| Utilidade | Ondhesse-Blindagem | 2 //PT | 0 | Shield (Mag = Def do lançador, canon §9) self/aliado | o tanque protege o time |
| Finalizador | Ondha-Colapso | 3 | 8 | +40% se alvo tem Knockback/Break (SynergyStatus) //PT | pune alvo desestabilizado |

## Criptográfico (Iara "Lumen"): utilidade/anti-buff, Expose/Decrypt

| Arquétipo | Nome provisório | Mana | Power | Efeito/status | Intenção |
|---|---|---|---|---|---|
| Jab | Rimin-Sonda | 1 | 3 | (nenhum) | hit barato |
| Golpe+status | Rimin-Brecha | 2 | 5 | Expose +20% dano-de-carta recebido, 2t //PT | abre vulnerabilidade + cobra |
| Assinatura | Rimin-Backdoor | 3 | 5 //PT | Expose +40% 3t + Decrypt (dispel buffs) | expose forte + anti-buff |
| Status-puro | Rimin-Vulnerabilidade | 2 //PT | 0 | Expose +40%, 3t | prepara o alvo pro time |
| Utilidade | Rimin-Decrypt | 2 //PT | 0 | Decrypt puro (dispel TODOS buffs) | anti-buff |
| Finalizador | Rimin-Exploit | 3 | 8 | dano puro (o `multExpose` §9 já multiplica de graça se há Expose) + **CONSOME o Expose do alvo ao resolver** //PT | RÁPIDA; o custo é queimar a janela |

_(Cripto usa o `multExpose` global que já existe, não precisa do SynergyStatus.)_

**Rimin-Exploit: efeito NOVO (decisão do líder 2026-07-17).** A carta agora **consome (remove) o status Expose do alvo** quando resolve. Diegese: você explorou a falha, e a falha **foi corrigida**. Nenhum outro exploit entra por aquela porta.

- **Por que mudou:** o risco antigo da carta era a **espera** (ela era LENTA via `async`). O `async` morreu (Iara é Óxido, Óxido compila, o cast é rápido). Um finalizador rápido que aproveita Expose de graça e **deixa o Expose de pé** não paga nada. O consumo é o **risco novo que substitui o risco da espera**: mesma tensão, honestidade técnica preservada.
- **Consequência de jogo:** o time tem que **escolher a hora**. Expose é buff de time (amplifica o dano de todos, §9). Queimar o Expose com o Exploit é ganho imediato × dano coletivo dos outros. Decisão real, não automática.
- **Interação:** Exploit continua **zero-engine** no lado do dano (usa o `multExpose` global), mas a remoção do status **é engine nova** (limpar um `StatusId` do alvo pós-resolve). Verificar se o `resolve_use_card` já tem primitiva de remoção (o `Decrypt` dispela buffs, mas Expose é debuff no alvo, canal diferente). Se não tiver: **item novo pro `backend-engineer`** (`consume_status` no record da comum), escopo pequeno, mesmo padrão data-driven do `SynergyStatus`. Vira pré-requisito de CARTAS-PRODUCAO.
- **Ordem obrigatória:** consumir **DEPOIS** de aplicar o multiplicador. Se consumir antes, a carta perde o próprio bônus (bug de ordem). Caso de teste explícito pro `qa-engineer`.

---

## Dante "Grid": torres e coberturas, família `Universal` (proposta, a ratificar pelo líder)

> **Estado: proposta do `lead-game-designer`, a ratificar pelo líder (item `D80`).** Nada nesta seção é canon. Os números de balance são `//PLAYTEST`; a velocidade não é (vale o quadro do topo: só o líder aprova, carta a carta). Base: decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 37): seis comuns de torres e coberturas, sem família elemental e fora da roda de fraquezas, como as especiais universais, no papel de fortificação da ficha (`docs/narrative/characters/dante-grid.md`), sem mexer na roda de cinco.

- **Família `Universal`:** já existe no enum de `combat.md` §17 (`multFraqueza` sempre 1.0, sem Fraco, Resistente nem Imune). Nenhum valor novo de enum.
- **Status:** o Dante não tem status de família. As seis usam só o Shield (utilitário, `combat.md` §9) e o Firewall aprovado pelo líder em 01/08/2026 (`proposta-mira-inimiga.md` §2.B; teto aprovado em `proposta-economia-comedimento.md` §8), se o líder aceitar hospedá-lo aqui.
- **Molde:** os seis arquétipos de `deck-mao-sistema.md` §8b, com os mesmos custos. Dois deles pressupõem status de família e mudam de função: o Golpe+status vira "a torre é o golpe" (como na Erynin-Infecção, em que a DoT é o golpe) e o Finalizador cobra a sinergia com a torre do próprio Dante, não com um status no alvo.
- **Nomes:** a tabela traz rótulos de trabalho, não nomes. Nome e frase pedagógica saem do `narrative-writer` (sintaxe real do Asmódico, com voz distinta da do Bento, que também usa Asmódico), e o líder lê antes de aprovar. Texto que chega ao jogador nasce com chave de i18n (GW-39).
- **Fora do alcance das seis:** nenhuma abre terminal, puzzle ou enigma, nem dá pista de solução (GW-38), e nenhum texto de carta antecipa o arco do personagem (`CHARS.md`, linha 32).

| Arquétipo do molde | Rótulo de trabalho | Mana | Power | Efeito | Intenção |
|---|---|---|---|---|---|
| Jab | `dante_jab` | 1 | 3 | (nenhum) | o disparo de mão: barato, sem condição |
| Golpe+status, aqui "a torre é o golpe" | `dante_torre` | 2 (o Object, +1, `combat.md` §8, já está dentro) | (n/a) | planta uma torre no alvo escolhido: 5 de dano fixo a cada fechamento de rodada, por 3 rodadas (15 no total) //PT | dano que trabalha sozinho; mesma mana e mesmo total da Erynin-Infecção (5 por tick, 3 ticks) |
| Assinatura | `dante_torre_pesada` | 3 (Object dentro) | (n/a) | torre de 8 por rodada, por 3 rodadas (24 no total) //PT; substitui a torre ativa | a torre cara; mesmo total da Erynin-Toxina |
| Status-puro, aqui cobertura de mira | `dante_firewall` | 2 //PT | 0 | Firewall (`DROP`): o membro da party escolhido sai da mira dos inimigos (peso 0) por 2 turnos do protegido //PT (o status conta os turnos de quem o carrega, `combat.md` §9; o estudo da mira usou 2 rodadas); com todos os vivos cobertos, a mira volta ao padrão; custo de bateria real (teto aprovado) | tirar da mira quem está para cair, quase sempre o Gus |
| Utilidade, aqui cobertura de grupo | `dante_cobertura` | 2 //PT | 0 | Shield 5 //PT em cada membro vivo da party (forma `Grupo`), por 2 turnos de cada um //PT | cobertura fina em todos ao mesmo tempo |
| Finalizador, aqui sinergia com a torre | `dante_desmonte` | 3 | 8 | resolve o próprio golpe sem bônus de sinergia e, se o lançador tem torre ativa, a torre descarrega de uma vez, no alvo do golpe, os disparos que lhe restavam, pela via de dano fixo do disparo da torre, e some //PT (decisão do líder de 22/12/2026) | rajada agora, em troca dos disparos que restavam |

**Como cada uma se separa do que já existe:**

| O que já existe | O que faz | O que muda no Dante |
|---|---|---|
| `Ondhesse-Blindagem` (Bento) | Shield num alvo, pool igual à Def do lançador (13 no Bento) | a cobertura do Dante põe pouco em todos (5 em cada); o Bento concentra muito em um. A escolha vira "concentro ou espalho" |
| Provocar (ação do Bento, o honeypot do F5) | puxa a mira para o Bento | o Firewall faz o inverso e tira um aliado da mira: "a mesma máquina com o sinal trocado" (`proposta-mira-inimiga.md` §2), dividida entre os dois defensores |
| Gadget Torre-Autômata (`cartas-technomagik.md` §7.1) | torre de 1 AP, uma vez por batalha, para qualquer personagem | a do Dante é carta: volta sempre que houver mana, tem a versão pesada e o finalizador que a cobra. O teto de 1 torre por dono vale para as duas fontes juntas |
| Gadget Escudo de Emergência | Shield instantâneo, uma vez por batalha, em si ou num aliado ao lado | a cobertura do Dante é carta de mana, repetível, e cobre o grupo inteiro |
| Expose (Iara) | aumenta o dano de carta que o alvo recebe | o disparo da torre não é `UseCard`, então o Expose não o multiplica (`combat.md` §9): as duas fantasias não se empilham |

**Velocidade (proposta para a aprovação do líder, carta a carta; não é `//PLAYTEST`):**

| Rótulo | Arquétipo | Vel | Motivo REAL |
|---|---|---|---|
| `dante_jab` | Jab | **R** | Asmódico monta, não compila: o mais rápido |
| `dante_torre` | Golpe+status (torre) | **R** | Asmódico monta |
| `dante_torre_pesada` | Assinatura | **R** | Asmódico monta |
| `dante_firewall` | Status-puro (cobertura de mira) | **R** | Asmódico monta |
| `dante_cobertura` | Utilidade (cobertura de grupo) | **R** | Asmódico monta |
| `dante_desmonte` | Finalizador | **R** | Asmódico monta. O risco é o setup (a torre plantada antes), não a espera |

A outra linguagem da ficha (`CHARS.md`, linha 32) também compila rápido, então a troca não muda nenhuma linha. Sem `async` e sem executor Pythia, não existe motivo real para uma lenta, e a régua proíbe inventar um (seção "MENTIRA PROIBIDA").

**Placar estendido, só se o líder aprovar as seis:** 19 + 6 = 25 rápidas e 11 lentas, em 36 cartas. O placar canônico (19/11 em 30) não muda com esta proposta.

**Riscos a medir (degeneração):**
1. **6R/0L, como o Criptográfico** (watchlist 4): mais um conjunto 100% confiável. Se dominar, o remédio é custo e Power, nunca velocidade.
2. **Torre mais Firewall no Gus:** a torre bate sozinha enquanto o Gus some da mira. Medir se a dupla vira jogada automática; o remédio é a bateria e a duração do Firewall, já previstas no teto aprovado.
3. **Cobertura mais Blindagem:** dois Shields no mesmo aliado. O estudo da mira mostrou que a defesa total trava a luta (`analise-mira-resultados.md`, Colateral 1). Medir a duração das lutas com as duas na mão.
4. **Desmonte:** medir se "desmonto agora ou deixo atirar" acontece de verdade ou se o jogador faz sempre o mesmo (o mesmo teste do Rimin-Exploit, watchlist 5). Plantar e desmontar no mesmo turno cabe nas três ações por vez (`combat.md` §3) quando a bateria paga as duas cartas, e entrega a torre inteira de uma vez: medir se essa sequência vira a jogada fixa.
5. **Torre contra o elite:** a torre passa pela Def 14, mas não ganha a fraqueza (família `Universal`). Contra o Daemon-Guard, uma carta elétrica de mana 2 do Gus ou do Cauã rende, em média, mais numa vez só do que a torre em três rodadas. Medir junto da decisão sobre o elite cair por carta.
6. **Passar para disparar:** só existe na variante T1b abaixo (disparo no turno do Dante). Na T1, que dispara por rodada, a porta fica fechada.

### Regra nova de combate: a torre (proposta, a ratificar pelo líder)

**Pede regra nova? Sim.** Três achados no canon:

1. O modificador Object (`combat.md` §8) cria uma entidade persistente com "comportamento próprio", e o próprio canon registra que nunca disse se essa entidade ganha turno no relógio de ação (`combat.md` §4.2, linha 241, pergunta que vai ao líder).
2. O tick de status (`combat.md` §9) age só sobre quem carrega o status, no começo do turno dele. A torre fica com o Dante e bate em outro ator.
3. A regra do CTO sobre ganchos (`combat.md` §4, linha 140): gancho de fim de rodada ou de turno de aliado só nasce quando uma carta do catálogo precisar dele, sem agendador genérico. A `dante_torre` é essa carta.

**T1 (recomendada): a torre dispara a cada fechamento de rodada, sem turno próprio.**

- **Não é ator:** sem `next_action_at`, sem HP e sem Def. Não entra na mira (§13.2), não conta para o fechamento da rodada (§4.2) e não entra no limite de atores por lado (§2), e os três ficam como estão.
- **Estado:** a torre vive no estado do combate como entidade do Dante, com alvo, dano por disparo e disparos restantes.
- **Momento:** dispara no fechamento de cada rodada desde o plantio, inclusive no da rodada em que foi plantada. O gatilho é a transição de domínio que fecha a rodada (`combat.md` §4.2, evento de domínio `round_closed`), não o `CombatBus`, que mora em `app/` (decisão técnica do CTO de 07/12/2026, "Saída das regras para a tela"); com que nome o evento chega ao barramento depende do acerto do §16 com o líder. É o gancho de fim de rodada que a regra do CTO prevê, como passo nomeado da torre, sem registro genérico de ganchos. Ordem no fechamento (decisão técnica do CTO de 22/12/2026, a ratificar pelo líder com a T1): os disparos das torres vêm primeiro entre os efeitos do passo 2 do §4.2, por id do dono, antes do que termina com a rodada (o Haste do T8) e do que avança com ela (a fase do Período); o disparo sai, assim, sob o ambiente da rodada que fechou. No terreno T5, a escala 1, 1, 2, 3, 5 segue o número de ordem do disparo desde o plantio, e não o `roundIndex`, então a ordem dos passos não a altera. Cada disparo passa pela checagem de fim de combate (§3), e, se a luta acabar, o resto do fechamento não roda.
- **Por que a rodada, e não o turno do Dante:** passar custa 0 AP e espera só o `PISO_DE_ESPERA`, cujo valor é decisão pendente do líder (§4, linhas 125 e 126). Com disparo no turno do Dante, plantar e passar entregaria os três disparos em poucos pisos, e um Stun que pagasse só o piso aceleraria a torre. A rodada só fecha quando todo ator vivo agiu (§4.2), então passar não a apressa, e o Stun no Dante não muda nada.
- **Dano:** fixo, pela mesma via do tick de Poison (§9, a Magnitude é o dano do tick): sem o Atk do Dante, sem Def e sem sorteio. O Shield do alvo absorve, como absorve qualquer dano, e a família `Universal` deixa a roda de fora. Sem sorteio, o §11 e a regra "o relógio não consome sorteio" (§4) não mudam.
- **Não é resolução atrasada** (§4, "Ação agendada"): a carta resolve na hora, plantando a torre, e os disparos não são pendências. Por isso o dano no Dante não cancela a torre (a regra da linha 137 vale só para pendência).
- **Duração:** conta rodadas (3 //PT), cai 1 a cada disparo, e a torre some no zero.
- **Teto:** 1 torre por dono, venha ela de carta ou do gadget Torre-Autômata. A nova substitui a velha, e os disparos que restavam se perdem.
- **Alvo:** o jogador escolhe ao plantar. Se o alvo sair da luta, a torre passa ao próximo inimigo a agir no relógio, com empate pelo id do ator e sem sorteio. Hoje isso não acontece, porque o encontro tem um inimigo só (`encontros-aleatorios.md`, grupo de 1 a 1).
- **Status no Dante:** Stun, Silence e Disrupt não tocam a torre, que não é turno nem carta do Dante. A resposta do inimigo é derrubar o Dante.
- **Dante incapacitado:** sai do relógio, e a torre sai com ele.
- **Decrypt:** a torre não é status, então o Decrypt não a remove.
- **Terreno T5, Solo Fértil Recursivo** (`combat.md` §18.4): a entidade Object plantada ali ganha +1 de duração e escala o efeito por rodada na sequência 1, 1, 2, 3, 5. A torre herda isso pelo número de ordem do disparo desde o plantio (decisão técnica do CTO de 22/12/2026, a ratificar pelo líder com a T1): enquanto ela dispara uma vez por fechamento, disparo e rodada coincidem, como o §18.4 escreve; na descarga do Finalizador, cada disparo restante leva o multiplicador do seu número de ordem, e não o da hora. A torre pesada recém-plantada no T5 descarrega até 8 × (1 + 1 + 2 + 3) = 56 //PLAYTEST.

**Alternativas:**

- **T1b, disparo no começo do turno do Dante:** o ritmo da torre segue a SPD do Dante, o que dá peso ao stat dele. Abre a porta do passe descrita acima; para fechá-la, pede uma trava (sem disparo depois de turno com 0 AP) e um braço "planta e passa" na medição.
- **T3, a torre de vigília:** dispara no `TurnStart` do alvo, logo antes de ele agir, no mesmo ponto em que os status dele já fazem tick (§9). É barata e fecha a porta do passe, mas o ritmo passa a ser a SPD do inimigo, e a torre vira, na prática, um Poison com outro nome, encostando no Bioquímico.
- **T2, a torre como ator:** turno próprio, HP, e o inimigo pode mirá-la. É a mais rica (o inimigo pode derrubar a torre), mas abre a pergunta da linha 241 (ator que entra no meio da rodada), o limite de 1 a 4 atores por lado, os pesos da mira e o `IntentPreview`. Motor e TDD bem maiores.

**Sub-questões, com a resposta recomendada primeiro:**

- Fórmula do disparo: dano fixo, sem sorteio; ou a fórmula do §11, que consome sorteio e põe um passo novo na ordem de consumo do §11; ou a subtrativa `max(1, X - Def)`, que contra a Def 14 do elite dá 1 e anula o dano da torre.
- Primeiro disparo: já no fechamento da rodada do plantio; ou só no da rodada seguinte.
- A regra vale também para os gadgets de Object (Torre-Autômata e Drone-Vigia): sim, uma regra só; ou só para o Dante.
- Shield sobre Shield (a cobertura num aliado que já tem a Blindagem): o pool soma (`StackRule` `StackMagnitude`), e o risco de turtle fica no item 3 dos riscos; ou fica só o maior, o que pede regra de acúmulo que o enum de `StackRule` não tem.

**O que muda no canon se o líder ratificar T1** (o texto entra só depois da ratificação; esta proposta não edita seção protegida):

- `combat.md` §8, na linha do Object: quando a entidade age;
- `combat.md` §4.2: o fechamento de rodada ganha um consumidor (a torre), e a pergunta da linha 241 ganha a resposta (a entidade de Object não entra no relógio);
- `combat.md` §16: o evento do disparo no bus, para o log e o número na tela (seção protegida, espera a ratificação);
- `combat.md` §18.4, no T5: ganha uma frase dizendo que, na torre, a escala segue o número de ordem do disparo, o que cobre a descarga do Finalizador;
- `combat.md` §11 não muda com o dano fixo nem com a descarga do Finalizador (decisão do líder de 22/12/2026); mudaria só se o líder escolher a fórmula do §11 para a torre.

**Motor (descrito, sem código):**

- o gancho da torre no fechamento de rodada, que é o único sistema novo;
- o disparo devolve o evento de domínio `tower_fired` (dono, alvo, dano, disparos restantes) entre os eventos da transição, para o log e o número na tela, um evento por disparo, também na descarga, em que N disparos dão N eventos em sequência na mesma transição, com os disparos restantes descendo até zero (decisão técnica do CTO de 22/12/2026, a ratificar pelo líder com a T1); o nome dele no barramento espera o §16, como já diz a lista "O que muda no canon";
- a leitura da torre pelo Finalizador (decisão técnica do CTO de 22/12/2026, a ratificar pelo líder): a torre lida é a do lançador, de carta ou do gadget Torre-Autômata, sem o motor saber que é o Dante; a leitura é feita uma vez, no estado do lançador no começo da resolução da carta; a torre sai no fim da resolução, também quando o canal do golpe é FALHA, porque quem consome é a resolução e não o dano; carta que não resolve (Silence) não consome nada; sem torre ativa, a carta resolve sem descarga e sem consumo. A cobrança é a descarga (decisão do líder de 22/12/2026, `docs/decisoes-do-lider.md`): a torre dispara de uma vez, no alvo do golpe, os disparos que lhe restavam, pela via de dano fixo do disparo da torre, que não é `UseCard`; o §11 não muda, e nem o `multSynergy` nem o Expose entram na descarga. Ordem da resolução (decisão técnica do CTO de 22/12/2026, a ratificar pelo líder com a T1): lê a torre; resolve o golpe, com o sorteio de canal e a checagem de fim de combate (§3); descarrega um disparo por vez, pelo número de ordem, cada um com a checagem de fim de combate; consome a torre. O golpe vem antes para que o consumo de sorteio da carta não dependa da torre. A descarga ocorre também quando o canal do golpe é FALHA, porque não passa pelo sorteio, e a imunidade não se aplica, porque a carta é `Universal`, sem Imune. Se o golpe mata o alvo, no escopo atual de um inimigo por luta a checagem de fim de combate encerra a luta e a descarga não roda; com grupo de inimigos, se os disparos restantes vão ao próximo inimigo a agir ou se perdem é decisão pendente do líder (item 10 abaixo). Fora do terreno T5, a torre pesada recém-plantada descarrega até 24 de uma vez, a medir com `//PLAYTEST`;
- o dado de mira que o Firewall lê: é o status `Firewall` (`combat.md` §9, §13.2 e §17, decisão técnica do CTO de 22/12/2026, a ratificar pelo líder), que nasce do F6 aprovado e não do Dante; a `dante_firewall` só o aplica.

---

## Valores de combate que faltam (proposta, a ratificar pelo líder, statline por statline)

> **Estado: proposta do `lead-game-designer` (item `D80`), pelo procedimento do CPO de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 87).** Todos os números desta seção são `//PLAYTEST`. Ficam em linhas seladas na tabela de parâmetros de `combat.md` §17 ("Stats de referência do encontro"). O data-scientist mede por simulação, com critério assinado pelo líder antes de rodar, e o líder ratifica cada statline. Nada vira definitivo antes de combate jogável.

### As regras já fixadas que prendem os números

| Stat | Regra fixada | Fonte | O que sobra |
|---|---|---|---|
| HP | o Gus tem o menor HP da party; os companheiros ficam no par, 55, e o líder recusou HP maior para o Bento | `combat.md` §17, a Obs. da tabela e a nota do Bento | 55 para os três: entre 34 e 55 não existe número de Fibonacci |
| Def | a Def 13 do Bento é a maior da party, por desenho | nota do Bento | até 12; em Fibonacci, 5 ou 8 |
| SPD | a SPD 5 do Bento é a menor da party | nota do Bento | acima de 5; em Fibonacci, 8 ou 13 |
| Atk | Atk 10 ou mais muda o golpe básico contra a Def 8 do Sentinela-Bit em relação à série medida | nota do Bento | até 9 mantém o 1 da série; em Fibonacci, 5 ou 8 |

Regra de desenho desta proposta (não é canon): companheiro de kit quase todo rápido fica abaixo da SPD 9 do Gus. O Cauã passa o Gus (13) porque o kit dele é quase todo lento (5L/1R). Com isso e com as linhas acima, a SPD dos três sai 8.

### Statlines propostas

| Personagem | HP | Atk | Def | SPD | Por quê |
|---|---|---|---|---|---|
| Iara "Lumen" Koslov (Criptográfico) | 55 | 8 | 5 | 8 | Atk 8: o kit tem dano de carta de verdade (Rimin-Brecha 5, Rimin-Exploit 8). Def 5: o golpe do trash nela é 7, igual ao do Gus, o que espalha o risco que hoje mora só no Gus (`analise-mira-resultados.md`, Colateral 7). SPD 8: pela regra acima; as seis dela são rápidas (6R/0L), e SPD 13 somaria uma segunda fonte de tempo (watchlist 4) |
| Linda "Siren" Neumann (Sônico) | 55 | 5 | 5 | 8 | Atk 5: o valor dela é controle, não dano (o líder baixou o Jab dela de 3 para 2 em 02/09/2026). Def 5: espalha o risco, como na Iara. SPD 8: pela regra acima; com 8 o controle dela já alcança cada turno do Sentinela-Bit (também 8) |
| Dante "Grid" Alencar (cartas `Universal`) | 55 | 5 | 8 | 8 | Atk 5: o dano dele mora na torre, que não usa Atk. Def 8: fortificação, abaixo do 13 do Bento, que é o tanque. SPD 8: pela regra acima; com a torre disparando por rodada (T1), a SPD dele decide quantas vezes ele planta, troca de torre e cobre, não o ritmo da torre (na T1b, decidiria) |

Golpe básico dos três contra a Def 8 do Sentinela-Bit: `max(1, 5-8) = 1` e `max(1, 8-8) = 1`, o mesmo 1 da série medida. O Sentinela-Bit (Atk 12) bate 7 na Def 5 e 4 na Def 8.

### Ataque do Daemon-Guard

- **Proposta: 21** `//PLAYTEST`. **Braço a medir: 13.**
- O 18 antigo era `//SIM` e só rodou no braço elite, que a Fase A mostrou ser artefato de medição: o bot sem carta, contra a Def 14, tira 1 por golpe (`analise-pacing-fase-a.md` §5). Ir para Fibonacci não perde dado válido.
- **Com 13**, o golpe no Bento (Def 13) cai no piso, 1, e na Jaci (Def 10) é 3: o elite não arranha o tanque, e a Def do Bento deixa de pesar contra ele.
- **Com 21**, o golpe é 16 no Gus, na Iara e na Linda, 13 no Cauã e no Dante, 11 na Jaci e 8 no Bento: a Def continua pesando, e o tanque toma metade do que o Gus toma. Três golpes derrubam o Gus (HP 34).
- No VS o elite tem 1 AP (`combat.md` §13.1). Com os 2 AP da regra de desenho, o número tem de ser medido de novo, como a Fase A já diz do AP 2.

### Velocidade dos inimigos

- **Sentinela-Bit: 8** `//PLAYTEST`. É o valor `//SIM` com que o trash aprovado (HP 33, Atk 12) foi medido (`proposta-protocolo-simulacao-pacing.md`, linhas 224 e 444); trocá-lo desfaria em silêncio uma statline medida. Já está em Fibonacci.
- **Daemon-Guard: 8** `//PLAYTEST`. **Braço a medir: 13.** O 10 antigo era `//SIM` e só rodou no braço que deu artefato. Com 8, o elite anda no ritmo do trash, e a pressão dele fica no Atk, no HP 144, na Def 14 e nos 2 AP da regra de desenho; SPD alta empilharia uma terceira fonte. O braço 13 testa o contrário: no VS, com 1 AP, a SPD 13 dá no tempo a pressão que os 2 AP dariam por turno.

### Proposta de pré-registro (a assinar pelo líder antes de rodar)

Até a assinatura, isto não é pré-registro. A regra é do próprio protocolo (`proposta-protocolo-simulacao-pacing.md`, item 9, linhas 544 a 547): rodada nova, com cenário novo, pede pré-registro novo, assinado antes do dado.

- **Faixas herdadas, sem mudança:** as do líder de 01/08/2026 (mesmo arquivo, linhas 3 a 12): vitória no trash entre 90% e 97%, quedas do Gus no trash entre 8% e 12%; vitória no elite entre 55% e 80%, quedas do Gus no elite entre 30% e 40%; N de 240.000 por ponto; MCID de 5 pontos percentuais ou 0,5 rodada. Mais o portão de duração do líder, pré-registrado em 03/08/2026 (`analise-pacing-fase-a-bis-20260810.md`, linha 32): mediana da duração entre 3 e 5 rodadas e pelo menos 60% das lutas na janela.
- **Cenário:** o encontro de referência (Sentinela-Bit HP 33, Atk 12, Def 8, SPD 8), com a party Gus, Cauã e o companheiro novo no terceiro lugar, comparada às séries já medidas (Jaci e Bento no terceiro lugar).
- **Grade:** por personagem, Atk 5 e 8 contra Def 5 e 8 (quatro células, SPD 8), mais o braço de SPD 13 da Iara. No Dante, mais os braços da torre: dano por disparo das duas torres no ponto proposto (5 e 8) e um degrau abaixo na régua (3 e 5), com duração de 3 rodadas; se o líder escolher a T1b, mais o braço "planta e passa".
- **Métricas novas, com a faixa a fixar pelo líder antes de rodar:** quedas por companheiro (a Jaci não caiu em nenhum dos 42 cenários do estudo da mira, e companheiro indestrutível tira a tensão, Colateral 7) e a parte do dano do Dante que sai da torre.
- **O que trava a medição:**
  1. o harness de lote do item `D14`;
  2. no braço do Dante, a regra da torre ratificada e implementada no harness, com a política de uso da torre pré-registrada;
  3. o bot atual dá ataque básico e no máximo uma carta de alvo único (`analise-pacing-fase-a.md` §5), então o Expose da Iara e o controle da Linda não aparecem: sem bot que jogue carta, o braço mede só HP, Def e golpe básico, e o resultado tem de dizer isso;
  4. os braços do elite (Atk e SPD do Daemon-Guard) esperam o bot que joga carta e a decisão do líder sobre o elite cair por carta (`analise-pacing-fase-a.md` §5, itens 1 e 2).

### Decisões que esta proposta pede ao líder (a recomendada primeiro)

1. Regra da torre: T1, disparo a cada fechamento de rodada; T1b, disparo no começo do turno do Dante, com trava contra o passe; T3, disparo no começo do turno do alvo; T2, torre como ator.
2. Fórmula do disparo: dano fixo sem sorteio; fórmula do §11; subtrativa.
3. Firewall como a cobertura de mira do Dante: sim, e o F6 aprovado ganha dono; não, e no lugar entra uma barricada (Slow 2 no inimigo por 2 turnos dele, `//PLAYTEST`, sem motor novo), com o F6 ainda sem dono.
4. Velocidade das seis: R em todas, carta a carta.
5. A coleção do Gus alcança as seis do Dante: não, elas são o conjunto do Dante; sim, como as famílias que o Gus já cruza (com sim, o teto de 1 torre por dono deixa o Gus ter uma segunda torre de carta na luta).
6. A regra da torre vale para os gadgets de Object: sim, uma regra só; não, só para o Dante.
7. Cada statline (Iara, Linda, Dante, Atk e SPD do Daemon-Guard, SPD do Sentinela-Bit), e a proposta de pré-registro acima.
8. O elite cair por carta (decisão já pedida pela Fase A): sem ela, a medição do elite não roda.
9. Como o Finalizador cobra a torre: decidida pelo líder em 22/12/2026, com a descarga dos disparos que restavam (`docs/decisoes-do-lider.md`, entrada de 22/12/2026 23:35).
10. Descarga com o alvo do golpe morto e outro inimigo vivo (só com grupo de inimigos): os disparos restantes vão ao próximo inimigo a agir, pela regra do alvo da torre; ou se perdem.

---

## NOMES + frases pedagógicas (aprovado pelo líder 2026-07-16; SUPERA os provisórios das tabelas acima)

Cada carta = **sintaxe real da linguagem-âncora do dono** + uma frase que ensina um conceito de programação de leve (público 11+). Voz consistente por família. (`narrative-writer`; sem latim bíblico no Bento, compliance religião real.)

**⚡ Elétrico / Cauã (Pythia):** `zap()` · `except Choque:` · `import fulgor` · `sleep(1)` · `yield mais()` · `finally: fulmina()`
**🧪 Bioquímico / Jaci (Pythia):** `self.picar()` · `for tick in praga:` · `class Epidemia:` · `self.def -= 4` · `self.hp += cura` · `if infectado: dano *= 1.4`
**🔊 Sônico / Linda (Óxido):** `&eco` · `&mut ruido` · `panic!("eco")` · `borrow_conflitante()` · `mutex.lock()` · `unwrap()`
**🔐 Criptográfico / Iara (Óxido):** `Some(golpe)` · `dbg!(alvo)` · `#[derive(Debug)]` · `pub alvo` · `drop(alvo)` · `Ok(dano)`
**💥 Cinético / Bento (Asmódico):** `MOV.golpe` · `PUSH.impacto` · `PUSH.multiplex` · `SUB.custodia` · `CALL.tutela` · `HLT.ultima`

(Frases pedagógicas completas no relatório do `narrative-writer`, a canonizar 1:1 quando produzir o doc de conteúdo final.) Flags: 3 nomes longos (`#[derive(Debug)]`, `borrow_conflitante()`, `mutex.lock()`) podem pedir fonte menor/2 linhas na moldura (art-director); nome exibido vs slug interno = decisão de impl.

## VELOCIDADE (compilada/rápida × interpretada/lenta): CANON, líder, carta a carta, 2026-07-17

### A régua-lei: conjurar = compilar + executar

O jogo **já mostra isso na tela**. A fase de cast da carta rápida é, verbatim (`combat-flavor.md` §1):

```
> compilando...   > linkando...   -> EXEC
```

A velocidade **não é uma regra imposta por cima da lore**. Ela é a **consequência aritmética** do que o jogo já afirma que acontece: se conjurar é compilar e executar, então **quanto custa compilar é quanto demora conjurar**. A velocidade de cada carta CAI DELA SOZINHA, sem inventar nada e **sem mentir em nenhum ponto**.

| Linguagem | O que acontece de verdade ao conjurar | Velocidade |
|---|---|---|
| **Asmódico** (Assembly) | **Não compila. Monta.** Já é código de máquina, só traduz símbolo pra opcode | **O MAIS RÁPIDO** |
| **C-Arcane** (Gus) | **Compila rápido.** É a fama real do C, e é merecida | **RÁPIDO** (o ponto doce) |
| **Óxido** (Rust) | Compila **devagar**: borrow checker + monomorfização + LLVM. E **`async` é o pior caso notório** | **RÁPIDO** no simples, **LENTO** no `async` |
| **Pythia** (Python) | **Não compila. Interpreta em runtime**, linha a linha, toda vez | **LENTO** |

### As duas exceções honestas (que PROVAM a regra, não furam)

**1. Pythia rápida quando GENUINAMENTE COMPILA.** Não é "a carta é especial". É que **naquele caso específico o Python compila de verdade**:

- **`@jit` (Numba/PyPy) compila mesmo.** Vira código de máquina. Não é metáfora, é o que a ferramenta faz.
- **Builtin do CPython É escrito em C.** Roda rápido porque **não é Python rodando**, é C compilado embaixo do capô (é o fato da A1/A2 dos apartes do Gus: *"tem um C-Arcane ali embaixo fazendo o trabalho pesado"*).

Repare no que isso faz: a Pythia só fica rápida **quando para de ser interpretada**. Isso **PROVA a tese do Gus** com muito mais força do que uma exceção furada proveria. Toda vez que a Pythia é rápida, é porque compilou.

**2. Híbrido: a lerdeza vem da parte interpretada.** Se o cast é Asmódico mas o **executor final é Pythia**, a carta é **LENTA**, e **a culpa é do Python, não do Assembly**. O Assembly fez a parte dele em nanossegundos e ficou esperando o interpretador. É o caso único da `Ondha-Fratura`.

### 🚫 MENTIRA PROIBIDA (regra inegociável)

> **"Não minta JAMAIS para uma criança."**

**NUNCA afirmar, em nome nenhum, em frase de cast nenhuma, em aparte nenhum:**

- ❌ que interpretado é rápido
- ❌ que compilado é lento **por ser compilado**

Ambas são falsas e este doc existe porque foram ditas uma vez. Um agente que precisar de uma carta lenta numa família compilada **não inventa um hook**: ele acha o **motivo real** (o `async` do Rust é lento de verdade; o executor Pythia do híbrido é lento de verdade) ou **não faz a carta lenta**.

Isto é irmão da régua dos apartes (`gus-apartes-c-arcane.md`): **fato é proibido de ser falso, juízo é livre.** O Gus pode achar o Óxido feio. Ele não pode dizer que interpretado é rápido.

### As 30 cartas: velocidade FINAL (CANON, aprovada carta a carta)

`R` = rápida/compilada (`> compilando... > linkando... -> EXEC`, falha em `ERRO DE COMPILAÇÃO`)
`L` = lenta/interpretada (`> parse: montando AST... > interpretando... -> EVAL`, falha em `RUNTIME ERROR`)

#### ⚡ Elétrico / Cauã (Pythia): **5L / 1R**

| Carta | Arquétipo | Vel | Motivo REAL |
|---|---|---|---|
| Tavusa-Pulso | Jab | **L** | Pythia interpreta. **O REPL não salva** (REPL continua interpretado) |
| Tavusa-Choque | Golpe+status | **L** | Pythia interpreta |
| Tavusa-Arco | Assinatura | **R** | **`@jit` compila de verdade** (função mais quente do Cauã) |
| Tavusa-Trava | Status-puro | **L** | Pythia interpreta |
| Tavusa-Overclock | Utilidade | **L** | Pythia interpreta |
| Tavusa-Fulminante | Finalizador | **L** | Pythia interpreta |

#### 🧪 Bioquímico / Jaci (Pythia): **4L / 2R**

| Carta | Arquétipo | Vel | Motivo REAL |
|---|---|---|---|
| Erynin-Espinho | Jab | **R** | **Builtin do CPython é C compilado** (não é Python rodando) |
| Erynin-Infecção | Golpe+status | **L** | Pythia interpreta |
| Erynin-Toxina | Assinatura | **L** | Pythia interpreta |
| Erynin-Ferrugem | Status-puro | **L** | Pythia interpreta |
| Sylvesse-Religação | Utilidade (CURA) | **R** | **`@jit(nogil=True)` compila de verdade** |
| Erynin-Epidemia | Finalizador | **L** | Pythia interpreta |

#### 🔊 Sônico / Linda (Óxido): **5R / 1L**

| Carta | Arquétipo | Vel | Motivo REAL |
|---|---|---|---|
| Lhinin-Estalo | Jab | **R** | Óxido compila. Rust simples é rápido |
| Lhinin-Ruído | Golpe+status | **R** | Óxido compila |
| Lhinin-Onda | Assinatura | **R** | Óxido compila |
| Lhinin-Estático | Status-puro | **R** | Óxido compila |
| Lhinin-Silêncio | Utilidade | **R** | Óxido compila |
| Lhinin-Ressonância | Finalizador | **L** | **`async` em Rust é o pior caso real de tempo de compilação** |

#### 💥 Cinético / Bento (Asmódico): **5R / 1L**

| Carta | Arquétipo | Vel | Motivo REAL |
|---|---|---|---|
| Ondha-Impacto | Jab | **R** | Asmódico **monta**, não compila. O mais rápido |
| Ondha-Empurrão | Golpe+status | **R** | Asmódico monta |
| Ondha-Terremoto | Assinatura | **R** | Asmódico monta |
| Ondha-Fratura | Status-puro | **L** | **HÍBRIDO: cast Asmódico, executor final Pythia.** A culpa é do Python |
| Ondhesse-Blindagem | Utilidade | **R** | Asmódico monta |
| Ondha-Colapso | Finalizador | **R** | Asmódico monta. **O risco é o SETUP, não a espera** |

#### 🔐 Criptográfico / Iara (Óxido): **6R / 0L**

| Carta | Arquétipo | Vel | Motivo REAL |
|---|---|---|---|
| Rimin-Sonda | Jab | **R** | Óxido compila |
| Rimin-Brecha | Golpe+status | **R** | Óxido compila |
| Rimin-Backdoor | Assinatura | **R** | Óxido compila |
| Rimin-Vulnerabilidade | Status-puro | **R** | Óxido compila |
| Rimin-Decrypt | Utilidade | **R** | Óxido compila |
| Rimin-Exploit | Finalizador | **R** | Óxido compila (nada de `async`). **Risco = consome o Expose** |

### PLACAR FINAL: **19 rápidas / 11 lentas**

| Família | Dono | Linguagem | R | L |
|---|---|---|---|---|
| Elétrico | Cauã | Pythia | 1 | **5** |
| Bioquímico | Jaci | Pythia | 2 | **4** |
| Sônico | Linda | Óxido | **5** | 1 |
| Cinético | Bento | Asmódico | **5** | 1 |
| Criptográfico | Iara | Óxido | **6** | 0 |
| **TOTAL** | | | **19** | **11** |

Conferido: 1+2+5+5+6 = **19 R**. 5+4+1+1+0 = **11 L**. Soma = **30**. ✅

**Leitura de design:** o eixo agora é **legível de olho**. As duas famílias Pythia carregam quase toda a lerdeza (9 das 11 lentas); as três compiladas somam 2 lentas, e cada uma tem um **motivo real e nomeável** (`async` do Rust; executor Pythia do híbrido). O jogador aprende o eixo **jogando**, sem ninguém explicar, e o que ele aprende é **verdade**.

### O que é `//PLAYTEST` aqui (e o que NÃO é)

**NÃO é `//PLAYTEST` (canon pétreo, só o líder muda):**
- ❌ A velocidade de qualquer uma das 30
- ❌ A régua-lei (conjurar = compilar + executar)
- ❌ As duas exceções honestas e seu formato
- ❌ A proibição de mentir

**É `//PLAYTEST` (afinável livremente no N=3):**
- ✅ **Quantas casas** na fila CTB a lenta anda (por carta? fixo? `cardSpeedMult` do ActionClock, `ADR-017`)
- ✅ **Quanto** a lenta ganha de potência/flexibilidade em troca da espera
- ✅ O que a **interrupção** faz (cancela e perde AP/mana? atrasa? reduz potência?)
- ✅ **Power / mana / duração de status** de qualquer carta
- ✅ O `+40%` do `SynergyStatus`

**Se o N=3 disser "o Cauã é frustrante, tudo dele é lento":** o remédio é **compensar** (mais Power, mais flexibilidade, menos casas de espera), **nunca** inverter a velocidade. A lerdeza da Pythia é o conceito, não o bug. É exatamente o que o líder quer que o jogador SINTA.

### Watchlist N=3 (consequências reais a medir)

1. **Cauã 5L/1R = o mais afetado.** Um Striker cujo jab é lento é uma proposta de jogo incomum. **É intencional** (ver o aparte da Pulso). Medir frustração vs graça. Se doer: compensar em Power/casas de espera, **jamais** em velocidade.
2. **CC lenta (Tavusa-Trava, Stun):** a régua-mestre VELHA mandava "CC = rápida sempre, senão chega tarde e é carta desperdiçada". A régua-lei nova **derruba isso**, e o líder aceitou o custo: um Stun que chega tarde é **exatamente a lição** de que interpretado te trai na hora H. Vigiar se whiffa demais; remédio = duração do Stun ou casas de espera.
3. **Tavusa-Overclock lento (recarga de recurso):** recurso que chega tarde vale menos. Mesmo raciocínio, mesmo remédio.
4. **Cripto 6R/0L = a família 100% confiável.** Verificar se vira escolha automática. Se dominar, o remédio é o **custo** (mana/Power), não injetar uma lenta artificial.
5. **Rimin-Exploit consumindo Expose:** medir se a decisão "queimo ou guardo" acontece de verdade ou se o jogador queima sempre no automático.
6. **Golpe+status** (5/5 no custo 2) pode acusar monotonia. Herdado da watchlist anterior, segue válido.

### 💡 Insight de design a registrar: o Finalizador nunca precisou do risco da espera

A versão velha desenhou o arquétipo **Finalizador = LENTA sempre**, com a justificativa "o risk/reward É apostar que o SynergyStatus segue de pé".

**Isso está errado por dois motivos independentes:**

1. **É ilegal nas famílias compiladas.** Pra fazer o finalizador do Bento (Asmódico, o mais rápido que existe) ser lento, foi preciso **inventar um hook** ("vetor de interrupção") cujo efeito líquido era **fazer Assembly parecer lento**. O líder pegou isso e criticou com razão. O arquétipo estava **forçando a mentira**: a regra "finalizador é lento" colidiu com a régua-lei, e em vez de o arquétipo ceder, a verdade cedeu. Foi essa a mecânica exata do erro.

2. **O risco já existia, no lugar certo.** O custo real do finalizador **sempre foi o SETUP**: você gastou **turnos e cartas** aplicando o status-gatilho antes de poder jogá-lo. Esse é o preço, e ele é pago **antes**. A espera era um **segundo imposto** cobrado em cima de um investimento já feito. Redundante, não elegante.

**A conclusão vira design, não desculpa:**

> **Finalizador rápido = cobra a aposta COM confiabilidade = a tese do Gus.**
> Compilado é melhor porque **ENTREGA**. Você investiu o setup, e o compilado **honra o investimento**. O interpretado te faz investir E esperar E ainda pode falhar.

O `Ondha-Colapso` rápido não é o Bento ficando forte demais: é o jogo **ensinando o eixo** no momento mais emocionante do combate. E repare no fecho: o finalizador do Cauã (`Tavusa-Fulminante`) **continua lento**, porque Pythia. Mesmo arquétipo, mesma função, velocidades opostas, e a diferença é **só a linguagem**. Isso é o eixo se explicando sozinho, sem uma linha de exposição.

**Regra derivada (aplicar às ESPECIAIS/SUPER também):** nenhum arquétipo dita velocidade. **A linguagem dita.** O arquétipo dita **custo, Power e condição**. Se um arquétipo futuro "precisar" ser lento numa família compilada, o arquétipo está errado, não a régua.

## Riscos a vigiar no N=3 (do parecer do lead-game-designer)
1. **"Golpe+status" (mana2/power5+status) pode dominar** sobre "dano puro" e "status-puro" no mesmo custo. A defesa é a economia de AP (1 carta=1 AP vs 2 cartas=2 AP de um pool de 3). Medir taxa de escolha; se dominar, baixar o Power do combo (5→3).
2. **Bioquímico pode parecer fraco em combate curto** (DoT só entrega em 3 turnos). Comparar DPS-efetivo vs as 4.
3. **Criptográfico depende de sinergia de time** (Expose amplifica o dano de todos). Verificar se o jogador solo/IA explora.

## Pendências
- **Naming** das 30 (narrative-writer; voz do mundo; líder lê antes de aprovar), cruza com a frente LINGUAGENS-COMICAS-DISPUTAS (Pythia/Óxido/Asmódico/C-Arcane).
- **Frases pedagógicas** por carta (didática) + VFX, dentro de CARTAS-PRODUCAO.
- **`consume_status` pro Rimin-Exploit** (efeito novo do líder 2026-07-17): checar se o `resolve_use_card` já remove `StatusId` do alvo; se não, item pro `backend-engineer` (escopo pequeno, data-driven). Pré-req de CARTAS-PRODUCAO.
- **Pendência:** a tabela de convenção diegética de `gus-apartes-c-arcane.md` ainda diz `C-Arcane | C / C++`, desalinhada com `combat-flavor.md` §2 (`C-Arcane = C`, `C-Arcane Major = C++`). **Não corrigido de propósito:** aquele doc é canon aprovado frase a frase pelo líder e exige nova autorização explícita dele antes de qualquer mudança. **Pedir autorização** (edição de 1 célula, não afeta velocidade nem nenhum aparte: C e C++ compilam, ambos rápidos).

## Engine (CARTAS-COMUNS-ENGINE, descrita como FEITO 2026-07-16, `backend-engineer`, TDD + gêmeo preview<->real)

> ⚠️ **Não verificado contra código.** Toda esta seção descreve uma implementação
> (wiring, arquivos de teste, contagem de casos e assertions) contra código-fonte que
> não existe neste projeto. O código deste projeto nasce do zero (GODS_LAWS.md,
> GW-01), e os arquivos que a redação original citava (`combat_state_machine.cpp`,
> `combat_records.hpp`, `combat_actor.cpp`, `cartas_comuns_engine_test.cpp`) não
> existem. A especificação de comportamento abaixo (regras, fórmulas, nomes de campo)
> continua válida como descrição de intenção; revalidar contra código quando houver
> implementação real.

- **SynergyStatus (Finalizador Opção A):** `Card::synergy_statuses`/`synergy_percent` generaliza o `multExpose` (`combat.md` §9/§11) pra qualquer `StatusId`; +40% fixo (`//PLAYTEST`, data-driven, sem hardcode) quando ≥1 status da lista está presente no alvo, sem stack por-status. Wiring descrito em `resolve_use_card`/`estimate_card_damage` (`combat_state_machine.cpp`), campos em `Card` (`combat_records.hpp`). Log diegético `[SINERGIA: alvo vulnerável, dano +N%]`. Paridade com Quantum-Lock/Planck (degraus sobre a base já amplificada) descrita, não medida.
- **Recarga de AP/mana (Elétrico-utilidade "Tavus-Overclock"):** `Card::restore_ap`/`restore_mana`; trava 1×/turno (`CombatActor::overclock_used()`, resetada no refresh de `TurnStart`, `combat_actor.cpp`); custo sempre pago antes; Silence bloqueia; log de sucesso e de bloqueio.
- Testes descritos pela redação original: `cartas_comuns_engine_test.cpp` (16 casos, 51 assertions): sinergia (dispara/ausente/não-stack/gêmeo extremos/gêmeo crítico/contagem RNG/interação Planck/log), recarga (persistência do bônus de AP/clamp de mana/reset da trava/1ª e 2ª jogada/reset no turno seguinte/custo pago antes/Silence).
- Status: 🔍 Pendente verificação (item CARTAS-COMUNS-ENGINE do TODO.md). Pré-requisito da impl das 30 comuns (CARTAS-PRODUCAO) cumprido, segundo a redação original.

---

## Re-voz das cartas de velocidade notável (REESCRITA 2026-07-17, pós-decisão do líder)

> Das 8 cartas originalmente marcadas como exceção de velocidade, **5 têm a velocidade natural da linguagem do dono** (não são mais exceção) e **3 hooks foram descartados por serem falsos**. Restam **3 exceções genuínas** — ver "Placar" e seções abaixo.

**De 8 exceções para 3.** Só sobrou "exceção" onde a Pythia é rápida, e **essas três não são exceção de verdade**: são os três casos em que **a Pythia genuinamente compila**. Elas não furam a regra, elas **provam** a regra.

### Placar da correção

| Carta | Antes | Agora | O que aconteceu com o hook |
|---|---|---|---|
| Tavusa-Arco | exceção R | **R, exceção honesta** | ✅ **SOBREVIVE.** `@jit` compila de verdade |
| Erynin-Espinho | exceção R | **R, exceção honesta** | ✅ **SOBREVIVE.** Builtin do CPython é C |
| Sylvesse-Religação | exceção R | **R, exceção honesta** | ✅ **SOBREVIVE.** `@jit(nogil=True)` compila de verdade |
| Tavusa-Pulso | exceção R | **L, regra pura** | ❌ **HOOK MORTO.** "REPL é rápido" era **FALSO**: o REPL continua interpretado |
| Rimin-Exploit | exceção L | **R, regra pura** | ❌ **HOOK MORTO.** O `async` sai. Risco novo = consome o Expose |
| Ondha-Colapso | exceção L | **R, regra pura** | ❌ **HOOK MORTO.** O vetor de interrupção fazia **Assembly parecer lento** |
| Lhinin-Ressonância | exceção L | **L, motivo NOVO** | 🔄 Continua lenta. Não é mais "o eco viaja": é `async` de Rust |
| Ondha-Fratura | exceção L | **L, motivo NOVO** | 🔄 Continua lenta. Agora é **HÍBRIDO** (executor Pythia) |

Convenção: `frase de cast` = o texto técnico da tela de conjuração (registro dev completo, `combat-flavor.md` §1). **Todos os nomes mantidos** (nenhum precisou mudar). Nenhuma carta muda de linguagem-âncora nem de família.

---

### ✅ As 3 exceções que SOBREVIVEM (Pythia rápida PORQUE compila)

#### 1. Tavusa-Arco (Cauã, Elétrico, Assinatura): **RÁPIDA**

- **Frase de cast:** `@jit` seguido de `def arco(): fulgor.disparar()`
- **Motivo real:** JIT (Numba/PyPy) **recompila pra código de máquina** uma função "quente", chamada muitas vezes. Não é metáfora: a ferramenta compila.
- **Por que fecha:** a assinatura de um personagem é, por definição, o golpe **mais treinado** dele. É A função mais quente do repertório do Cauã, então já está compilada quando o jogador a usa. E repare: ela é rápida **exatamente na medida em que deixou de ser Python**.
- **Nome:** "Arco" (arco voltaico, carga que acumula e descarrega) combina com algo que esquentou até virar caminho direto.

#### 2. Erynin-Espinho (Jaci, Bioquímico, Jab): **RÁPIDA**

- **Frase de cast:** `self.picar()`, com marca visual de **builtin** (mono verde, ícone C) em vez de `def` (mono branco, ícone Pythia) na moldura.
- **Motivo real:** builtins do CPython são **implementados em C** e pulam o laço de despacho do interpretador. Quando roda um builtin, **não é Python rodando**, é C compilado. É o fato exato dos apartes A1/A2 (*"tem um C-Arcane ali embaixo fazendo o trabalho pesado"*).
- **Por que fecha:** a picada da Erynin é **reflexo, não pensamento** (ela não processa o alvo, reage). É a única ação do kit da Jaci que roda por baixo do Pythia, direto no substrato C.
- **Nome:** "Espinho" já é reflexo puro na natureza (planta que fere sem decidir).
- **Nota de arte (importante):** a marca visual de builtin **carrega a explicação inteira sem uma linha de texto**. Vale o cuidado do `art-director`: é o único lugar do jogo em que o jogador VÊ o C aparecendo por baixo da Pythia.

#### 3. Sylvesse-Religação (Jaci, Bioquímico, Utilidade/CURA): **RÁPIDA**

- **Frase de cast:** `@jit(nogil=True)` seguido de `def religacao(): self.hp += cura`
- **Motivo real:** `nogil` é opção real (Numba/Cython) que **compila** e libera a trava global do interpretador numa chamada crítica. Compila de verdade, roda sem fila.
- **Por que fecha:** Religação é a cura de **aliado** do jogo (não exclusiva — a Raiz Curativa cura o próprio conjurador; decisão do líder, 02/09/2026). Código de emergência é pré-compilado justamente porque não pode esperar a fila de interpretação. Emergência fura fila, e fura fila **compilando**.
- **Nome:** "Religação" já é reconectar às pressas. A urgência está no nome.

---

### 🔄 As 2 que continuam LENTAS, com motivo NOVO e verdadeiro

#### 4. Lhinin-Ressonância (Linda, Sônico, Finalizador): **LENTA**

- **Frase de cast:** `async fn ressonancia(eco: Onda) -> Dano { eco.amplificar().await }`
- **Motivo real (SUBSTITUI o antigo):** **`async` em Rust é o pior caso notório de tempo de compilação.** Não é "o eco precisa viajar" (aquilo era justificativa **física**, decorativa, e por isso frágil: não explicava por que a linguagem demora). O motivo agora é o motivo **de verdade**: a carta demora porque **`async` de Óxido é caro de compilar**, e isso é fato documentado, não invenção.
- **Por que fecha:** é a única lenta de uma família rápida, e o motivo é **nomeável e específico dessa carta**. As outras 5 do Sônico não usam `async`, e por isso são rápidas. A regra se sustenta sozinha.
- **APARTE DO GUS (canon aprovado, verbatim):**

> "Eu aviso e vocês não me escutam... Reinventando a roda quando a linguagem perfeita já existe. E essa lerdeza toda é o compilador de vocês brigando pra decidir quem é dono de cada byte. Em C-Arcane eu simplesmente SEI de quem é."

**Nota de voz:** este aparte é o irmão do **A27** (*"brigar com o verificador"*) e do **A11** (*"tem gente que desistiu do Óxido só de esperar ele compilar"*). Fato verdadeiro: o borrow checker é parte real do custo de compilação do Rust, e "brigar com o borrow checker" é expressão consagrada. Juízo (livre): que isso é lerdeza. **Alvo:** Linda.

#### 5. Ondha-Fratura (Bento, Cinético, Status-puro): **LENTA** (HÍBRIDO)

- **Frase de cast:** cast em Asmódico puro, e o **executor final em Pythia** (a moldura mostra a virada: o registro Asmódico entrega pra um `def` interpretado. **A troca de registro NA TELA é a piada** e é o que ensina o híbrido sem explicar).
- **Motivo real (SUBSTITUI o DMA):** a carta é **HÍBRIDA**: o **cast é Asmódico, mas o executor final é Pythia**. A lerdeza vem **da parte interpretada**. **A culpa é do Python, não do Assembly.** O Asmódico fez a parte dele instantaneamente e ficou esperando o interpretador.
- **Por que o DMA morreu:** DMA é conceito real, mas usá-lo aqui produzia a leitura **"Assembly é lento"**, que é **falsa** e é a mentira que este doc existe pra matar. O híbrido resolve com a verdade: **Assembly continua o mais rápido**, e a lerdeza tem **um culpado nomeado**.
- **Stats:** mantém **Def -6 / 4 turnos** (inalterado).
- **APARTE DO GUS (canon aprovado, verbatim):**

> "Tu tinha a pureza do Asmódico no core... e enfiou um executor Pythia em cima. Até Óxido é melhor que essa gambiarra. Estragou teu próprio projeto, Bento."

**Nota de voz:** raríssimo e valioso. É o **único aparte em que o Gus DEFENDE o Asmódico** ("a pureza do Asmódico no core") e o **único em que ele elogia o Óxido**, mesmo que só como pau pra bater ("até Óxido é melhor"). Rima com o **A15** (*"esses cantinhos são MESMO seus, eu não saberia fazer"*), o aparte em que o Bento quase sorri. Aqui a implicância é **de engenheiro pra engenheiro**: ele não está zoando o Bento por usar Asmódico, está indignado porque o Bento **sujou** o Asmódico. Isso é respeito disfarçado de bronca, e é a relação Gus x Bento (`party.md`: "Modernidade vs tradição") no melhor momento dela. **Alvo:** Bento.

---

### ❌ Os 3 hooks DESCARTADOS (e por quê, pra ninguém ressuscitar)

Registro obrigatório: os três hooks abaixo **estão mortos** e **não devem voltar** em nenhum doc, frase de cast ou proposta futura. Todos morreram pelo mesmo motivo: **afirmavam fato falso.**

| Hook morto | Carta | Por que é FALSO |
|---|---|---|
| **REPL one-liner é rápido** | Tavusa-Pulso | ❌ O REPL do Python **continua interpretado**. Digitar direto no prompt **não compila nada**. O hook trocava "compilar" por "não precisar salvar arquivo", que **não é a mesma coisa** e não afeta a velocidade de execução. Era a mentira mais sutil das três, e por isso a mais perigosa |
| **`async`/`.await` como espera diegética** | Rimin-Exploit | ❌ O recurso é real, mas era usado como **"o efeito demora pra chegar"** (semântica de runtime), quando o custo real do `async` de Rust é **tempo de COMPILAÇÃO**. Usar o mesmo hook pra Ressonância (compilação, correto) e pra Exploit (espera diegética, incorreto) provava que o hook estava sendo usado como **curinga**, não como fato |
| **Vetor de interrupção / `IRET`** | Ondha-Colapso | ❌ Conceito real, conclusão falsa: fazia **Assembly parecer lento**, quando Assembly **nem compila, só monta**, e é **o mais rápido que existe**. O líder pegou este e criticou com razão. Foi o hook que expôs o erro inteiro |

**A lição, pra não repetir:** os três hooks eram **tecnicamente verificáveis** (REPL existe, `async` existe, vetor de interrupção existe) e **mesmo assim mentiam**, porque a **conclusão** que sustentavam era falsa. Citar um recurso real **não** é o mesmo que dizer a verdade sobre ele.

> **Teste que teria pegado os três:** não pergunte "esse recurso existe?". Pergunte: **"a frase que sobra afirma que interpretado é rápido, ou que compilado é lento?"** Se sim, o hook está morto, por mais real que o recurso seja.

### 🌟 A Tavusa-Pulso: a ironia que o líder pediu pra preservar

`Tavusa-Pulso` é o **jab do Striker**. Jab = a carta mais barata, mais spammada, a que o jogador aperta sem pensar. **Todo instinto de design diz que ela é rápida.** A versão velha caiu exatamente nisso (o default dizia "Jab = RÁPIDA sempre").

**Ela é LENTA.** E é a melhor carta do conjunto pra ensinar o eixo, porque o líder colocou a lição no lugar onde ela **dói**:

> Palavras do líder: *"algo que era ESPERADO ser rápido e eficiente é na verdade chato e lento, é o conceito do Gus pra Python."*

O jogador **espera** que o jab seja rápido. O Cauã **jura** que a Pythia dele é rápida, sólida e eficiente. E aí ele aperta, e **espera**. Não é punição arbitrária: é a **tese do jogo inteiro** entregue na carta que o jogador usa mais vezes do que qualquer outra. A frustração **é** o ensino, e ela é **honesta** (Python é lento mesmo).

- **Frase de cast:** Pythia interpretada padrão (`> abrindo env... > parse: montando AST... > interpretando... > abstraindo... -> EVAL`). **Sem prompt de REPL, sem `>>>`, sem atalho**: o hook morreu e não deixa resíduo visual.
- **APARTE DO GUS (canon aprovado, verbatim):**

> "Isso aí que tu jura que é 'rápido, sólido e eficiente'? Tá esperando até agora. Em C-Arcane já tinha acabado, tomado banho e voltado."

**Nota de voz:** o *"tu jura"* é o detalhe que faz a frase. O Gus não está atacando a Pythia em abstrato, está cobrando **a propaganda que o Cauã faz dela**. É a distinção da régua dos apartes funcionando perfeitamente: **fato** (Python interpretado é lento, verdade) + **juízo** (que isso é vexame, opinião) + **queixa real** (a fama de lentidão do Python existe de verdade no mundo). *"Tomado banho e voltado"* é exagero cômico de criança de 11 anos, **não** é afirmação factual de tempo, então não viola a régua. **Alvo:** Cauã.

---

### Notas de escopo

- **Todos os motivos são reais.** `@jit`/`nogil` (Numba/PyPy compilam), builtin do CPython (é C), `async` do Rust (custo real de compilação), híbrido com executor Pythia (a lerdeza vem do interpretado). Nenhuma carta troca de linguagem-âncora. Coerente com Pillar 1 (magia = software, analogia real).
- **Os 3 apartes acima são CANON aprovado**, verbatim, não opcionais (diferente da proposta velha, cujos apartes eram sugestões marcadas "opcional"). Entram no pool de disparo em combate (`gus-apartes-c-arcane.md`, "Regras de disparo": em combate o Gus solta mesmo com inimigo presente, é a face "Dragon").
- **Decisão do líder, 01/09/2026:** a frequência de aparte **em batalha** dispara por **evento**: o jogador joga uma daquelas cartas específicas, e o Gus comenta logo depois sobre aquela carta; depois disso ele fica **3 rodadas de batalha** em silêncio antes de poder falar de novo, para não falar sem parar se o jogador jogar várias cartas seguidas (`gus-apartes-c-arcane.md`, "Regras de disparo" e AMB-02). A trava é em **rodada**, não em minuto: diferente da regra fora de combate (shuffle bag + cooldown 8-10 min no mapa), que continua valendo sem mudança.
- **Pendência de UI (herdada, aplica-se aos 3):** requisito do líder em `gus-apartes-c-arcane.md`: frases longas aparecem **sem clipar o contêiner e sem reduzir a fonte** a ponto de atrapalhar a leitura. Os 3 apartes acima são longos. Vale pro glintfx.
- **Frases de cast completas** (com todas as fases visuais de `combat-flavor.md` §1) ficam pro doc de conteúdo final quando o naming das 30 for aprovado. Aqui só o núcleo de voz × velocidade.
- **Naming das 25 restantes:** segue a seção "NOMES + frases pedagógicas" acima, sem mudança. **Atenção:** aquela seção lista `sleep(1)` e `yield mais()` pro Elétrico, hoje coerentes (a família é lenta). Mas o `>>>` no prompt do Cauã (`combat-flavor.md` §5, `caua@pythia:~$ >>>`) **não** ressuscita o hook do REPL: lá é **caracterização de prompt** (o Cauã "vive no REPL"), não afirmação de velocidade. Manter, sem virar justificativa de rapidez.

---

## Termos canônicos novos (2026-07-17)

| Termo diegético | Real | Nota |
|---|---|---|
| **C-Arcane Major** | **C++** | Criado pelo líder em 2026-07-17 (resolve AMB-01 de `gus-apartes-c-arcane.md`). Mantém a convenção de nunca citar nome real de linguagem em diálogo. Estreia na **frase rara** (o "bilhete dourado", a única em que o Gus critica o C-Arcane): *"Dá pra fazer classe em C-Arcane puro, sabia? Não é BEM classe... é struct com ponteiro de função. O C-Arcane Major só deixou fácil pra quem tem preguiça."* |

Com `C-Arcane Major = C++` canonizado, **`C-Arcane` mapeia pra C sozinho** (`combat-flavor.md` §2). Não afeta velocidade (C e C++ compilam, ambos rápidos) nem invalida nenhum aparte. `gus-apartes-c-arcane.md` ainda não reflete essa separação — ver "Pendência" acima.
