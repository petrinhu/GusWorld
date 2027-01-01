# Sistema de Deck e Mão (cartas comuns × especiais)

**Status:** ARQUITETURA FECHADA no brainstorm colaborativo com o criador (2026-07-16). Números exatos (tamanhos, taxas, preços) = `//PLAYTEST`. Catálogo das comuns + tela de montagem = frentes próprias (ver §9). Substitui a versão de definições-base de 2026-07-15.

Cross-ref: `docs/design/mecanicas/mini-mapa.md` §0.1 (loot), `docs/design/mecanicas/economia.md` (crédito), `docs/tech/adr/ADR-016-techmagic-effect-engine-data-driven.md` (motor de efeitos), `GODS_LAWS.md` GW-25 (save assinado = base anti-tamper), `docs/design/mecanicas/cartas-technomagik.md`, `docs/design/mecanicas/capacitor-item.md`.

O efeito de cada carta é ortogonal a este sistema: o motor techMagic (ADR-016) já executa os efeitos; este doc é o **meta-layer** de QUAIS cartas você traz e usa.

---

## 1. Duas classes de carta (decisão do criador)

- **Cartas COMUNS — para TODOS os personagens.** São **já compiladas** (equivalem a *apps prontos que qualquer um usa*). Cada personagem (Gus + os 6 companions) tem seu próprio conjunto.
- **Cartas ESPECIAIS — SÓ do Gus.** As **históricas (20 mestres do Codex)** + a de **Helon Tusk**. São cartas **"para compilar"**, e **compilar só o Gus faz** (canon: Gus = compilador universal, `CHARS.md` + `docs/narrative/characters/gus.md`). O motor é agnóstico por-ator; a exclusividade é trava de CONTEÚDO (só entram no deck do Gus).

---

## 2. Modelo da mão — LOADOUT DETERMINÍSTICO (decisão-âncora)

**TCG pela CONSTRUÇÃO, não pelo azar.** Pesquisa (Magic/Pokémon vs Hearthstone/Marvel Snap): o gênero moveu-se de "variância de compra" (mana screw/flood, frustração) para **menos sorte, mais decisão**. O GusWorld leva isso ao limite, porque o pillar é *"vence por lógica/otimização, não por sorte"* + *"natureza é matemática rígida, não caos"* + motor determinístico (conta cada saque de RNG).

- **Sem compra/sorteio em combate.** A MÃO é um conjunto FIXO de cartas que você monta (loadout); todas ficam disponíveis o combate inteiro, limitadas só por **mana/AP** + **recarga/1×-batalha** (especiais seguem o gate `specials_cast_` já existente).
- A profundidade vem de **o que você traz** (loadout dado o limite de mão) + **em que ordem joga** (curva de mana, combos como Hipotenusa/diversidade do Haineck), NÃO da sorte do saque.
- **Não há tela de "mão inicial"/mulligan** — o mulligan dos TCGs só existe por causa do sorteio, que não temos.

---

## 3. Tamanho da mão (decisão: base por personagem, que cresce)

Limite de mão = **base por personagem** (identidade; o tanque segura menos), que cresce. Números = `//PLAYTEST`. No Gus, as cinco comuns da decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 41) são o ponto de partida, e a mão **cresce pela árvore de habilidade e pelo equipamento**, como os óculos e o Tavus-Drive (decisão do líder de 23/12/2026, 11:09). Entre os companheiros, só o Bento ganha uma carta a mais, por um nó da árvore dele (decisão do líder de 22/12/2026; `arvores-de-habilidade.md` §11, item 6). **A mão do Gus vai de cinco a sete comuns** (decisão do líder de 30/12/2026, a testar): uma a mais com o último ponto da árvore dele, seja qual for o lado escolhido (`arvores-de-habilidade.md` §1), e uma a mais com o **Realocador**, peça do Tavus-Drive que ocupa vaga (`economia.md` §7.3). O nome vem da lista que encheu e pede um espaço maior.

---

## 4. Estrutura: bolsa → mão (um nível)

- **DECK/BOLSA = a coleção do personagem** (tudo que ele possui), num **slot de inventário**, com **capacidade upgradável** (§8c). **No Gus, a bolsa é o bolso da roupa, sem objeto próprio** (decisão do líder de 30/12/2026, verbatim: "bolso da roupa, sem objeto especifico"), e a capacidade cresce quando a **Inácia**, mãe do Cauã, costura bolsos novos na roupa dele (mesma data, verbatim: "Alguém costura bolsos novos" e "A Inácia, mãe do Cauã (Recomendado)"). **A Inácia não cobra tokens** (decisão do líder de 01/01/2027, 16:41, verbatim: "1+3"): ela pede material forte que o jogador acha, e cada costura, a dos 55 e a dos 89, tem uma missão curta, duas no total. O roteiro das duas costuras está em `docs/narrative/roteiros-das-cenas-curtas.md`, cena 4 (aprovado em 01/01/2027, 17:39). Material: fita de cinto de carro na costura de 55 e lona de caminhão na de 89, ambas achadas em sucata. Missão da de 55: levar a caixa de comida da semana à entrada do ramal Norte dos Dutos e voltar, sem perguntar. Missão da de 89: trazer, antes do recolhimento da FIR no pátio do Distrito 4, um chassi de toca-discos Apex-Data, por desvio ou por luta.
- **MÃO = uma SELEÇÃO (loadout) do deck ativo** para a batalha. **A mão NÃO é um container — é uma lista de IDs que aponta pro deck ativo** (invariante anti-dup, §7).
- Sem nível intermediário de "deck curado": a única escolha significativa é a MÃO.
- **Gus:** mão comum normal, como todos (no Gus, cinco comuns, a base de §8c) **+ 1 espaço DEDICADO só pra especial** (decisão do líder 2026-07-16; garante a identidade de compilador sem competir com comuns nem torná-lo dominante). **O espaço é único e aceita especial ativa, passiva ou híbrida (mista), uma por luta** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 41; categorias em `cartas-technomagik.md` §2.3). **O playtest mede se alguém equipa passiva.** `//PLAYTEST`. A SUPER tem slot próprio, fora das cinco comuns e do espaço de especial (decisão do líder de 23/12/2026; `cartas-technomagik.md` §2.4).

---

## 5. Montagem da mão — quando (decisão: bancada + swap de emergência)

- **Default: na BANCADA, fora do combate** (menu de deck em pontos seguros: cidade, save points e entre batalhas fora de dungeon). **Dentro de uma dungeon, a mão só se troca nos pontos de descanso** (decisão do líder de 01/01/2027, 16:43, verbatim: "Só nos pontos de descanso (Recomendado)"). Pedido da decisão, e não fala do líder: cada dungeon tem pelo menos um ponto de descanso. O combate SEMPRE abre com a mão pronta → **zero tela no meio do fluxo** (preserva o ritmo). Como equipar antes de sair. **A coleção e a mestria das cartas também vivem na bancada** (decisão do líder de 07/12/2026). **Mestria (decisão do líder de 30/12/2026):** conta o uso de qualquer um do grupo, e só o primeiro uso de cada carta por luta; uma carta chega ao máximo em 13 lutas `//PLAYTEST`; quando três cartas comuns da mesma família chegam ao máximo, a família dá uma **peça de mestria**, um encaixe do Tavus-Drive com um efeito pequeno e sempre ligado. São cinco peças, uma por família (as cartas `Universal` do Dante não são de nenhuma das cinco e ficam fora da conta, como as especiais dos cientistas), e cada uma ocupa uma vaga do Tavus-Drive (`../pillars.md`, Pillar 3). **O que cada peça faz** (decisões do líder de 30/12/2026; números `//PLAYTEST`): **Elétrica**, a primeira carta elétrica da luta custa 1 de mana a menos; **Bioquímica**, o primeiro veneno da luta dura 1 turno a mais; **Sônica**, a primeira interferência da luta dura 1 turno a mais; **Cinética**, o primeiro empurrão da luta atrasa 8 em vez de 5, na medida do relógio de ação; **Criptográfica**, o primeiro exame é de graça.
- **Válvula tática:** dá pra reconfigurar a mão **no meio da batalha gastando 1 ação/turno** (raro, para emergências). A troca mexe só nas comuns: o espaço de especial fica com a mesma especial a luta inteira, porque a especial é uma por luta (`docs/decisoes-do-lider.md`, linha 41).

---

## 6. Aquisição e descarte

### 6.1 Adquirir (decisão: multi-canal determinístico + achados híbridos)
- **Especiais (Gus):** vêm **SÓ in-game, por progresso NARRATIVO** (a party resolve a prova, e o Tavus-Eco do mestre, com o rádio do padre Landell sintonizado no artefato, estende a mão, e a carta já pré-compilada se forma na mão do Gus, com um formigamento, `cartas-technomagik.md` §2.3 e `CHARS.md` §8d — ver `technomagik.md`). **Nunca** compradas/craftadas/dropadas, e **classe PROTEGIDA** (não vão pro deck morto — ver §7). Confirmado pelo líder 2026-07-16. **Esta linha descreve só as 20 ESPECIAIS.** A SUPER (Tusk) NÃO é forjada nem compilada por ninguém: é carta original, achada, não entregue (correção 25/08/2026, decisão do líder; ver `cartas-technomagik.md` §2.1/§2.4). Este documento ainda não descreve o mecanismo específico de aquisição da SUPER; o que fica fixo aqui é só que ela segue classe protegida junto das ESPECIAIS (§7 invariante 9).
- **Comuns — espinha determinística (você sempre consegue o que precisa, sem grind):**
  - **Loja "app store" (crédito):** compra o que quer. Casa com "faz-se dinheiro com trabalho" + a metáfora de app. **Lojas compram E vendem** cartas.
  - **Loot de repositórios/missão/luta:** GARANTIDO (recompensa fixa de arco/beat) **E ALEATÓRIO** (drop de missão/combate — variância de COLEÇÃO, não de combate; ok com o pillar anti-sorte porque não decide batalha, só engorda a coleção). Decisão do líder 2026-07-16.
  - **Carta não se fabrica, só se copia** (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 42): nenhuma estação do grupo transforma material em carta, porque as estações fazem só poções, cartuchos, calibrações e implantes (`economia.md` §7). A cópia caseira ou pirata fica na bancada do mercado negro, com os riscos dela (`cartas-hardware-pirataria-energia.md` §15).
- **Achados na exploração — camada BÔNUS (nunca gate de progressão):** modelo **híbrido**:
  - **Maioria VISÍVEL/colocada** (brilho no chão, baú, drop) — determinístico, você vê e pega, zero grind.
  - **Zonas de grama especiais com encontro-surpresa OCASIONAL** — probabilístico, mas com **pity/anti-streak** e **seed CONTÁVEL** (o motor conta o RNG). Diegético: *não é sorte, é a função recursiva da Selve produzindo a carta* (pillar "natureza é matemática rígida; anomalias = bugs"). Taxa baixa; caem **comuns/duplicatas** (pra venda e upload), nunca especiais.

### 6.2 Descartar — deck ativo × deck morto (decisão: pen persistente + saídas)
- **Deck MORTO = pilha PERSISTENTE, INERTE, ONE-WAY.** Carta movida pro deck morto **NÃO volta ao deck ativo — nunca** (regra dura do criador). Limite **por contagem** (não peso — peso é micromanagement chato para o público a partir de 14 anos).
- **Saídas do deck morto:**
  - **Upload/reciclagem (base):** vira crédito à taxa-base (**1 crédito/carta**), com mensagem diegética: *"seu código foi enviado ao repositório-commons e será reusado por devs precisando de ideia — você recebeu N créditos por essa doação."* (Carta = código: não some do nada, faz **upload**.) Pode ser automático com o tempo/ao salvar.
  - **Vender a NPCs do caminho:** NPCs errantes **compram** (só compra, paga possivelmente mais que a base). Encostar no NPC → menu {1-Conversar, 2-Comerciar, ...}.
  - **Lojas:** compram E vendem cartas (mercado). **Carta pirata ninguém compra:** nem loja, nem personagem, nem ferro-velho (decisão do líder de 30/12/2026; `cartas-numeros-proposta.md` §7.2).

---

## 7. INVARIANTES ANTI-EXPLOIT (inegociável — engenharia, não design)

Fecham as duas fraudes que o criador antecipou (duplicar carta; usar deck morto como slot extra), **por construção**:

1. **Carta = instância única com ID, vive em EXATAMENTE UM container** (deck ativo XOR deck morto). 
2. **A MÃO é uma SELEÇÃO (lista de IDs → deck ativo), não um container.** Carregar na mão não move nem copia → **duplicação impossível**.
3. **Deck morto é INERTE:** suas cartas **não contam na capacidade do deck ativo, não podem ser selecionadas pra mão, não podem ser jogadas** → não servem de "slot extra".
4. **One-way por código:** existe API `ativo→morto`; **NÃO existe** API `morto→ativo`.
5. **Venda/upload é ATÔMICO** (remove-do-container-DEPOIS-credita numa transação) e **idempotente**: carta sem container não vende de novo.
6. **Mão só puxa do deck ATIVO.**
7. Base de confiança: o save é **AEAD/HMAC assinado** — adulterar o arquivo quebra a assinatura. Os invariantes acima protegem contra bug de LÓGICA (o vetor real dentro do jogo).
8. O **deck morto persistente** é mais superfície → o `qa-engineer` DEVE ter testes dedicados de dup/slot-extra/one-way/atomicidade/round-trip no save.
9. **CLASSE PROTEGIDA — ESPECIAL/SUPER nunca vão pro deck morto** (Finding B do parecer de economia, 2026-07-16). São únicas (1 de 20 + a Super), só-narrativa, sem craft/drop/2ª chance: mandá-las pro morto (one-way) = **perda permanente de conteúdo único**. A lógica/UI do descarte **RECUSA** carta ESPECIAL/SUPER (guard por tier no service de descarte; custo ~1 `if`, risco altíssimo se faltar). Elas ocupam slot de deck normalmente, mas o único "descarte" possível delas é não-existente (ficam sempre). Teste dedicado do `qa-engineer`: tentar mandar especial pro morto → rejeitado.

---

## 8. Itens de bolsa (capacitor etc.) — sistema de slots SEPARADO

O **capacitor** (`capacitor-item.md`) e outros itens de bolsa **NÃO competem** com slots de carta — são um sistema de slots próprio, equipado à parte. O capacitor é modificador UPSTREAM das cartas elétricas (altera power/saltos antes do handler), não uma carta.

---

## 8b. Catálogo das cartas comuns — ESTRUTURA (fechada 2026-07-16)

Ancorado no canon (`combat.md §6`): as 5 famílias = especialidades dos companions; Gus = universal. Ataque básico é **ação inata (não-carta)** → as comuns são coloridas por família, **exceto as seis do Dante**, que são da família `Universal`, fora da roda de fraquezas (decisão do líder de 07/12/2026, `docs/decisoes-do-lider.md`, linha 37).

| Família | Companion | Identidade | Status |
|---|---|---|---|
| Elétrico | Cauã Volt | burst single-target | Stun |
| Bioquímico | Jaci Proxy | DoT/degradação | Poison/Corrode |
| Sônico | Linda Siren | área-CC/interrupção | Disrupt/Silence |
| Cinético | Bento Requiem | impacto/deslocamento | Knockback/Break |
| Criptográfico | Iara Lumen | utilidade/anti-buff | Expose/Decrypt |
| Universal (fora da roda) | Dante Grid | torres e coberturas (fortificação) | nenhum de família: Shield (utilitário) e, se o líder aprovar, o Firewall |

- **Template de arquétipos por família** (decisão do líder): desenha o molde 1×, instancia nas 5 (anti-OE). **~6-7 arquétipos:**
  1. **Jab** (mana 1, dano baixo, sem status) — o spam controlado.
  2. **Golpe+status** (mana 2, dano médio + o status da família).
  3. **Assinatura** (mana 3, a mecânica-cara: Elétrico=burst, Bio=DoT forte, Sônico=área, Cinético=deslocamento, Cripto=expose/anti-buff).
  4. **Status-puro** (mana 1-2, controle, pouco/zero dano — aplica o status forte).
  5. **Utilidade de classe** (o não-dano da cor: Bio=cura leve/regen, Cripto=scan+, Sônico=silence, Cinético=escudo/reposição, Elétrico=recarga/overclock).
  6. **Finalizador-sinérgico** (mana 3, bônus se o alvo JÁ tem o status da família — sinergia intra-família).
  7. (opcional por família.) Total = 5×6 = **30 comuns** de família, com um sétimo arquétipo opcional por família, mais as **6 do Dante** (`Universal`).
- **Gus (universal):** a coleção dele pode cruzar famílias (companions ficam travados na sua), adquirida como todos (compra/loot/acha, compete por crédito); a MÃO começa do mesmo tamanho (5 comuns + 1 espaço único de especial, este só do Gus) e cresce pela árvore e pelo equipamento (§3) → **a vantagem dele no começo = versatilidade de coleção, não mais slots**. Flag `IsUniversalCompiler` (canon F2-E.10, `combat.md §6`).
- **Dante (`Universal`):** as seis comuns dele seguem o mesmo molde, com os mesmos custos; como ele não tem status de família, o Golpe+status vira "a torre é o golpe" e o Finalizador cobra a sinergia com a torre do próprio Dante. O conteúdo das seis é **proposta, a ratificar pelo líder** (`cartas-comuns-statlines.md`, seção do Dante, item `D80`). O Gus não usa as cartas do Dante.

RESTA: **números `//PLAYTEST`** (em parecer com o `economy-designer`, 2026-07-16) + o **conteúdo real** de cada arquétipo × família (statlines) + playtest N=3.

---

## 8c. Números baseline (`//PLAYTEST` — parecer do `economy-designer` + decisão do líder 2026-07-16)

Todos afináveis no playtest N=3. O parecer completo (faucets×sinks, riscos-mestres) está no relatório do agente.

| Número | Valor | Nota |
|---|---|---|
| Curva mana→power | 1→3, 2→5, 3→8 | canon §2.2 (combat.md), mantido |
| Mão comum (base) | **5** | 83% do toolkit de 6 comuns da família = escolha real de loadout |
| Delta Bento (tanque) | **−1 (mão 4)** | trava de identidade; compensar em Def/HP (medir TTK com/sem Bento no N=3) |
| Crescimento da mão | no Gus, uma carta com o último ponto da árvore e uma com o Realocador, de **5 a 7**; no Bento, por um nó da árvore (§3). **COM TETO** (mão máx ≤ toolkit−1): **5** para quem tem só as 6 comuns da família, igual à base; no Gus, que junta cartas das cinco famílias (30 comuns), o teto da conta é 29, e a mão de 7 cabe com folga | sem cap a mão iguala o toolkit e mata a escolha no late-game (anti-snowball) |
| Slots especiais do Gus | **1** dedicado | decisão do líder (conservador; não competir com comuns, não abrir com 2 especiais fortes); aceita ativa, passiva ou híbrida, uma por luta (decisão do líder de 07/12/2026) |
| Deck/bolsa (capacidade) | **34 → 55 → 89** (progressão explícita, upgradável; no Gus, os bolsos que a Inácia costura, §4) | comporta 20 especiais + comuns no late-game |
| Deck morto (limite) | **8** + **auto-upload FIFO** ao encher | one-way; ESPECIAL/SUPER nunca entram (§7 inv. 9) |
| Upload ao commons (base) | **1 cr/carta** | abaixo da venda a NPC (3-5) e na loja (4-6), para a venda continuar valendo a pena |
| Compra de comum na loja | **12-18 cr** | ratio compra:venda ~3-4:1 (padrão do gênero) |
| Venda de comum | NPC **3-5** / loja **4-6 cr** | |
| Achado na grama (pity) | teto **13** encontros + **taxa-base ~10-15%/encontro** | pity = rede de segurança, não relógio |

A estrutura bolsa→mão (§4) define o deck em campo: a **mão-loadout (~5, até 7 no Gus)** é o que fica "em campo" por batalha.

**Riscos-mestres a vigiar no N=3 (do parecer):** (1) perda permanente de especial por bolsa cheia — RESOLVIDO por §7 inv.9; (2) reconciliação comum/especial — RESOLVIDA pela evolução de pillar 2026-07-16; (3) mão que cresce sem teto — RESOLVIDA pelo teto da mão, na tabela acima.

---

## 9. Faseamento + frentes abertas (execução)

**Contra-argumento anti-OE (dev solo):** o loadout funciona SEM o mercado de NPC. Fasear:
- **MVP:** deck ativo + mão (loadout) + bancada + aquisição por loja/loot + achados visíveis + **descarte por upload-em-crédito**. Já torna as cartas jogáveis.
- **Onda 2:** deck morto persistente completo + **NPC-trade / menu de diálogo {Conversar, Comerciar}** + mercado de loja (compra/venda) + grama-surpresa com pity.

**Frentes abertas (decisão/execução futura):**
- **TELA de montar a mão (bancada)** — brainstorm próprio, via **mockup HTML** (regra de UI); reflete o cockpit "Tático" + estética terminal. (`docs/design/mockups/`)
- **Números** (`//PLAYTEST`): base de mão por personagem e a mão do Gus de 5 a 7 (§3); capacidade do deck ativo; limite do deck morto; taxa-base de upload (1cr) e preço de NPC/loja; taxa/pity dos achados de grama.
- **Catálogo das comuns** — o conjunto real de "apps" por personagem, como se relaciona com as 5 famílias (frente de design + `economy-designer`/`lead-game-designer`).
- **NPC-trade:** menu de diálogo extra + fluxo de venda de carta (encosta → {Conversar, Comerciar, ...}).

---

## 10. Como conduzir

Frente de design colaborativa (não código imediato). Brainstorm DIRETO com o criador (`GODS_LAWS.md` global, L-10); cada decisão via AskUserQuestion. Implementação (pós-decisão) via agentes: `backend-engineer` (POCO de deck/mão/containers + invariantes + save), `gameplay_engineer` (loadout em combate, swap de emergência), `ux-ui-designer`/mockup (tela da bancada). Casa com CARTAS-BALANCEAMENTO e o motor de efeitos já entregue.
