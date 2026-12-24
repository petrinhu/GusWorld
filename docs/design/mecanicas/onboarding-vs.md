# Onboarding do Vertical Slice: Spec de Design
**Status:** Canônico. Ratificado Sprint 3 W2 2026-06-03. F2-D.6. Meta dos cinco minutos e roteiro alinhados à decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 48).
**Cross-ref:** GDD §4 (core loop), §6 (mecânicas-âncora), §8 (time-to-fun ≤5min N=3, até a primeira dedução em casa); `gus-abertura.md` §2 (beat 1, o quarto do Gus); `primeira-fatia-jogavel.md` (recorte da fatia); combat.md §3/§5/§10/§12/§13/§17; core-loop-exploracao.md §3/§4/§5; puzzle-gambito.md §7/§8; knowledge-progression.md §8; pillars.md (P1, P4, anti-pillar wall-of-text); `GODS_LAWS.md` GW-26 e GW-38.

**Convenção:** pt-br. Termos de game-dev no original (onboarding, just-in-time, time-to-fun, affordance, telegraph, gating, sandbox). Sem em-dash; usa vírgula, parênteses, dois-pontos.

---

## 1. Filosofia de ensino (just-in-time diegético)

O onboarding NÃO é um modo separado: é o início da campanha jogado uma única vez, onde cada mecânica entra **no instante em que o espaço a exige** (just-in-time). Três regras invioláveis (anti-pillar wall-of-text):

- **Ensina por fazer, nunca por ler.** Toda mecânica é introduzida por affordance visual (o sistema mostra que algo é interativo) + no máximo 1-2 linhas de fala do Gus em barra diegética (STUB de intent, prose final = narrative-writer). Zero pop-up de manual, zero modal explicativo bloqueante.
- **Diegese é o tutorial.** A interface JÁ é o triângulo de hardware (Pillar 3): "ensinar a usar os Óculos" = ensinar o jogo. Não há camada meta de "aperte X para Y" descolada do mundo.
- **Carga cognitiva crescente, um verb por vez.** O jogador aprende scanear, depois testar uma carta, depois deduzir; no combate, compilar, scanear, prever e combinar. Nunca dois verbs novos no mesmo momento.

**Por que serve Pillar 4:** Gus é um prodígio analítico de 11 anos que descobre padrões. O onboarding ENCENA isso: o jogador, como o Gus, deduz a regra observando o sistema reagir, não recebendo um briefing adulto. A descoberta é a fantasia. Pillar 1 (lógica vence força) exige que o 1º momento prazeroso seja uma dedução, não um acerto de reflexo, e essa dedução acontece em casa, antes de qualquer combate (§2, degrau 3).

## 2. Ordem de introdução das mecânicas (espinha dorsal)

Sequência por carga cognitiva crescente. Cada degrau só abre quando o anterior foi executado uma vez com sucesso. Os degraus 0 a 3 acontecem no quarto do Gus (`gus-abertura.md` §2) e fecham a meta principal dos cinco minutos (GDD §8). Os degraus 5 a 8 acontecem no primeiro combate e formam a meta secundária, medida à parte.

| # | Verb novo | Onde | Carga | Por que aqui |
|---|---|---|---|---|
| 0 | **mover** | quarto do Gus, apartamento Vance | motora | base motora antes de qualquer sistema; o Gus anda em oito direções e é desenhado nas cardeais, com câmera fixa em 3/4, e nada ensina a girar a câmera (GW-26) |
| 1 | **scanear** (fora da luta) | objetos do quarto (peças de reposição, deck guardado, foto da família, `gus-abertura.md` §2) | leitura passiva | scan grátis fora da luta (sem AP): ensina o verb-raiz "decifrar" sem custo nem risco (core-loop-exploracao §3). O scan mostra só que o objeto é interativo, o estado dele e a silhueta, nunca a regra (GW-38; decisão de 07/12, linha 30) |
| 2 | **testar uma carta** (compilar sem alvo) | bancada do quarto | ação | a carta-token testada no ar do quarto, sem alvo, com efeito de diagnóstico, que a abertura já prevê (`gus-abertura.md` §2) |
| 3 | **deduzir** | quarto | dedução | o jogador cruza as leituras do scan e o resultado do teste da carta e chega à primeira dedução que funciona; o jogo confere só a resposta certa. **Fim da meta principal** (GDD §8). Qual é a dedução segue em aberto no desenho do beat 1 (`gus-abertura.md` §2, "A BRAINSTORMAR") |
| 4 | (reforço de scanear e deduzir) | rua dos Distritos Inferiores e Dutos: investigação pelo scan e enigma de energia em três circuitos com o Cauã (`primeira-fatia-jogavel.md` §5.1, itens 2 e 3) | reforço em 2º e 3º contexto | mesmo verb dominante em outro enquadramento; nenhum verb novo |
| 5 | **compilar** 1 carta | primeiro combate, em dupla com o Cauã | ação | 1ª vez que jogar carta importa; mana=3 no turno 1 cobre 1 carta básica (combat.md §5) |
| 6 | **scanear** (combate, 1 AP) | mesmo combate | trade-off | revela fraqueza; ensina o custo de AP (combat.md §12). O inimigo está "borrado" sem isto (§3) |
| 7 | **prever** (Gambito-combate, 1 AP) | mesmo combate | predição | lê o IntentPreview do inimigo (telegraph 100% legível, ScriptedBrain, combat.md §13) |
| 8 | **combo** (pipeline 2 slots) | mesmo combate ou 2º turno | composição | fecha o core loop: scan informou, prever confirmou, combo é a resposta composta (combat.md §10) |

**Racional da ordem:** mover primeiro porque é a base motora. Scanear em seguida porque é leitura passiva (menor carga, e é o verb-raiz do qual os outros dependem). Testar a carta antes de deduzir porque o resultado do teste é um dos dados da dedução. A dedução fecha a meta principal porque é o momento prazeroso que o Pillar 1 pede. No combate, compilar antes de scanear-em-combate porque "jogar uma carta e ver dano" é o feedback mais imediato e gratificante (engata o jogador antes de pedir que ele gaste AP em informação). Scan-combate vem logo após para ensinar o trade-off de AP enquanto o engajamento está alto. Prever depois porque exige já entender que o inimigo tem intent. Combo por último no combate porque compõe os anteriores.

**O inimigo do primeiro combate:** na primeira fatia é o Sentinela-Bit, com a aparência e a história do autômato corrompido da saída dos Dutos, partindo dos números de combat.md e medido de novo para a dupla (decisão do líder de 23/12/2026). A §4 descreve o roteiro de tutorial com ele.

## 3. Gating diegético (corredor suave, não muro)

O jogo guia sem travar. Nunca um modal "você precisa fazer X"; sempre o espaço tornando a próxima ação a mais óbvia.

- **Gate da dedução em casa (degrau 3):** intenção entregue ao `level-designer`, sem layout fixado aqui: os objetos que o scan lê ficam no caminho óbvio do Gus, de modo que o jogador chega aos dados da dedução sem procurar. O realce de interativo é igual para todo objeto que entra na dedução, nunca filtrado pelo acerto. Nenhuma fala do Gus, da Gargi ou de outro personagem anuncia o padrão, nenhuma marcação de interface aponta a resposta, e a passagem não cede à insistência nem à tentativa exaustiva confortável (GW-38). Frase de guarda da GW-38: *"qualquer solução em que o jogo aponte a resposta contradiz esta decisão"*.
- **Gate de scan-combate (degrau 6):** o inimigo aparece com a silhueta **visualmente borrada/glitchada** e a barra de fraqueza marcada `???`. Atacar funciona (dano subtrativo básico sempre disponível, combat.md §11), mas o feedback visual de "alvo ilegível" convida ao Scan. O jogador PODE atacar às cegas, só não otimiza. Corredor, não muro (Pillar 1: info, não obrigação).
- **Gate de combo (degrau 8):** a pipeline (combat.md §10) fica visível e vazia; ao soltar a 1ª carta num slot, a UI destaca o 2º slot disponível. Affordance, não instrução.
- **Puzzle de patrulha:** não está na primeira fatia (`primeira-fatia-jogavel.md` §5.3). O gate dele vale onde a patrulha aparece na campanha (puzzle-gambito §7 e §8).
- **Anti-skip sem trava:** nenhum degrau exige um botão secreto. Todos são a ação mais natural dado o que o espaço apresenta. Acessibilidade: com o modo sem pressa ligado, toda escolha com tempo espera o jogador (pillars.md, Pillar 1); o onboarding não tem escolha com tempo. Num jogo novo, o jogo pergunta pelo modo sem pressa ao começar, e a escolha muda depois nas opções (decisão do líder de 23/12/2026). Na primeira vez que o jogo abre no computador, antes do logo, vem a tela curta de proteções, com as quatro escolhas de acessibilidade (decisão do líder de 23/12/2026; `docs/design/pillars.md`, Pilar 4, seção "Acessibilidade").

## 4. O 1º encontro como tutorial (luva-de-pelica)

**Fronteira crítica (DA-1 canon 2026-06-03):** o combate-tutorial roteirizado é **só o Sentinela-Bit** (Trash; números em combat.md). O Daemon-Guard (Elite; números em combat.md) NÃO entra no tutorial: ele vem logo após, como o 1º combate de verdade. Encontro completo de 2 inimigos com TTK 3-5 turnos cada estoura o tempo do tutorial.

Roteiro do Sentinela-Bit como tutorial (ScriptedBrain, intent 100% legível, combat.md §13):

- **Telegrafia clara:** o Sentinela-Bit telegrafa um ataque de baixo dano (Cinético) com 1 turno de antecedência via IntentPreview. Postura + ícone + barra de mira (multimodal, Pillar 4 a11y).
- **Dano não-letal por design:** com Gus HP34, o ataque do Sentinela faz dano calibrado para NUNCA chegar a fatal no tutorial (e a Análise Preditiva 1×/batalha, combat.md §2.1, é a rede de segurança final). Espaço para errar sem game over.
- **Trade-off "AP em scan vs AP em ataque":** o jogador tem AP=3. A descoberta-chave: gastar 1 AP em Scan revela a fraqueza Elétrica do Sentinela, e Cauã (Elétrico, Atk14) fecha o combate em menos turnos. Sem Scan, o jogador atacaria neutro e levaria mais turnos. O jogo deixa ele SENTIR a diferença: a 1ª batalha sem otimizar é vencível; a dedução "Scan vale o AP" é a recompensa cognitiva (Pillar 1). KnowledgeKills=0 no VS (±30% variância, combat.md §17), Scan ainda custa AP (passivo só com 8 kills, knowledge-progression §8).
- **Composição ativa:** Gus + Cauã. No tutorial o foco é Cauã exploitando a fraqueza.

## 5. Feedback de erro como ensino (combat.md §10)

O ERRO DE COMPILAÇÃO ensina as regras formais sem manual (Pillar 2: gramática com erros detectáveis). No onboarding, errar é didático, não punitivo:

- `ERRO DE COMPILAÇÃO: mana insuficiente (custa X, tem Y)` ensina o recurso mana sem nunca o ter explicado em texto.
- `ERRO DE COMPILAÇÃO: AP insuficiente` ensina o orçamento de ações.
- `ERRO DE COMPILAÇÃO: alvo inválido para <família>` ensina a relação família/alvo.
- `ERRO DE COMPILAÇÃO: Null requer Scan prévio` (se o jogador tentar Null cedo) ensina a pré-condição informacional, reforçando que Scan habilita ações.

O erro é texto curto + som curto (<150ms, GDD §4), nunca um modal bloqueante. Tentar e ver o erro É o tutorial da regra. Nenhuma regra de combate precisa de tooltip prévio porque o erro a ensina no momento do contato.

## 6. Encadeamento aos 3 sub-verbos e o reforço do verb dominante

O core loop (GDD §4: scan → planejar → executar → feedback → progress) tem 3 sub-verbos (scanear / compilar / prever). O onboarding os apresenta sequencialmente (§2), e o verb dominante, decifrar, se reforça em contextos diferentes:

- **Na primeira fatia:** a dedução aparece em casa (degrau 3), volta na investigação pelo scan nos Distritos Inferiores e no enigma dos três circuitos com o Cauã (degrau 4), e chega ao combate como leitura do inimigo (degraus 6 e 7). O jogador reconhece "é a mesma habilidade de decifrar" e sente que este jogo é sobre ler sistemas.
- **Fora da fatia, na campanha:** o puzzle-Gambito reforça "prever" num 2º contexto (puzzle-gambito §7). No combate, **prever** = ler a fila/intent do adversário (domínio: turnos); no puzzle, **prever** = ler o ciclo da patrulha e planejar a própria rota (domínio: espaço+tempo). Mesmo verb, vocabulário de UI distinto ("ronda"/"rota"/"passos" vs "turno"/"fila", puzzle-gambito §6): evita confusão cognitiva e barateia o aprendizado.

## 7. Orçamento de tempo (cabe em ≤5min)

Timeline-alvo do jogador novato (N=3 familiar), do primeiro input até a primeira dedução que funciona em casa. Cada janela é um limite superior conservador, a calibrar no playtest com o blocking do beat 1 (`gus-abertura.md` §2).

| Janela | Conteúdo | Verb introduzido | Acumulado |
|---|---|---|---|
| 0:00 a 0:55 | andar pelo quarto, câmera fixa | mover | 0:55 |
| 0:55 a 2:24 | scan nos objetos do quarto | scanear (fora da luta) | 2:24 |
| 2:24 a 3:19 | teste da carta na bancada, sem alvo | testar uma carta | 3:19 |
| 3:19 a 4:48 | cruzar as leituras e o teste até a primeira dedução que funciona | deduzir | **4:48** (dentro do limite de 5:00) |

**Meta secundária, medida à parte:** o tempo do início do primeiro combate até a vitória, com os degraus 5 a 8, tem alvo provisório de 3 a 5 minutos, com teto de 8, conferido no playtest (decisão do líder de 23/12/2026; GDD §8).

**Onde estão os riscos de estourar:**
- **R1 (alto):** o beat 1 tem duração alvo de 4 a 7 minutos (`gus-abertura.md` §1), e a dedução precisa caber antes do quinto minuto. Mitigação: o blocking do beat 1 precisa fechar a dedução antes do quinto minuto; a ordem das cenas dentro do beat segue em aberto (`gus-abertura.md` §2, "A BRAINSTORMAR").
- **R2 (médio):** o jogador explora o quarto sem escanear. Mitigação: poucos objetos interativos, no caminho óbvio (level-designer F2-G.1), com o realce igual para todos (§3).
- **R3 (médio):** o jogador trava na dedução. Mitigação: só pelo espaço (dados próximos, leitura clara do estado), nunca por dica, fala ou marcação que aponte a resposta (GW-38).

## 8. Hipótese falseável de playtest (N=3 familiar, GDD §8)

**Hipótese primária (falseável):** "Um jogador novato (Gus Dragon / [Iagows](https://github.com/iagows) / Petrus, sem briefing prévio) chega à primeira dedução que funciona, ainda em casa, com o scan nos objetos do quarto e o teste da carta, em ≤5:00 de gameplay real, sem que nenhum modal de texto seja necessário e sem ajuda."

**Métrica primária:** time-to-fun = tempo do start até o jogo conferir a primeira dedução certa do jogador, tendo ele escaneado ao menos um objeto do quarto e testado a carta. Cronômetro de gameplay (exclui pausas).

**Métrica secundária, medida à parte:** tempo do início do primeiro combate até a vitória, e quais dos degraus 5 a 8 o jogador executou. Não decide sozinha o refazer da meta principal.

**O que OBSERVAR (não perguntar, GDD §8 / Pillar de playtest):**
- Em que degrau o jogador trava (>30s parado sem ação) ou pede ajuda verbal. Esse degrau é o gargalo do onboarding.
- Se o jogador escaneia os objetos do quarto por conta própria ou passa por eles sem ler.
- Se o jogador usa o resultado do teste da carta na dedução ou deduz só pelas leituras.
- No combate: se o jogador descobre sozinho o trade-off "Scan vale o AP" (degrau 6) ou ataca neutro a batalha inteira. Se ataca neutro sem nunca scanear, o gate borrado (§3) falhou.
- Erros de compilação disparados: quais e quantos. Muitos do mesmo tipo = a regra não está sendo ensinada pelo erro, precisa de affordance melhor.

**Pós-sessão (não bloqueante):** 1 pergunta aberta ("o que você achou que precisava fazer e não conseguiu?") + "would play again?".

**Critério de REFAZER o onboarding (GDD §8):**
- time-to-fun > 5:00 em ≥2 dos 3 testadores, OU
- algum dos degraus 0 a 3 é gargalo (>30s travado) para ≥2 dos 3.
Qualquer um destes dispara revisão da ordem (§2) e/ou dos gates (§3), não adição de tutorial-texto (anti-pillar).

**Sinais do combate (meta secundária):** ≥1 testador termina o combate sem nunca ter scaneado (gate borrado falhou), ou algum dos degraus 5 a 8 é gargalo para ≥2 dos 3. Cada sinal dispara revisão dos gates do combate (§3), também sem tutorial-texto.

---

## Decisões Canonizadas (Sprint 3 W2 2026-06-03)

One-way doors ratificados pelo criador supremo.

| ID | Decisão | Escolha |
|---|---|---|
| **DA-1** | Escopo do combate-tutorial (1 ou 2 inimigos no time-to-fun) | **Só Sentinela-Bit no tutorial.** Daemon-Guard é o 1º combate "real" logo após, fora do cronômetro de 5min. Encontro canônico §17 permanece intacto. Protege a métrica time-to-fun ≤5min (GDD §8). |
| **DA-2** | Combo obrigatório para vencer o tutorial? | **Demonstrado/incentivado, NÃO obrigatório.** Vencer com cartas simples basta. Skill-floor baixo (Pillar 4 prodígio acessível); combo é skill-ceiling. |
| **DA-3** | Ordem scan-combate vs compilar | **Compilar primeiro, scan-combate logo após.** Feedback de dano engata o jogador antes de pedir investimento de AP em informação. |
| **DA-4** | Fala do Gus: texto on-screen ou mudo? | **1-2 linhas curtas do Gus em barra diegética não-bloqueante** (STUB; prose final = narrative-writer). Disambigua sem virar wall-of-text; dá voz ao Gus (Pillar 4). |

**DA-1 diante da meta vigente:** a justificativa de DA-1 liga o combate à meta dos cinco minutos, e a meta vigente conta até a primeira dedução em casa (GDD §8). A primeira fatia tem uma luta só, em dupla, e DA-1 continua valendo para ela: o inimigo é o Sentinela-Bit, medido de novo para a dupla (decisão do líder de 23/12/2026).

---

**Última revisão:** 23/12/2026: tela de proteções da primeira abertura (§3), pela decisão de acessibilidade do líder de 23/12/2026.

**Revisão anterior:** 23/12/2026, item `D71`: meta dos cinco minutos até a primeira dedução em casa, combate como meta secundária medida à parte e roteiro sem ensino de câmera, pela decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 48).
