# Economia mínima + sistema de craft — GusWorld G1/F3-Alpha

**Status:** canônico (decisões ratificadas pelo criador via AskUserQuestion 2026-05-30).  
**Escopo:** economia mínima ativa no VS (F2); sistema de craft documentado aqui, implementação em F3-Alpha.

---

## §0. Doutrina do comedimento (canon, decisão do líder, 2026-08-01)

**Decisão, verbatim do líder (2026-08-01):**

> "As batalhas, os itens, tudo que tem a ver com economia financeira ou de jogo, devem levar
> sempre ao mesmo fim: quem é comedido sofre menos no final. O esbanjador sofre mais no final.
> Isso deve ser canônico do jogo e colocado sempre ao agente de economia neste projeto."

E sobre como isso escala com a periculosidade do inimigo, no mesmo dia:

> "depende do grau de periculosidade do inimigo. Minions comuns usam opções mais burras a maioria
> das vezes, até pra deixar o jogador mais feliz com mais vitórias, mas sem perder o desafio. e
> isso se inverte proporcionalmente até chegar o mestre final, quando já se evoluiu,
> comprou/achou/adquiriu cartas boas e vai depender de uma economia inteligente do jogador pra
> chegar lá e ter uma vitória menos dolorosa: quem esbanja na juventude tem uma velhice pobre.
> Quem poupa e tem constância, não sofre na velhice."

### §0.1 Régua de validação (aplica a TODA mecânica nova de economia, craft, dano, bateria, carta,
hospital, mira inimiga)

Toda feature nova de economia responde, antes de fechar: **"o jogador comedido sai melhor no
final do que o esbanjador, nesta mecânica?"** Se a resposta for NÃO (ou empate), **o número está
errado, não a regra**: ajusta-se valor, curva ou peso até a resposta virar SIM. A doutrina nunca é
descartada pra acomodar um número confortável.

### §0.2 Generaliza o precedente do mesmo dia

A carta de provocação (honeypot, `proposta-mira-inimiga.md` §2.A) já recebeu, no mesmo dia, um
teto de bônus de defesa de **no máximo 10%**, e a justificativa do líder foi explícita:

> "é um treinamento didático para o mundo real: devo investir meu dinheiro para o futuro com
> prudência prevendo problemas maiores ou gastar logo e ter prazer imediato? a dúvida da
> humanidade: prudência × yolo."

A doutrina desta seção não é uma regra nova isolada: é o mesmo eixo (prudência × yolo) elevado de
UMA carta específica para **todo o sistema econômico do jogo** (crédito, bateria, craft, mira).

### §0.3 Escopo

Economia de crédito (faucets/sinks, §2 a §7 abaixo), bateria/energia de cartas
(`cartas-hardware-pirataria-energia.md`), pirataria × original (arco Bastiat, mesmo doc §12),
craft/upgrade de tier (§7.6), e a mira do inimigo escalonada por periculosidade
(`proposta-mira-inimiga.md`, mapeamento proposto em `proposta-economia-comedimento.md`).
Economia de cidade fica fora deste escopo: é conteúdo a especificar, não algo já prometido.

### §0.4 Não é sofrimento sem fim

A doutrina NÃO revoga o anti-dark-pattern já canônico (§3.3.3 trava anti-bola-de-neve; Pillar 4
"ameaçado, nunca massacrado"). O esbanjador sofre MAIS, nunca sofre SEM SAÍDA: sofrimento
ilimitado é dark pattern, não ensino. O piso de recuperação (safe mode, cap de dívida) continua
existindo para os dois perfis; o que muda é o RESULTADO relativo entre eles, não a existência de
uma saída.

### §0.5 Auditoria e proposta derivadas

Análise de coerência da economia atual contra esta doutrina, tabela de escalonamento de mira por
tier de periculosidade, e seeds de entrega narrativa: ver `proposta-economia-comedimento.md`
(PROPOSTA, não canon; cada mecanismo é aprovado ou cortado pelo líder, item a item, antes do código da economia, decisão do líder de 23/12/2026).

---

## §1. Moeda

**Moeda única no VS:** `crédito` (digital, rastreável, canon lore-bible §11.4).  
**Token-rádio** (moeda paralela livre, sem lastro e sem controle, aos moldes do bitcoin, criada para contrapor a moeda controlada pelo governo). Não existe dinheiro físico: o governo o proibiu para ter mais controle sobre as movimentações financeiras, apesar de negar. Em gusworld o token-rádio circula mais que a moeda oficial e é tão fácil de usar quanto ela. O jogador o conhece cedo: o Seu Bertoldo explica o que é no primeiro encontro com ele, e o saldo de token-rádio aparece a partir dali. As cartas piratas vêm depois, e a compra delas usa esse saldo. "Moeda" é gíria para token-rádio (ver o glossário do Diário). **De onde vem:** da venda do achado, da patrulha da FIR e de prêmios de missão (§2.4). Não há troca direta entre as duas moedas, com uma exceção só, o câmbio da Gargi (§2.4) (decisões do líder de 30/12/2026).

**Âncora de preço (decisões do líder de 26/12/2026, 12:29 e 13:29):**
- **Crédito = 1 dólar, só como âncora de bens e serviços comuns** (café, pão, manutenção de computador, carregadores, multímetro, pedágio de makerspace, aluguel). Cada item usa o número da sequência de Fibonacci mais próximo do preço de um análogo nos EUA. A lista inteira vale pela pesquisa de 26/12/2026; uma nova pesquisa refaz a lista toda de uma vez, nunca item a item.
- **Fora da âncora:** hospital, cartas, melhorias de tier e os demais itens de jogo seguem o equilíbrio do jogo (§2 a §7). O atendimento fora do hospital tem preço fechado por dificuldade, 89 ou 144 créditos `//PLAYTEST` (§3.1).
- **Token-rádio = 3 créditos.** A razão serve para pôr preço e para a venda do achado (§2.4), nunca para trocar uma moeda pela outra: o câmbio da Gargi tem taxas próprias, piores do que ela (§2.4). A tabela de token-rádio (cartas piratas, taxa de bancada e reparo no mercado negro) está em `cartas-numeros-proposta.md` §10, provisória e a recalcular se preciso.
- **Dólar fora do jogo:** o dólar é régua de design. Nenhum texto do jogo (diálogo, menu, Diário, tela) cita dólar ou a regra de conversão.

---

## §2. Sources (entrada de crédito)

| Source | Valor | Anti-grind |
|---|---|---|
| Encontro vencido (inimigo comum) | **8 cr fixos por luta**, do começo ao fim do jogo (renda fixa, §2.2; sem `mult(zona)`) | no encontro repetível, teto de vitórias por tipo e dificuldade (§2.2); depois do teto o encontro se resolve sozinho e paga zero, e só abate 3 cr da dívida do Hospital, se houver (decisões do líder de 23/12/2026) |
| Achado (objeto para vender) | achado pequeno: **13 a 34 cr** de preço de venda; objeto grande de masmorra: **55 / 89 / 144 cr**; preço igual em qualquer loja (decisão do líder de 23/12/2026); o mesmo achado pode ir para o Mercado da Sucata Honesta, que paga em token-rádio (§2.4) | o achado é sempre objeto para vender, nunca crédito direto (`mini-mapa.md` §0.1), com uma exceção só, o bilhete do baú do altar da Catedrais #2, linha abaixo; curatorado, não farmável |
| Marco narrativo (beat de capítulo) | **55 / 89 / 144 cr** | sequência recorrente; determinístico; não repetível |
| Luta marcada no mapa (história, masmorra) | inimigo comum **8 cr**; elite **34 cr**; mini-chefe **55 cr**; chefe pelo marco da história, linha acima (decisões do líder de 23/12/2026) | paga uma vez só, fora do teto por tipo (§2.2) |
| Baú do altar da Catedrais #2, com o bilhete do mestre que espera do lado de fora | **0 a 5 cr**, por sorteio (decisões do líder de 26/12/2026, 14:16 e 14:20; `mundo-topologia.md` §4, item 11): o bilhete traz um código que o Tavus-Drive lê, e os créditos caem na conta, sem dinheiro físico (§1; decisão do líder de 30/12/2026) | abre uma vez só por partida (decisão do líder de 26/12/2026, 15:11); única exceção ao "nunca crédito direto" da linha "Achado" (`mini-mapa.md` §0.1) |

### §2.1 Recompensa de missão-capstone (Helion Tusk)

**Status:** aprovado pelo criador (2026-07-12); valor igual em todos os modos pela decisão do líder de 23/12/2026. Cross-ref: [`21-helion-tusk.md`](../roster-analogos/21-helion-tusk.md) §"Rewards".

A missão-capstone do Helion Tusk (a carta 21, "A Carta Perdida de Tusk") paga um crédito de conclusão de **377 cr**, igual em todos os modos de dificuldade (decisão do líder de 23/12/2026: o prêmio grande não varia por modo).

- **Hardcore RESETA** (save isolado, canon `project_morte_dificuldade_canon` / `reference_save_crypto_v2`): o prêmio não é rede de segurança, é troféu de uma corrida que pode terminar em permadeath.

### §2.2 Renda fixa por luta e teto por tipo de inimigo (decisões do líder, 07/12/2026 e 23/12/2026)

**Status:** decisões do líder de 07/12/2026 (`docs/decisoes-do-lider.md` linhas 38 e 40) e de 23/12/2026. Os números por dificuldade são `//PLAYTEST`: entram pela folha de orçamento da campanha (§2.3) e se confirmam na simulação (D14) e no playtest.

- **Renda fixa:** a vitória contra inimigo comum rende **8 cr** do começo ao fim do jogo, sem `mult(zona)`. O crédito poupado cedo mantém o valor (doutrina do comedimento, §0). A renda cresce só pelos marcos da história, pelos prêmios das lutas marcadas e pela venda dos achados (§2). Os preços da loja não precisam inflar.
- **Teto por tipo:** no encontro que pode se repetir à vontade, como o aleatório (`encontros-aleatorios.md`), cada tipo de inimigo tem um teto de vitórias que rendem crédito, experiência e conhecimento; a luta marcada no mapa, de história ou de masmorra, fica fora do teto e paga uma vez só (decisões do líder de 23/12/2026). A patrulha da FIR entra no teto (decisão do líder de 30/12/2026). O teto fica menor quanto maior a dificuldade. Contagem de vitórias = Fibonacci, pela régua numérica do projeto. O teto por tipo e por dificuldade é a única trava contra a repetição, também para o conhecimento (decisão do líder de 23/12/2026).
- **Depois do teto:** o encontro ainda acontece e se resolve sozinho, sem abrir a tela de luta, como a vitória automática do selo Dominado, e paga zero crédito e zero experiência; enquanto o grupo deve ao Hospital, cada encontro desses abate 3 cr da dívida, e só da dívida: quitou, parou de pagar (decisões do líder de 23/12/2026). Avançar rende; repetir não.

| Dificuldade | Teto de vitórias por tipo, no encontro repetível | Status |
|---|---|---|
| Fácil | `//PLAYTEST` | candidato de partida 21 (Fibonacci), a confirmar pela simulação |
| Médio | `//PLAYTEST` | candidato de partida 13 (Fibonacci), a confirmar pela simulação |
| Difícil | `//PLAYTEST` | candidato de partida 8 (Fibonacci), a confirmar pela simulação |
| Hardcore | `//PLAYTEST` | candidato de partida 5 (Fibonacci), a confirmar pela simulação |

**Dificuldade e dinheiro** (decisões do líder de 23/12/2026): na economia de crédito, a dificuldade mexe num botão de dinheiro só, o teto desta tabela, com uma exceção declarada: o desconto da carta pirata continua por modo (`cartas-numeros-proposta.md` §7.2). A capacidade da bateria (`cartas-numeros-proposta.md` §1a) e o prêmio grande (§2.1) são iguais em todos os modos, e nenhuma vantagem de conhecimento pede mais vitórias do que o teto do modo conta (`knowledge-progression.md` §2; o acerto com o teto do Hardcore sai da folha, §2.3).

### §2.3 Folha de orçamento da campanha (decisões do líder de 23/12/2026)

- **Antes do código:** a folha de orçamento da campanha, área por área (o que entra, o que sai e o que sobra), fica pronta antes do código da economia (item `D7` do `TODO.md`); a ordem das ondas não muda.
- **Meta:** o jogador comedido compra cerca de dois terços de tudo o que é opcional; o esbanjador, cerca de um terço.
- **Tipos de inimigo:** no máximo 8 por área (`orcamento-de-conteudo.md`, seção 1.3), porque a renda das lutas cresce com o número de tipos.
- **Número em tabela, regra congelada:** todo número da economia mora em tabela que se troca sem mexer nas regras; o que se congela agora são as regras, não os números.
- **Entram pela folha:** a unidade de experiência (`arvores-de-habilidade.md` §7), a recarga de bateria de base 8 (`cartas-numeros-proposta.md` §1b) e o acerto entre as vitórias que dominar um tipo pede e o teto do Hardcore (`knowledge-progression.md` §2): a folha decide esse acerto antes do código (decisão do líder de 23/12/2026).
- **A folha confere também o token-rádio (§2.4):** se os preços em token são alcançáveis e se nada comprado em token se vende em crédito com lucro.

### §2.4 Token-rádio: de onde vem, e o câmbio (decisões do líder de 30/12/2026)

O jogador escolhe para onde vai cada achado (§2). As duas moedas não se trocam uma pela outra, a não ser com a Gargi, abaixo.

- **A loja** paga em crédito, pelo preço do achado.
- **O Mercado da Sucata Honesta** paga em token-rádio: **1 token para cada 3 créditos de valor, arredondado para baixo**.
- Somam-se a **patrulha da FIR** (`docs/narrative/environments/01-cidade-cyber-gotica.md`), que paga **3 tokens**, e o **prêmio de missão**, de **13 tokens**, os dois a testar `//PLAYTEST`. A patrulha entra no teto de vitórias por tipo (§2.2): depois do teto, não paga token (decisão do líder de 30/12/2026).

| Valor do achado | Na loja | No Mercado da Sucata Honesta |
|---|---|---|
| pequeno | 13 / 21 / 34 cr | 4 / 7 / 11 tokens |
| grande, de masmorra | 55 / 89 / 144 cr | 18 / 29 / 48 tokens |

- **Quem gasta em token abre mão do crédito:** o achado vendido por token não paga cura, melhoria de tier nem loja, e é essa a escolha (§0). O arredondamento nunca favorece o token: 48 tokens equivalem a 144 cr, e 4 tokens, a 12 dos 13 cr.
- **Trava:** nada comprado em token se vende em crédito com lucro (conferência na folha, §2.3). Carta pirata ninguém compra: nem loja, nem personagem, nem ferro-velho (`cartas-numeros-proposta.md` §7.2; decisão do líder de 30/12/2026).
- **Dívida do Hospital:** a venda por token não abate a dívida, porque o plano só desconta crédito (§3.3.2).
- **O câmbio da Gargi, única exceção à regra de não haver troca direta**, a testar `//PLAYTEST`:

| Troca com a Gargi | Taxa | Valor de referência (§1) |
|---|---|---|
| o jogador compra 1 token | paga **5 cr** | 3 cr |
| o jogador vende 1 token | recebe **2 cr** | 3 cr |

  O limite é de **13 tokens por dia** do calendário do jogo. Ida e volta perde 60%: 13 tokens custam 65 cr e voltam como 26. O achado que passa por token e pela Gargi rende no máximo dois terços do que a loja paga (144 cr viram 48 tokens, e depois 96 cr), e a escolha entre loja e mercado continua valendo. O crédito que ela paga é crédito recebido, e entra no abate da dívida (§3.3.2; decisão do líder de 30/12/2026).

  **Quem deve ao Hospital só vende:** até pagar a dívida, o jogador pode vender token à Gargi, mas não pode comprar token dela com crédito (§3.3.2; decisão do líder de 30/12/2026).
- **O que se compra com token:** `cartas-numeros-proposta.md` §10 e `cartas-hardware-pirataria-energia.md` §14.

---

## §3. Sinks: Hospital

### 3.1 Cura paga (instantânea)
- HP faltando: **1 cr por 3 HP** (arredonda pra cima). Quem apanhou pouco paga pouco.
- **Sessão rápida, o atendimento fora do hospital** (decisões do líder de 26/12/2026, 13:29, e de 30/12/2026): o jogador a chama na porta da dungeon ou no ponto de save, por preço fechado, e ela cura todos e levanta quem caiu. Custa **89 cr** no Fácil e no Médio e **144 cr** no Difícil e no Hardcore `//PLAYTEST`. No hospital nada muda: a conta segue por HP faltando, e quem anda até lá paga menos (a cura completa do grupo sai por ~48 cr nas statlines do VS), como pede o comedimento (§0). Paga-se só em crédito e na hora: não aceita token-rádio nem vira dívida (§3.3.2). No Difícil, o atendimento cura tudo e tira também a fraqueza de quem caiu (`modos-morte.md` §2.4) (decisões do líder de 30/12/2026). O preço não entra na âncora de bens comuns (§1).
- Reativar incapacitado: **21 cr** por companheiro e **13 cr** para o Gus (decisão do líder de 23/12/2026). Consequência real, reversível.
- **A queda de um nunca custa mais que a queda de todos** (decisões do líder de 23/12/2026): a soma das contas dos companheiros que caíram tem teto no preço da derrota total (§3.3) e nunca passa dele.

### 3.2 Cura grátis (tempo diegético — NUNCA N encontros)
- HP: recovery ao cruzar **1 beat narrativo** (nó de mapa / gate de área).
- Companion incapacitado: recovery ao cruzar **2 beats narrativos**.
- Regra dura: cura grátis NUNCA é amarrada a vencer N combates (incentivaria grind — anti-pillar).

### 3.3 Derrota (party wipe): safe mode e dívida

**Status:** parâmetros ratificados pelo criador supremo (AskUserQuestion, 2026-06-24). Item de tabela de pendências: `ECONOMIA-HOSPITAL-DOC` (canonização formal do brainstorm economy-designer + criador de 2026-06-23).
**Cross-ref:** [`battle-screen.md`](battle-screen.md) §3.1 (tela de resultado `BUILD FAILED` que corta pro Hospital), [`combat-flavor.md`](combat-flavor.md) §3b (acervo de frases de vitória/derrota/performance da tela de resultado), [`combat.md`](combat.md) §2.1 (HP de Gus = menor da party; Análise Preditiva absorve 1 golpe fatal por batalha) e §16 (`ActorIncapacitated` / `ActorDefeated` aciona este fluxo), e [`pillars.md`](../pillars.md) Pillar 4 (Prodígio de 11 anos: "Companions — imortais com incapacitação" — cura gratuita demora, cura paga é rápida — e "Game over": derrota de Gus na party nunca é reload puro no fluxo de wipe abaixo, é custo econômico via Hospital).

A derrota NÃO é game-over e NÃO perde progresso: é um **custo econômico** (Pillar 4). O wipe corta pro Hospital, que cura pelo custo proporcional da §3.1 (1 cr / 3 HP); a cura depois da derrota total já inclui as reativações, sem cobrança extra (decisão do líder de 23/12/2026). Se o jogador não tem crédito pra cura completa, ele **ESCOLHE** (anti-softlock, nunca trava):

#### 3.3.1 Safe mode (grátis)

- Revive a party a **13% do HP-máximo por ator** (sequência numérica recorrente; arredonda pra baixo; **piso 1 HP**). Ex: HP-max 34 → 4 HP, HP-max 55 → 7 HP.
- Como o HP de Gus é o menor da party (combat.md §2.1), o % incide sobre statlines desiguais e **preserva a hierarquia de fragilidade** (companion tanky revive com mais HP absoluto; Gus segue o mais frágil).
- Sai capenga, mas SEM death-loop: a **Análise Preditiva** (combat.md §2.1, recarrega por batalha) cobre o próximo golpe fatal, garantindo um colchão.
- **Só ofertado em derrota REAL**, com o Gus a 0 de HP (`modos-morte.md` §1). Nunca acionável voluntariamente estando vivo.
- **Conta para o comedimento** (decisão do líder de 23/12/2026): o safe mode segue grátis e não deixa saldo negativo, mas acordar por ele por falta de crédito conta, no contador da doutrina do comedimento (§0; `proposta-economia-comedimento.md` §6.1), igual a contrair dívida.
- **Anti-abuso (net-negativo sempre):** perder rende ~6 cr de "HP de mercado" (13% da party, ~18 HP, ~6 cr a 1 cr / 3 HP), mas custa o crédito do encontro (8 cr, §2.2) mais XP, loot e Knowledge, que NÃO são recebidos na derrota. Perder de propósito pra curar é sempre pior que curar pagando.

#### 3.3.2 Cura completa a crédito (dívida)

Alternativa ao safe mode: sai com **cura completa**, devendo. Saldo fica NEGATIVO. Lida diegeticamente como **"taxa de recompilação do snapshot"** do Hospital: transparente, plafonada, finita (Pillar 2: sistema formal legível). É o **oposto da usura opaca, composta, de compadrio** (estilo Sterling): livre-troca mais responsabilidade conservadora é o lado bom da axiologia canon.

**Termos (exibidos no terminal ANTES de aceitar, sem letra miúda):**

| Componente | Regra | Teto |
|---|---|---|
| **Principal** | 1 cura completa da party atual (~48 cr nas statlines do VS; calculado da party, sem hardcode) | custo da cura completa |
| **Juros** | **5% SIMPLES** sobre o principal (NUNCA composto), cobrado **1× por NOVA ZONA cruzada** (não por encontro, não por tempo) | **21% do principal** (~11 cr); param de crescer no teto |
| **Multa (reincidência)** | só ao sofrer wipe **enquanto ainda devendo**. Escada curta: **8 cr** na 1ª reincidência, **13 cr** da 2ª em diante, **TRAVA em 13 cr**. Evento pontual, nunca relógio | 13 cr |
| **Dívida total** | principal mais encargos (tetos próprios) | **~72 cr fixo** |

- **Encargos são cobrança morta:** juros e multa aumentam o que se deve, mas NUNCA compram mais cura nem movem o cap. O Hospital só empresta até o cap do principal.
- **Quitação automática:** o jogador escolhe o **plano** ao sair do Hospital (reajustável nas próximas saídas): **agressivo (62%** do crédito recebido vai pra dívida) / **médio (50%)** / **suave (38%)**; o resto fica livre pra jogar. Ordem de abate: **multa, depois juros, depois principal** (estanca a fonte de juros primeiro). Pior caso (~72 cr) quita em ~18 vitórias de 8 cr no plano médio (72 / (8 × 50%)): sempre quitável jogando normal. Depois do teto por tipo, o encontro repetível abate 3 cr direto da dívida (§2.2). O achado vendido por token-rádio não abate a dívida: o plano só desconta crédito. O crédito que a Gargi paga por token conta como crédito recebido, e abate (§2.4; decisões do líder de 30/12/2026).
- **Bloqueia SÓ compras voluntárias** (loja / craft / itens / token da Gargi) em crédito. Comprar token da Gargi com crédito fica fechado até pagar, para o crédito não escapar do bloqueio virando token; vender token a ela segue aberto (§2.4; decisão do líder de 30/12/2026). A compra paga em token-rádio segue aberta a quem deve, porque o token fica fora da dívida (leitura da decisão do líder de 30/12/2026 sobre a venda por token). **NUNCA bloqueia o Hospital** (curar sempre disponível = anti-softlock; ao bater o cap, resta o safe mode grátis, que nunca trava).

#### 3.3.3 Trava anti-bola-de-neve (regra dura)

Juros simples (jamais composto) mais tetos fixos (juros 21%, multa 13 cr, dívida total ~72 cr) mais multa plafonada por-evento mais abate automático = **é matematicamente impossível a dívida crescer mais rápido do que se paga jogando normalmente**. A dívida só anda numa direção (pra baixo) enquanto se joga; nunca afunda sozinha parada. Esta seção é canon anti-dark-pattern: se algum ajuste futuro permitir composição de juros, cap móvel ou multa recorrente, ele viola este contrato e fere o Pillar 4.

---

## §3.4 Auto-resolve ("Resolver sem encarar"): parâmetros econômicos

**Status:** parâmetros ratificados pelo criador supremo (AskUserQuestion, 2026-06-25).
**Cross-ref:** o DESIGN da mecânica (UX opt-in, resolução via motor headless, tematização do build sem otimização, toggle de 3 estados, restrição só-trash) é canon em [`combat.md`](combat.md) e [`battle-screen.md`](battle-screen.md). Esta seção canoniza APENAS a ECONOMIA (loot, dano, derrota). O eixo de modulação é o **selo de domínio do bestiário** (`KnowledgeKills`, combat.md §11), o MESMO que liga o auto-kill canon no selo Dominado (overworld, INBOX COMBATE-AUTOKILL). Os três selos são **Visto**, **Conhecido** e **Dominado**, nessa ordem (decisão do líder de 23/12/2026).

A mecânica oferece, ao iniciar um encontro de **trash**, a escolha "Iniciar batalha? [S/N]". **SIM** entra na batalha normal. **NÃO** ("não encarar") resolve a luta por cálculo, com **penalidade**: loot REDUZIDO em `x%`, dano sofrido MAJORADO em `y%`, e chance de derrota que cai no fluxo §3.3. Penalidade pela ausência de engajamento (a "preguiça") somada à falta de conhecimento do inimigo. Uma **2ª confirmação** exibe a `P(derrota)` e o `x/y` do tier ANTES de aplicar (RNG transparente, Pillar 2: nunca opaco).

### 3.4.1 Escopo e gate de onboarding (regra dura)

- **Só trash mobs.** Nunca elites, mini-bosses ou bosses (idêntico à restrição do auto-kill canon).
- **Gate de onboarding:** o "Resolver sem encarar" só é OFERTADO a partir do selo **Visto** naquele tipo de inimigo. Inimigo **sem selo** (`KnowledgeKills` baixo, ainda não dominado nem um pouco) cai **direto na batalha**, sem oferecer o pulo. Racional: você não pode pular o que nunca encarou; protege o aprendizado do combate (o coração do jogo). O selo **Dominado** já é resolvido de graça pelo auto-kill canon no overworld (nem chega a esta tela).
- **Faixa de atuação:** esta mecânica vive no intervalo **Visto → Conhecido** (o NÃO-dominado-mas-conhecido). Abaixo disso, luta; acima (Dominado), auto-kill grátis.

### 3.4.2 Penalidade modulada pelo selo (x = loot cortado, y = dano majorado)

Quanto MENOR o conhecimento, PIOR o auto-resolve (mais dano, menos loot, mais risco), porque você conhece menos o inimigo. Quanto MAIOR (perto do Dominado), mais brando.

| Selo (Knowledge) | `x` (loot cortado) | `y` (dano majorado) | Racional |
|---|---|---|---|
| Sem selo | n/a | n/a | NÃO ofertado (gate §3.4.1): cai direto na batalha |
| **Visto** | **40%** | **+40%** | conhece pouco: resolve quase às cegas, apanha e pilha pouco |
| **Conhecido** | **13%** | **+13%** (sequência numérica recorrente) | quase no Dominado: penalidade simbólica, recompensa o domínio |
| Dominado | n/a | n/a | auto-kill canon (grátis, overworld); fora desta mecânica |

> Nota sobre o tier "Sem selo": o modelo de simulação contemplava parâmetros para `Sem selo = 40%/+40%`, mas a decisão do gate de onboarding (§3.4.1) torna esse tier inacessível por esta mecânica (cai direto na luta). Os parâmetros `40%/+40%` ficam atribuídos ao **Visto**, que é a primeira faixa de fato ofertada. A escala efetiva é **Visto 40%/+40% → Conhecido 13%/+13%**.

- `x` reduz a entrada de crédito do encontro (8 cr fixos, §2.2): `cr_auto = 8 × (1 − x)`.
- `y` majora o dano sofrido pela party, que vira custo de cura no Hospital a 1 cr / 3 HP (§3.1): `cura_auto = ceil(HP_perdido × (1 + y) / 3)`.

### 3.4.3 Probabilidade de derrota (cai no §3.3)

Resolução estatística instantânea (não rola turno-a-turno). A chance de a party "perder" o auto-resolve é modulada pelo selo:

| Selo | `P(derrota)` | Racional |
|---|---|---|
| **Visto** | **8%** (sequência numérica recorrente) | espelha o `y%=8%` do auto-kill canon ("o bug resistiu / mutou") |
| **Conhecido** | **3%** | quase seguro |

- **Forma canônica vigente (VS):** tabela fixa por selo (8% / 3%) como placeholder honesto. Fórmula transparente plugável depois (mesmo padrão do combat.md): `P_derrota = clamp(0.03, base_selo × (1 − margem_de_poder), 0.20)`, onde `margem_de_poder` deriva de Atk da party vs HP/Def do inimigo. A `P(derrota)` é SEMPRE exibida na 2ª confirmação (Pillar 2).
- **Se perde:** cai **direto no fluxo de derrota canon §3.3** (corta pro Hospital → safe mode grátis a 13% HP-máx OU dívida plafonada ~72 cr). **ZERO economia nova:** o auto-resolve não cria currency, sink, nem regra de Hospital própria; reusa 100% o §3.1 e o §3.3.

### 3.4.4 Saldo modelado: lutar vs auto-resolver (anti-preguiça)

Simulação sobre as statlines do VS (party HP-total 144; trash; dano real por tier de domínio; mult 1.0):

| Selo | Lutar (saldo líquido) | Auto-resolver (saldo de vitória) | Auto-resolver (E[saldo] com `P(derrota)`) |
|---|---|---|---|
| Visto | **+2 cr** | **−1 cr** | **~−3 cr** |
| Conhecido | **+4 cr** | **+2 cr** | **~+1 cr** |

**Invariantes econômicos (canon anti-degeneração):**

1. **Auto-resolver é SEMPRE pior que lutar** (delta de saldo negativo em todo selo; a renda é fixa por luta, §2.2, então a comparação vale do começo ao fim do jogo). O combate nunca morre por arbitragem de skip. É a trava anti-preguiça.
2. **Não é free-money:** o auto nunca supera o saldo de lutar; no Visto é net-negativo absoluto.
3. **Não é death-loop:** o pior caso é da ordem de um encontro; o §3.3 (safe mode + dívida plafonada) é o colchão anti-softlock. A multa por reincidência do §3.3 (trava em 13 cr) já desencoraja spammar auto-resolve com a party machucada.
4. **Anti-abuso herda o §3.3.1:** perder de propósito no auto pra "ganhar HP de mercado" continua net-negativo (perde o encontro inteiro: crédito + XP + loot + Knowledge).
5. **No Conhecido vira levemente positivo** (+2 cr de vitória, ~+1 cr esperado): cumpre o propósito de **agilizar trash chato já bem dominado**, sem virar rota de farm.

### 3.4.5 Bônus de "lutar de verdade" (o auto-resolve nunca supera)

Reforço do contrato de incentivo (canon em battle-screen.md §3.1):

- **Lutar** entrega **loot / XP / Knowledge CHEIOS** (o auto corta `x%`) MAIS o **bônus de eficiência por build rápido** (`blazing fast` / `clean build`), que o auto-resolve **nunca** recebe; MAIS mestria de carta (só o primeiro uso de cada carta por luta, por qualquer um do grupo; §3.5) e contagem `KnowledgeKills` subindo mais rápido.
- **Auto-resolver** dá loot / Knowledge **básicos** (consistente com o auto-kill canon: "auto dá o básico; batalha real dá bônus").
- Gradiente contínuo Visto → Conhecido → Dominado: conforme você domina, lutar fica mais limpo (menos dano sofrido) E o auto fica mais brando, até o Dominado assumir de graça. O jogador que otimiza sempre luta; o auto-resolve é uma válvula de conforto pro trash dominado, não um caminho de progressão.

---

## §3.5 Vitória: a contraparte econômica (faucet) do wipe (sink)

**Status:** canonização formal (item `ECONOMIA-HOSPITAL-DOC`); nenhum número novo — consolida o que já é canon em [`battle-screen.md`](battle-screen.md) §3.1 e [`combat-flavor.md`](combat-flavor.md) §3b.

Todo faucet/sink deste documento tem sua contraparte: o Hospital (§3.3) é o **sink** da derrota; a vitória em combate é o **faucet** equivalente. A tela de resultado imprime `BUILD SUCCEEDED` / `exit 0` (frases do acervo em combat-flavor.md §3b) e concede:

- **Crédito do encontro:** já quantificado em §2 e §2.2 (8 cr fixos por luta, até o teto por tipo no encontro repetível; prêmios das lutas marcadas no mapa em §2).
- **XP, loot e Knowledge** (o selo do bestiário sobe — ver [`knowledge-progression.md`](knowledge-progression.md)) mais **mestria de carta** (Pillar 1): conta só o primeiro uso de cada carta por luta, por qualquer um do grupo, e a carta chega ao máximo em **13 lutas** `//PLAYTEST`. Para a peça de mestria da família (§7.3) contam só as cartas comuns (decisões do líder de 30/12/2026; regra em `deck-mao-sistema.md` §5). Sistema de progressão paralelo à economia de crédito; não duplicado aqui.
- **Métrica de build (turnos = "compile time"):** build **rápido** ganha rótulo de elogio (`blazing fast` / `clean build`, acervo em combat-flavor.md §3b) **mais bônus de eficiência de loot/XP**; build **lento** recebe rótulo **NEUTRO** (`Build complete` / `Compiled` / `Done` / `Finished`) — **nunca xinga o jogador**, só constata.
- Este bônus de eficiência é o mesmo referenciado em §3.4.5 como o que o auto-resolve **nunca** alcança (reforça: lutar de verdade > pular > perder).

A derrota (§3.3) NUNCA anula os ganhos de vitórias anteriores — o wipe é um evento pontual e reversível, não um confisco retroativo.

---

## §4. Bio-Ampola (consumível de combate)

- **Cura dinâmica:** `seq_inferior(floor((HP_max − HP_atual) / 2))`  
  Ex: faltam 35 HP → metade = 17.5 → valor inferior da sequência = **13 HP curados**.
- **NÃO reativa** companion incapacitado (só Hospital ou Life Ampola).
- **NÃO comprável.** Drop curado (1-2 no VS inteiro).
- 1 AP pra usar em combate.
- *Dilema tático:* cura mais quando mais danificado → decisão "uso agora ou guardo?" (Pillar 1).

---

## §5. Life Ampola

- **Reativa** companion incapacitado (HP = `seq_inferior(HP_max / 2)` ao reativar).
- **Craftável** (sistema de craft §7) **OU comprável** no Hospital, por um preço maior em crédito.
- Não é drop curado — obtida por craft ou compra deliberada.

---

## §5.5. Lanches e ingredientes de craft, conteúdo movido

**O que morava aqui:** as doze comidas, os oito
ingredientes de craft, a cozinha do apartamento Vance como local de craft (caderneta de Gargi
Vance, `in-world-docs.md` Documento 19), e as duas decisões de 2026-08-25 sobre como cozinhar se
amarra a essa caderneta (a trava de três retornos herdada, e cada receita nova sendo uma página
escrita à mão pela mãe).

**Por que saiu daqui:** GW-33 de `GODS_LAWS.md`: economia de crédito muda quando preço, fonte e
sumidouro mudam; comida muda quando o catálogo e o craft mudam. As duas viviam juntas só porque
foi ali que a conversa começou em 2026-07-17, não porque compartilham razão de mudar. Decisão do
líder, verbatim, sobre como fazer a extração: "opcao um e deixe o ponteiro no economia.md para o
novo arquivo".

**Onde está agora:** [`comidas-ingredientes-craft.md`](comidas-ingredientes-craft.md), inteiro,
nada perdido (GW-14). O craft de bateria a partir de duas dessas comidas (suco de limão, água com
gás) segue como já era, em [`cartas-hardware-pirataria-energia.md`](cartas-hardware-pirataria-energia.md)
§5.

**Por que o número §5.5 continua aqui, vazio:** este documento não foi renumerado (GW-30, GW-33). O
§5.5 fica de pé, sem conteúdo próprio, só para nenhuma citação externa que aponte pro NÚMERO
quebrar. As duas citações que precisavam do CONTEÚDO em si (não do número) foram atualizadas para
o arquivo novo: `cartas-hardware-pirataria-energia.md`, linhas 131 e 164.

---

## §6. Companion KO

- `ActorIncapacitated` emitido (engine/foundation/turn_combat — já implementado).
- Companion fica **inativo** (fora do relógio de ação, `combat.md` §4) até:
  - Cura paga no Hospital (custo §3.1), OU
  - 2 beats narrativos de descanso (grátis), OU
  - Life Ampola usada em campo (reativa com HP parcial).
- **Game-over** só se Gus (`ActorDefeated`): reload no Normal; companion KO ≠ game-over.

---

## §7. Sistema de Craft (implementação: F3-Alpha)

> CUT.3 revisado 2026-05-30: "craft complexo" cortado → substituído por "craft narrativo-gated enxuto" (anti-grind, sem durability, 13 receitas, 18 ingredientes). Reaberto conscientemente pelo criador como escopo de F3-Alpha.

### 7.1 Diegese
Craft = **compilação de componentes via hardware de Gus** (Pillar 2: magia=sistema formal). Nunca caldeirão; sempre determinístico, nunca RNG. Tem os componentes → compila.

**3 estações:**
1. **Bancada de Compilação** (Jaci, laboratório bio) → Poções
2. **Forja de Firmware** (Gus, terminal DRE hackeado) → Implantes + upgrades de stat ("armas"). O nome da categoria "Implantes" fica por escolha do Gus, que acha mais legal chamar assim; nada no Gus é implantado, são módulos vestíveis (§7.4). Decisão do líder de 26/12/2026.
3. **Patch/Recompilação** (Gus, save-point) → Consertos narrativos + melhorias de tier + troca de lado na árvore de habilidades, fora da luta, a **13 cr por divisão trocada** `//PLAYTEST` (decisões do líder de 30/12/2026; `arvores-de-habilidade.md` §1)

**Nenhuma estação do grupo fabrica carta** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 42): as estações fazem só poções, cartuchos, calibrações e implantes; carta vem de loja, saque e achado (`deck-mao-sistema.md` §6.1), e a cópia caseira ou pirata continua na bancada do mercado negro, com os riscos dela (`cartas-hardware-pirataria-energia.md` §15). A Patch/Recompilação continua com os consertos e as melhorias de tier, que não fabricam carta (decisão do líder de 23/12/2026).

### 7.2 Poções (5 receitas, Bancada de Compilação / Jaci)

| # | Nome | Tier | Ingredientes | Efeito mecânico |
|---|---|---|---|---|
| P1 | Ampola de Regen | 1 | 3 | status `Regen` mag 3 / dur 3 |
| P2 | Ampola de Antídoto | 1 | 3 | Dispel Poison/Corrode + imune DoT 2 turnos |
| P3 | Life Ampola | 2 | 5 (1 raro) | reativa companion incapacitado |
| P4 | Ampola de Sobrecarga | 2 | 5 | `Haste` mag 1 + +2 mana próximo turno |
| P5 | Ampola Recursiva | 3 | 8 (1 componente-boss) | cura recorrente por 5 turnos (1,1,2,3,5) + `Shield` |

### 7.3 "Armas" = Cartuchos Tavus-Drive + upgrades de stat (Forja de Firmware / Gus)

**Cartuchos passivos** (modulam resolução de cartas sem criar carta nova, porque carta não se fabrica: GDD §9 e `docs/decisoes-do-lider.md`, linha 42):

| Nome | Efeito |
|---|---|
| Cartucho de Foco | +1 Power em cartas de 1 família escolhida |
| Cartucho de Cadência | 1ª carta do turno custa -1 mana |
| Cartucho de Eco | combos casados ficam 15% mais fortes no T1 (§7.6) |

**Upgrades de stat** (calibração de firmware):

| Nome | Efeito |
|---|---|
| Calibração de Atk | +Atk flat (sigmoid, cap Tier 3) |
| Calibração de Def | +Def flat |
| Sincronização de SPD | +Spd (afeta o relógio de ação, `combat.md` §4) |

**O que ocupa vaga no Tavus-Drive** (decisões do líder de 30/12/2026): os três cartuchos, o Cache de Pulso (§7.4), as cinco **peças de mestria**, uma por família de carta (`deck-mao-sistema.md` §5), e o **Realocador**, que dá uma carta a mais na mão do Gus (`deck-mao-sistema.md` §3), disputam as mesmas vagas com a lanterna, o Módulo de Rastro e a filmadora. São 13 peças para 2, 3, 5 e 8 vagas, que a história abre (`../pillars.md`, Pillar 3). O Emissor do Tesla vai na placa do rádio do padre Landell e não ocupa vaga.

**Peça principal do Tavus-Drive não se vende** (decisão do líder de 30/12/2026, verbatim: "Não. Ninguém compra peça mexida ou manchada de chocolate ou arranhada no rótulo."). Os ajustes e os cartuchos ficam fora desta regra. Se o Gus põe uma peça principal no balcão de qualquer loja, o lojista recusa com uma de cinco falas sorteadas (`docs/narrative/dialogos/falas-dungeons-extras.md`, "Recusas do lojista"), o Gus guarda a peça e nada muda na mochila.

**Nome do dia a dia e nome técnico** (decisão do líder de 30/12/2026, verbatim: "Aprovar os dez (Recomendado)"): cada peça tem dois nomes, o coloquial, de todo dia, e o técnico, dito por quem mexe em tecnologia (regra de 26/12/2026, entrada das 00:23). Lente, Antena, Co-processador e Amplificador (§7.4) ainda não têm nome técnico, nem proposta.

| No dia a dia | Nome técnico |
|---|---|
| Módulo de Rastro | Trás-Trace |
| Módulo de Leitura | Fetch-Decode |
| Módulo de Achados | Flash-Repo |
| Módulo de Energia | Buck-Boost |
| Módulo de Visão | Fly-Back |
| Emissor do Tesla | Spark-Gap |
| Cache de Pulso | Pre-Fetch |
| Cartucho de Foco | Q-Factor |
| Cartucho de Cadência | Warm-Start |
| Cartucho de Eco | Phase-Lock |

### 7.4 Módulos vestíveis (5, ancorados no triângulo Pillar 3: NUNCA cria 4º vértice)

> Categoria que o jogador vê: **módulos vestíveis ligados por fio ou sem fio por pink-thumb** (decisão do líder de 26/12/2026, 08:14; nome da tecnologia de 26/12/2026, 08:23). Nada no Gus é implantado.
>
> **Encaixe (decisão do líder de 30/12/2026):** Óculos e Matriz Ortodôntica levam **uma peça cada**; no Tavus-Drive, o Cache de Pulso ocupa uma vaga (§7.3).

| # | Implante | Vértice | Efeito |
|---|---|---|---|
| I1 | Lente de Varredura Profunda | Óculos | Scan revela buffs/debuffs + quando o alvo volta a agir no relógio de ação |
| I2 | Antena de Longo Alcance | Matriz Ortodôntica | Gambito-Prever +1 turno à frente |
| I3 | Cache de Pulso | Tavus-Drive | guarda até 1 de mana não usada no turno e a passa ao turno seguinte (decisão do líder de 30/12/2026); a mana guardada é vazão, não carga da bateria (`combat.md` §5) |
| I4 | Co-processador de Gambito | Óculos | Gambito-Reordenar custa 1 AP em vez de 2, e o empurrão é o do nível (§7.6) |
| I5 | Amplificador Ortodôntico | Matriz Ortodôntica | Scan vira passivo (0 AP) contra 1 tipo extra |

### 7.5 Consertos (Patch/Recompilação — narrativo/scriptado, NUNCA durability)

Hardware **nunca quebra por uso normal**. Conserto = consequência narrativa pontual da sabotagem do Dante (foreshadow canônico):
- Boss danifica vértice em cutscene scriptada → Recompilação (custo crédito OU componente, 1× pontual).
- Pós-reveal traição Dante → puzzle de "limpeza de rootkit" (não craft, não consumo de recurso).
- Sabotagem progressiva → opt-in em save-points, nunca obrigatório.

**Regra dura: zero durability sistêmica.** Nenhum tax de engajamento. Pillar 4 inegociável.

### 7.6 Melhorias de Tier (T1→T2→T3)

Método: **recompilação over o item existente** (não receita nova separada).

```
T1 → T2:  item T1 + 1 componente-upgrade + ~150 cr
T2 → T3:  item T2 + 1 componente raro/boss + ~400 cr
```

Curva **sigmoid** (`../gdd.md` §7): platô em T3, sem power-creep exponencial. As onze peças de §7.3 e §7.4 têm três níveis, e o terceiro, pago com componente raro ou de chefe, deixa escolher 1 de 2 jeitos (decisões do líder de 30/12/2026). As cinco peças de mestria e o Realocador (§7.3) não têm nível. Tudo a testar `//PLAYTEST`:

| Peça | T1 | T2 | T3, um jeito | T3, o outro jeito |
|---|---|---|---|---|
| Cartucho de Foco | +1 de força nas cartas de uma família | +2 | +3 numa família | +2 em duas famílias |
| Cartucho de Cadência | a primeira carta do turno custa 1 de mana a menos | 2 a menos | 3 a menos na primeira | 2 a menos na primeira e 1 a menos na segunda |
| Cartucho de Eco | combo 15% mais forte | 24% | 38% | 24%, e o combo devolve 1 de mana, uma vez por turno |
| Calibração de Atk | +1 | +2 | +3 | +2, e o golpe básico +5 |
| Calibração de Def | +1 | +2 | +3 | +2, e +5 ao se defender |
| Sincronização de SPD | +1 | +2 | +3 | +2, e age primeiro na luta |
| Lente de Varredura Profunda | detalhes de um inimigo por uma volta | por três voltas | detalhes do alvo e de mais dois | o básico de todos do mesmo tipo |
| Antena de Longo Alcance | prevê 1 turno a mais | 1 a mais, e a primeira previsão é de graça | 2 turnos a mais | 1 turno a mais, em dois inimigos |
| Cache de Pulso | guarda 1 de mana | guarda 1 e começa a luta com 1 | guarda 2 | guarda 1, e a primeira devolução da luta vem em dobro |
| Co-processador de Gambito | o empurrão atrasa 5 | 8 | 13 | 8, e a primeira troca de ordem é de graça |
| Amplificador Ortodôntico | examina de graça 1 tipo comum a mais | 2 tipos comuns | 3 tipos comuns | 2 tipos comuns e 1 de elite |

- **Cadência:** o custo nunca passa de 0 para baixo.
- **Co-processador:** o empurrão se conta na medida do relógio de ação (`combat.md` §4), e cada inimigo só é empurrado uma vez por turno.

### 7.7 Custo de craft

**Componentes OU um preço maior em crédito** (mesmo modelo da Life Ampola): player decide entre coletar ingredientes ou pagar mais caro. Sem hard-stuck; sink adicional de crédito.

### 7.8 Ingredientes (18, distribuídos por família/zona)

| # | Nome | Tipo | Fonte | Raridade |
|---|---|---|---|---|
| 1 | Seiva Recursiva | Selve | drop Bio/Selve | comum |
| 2 | Esporo Sintético | Selve | drop Selve (T5 Solo) | comum |
| 3 | Capacitor Sucateado | eletrônico | drop Periferia / compra | comum |
| 4 | Fio Condutor | eletrônico | drop Elétrico/Metal | comum |
| 5 | Fragmento de Dado | cripto | drop Criptográfico | comum |
| 6 | Cristal Bioluminescente | Selve | drop Selve (Biolum.) | incomum |
| 7 | Núcleo de Latão | eletrônico | drop Cinético/Catedrais | incomum |
| 8 | Ressonador Sônico | eletrônico | drop Sônico/Silêncio | incomum |
| 9 | Chave de Decriptação | cripto | drop Cripto/Mirage | incomum |
| 10 | Bio-gel Estável | Selve | compra (hospital/Jaci) | incomum |
| 11 | Lente Polida | eletrônico | compra / drop raro | raro |
| 12 | Antena UHF Rara | eletrônico | drop mini-boss | raro |
| 13 | Esporo-Mestre | Selve | drop inimigo-mestre (Knowledge-gated) | raro |
| 14 | Dado Íntegro | cripto | drop raro / puzzle | raro |
| 15 | Liga de Acaceiro | Selve | drop curado raro | raro |
| 16 | Núcleo de Recompilação | universal | compra cara (crédito) | incomum |
| 17 | Componente-Boss: Núcleo Quente | boss | drop boss único | épico |
| 18 | Componente-Boss: Fragmento Locke | boss | drop boss (Sterling) | épico |

Anti-grind: ingredientes raros/épicos vêm de Knowledge-gated drops (inimigos-mestre/boss únicos, poucas aparições). Herda o anti-grind do XP differential automaticamente — não dá pra farmar trash mob pra conseguir componente-boss.

### §7.9 Pedágio de bancada de terceiro e rede grátis do Tusk

**Status:** aprovado pelo criador (2026-07-12). Cross-ref: [`21-helion-tusk.md`](../roster-analogos/21-helion-tusk.md) §"Rewards".

**Regra geral:** craft numa bancada que NÃO é uma das 3 estações da party (§7.1: Bancada de Compilação/Jaci, Forja de Firmware/Gus, Patch/Recompilação/Gus) cobra um **pedágio de acesso de 13 cr fixo por uso** (Fibonacci), em cima do custo normal do craft (§7.7). As 3 estações da party seguem 100% grátis — sem mudança.

**Mercado negro (decisão do líder de 26/12/2026, 10:51):** a taxa de bancada do mercado negro é paga em token-rádio, 5 por uso (tabela provisória, `cartas-numeros-proposta.md` §10). O pedágio de 13 cr desta seção segue como está até o líder confirmar se a bancada do mercado negro é a mesma bancada de terceiro aqui descrita.

**Reward do Tusk:** ao concluir a missão-capstone (§2.1), a party ganha acesso grátis pra sempre à **rede de 5 bancadas do Tusk** (1 na Montadora Confluência + 4 nas frentes do consórcio dele, ver `21-helion-tusk.md` §"Fluxo da missão"): o pedágio de 13 cr zera nessas 5 estações especificamente, pelo resto do jogo. Economia poupada estimada em **~130-195 cr** no pós-jogo (10-15 usos × 13 cr).

- **Hardcore reseta a rede grátis também** — consistente com o save isolado (§2.1): a concessão está ligada ao save daquela corrida, não é permanente cross-save.
- **Plantio narrativo (2 menções cedo, antes da capstone):**
  1. **Ato 1:** um NPC artesão avisa a party que "bancada não é de graça, treze créditos" — primeira fricção com o pedágio, tom informativo, sem drama.
  2. **Meio de jogo:** numa das empresas do consórcio do Tusk (cadeia "Em Busca do Mega-Empresário", `21-helion-tusk.md`), a party PAGA o mesmo pedágio de 13 cr antes da capstone — pro "grátis pra sempre" do fim virar concessão GANHA (payoff), não um freebie que cai do nada.
- **Balanceamento:** é fricção de conveniência, NÃO sink essencial — Hospital (§3), ingrediente e melhoria de tier (§7.6) seguem cheios e obrigatórios. É reward de pós-endgame; não relaxa a escassez de crédito já estabelecida em §2/§3.

---

## §8. Estimativa de implementação (F3-Alpha)

| Etapa | Sessões |
|---|---|
| Doc canônico + planilha de simulação | 2.5 |
| Records POCO (Recipe, Ingredient, CraftStation, Implant) | 1 |
| CraftService (resolução determinística + testes) | 1.5 |
| Integração PlayerBus (crédito, inventário, drops) | 1 |
| Aplicação implantes/cartuchos no CombatActor | 1.5 |
| Melhoria de tier | 1 |
| UI de craft (Diário do Gus / estação) | 1.5 |
| Consertos narrativos (hooks scriptados) | 0.5 |
| QA adversarial (arbitragem, dominância, hard-stuck) | 1 |
| **Total F3-Alpha** | **~11.5 sessões** |

---

**Última revisão:** 30/12/2026: peça principal do Tavus-Drive não se vende, e os dez nomes técnicos (§7.3), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: quem deve ao Hospital vende token à Gargi, mas não compra token dela com crédito até pagar (§2.4, §3.3.2), pela decisão do líder de 30/12/2026. Revisão anterior: 30/12/2026, 11:50: a patrulha no teto por tipo (§2.2, §2.4), o crédito da Gargi no abate e a compra em token fora do bloqueio da dívida (§2.4, §3.3.2), a carta pirata que ninguém compra (§2.4) e o nome do Realocador (§7.3, §7.6), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026, 11:00: a patrulha paga 3 tokens e a missão 13, o câmbio da Gargi e a venda por token fora do abate da dívida (§1, §2.4, §3.3.2); o atendimento fora do hospital só em crédito e na hora, e no Difícil tira a fraqueza (§3.1); o Realocador, 13 peças para as vagas (§7.3), e os três níveis das onze peças (§7.6), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026 (dinheiro e peças): o token-rádio vem da venda do achado, sem troca direta entre as moedas (§1, §2, §2.4); a sessão rápida é o atendimento fora do hospital, a 89 e 144 cr (§3.1); a mestria conta só o primeiro uso de cada carta por luta (§3.4.5, §3.5); a troca de lado na árvore (§7.1); o que ocupa vaga no Tavus-Drive (§7.3, §7.4), o efeito do Cache de Pulso (§7.4) e a escolha de 1 de 2 jeitos no último nível das onze peças (§7.6), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: o bilhete do baú do altar da Catedrais #2 transfere os créditos por um código, única exceção à regra do achado (§2), pela decisão do líder de 30/12/2026. Revisão anterior: 26/12/2026, 15:11: o baú do altar da Catedrais #2 nas fontes de crédito, de 0 a 5 cr por sorteio, uma vez só por partida (§2), pelas decisões do líder de 26/12/2026, 14:16, 14:20 e 15:11. Revisão anterior: 26/12/2026 (preços): a âncora de 1 crédito = 1 dólar para bens e serviços comuns, com a pesquisa de 26/12/2026 para a lista inteira, e o token-rádio = 3 créditos (§1); o hospital varia com a dificuldade na escala de 90 a 180, número por nível por decidir (§3.1); a taxa de bancada do mercado negro em token-rádio (§7.9), pelas decisões do líder de 26/12/2026 (10:16, 10:51, 12:29 e 13:29). Revisão anterior, mesmo dia: o nome da categoria "Implantes" registrado na Forja de Firmware (§7.1, item 2), que fica por escolha do Gus, pela decisão do líder de 26/12/2026; o token-rádio é explicado pelo Seu Bertoldo no primeiro encontro, e o saldo aparece daí, antes das cartas piratas (§1), pela decisão do líder de 26/12/2026 (12:29, e 11:35 para quem explica); "moeda" é gíria para token-rádio. Revisão anterior: 23/12/2026: selos de domínio do Bestiário com os nomes Visto, Conhecido e Dominado, no §2.2 e no §3.4, pela decisão do líder de 23/12/2026 que deu os cinco metais aos níveis das conquistas (`conquistas.md`); §2, §2.2, §2.3 e §3.1 pelas decisões do líder de 23/12/2026 sobre as contradições achadas na aplicação (a luta marcada no mapa paga uma vez só; o desconto da carta pirata segue por modo, exceção ao botão único da dificuldade; a folha decide o acerto entre dominar um tipo e o teto do Hardcore; a queda dos companheiros tem teto na soma); antes, no mesmo dia, §0.5, §2, §2.1, §2.2, §2.3, §3.1, §3.3 e §3.5 pelas decisões do líder de 23/12/2026 sobre a revisão da economia; pela mesma revisão, a dívida máxima de ~72 cr quitada em ~18 vitórias (§3.3.2) e o preço maior em crédito (§5, §7.7); e, mais cedo, §2, §2.2 e §7.1. Revisão anterior: 2026-08-25, mesma data, mais uma rodada (§5.5 extraída inteira para
`comidas-ingredientes-craft.md`, GW-33: economia de crédito e sistema de comida mudam por razão
diferente; decisão do líder sobre a forma da extração, verbatim: "opcao um e deixe o ponteiro no
economia.md para o novo arquivo". Nenhuma outra seção deste documento foi renumerada ou tocada;
§5.5 continua existindo como número, vazio, só como ponteiro). Revisão anterior, mesma data
(§5.5.1e/f + §5.5.4: o líder fecha as
DUAS ÚLTIMAS comidas ainda com marcador de pendência: pizza de atum (buff pequeno em toda a
party, dura até o próximo descanso, amarrado à mecânica de dormir que nasceu na mesma sessão em
`modos-morte.md` §5 sinalização 4, e por isso ainda depende da resposta do Gus Dragon pro resto
daquela mecânica) e macarrão ao molho pesto (limpa veneno e corrosão, especificamente, formando
par com o macarrão ao alho e óleo, um previne, o outro limpa, amarrado como teto de escopo
contra a Ampola de Antídoto `P2` já canônica). Com isso, nenhuma das doze comidas segue com efeito
em aberto. Fecha também onde se cozinha: a cozinha do apartamento Vance, usando a caderneta de
receitas já canônica de Gargi Vance (`in-world-docs.md`, Documento 19), não uma "bancada de
cozinha" nova, termo que fica confirmado como não sendo do líder). Revisão anterior, mesma data,
mais uma rodada (§5.5.1a/b/c/d: o líder fecha o
efeito de quatro das seis comidas que ainda estavam com ⚠️: churrasco (cura leve de toda a
party, com amarra de preço escalando por tamanho de party), pastilha de menta (consumo sem
custo de turno, restrito ao overworld, restrição que É o efeito), macarrão ao alho e óleo
(imunidade temporária a um tipo de efeito negativo, com a Ampola de Antídoto `P2` como
precedente/teto de escopo) e pão de alho (escudo temporário reusando o `Shield` de
`combat.md` §9, mais fraco que o Shield da ação de Defender). Pizza de atum e macarrão ao
molho pesto seguem ⚠️ abertas, sem efeito sugerido. Corrige também a premissa do churrasco:
é item comum, sem restrição de transporte, não vira bônus de descanso). Revisão anterior,
mesma data, mais uma rodada (§5.5.2a/b/c: fecha as duas lacunas que
a expansão anterior deixava nomeadas, a origem dos oito ingredientes de craft ("2+3": loja/negociação
com personagens mais drop travado por conhecimento, E exploração do mundo; exclusão explícita de
drop de inimigo comum repetido) e o papel de cada um (cozinhar/temperar/insumo técnico, atribuído só
onde nome de ingrediente ou de prato já diz: Alho/Manteiga/Atum em lata cozinham; Orégano/Páprica/
Tempero composto seco temperam; Queijo parmesão ralado e Camarões sem casca ficam EM ABERTO; nenhum
mostra evidência de insumo técnico). Sinaliza, sem confirmar, um possível segundo papel de temperar
pro Alho, e registra que "bancada de cozinha" não tem precedente em canon nenhum: se existir, é
sistema novo, e a própria existência/nome dela não pôde ser verificada contra o ditado original.
Revisão anterior, mesmo dia (expansão §5.5: o líder dita, direto, a ampliação de
quatro para **doze comidas** mais **oito ingredientes de craft**; fecha a lacuna fôlego-do-corpo ×
energia-de-ação para água com gás, extensiva ao sanduíche de queijo; liga ingrediente a comida só
onde o nome já diz — pão de alho/Alho+Manteiga, pizza de atum/Atum em lata+Orégano, macarrão ao
alho e óleo/Alho; seis comidas citadas sem efeito ficam marcadas ⚠️, nenhum efeito sugerido no
canon; `cartas-hardware-pirataria-energia.md` §5 fecha em paralelo se a bateria craftada herda os
riscos da pirata comprada). Revisão anterior, mesmo dia: 2026-08-25 (adição §5.5, catálogo dos
quatro lanches como itens de cura; suco de limão e água com gás ganham efeito e viram matéria-prima de craft de
bateria de baixa qualidade, canonizado em `cartas-hardware-pirataria-energia.md` §5). Revisão
anterior: 2026-08-01 (adição §0, doutrina do
comedimento: "quem é comedido sofre menos
no final, o esbanjador sofre mais", canonizada pelo líder e escalonada por periculosidade do
inimigo; régua de validação aplicável a toda mecânica de economia nova; auditoria de coerência e
mapeamento de mira por tier derivados em `proposta-economia-comedimento.md`, ainda PROPOSTA).
Revisão anterior: 2026-07-12 (adição §2.1 recompensa de missão-capstone Helion Tusk
e §7.9 pedágio de bancada de terceiro/rede grátis do Tusk; specs aprovadas pelo
criador, cross-ref `21-helion-tusk.md` §"Rewards"). Revisão anterior a essa: 2026-07-06
(canonização `ECONOMIA-HOSPITAL-DOC`: cross-refs explícitos §3.3 + §3.5 vitória, sem números
novos). Economia mínima = canon VS. Craft = spec F3-Alpha.
