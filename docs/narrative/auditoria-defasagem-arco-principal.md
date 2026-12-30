# Auditoria de defasagem: `docs/narrative/arco-principal.md` contra o canon aprovado (D51)

> **Item:** `D51` (`TODO.md:239`). **Data:** 22/12/2026. **Autor:** `narrative-designer`.
> **Natureza:** relatório de auditoria. Nenhum arquivo foi editado além deste; `arco-principal.md` segue intacto.
> **Modo:** colaborativo. Tudo o que toca final, clímax ou ordem do Ato 3 é porta de mão única e fica
> como **decisão pendente do líder**, sem decisão tomada aqui.
> **Medição:** linhas medidas com Grep (`rg -n`) e com a numeração do Read nesta sessão. A ausência
> deste arquivo antes da criação foi confirmada com Glob (a sessão não tinha shell, por isso não houve `ls`).

---

## 0. Base da auditoria

### 0.1 O arquivo auditado e a datação da defasagem

- `docs/narrative/arco-principal.md`: a numeração de leitura vai até a linha 443 (a última vazia); o
  `TODO.md:239` registrou 441 linhas em 06/09/2026.
- As quatro faixas medidas hoje batem com os totais do TODO: 27 (clímax) + 41 (endings) + 2 (linhas
  de tabela) + 9 (cross-refs) = **79 linhas**, contra "cerca de 80" no TODO. Uma quinta linha com a
  mesma defasagem, fora da contagem do TODO, aparece no ponto 3 (`arco-principal.md:413`).
- Prova da defasagem por data: `arco-principal.md:442` diz "Última revisão: 2026-05-15". Tudo o que
  o arco ignora é posterior: Dragon Victory (19/05/2026, `docs/narrative/deep/dragon-victory-deep.md:59`),
  arco de Brunus na arena (03/07/2026, mesma linha), fronteira das camadas da cena (01/09/2026,
  `dragon-victory-deep.md:37`), sequência Kola antes do Núcleo Mandelbrot (05/09/2026,
  `docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md:261`) e GW-38 (12/09/2026, `GODS_LAWS.md:298`).

### 0.2 Fontes lidas

| Fonte | Trechos usados |
|---|---|
| `TODO.md` | 239 (D51), 278 (D30) |
| `docs/narrative/deep/dragon-victory-deep.md` | 11-15, 21, 27, 37-43, 49-55, 59 |
| `docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md` | 36-37, 54-55, 186-190, 229-231, §7 (246-278), 306-307 |
| `docs/narrative/deep/settings/08-selve-profunda.md` | 47, 61, 75, 85-99 |
| `docs/narrative/environments/08-selve-profunda.md` | 46, 61, 158-162, 183, 199 |
| `docs/narrative/diary/knowledge-gates.md` | 96-98, 102-118, 122, 142-163 |
| `docs/narrative/deep/characters/dante-grid.md` | 117-131 |
| `sinopse.md` | 67-71, 97, 129, 142, 149 |
| `docs/design/mundo-topologia.md` | 13, 25, 75-78, 307-321, 405-409 |
| `docs/design/pillars.md` | 185, 199 (arquivo com alteração não versionada na árvore de trabalho no momento da leitura; linhas medidas hoje) |
| `GODS_LAWS.md` | 132 (GW-13), 238 (C-02), 246 (C-11), 249 (C-15), 294 (GW-37), 298-300 (GW-38) |

### 0.3 Fontes não lidas, de propósito

- `docs/_secret/dungeons/kola-sg3-12262-desfecho.md`: canon só em área cifrada, não lido. Contém os
  beats 9-12 da dungeon final, incluindo o confronto que fecha a cadeia (`kola-sg3-12262-espelho-obsidiana.md:186-190`)
  e o alvo desse confronto (`kola-sg3-12262-espelho-obsidiana.md:229-231`).
- `docs/narrative/deep/stinger/sequel-hooks-deep.md`: pasta fora do escopo desta tarefa; o próprio
  `dragon-victory-deep.md:33` a declara cifrada.
- `CHARS.md`, `PLACES.md`, `docs/narrative/characters/brunus-vetorial.md`: citados só por caminho.

---

## 1. Ponto 1: o clímax descrito só na Cúpula Sterling

### 1.1 Seção exata

`docs/narrative/arco-principal.md:257-283` (27 linhas), "## Climax: combate final em três etapas":

- 259-267: Etapa 1, mini-boss Dante, na entrada das Catedrais de Silício corrompidas.
- 269-275: Etapa 2, Sterling Fase 1, Rede Distribuída, no corredor de aproximação à Cúpula.
- 277-283: Etapa 3, Sterling Fase 2, Locke Core, na Cúpula Sterling interior.

### 1.2 O que o canon aprovado diz

- **Dois clímaxes em sequência, a Kola primeiro.** `kola-sg3-12262-espelho-obsidiana.md:261-265`: a
  Kola-SG3-12262 vem antes do ritual do Núcleo Mandelbrot, e nenhum dos dois substitui o outro. O
  mesmo vale como nota de sequência em `docs/narrative/deep/settings/08-selve-profunda.md:85-92`.
- **O ritual é cena de clímax de área, não dungeon.** `kola-sg3-12262-espelho-obsidiana.md:267-273`;
  `mundo-topologia.md:75-78` e `:307-321` (§4.2).
- **Depois do ritual, a luta final na Cúpula.** `docs/narrative/diary/knowledge-gates.md:98`: as três
  rotas da borda do Núcleo "levam à luta final na Cúpula Sterling". Entre os arquivos lidos, é a única
  linha que fixa a ordem entre o ritual e a Cúpula; `environments/08-selve-profunda.md:183` liga os dois
  sem fixar ordem ("Climax ato 3 cruza fronteira", com a Cúpula próxima em coordenada de mundo). A ordem que o canon fixa é então: Kola-SG3-12262, depois o ritual do
  Núcleo Mandelbrot, depois a Cúpula.
- **A vitória final é o Dragon Victory, na segunda fase contra Sterling.**
  `dragon-victory-deep.md:11-15`: três pré-requisitos (Gus perdoou Dante; Sterling em segunda fase;
  gatilho por HP ou por combos). `:14`: a primeira fase "é vencida pela party; força sobrenatural
  restaura o vilão". `:21`: cutscene autônoma, fireball que tira 100% do HP restante, Sterling escapa
  por canon ambíguo, HP de Gus restaurado a 110%. `:27`: o cordão de oitenta e nove nós no pulso
  esquerdo de Gus é parte física da pré-condição. `:39-43`: na arena, em volta da cutscene, quatro
  figuras defendem o espaço (Pyotor Vance, o ancestral em forma espiritual, Yakov, Brunus), os seis
  companheiros se afastam, e ninguém além de Gus ataca. Confirmado em `sinopse.md:67-71`.
- **A Caverna dos Perdidos fica antes da fase dois.** `dante-grid.md:119`: no ramo da redenção com
  sucesso, a cena da Caverna acontece "antes da luta final Sterling em fase dois". `:125`: cena solo
  no apartamento Vance e a escolha Perdoar ou Rejeitar, que prepara ou não o Dragon Victory. `:127`:
  Almagre se isola três dias in-game, "ambientando ato final". `sinopse.md:97` confirma o reveal no
  início do Ato 3, na entrada das Catedrais de Silício.
- **Os documentos de estrutura antigos concordam com o arco.** `pillars.md:185` e `:199`: Ato 3 é
  Catedrais de Silício corrompidas e depois Cúpula Sterling, combate final em duas fases. O conflito
  já está registrado como aberto em `mundo-topologia.md:410`, item (a): o clímax final é a Selve
  Profunda (`mundo-topologia.md:25`) e o Ato 3 é as Catedrais de Silício no Pillar 5; a família 8
  (Catedrais de Silício + Cúpula) não tem área entre as 13 (`mundo-topologia.md:406`).
- **O confronto final da Kola.** `kola-sg3-12262-espelho-obsidiana.md:186-190` e `:229-231` dizem que
  a cadeia fecha com um confronto cujo alvo só a metade cifrada nomeia: canon só em área cifrada, não lido.

### 1.3 Divergência em uma frase

O arco põe o clímax inteiro entre as Catedrais de Silício e a Cúpula Sterling e omite a
Kola-SG3-12262, o ritual do Núcleo Mandelbrot, a Caverna dos Perdidos como etapa e o Dragon Victory
na fase dois, além de descrever a fase um e o destino de Sterling de um jeito que o canon de 19/05/2026 contradiz.

### 1.4 Sub-divergências medidas

| Tema | Arco | Canon | Natureza |
|---|---|---|---|
| Fase 1 | `arco-principal.md:271-272`: enxame de drones, Sterling remoto, não aparece | `dragon-victory-deep.md:14`, `sinopse.md:70`: a party vence a fase um e uma força sobrenatural restaura o vilão | tensão; compatível na leitura de transição (P1.3) |
| Mecânica da fase 2 | `arco-principal.md:280`: puzzle de cifra, "não infligir HP suficiente", mas "solução correta = dano real" | `dragon-victory-deep.md:15`: gatilho com Sterling em 10% de HP | compatível se o dano do puzzle mover o HP; o arco não registra o gatilho |
| Destino de Sterling | `arco-principal.md:283`: cai sem fala, cessa de operar | `dragon-victory-deep.md:21`: escapa por canon ambíguo; `:27`: colapsa; `knowledge-gates.md:108`: no Bronze, boato de fuga; `:148`: no Ouro, cessa de operar | três versões no canon, nenhuma ligada a pré-condição |
| Arena da fase 2 | sem as quatro figuras | `dragon-victory-deep.md:41` | omissão |
| Regra "Não fazer" | `arco-principal.md:421`: adulto que assume o clímax | `dragon-victory-deep.md:41`: "Nenhum dos quatro ataca; nenhum resolve o clímax por ele" | compatível; falta a citação da fronteira de camadas |
| Caverna dos Perdidos | `arco-principal.md:267`: só de passagem, "antes da fase 2 Sterling" | `dante-grid.md:119-131` | omissão de etapa |
| Dicas no combate | `arco-principal.md:281`: entradas do Diário "piscam" como dica | `GODS_LAWS.md:300` (GW-38, 12/09/2026): a interface não aponta a resposta, mas a ferramenta que mostra estado observável é permitida | a conferir contra a GW-38, lei posterior ao arco (P1.5) |

### 1.5 Proposta de reescrita (tópicos, sem prosa)

- Trocar o título por uma sequência de etapas do Ato 3, com a ordem só onde o canon a fixa:
  1. Catedrais de Silício: reveal de Dante e mini-boss (mantém `arco-principal.md:259-267`, alinhado com `sinopse.md:97`).
  2. Ramo da redenção com sucesso: Caverna dos Perdidos, cena solo no apartamento Vance, escolha
     Perdoar ou Rejeitar, três dias de Almagre. Só ponteiro para `dante-grid.md:117-131`, sem copiar.
  3. Kola-SG3-12262: ponteiro para `kola-sg3-12262-espelho-obsidiana.md` §3 (beats 1-8) e, só pelo
     caminho, para a metade cifrada (GW-25). Os beats 9-12 não entram no arco.
  4. Ritual do Núcleo Mandelbrot: cena de clímax de área (`mundo-topologia.md` §4.2), com a escolha
     de rota tratada no ponto 2.
  5. Cúpula Sterling, fase 1: reconciliar com `dragon-victory-deep.md:14`, conforme a decisão P1.3.
  6. Cúpula Sterling, fase 2: decodificação do Locke Core e, se as pré-condições valerem, o Dragon
     Victory. Só ponteiro para `dragon-victory-deep.md` §1-§5, porque aquele documento existe para
     acabar com a duplicação (`dragon-victory-deep.md:5`).
  7. Selagem de Patch-Zero e passagem ao Retorno.
- Marcar no blueprint quais posições são canon (3 antes de 4, 4 antes de 5 e 6) e quais estão em
  aberto (1 e 2 em relação a 3; 2 em relação a 5).
- Acrescentar à regra de `arco-principal.md:421` a ressalva da fronteira de camadas (`dragon-victory-deep.md:37-43`).
- Reescrever `arco-principal.md:281` sem marcação que aponte a resposta, conforme GW-38 (P1.5).
- Mover o detalhe de cada etapa para o documento dono e deixar no arco só a função de cada beat.

### 1.6 Decisão pendente do líder

- **P1.1** Onde fica a Kola-SG3-12262 em relação às Catedrais de Silício (o reveal de Dante) e à
  Caverna dos Perdidos: antes, entre ou depois.
- **P1.2** Onde fica a Caverna dos Perdidos: antes da Cúpula, ou entre a fase 1 e a fase 2 (lida ao pé
  da letra, `arco-principal.md:267` permite as duas leituras; os três dias de `dante-grid.md:127` pesam
  contra uma pausa no meio da Cúpula).
- **P1.3** A fase 1: rede de drones com Sterling remoto (o arco), fase vencida pela party com Sterling
  restaurado por força sobrenatural (`dragon-victory-deep.md:14`), ou as duas, com a restauração como
  transição.
- **P1.4** Destino de Sterling: cessa, colapsa, escapa ambíguo ou boato de fuga, e se isso varia por
  ending ou pelo Dragon Victory.
- **P1.5** A dica do Diário no combate da fase 2 (`arco-principal.md:281`) diante da GW-38.
- **P1.6** A ponte de `knowledge-gates.md:98` (escolha na Selve Profunda, luta na Cúpula) como
  resposta ao conflito (a) de `mundo-topologia.md:410`: nenhuma decisão do líder a ratifica até hoje.
- **P1.7** Se o confronto final da Kola, cujo alvo é cifrado, coincide com a luta da Cúpula ou é outro
  evento. Canon só em área cifrada, não lido; precisa de conferência por quem tem acesso.

---

## 2. Ponto 2: endings como gradiente puro de conhecimento

### 2.1 Seção exata

`docs/narrative/arco-principal.md:287-327` (41 linhas), "## Endings: três variações knowledge-gated":

- 289: o ending estrutural único e a regra "gradiente, não escolha".
- 291-299: Bronze. 301-309: Prata. 311-323: Ouro.
- 325-327: "Por que knowledge-gated, não escolha binária".

### 2.2 O que o canon aprovado diz

- **Rotas estruturais no ritual.** `kola-sg3-12262-espelho-obsidiana.md:250-251`: "decisão de ending
  tomada em uma de três rotas"; `:271`: o jogador vive "a escolha de ending entre três rotas".
  `mundo-topologia.md:319`: "a decisão de ending entre três rotas". `deep/settings/08-selve-profunda.md:47`:
  decisão "em uma das três rotas que se abrem da borda externa do Núcleo".
- **As rotas e o jogador.** `environments/08-selve-profunda.md:158-161`: leste (Bronze, fuga), norte
  (Prata, confronto direto), oeste (Ouro, compilação reversa), e a oeste só abre com o padrão
  da borda (área cifrada, `docs/_secret/decisoes-de-enigma.md`, seção 7). `:162`: "O jogador entra por uma das três. Caminho
  influencia ending. Mecânica de seleção é silenciosa."
- **A ponte já escrita.** `knowledge-gates.md:96`: gradiente knowledge-gated, clímax estrutural igual.
  `:98`: Knowledge baixa só lê a rota leste como opção real, média lê leste e norte, alta lê as três, e
  as três levam à luta final na Cúpula. `:102`, `:122`, `:142`: limiares de Bronze, Prata e Ouro; `:118`:
  gate negativo que força o Bronze.
- **A sinopse canônica.** `sinopse.md:149`: Núcleo Mandelbrot Interno, "três rotas knowledge-gated
  (Bronze, Prata, Ouro)", a mesma junção dos dois mecanismos numa expressão só. `sinopse.md:129`: um
  "ending principal" com variação Ouro e variação Bronze, a forma que a C-11 pede.
- **Leis.** `GODS_LAWS.md:246` (C-11): um final único com variantes mínimas, sem sistema de
  moralidade. `GODS_LAWS.md:238` (C-02): nenhum gate como trava dura. `GODS_LAWS.md:300` (GW-38): o
  enigma cede só ao jogador, nunca a uma ferramenta do jogo.
- **Ressalva de bloqueio.** `GODS_LAWS.md:132` (GW-13) mantém aberto um bloqueio sobre
  `knowledge-gates.md`. O escopo nomeado é a re-derivação técnica do schema de save, não a seção de
  endings, mas qualquer uso de `knowledge-gates.md` como fonte carrega essa ressalva.

### 2.3 Natureza da divergência (o achado que o D51 pede)

- **Compatíveis na estrutura:** os dois lados têm o mesmo clímax, as mesmas três variantes, a mesma
  Knowledge como porta e o mesmo foldback na Cúpula. `knowledge-gates.md:96-98` já escreve os dois
  como um mecanismo só: a Knowledge decide quais rotas o jogador consegue ler.
- **Divergentes num ponto só:** nenhum documento diz o que acontece quando o jogador lê mais de uma
  rota. `environments/08-selve-profunda.md:162` e `kola-sg3-12262-espelho-obsidiana.md:271` falam em
  escolha; `arco-principal.md:289` e `knowledge-gates.md:96` falam em gradiente sem escolha. Se um
  jogador com teto Ouro entra na rota leste, o canon não diz se ele recebe o Bronze ou o Ouro.
- **Veredito da auditoria: um mecanismo só (compatível); lacuna única = quem decide entre rotas
  legíveis (P2.1).** O veredito é sobre a natureza da divergência, como o `TODO.md:239` pede; a
  resposta à lacuna é do líder.
- **Divergência em uma frase:** o arco trata o ending como saída automática de um score, o canon
  posterior o encena como escolha espacial de rota na borda do Núcleo Mandelbrot, e a costura entre
  os dois deixa em aberto quem decide entre as rotas que o jogador consegue ler.

### 2.4 Sub-divergências medidas

| Tema | Arco | Canon | Natureza |
|---|---|---|---|
| Lugar da decisão | ausente | `knowledge-gates.md:98`, `environments/08-selve-profunda.md:158-162` | omissão |
| Limiar do Prata | `arco-principal.md:301`: só 50% a 75% | `knowledge-gates.md:122`: também média de 3 companions e agregado antagonista | omissão de critério |
| Sementes no Bronze | `arco-principal.md:296`: "perde sementes-relíquia" | `knowledge-gates.md:114`: perde 100% | precisão |
| Epílogo Ouro | `arco-principal.md:317`: "3-4 cenas" | `knowledge-gates.md:157`: 4 cenas | precisão |
| "Não escolha binária" | `arco-principal.md:325-327` | `dante-grid.md:125`: escolha binária Perdoar ou Rejeitar, que condiciona o Dragon Victory e o epílogo de Almagre (`dante-grid.md:127`) | a frase do arco é mais larga do que o canon permite |
| Dragon Victory e endings | sem relação descrita | `dragon-victory-deep.md:13`: a rejeição leva a "rota alternativa" | omissão; a relação com Bronze, Prata e Ouro não está escrita em lugar nenhum |

### 2.5 Proposta de reescrita (tópicos, sem prosa)

- Manter "um único ending canônico estrutural" (`arco-principal.md:289`), que é o que a C-11 exige.
- Pôr o lugar da decisão: a borda externa do Núcleo Mandelbrot, as três rotas e o foldback na
  Cúpula. Só ponteiro para `environments/08-selve-profunda.md:158-162` e `knowledge-gates.md` §4.
- Trocar os limiares das linhas 291, 301 e 311 por ponteiro para `knowledge-gates.md` §4.1-§4.3,
  para os dois documentos não derivarem de novo.
- Manter, por variante, só tom, estado do mundo e cena final, sempre com ponteiro.
- Reescrever `arco-principal.md:325-327` para restringir a frase ao tier do ending ("o tier não sai
  de escolha binária") e citar a escolha de perdão como eixo separado.
- Acrescentar uma linha sobre como o Dragon Victory (ou a rota alternativa da rejeição) atravessa as
  três variantes, depois da decisão P2.4.
- Não tocar nas linhas de Diário de Gus em `arco-principal.md:299`, `:309` e `:323` (GW-37, ver §5).

### 2.6 Decisão pendente do líder

- **P2.1** Quem decide entre as rotas legíveis (a lista segue a ordem da recomendação do designer,
  que não é decisão):
  1. **Knowledge abre, jogador escolhe, enigma confirma.** O teto vem da Knowledge
     (`knowledge-gates.md:98`), o jogador escolhe entre as rotas legíveis
     (`environments/08-selve-profunda.md:162`) e a rota oeste só se abre se o jogador resolve o padrão
     (`environments/08-selve-profunda.md:161`, GW-38). Segue o canon mais recente (05/09) e dá
     consequência sentida. Exige reescrever `arco-principal.md:289` e `:325-327` e
     `knowledge-gates.md:96`. A C-11 precisa de conferência: continua um final com três variantes, mas
     a variante passa a ser elegível.
  2. **Knowledge decide, rota expressa.** O ending é sempre o tier; na borda, só a rota do tier
     atingido é passagem real. Cabe direto na C-11 e no arco atual. Exige reescrever
     `knowledge-gates.md:98` ("lê leste e norte") e `environments/08-selve-profunda.md:162`. Contra: a
     borda vira cena sem escolha, o que contradiz `kola-sg3-12262-espelho-obsidiana.md:271`.
  3. **Knowledge decide, rota inferior reconverge.** O jogador escolhe a rota, mas qualquer rota
     abaixo do teto reconverge no ending do teto. Contra: escolha sem consequência, o antipadrão que
     este papel recusa.
- **P2.2** GW-38: `knowledge-gates.md:98` faz o score decidir a legibilidade das rotas, e
  `environments/08-selve-profunda.md:161` faz o jogador resolver o padrão. Se o score abre a rota
  sozinho, o jogo resolve o enigma pelo jogador.
- **P2.3** C-02: confirmar que um gate de rota dentro de uma cena de clímax de área fica fora do
  alcance da C-02, que fala de acesso a áreas (`GODS_LAWS.md:238`, `mundo-topologia.md:13`).
- **P2.4** Como o Dragon Victory e a "rota alternativa" da rejeição (`dragon-victory-deep.md:13`) se
  cruzam com Bronze, Prata e Ouro: eixo independente ou condicionado ao tier. O canon já cria uma
  dependência indireta: o Dragon Victory exige o perdão, o perdão só existe depois da Caverna
  (`dante-grid.md:119`, `:125`), e a Caverna só existe na redenção com sucesso, que
  `arco-principal.md:267` chama de rara e dependente de Knowledge alta.
- **P2.5** O cordão de oitenta e nove nós: um objeto só ou dois. `arco-principal.md:289`,
  `environments/08-selve-profunda.md:61` e `knowledge-gates.md:158` põem o cordão de Mariana no pulso
  da Jaci no Retorno, em todos os endings; `dante-grid.md:119`, `:129`, `:131` e
  `dragon-victory-deep.md:27` põem no pulso esquerdo de Gus um cordão de oitenta e nove nós que Dante
  tirou de um pacote apreendido "sem saber de quem era". O corpus lido não diz se é o mesmo objeto.
  Se for, as duas cenas se contradizem.

---

## 3. Ponto 3: as linhas de tabela que repetem o clímax único

### 3.1 Linhas exatas

- `arco-principal.md:103`: tabela "Estrutura de três atos", linha do Ato 3: "Catedrais de Silício
  corrompidas → Cúpula Sterling. Dante reveal e mini-boss. Boss final 2 fases."
- `arco-principal.md:120`: tabela "Oito beats macro", beat 8: "Dante reveal, mini-boss Dante, boss
  Sterling 2 fases, ending."
- **Fora da contagem do TODO, mesma defasagem:** `arco-principal.md:413`, "Beats: resumo executável",
  item 8: "Catedrais corrompidas → Cúpula. [...] Patch-Zero selado. Triple hook."
- **Efeito colateral nas mesmas tabelas:** `arco-principal.md:101-103` fixa durações em horas
  ("~45min-1h30", "~2h30-5h", "~1h-1h30"), e `GODS_LAWS.md:249` (C-15) proíbe fixar a duração em horas
  antes de existir cena jogável. `arco-principal.md:124` conta o clímax como um sub-beat só.

### 3.2 O que o canon aprovado diz

O mesmo do ponto 1 (§1.2): `kola-sg3-12262-espelho-obsidiana.md:261-265`, `knowledge-gates.md:98`,
`dragon-victory-deep.md:11-15`, `dante-grid.md:119-127`. Do lado do arco ficam `pillars.md:185` e
`:199`, com o conflito registrado como aberto em `mundo-topologia.md:410`.

### 3.3 Divergência em uma frase

As três linhas resumem o Ato 3 como Catedrais e Cúpula, sem as duas etapas da Selve Profunda nem o
Dragon Victory, e as durações das mesmas tabelas contradizem a C-15.

### 3.4 Proposta de reescrita (tópicos, sem prosa)

- Reescrever as três linhas como a mesma sequência do §1.5, em forma curta: Catedrais de Silício,
  ramo da Caverna, Kola-SG3-12262, ritual do Núcleo Mandelbrot, Cúpula em duas fases com Dragon
  Victory condicional, Retorno, triple hook. Marcar entre colchetes as posições ainda em aberto.
- Trocar a coluna "Duração alvo" por percentual de campanha sem horas, ou retirá-la, por causa da C-15.
- Recalcular o total de sub-beats de `arco-principal.md:124` depois de fechada a sequência.
- Deixar as três linhas apontando para a seção do clímax, para que o texto exista num lugar só.

### 3.5 Decisão pendente do líder

- P1.1, P1.2 e P1.6 (a ordem do Ato 3 e a ponte Selve Profunda e Cúpula).
- **P3.1** A coluna de durações do arco diante da C-15: retirar, ou converter em percentual.

---

## 4. Ponto 4: a lista "Cross-refs"

### 4.1 Seção exata

`arco-principal.md:430-438` (9 linhas: título, linha vazia e sete itens). Nenhum item aponta para os
documentos de clímax e final. `arco-principal.md:311` já cita "knowledge-gates §4.3" no corpo, mas a
lista não traz `knowledge-gates.md`.

### 4.2 O que o canon aprovado diz

Os documentos que fixam clímax e final, todos ausentes da lista: `docs/narrative/deep/dragon-victory-deep.md`,
`docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md`, `docs/narrative/deep/settings/08-selve-profunda.md`
(as notas de sequência e de orçamento só existem ali, `:85-99`), `docs/narrative/environments/08-selve-profunda.md`
(as rotas, `:158-162`), `docs/narrative/diary/knowledge-gates.md` §4, `docs/design/mundo-topologia.md`
§4.2, `docs/narrative/deep/characters/dante-grid.md` (`:117-131`). O `TODO.md:239` acrescenta
`sinopse.md`, `docs/_secret/dungeons/kola-sg3-12262-desfecho.md` (só o caminho, GW-25), `GODS_LAWS.md`
(C-02 e C-11 da GW-29), `CHARS.md` e `PLACES.md`.

### 4.3 Divergência em uma frase

A lista para em sete documentos de maio e não leva o leitor a nenhuma das fontes que hoje definem o
clímax e os finais.

### 4.4 Proposta de reescrita (tópicos, sem prosa)

- Acrescentar, agrupados por função:
  - Clímax: `docs/narrative/deep/dragon-victory-deep.md`; `docs/narrative/characters/brunus-vetorial.md`
    (seção "Arco no clímax (Dragon Victory)"); `docs/narrative/deep/characters/dante-grid.md` (Caverna e perdão).
  - Selve Profunda: `docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md`;
    `docs/narrative/deep/settings/08-selve-profunda.md`; `docs/narrative/environments/08-selve-profunda.md`.
  - Metade cifrada: `docs/_secret/dungeons/kola-sg3-12262-desfecho.md`, só o caminho, sem conteúdo (GW-25).
  - Finais: `docs/narrative/diary/knowledge-gates.md` §4.
  - Mundo: `docs/design/mundo-topologia.md` §4.2; `sinopse.md`.
  - Cercas: `GODS_LAWS.md` GW-29 (C-02, C-11, C-15) e GW-38.
  - Inventários: `CHARS.md`, `PLACES.md`.
- Trocar a data de `arco-principal.md:442` só na reescrita aprovada, nunca nesta auditoria.

### 4.5 Decisão pendente do líder

Nenhuma decisão de final bloqueia este ponto: é expansão técnica de ponteiros e pode ir primeiro.
A única dependência é a aprovação do líder para editar `arco-principal.md` (`arco-principal.md:442`:
"Atualizações exigem aprovação do criador supremo").

---

## 5. Proteções que a reescrita precisa respeitar

- **GW-37** (`GODS_LAWS.md:294`): não reescrever as linhas de Gus já aprovadas. No arco: a entrada
  final do Diário (`arco-principal.md:343-349`) e as linhas "Sinal anômalo detectado em [...]"
  (`:299`, `:309`, `:323`). Fora do arco, mas citadas pela proposta: as três frases internas e as duas
  frases finais da escolha de perdão (`dante-grid.md:125`). A auditoria não confirmou quais foram
  aprovadas linha a linha; trate todas como intocáveis até o líder dizer o contrário.
- **GW-25:** a metade cifrada da Kola entra no arco só pelo caminho.
- **Duplicação:** o arco aponta, não copia; `dragon-victory-deep.md:5` existe para acabar com seis
  cópias do mesmo evento.

---

## 6. Conflitos entre arquivos notados (GW-13)

1. `TODO.md:239` aponta `docs/narrative/environments/08-selve-profunda.md` como a fonte da Selve
   Profunda, mas as notas de sequência e de orçamento só existem em
   `docs/narrative/deep/settings/08-selve-profunda.md:85-99`, que é o arquivo que a Kola cita
   (`kola-sg3-12262-espelho-obsidiana.md:36-37`, `:248`). `environments/08-selve-profunda.md:46` não tem a nota de sequência.
2. `kola-sg3-12262-espelho-obsidiana.md:54-55` e `:306-307` ainda listam `arco-principal.md` no escopo
   do `D30`; `TODO.md:278` o tirou de lá e o passou ao `D51` em 06/09/2026.
3. O destino de Sterling tem três versões: `arco-principal.md:283` (cessa de operar),
   `dragon-victory-deep.md:21` (escapa, ambíguo) e `knowledge-gates.md:108` (no Bronze, boato de fuga).
   Em `dragon-victory-deep.md`, "colapsa" em `:27` e "escapa" em `:21` podem ser momentos sucessivos
   da mesma cena; não contam como conflito interno.
4. A fase 1: `arco-principal.md:269-272` em tensão com `dragon-victory-deep.md:14` e `sinopse.md:70`;
   compatível na leitura de transição de P1.3.
5. "Sem escolha binária": `arco-principal.md:325-327` e `knowledge-gates.md:96`, contra a escolha
   binária de `dante-grid.md:125`.
6. A dica do Diário que pisca: `arco-principal.md:281`, a conferir contra a GW-38 (`GODS_LAWS.md:300`).
7. Onde fica o clímax final: `pillars.md:185` e `:199` contra `mundo-topologia.md:25`, já registrado
   em `mundo-topologia.md:410`. Entre os arquivos lidos, `knowledge-gates.md:98` é a única ponte que
   fixa a ordem; `environments/08-selve-profunda.md:183` liga as duas áreas sem fixá-la.
8. O ritual é chamado de "clímax do arco Jaci" em `mundo-topologia.md:75` e `:319` e em
   `deep/settings/08-selve-profunda.md:47`, e de "clímax do ato 3" em
   `environments/08-selve-profunda.md:158` e `knowledge-gates.md:98`; o arco Jaci do próprio arco é
   slot do Ato 2 (`arco-principal.md:201-206`).
9. O elenco do ritual: `deep/settings/08-selve-profunda.md:47` diz "com Mariana e Gus";
   `kola-sg3-12262-espelho-obsidiana.md:250` e `deep/settings/08-selve-profunda.md:61` incluem a Jaci.
10. O cordão de oitenta e nove nós, um objeto ou dois (P2.5).
11. As durações em horas de `arco-principal.md:101-103` contra a C-15 (`GODS_LAWS.md:249`).

---

## 7. Resumo

| Ponto | Linhas defasadas | Proposta | Dependência |
|---|---|---|---|
| 1. Clímax só na Cúpula | `arco-principal.md:257-283` (27) | Sequência do Ato 3 com Kola, ritual do Núcleo Mandelbrot, Caverna e Dragon Victory, só com ponteiros | P1.1 a P1.7 |
| 2. Endings como gradiente puro | `arco-principal.md:287-327` (41) | Veredito: um mecanismo só (compatível), lacuna única em P2.1. Manter o final único; pôr a decisão na borda do Núcleo; limiares por ponteiro a `knowledge-gates.md` §4; restringir "não escolha binária" | P2.1 a P2.5 (P2.1 é a porta de mão única) |
| 3. Linhas de tabela | `arco-principal.md:103`, `:120` (2), mais `:413` fora da contagem | Reescrever as três como a sequência curta do ponto 1; tirar as horas por causa da C-15 | P1.1, P1.2, P1.6, P3.1 |
| 4. Cross-refs | `arco-principal.md:430-438` (9) | Acrescentar os documentos de clímax, Selve Profunda, finais, mundo, cercas e o caminho da metade cifrada | só a aprovação para editar o arco; pode ir primeiro |
