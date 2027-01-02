# Comidas, ingredientes de craft e a cozinha do apartamento Vance (GusWorld G1/F3-Alpha)

**Status:** canônico. Extraído de `economia.md` §5.5 em 2026-08-25 (decisão do líder, verbatim:
"opcao um e deixe o ponteiro no economia.md para o novo arquivo"). Razão da extração: GW-33 de
`GODS_LAWS.md`: economia de crédito muda quando preço, fonte e sumidouro mudam; comida muda
quando o catálogo e o craft mudam. As duas viviam juntas em `economia.md` só porque foi ali que a
conversa começou, não porque compartilham razão de mudar.
**Escopo:** vinte e duas comidas (doze de 2026-07-17 e 2026-08-25, dez de 2026-12-30), oito
ingredientes de craft (mais quatro que a 22ª comida pede, §5.5.2d), a
cozinha do apartamento Vance como local de craft (caderneta de Gargi Vance, `in-world-docs.md`
Documento 19), e as duas decisões novas de 25/08/2026 sobre como cozinhar se amarra a essa
caderneta.
**Ponteiro de volta:** o documento-mãe é [`economia.md`](economia.md) §5.5 (que mantém o número da
seção, vazio de conteúdo próprio, só para não quebrar citação externa nenhuma). Craft de bateria a
partir de duas destas comidas continua em
[`cartas-hardware-pirataria-energia.md`](cartas-hardware-pirataria-energia.md) §5, sem mudança.

---

## §5.5. Lanches e ingredientes de craft

> **Catálogo decidido pelo líder.** Os itens abaixo são
> as comidas (itens de cura) e os ingredientes de craft
> do jogo. Decisão original em 2026-07-17 (chocolate,
> suco de uva; suco de limão e água com gás ficaram com
> efeito aberto); fechada pelo líder em 2026-08-25
> (efeito de suco de limão e água com gás) e **expandida
> pelo líder no mesmo dia, por ditado direto**, de quatro
> para **doze comidas** mais **oito ingredientes de
> craft** (ditado preservado em `DITADO-COMIDAS.md`,
> scratchpad de trabalho). Em 2026-12-30 o líder escolheu
> mais nove, uma a uma, e o catálogo passou a
> vinte e uma comidas. Mais tarde no mesmo dia ele ditou uma 22ª, o espaguete com camarão, e o
> catálogo passou a **vinte e duas comidas**.

### 5.5.1 Comidas (22)

Vinte e dois consumíveis, todos com efeito fechado pelo líder: os doze primeiros em 2026-07-17 e
2026-08-25, os nove das linhas 13 a 21 e o da linha 22 em 2026-12-30. O que falta decidir nas nove
está no §5.5.1g, e o que falta na 22ª, no §5.5.1h.

Nos doze primeiros, a única nuance que resta é o item 6 (tirinhas de frango): a CATEGORIA do buff
("buff ofensivo temporário") está fechada, só a estatística exata (Ataque ou Força) não foi
escolhida; por isso não carrega marcador de pendência, é uma escolha binária dentro de efeito já
fechado, não um efeito em aberto (GW-11: quem decide é o líder, não o agente).

| # | Item | Efeito | Craft / refino | Decisão |
|---|---|---|---|---|
| 1 | **Chocolate** | cura de HP, a MAIOR do catálogo | nenhum; consumível simples | líder, 2026-07-17 |
| 2 | **Suco de uva** | cura de HP, média | nenhum; consumível simples | líder, 2026-07-17 |
| 3 | **Suco de limão** | limpa efeito negativo (debuff) da party | refina em **suco puro de limão** (insumo de bateria de baixa qualidade, `cartas-hardware-pirataria-energia.md` §5) | líder, 2026-08-25 |
| 4 | **Água com gás** | restaura **fôlego do corpo** (`core::player::WindedTimer`, `stamina.md`) — **não** é energia de ação/AP; lacuna anterior FECHADA nesta rodada, ver §5.5.3 | refina em **água destilada** (mesmo papel de insumo de bateria) | líder, 2026-08-25 |
| 5 | **Sanduíche de queijo, sem queijo derretido** | fôlego do corpo **e** HP juntos, pouco de cada (mesmo recurso "fôlego" da linha 4, agora fechado — ver §5.5.3) | nenhum decidido | líder, 2026-08-25 |
| 6 | **Tirinhas de frango** | **buff temporário de ataque ou força** — a categoria "buff ofensivo temporário" está fechada; qual das duas estatísticas exatas (se forem distintas no jogo) não foi escolhida pelo líder | nenhum decidido | líder, 2026-08-25 |
| 7 | **Churrasco** | **cura leve em TODA a party de uma vez** (área, não single-target; ver amarra §5.5.1a) | nenhuma ligação óbvia a ingrediente do §5.5.2 | líder, 2026-08-25 |
| 8 | **Pastilha de menta** | **consumo sem custo de turno, só no overworld** (não vale em combate; ver amarra §5.5.1b) | nenhuma ligação óbvia | líder, 2026-08-25 |
| 9 | **Macarrão ao alho e óleo** | **imunidade temporária a UM tipo de efeito negativo** (ver amarra §5.5.1c) | nome cita **Alho** (§5.5.2) | líder, 2026-08-25 |
| 10 | **Pão de alho** | **escudo temporário**: absorve dano antes de o HP cair (ver amarra §5.5.1d) | nome e composição óbvia citam **Alho** e **Manteiga** (§5.5.2) | líder, 2026-08-25 |
| 11 | Pizza de atum | **buff pequeno em toda a party, dura até o próximo descanso** (ver amarra §5.5.1e) | nome e composição óbvia citam **Atum em lata** e **Orégano** (§5.5.2) | líder, 2026-08-25 |
| 12 | Macarrão ao molho pesto | **limpa veneno e corrosão, especificamente** (ver amarra §5.5.1f; par com macarrão ao alho e óleo) | nenhuma ligação óbvia (pesto tradicional leva parmesão, mas o NOME do item não cita o ingrediente, não presumido aqui) | líder, 2026-08-25 |
| 13 | **Cuscuz de milho** | **cura aos poucos, por 3 rodadas** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 14 | **Batata assada com ervas** | **aumenta a defesa por 3 rodadas** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 15 | **Sopa de três raízes doces** | **cura leve em uma pessoa e tira a lentidão** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 16 | **Refresco de hortelã com limão** | **aumenta a velocidade por 3 rodadas** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 17 | **Mingau doce** | **cura leve, e dá para comer duas vezes** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 18 | **Patê de atum com cenoura** | **aumenta a precisão por 3 rodadas** (ver §5.5.1g) | nome cita **Atum em lata** (§5.5.2) | líder, 2026-12-30 |
| 19 | **Salada de frutas** | **recupera o fôlego do grupo todo** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 20 | **Salada de maçã com passas** | **comida antes da luta, faz agir primeiro na próxima** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 21 | **Pipoca de panela** | **só fora da luta: o barulho atrai a patrulha** (ver §5.5.1g) | nenhum decidido | líder, 2026-12-30 |
| 22 | **Espaguete com camarão** (nome do jogo, decidido pelo líder em 30/12/2026, 22:30) | **dobra a duração do próximo efeito bom que o grupo receber** (ver §5.5.1h) | receita ditada pelo líder; cita **Alho**, **Manteiga**, **Orégano**, **Queijo parmesão ralado** e **Camarões sem casca** (§5.5.2) e pede quatro ingredientes novos (§5.5.2d) | líder, 2026-12-30 |

#### 5.5.1a Churrasco: amarra de preço (`economy-designer`)

**Cura de área tem de ter preço que ESCALA com o tamanho da party.** Sem essa amarra, cura
de área é matematicamente mais barata por ponto de vida entregue do que cura individual (o
mesmo consumo cura N atores em vez de 1), e vira sempre a melhor compra, o que fere `economia.md` §0.1
("comedido sai melhor que esbanjador, nunca empate por acidente de fórmula"). O NÚMERO da
escala (linear por membro, degrau, teto) é do `economy-designer`, na onda de
balanceamento; esta seção só fixa que a escala existe.

**Forma do item, registrada para não se reabrir sozinha:** churrasco é **item comum**, sem
restrição de transporte. O relatório anterior levantava que ele não caberia numa mochila
(sugerindo virar bônus de descanso em vez de consumível). O líder corrigiu isso, verbatim:
"Churrasco é apenas um pedaço de carne, não precisa estar no espeto para transporte."
Churrasco entra no inventário como qualquer outro item desta lista, sem
nenhuma mecânica de porte ou de preparo prévio.

#### 5.5.1b Pastilha de menta: amarra de escopo (`economy-designer`)

**A restrição "só overworld, não vale em combate" É o efeito, não um detalhe de
implementação.** Consumo sem custo de turno dentro de combate quebraria a Doutrina do
Comedimento (§0 de `economia.md`): viraria "come antes de qualquer ação", turno de graça
repetível sempre que houvesse pastilha em estoque, o oposto de decisão comedida. Fora de
combate, sem custo de turno para gastar, o risco de grind desaparece porque não há "turno" a
economizar no overworld. Qualquer implementação futura que porte este item para dentro do
combate sem repensar o preço fura esta amarra.

#### 5.5.1c Macarrão ao alho e óleo: amarra de precedente (`economy-designer`)

**Não é mecânica nova.** A poção `P2`, Ampola de Antídoto (`economia.md` §7.2), já entrega
"Dispel Poison/Corrode + imune a DoT por 2 turnos", o mesmo formato de imunidade
temporária a uma família estreita de efeito negativo. O macarrão ao alho e óleo usa este
precedente como PORTE DE REFERÊNCIA: escopo estreito (**um** tipo de efeito negativo, não
uma categoria inteira), duração curta. Se a imunidade sair larga (vários tipos, ou uma
categoria completa de debuff), ela neutraliza uma família inteira de inimigo que ataca por
aquele eixo; o `economy-designer` calibra o número dentro deste teto de escopo, não fora
dele.

#### 5.5.1d Pão de alho: amarra de vocabulário (`economy-designer`)

**Reusa o `Shield` já canônico** (`combat.md` §9: pool de absorção que protege o HP de
QUALQUER fonte de dano, removido ao zerar o pool ou expirar por Duration, não é status
novo). O único cuidado: o Shield do pão de alho tem de ficar **mais fraco** que o Shield da
própria ação de Defender (`combat.md` §9: "`Defend` aplica Shield com Magnitude = Def"),
senão o item comum compete com (ou substitui) a ação tática de defender. O número exato
(Magnitude, Duration) é do `economy-designer`.

#### 5.5.1e Pizza de atum: amarra de duração e o risco de virar ritual (`economy-designer`)

**A duração "até o próximo descanso" não é um número solto: ela existe porque dormir virou
mecânica própria nesta mesma rodada** (`modos-morte.md` §5, sinalização 4). Antes disso, "até o
próximo descanso" não tinha onde ancorar (dormir ainda era um "beat narrativo" genérico sem
identidade própria). Agora tem.

**Risco de degeneração nomeado, não numerado:** buff pequeno e barato, aplicado à party inteira,
é o padrão clássico de comida-buff que vira ritual obrigatório antes de toda incursão (comer
sempre, porque não comer é estritamente pior). A duração escolhida pelo líder já trabalha CONTRA
esse risco, mas não o resolve sozinha: como o efeito dura até dormir de novo, e não até a próxima
incursão nem por um número fixo de turnos, reaplicar a pizza só é necessário depois de um
descanso, não antes de cada masmorra. Isso desloca a cadência de "sempre antes de lutar" pra "só
depois de dormir", e dormir, pelo mesmo §5 do `modos-morte.md` (mesma sinalização 4), **custa
tempo** (amarra direta com o item `F4` do `TODO.md`, missão cronometrada, ideia do Gus Dragon). Se
dormir for raro e caro, comer pizza também fica raro; o ritual de pré-incursão não chega a se
formar.

**A ressalva que fica escrita para não se perder:** essa mitigação é CONDICIONAL ao resto da
mecânica de dormir, que está bloqueada aguardando a resposta do Gus Dragon (issue 8 do bus
`gusworld_ia_autocomm`, `modos-morte.md` §5 sinalização 4; cobre onde se dorme, se pode ser
interrompido, quanto tempo custa, e se o jogador usaria). Se a resposta dele tornar dormir barato,
frequente ou disponível sem custo real, o argumento acima enfraquece e a pizza volta a correr
risco de virar hábito automático. O `economy-designer` revisita esta amarra quando a mecânica de
dormir fechar de vez, não antes.

#### 5.5.1f Macarrão ao molho pesto: amarra de par e de precedente (`economy-designer`)

**Forma um par com o macarrão ao alho e óleo (#9, §5.5.1c), não uma variação dele.** Alho e óleo
já fechou como imunidade temporária a UM tipo de efeito negativo: previne, olhando pra frente.
Pesto limpa veneno e corrosão que a party JÁ tem: cura, olhando pra trás. É essa oposição de
função (um previne, o outro limpa) que dá identidade aos dois pratos de massa, não o nome
parecido ("macarrão ao X"). Registrado aqui pra ninguém, numa rodada futura, fundir os dois por
parecerem semelhantes.

**Amarra de precedente, no mesmo formato do §5.5.1c:** a Ampola de Antídoto (P2, `economia.md`
§7.2) já entrega "Dispel Poison/Corrode + imune a DoT por 2 turnos", o MESMO par de efeitos
negativos que o pesto ataca (veneno e corrosão), só que a poção crafta soma uma imunidade
temporária por cima do dispel, e o pesto (pelo que o líder decidiu: "limpa veneno e corrosão,
especificamente") só dispensa o que já está aplicado, sem cauda de imunidade. **Essa diferença de
escopo é o teto:** se uma implementação futura der ao pesto a mesma imunidade temporária que a P2
tem, o item comum passa a igualar (ou substituir) o item craftado, esvaziando o investimento em
ingrediente e craft daquela poção, o mesmo risco de dominância que o §5.5.1c já vetou pro alho e
óleo, agora incidindo sobre o par pesto/P2 em vez de alho e óleo/P2. O `economy-designer` calibra
o número (magnitude, se dispensa 1 ou os 2 efeitos de uma vez) dentro deste teto, não fora dele.

#### 5.5.1g As nove comidas novas: onde cada efeito encosta e o que falta

> **Fogão, forno e faca: só com um adulto.** Aviso no alto de cada receita com fogo ou faca, que são as oito receitas da mãe (linhas 13 a 20): Cuscuz de milho, Batata assada com ervas, Sopa de três raízes doces, Refresco de hortelã com limão, Mingau doce, Patê de atum com cenoura, Salada de frutas e Salada de maçã com passas. Regra aprovada pelo líder em 01/01/2027, 22:27, com o texto do aviso "Fogão, forno e faca: só com um adulto." na página da receita.
> *EN:* Stove, oven, and knives: only with a grown-up.

O líder escolheu as nove uma a uma e aprovou os efeitos em 30/12/2026: "Valem as quatro
(Recomendado)" para as do vilarejo (linhas 13 a 16), "Valem as quatro (Recomendado)" para as da
merenda (linhas 17 a 20) e "O barulho atrai os guardas (Recomendado)" para a pipoca. A receita de
verdade das oito primeiras está em `docs/narrative/biblioteca-cintilante.md` §8. Como elas entram no caderno (decisão do líder, 30/12/2026, "O Gus conta à mãe, ela testa e escreve a página (Recomendado)"): ver §5.5.6.

**Onde o efeito encosta no que já existe** (leitura do `narrative-designer`, a conferir com o
`lead-game-designer`):

| Comida | Encosta em | O que falta decidir |
|---|---|---|
| Cuscuz de milho | `Regen` (`combat.md` §9) | quanto cura de cada vez |
| Batata assada com ervas | em nada ainda: a lista de status tem o `Break`, que baixa a defesa, e nenhum que suba | se nasce um status novo, e quanto a defesa sobe |
| Sopa de três raízes doces | cura, e retirada do `Slow` (`combat.md` §9) | quanto cura |
| Refresco de hortelã com limão | `Haste` (`combat.md` §9) | quanto a velocidade sobe |
| Mingau doce | cura, em duas porções do mesmo item | quanto cura cada porção |
| Patê de atum com cenoura | em nada ainda: precisão não é um atributo do jogo | o que ela melhora: a chance de falha, que começa em 5% e some com 5 abates do mesmo inimigo, ou a variação do dano (`combat.md` §11) |
| Salada de frutas | fôlego do corpo (§5.5.3), que hoje só o Gus tem (`stamina.md`) | o que "o grupo todo" recupera |
| Salada de maçã com passas | o instante inicial do relógio de ação (`combat.md` §3 e §4) | quem age primeiro: o grupo todo ou só quem comeu |
| Pipoca de panela | a patrulha no mapa (`core-loop-exploracao.md` §4) | de que distância ela ouve, e por quanto tempo procura |

**O que já se tira da decisão:**

- **As 3 rodadas** das comidas são os turnos de quem comeu. Decisão do líder de 30/12/2026, verbatim: "Os turnos de quem comeu (Recomendado)". Vale só para as comidas: a definição de rodada de 05/09/2026 (`combat.md` §4.2) segue no resto. Os status contam a duração de outro jeito, em turnos de quem os tem (`combat.md` §9).
- **O mingau** é um item só, com duas porções, como o pote do conto que não acaba.
- **A salada de maçã** se come fora da luta, e o efeito espera a próxima. Não é a vantagem por Scan,
  que continua proibida (`core-loop-exploracao.md` §10, DA-2).
- **A pipoca** só se come fora da luta.

**Pendente do líder:**

1. **Todos os números:** quanto cura, quanto sobe, quanto custa e onde se compra. O
   `economy-designer` propõe, passando cada um pela régua do comedimento (`economia.md` §0.1).
2. **Os ingredientes.** A lista de oito (§5.5.2) só cobre o atum. Falta dizer se entram ingredientes
   novos ou se estas comidas se fazem sem eles.
3. **Como as oito receitas dos livros chegam à caderneta.** Ler o livro não ensina o prato ao Gus:
   isso só acontece na caderneta da mãe, como diz o §5.5.6 (decisão do líder de 30/12/2026, sobre o
   livro 5 da Biblioteca). Resposta: ver §5.5.6, onde a decisão de 30/12/2026 ("O Gus conta à mãe, ela testa e escreve a página") define o caminho, e a lacuna 5 (01/01/2027, 16:53) define o ritmo: uma receita por visita, depois dos três retornos.
4. **A pipoca dentro do quebra-cabeça da patrulha** (`puzzle-gambito.md`). Proposta do agente: ali
   ela não funciona, porque mudaria o caminho do guarda, que é o próprio enigma.

### 5.5.1h A 22ª comida: o espaguete com camarão

**Nome:** "Espaguete com camarão" (resposta do líder, 30/12/2026, 22:30: "Espaguete com camarão
(Recomendado)"). Deixa de ser provisório.

**A receita, ditada pelo líder em 2026-12-30** (letra por letra, com a grafia dele): "espaguete passado
no alho refogado na manteiga e azeite com camaroes sem casca nem cabeça servido com queijo parmesao
ralado, um raminho de majericao, orégano, pimenta preta moide na hora e um fio de azeite". Ele disse
então que o efeito e a forma de descobrir estavam por decidir, e decidiu em seguida.

**Texto exibido ao jogador, com a grafia corrigida pelo líder em 01/01/2027, 19:38** (resposta verbatim: "Pode corrigir (Recomendado)"): "Espaguete passado no alho refogado na manteiga e azeite, com camarões sem casca nem cabeça, servido com queijo parmesão ralado, um raminho de manjericão, orégano, pimenta preta moída na hora e um fio de azeite."

**O efeito:** "Dobra a duração do próximo efeito bom que o grupo receber (Recomendado)". O líder
escolheu a opção que a equipe recomendou, e a equipe a recomendou porque o prato pede muitos
ingredientes e por isso merece ser forte.

**Como se aprende:** "Um morador da Orla Recursiva ensina". Quem ensina é **Dona Marinalva** (resposta
do líder, 30/12/2026, 22:30: "Dona Marinalva (Recomendado)"): cerca de 60 anos, dona de barraca de
peixe na Orla Recursiva; chama todos de "meu filho", descasca camarão sem olhar, e conta a história de
pescaria com o peixe maior a cada vez. Ensina porque o Gus foi o único que ouviu a história até o fim.
A entrada dela em `CHARS.md` está aprovada. A cena e as falas foram aprovadas em 01/01/2027 (roteiro 11 de `docs/narrative/roteiros-das-cenas-curtas.md`; GW-43).

Na resposta de 30/12/2026, o líder também disse, verbatim: "O morador ensina, e o Gus anota no caderno da mãe (Recomendado)". A caderneta da mãe continua sendo o lugar de todas as receitas (§5.5.6).

**Pendente do líder:**

1. **Os números e o preço.** O `economy-designer` propõe, pela régua do comedimento (`economia.md`
   §0.1). Um efeito que dobra o seguinte só vale o prato se o seguinte também for caro ou raro,
   senão o par vira ritual obrigatório antes de toda luta (a mesma amarra do §5.5.1e).
2. **O que conta como "efeito bom": decidido** (30/12/2026, "Tudo o que ajuda e dura turnos (Recomendado)"). Vale tudo o que ajuda e dura turnos: defesa, velocidade, precisão, ataque, cura aos poucos e imunidade. Cura na hora e escudo ficam de fora.
3. **Parte respondida** (01/01/2027, 16:51, verbatim: "Dura até o segundo descanso (Recomendado)"). Com o espaguete, a pizza de atum, que não conta turnos e dura até o próximo descanso (§5.5.1e), passa a durar até o segundo descanso. Segue aberto o que "dobrar" quer dizer para a imunidade e o escudo, que têm duração própria (§5.5.1c e §5.5.1d). A conta em turnos de quem tem o efeito segue o já decidido em §5.5.1g (turnos de quem comeu).
4. **Se o dobro se perde sem uso: fechado** (30/12/2026, 22:30, "Espera até o grupo dormir
   (Recomendado)"). O efeito guardado espera até o grupo dormir, e então some. O item 2 já estava
   fechado antes; o item 1 (números e preço) segue aberto, e o item 3 só em parte (imunidade e escudo).
### 5.5.2 Ingredientes de craft (8)

Catálogo à parte, ditado no mesmo dia. São insumos de craft, não consumíveis de cura (não
confundir com os 18 ingredientes já canônicos do sistema de Poções/Implantes, `economia.md` §7.8,
que são de outra família temática: hardware/Selve/cripto). **Origem (§5.5.2a) e papel (§5.5.2b)
fechados nesta rodada (2026-08-25, ditado direto do líder).** Em 2026-12-30 a 22ª comida deu papel ao
queijo e ao camarão, que estavam em aberto (§5.5.2b). Quantidade por receita, se pertencem
a uma bancada nova ou já existente, e todo número (preço, taxa de sucesso) continuam **não
decididos**: ver §5.5.2c e "Não decidido" ao fim de cada subseção.

| Ingrediente | Papel | Origem | Comida onde a ligação é óbvia pelo nome | Decisão |
|---|---|---|---|---|
| Queijo parmesão ralado | **Temperar** (leitura da equipe, a confirmar com o líder) | loja/conhecimento/exploração (§5.5.2a) | Espaguete com camarão (pela receita ditada, não pelo nome do prato) | origem líder, 2026-08-25; papel pela receita de 2026-12-30 |
| Orégano | **Temperar** | loja/conhecimento/exploração (§5.5.2a) | Pizza de atum; Espaguete com camarão (pela receita) | líder, 2026-08-25 |
| Alho | **Cozinhar** | loja/conhecimento/exploração (§5.5.2a) | Macarrão ao alho e óleo; Pão de alho; Espaguete com camarão (pela receita) | líder, 2026-08-25 (papel cozinhar); ver nota abaixo sobre 2º papel |
| Manteiga | **Cozinhar** | loja/conhecimento/exploração (§5.5.2a) | Pão de alho; Espaguete com camarão (pela receita) | líder, 2026-08-25 |
| Páprica | **Temperar** | loja/conhecimento/exploração (§5.5.2a) | nenhuma ligação óbvia | líder, 2026-08-25 |
| Atum em lata | **Cozinhar** | loja/conhecimento/exploração (§5.5.2a) | Pizza de atum; Patê de atum com cenoura | líder, 2026-08-25 |
| Tempero composto seco (cebola, alho, salsa) | **Temperar** | loja/conhecimento/exploração (§5.5.2a) | nenhuma das vinte e duas comidas cita o tempero composto pelo nome (evidência vem do próprio nome do ingrediente) | líder, 2026-08-25 |
| Camarões sem casca | **Cozinhar** | loja/conhecimento/exploração (§5.5.2a) | Espaguete com camarão | origem líder, 2026-08-25; papel pela receita de 2026-12-30 |

#### 5.5.2a Origem dos oito (decisão do líder, 2026-08-25)

Perguntado entre "só loja", "loja mais drop travado por conhecimento" e "exploração e mundo", o
líder respondeu **"2+3"**: as duas opções combinadas, não uma escolha entre elas.

1. **Loja e negociação com personagens**, mesmo canal já usado pro suco puro de limão
   (`cartas-hardware-pirataria-energia.md` §5: *"O suco puro de limão também pode ser obtido em
   lojas e negociações com personagens"*), estendido aqui à família dos ingredientes de cozinha.
   Mais **drop travado por conhecimento** para o que for raro, precedente já fixado pros outros 18
   ingredientes do sistema de Poções/Implantes (`economia.md` §7.8).
2. **Exploração do mundo**: armário, cozinha, baú, horta. Achado físico no cenário, não comprado
   nem dropado de inimigo.

**Exclusão explícita, escrita para não se reabrir sozinha:** nenhum dos oito vem de **drop de
inimigo comum (trash mob) repetido**. O corpus já fecha essa porta pros 18 ingredientes irmãos,
verbatim: *"não dá pra farmar trash mob pra conseguir componente-boss"* (`economia.md` §7.8, nota
anti-grind). A mesma frase vale aqui palavra por palavra, porque a mesma porta furaria o
**Pilar 1** ("resolve por análise, nunca por grind") (triagem D66 de 22/12/2026, a ratificar).
Farm de inimigo comum não é fonte do
craft de cozinha; isto não é omissão a ler como brecha, é vetado pelo mesmo racional que já veta
pro resto do jogo.

**Não decidido:** qual ingrediente específico vem de qual canal específico (esta loja, aquele NPC,
aquele baú, aquela horta) é posicionamento de conteúdo/level design, não princípio; fica para
`economy-designer` e para quem desenhar os espaços de exploração. A tabela acima registra a mesma
política de origem pros oito porque foi isso que o líder decidiu: uma política uniforme pra família
inteira, não uma distribuição individual item a item.

#### 5.5.2b Papel de cada um (decisão do líder, 2026-08-25)

Perguntado se os oito craftam as doze comidas, se temperam comida já existente, se são insumo de
bateria, ou os três, o líder respondeu: **os três papéis, conforme o ingrediente.** Ele não disse
qual é qual; o mapeamento abaixo vem só de onde o próprio nome do ingrediente ou o nome do prato já
falam. Onde não é evidente, o papel fica **EM ABERTO**, não distribuído por simetria.

- **Cozinhar** (vira comida, base/fundação do prato, não aditivo de prato pronto): **Alho**
  (Macarrão ao alho e óleo: o prato É alho refogado no óleo. Pão de alho: alho+manteiga viram
  estrutura do pão assado), **Manteiga** (Pão de alho, funde e vira estrutura do pão), **Atum em
  lata** (Pizza de atum e patê de atum com cenoura, é a proteína que dá identidade aos dois pratos,
  não algo polvilhado por cima) e **Camarões sem casca** (Espaguete com camarão: é a proteína do
  prato, que dá o nome a ele; papel dado pela receita ditada em 2026-12-30).

> **Fogão, forno e faca: só com um adulto.**
> *EN:* Stove, oven, and knives: only with a grown-up.

**Patê de atum com cenoura, receita (líder, 01/01/2027, 21:46, verbatim: "5 colheres (Recomendado)"):** 5 colheres de cenoura ralada. O atum é escorrido, e a cenoura é ralada pelo Gus, com a mãe testando (falas de `docs/narrative/falas-dos-conjuntos.md`, conjunto 3, falas 34 a 36).
- **Temperar** (não cria prato, melhora um que já existe): **Orégano** e **Páprica**. Nenhuma das
  vinte e duas comidas cita a páprica pelo nome, e o orégano aparece ligado à Pizza de atum e, pela receita ditada, ao Espaguete com camarão; a evidência
  aqui não é nome de prato, é a natureza do próprio ingrediente: as duas são especiarias clássicas,
  sempre usadas em pequena quantidade pra realçar sabor de um prato já pronto, nunca como
  base/corpo dele (diferente do Alho, que É a base do prato nas duas citações que tem). **Tempero
  composto seco (cebola, alho, salsa)**: mesma lógica de evidência-pelo-nome-do-ingrediente, mais
  direta ainda. Nenhuma das vinte e duas comidas o cita pelo nome, mas o PRÓPRIO NOME do ingrediente já
  declara a natureza ("Tempero composto"). **Queijo parmesão ralado:** a receita do Espaguete com
  camarão o põe por cima do prato já servido ("servido com queijo parmesão ralado"), o que o
  coloca em **Temperar**. É **leitura da equipe**: o líder não disse o papel do queijo, e ele pode
  corrigir.
- **Insumo técnico** (vai para craft de bateria): **nenhum dos oito.** Essa família já está
  representada no catálogo por **suco puro de limão** e **água destilada**, refinados das comidas
  #3 e #4 (`cartas-hardware-pirataria-energia.md` §5), que não fazem parte deste catálogo de oito.
  Não forçado aqui por não haver evidência.
- **Nenhum ingrediente segue EM ABERTO.** Até 2026-12-30 estavam em aberto o queijo parmesão ralado e
  os camarões sem casca, porque nenhuma comida os citava (nem a #12, Macarrão ao molho pesto: pesto
  tradicional leva parmesão, mas o NOME do prato não cita o ingrediente, e o §5.5.1 registrou "não
  presumido aqui"; essa cautela continua valendo para o pesto). A 22ª comida, ditada pelo líder
  naquele dia, usa os dois: o camarão é a proteína do prato (**Cozinhar**) e o queijo vai por cima
  (**Temperar**, leitura da equipe).

**Alho: papel duplo sinalizado, não confirmado.** Alho está confirmado como **Cozinhar** por
citação de nome em dois pratos, nos dois como base do prato, nunca como tempero de prato pronto. A
convenção culinária brasileira comum trata alho como base de "tempero" (refogado de alho e cebola),
mas essa é convenção cultural geral, não evidência textual deste corpus: nenhuma das vinte e duas comidas
usa alho no sentido de "tempera um prato já pronto". Fica sinalizado, não decidido: se o líder
quiser um segundo papel pro alho (temperar, além de cozinhar), é decisão dele, não inferência deste
documento.

**Não decidido:** quantidade por receita, se o queijo, por confirmação do líder, acaba tendo papel
único ou duplo, e todo número de balanceamento (`economy-designer`, quando a onda
chegar lá).

#### 5.5.2c Bancada de cozinha: achado de investigação, metodologia movida para `docs/_processo/`

**Conclusão (fica aqui):** antes desta rodada não existia, em nenhum lugar do canon deste projeto,
uma "bancada de cozinha" nem sistema equivalente; o termo não é do líder, nasceu de uma opção de
pergunta de um orquestrador que ele não escolheu. A resolução final (onde se cozinha de fato) está
em §5.5.4, logo abaixo.

**A metodologia da busca** (padrões de grep testados, arquivos varridos, e a constatação de que
`DITADO-COMIDAS.md` não existe neste checkout do repositório) **foi movida para**
[`docs/_processo/investigacao-bancada-cozinha.md`](../../_processo/investigacao-bancada-cozinha.md),
**por ser processo de investigação, não spec de design (GW-33).**

#### 5.5.2d Os quatro ingredientes novos que o espaguete com camarão pede

O líder dita em 2026-12-30 uma receita (§5.5.1h) que usa, além de ingredientes já do catálogo (alho,
manteiga, orégano, queijo parmesão ralado e camarões sem casca), quatro que a lista de oito não tem.
Eles ficam **fora da tabela dos oito**, para não mexer na conta "oito" que `economia.md` §5.5 e o
cabeçalho deste documento citam. Se o líder quiser a lista de doze, é decisão dele.

| Ingrediente | Na receita do líder | Papel | Origem | Preço |
|---|---|---|---|---|
| Espaguete | "espaguete passado no alho" | por decidir (a equipe lê **Cozinhar**: é a base do prato) | por decidir (§5.5.2a vale como proposta) | por decidir |
| Azeite | "refogado na manteiga e azeite" e "um fio de azeite" | por decidir (a equipe lê **Cozinhar**; o fio no fim é de tempero, o que sugere papel duplo) | por decidir | por decidir |
| Manjericão | "um raminho de manjericão" | por decidir (a equipe lê **Temperar**) | por decidir; a Periferia tem uma horta com manjericão (`docs/narrative/environments/06-periferia.md`), que pode ser uma fonte | por decidir |
| Pimenta-do-reino | "pimenta preta moída na hora" | por decidir (a equipe lê **Temperar**) | por decidir | por decidir |

Conferido em 2026-12-30: nenhum dos quatro está no catálogo deste documento, nem no das comidas, nem
no dos 18 ingredientes de Poções e Implantes (`economia.md` §7.8). A leitura de papel é da equipe, e
o `economy-designer` decide o número do preço.

### 5.5.3 Fôlego do corpo × energia de ação (LACUNA FECHADA, 2026-08-25)

Água com gás restaura **fôlego do corpo** (`core::player::WindedTimer`, `stamina.md`), não a
**energia de ação (AP)** de combate — ditado direto do líder. A mesma leitura vale para a linha 5
(sanduíche de queijo sem queijo derretido), que soma fôlego a HP.

Os dois recursos seguem distintos, como já eram:

1. **Fôlego do corpo** (`core::player::WindedTimer`, `stamina.md`) — a inércia da respiração
   ofegante do Gus no overworld, agora com fonte de recuperação por item (água com gás, sanduíche
   de queijo e salada de frutas, esta com o alcance no grupo ainda a decidir, §5.5.1g).
2. **Energia de ação (AP)** de combate — usada pela Bio-Ampola (`economia.md` §4) e pelo custo de
   troca de bateria em batalha (`cartas-hardware-pirataria-energia.md` §5, "In-battle (arena)").
   **Nenhuma** das vinte e duas comidas restaura AP; se o líder quiser um item de cura que reponha AP, é
   decisão nova, não coberta por este ditado.

Números finais (magnitude de cura, quantidade de debuff limpo, valor de fôlego restaurado, preço,
fonte de drop/compra) continuam do `economy-designer`, na MESMA curva numérica canônica já usada
para Bio-Ampola (`economia.md` §4) e Life Ampola (`economia.md` §5): nenhum decidido aqui.

**O refino e o destino do que sai das comidas 3 e 4 são canon de carta, não de crédito, e vivem em
`cartas-hardware-pirataria-energia.md` §5** ("Bateria de baixa qualidade craftada"), porque o
consumo final é energia de carta, o mesmo domínio que já governa bateria, pirataria e RSB. Este
documento é o dono do CATÁLOGO das vinte e duas comidas, dos oito ingredientes de craft (mais os quatro do §5.5.2d) e da curva de
crédito deles; o outro é o dono do que acontece quando suco de limão e água com gás viram insumo
de hardware, inclusive o trade-off entre consumir agora e guardar para refinar, e agora também da
herança de risco da bateria craftada (mesma subseção).

### 5.5.4 Onde se cozinha: cozinha do apartamento Vance (decisão do líder, 2026-08-25)

**Decisão, escolhida pelo líder entre três opções apresentadas:** cozinhar acontece na cozinha do
apartamento Vance, usando a caderneta de receitas que já é canon (`in-world-docs.md`, Documento
19, "Caderneta de saudações de Gargi Vance"). Não é sistema novo, não é "bancada de cozinha" (a
pergunta que a §5.5.2c deixou aberta está resolvida acima, apontando pra cá): é o mesmo objeto
que já existia no lore, agora com função mecânica.

**Reusado verbatim da caderneta** (`in-world-docs.md`, Documento 19, linha ~793-800): "caderneta
de cozinha barata, capa de oleado florido, ~50 páginas; receitas escritas à mão", de autoria de
Gargi Vance (mãe do Gus), encontrada na "gaveta da cozinha do apartamento Vance", "acessível desde
o início" do jogo. Este documento de economia usa esse vocabulário como âncora do local; não
redefine nem acrescenta a ele: a caderneta segue sendo canon narrativo, não canon mecânico, e
quem é dono dela continua sendo `in-world-docs.md`.

**O que NÃO é estendido aqui:** a caderneta, à parte, já tem uma trava própria de INTERAÇÃO
(Knowledge baixa, e Gus precisa ter voltado pra casa 3 vezes usando a mecânica de save base pra
destravar a interação com o objeto). Isto é fato já canônico do documento narrativo, não uma
decisão nova. Se a mecânica de COZINHAR herda esse mesmo gate ou tem o próprio é pergunta que
ainda não foi feita ao líder: fica registrada como pendência de amarração futura, não decidida
por presunção de simetria aqui. **Resolvido nesta mesma rodada, ver §5.5.5, logo abaixo.**

**Por que o líder escolheu isto contra as outras duas opções (razão dele, verbatim resumida na
ordem de serviço):** cozinhar fica preso a um lugar, como dormir, e por isso não vira hábito
repetido antes de cada incursão, o mesmo mecanismo de contenção que a amarra do §5.5.1e descreve
pra pizza, agora aplicado à AÇÃO de cozinhar, não só ao efeito do prato pronto. E amarra a comida
à casa, que é onde comida de criança mora (a própria caderneta já é lore da mãe cozinhando pro
Gus).

**Implicação de custo, sem número novo:** cozinhar exige voltar pra casa, e voltar custa tempo. O
jogador numa incursão, ou numa missão cronometrada (`missoes-cronometradas.md`, item `F4`), que
quer comer pizza fresca ou pesto recém-feito decide entre passar pelo apartamento Vance e seguir
direto: a mesma tensão que já existe pra dormir (§5.5.1e) e que o item `F4` já formaliza pro
tempo fora de batalha: "fora da batalha o relógio corre em todos os quatro modos de dificuldade"
(decisão `G5`, 24/08/2026, `missoes-cronometradas.md`). Nenhuma duração, nenhum número de minutos
é fixado aqui; isso é do `level-designer` e do `economy-designer`, juntos, na onda de
balanceamento.

**Correção de origem que fica registrada:** o termo "bancada de cozinha", que apareceu em
documento de trabalho antes desta rodada, não é do líder: nasceu de um orquestrador, numa opção
de pergunta que ele não escolheu (busca no corpus inteiro: zero ocorrências fora do §5.5.2c, que
já registrava isso como achado, não decisão). Onde esse termo aparecer em qualquer lugar do
projeto, o lugar correto é "a cozinha do apartamento Vance".

### 5.5.5 Cozinhar herda a trava de três retornos da caderneta (decisão do líder, 2026-08-25)

**Decisão:** cozinhar destrava JUNTO com a caderneta, não antes, não com portão próprio. A trava
já é canon narrativo (`in-world-docs.md`, Documento 19: "Gus precisa ter usado a mecânica de save
base canônica pelo menos 3 vezes (voltar pra casa 3x) para o jogo destravar a interação com a
caderneta", trigger "mecânica de save base + 3 retornos", "Gate: Knowledge baixa"). Esta seção
não cria trava nova: a pergunta que o §5.5.4 deixava em aberto ("se a mecânica de COZINHAR herda
esse mesmo gate ou tem o próprio") está fechada, e a resposta é herda.

**Razão do líder:** a trava já existe e já tem razão narrativa (a cumplicidade com a mãe vira
hábito antes de a descoberta acontecer, exatamente o subtexto que o Documento 19 já registra:
"voltar pra casa 3x... subtexto: a cumplicidade com a mãe vira hábito; hábito leva à descoberta").
Amarrar cozinhar a essa mesma trava evita inventar portão novo onde já existe um funcional.

**O que isto implica, sem número novo:** antes dos 3 retornos, a interação com a caderneta (e,
por consequência, o ato de cozinhar) não está disponível, nem como leitura de receita, nem como
craft de prato. Depois dos 3 retornos, os dois destravam no mesmo instante, pelo mesmo evento de
save. Não há uma segunda contagem, um segundo Knowledge gate, nem uma segunda condição narrativa
específica para o craft de comida em si.

**Não decidido:** se, depois da trava geral destravar, cada COMIDA individual (das vinte e duas do §5.5.1)
tem seu próprio requisito de desbloqueio (ver §5.5.6, que nomeia isso como lacuna própria, porque
depende de como a caderneta distribui as receitas, não de quando a interação abre).

### 5.5.6 A caderneta na mecânica: cada receita nova é uma página escrita à mão pela mãe (decisão do líder, 2026-08-25)

**Como a receita chega ao caderno (decisão do líder, 30/12/2026): "O Gus conta à mãe, ela testa e escreve a página (Recomendado)".** Ler o livro da Biblioteca não ensina o prato. As conversas em que o Gus conta a receita e a mãe testa têm roteiro aprovado em 01/01/2027 (20:34); as falas estão aprovadas em 01/01/2027, 21:30 (`docs/narrative/falas-dos-conjuntos.md`, conjunto 3, falas 19 a 42).

**A decisão:** aprender a cozinhar um prato É ler mais uma página escrita à mão por Gargi Vance.
O craft de comida não é uma bancada abstrata que "desbloqueia receita": é, mecanicamente, a
mesma caderneta do Documento 19 sendo lida uma página a mais de cada vez. O craft mais mundano do
jogo carrega, por construção, a ausência dos pais (a mãe que escreveu a receita; os bilhetes do
pai itinerante dobrados entre as páginas da mesma caderneta), **sem nenhuma linha de diálogo
explicando isso.** O jogador não é informado "esta receita é especial porque sua mãe a escreveu";
ele simplesmente lê a letra dela toda vez que aprende a cozinhar algo novo, e o jogo confia nisso
para carregar o peso, não numa cutscene.

**Exceção de 30/12/2026 (decisão do líder):** a 22ª comida, o espaguete com camarão, é ensinada por um morador da Orla Recursiva, e não pela caderneta. Verbatim: "O morador ensina, e o Gus anota no caderno da mãe (Recomendado)". O caderno da mãe continua sendo o lugar de todas as receitas: a receita do espaguete entra nele porque o Gus a anota. Quem escreve a página é o Gus (lacuna 6, fechada em 30/12/2026); as outras páginas seguem da mãe.

**Por que isto é mecânica e não nota de rodapé:** o Documento 19 já faz esse mesmo trabalho
silencioso para o Pyotor: a "Função" do documento registra que os bilhetes "humanizam Pyotor
(presente em ausência via cartas raras)" sem precisar de uma fala explicando o vazio que ele
deixa. A decisão de hoje estende a MESMA técnica (presença por artefato, não por exposição) ao
lado da Gargi: cada página de receita nova é, para ela, o que cada bilhete já era para o Pyotor.
Repetir a ação de cozinhar, a cada prato novo da caderneta, é repetir o contato com a
letra da mãe, de novo e de novo, ao longo do jogo inteiro, não uma única vez num flashback.

**O que este documento NÃO inventa (GW-11: decisão é do líder, não do agente):**

- **Nenhum conteúdo de receita.** O Documento 19 mostra três receitas de exemplo (Pão-de-bit com
  canela, Café-de-neurônio, Caldo-de-folha-fractal) e nenhuma delas é uma das vinte e duas comidas
  deste catálogo (§5.5.1). Não presumido aqui que alguma das comidas SEJA uma dessas três, nem que
  as substitua: é uma lacuna, ver abaixo.
- **Nenhum bilhete novo do Pyotor.** Os quatro bilhetes já são canon fechado do Documento 19,
  datados (-7, -4, -2, -0.5) e com conteúdo próprio; este documento não acrescenta um quinto nem
  reescreve os quatro existentes.
- **Nenhuma contagem de páginas por comida, nem ordem de aprendizado.** A caderneta tem ~50
  páginas no total (Documento 19); quantas dessas páginas mapeiam para as comidas do catálogo, se é uma
  página por comida ou mais, e em que ordem elas se tornam legíveis (pela ordem da tabela §5.5.1,
  por narrativa, por Knowledge, livre) não está decidido em canon nenhum.

**Lacunas nomeadas, para o líder decidir quando quiser (não preenchidas aqui):**

1. Qual das vinte e duas comidas corresponde a qual página/receita da caderneta, se a correspondência é
   1-para-1, ou se algumas comidas não têm página própria (aprendidas de outro jeito) e outras
   páginas da caderneta não correspondem a nenhuma comida (só lore, sem craft).
2. Quantas páginas por receita, e se isso varia por prato.
3. A ordem em que as comidas são desbloqueadas: linear pela ordem da tabela §5.5.1, por escolha livre
   do jogador, ou amarrada a outro marco narrativo.
4. **Fechada** (01/01/2027, 16:53, verbatim: "Não, é só história (Recomendado)"). O bilhete do Pyotor que corta uma receita pela metade não trava a receita no jogo; é só história, sem efeito de craft.
5. **Respondida em parte** (01/01/2027, 16:53, verbatim: "Uma por visita (Recomendado)"). Depois da trava dos três retornos (§5.5.5), a caderneta libera uma receita por visita, e não todas de uma vez. Segue aberto se cada receita tem um gate de Knowledge próprio, além da trava geral.
6. **Fechada em 30/12/2026.** Quem escreve a página do espaguete com camarão é o Gus, pela decisão mais nova: "O morador ensina, e o Gus anota no caderno da mãe (Recomendado)". Ela vale para o espaguete e substitui, só nele, a regra de 25/08/2026, que dizia que a Gargi escreve toda página. As outras páginas seguem da mãe.

**Quem cruza o quê:** o mapeamento página↔receita, se e quando o líder decidir, cruza
`in-world-docs.md` Documento 19 (lore, propriedade do time de narrativa; este documento só lê,
nunca edita) com este arquivo (mecânica de craft). Nenhum dos dois lados decide sozinho: narrativa
não inventa efeito mecânico de prato, mecânica não inventa conteúdo de página.

---

**Última revisão:** 01/01/2027, por volta das 16:53: a pizza de atum passa a durar até o segundo descanso quando o espaguete a dobra (§5.5.1h, item 3, com imunidade e escudo ainda abertos), e a caderneta não trava a receita pelo bilhete do Pyotor e libera uma receita por visita depois dos três retornos (§5.5.6, lacunas 4 e 5), pelas decisões do líder de 01/01/2027. **Revisão anterior:** 2026-12-30, por volta das 20:48: a lacuna 6 do §5.5.6 fica fechada, e o Gus anota a página do espaguete com camarão no caderno da mãe (§5.5.6, §5.5.1h); as 3 rodadas das comidas são os turnos de quem comeu, e o item 5 sai da lista do §5.5.1g; o morador da Orla ensina o espaguete e o Gus anota a receita no caderno da mãe, que continua sendo o lugar de todas as receitas (§5.5.1h, com o item 5 fora da lista, e §5.5.6, com a lacuna 6), pela sexta leva de decisões do líder de 30/12/2026 (`TODO.md`, itens `D169` e `D176`). Revisão anterior: 2026-12-30: a 22ª comida, o espaguete com camarão (linha 22 e §5.5.1h), com o efeito de dobrar a duração do próximo efeito bom e o morador da Orla Recursiva que ensina; os quatro ingredientes novos que ela pede (§5.5.2d); o camarão passa a **Cozinhar** e o queijo a **Temperar** (leitura da equipe) no §5.5.2b; o catálogo passa a vinte e duas comidas, pela sexta leva de decisões do líder de 30/12/2026 (`TODO.md`, itens `D133` e `D176`). Revisão anterior: 2026-12-30: as 3 rodadas das comidas novas seguem a definição de rodada do líder
(`combat.md` §4.2), e a forma de contar foi decidida depois (§5.5.1g, turnos de quem comeu). Revisão anterior: 2026-12-30: ler
a receita num livro não ensina o prato ao Gus (§5.5.1g, item 3),
pela resposta do líder sobre o livro 5 da Biblioteca. Revisão anterior: 2026-12-30: nove comidas novas
com efeito aprovado (linhas 13 a 21 e §5.5.1g), e
o catálogo passa a vinte e uma, pela quinta leva de decisões do líder de 30/12/2026 (`TODO.md`, item
D169). Revisão anterior: 2026-08-25, extração de `economia.md` §5.5 (GW-33: comida e economia de
crédito mudam por razão diferente), mais as duas decisões novas da mesma rodada: cozinhar herda a
trava de três retornos da caderneta (§5.5.5) e a caderneta entra na mecânica, cada receita nova
sendo uma página escrita à mão pela mãe (§5.5.6). Nenhum número novo introduzido nesta revisão.
Histórico anterior a esta extração (doze comidas, oito ingredientes, fôlego × AP, onde se cozinha)
preservado inteiro acima, sem edição de conteúdo; só a §5.5.2c foi encurtada, com a metodologia
de busca movida para `docs/_processo/investigacao-bancada-cozinha.md`.
