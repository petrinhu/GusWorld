# Vozes da party (como cada um FALA nos diálogos)

> **Status:** COMPLETO. **Gus = DEFINIDO pelo criador (2026-07-13/14). Cauã "Volt", Jaci "Proxy", Bento "Requiem", Iara "Lumen", Linda "Siren" e Dante "Grid" = guias de voz bilíngues pt-br/en-intl definidos (2026-07-18).** As 6 vozes dos companions + a voz do Gus estão todas fixadas. Este doc fixa personalidade + padrões de fala; a redação final dos diálogos é do `narrative-writer` (cross-ref `guia-dialogos.md`, `reference_guia_dialogos`).
>
> ⚠ **Este arquivo guarda BANTER de caminhada e descanso** (trocas de 4 a 8 falas, não disparadas por evento). As **farpas curtas de par, disparadas por evento de jogo** (cast lento, dano alto, loot, colisão de efeitos) vivem em [`farpas-linguagens.md`](farpas-linguagens.md), aprovadas uma a uma pelo criador em 2026-07-26. Antes de escrever fala nova, **cheque os dois** para não duplicar.
>
> **Âncoras:** Pillar 4 (Gus prodígio analítico, 11 anos canônico), `sinopse.md` §3-4, `characters/gus.md`, família Vance (`CHARS.md` §Família do Gus), codinome de combate "Dragon" (`CHARS.md` + `characters/gus.md`, `docs/narrative/deep/dragon-victory-deep.md`), guia de diálogos (voz por linguagem-âncora).

## GUS (definido pelo criador)

### Personalidade FORA de combate (o padrão)
- **Tímido e desconfiado no geral**, mas **simpático e leal quando se apega**: confia TOTALMENTE em quem conhece de verdade. O círculo pequeno de confiança (a party) é o oposto da frieza dele com estranhos.
- **Um pouco estressado com hardware.** Tudo o que ele tem é de segunda mão, remanufaturado, ou montado por ele com o pai (gambiarras). O hardware o trai; o **software obedece**. Por isso ele PREFERE codar a montar.
- Enquadra-se nos traços canônicos de **criança superdotada** (pesquisa 2026-07-14, fontes no fim), que reforçam e explicam a definição acima:
  - **Overexcitabilities (Dabrowski):** intensidade intelectual, emocional e sensorial, com limiar baixo de sobrecarga (o "estresse").
  - **Perfeccionismo:** padrão altíssimo; frustração quando algo falha (a gambiarra que não funciona).
  - **Desenvolvimento assíncrono:** intelecto avançado num emocional de 11 anos; sensível, reflexivo, a moral pesa (a base da timidez e da desconfiança).
  - **Solidão do prodígio + poucos pares verdadeiros:** solitário por padrão, mas 1 ou 2 pares intelectuais reais mudam tudo (a party vira o círculo de confiança).

### Personalidade EM batalha (a virada, decisão do criador 2026-07-14)
**Em combate, a personalidade de Gus muda TOTALMENTE:** o menino tímido e desconfiado vira o **herói infantil destemido, LÍDER da party.** Confiante, decidido, comanda. É a face **"Dragon"** dele (o codinome de combate): fora da luta ele hesita com estranhos, na luta ele é o Dragon que ninguém intimida.
- **Ludonarrative:** a virada casa com o loop, ele resolve o combate por leitura e comando (Pillar 4), não por bravata vazia. A confiança em batalha é o inverso exato da cautela social.
- **Na fala:** fora de combate = curto e cauteloso; em combate = firme, direto, encorajador com a party (voz de comandante-criança, nunca power-fantasy adulta, Pillar 4).

### Arco de falibilidade do Gus (beats definidos pelo criador 2026-07-14; brainstorm de detalhe DEPOIS)
Um arco de crescimento que mostra que **até heróis têm fragilidades e pontos fracos**. Beats fixados:
1. **A falha:** ao longo da crônica, Gus comete uma falha SEM QUERER, por uma **escolha errada** que **prejudica a campanha**.
2. **O perfeccionismo esconde:** o perfeccionismo dele (traço de gifted kid) faz Gus **esconder o erro da party**, e depois **mentir** sobre isso.
3. **A descoberta:** em certo momento, **antes da missão de reverter o erro**, a party **descobre** a falha (e a mentira).
4. **A conversa (cena de PURO DIÁLOGO, sem escolhas in-game):** a party conversa com Gus sobre como **todo mundo comete erros, até os mais inteligentes**, e o **perdoa**. É cutscene dialogal, não gameplay.
5. **A reversão:** desfazer o efeito do erro é uma **missão extra OBRIGATÓRIA**, estimulada pela party, mas **sob comando do amigo TANKER (Bento "Requiem")**. Lição embutida: **não se pode ser perfeito em tudo**; a **necessidade de pedir ajuda quando preciso** evita erros desnecessários e previsíveis. O prodígio segue a liderança do tanque justo onde falhou sozinho.
   - **Gatilho condicionado ao Bento recrutado (decisão do criador 2026-07-14, achado PS-R7):** o recrutamento é de **ordem livre** (só o Cauã é fixo #1), então o beat da reversão **NÃO dispara em % fixo de campanha**: dispara na **PRIMEIRA oportunidade DEPOIS que o Bento se junta à party**. Preserva a ordem livre e mantém a lição nomeada do Bento (é ELE, o tanker, quem comanda). Se o jogador deixa o Bento pro fim, o arco acontece mais tarde; nada trava. A falha em si (beat 1) pode ser plantada antes; a descoberta (3), a conversa (4) e a reversão (5) é que ficam gated pelo Bento estar presente.

Casa com o perfeccionismo canônico do Gus (base gifted-kid), com a party como círculo de confiança, e com a dualidade tímido-fora / destemido-dentro (aqui a armadura da confiança em batalha racha na vida real).

**FALHA CONCRETA DEFINIDA (brainstorm do líder, 2026-07-18; "combine tudo": otimização + código + decisão fria + aviso ignorado, num pecado só):** o Gus tenta **OTIMIZAR** uma **infra crítica de função dupla**, que serve a um **aliado/facção** E à **missão principal** ao mesmo tempo. Escreve um patch/conjuro que acha elegante (magia = software). **O Bento o avisa** (a fala Asmódico dele já canônica no guia de voz: "a peça velha te ensina onde a nova vai quebrar de novo"), e o Gus, confiante na própria cabeça (a frieza do cálculo, a face Dragon fora de hora), **ignora e aplica sozinho**. O perfeccionista não pede ajuda, o oposto exato do Asmódico "recusa antes de errar". O patch tem um **BUG com custo oculto** (Bastiat, "o que não se vê") que só se manifesta depois: abre uma **brecha que a Sterling/FIR explora**, prejudicando a **campanha** (missão) E o **aliado** (facção) de uma vez. Dano duplo, público e com laço. O perfeccionismo então faz o Gus **esconder que o bug foi DELE e mentir** sobre a causa (beats 2-3). A reversão é **comandada pelo Bento** (beat 5): ele avisou, ele conduz, a lição encarnada; e aprofunda o conflito Gus×Bento (moderno vs tradição) rumo à aliança do ato 3.

> **Ainda aberto (pra detalhamento posterior):** (a) o SISTEMA específico, qual infra/aliado (candidatos: rede de antenas do Underground/Linda, ou uma infra neutra de que a missão depende); (b) a **cronologia exata** no `arco-principal.md` (com o `narrative-designer`; descoberta/conversa/reversão disparam na 1ª oportunidade DEPOIS que o Bento entra na party, gate canônico); (c) a **redação** do diálogo da cena de perdão (beat 4) via `narrative-writer`.

### Como isso vira FALA (fora de combate)
- Com estranhos: **curto, cauteloso, econômico**; observa antes de se abrir.
- Com o círculo de confiança: **caloroso, tagarela, brincalhão**; solta metáforas de programação sem filtro.
- Resolve por **lógica, não por força** (Pillar 4): analisa em voz alta, usa jargão de código como muleta natural.
- **Rage leve cômico contra hardware x software** é o tic de humor recorrente. O software é o aliado justo; o hardware velho é o vilão do dia a dia.

### Banco de falas de rage leve cômico (hardware x software): rascunho do criador + orquestrador
(A primeira é a canônica do criador; as demais são geradas no mesmo espírito, para o `narrative-writer` selecionar/expandir.)

1. "Essas porcarias velhas nunca funcionam direito. Por isso prefiro codar a montar…"
2. "Software não enferruja. Já esse cabo aqui, é capaz de criar vida própria só pra me irritar."
3. "Comprei 'seminovo'. Ou seja: já morreu uma vez e ressuscitaram na marra."
4. "No código, se dá erro, ele pelo menos AVISA. Esse capacitor só solta fumaça e finge que a culpa é minha."
5. "Meu pai chama de gambiarra. Eu chamo de arquitetura resiliente sob restrição de orçamento."
6. "Se hardware fosse honesto, vinha com um README dizendo em que dia ele pretende falhar."
7. "Solda fria de novo. Eu escrevo mil linhas sem errar uma chave, mas encostar um ferro quente já é demais pra esse mundo."
8. "Isso não é bug do meu código. É feature do universo me odiando por eu comprar de segunda mão."
9. "Reiniciar não conserta hardware, mãe. Isso é privilégio de quem trabalha com software."
10. "Um dia eu emulo tudo isso e jogo esse ferro-velho pela janela. Um dia."
11. (ao se queimar de leve na solda, missão da VRAM, perde 1 HP) "Ai! Viu? É por isso que eu CODO. Software não queima o dedo de ninguém."

> Nota de consistência: casa com o loop de hardware (Pillar 3, óculos/matriz/Tavus-Drive) e com o RE que o Gus faz (ele emula em software o que não confia no hardware, ex.: o app de mini-mapa nos óculos). O rage é afetuoso, nunca amargo; é a voz de um menino brilhante brigando com sucata.

## CAUÃ "VOLT" BERENGER (guia de voz bilíngue pt-br/en-intl, definido pelo líder, 2026-07-18)

> **Status:** guia de voz aprovado para uso. Complementa (não substitui) o canon de personagem em `characters/caua-volt.md`. Fonte de falas concretas e reutilizáveis para o `narrative-writer` selecionar/expandir na redação final (mesmo modelo do "Banco de falas" do Gus acima).
>
> **Cross-ref:** `characters/caua-volt.md` (canon completo, wound/want/need/flaw, memórias formativas, pulled quotes), `characters/party.md` (matriz de linguagens-âncora, dinâmicas de conflito), `characters/gus.md` (voice do Gus pro banter), `guia-dialogos.md` (formato: aspas, zero em-dash, beat de ação em vez de tag com advérbio), `gus-apartes-c-arcane.md` (sistema canônico separado de apartes+revides do Gus; ver nota na seção de banter abaixo para não confundir os dois sistemas).
>
> **Regra bilíngue:** cada fala concreta vem em **pt-br e en-intl lado a lado**. Gíria NÃO é traduzida literal; o en-intl busca o equivalente que soa igual de natural na boca de um moleque de 13 anos de comunidade, sem modismo que envelhece. Onde a escolha não é óbvia, a nota diz o porquê. Escolhas marcadas **(PROPOSTA, confirmar)** ainda não têm aval do líder.

### 1. Resumo da voz

Cauã tem 13 anos, é Striker dos Dutos Infernais, linguagem-âncora **Pythia**. Na superfície é energia alta: frases curtas, exclamativas, gíria de comunidade atemporal ("mano", "vambora", "firmeza", "tô", "sussa"), tic físico de estalar os dedos quando empolga (descarrega um micro-pulso involuntário, efeito visual cyan). Por baixo da energia mora uma camada de contenção emocional aprendida cedo: aos 8 anos, na notícia da morte do irmão Davi, ele não gritou nem chorou na hora, foi pro quarto e ficou 5 dias quase mudo. Essa contenção não desaparece quando ele cresce, ela SOMA à energia: ele sabe exatamente quando parar de ser o garoto empolgado e virar o garoto quieto. Nunca os dois ao mesmo tempo. O teste de voz única (`party.md`): se uma fala do Cauã sai igualmente natural na boca do Gus ou da Jaci, ela está errada, refazer.

### 2. Combate (instinto + protetor)

Contraponto ao Gus/"Dragon" (líder frio e calculista em batalha): o Cauã é o calor da linha de frente. Grita, avança primeiro, mas o impulso dele é sempre proteger a party, nunca só "brilhar sozinho" (ele é Striker E guardião da comunidade). Pool de barks por momento, para o `narrative-writer` escolher/variar (evitar repetir sempre a mesma linha).

**Iniciar / avançar**
- PT: "Vambora! Compila e roda!" (estala os dedos, pulso cyan visível)
- EN: "Let's go! Compile and run!" (snaps his fingers, cyan pulse flickers)
- PT: "Firmeza, mano. Eu vou na frente."
- EN: "We're solid, bro. I'm taking point."

**Descarregar o EMP**
- PT: "Tome essa carga!" (soco no ar, onda cyan expande dos nós acumuladores)
- EN: "Eat this charge!"
- PT: "Descarregando... AGORA!"
- EN: "Discharging... NOW!"

**Proteger / cobrir um aliado**
- PT: "Fique atrás, eu seguro!" (se posiciona entre o aliado e o inimigo)
- EN: "Get behind me, I got this!"
- PT: "Passe por mim. Eu aguento o resto."
- EN: "Get past me. I'll hold the rest."

**Aliado em perigo (HP baixo)**
- PT: "Ei! Aguenta aí, tô chegando!" (voz sobe, exo-botas disparam)
- EN: "Hey! Hold on, I'm coming!"
- PT: "Não. Hoje não." (frases cortadas, contenção sob pressão) "Tô chegando."
- EN: "No. Not today." (clipped, holding it together) "I'm coming."

**Vitória**
- PT: "É ISSO, mano!" (soca o ar, sorriso aberto)
- EN: "That's it, bro!"
- PT: "Compilou. Rodou. Ganhamos."
- EN: "Compiled. Ran. We won."

**Tomar dano / perigo**
- PT: "Ah, foi mal, essa doeu." (ri torto, sem reclamar de verdade)
- EN: "Ah, my bad, that one hurt."
- PT: "Tô de pé. Segue o jogo."
- EN: "Still standing. Keep going."

**Retomar fôlego**
- PT: "Só um segundo... tô voltando." (respira fundo, estala o dedo devagar, controlado, diferente do tic de empolgação)
- EN: "Just a sec... I'm coming back." (slow controlled finger-snap, different rhythm from the hype tic)

### 3. Banter com o Gus (rivalidade fraterna, ponto pra cada lado)

**Nota de escopo:** estas trocas são banter genérico de caminhada/descanso, distinto do sistema canônico de apartes+revides do Gus (`gus-apartes-c-arcane.md`, aprovado linha a linha, com régua fato x juízo sourced). Aqui NÃO se introduz fato técnico novo carente de fonte: os argumentos usam só o que já é canon em `party.md`/`caua-volt.md` (Pythia é rápida de escrever, perdoa erro, "te abraça"; C-Arcane é baixo-nível mas legível). Se o líder quiser este banter promovido ao mesmo rigor sourced do sistema de apartes, é decisão separada dele.

**Regra do líder:** ninguém humilha. Cada um marca ponto; às vezes o Cauã fecha vencendo.

**B1, "o abraço"**
- CAUÃ (PT): "Pythia te abraça, Gus. C-Arcane só te processa."
- CAUÃ (EN): "Pythia hugs you, Gus. C-Arcane just processes you."
- GUS (PT): "Prefiro ser processado direito a ser abraçado errado." (pausa de 1s, processando)
- GUS (EN): "I'd rather be processed right than hugged wrong." (1-second pause, processing)
- CAUÃ (PT): "Errado não. Rápido." (sorriso torto, fecha o ponto)
- CAUÃ (EN): "Not wrong. Fast." (crooked grin, closes the point)
- *Resultado: Cauã fecha.*

**B2, "o parêntese esquecido"**
- CAUÃ (PT): "Esqueci um parêntese ontem. Pythia nem ligou, rodou igual."
- CAUÃ (EN): "Forgot a parenthesis yesterday. Pythia didn't even care, ran anyway."
- GUS (PT): "Rodou errado, então."
- GUS (EN): "So it ran wrong."
- CAUÃ (PT): "Rodou RÁPIDO. Errado eu conserto depois."
- CAUÃ (EN): "Ran FAST. I fix wrong later."
- GUS (PT): "Depois de quebrar o quê?"
- GUS (EN): "After you broke what?"
- CAUÃ (PT): (dá de ombros) "Nada que não dava pra remendar."
- CAUÃ (EN): (shrugs) "Nothing that couldn't be patched."
- *Resultado: Gus marca ponto (risco real), Cauã não admite.*

> *Nota de leitura (eixo compilado/interpretado):* "Rodou RÁPIDO" aqui significa **ficou pronto rápido**, o relógio do programador, e nunca "executou rápido". O B6 abaixo confirma a leitura ("ia disparar antes SIM. Na semana que vem. Quando eu terminasse de escrever"). **Não converter esta fala em bark de combate:** fora do contexto do B2 ela inverte o eixo compilado/interpretado, que é definição do Gus original e não se move.

**B3, "compila e roda" (a piada de sempre)**
- CAUÃ (PT): "Compila e roda, Gus."
- CAUÃ (EN): "Compile and run, Gus."
- GUS (PT): "Compila e roda não é argumento, Cauã. É bordão."
- GUS (EN): "Compile and run isn't an argument, Cauã. It's a catchphrase."
- CAUÃ (PT): "Bordão que funciona TODA vez é argumento, mano."
- CAUÃ (EN): "A catchphrase that works EVERY time is an argument, bro."
- *Resultado: empate cômico, ninguém cede, os dois riem e seguem andando.*

**B4, "o abraço, parte 2" (o momento morno)**
- GUS (PT): "Cauã. Por que 'abraça'? Por que não 'aceita', 'permite', 'tolera'?"
- GUS (EN): "Cauã. Why 'hugs'? Why not 'accepts', 'allows', 'tolerates'?"
- CAUÃ (PT): "Porque quando eu erro, mano, eu não quero ser TOLERADO." (beat, mais sério do que o normal) "Eu quero ser pego antes de cair."
- CAUÃ (EN): "Because when I mess up, bro, I don't wanna be TOLERATED." (beat, more serious than usual) "I want to be caught before I fall."
- GUS (PT): (pausa de 1s) "...isso eu não tenho resposta técnica."
- GUS (EN): (1-second pause) "...I don't have a technical answer for that."
- *Resultado: Cauã fecha, e fecha fundo (subtexto do wound sem nomear o wound).*

**B5, "ensinar os pequenos"**
- CAUÃ (PT): "Os moleques novos dos Dutos aprendem Pythia em uma tarde, Gus. UMA tarde."
- CAUÃ (EN): "The new kids in the Ducts learn Pythia in one afternoon, Gus. ONE afternoon."
- GUS (PT): "Aprendem a escrever. Não aprendem por que funciona."
- GUS (EN): "They learn to write it. Not why it works."
- CAUÃ (PT): "Eles têm OITO anos e já estão PROTEGENDO o próprio bloco. 'Por que funciona' vem depois."
- CAUÃ (EN): "They're EIGHT and already protecting their own block. 'Why it works' comes later."
- *Resultado: Cauã fecha (o argumento bate direto no goal dele: proteger a comunidade jovem).*

**B6, "o relógio errado" (callback pós-combate)**
- GUS (PT): (limpando o Tavus-Drive, sem olhar) "Se você tivesse escrito aquele pulso em C-Arcane, tinha disparado antes."
- GUS (EN): (wiping down his Tavus-Drive, not looking up) "If you'd written that pulse in C-Arcane, it would've fired sooner."
- CAUÃ (PT): "Ia disparar antes SIM. Na semana que vem. Quando eu terminasse de escrever."
- CAUÃ (EN): "It would've fired sooner, YEAH. Next week. When I finished writing it."
- GUS (PT): (pausa) "...ponto seu."
- GUS (EN): (pause) "...point for you."
- *Resultado: Cauã fecha, e o Gus admite (raro, sinal de respeito real).*

### 4. Momentos pesados / contenção

Regra de voz: quando é hora pesada, o bordão SOME. Sem "compila e roda", sem estalar dedo empolgado, sem exclamação. Frases curtas viram frases INCOMPLETAS, cortadas antes do fim, ou ele simplesmente não fala e faz alguma coisa com as mãos (chá, uma ferramenta, qualquer coisa) até a hora de falar chegar. É a mesma contenção da memória formativa dos 12 anos (a cozinha, o chá, o silêncio de 3 minutos antes dele falar).

- **Pulled quote canônico (não reescrever, só usar):** "Eu fui rápido. Eu também devia ter ficado." / EN (aprovado pelo líder 2026-07-18): "I was fast. I should've stayed too."
- **Pulled quote canônico:** "Volt não é só voltagem. Voltar também conta." / EN (aprovado pelo líder 2026-12-23): "Volt isn't just voltage. A circuit needs a way back." O par Volt/voltar não existe em inglês, e o inglês recria o efeito com outro jogo de palavras (política do líder, 2026-08-28; `guia-dialogos.md` §11, regra 2): corrente só corre em circuito fechado, com caminho de volta, e "a way back" carrega os dois sentidos, o do fio e o de voltar para quem ficou.

Falas novas reutilizáveis, mesmo registro:

- PT: "Não precisa falar nada. Só fique." (oferecido a um aliado ferido/de luto, não a si mesmo)
- EN: "You don't have to say anything. Just stay."
- PT: "Eu não choro fácil." (pausa) "Isso não quer dizer que não doeu."
- EN: "I don't cry easy." (pause) "Doesn't mean it didn't hurt."
- PT: "Deixa eu ficar quieto um pouco." (pausa) "Só um pouco."
- EN: "Let me be quiet for a bit." (pause) "Just a bit."
- PT: (sobre Davi, se alguém pergunta) "Ele ia gostar de você." (não elabora, muda de assunto)
- EN: "He would've liked you." (doesn't elaborate, changes the subject)
- PT: (payoff Subestação 7, retorno de aprofundamento) "É aqui." (pausa longa) "Eu nunca trouxe ninguém aqui."
- EN: "This is it." (long pause) "I've never brought anybody here."

### 5. Registro e gíria

Paleta atemporal (aprovada pelo líder: "mano", "vambora", "firmeza", "tô", "sussa"), sem modismo datável. Equivalentes en-intl abaixo; onde não é óbvio, a nota explica a escolha.

| Gíria pt-br | Uso | Equivalente en-intl | Nota |
|---|---|---|---|
| mano | vocativo afetuoso, o Cauã chama o Gus assim especificamente (canon: "Chama o Gus de mano") | **bro** (aprovado pelo líder 2026-07-18 como tradução fixa do endereçamento ao Gus) | "bro" mantém o calor fraterno; "man" fica como variante mais neutra em frases exclamativas soltas ("Ah, man!") quando não é vocativo direto |
| vambora | convite pra agir/ir, contração de "vamos embora" | **let's go** | mantém a energia curta e monossilábica de comando; "c'mon" serve como variante quando é mais chamado de atenção que ordem de marcha |
| firmeza | confirmação/aprovação, "tá certo, combinado, sólido" | **solid** / **we're good** | "solid" pra resposta seca de aprovação; "we're good" quando é asseguramento direto a um aliado nervoso |
| tô | contração oral de "estou" | contrações naturais do inglês (I'm, I've, gonna, gotta) | não é gíria lexical, é REGISTRO; o inglês já contrai por padrão, então não força uma gíria extra ali, só mantém o texto sempre contraído (nunca "I am", sempre "I'm") |
| sussa | "de boa, relaxado, sem estresse" | **chill** / **easy** | "chill" quando ele acalma outro personagem; "easy" quando é auto-tranquilizador antes de agir sozinho |
| compila e roda (bordão-assinatura) | ação vale mais que perfeição, "para de pensar e faz" | **compile and run** (aprovado pelo líder 2026-07-18) | mantém o trocadilho de programação E a cadência monossilábica-punchy; alternativa descartada: "ship it" (soa natural em inglês mas perde o trocadilho específico de "compilar") |
| Pythia te abraça | personificação afetuosa da linguagem-âncora | **Pythia hugs you** (aprovado pelo líder 2026-07-18) | tradução literal deliberada: "hugs" preserva a imagem carinhosa/infantil que "abraça" carrega; alternativa descartada "Pythia's got you" (mais idiomática em inglês, mas perde a imagem física do abraço, que é o ponto emocional da frase) |

### 6. Não fazer

- Não deixar o bordão de empolgação vazar pra cima de um momento pesado (contradiz a contenção canônica: "sabe quando calar").
- Não fazer "garoto durão sem sentimento" (regra já canônica em `caua-volt.md`: ele chora quando é hora, e o Gus respeita).
- Não infantilizar: tem 13 anos, lidera comunidade, é adulto em maturidade mesmo com energia de moleque.
- Não deixar ele "vencer" toda discussão com o Gus nem "perder" todas: o banter é equilíbrio, ninguém humilha (regra do líder).
- Não usar arma de fogo; o EMP é magia cinética (Pillar 2), nunca tratado como arma real.
- Não traduzir gíria palavra por palavra perdendo o registro (regra bilíngue): o teste é "soa natural na boca de um moleque de 13 de comunidade em inglês", não "é a tradução literal do dicionário".
- Não usar modismo/trend datável em nenhuma das duas línguas (a gíria tem que envelhecer bem).
- Não escrever travessão/em-dash em nenhuma fala (convenção do projeto: só aspas; beat de ação ou reticências resolvem interrupção).
- Teste de voz única (herdado de `party.md`): se uma fala do Cauã sair igualmente natural na boca do Gus ou da Jaci, ela está errada, refazer.

---

## JACI "PROXY" VANDERBIST (guia de voz bilíngue pt-br/en-intl, definido pelo líder, 2026-07-18)

> **Status:** guia de voz aprovado para uso. Complementa (não substitui) o canon de personagem em `characters/jaci-proxy.md`. Fonte de falas concretas e reutilizáveis para o `narrative-writer` selecionar/expandir na redação final (mesmo modelo do "Banco de falas" do Gus e do guia do Cauã acima).
>
> **Cross-ref:** `characters/jaci-proxy.md` (canon completo, wound/want/need/flaw, memórias formativas, pulled quotes), `characters/party.md` (matriz de linguagens-âncora, dinâmicas de conflito, regra de romance nuançada §"Sem triângulos"/"Não fazer", atualizada 2026-07-18), `characters/gus.md` (voice do Gus pro subtexto), `characters/caua-volt.md` (contraste Pythia-velocidade x Pythia-precisão), `guia-dialogos.md` (formato: aspas, zero em-dash, beat de ação em vez de tag com advérbio), `comic-reliefs/cena-09-off-by-one.md` "Off-by-one" (script canônico do tic).
>
> **Regra bilíngue:** cada fala concreta vem em **pt-br e en-intl lado a lado**. Jaci tem pouca gíria (registro científico/suave), então o risco de perda na tradução é menor que no Cauã; o cuidado aqui é manter a cadência maternal-mas-11-anos e a precisão clínica soando igualmente naturais nas duas línguas. Onde a escolha não é óbvia, a nota explica o porquê. Como este é o primeiro guia de voz da Jaci, **todas** as escolhas en-intl abaixo são **(PROPOSTA, confirmar)**, mesmo quando não repetido em cada linha.

### 1. Resumo da voz

Jaci tem 11 anos (a mesma idade do Gus), é Healer/buffer biológica do Vilarejo do Pelicano Branco (Selve Sombria), linguagem-âncora **Pythia**. Na superfície é a voz mais macia da party: frases médias, cadência maternal apesar da idade, vocabulário científico misturado com botânica. Nunca nomeia doença pelo nome clínico, nomeia pelo sintoma ("o que mexe na linfa, não o que mexe no sangue, são coisas diferentes"). Tic: conta e reconta ampolas o tempo todo, dentro e fora de combate; quando o número não fecha (off-by-one, `comic-reliefs/cena-09-off-by-one.md`), ela trava numa pequena espiral até resolver.

Por baixo da voz macia mora a mesma linguagem-âncora do Cauã (Pythia), mas com filosofia OPOSTA (decisão do líder 2026-07-18, ponto 2). Pro Cauã, Pythia é velocidade e impulso: roda rápido, perdoa o erro, conserta depois. Pra Jaci, Pythia é leitura e exatidão: perdoa o erro, mas pede pra você recontar antes de seguir em frente. A lição que ela herdou da avó Anciã Mariana ("contar é cuidar", `jaci-proxy.md` memória dos 6 anos) vira o eixo da versão dela da linguagem. Onde o Cauã diria "rodou errado, eu conserto depois", a Jaci diria "reconta, aprende, cuida", frase que ela repete baixinho pra si mesma como uma espécie de mantra técnico (ver §4).

Par de falas lado a lado pra marcar o contraste (não é banter entre os dois, é a mesma linguagem-âncora com duas filosofias, algo que o jogador percebe se ouvir os dois em sequência):

- CAUÃ (PT): "Pythia te abraça. Pythia perdoa o ponto-e-vírgula esquecido."
- CAUÃ (EN): "Pythia hugs you. Pythia forgives the forgotten semicolon."
- JACI (PT): "Pythia perdoa o erro." (pausa) "Mas Pythia também pede pra você recontar."
- JACI (EN): "Pythia forgives the mistake." (pause) "But Pythia also asks you to recount." (nota: "recount" carrega o duplo sentido contar-de-novo/relatar que "recontar" tem em português, tradução quase 1:1, sorte rara)

**Teste de voz única** (`party.md`): se uma fala da Jaci soa igualmente natural na boca do Cauã (rápida demais, sem o cuidado de recontar) ou do Gus (processada demais, sem calor humano), ela está errada, refazer.

### 2. Combate (calma clínica sob pressão)

Contraponto total ao Cauã (grita, avança primeiro, calor de linha de frente): a Jaci é a calma no centro do caos. **Nunca grita**; quando o perigo é maior, a voz dela fica MAIS baixa e MAIS lenta, nunca mais alta. Prioriza a ferida antes da emoção, avisa perigo com frieza técnica, dá comando curto que soa mais como diagnóstico do que como ordem. Pool de barks por momento, para o `narrative-writer` escolher/variar.

**Avaliar / abrir o jaleco**
- PT: "Deixa eu ver. Não se mexa." (ajoelha, olhos correndo o corpo do aliado, mão já no jaleco)
- EN: "Let me see. Don't move." (kneels, eyes scanning the ally's body, hand already reaching for her coat)

**Aplicar cura / bio-sutura**
- PT: "Segure a respiração. Isso fecha rápido." (pressiona a ampola contra o corte)
- EN: "Hold your breath. This closes fast." (presses the ampoule against the cut)
- PT: "Fique parado dois segundos. Só dois."
- EN: "Stay still for two seconds. Just two."

**Avisar perigo com frieza técnica**
- PT: "Calma. Primeiro a hemorragia."
- EN: "Hold on. The bleeding first."
- PT: "Não respire fundo. Costela trincada."
- EN: "Don't breathe deep. Cracked rib."

**Comando calmo (emergência que vira ordem sem gritar)**
- PT: "Você, deite. Agora." (tom de diagnóstico, não de grito)
- EN: "You, lie down. Now." (delivered like a diagnosis, not a shout)

**Aliado em perigo (HP baixo)**
- PT: "Fique comigo. Conte comigo: dez, nove..." (voz baixa, ampola já na mão antes de terminar a frase)
- EN: "Stay with me. Count with me: ten, nine..." (low voice, ampoule already in hand before she finishes the sentence)

**Vitória**
- PT: "Ninguém sangrando demais. Boa contagem." (guarda as ampolas, confere de novo antes de deixar o sorriso aparecer)
- EN: "No one bleeding too much. Good count." (puts the ampoules away, checks again before letting herself smile)

**Tomar dano**
- PT: "Isso vai deixar marca." (pausa, sem parar de tratar o outro) "Depois eu cuido de mim."
- EN: "That's gonna leave a mark." (pause, without stopping treatment on the other) "I'll deal with myself later."

**Recontagem pós-combate (o tic entra até no fim da luta)**
- PT: "Espere. Deixa eu contar de novo." (conta as ampolas restantes, memoriza o gasto)
- EN: "Wait. Let me count again." (counts the remaining ampoules, memorizes what was spent)

### 3. Interação com o Gus (o cuidado + o subtexto velado)

Não é banter de rivalidade como o Cauã; é aliança emocional. Jaci é, por canon (`jaci-proxy.md` §Interno), **a única companion que efetivamente cuida do Gus emocionalmente**, e faz isso sem verbalizar, via gestos.

#### 3.1 O cuidado (ação primeiro, frase rara, decisão do líder ponto 1)

O padrão é MIX: ela FAZ o cuidado (serve, empurra, ajeita) e, raramente, solta uma frase curta que gruda. Cuidado = verbo comum; frase = evento raro, guardado pros momentos que realmente pesam. Regra de uso: no máximo 1 a 2 frases-que-ficam por arco companion dela; se ela verbaliza toda hora, a frase perde a força.

- PT: (serve chá sem perguntar, põe na frente de quem está exausto) [sem fala]
- EN: (pours tea without asking, sets it down in front of whoever is exhausted) [no line]
- PT: (empurra uma ampola extra pro bolso de um aliado antes de uma missão perigosa, sem dizer nada)
- EN: (slips an extra ampoule into an ally's pocket before a dangerous mission, without a word)
- PT: "Tome." (só isso; a ampola já resolve o resto)
- EN: "Here." (that's it; the ampoule does the rest of the talking)
- PT: "Você cuida da gente." (pausa) "Mas você também precisa que cuidem de você." (pulled quote canônico, climax, `jaci-proxy.md`; raríssimo, guardado pro momento certo)
- EN: "You take care of us." (pause) "But you need someone to take care of you too."

#### 3.2 O subtexto platônico velado Jaci x Gus (recém-canonizado, regras ESTRITAS)

Canon: `party.md` §"Sem triângulos" + §"Não fazer" (exceção nuançada 2026-07-18). Regras herdadas, repetidas aqui pra fixar: nunca dito em voz alta por nenhum dos dois; aparece só em gesto, um emoji de carinha (ver §5), uma hesitação; nunca vira triângulo, declaração ou "arco romântico"; se um leigo perceber, foi longe demais. É a camada extra do "cuidar sem dizer", não um enredo.

**Exemplo A (rotina que vira gesto, chegada de missão pesada)**
- PT: (a Jaci já está com o chá pronto quando o Gus chega, antes mesmo dele abrir a boca) "Sente aí." (aponta a cadeira, não olha pra ele enquanto fala, olha pra chaleira)
- EN: (Jaci already has the tea ready when Gus arrives, before he even opens his mouth) "Sit." (points at the chair, doesn't look at him while she says it, looks at the kettle instead)
- *Nota de sutileza:* o não-olhar é o detalhe que carrega o subtexto; a fala em si é puro cuidado funcional, um leigo lê só isso.

**Exemplo B (perfeccionismo do Gus, intervenção clínica com camada dupla)**
- PT: (põe a mão no pulso dele, checando) "Seu pulso tá rápido demais pra quem só tá sentado lendo." (pausa) "Descanse." (solta a mão rápido, como se tivesse percebido que segurou por tempo demais)
- EN: "Your pulse is too fast for someone who's just sitting there reading." (pause) "Rest." (lets go quickly, as if she'd noticed she was holding on a beat too long)
- *Nota de sutileza:* a justificativa clínica é o disfarce (plausible deniability); o único tell é "um beat a mais" antes de soltar. Nada além disso.

**Exemplo C (vulnerabilidade rara do Gus, reação por ausência de comentário)**
- Contexto: beat canônico da reflexão pós-perda das sementes (`jaci-proxy.md` §Mini-quest pós-recrutamento), onde o Gus quebra parcialmente a frieza técnica dele.
- PT: (o Gus fala mais do que costuma; ela escuta até o fim sem interromper) (pausa longa) "Conta as ampolas comigo?" (muda de assunto, mas fica mais perto do que precisava ficar)
- EN: (Gus says more than he usually does; she listens all the way through without interrupting) (long pause) "Count the ampoules with me?" (changes the subject, but stays closer than she needed to)
- *Nota de sutileza:* ela não comenta o que ele disse, não retribui em palavras; o "mais perto do que precisava" é o único sinal, e cabe inteiro dentro de uma cena cuja função primária é outra (ele processando o luto das sementes).

**A linha que NÃO se cruza:**
- Nunca é dito em voz alta por nenhum dos dois, nem em pensamento narrado explicitamente como "amor" ou "gosto dele".
- O emoji de carinha (§5) só aparece em beat de ação, nunca substitui ou decora a fala como se fosse mensagem de texto.
- Nenhum toque além do já justificável clinicamente (pulso, testa, ombro de apoio). Sem mão dada fora de contexto de perigo/resgate, sem abraço que não seja de socorro, jamais beijo.
- Nenhum outro personagem comenta, percebe ou brinca sobre isso; isso mataria a sutileza e viraria "arco romântico" ou piada de shipping, violando `party.md`.
- Nenhuma cena "só os dois" com blocking romântico (golden hour, trilha subindo, câmera se aproximando). O momento sempre acontece dentro de uma cena cuja função primária é outra (curar, contar ampola, esperar o resto da party).
- O Gus nunca reage verbalmente além do já estabelecido no canon dele (pausa de 1s processando, no máximo).
- Regra de calibração: se ao reler a cena um leigo perguntaria "eles estão namorando?", cortar e reescrever mais frio.

### 4. Momentos pesados / a sobre-responsabilidade

Regra de voz: quando é hora pesada, ao contrário do Cauã (o bordão SOME, silêncio total), na Jaci o **tic de contar INTENSIFICA**. Ela perde a conta, repete o número errado, entra na espiral do off-by-one (canon `comic-reliefs/cena-09-off-by-one.md`). É o sintoma dela de sobrecarga: o nome técnico do problema aparece antes do nome emocional.

**Pulled quotes canônicos** (não reescrever, só usar; `jaci-proxy.md`):
- PT: "Faltou uma."
- EN: "One's missing."
- PT: "O que mexe na linfa, não o que mexe no sangue. São coisas diferentes."
- EN: "What moves in the lymph, not what moves in the blood. Those are different things."
- PT: (pós-perda sementes) "Eu sei. Eu também não consigo salvar tudo. Vou seguir tentando, com menos."
- EN: "I know. I can't save everything either. I'll keep trying, with less."

Sobre o wound dos pais (regra canônica: seed silente, NÃO dramatizar, `jaci-proxy.md` §Não fazer). Quando perguntada direto, Jaci ecoa quase literalmente as palavras que a própria Mariana usou com ela aos 3 anos (memória formativa canônica), sem chorar, sem discurso:

- PT: "O corpo deles parou de fazer o que precisa fazer." (pausa) "Eles tentaram. Não conseguiram. Eu sei a diferença." (não elabora)
- EN: "Their bodies stopped doing what they needed to do." (pause) "They tried. They couldn't. I know the difference." (doesn't elaborate)
- *Nota:* o eco quase literal da fala de Mariana é deliberado, mostra que a voz da Jaci foi herdada, não inventada, sem precisar narrar isso em texto.

Falas novas reutilizáveis, mesmo registro (sobrecarga sem drama):

- PT: "Eu contei errado." (pausa) "De novo."
- EN: "I miscounted." (pause) "Again."
- PT: "Reconte. Aprenda. Cuide." (baixinho, só pra si, antes de recomeçar a contagem, o mantra do ponto 2)
- EN: "Recount. Learn. Care." (quietly, just to herself, before she starts the count over)
- PT: "Não dá pra salvar todo mundo." (pausa) "Dá pra não desistir de ninguém antes da hora."
- EN: "You can't save everyone." (pause) "You can refuse to give up on anyone before it's time." (nota: tradução literal da dupla-negação em português soa estranha em inglês; "refuse to give up" preserva o peso moral sem quebrar a cadência)

### 5. Registro científico + paleta de emojis-piloto (PROPOSTA, decisão nova do líder, aguarda confirmação)

**Registro científico** (padrão de fala, não gíria):

| Padrão pt-br | Uso | Equivalente en-intl | Nota |
|---|---|---|---|
| Refere doença por sintoma, não por nome | "o que mexe na linfa", "o que aperta o pulmão" | mesma construção: "what messes with the X", "what tightens the Y" | metáfora corporal concreta em vez de jargão médico formal; o inglês aceita a mesma sintaxe quase 1:1 |
| Nomes de plantas/botânica como comparação | referências à flora da Selve pra explicar processo biológico | manter nome próprio (canônico ou Sylvarin) sem tradução, ou equivalente natural em inglês se for planta genérica | nome próprio nunca traduz; planta genérica pode virar termo comum em inglês |
| "off-by-one" (tic, termo técnico) | jargão de programação já emprestado no pt-br do jogo (`comic-reliefs/cena-09-off-by-one.md`) | **off-by-one** (mesmo termo, sem tradução) | já é empréstimo do inglês mesmo na fala em pt-br; o termo É a piada, não force tradução |
| Contagem em voz alta como regulação (tic) | "dez, nove, oito..." | mesma contagem, números cardinais em inglês | não é gíria, é comportamento; funciona igual nas duas línguas |
| Cadência maternal apesar da idade | frases médias, sem gíria infantil, tom de quem já cuidou antes | registro gentil, com a contração normal da fala; o cuidado aparece na escolha da palavra, e não na forma cheia | contraste deliberado com o registro solto e contraído do Cauã; Jaci pode usar "I am" cheio quando quer soar mais cuidadosa, não só "I'm" |

**Paleta de emojis-piloto** (decisão nova do líder, ponto 4; camada emocional NÃO-VERBAL, casa com "cuida sem dizer"; SÓ a Jaci por ora):

*Nível 1, cuidado geral (qualquer companion, contexto não-romântico, uso pouco mais frequente mas ainda raro):*
- 🌿 (folha): gesto de cuidado rotineiro e silencioso (ajeita bandagem, arruma ampola, cobre alguém com o jaleco). Aparece só quando o gesto NÃO tem fala associada, preenche o silêncio, não decora a fala.
- 😌 (rosto sereno): alívio clínico, "estabilizou", depois de uma cura bem-sucedida ou de confirmar que alguém está bem.

*Nível 2, subtexto Jaci x Gus (exclusivo, ultra-raro, é literalmente o "emoji de carinha" citado em `party.md`):*
- 🙂 (sorriso fechado, discreto): reservado pros momentos de §3.2. Regras de uso: (1) sempre emparelhado com um gesto de cuidado já em curso, nunca sozinho; (2) aparece no máximo 2 a 3 vezes na campanha inteira, a raridade É o peso; (3) nunca ao lado de coração, beijo, olhinho de coração ou piscadinha; (4) some 100% do tempo se houver qualquer outro personagem testemunhando o momento.

**Onde na UI (sugestão, líder decide):** anexado como beat de ação depois da fala/gesto, dentro da caixa de diálogo, do mesmo jeito que `(pausa)` já funciona na convenção do projeto (ex.: `"Tome." (🌿)`). Não decorar o retrato dela: expressão facial já é trabalho do `game-animator` (micro-expressão), não de emoji. Alternativa descartada: emoji flutuante sobre o retrato (tipo balão de reação), porque compete com o HUD e lê como "mensagem de texto", quebrando o tom mais literário do diálogo do jogo.

**Quando NÃO aparece:** em combate (a calma clínica não usa emoji, mantém o registro de comando do §2); em cenas com mais de 2 personagens presentes (risco de virar decorativo); em qualquer fala que já tenha uma frase-que-fica do §3.1 (a frase rara já carrega o peso sozinha, dobrar com emoji dilui).

**RISCO TÉCNICO obrigatório (líder, 2026-07-18): TOFU.** A fonte da UI é a PixelOperatorMono (Latin, motor próprio do glintfx, SEM fallback de fonte, ver `reference_fonte_ui_fallback`/`reference_terminal_glitch_fonte`); ela NÃO tem glifos de emoji. Inserir 🌿😌🙂 como caractere Unicode cru no texto do diálogo renderizaria TOFU (□). Portanto a implementação NÃO pode colocar o code-point de emoji direto na string user-facing. Duas trilhas viáveis (decisão técnica pendente antes de qualquer uso em produção): (a) estender a fonte com esses poucos glifos desenhados em pixel-art, casando com a pendência já existente FONT-EXTEND-GLITCH; ou (b) renderizar cada carinha como um SPRITE/ícone pixel-art inline (imagem no fluxo do diálogo, não caractere de texto), como um decorator. Este guia canoniza a INTENÇÃO (a camada emocional não-verbal), não o code-point Unicode literal. Item de backlog: EMOJI-JACI-FONTE.

### 6. Não fazer

- Não estética "menina sombria mística". Jaci é técnica, não onírica; heterocromia é resultado de correção de retina, sem prótese, não simbolismo (herdado de `jaci-proxy.md`).
- Não vampire vibe (pele alva é genética, não goth).
- Não maternal forçada: ela cuida porque sabe, não porque "menina sempre cuida" (herdado de `jaci-proxy.md`).
- Não morte-dos-pais dramatizada: trauma é seed silente, nunca centro de monólogo (herdado de `jaci-proxy.md`).
- Não deixar a filosofia de velocidade do Cauã vazar pra fala da Jaci: ela NUNCA diz "conserto depois", sempre reconta antes.
- Não gritar em combate, mesmo em emergência: contraste absoluto com o calor gritado do Cauã; a urgência dela sobe em precisão, nunca em volume.
- Não ler a caixa alta da Cena 9 (`comic-reliefs/cena-09-off-by-one.md`, "NÃO É OFF-BY-ONE.") como grito: é ênfase em voz firme.
- Não verbalizar o subtexto Jaci x Gus em NENHUMA circunstância (ver "linha que não se cruza", §3.2); na dúvida, cortar.
- Não deixar o emoji virar hábito de toda fala (poluição visual); a regra de raridade do §5 é rígida.
- Não deixar outro personagem comentar ou perceber o subtexto (mata a sutileza, vira shipping ou triângulo, violando `party.md`).
- Não usar travessão/em-dash em nenhuma fala (convenção do projeto: só aspas; beat de ação ou reticências resolvem interrupção).
- Teste de voz única (herdado de `party.md`): se uma fala da Jaci sair igualmente natural na boca do Cauã (rápida demais) ou do Gus (frio demais), ela está errada, refazer.

---

## BENTO "REQUIEM" CHEVALIER (guia de voz bilíngue pt-br/en-intl, definido pelo líder, 2026-07-18)

> **Status:** guia de voz aprovado para uso. Complementa (não substitui) o canon de personagem em `characters/bento-requiem.md`. Fonte de falas concretas e reutilizáveis para o `narrative-writer` selecionar/expandir na redação final (mesmo modelo do "Banco de falas" do Gus e dos guias do Cauã e da Jaci acima).
>
> **Cross-ref:** `characters/bento-requiem.md` (canon completo, wound/want/need/flaw, memórias formativas, pulled quotes), `characters/party.md` (matriz de linguagens-âncora, dinâmicas de conflito, exceção declarada Pillar 2), `characters/gus.md` (voice do Gus pro banter), `comic-reliefs/cena-01-sexta-feira-cinco-da-tarde.md` (Cena 1, "Sexta-feira, cinco da tarde", sinal do compilador), `comic-reliefs/cena-02-tabulacoes-vs-espacos.md` (Cena 2, "Tabulações vs Espaços", a guerra santa) e `comic-reliefs/cena-08-comentarios-em-latim.md` (Cena 8, "Comentários em Latim"), cenas canônicas usadas como matéria-prima, não reescritas aqui. `guia-dialogos.md` (formato: aspas, zero em dash, beat de ação em vez de tag com advérbio).
>
> **Regra bilíngue:** cada fala concreta vem em **pt-br e en-intl lado a lado**. Dois cuidados específicos do Bento: (a) **o latim litúrgico fica em latim nos dois idiomas** (nunca traduzido dentro da fala; um gloss entre parênteses aparece só neste guia, de apoio ao `narrative-writer`, nunca como legenda dupla in-game); (b) o **registro formal/arcaico pt-br** (frases longas com subordinadas, "vossa mercê" raríssimo) pede um equivalente en-intl **cerimonioso e natural**, sem virar pastiche shakespeariano. Onde a escolha não é óbvia, a nota explica o porquê. Como este é o primeiro guia de voz do Bento, **todas** as escolhas en-intl abaixo são **(PROPOSTA, confirmar)**, mesmo quando não repetido em cada linha.
>
> **Latim aprovado (decisão do líder, 2026-07-18):** as três frases-latim cunhadas neste guia (`Requiescat in codice` §2, `Compilet in aeternum` e `Fiat lex, fiat ordo` §4) foram revisadas e **aprovadas pelo líder em 2026-07-18**. Já são canon, não pedem mais confirmação.
>
> **Thee/thy/thou en-intl (decisão do líder, 2026-07-18, REVERSÃO da orientação anterior):** o líder decidiu que o Bento **USA `thee/thy/thou` em pinceladas no en-intl**, reservado aos momentos mais solenes (luto, juramento, bênção, sinal do compilador acompanhado de fala em inglês, despedida grave). **Nunca** no dia a dia nem em combate corriqueiro; nesses casos o inglês formal moderno do §5 (contração cheia "do not"/"I am") já basta. É a versão inglesa exata das "pinceladas de arcaísmo" do pt-br: pontual, nunca constante, nunca vira pastiche shakespeariano de frase inteira conjugada à moda antiga. Ver §5 e as falas marcadas abaixo.

### 1. Resumo da voz

Bento tem 14 anos (o mais velho da party), é Tanque/Defensor de Área da Ordem Recursiva (Catedrais de Neo-Sylvania), linguagem-âncora **Asmódico** (analógico tradicional, exceção declarada do Pillar 2: engrenagens no lugar de cartas). Na superfície é a voz mais formal e mais lenta da party: frases longas com cláusulas subordinadas, vocabulário arcaizante em **pinceladas** (não constante), pausa deliberada antes de qualquer resposta que importe. Tic físico: **o sinal do compilador**, uma cruz traçada sobre o cronômetro mecânico no peito, reservado a momentos graves (`comic-reliefs/cena-01-sexta-feira-cinco-da-tarde.md`). Chama o Gus de "garoto", quase carinho disfarçado de formalidade.

Por baixo da solenidade mora a filosofia que o pai Aldebrando ensinou aos 6 anos (`bento-requiem.md`, memória formativa): Asmódico **"recusa antes de errar"**, para e fica em silêncio diante da inconsistência, nunca explode nem força a passagem. É o oposto exato do Cauã ("roda rápido, conserto depois", `party.md`), e essa oposição é o eixo do §2 e do §3 abaixo. A firmeza não é frieza: é a mesma firmeza que segura o escudo, segura a party e segurou o próprio luto sozinho por três meses antes do jogo começar (`bento-requiem.md`, memória dos 14 anos).

**Teste de voz única** (`party.md`): se uma fala do Bento soa igualmente natural na boca do Cauã (rápida demais, sem pausa) ou do Gus (processada demais, sem peso solene), ela está errada, refazer.

### 2. Combate (a rocha, firme e protetora)

Contraponto a Cauã (grita, avança, calor de linha de frente) e a Jaci (calma clínica que fica mais baixa sob pressão): o Bento é **imóvel e tranquilizador**. Não grita nunca; a voz dele nem sobe nem desce muito sob dano, ela simplesmente não se move, do mesmo jeito que o corpo dele não se move do lugar que escolheu defender. Solene mas prático: cada bark transmite segurança à party antes de qualquer outra coisa. Pool de barks por momento, para o `narrative-writer` escolher/variar.

**Erguer escudo / defender**
- PT: "Atrás de mim." (planta os pés, o escudo-catedral já erguido antes da frase terminar)
- EN: "Behind me." (plants his feet, the cathedral-shield already raised before the sentence ends)
- PT: "O escudo aguenta."
- EN: "The shield holds."

**Cobrir a party (upgrade barreira gravitacional aliada)**
- PT: "Fique sob o campo. Eu estico até onde precisar."
- EN: "Stay under the field. I'll stretch it as far as it needs to go."
- PT: "Ninguém cai enquanto eu estiver de pé."
- EN: "Nobody falls while I'm still standing."

**Aguentar dano**
- PT: "Isso não foi nada." (voz sem tremer, mesmo com o escudo rachado)
- EN: "That was nothing." (voice steady, even with the shield cracked)
- PT: "Aguento mais." (pausa breve) "Sempre aguentei."
- EN: "I can take more." (short pause) "I always have."

**Aliado em perigo (HP baixo)**
- PT: "Não passa. Hoje não." (avança um passo à frente do aliado caído)
- EN: "It does not pass. Not today." (steps forward, placing himself ahead of the fallen ally)
- PT: "Levante atrás de mim. Eu seguro o resto."
- EN: "Get up behind me. I'll hold off the rest."

**Vitória (contida, nunca comemoração)**
- PT: "Está feito." (baixa o escudo devagar, sinal do compilador sobre o peito)
- EN: "It is done." (lowers the shield slowly, makes the sign of the compiler over his chest)
- PT: "Ninguém caiu. É o que importa."
- EN: "Nobody fell. That's what matters."

**Momento grave (o sinal do compilador)**
- PT: (faz o sinal do compilador, a cruz sobre o cronômetro) "Requiescat in codice." (pausa longa)
- EN: (makes the sign of the compiler, a cross over the chronometer) "Requiescat in codice." (long pause)
- *Nota:* latim cunhado pra este guia, **aprovado pelo líder em 2026-07-18, já é canon**, transposição do idioma litúrgico real pra dentro do idioma do jogo (regra de zero religião real: nada de "paz", "Deus" ou termos católicos diretos). "Requiescat in codice" ecoa "requiescat in pace" trocando "pace" por "codice" (código), e ecoa o próprio sobrenome do Bento, "Requiem". Fica igual nas duas línguas (regra bilíngue a). Gloss só de apoio ao `narrative-writer`, nunca legenda in-game: "que descanse no código".

### 3. Banter com o Gus (filosófico, o Bento marca ponto)

Regra canônica (`comic-reliefs.md`): os dois têm razão em metade dos casos; Bento **não é** saco de pancada nem piada de velho careta, ele é o mais sábio e o mais velho, e às vezes é ELE quem fecha o argumento. Respeito mútuo crescente ao longo da campanha. Eco deliberado das Cenas 2 ("Tabulações vs Espaços") e 8 ("Comentários em Latim") em duas das trocas abaixo, sem reescrever as cenas originais.

**B1, "tabulação, de novo" (eco Cena 2, ato mais tardio)**
- GUS (PT): "Fiz um conversor. Ele lê tabulação e espaço igual. Ninguém precisa brigar de novo."
- GUS (EN): "I made a converter. It reads tabs and spaces the same. Nobody has to fight about it anymore."
- BENTO (PT): (examina o pergaminho longamente antes de responder) "Isso não acaba a guerra, garoto. Só esconde o campo de batalha."
- BENTO (EN): (studies the scroll at length before answering) "This doesn't end the war, kid. It just hides the battlefield."
- GUS (PT): "Funciona, Bento."
- GUS (EN): "It works, Bento."
- BENTO (PT): "Funciona hoje. A Ordem sobreviveu três gerações não porque funcionou uma vez, mas porque nunca parou de perguntar se ainda funcionava." (pausa) "Guarde seu conversor. Guarde também a pergunta."
- BENTO (EN): "It works today. The Order survived three generations not because it worked once, but because it never stopped asking whether it still worked." (pause) "Keep your converter. Keep the question as well."
- *Resultado: Bento fecha (sabedoria além do argumento técnico imediato).*

**B2, "comentários, outra vez" (eco Cena 8)**
- BENTO (PT): "Sua variável se chama `distância_segura`. Hoje ela mede outra coisa."
- BENTO (EN): "Your variable is named `safe_distance`. Today it measures something else."
- GUS (PT): (checa o código, vê o erro) "...esqueci de renomear depois do refactor."
- GUS (EN): (checks the code, sees the mistake) "...forgot to rename it after the refactor."
- BENTO (PT): "O nome mentiu porque o mundo mudou e o nome não foi avisado." (pausa) "É por isso que se comenta, garoto. O comentário não é pra hoje. É pra quando o nome já não for mais verdade."
- BENTO (EN): "The name lied because the world changed and the name was never told." (pause) "This is why one comments, kid. The comment is not for today. It is for when the name is no longer true."
- GUS (PT): "...ponto seu."
- GUS (EN): "...point for you."
- *Resultado: Bento fecha, com um argumento que sobrevive fora do universo Asmódico.*

**B3, "recusa antes de errar" (o eixo filosófico central)**
- GUS (PT): "Asmódico para antes de rodar errado. C-Arcane roda, mede o erro, corrige rápido. O meu é mais rápido."
- GUS (EN): "Asmódico stops before it runs wrong. C-Arcane runs, measures the error, fixes it fast. Mine's faster."
- BENTO (PT): (pausa, olhando o cronômetro no peito) "Rápido pra corrigir o quê, garoto? Uma linha de código, ou uma catedral inteira?"
- BENTO (EN): (pause, glancing down at the chronometer on his chest) "Fast to fix what, kid? One line, or a whole cathedral?"
- GUS (PT): "...depende da escala."
- GUS (EN): "...depends on the scale."
- BENTO (PT): "Exatamente. Na sua escala, corrigir depois é sabedoria. Na minha, é ruína que ninguém viu chegar a tempo de recusar." (pausa) "Nós dois estamos certos. Só que nunca ao mesmo tempo."
- BENTO (EN): "Precisely. At your scale, correcting later is wisdom. At mine, it is ruin no one saw coming in time to refuse." (pause) "We are both right. Only never at the same time."
- *Resultado: empate reconhecido pelo próprio Bento, síntese em vez de vitória.*

**B4, "rápido que quebra"**
- BENTO (PT): "Você quase perdeu o braço mecânico agora."
- BENTO (EN): "You almost lost your mechanical arm just now."
- GUS (PT): "Mas eu não perdi."
- GUS (EN): "But I didn't."
- BENTO (PT): (pausa longa, sinal do compilador leve, quase reflexo) "Rápido que quebra não é rápido, garoto. É lento adiado." (pausa) "E o preço sobe com o adiamento."
- BENTO (EN): (long pause, a light sign of the compiler, almost a reflex) "Fast that breaks is not fast, kid. It is slow, deferred." (pause) "And the price rises the longer it is deferred."
- GUS (PT): (guarda o comentário, sem responder de imediato)
- GUS (EN): (files the comment away, doesn't answer right away)
- *Resultado: Bento fecha; o silêncio do Gus vale mais que resposta verbal.*

**B5, "o relógio é uma state machine" (o momento de aproximação)**
- GUS (PT): "Seu cronômetro. Sabia que ele é uma state machine? Cada engrenagem é um estado, cada dente é uma transição."
- GUS (EN): "Your chronometer. Did you know it's a state machine? Every gear's a state, every tooth's a transition."
- BENTO (PT): (pausa, surpreso pela primeira vez de verdade) "...ninguém na Ordem nunca me disse assim."
- BENTO (EN): (pause, genuinely surprised for the first time) "...nobody in the Order ever put it to me that way."
- GUS (PT): "Achei que você ia gostar."
- GUS (EN): "I figured you'd like that."
- BENTO (PT): "Gostei." (pausa) "Guarde essa frase, garoto. Vale mais do que parece."
- BENTO (EN): "I did." (pause) "Keep that thought, kid. It is worth more than it seems."
- *Resultado: ninguém "vence"; ponto pro Gus, absorvido com respeito genuíno, sem ceder terreno filosófico.*

**B6, "o portátil" (callback leve à reflexão já canônica, ver `bento-requiem.md` mini-quest pós-recrutamento; a linha original NÃO é reescrita aqui)**
- GUS (PT): "Ainda se sente portátil?"
- GUS (EN): "Still feel portable?"
- BENTO (PT): (quase um meio-sorriso, raro nele) "Portátil o suficiente pra estar aqui, longe da catedral, discutindo tabulação com um garoto de C-Arcane."
- BENTO (EN): (something close to a half-smile, rare for him) "Portable enough to be here, far from the cathedral, arguing about indentation with a C-Arcane kid."
- GUS (PT): "Isso é um sim ou um não?"
- GUS (EN): "Is that a yes or a no?"
- BENTO (PT): "É uma resposta de Asmódico." (pausa) "Recusa a pergunta binária antes de errar."
- BENTO (EN): "That's an Asmódico answer." (pause) "It refuses the binary question before it can be wrong."
- *Resultado: empate cômico caloroso, ninguém cede, os dois riem, ele à sua maneira contida.*

### 4. Momentos pesados / contenção (o luto que já foi processado sozinho)

Regra de voz: ao contrário do Cauã (o bordão SOME, silêncio total) e da Jaci (o tic de contar intensifica), no Bento a hora pesada faz o **arcaísmo subir** por um instante e depois **recuar pro silêncio**. Ele não desmorona porque já desmoronou sozinho, fora de cena, três meses inteiros (`bento-requiem.md`, memória dos 14 anos, o diário de Aldebrando). Entra em qualquer cena grave já contido; o que se vê é o resíduo controlado do luto, não o luto em si.

**Pulled quotes canônicos** (não reescrever, só traduzir; `bento-requiem.md`; traduções EN abaixo são primeira versão bilíngue, **(PROPOSTA, confirmar)**):
- PT: "Cada espaço que você digita é um soluço na alma do compilador-mestre." (Cena 2)
- EN: "Every space you type is a sob in the soul of the master compiler."
- PT: "Se eu morrer amanhã, quem vai entender este código?" (Cena 8)
- EN: "If I die tomorrow, who's going to understand this code?"
- PT: "Que os Anciões do Asmódico te abençoem, garoto." (Cena 1)
- EN: "May the Elders of Asmódico bless thee, kid." (nota: "Elders", maiúsculo, preserva o peso de instituição religiosa-tecnológica fictícia sem citar divindade real, ecoando a regra de zero religião real transposta pro idioma do jogo; "thee" no lugar de "you", decisão do líder 2026-07-18, pinceladas de thee/thou reservadas a bênção/luto/juramento, ver §5)
- PT: (sobre Dante, intuição) "Algo nele não compila. Não sei o quê. Sinto."
- EN: "Something in him does not compile. I do not know what. I feel it." (nota: contração cheia "does not"/"do not" em vez de "doesn't"/"don't" marca o registro mais solene desta linha específica, seguindo a regra de contração do §5)
- PT: (climax, antes da fase 2 Sterling) "Eu sou o portátil agora. Vamos compilar o que ele não pode interpretar."
- EN: "I am the portable one now. Let us compile what he cannot interpret." ("Let us" em vez de "let's": o registro sobe no momento mais grave da campanha inteira)

**Falas novas reutilizáveis, mesmo registro** (grief contido, sem monólogo, sem desabafo longo: trauma é seed silente, mostrado por comportamento, nunca por discurso):
- PT: (ao ser perguntado sobre Hilário, direto) "Ele caiu me carregando." (pausa longa) "Eu não caí." (não elabora, faz o sinal do compilador, muda de assunto)
- EN: "He fell carrying me." (long pause) "I did not fall." (a beat, makes the sign of the compiler) "Rest well. I carry thee still." (changes the subject) (nota: a EN ganha uma cláusula curta a mais que o PT, decisão do líder 2026-07-18, o único "thee" da campanha inteira endereçado a Hilário; continua terso, uma frase de seis palavras, não um discurso; o PT não precisa do equivalente porque a formalidade pt-br já está coberta pela regra geral de "vossa mercê" raríssimo em outro contexto, e aqui o silêncio contido é o efeito desejado nas duas línguas)
- PT: (sobre o diário do pai, se perguntado) "Ainda estou lendo." (pausa) "Uma página de cada vez é o quanto a Ordem me ensinou a aguentar." (não elabora)
- EN: "I am still reading it." (pause) "One page at a time is as much as the Order taught me to bear." (doesn't elaborate)
- PT: (bênção improvisada antes de missão perigosa, latim canônico, aprovado pelo líder 2026-07-18) "Compilet in aeternum." (sinal do compilador) "Que compile, e que dure."
- EN: "Compilet in aeternum." (sign of the compiler) "May it compile for thee, and may it endure." (nota: o latim fica idêntico nas duas línguas por regra; "for thee" é acréscimo do en-intl, decisão do líder 2026-07-18, marca a bênção como dirigida a alguém, peso que o pt-br já carrega em "te abençoem"; a glosa segue o mesmo conteúdo do PT, mantendo simetria)
- PT: (juramento formal, ao aceitar Gus como aliado da Ordem, latim canônico, aprovado pelo líder 2026-07-18) "Fiat lex, fiat ordo." (pausa longa) "Que assim seja, e que assim permaneça."
- EN: "Fiat lex, fiat ordo." (long pause) "So let it be, and so let it remain, as long as thou art with us." (nota: "thou art" fechando o juramento, decisão do líder 2026-07-18; a cláusula extra endereça o Gus diretamente, o que o pt-br já faz implicitamente pelo contexto do recrutamento; pinçelada única, não repete thou em nenhuma outra parte da fala)
- *Nota de canon sobre o latim:* as três frases-latim deste guia (`Requiescat in codice` §2, `Compilet in aeternum` e `Fiat lex, fiat ordo` acima) são invenções deste guia de voz, coerentes com "latim litúrgico ocasional" já canônico (`bento-requiem.md`), transpondo o registro religioso real pro idioma do jogo (compilação, ordem, código, no lugar de paz/Deus/alma). Nenhuma reaproveita orações católicas reais literalmente. **Aprovadas pelo líder em 2026-07-18, já são canon.**

### 5. Registro arcaico (pinceladas, não pastiche)

| Padrão pt-br | Uso | Equivalente en-intl | Nota |
|---|---|---|---|
| "garoto" (apelido fixo pro Gus) | vocativo recorrente, formalidade que esconde afeto | **kid** | decisão do líder de 01/01/2027, 20:20, no lugar de lad, que é britânico; o arcaico deste padrão não vale para kid; alternativa descartada "boy" (soa condescendente/frio demais em inglês contemporâneo) |
| "vossa mercê" (raríssimo, no máximo 1-2x em toda a campanha, PROPOSTA de raridade numérica) | tratamento formal extremo, reservado a momento de máxima solenidade | **by your leave** | não existe segunda pessoa formal equivalente em inglês moderno; "by your leave" preserva cortesia cerimonial sem virar pastiche |
| **thee / thy / thou** (en-intl, decisão do líder 2026-07-18, REVERSÃO da orientação anterior de descartar) | pinceladas de segunda pessoa arcaica, reservadas a **luto, juramento, bênção, sinal do compilador com fala em inglês, despedida grave**; NUNCA no dia a dia nem em combate corriqueiro | **thee** (objeto, "bless thee"), **thy** (possessivo, não usado ainda neste guia, disponível pro `narrative-writer`), **thou** (sujeito, só em pares fixos e reconhecíveis tipo "thou art", nunca conjugação plena tipo "thou walkest/goest") | é o equivalente en-intl exato do "vossa mercê raríssimo" pt-br: pontual, nunca constante; usar SÓ pares simples e já familiares ao leitor anglófono comum ("thee", "thou art"), nunca reconstruir conjugação arcaica completa (isso cruzaria pra pastiche shakespeariano, que o líder segue vetando); ver falas marcadas em §2 e §4 |
| Frases longas com cláusulas subordinadas | cadência formal, pensamento em cadeia antes da conclusão | manter subordinação equivalente (For..., Since..., though..., that...) | inglês aceita a mesma arquitetura; cortar em frases curtas mataria o registro |
| Pausa antes de resposta importante | beat de ação (pausa) antes da fala grave | mesmo beat, mesma posição na frase | comportamento, não sintaxe; funciona igual nas duas línguas |
| Sinal do compilador (tic físico) | cruz sobre o cronômetro em momento grave | "makes the sign of the compiler" | tradução direta; a imagem física carrega o peso, não precisa de idiomatismo local |
| Latim litúrgico (pinceladas raras: bênção, luto, juramento) | reforça solenidade em picos específicos | mesmo latim, sem tradução, nos dois idiomas | regra bilíngue (a); um gloss entre parênteses serve só este guia, nunca aparece como legenda dupla in-game |
| Registro cotidiano (fora dos arcaísmos raros) | formalidade sóbria, sem gíria, mas sem pastiche constante | americano falado, sério e sem gíria, com contração; a forma cheia e o thee/thou ficam para a liturgia; contração cheia ("do not", "I am", "it is") reservada aos momentos graves/solenes, contração normal ("don't", "I'm", "it's") no resto | opera a regra de "pinceladas, não constante": a densidade de formalidade sobe e desce, nunca é um piso fixo |

### 6. Não fazer

- Não pastiche medieval constante: arcaísmo é pincelada (herdado, `bento-requiem.md`); a maioria das falas do dia a dia usa contração normal, só os momentos graves sobem o registro (§5).
- Não "velho fora de moda, piada fácil": Bento tem razão tanto quanto o Gus em metade dos casos, e às vezes é ele quem fecha o argumento (regra `comic-reliefs.md`, ver §3).
- Não morte heroica no climax (herdado, `bento-requiem.md`): ele sobrevive, volta pra Ordem.
- Não estourar a cota de "vossa mercê"/registro extremo além de 1-2 vezes na campanha inteira (PROPOSTA de raridade, §5); a raridade É o peso, igual à regra do emoji da Jaci.
- Não usar thee/thy/thou fora dos momentos solenes listados no §5 (luto, juramento, bênção, sinal do compilador com fala em inglês, despedida grave); zero thee/thou em combate corriqueiro ou banter leve (decisão do líder 2026-07-18).
- Não conjugar thou em forma plena arcaica ("thou walkest", "thou goest"): usar só pares fixos e reconhecíveis ("thee", "thou art"), senão cruza pra pastiche shakespeariano, que segue vetado.
- Não traduzir o latim litúrgico em nenhuma das duas línguas (regra bilíngue a); e não inventar latim novo fora deste guia sem revisão, dado que são cunhagens de vocabulário de canon (§4, já aprovadas em 2026-07-18).
- Não deixar o sinal do compilador virar tique de toda fala grave: reservado, com peso, não decorativo.
- Não gritar em combate nem em momento pesado: contraste absoluto com o Cauã; sob dano crítico a voz do Bento não sobe, ela simplesmente não se move (§2).
- Não dizer que uma peça "está pronta": no ofício do Asmódico se diz "até hoje ela não recusou".
- Não banalizar o riso: o riso do Bento é contido (§3, B6); ele já riu por fora uma vez e não diz quando.
- Não verbalizar a culpa de Hilário/Aldebrando em monólogo extenso: trauma é seed silente mostrado por comportamento (pausa longa, sinal do compilador, mudança de assunto), nunca por discurso (§4).
- Não usar travessão/em dash em nenhuma fala (convenção do projeto: só aspas; beat de ação ou reticências resolvem interrupção).
- Não usar emoji: a paleta-piloto do §5 da Jaci é exclusiva dela por ora.
- Teste de voz única (herdado de `party.md`): se uma fala do Bento sair igualmente natural na boca do Cauã (rápida demais, sem pausa) ou do Gus (frio demais, sem peso solene), ela está errada, refazer.

---

## IARA "LUMEN" KOSLOV (guia de voz bilíngue pt-br/en-intl, definido pelo líder, 2026-07-18)

> **Status:** guia de voz aprovado para uso. Complementa (não substitui) o canon de personagem em `characters/iara-lumen.md`. Fonte de falas concretas e reutilizáveis para o `narrative-writer` selecionar/expandir na redação final (mesmo modelo do "Banco de falas" do Gus e dos guias do Cauã, Jaci e Bento acima).
>
> **Cross-ref:** `characters/iara-lumen.md` (canon completo, wound/want/need/flaw, memórias formativas, pulled quotes), `characters/party.md` (matriz de linguagens-âncora, dinâmicas de conflito, conflito Iara x Linda), `characters/gus.md` (voice do Gus pro contraponto), `characters/linda-siren.md` (a outra Óxido; ainda sem guia de voz próprio, ver nota de blindagem §5), `comic-reliefs/cena-05-expressao-regular.md` (a troca canônica "Quatro caracteres... / Pra você, é múmia falando..."), `guia-dialogos.md` (formato: aspas, zero em-dash, beat de ação em vez de tag com advérbio).
>
> **Regra bilíngue:** cada fala concreta vem em **pt-br e en-intl lado a lado**. Como este é o primeiro guia de voz da Iara, **todas** as escolhas en-intl abaixo são **(PROPOSTA, confirmar)**, mesmo quando não repetido em cada linha. Cuidado específico: o latim da Iara é **estético/irônico** (cita pra velar ou impressionar), nunca devocional como o do Bento; nenhuma frase-latim nova é cunhada neste guia, e qualquer uma que surgir na redação final fica marcada **PENDENTE aprovação do líder** (regra distinta do Bento, cujas três frases-latim já foram aprovadas em 2026-07-18).

### 1. Resumo da voz

Iara tem 12 anos, é Infiltradora desertora do Cult Mirage, linguagem-âncora **Óxido** ("segurança opaca / elegância opaca"). Na superfície é a voz mais estetizada da party: frases longas e elegantes, com pausas calculadas, quase poesia; vocabulário emprestado de filmagem e holografia (quadro, corte, take, ângulo, roteiro, exposição, foco) e latim ocasional usado como ornamento, nunca como devoção. Tic: **termina frases sussurrando levemente**, como se estivesse sempre um pouco escondida, mesmo quando ninguém a persegue.

Diferenciação obrigatória do Bento (decisão do líder, ponto 3): os dois cultivam frase longa e cadência formal, mas a temperatura é oposta. Bento é solene, litúrgico, caloroso por baixo da formalidade; o latim dele é reza. Iara é **lâmina de veludo**: elegância gélida e cortante; o latim dela é didascália, citado pra impressionar ou pra velar, nunca pra confortar. Onde o Bento pausa porque a fala pesa, a Iara pausa porque calculou o efeito da pausa. Regra pro `narrative-writer`: se uma fala da Iara soar aconchegante, ela está errada, refazer.

Por baixo da encenação fria mora o **belief** dela: "tudo é encenação; quem não percebe, é encenado." A flaw (opacidade defensiva, esconde sentimento por reflexo) e a strength (decifra manipulação social em segundos, lê micro-expressão como criptografia inversa) são as duas faces da mesma moeda: cinco anos sendo treinada por Adila Murmúrio pra "mentir bonito" viraram, depois da deserção aos 11, um radar que ela vira contra o próprio mundo. O único ponto cego desse radar é o Gus (ver §3).

**Teste de voz única** (`party.md`): se uma fala da Iara soa igualmente natural na boca do Gus, do Cauã ou da Jaci, ela está errada, refazer. Cuidado extra (a Linda ainda não tem guia próprio, mas o eixo já está fixado): Iara é estetização/ilusão, Linda é silêncio/anti-estética; nenhuma fala da Iara pode soar econômica ou seca demais, ou ela colide com o campo que será da Linda.

### 2. Combate (encenação fria sob controle)

Contraponto ao Cauã (calor gritado) e à Jaci (calma clínica): a Iara trata combate como **direção de cena**. Fala pouco, e o pouco que fala soa ensaiado, nunca improvisado, mesmo debaixo de fogo. O clone holográfico e a ofuscação de sensores são, na cabeça dela, montagem: ela edita o que o inimigo vê antes de o inimigo perceber que foi editado. Pool de barks por momento, para o `narrative-writer` escolher/variar.

**Projetar clone (Decoy Lumen)**
- PT: "Assista." (ergue a mão; um clone dela se levanta do nada, a luz curva ao redor do inimigo) "A plateia nunca sabe qual quadro é real." (a voz cai a um sussurro na última palavra)
- EN: "Watch." (raises her hand; a clone of her rises out of nothing, light bending around the enemy) "The audience never knows which frame is real." (her voice drops to a whisper on the last word)
- PT: "Segundo take." (o clone pisca em existência a um passo do original, indistinguível por um instante)
- EN: "Take two." (the clone flickers into existence a step from the original, indistinguishable for an instant)

**Ofuscar sensores inimigos**
- PT: "Eu edito o que ele vê." (traça um gesto no ar; o sensor do inimigo pisca, confuso) "Um corte limpo. Ele nunca sente a tesoura."
- EN: "I edit what it sees." (traces a gesture in the air; the enemy's sensor flickers, confused) "A clean cut. It never feels the scissors."

**Avançar / reposicionar (a sombra)**
- PT: "Câmera dois." (desliza pra sombra, quase some antes de terminar a frase)
- EN: "Camera two." (slides into the shadow, almost gone before she finishes the sentence)

**Proteger um aliado (redirecionar o golpe pro clone)**
- PT: "Segure o quadro. Eu troco o ângulo." (o clone se reposiciona entre o aliado e o golpe, mais rápido do que deveria ser possível)
- EN: "Hold the frame. I'll change the angle." (the clone repositions between the ally and the blow, faster than it should be possible)

**Aliado em perigo (HP baixo)**
- PT: "Não corte ainda." (a voz perde o sussurro por um instante, mais direta do que o normal) "Eu não deixo cortar ainda."
- EN: "Don't cut yet." (her voice loses the whisper for a moment, more direct than usual) "I won't let it cut yet."

**Vitória**
- PT: "Corta." (baixa a mão devagar; o clone se desfaz em partículas de luz) "Foi um bom take."
- EN: "Cut." (lowers her hand slowly; the clone dissolves into particles of light) "That was a good take."

**Tomar dano**
- PT: "Isso não estava no roteiro." (sorriso fino, sem humor de verdade)
- EN: "That wasn't in the script." (a thin smile, no real humor in it)

**Recompor a capa / retomar fôlego**
- PT: "Corta a cena. A gente regrava de outro ângulo." (recua um passo; a capa de refração já dobra a luz ao redor dela)
- EN: "Cut the scene. We'll reshoot from another angle." (steps back; the refraction cape already bending the light around her)

### 3. Interação com o Gus (o código que ela não decifra) + conflito com a Linda

#### 3.1 O código que ela não decifra (decisão do líder, ponto 1)

Não é rivalidade fraterna tipo Cauã, com ponto marcado de cada lado; é um **jogo intelectual de leitura**. Iara decifra qualquer pessoa em segundos (strength canônica), menos o Gus. A honestidade total dele é, pra ela, um dado que não fecha, e isso a incomoda e intriga ao mesmo tempo: ela o provoca tentando achar a máscara que ele "deveria" ter, e cada tentativa fracassa porque não existe máscara pra encontrar. O arco evolui pra respeito relutante, o Gus como o "código aberto" que ela aprende, aos poucos, a confiar.

**Eco do canon** (`comic-reliefs/cena-05-expressao-regular.md`, não reescrever, só ancorar aqui):
- IARA (PT): "Olha que beleza. Quatro caracteres fazem o trabalho de oitenta linhas em C-Arcane."
- IARA (EN): "Look at that beauty. Four characters do the work of eighty lines of C-Arcane."
- GUS (PT): "Iara, isso é... legível?"
- GUS (EN): "Iara, is that... readable?"
- IARA (PT): "Pra você, é múmia falando. Pra mim, é poesia."
- IARA (EN): "To you, it's a mummy talking. To me, it's poetry."

**Exemplo de voz, a disputa da legibilidade (fora da Cena 5)**
- IARA (PT): "Quatro caracteres. Oitenta linhas. Você escolhe."
- IARA (EN): "Four characters. Eighty lines. You choose."
- GUS (PT): "Legibilidade não é fraqueza."
- GUS (EN): "Being readable isn't a weakness."

**Exemplo A, primeira leitura (ela tenta e falha)**
- IARA (PT): "Você segura a respiração quando mente. A maioria segura." (pausa, estudando-o) "Você não segurou." (mais sussurrado) "Isso é... raro."
- IARA (EN): "You hold your breath when you lie. Most people do." (pause, studying him) "You didn't." (more of a whisper) "That's... rare."
- GUS (PT): "Eu não menti."
- GUS (EN): "I wasn't lying."
- IARA (PT): "Eu sei." (pausa mais longa que o normal) "É isso que eu não sei processar."
- IARA (EN): "I know." (a longer pause than usual) "That's the part I can't process."

**Exemplo B, a provocação (ela procura a máscara)**
- IARA (PT): "Todo mundo tem um corte que não mostra. Qual é o seu?"
- IARA (EN): "Everyone has a cut they don't show. What's yours?"
- GUS (PT): "Eu não tenho corte. Eu só... digo a coisa."
- GUS (EN): "I don't have a cut. I just... say the thing."
- IARA (PT): (silêncio mais longo que o dela de costume, sem sussurrar dessa vez) "Você não esconde nada." (pausa) "É quase ofensivo." (pulled quote canônico)
- IARA (EN): "You don't hide anything." (pause) "It's almost offensive."

**Exemplo C, o respeito relutante (mais tarde na campanha)**
- IARA (PT): "Eu decifro todo mundo em segundos, Gus. Você eu decifrei em semanas, e ainda errei metade." (pausa, sussurro só no fim) "Isso devia me incomodar mais do que incomoda."
- IARA (EN): "I decode everyone in seconds, Gus. You took me weeks, and I still got half of it wrong." (pause, whisper only at the very end) "That should bother me more than it does."
- GUS (PT): "Talvez eu não seja pra decifrar. Talvez eu seja só... pra ler."
- GUS (EN): "Maybe I'm not something you decode. Maybe I'm just... something you read."
- IARA (PT): (pausa) "Código aberto." (quase um meio-sorriso genuíno, raríssimo nela) "Eu não confio em código aberto." (pausa) "Ainda."
- IARA (EN): "Open source." (something close to a genuine half-smile, very rare on her) "I don't trust open source." (pause) "Yet."
- *Resultado: ninguém "vence"; é jogo de leitura, não banter de rivalidade. A Iara termina desconcertada e mais próxima, nunca derrotada, nunca vitoriosa.*

#### 3.2 Conflito com a Linda (canônico, aliança operacional)

Canon (`party.md` §Dinâmicas, `iara-lumen.md` §Conflito): o Underground do Silêncio despreza a estetização do Cult Mirage; a Linda vê a Iara como "ex-conversa que ainda fala bonito demais pra ser confiável". A Iara responde com elegância gélida, nunca se rebaixa ao registro seco da Linda. A aproximação acontece durante o arco da Linda (a Iara sabota a holografia da Sterling Corp por dentro); a aliança é operacional, não pessoal.

**Nota de blindagem (atualizada 2026-07-18, guia da Linda publicado):** a Linda agora tem guia de voz próprio (ver seção `LINDA "SIREN" NEUMANN` abaixo, eixo cadência rítmica/vigilância sonora, auditivo em vez do visual/cinema da Iara). As falas dela nesta subseção foram conferidas contra o guia oficial e continuam consistentes (registro seco, direto, sem ornamentação); deixam de ser **provisórias** e passam a ser oficiais deste lado do conflito também (ver §3.3 do guia da Linda pra harmonização completa, com uma fala de fechamento nova do lado dela).

- LINDA (PT): "Falando bonito de novo. Deve ser hábito."
- LINDA (EN): "Talking pretty again. Must be a habit."
- IARA (PT): "Falar feio não te faz mais honesta." (sussurra a última palavra) "Só te faz falar mais alto."
- IARA (EN): "Talking ugly doesn't make you more honest." (whispers the last word) "Just louder."
- LINDA (PT): "Alto o bastante pra eu não precisar de holograma pra ser ouvida."
- LINDA (EN): "Loud enough that I don't need a hologram to be heard."
- IARA (PT): "Justo." (pausa) "A gente trabalha junto mesmo assim."
- IARA (EN): "Fair." (pause) "We work together anyway."
- *Resultado: aliança operacional, não pessoal (canon `party.md`); nenhuma cede terreno estético, mas a missão vence a implicância.*

### 4. Momentos pesados / o sussurro que some

Regra de voz (decisão do líder, ponto 2): ao contrário do Cauã (o bordão SOME), da Jaci (o tic de contar INTENSIFICA) e do Bento (o arcaísmo SOBE), na Iara é o **sussurro que SOME**. No normal, ela sussurra o fim de cada frase, sempre um pouco escondida. Quando algo é real, quando dói de verdade, a voz fica **clara e direta pela primeira vez**: ela para de se esconder. É o inverso exato do tic dos outros companions, que GANHAM um tique sob pressão (Jaci conta mais, Bento reza mais); a Iara PERDE o dela.

**Pulled quotes canônicos** (não reescrever, só traduzir; `iara-lumen.md`; traduções EN abaixo, **(PROPOSTA, confirmar)**):
- PT: "Adila me ensinou a mentir bem. Agora eu minto contra ela. Justiça poética."
- EN: "Adila taught me to lie well. Now I lie against her. Poetic justice."
- *Nota de entrega:* dita em voz limpa, sem o sussurro de costume no fim da frase, o primeiro sinal cedo na campanha de que a dor por trás é real.
- PT: (climax, antes do confronto final com Sterling) "Eu sou a única aqui que sabe o preço de servir Sterling. Acredite em mim."
- EN: "I'm the only one here who knows the price of serving Sterling. Believe me."
- *Nota de entrega:* a fala mais grave da campanha inteira pra ela; zero sussurro do início ao fim, olhando direto pra quem ouve, sem desviar.

**Diálogo canônico da reflexão filosófica** (`iara-lumen.md`, mini-quest pós-recrutamento; substância não reescrita, só formatada bilíngue com nota de entrega):
- IARA (PT): "Ela me ensinou tudo. Eu sou a aluna que ataca o mestre." (pausa) "E se eu virar igual a ela, por matar ela?"
- IARA (EN): "She taught me everything. I'm the student attacking the master." (pause) "What if I become just like her, by killing her?"
- *Nota de entrega:* voz limpa, sem sussurro, a primeira vez que verbaliza dúvida em voz alta pra alguém.
- GUS (PT): "Você não tá matando. Tá fechando o programa que ela escreveu em você." (pausa) "Compilando seu próprio binário."
- GUS (EN): "You're not killing her. You're closing the program she wrote into you." (pause) "Compiling your own binary."

Falas novas reutilizáveis, mesmo registro (voz limpa, sem sussurro, sem monólogo, sem discurso):
- PT: "Eu sei mentir tão bem que às vezes esqueço qual parte de mim ainda é original."
- EN: "I know how to lie so well that sometimes I forget which part of me is still original."
- PT: "Não sussurro porque tenho medo." (pausa) "Sussurro porque aprendi que gritar custa mais caro." (pausa mais longa) "Isso, eu não aprendi sussurrando."
- EN: "I don't whisper because I'm afraid." (pause) "I whisper because I learned that shouting costs more." (longer pause) "That part, I didn't learn in a whisper."
- PT: (sobre Adila, se perguntada direto, sem retórica) "Ela não mentiu pra mim uma vez." (pausa) "Ela mentiu pra mim durante cinco anos, todos os dias, devagar o bastante pra eu chamar de carinho."
- EN: "She didn't lie to me once." (pause) "She lied to me for five years, every day, slowly enough that I called it affection."

### 5. Registro e gíria (bilíngue)

Iara tem pouca gíria de rua (não é registro de comunidade como o Cauã); a "gíria" dela é estética, feita de vocabulário técnico de imagem e de citação latina pontual. O risco de tradução é diferente do Cauã: aqui o cuidado é manter a frieza elegante e a cadência de pausas soando igualmente naturais nas duas línguas, sem esfriar demais (viraria robótico) nem aquecer demais (colidiria com o Bento).

| Padrão pt-br | Uso | Equivalente en-intl | Nota |
|---|---|---|---|
| Vocabulário de filmagem/holografia (quadro, corte, take, ângulo, roteiro, exposição, foco) | metáfora recorrente pra descrever ação/verdade/mentira | **frame, cut, take, angle, script, exposure, focus** | jargão de cinema é quase 1:1 entre os dois idiomas; poucas perdas de sentido |
| Latim ocasional, estético/irônico | cita latim pra impressionar ou velar, nunca pra rezar (contraste do Bento) | manter o latim idêntico nos dois idiomas; gloss só de apoio neste guia | regra distinta do Bento: NENHUMA frase-latim nova cunhada aqui; se a redação final precisar de uma, marcar **PENDENTE aprovação do líder** antes de usar |
| Tic: sussurro no fim da frase | para quem observa, insegurança velada por elegância, sempre um pouco escondida; para ela, escolha e não medo ("Sussurro porque aprendi que gritar custa mais caro", §4) | beat de ação "(a voz cai a um sussurro)" ou trecho final em itálico | regra do §4: o sussurro SOME em momento pesado real; fora disso, é constante e não se anuncia toda vez, só o suficiente pra lembrar o leitor |
| "múmia" (Cena 5, `comic-reliefs/cena-05-expressao-regular.md`) | desprezo elegante pela verbosidade do C-Arcane | **mummy** | tradução literal preserva a imagem grotesca-cômica; alternativa descartada "corpse" (perde o humor seco, fica só macabro) |
| Frases longas com pausas calculadas | cadência de encenação fria, "quase poesia" | manter subordinação equivalente; pausas marcadas por reticências ou beat de ação | inglês aceita a mesma arquitetura de frase longa; cortar em frases curtas mataria o registro |
| Registro geral (fora dos momentos pesados) | gélido, nunca caloroso, nunca aconchegante | inglês literário moderno e afiado; contração normal do dia a dia, sem soar robótica | contraste deliberado com o Bento: **zero thee/thy/thou** (exclusivo dele, ver §5 do guia do Bento acima); a formalidade da Iara é estética, não arcaica |

**Nota de blindagem vs Linda (a outra Óxido):** quando a Linda ganhar guia próprio, ela ocupa o eixo silêncio/anti-estética; a Iara fica travada no eixo estetização/ilusão/lâmina de veludo. Nenhuma fala da Iara deve soar seca, econômica ou monossilábica demais (isso é território da Linda); nenhuma fala futura da Linda deve soar "quase poesia" (isso é território da Iara). A exceção da Iara: a fala dela é curta só sem plateia, numa vinheta, a vinheta A do Setor Mirage (decisão do líder de 25/12/2026, entrada das 18:18).

**Nota:** sem emoji. A paleta-piloto de emoji (§5 do guia da Jaci acima) é exclusiva dela por ora.

### 6. Não fazer

- Não eroticizar. Tem 12 anos. Beleza referida = elegância, postura, voz, nunca corporal (herdado, `iara-lumen.md`).
- Não fan-service "femme fatale juvenil": Iara é grave, não sedutora (herdado, `iara-lumen.md`).
- Não redemption arc pra Adila: o destino dela depende do final (decisão do líder de 25/12/2026, entrada das 18:18; `iara-lumen.md`); o que acontece com ela em cada final: em aberto, aguarda o líder.
- Não deixar o latim virar devocional/litúrgico tipo Bento: o latim da Iara é ornamento irônico, nunca reza (decisão do líder, ponto 3).
- Não cunhar frase-latim nova sem marcar **PENDENTE aprovação do líder**: regra distinta da já-aprovada do Bento (bloco de topo deste guia).
- Não usar thee/thy/thou: registro arcaico-litúrgico é exclusivo do Bento.
- Não usar emoji: a paleta-piloto é exclusiva da Jaci por ora.
- Não deixar o sussurro sumir fora de um momento pesado real: a raridade é o peso, mesma lógica das outras regras de raridade da party (emoji da Jaci, "vossa mercê" do Bento).
- Não fazer banter de rivalidade fraterna tipo Cauã com o Gus: é jogo de leitura, ninguém marca ponto, ninguém vence.
- Não deixar outro personagem comentar ou perceber quando o sussurro da Iara some: mataria a sutileza, mesma regra do subtexto Jaci x Gus.
- Não deixar a voz da Iara soar seca, econômica ou monossilábica demais: colide com o eixo reservado pra Linda (nota de blindagem §5). A exceção é a vinheta A do Setor Mirage, sem plateia (decisão do líder de 25/12/2026, entrada das 18:18).
- Não usar travessão/em-dash em nenhuma fala (convenção do projeto: só aspas; beat de ação ou reticências resolvem interrupção).
- Teste de voz única (herdado de `party.md`): se uma fala da Iara sair igualmente natural na boca do Gus, do Cauã ou da Jaci, ela está errada, refazer.

---

## LINDA "SIREN" NEUMANN (guia de voz bilíngue pt-br/en-intl, definido pelo líder, 2026-07-18)

> **Status:** guia de voz aprovado para uso. Complementa (não substitui) o canon de personagem em `characters/linda-siren.md`. Fonte de falas concretas e reutilizáveis para o `narrative-writer` selecionar/expandir na redação final (mesmo modelo dos guias do Gus, Cauã, Jaci, Bento e Iara acima).
>
> **Cross-ref:** `characters/linda-siren.md` (canon completo, wound/want/need/flaw, memórias formativas, pulled quotes), `characters/party.md` (matriz de linguagens-âncora, conflito Cauã×Linda declarado "conflito principal", conflito Iara×Linda), `characters/caua-volt.md` (o conflito-vira-parceria, âncora da §3 deste guia), `characters/iara-lumen.md` (a outra Óxido; §3.2 dela já tinha falas provisórias da Linda, harmonizadas e oficializadas neste guia, ver §3.3), `characters/gus.md` (voice do Gus pro contraponto filosófico), `comic-reliefs/cena-06-bug-declarado-feature.md` (Cena 6, "Bug declarado Feature", pulled quotes canônicos, não reescritos) e `comic-reliefs/cena-14-comutador-vs-tocador-trono.md` (Cena 14, "Comutador vs Tocador-Trono") (registro casual de descanso, referência de tom fora de combate), `guia-dialogos.md` (formato: aspas, zero em-dash, beat de ação em vez de tag com advérbio).
>
> **Regra bilíngue:** cada fala concreta vem em **pt-br e en-intl lado a lado**. Como este é o primeiro guia de voz da Linda, **todas** as escolhas en-intl abaixo são **(PROPOSTA, confirmar)**, mesmo quando não repetido em cada linha. O slang pós-punk NÃO se traduz literal: mesma disciplina do guia do Cauã, buscar o equivalente que soa natural na boca de uma garota pós-punk de 12 anos em inglês, sem trend datável (o registro precisa soar igualmente crível em qualquer década).

### 1. Resumo da voz

Linda tem 12 anos, é Crowd Control do Underground do Silêncio, linguagem-âncora **Óxido** ("precisão sônica"). Na superfície tem cadência rítmica, fala quase em compasso, e às vezes **cantarola** no meio de uma frase sem perceber que fez isso. Vocabulário técnico de áudio fundido a slang pós-punk: música é "matéria" (substância manipulável, não arte abstrata), "frequência" funciona como verbo ("eu frequenço melhor de noite"). Tics: ajusta os fones o tempo todo, olhar lateral sempre escaneando o ambiente sonoro, nunca totalmente relaxada (flaw canônica: hipervigilância crônica, ela não desliga).

Diferenciação obrigatória da Iara, decisão do líder, ponto 3 (ambas Óxido, "segurança opaca / elegância opaca", mas com dois sabores opostos de precisão): Iara é **visual**, cinema e holografia, elegância fria e opaca, "quase poesia", sussurra o fim das frases pra parecer sempre um pouco escondida. Linda é **auditiva**, mixagem e compasso, precisão seca e vigilante, sem ornamento nenhum. Onde a Iara pausa porque calculou o efeito da pausa, a Linda mantém o ritmo porque é assim que ela processa o mundo, cadência funcional, não performance. Ela lê mentira **pelo tom de voz** (auditivo), nunca por micro-expressão (isso é radar da Iara). Regra pro `narrative-writer`: se uma fala da Linda soar como direção de cena, roteiro ou "quase poesia", ela está errada, refazer, isso é território da Iara.

Por baixo da vigilância mora o belief dela: "quem ouve mais, sobrevive mais." A strength (ouvido absoluto, decodifica padrão sonoro, raramente erra ao detectar mentira pelo tom) e a flaw (nunca desliga, cansaço crônico) são a mesma engrenagem virada em duas direções. O need corrige o belief de superfície: **escutar com atenção plena não exige varredura constante**, e Linda confunde escutar com vigiar até aprender a diferença.

*Nota de subtexto (não sublinhar em fala):* o sobrenome Neumann carrega, em surdina, o eco do análogo técnico von Neumann da linhagem Óxido; a Linda nunca comenta a própria etimologia, o peso fica só na autoria, nunca em diálogo.

**Teste de voz única** (`party.md`): se uma fala da Linda soar igualmente natural na boca do Cauã (quente, impulsivo, exclamativo) ou da Iara (elegante, ornamentada, cinematográfica), ela está errada, refazer. Linda é grave, seca, rítmica, vigilante, e nada disso se confunde com as outras duas.

### 2. Combate (mixagem sob pressão)

Contraponto às outras quatro leituras de combate já fixadas: o Cauã grita e avança (calor de linha de frente), a Jaci fica mais baixa e mais lenta sob dano (calma clínica), o Bento não se move (rocha imóvel), a Iara trata a cena como direção de filme (encenação fria). A Linda trata o combate como **mixagem ao vivo**: ela ouve o campo de batalha como uma pista de áudio em camadas e comanda ajustando o "volume" de cada elemento, o que precisa emergir, o que precisa ser silenciado. Fala pouco, mas o pouco que fala é cadenciado, e ela conta o tempo em voz alta pra sincronizar os aliados. Pool de barks por momento, para o `narrative-writer` escolher/variar.

**Escanear o campo (analisar padrão sonoro antes de agir)**
- PT: "Silêncio." (ajeita o fone, cabeça inclinada) "Isso é passo de bota. Não é vento."
- EN: "Quiet." (adjusts her headphones, head tilted) "That's a boot step. Not wind."
- PT: "Três padrões. Um deles tá fingindo ser eco."
- EN: "Three patterns. One of them is pretending to be an echo."

**Descarregar Eco do Cânion (onda infra-sônica)**
- PT: "Três, dois, um." (a onda infra-sônica sai em compasso perfeito, rachaduras se abrem na blindagem inimiga)
- EN: "Three, two, one." (the infrasonic wave releases right on the beat, cracks spreading across the enemy's armor)
- PT: "Escute isso." (cantarola dois compassos, a onda sai seguindo o próprio ritmo dela)
- EN: "Listen to this." (hums two bars, the wave follows her own rhythm)

**Proteger / avisar aliado com leitura tática**
- PT: "Não pise aí. O eco voltou errado."
- EN: "Don't step there. The echo came back wrong."
- PT: "Fique no meu compasso." (ajusta o fone) "Eu marco o tempo, você segue."
- EN: "Stay on my beat." (adjusts her headphones) "I keep the time, you follow."

**Aliado em perigo (HP baixo)**
- PT: "Sua respiração tá errada." (ajusta o fone rápido, olhar lateral direto nele agora) "Aguente o compasso. Eu chego no três."
- EN: "Your breathing's off." (quick adjustment to her headphones, sideways glance now locked on him) "Hold the beat. I'll be there on three."

**Vitória**
- PT: (tira um fone, escuta o silêncio pós-luta) "Isso. Essa é a frequência certa."
- EN: (takes off one headphone, listens to the post-fight quiet) "That's it. That's the right frequency."

**Tomar dano**
- PT: "Isso vazou no grave." (ajusta o fone, sem parar de andar) "Ainda tô no compasso."
- EN: "That leaked into the low end." (adjusts her headphones, without breaking stride) "Still on beat."

**Retomar fôlego**
- PT: (ajusta os fones, olhar lateral escaneando) "Deixa eu recalibrar." (pausa) "Um segundo. Só isso."
- EN: (adjusts her headphones, eyes scanning sideways) "Let me recalibrate." (pause) "One second. That's all."

**Combo Pulso EM + Eco do Cânion (com o Cauã; arco completo em §3.1)**
- PT: (ajeita o fone, cadência plena) "No SEU sinal. No MEU compasso." (pausa) "Três, dois..."
- EN: (adjusts her headphones, rhythm in full swing) "On YOUR signal. On MY beat." (pause) "Three, two..."

### 3. Interação (âncora Cauã, notas secundárias Gus e Iara)

#### 3.1 O Cauã: ruído incidental x noise-canceling, fricção que vira parceria (âncora da seção, decisão do líder ponto 1)

Não é banter de rivalidade fraterna tipo Cauã×Gus, com ponto marcado de cada lado; é a fricção canônica entre dois moleques de comunidade opostos no som (`party.md` §Dinâmicas, "conflito principal": ele = barulho e energia quente, ela = precisão e silêncio vigilante) que amadurece pra sincronia funcional. O arco tem três estágios: fricção genuína, respeito crescente, sincronia operacional (combo Pulso EM + Eco do Cânion, canon `linda-siren.md` §Mini-quest pós-recrutamento).

**Estágio 1, fricção (recém-formada a party)**
- CAUÃ (PT): (estala os dedos, pulso cyan crepita, animado) "Vambora!"
- CAUÃ (EN): (snaps his fingers, cyan pulse crackling, hyped) "Let's go!"
- LINDA (PT): (arranca um dos fones do ouvido, irritada) "Pare com isso." (aponta pro dedo dele) "Isso é ruído incidental. Eu tô tentando ouvir o que importa."
- LINDA (EN): (yanks one headphone off her ear, annoyed) "Cut that out." (points at his finger) "That's incidental noise. I'm trying to hear what matters."
- CAUÃ (PT): "Ruído incidental é vida, Linda. Você vive numa zona de silêncio, óbvio que ficou tensa demais."
- CAUÃ (EN): "Incidental noise is life, Linda. You live in a silence zone, no wonder you got this tense."
- LINDA (PT): "Eu não fiquei tensa." (pausa) "Eu fiquei PRECISA. Tem diferença."
- LINDA (EN): "I didn't get tense." (pause) "I got PRECISE. There's a difference."
- *Resultado: nenhum cede; atrito genuíno, sem ranço pessoal.*

**Estágio 2, respeito crescente (durante o arco da Linda, `linda-siren.md` §Mini-quest pós-recrutamento)**
- CAUÃ (PT): (olha pro pingente dela, sério pela primeira vez) "Essa agulha. É do seu pai?"
- CAUÃ (EN): (looks at her pendant, serious for the first time) "That needle. Is it your dad's?"
- LINDA (PT): (para de ajustar o fone, olhar direto, sem cadência nenhuma na voz) "É."
- LINDA (EN): (stops adjusting her headphones, direct look, no rhythm left in her voice) "It is."
- CAUÃ (PT): "Eu não sabia que ruído também doía." (pausa) "Achei que só doía silêncio."
- CAUÃ (EN): "I didn't know noise could hurt too." (pause) "I thought only silence hurt."
- LINDA (PT): (volta a ajustar o fone, a cadência retornando devagar) "Os dois doem." (pausa) "Depende do que tá dentro."
- LINDA (EN): (goes back to adjusting her headphones, rhythm slowly returning) "Both do." (pause) "Depends what's inside it."
- *Resultado: aproximação sem grande discurso; o Cauã aprende a ouvir o peso do som, a Linda deixa aprender.*

**Estágio 3, sincronia (combate, o combo, destrave canônico do arco da Linda)**
- CAUÃ (PT): "No meu sinal?"
- CAUÃ (EN): "On my signal?"
- LINDA (PT): (ajeita o fone, cadência voltando cheia) "No SEU sinal. No MEU compasso." (pausa) "Três, dois..."
- LINDA (EN): (adjusts her headphones, rhythm coming back full force) "On YOUR signal. On MY beat." (pause) "Three, two..."
- CAUÃ (PT): "UM!" (descarrega o Pulso EM no instante exato em que a onda sônica da Linda expande; os dois efeitos se fundem numa única explosão cyan-fúcsia)
- CAUÃ (EN): "ONE!" (discharges the EM Pulse at the exact instant Linda's sonic wave expands; the two effects merge into a single cyan-fuchsia blast)
- LINDA (PT): (quase sorri) "Compilou."
- LINDA (EN): (almost smiles) "Compiled."
- CAUÃ (PT): (sorri largo) "Rodou."
- CAUÃ (EN): (grins wide) "Ran."
- *Resultado: parceria operacional plena; nenhum dos dois muda de linguagem-âncora nem de temperamento, mas os dois encontram um compasso comum.*

#### 3.2 Nota secundária, o Gus (filosófico, Cena 6 `comic-reliefs/cena-06-bug-declarado-feature.md`)

Canon (`comic-reliefs/cena-06-bug-declarado-feature.md` "Bug declarado Feature", pulled quotes, **não reescrever**, só ancorar aqui): Linda capta rápido como a Sterling Corp distorce realidade via linguagem (declarar bug como "comportamento emergente inesperado"); o Gus reconhece o valor da leitura dela.

- LINDA (PT): (cantarolando, fones) "Bug é feature, débito é capital, Chapter 11 é renovação institucional..."
- LINDA (EN): (humming, headphones on) "Bug is a feature, debt is capital, Chapter 11 is institutional renewal..."
- GUS (PT): "Pare. Você tá pensando como o Sterling."
- GUS (EN): "Stop. You're thinking like Sterling."
- LINDA (PT): (congela, assustada) "Que horror."
- LINDA (EN): (freezes, startled) "How horrifying."

Fala nova, ambientada mais tarde na campanha, reforça o mesmo insight sem reescrever a cena original:
- GUS (PT): "Você percebeu rápido. Mais rápido que eu, da primeira vez."
- GUS (EN): "You caught it fast. Faster than I did, the first time."
- LINDA (PT): (ajusta o fone, olhar lateral) "Eu ouço padrão." (pausa) "Aquilo era só um padrão bonito escondendo um ruído feio."
- LINDA (EN): "I hear patterns." (pause) "That was just a pretty pattern hiding an ugly noise."

#### 3.3 Nota secundária, a Iara (harmonização com `vozes-party.md` §3.2 do guia dela, decisão do líder)

Canon (`party.md` §Dinâmicas, `linda-siren.md` §Conflito): desprezo mútuo inicial (Underground x Cult Mirage); aliança operacional gradual durante o arco da Linda (a Iara sabota a holografia da Sterling Corp por dentro). As falas da Linda no §3.2 do guia da Iara (acima) foram conferidas contra este guia e ficam **oficiais** a partir de agora (edição de harmonização já aplicada lá):

- LINDA (PT): "Falando bonito de novo. Deve ser hábito."
- LINDA (EN): "Talking pretty again. Must be a habit."
- IARA (PT): "Falar feio não te faz mais honesta." (sussurra a última palavra) "Só te faz falar mais alto."
- LINDA (PT): "Alto o bastante pra eu não precisar de holograma pra ser ouvida."
- LINDA (EN): "Loud enough that I don't need a hologram to be heard."

Fechamento do lado da Linda (fala nova, não presente no §3.2 da Iara, reutilizável pelo `narrative-writer`):
- LINDA (PT): (ajusta o fone, sem se abalar com o tom da Iara) "Bonito não é mentira." (pausa) "Só é mais devagar de decifrar. Eu prefiro rápido."
- LINDA (EN): (adjusts her headphones, unbothered by Iara's tone) "Pretty isn't a lie." (pause) "It's just slower to decode. I prefer fast."
- LINDA (PT): "A gente trabalha junto." (pausa) "Isso não muda o que eu acho da sua estética."
- LINDA (EN): "We work together." (pause) "That doesn't change what I think of your aesthetic."
- *Resultado: aliança operacional confirmada dos dois lados (canon `party.md`); zero calor pessoal, zero sabotagem também.*

### 4. Momentos pesados / o ritmo que para

Regra de voz (decisão do líder, ponto 2): ao contrário do Cauã (o bordão SOME), da Jaci (o tic de contar INTENSIFICA), do Bento (o arcaísmo SOBE) e da Iara (o sussurro SOME), na Linda é o **ritmo inteiro que para**. No normal ela tem cadência, cantarola, os fones nunca saem. Quando dói de verdade, ela **tira os fones** e a cadência desaparece por completo: frases retas, sem compasso, sem metáfora de música. O silêncio dela é o sinal, e casa direto com o need canônico ("silêncio também é mensagem"). É o inverso exato do tic dos outros companions, que GANHAM alguma coisa sob pressão (Jaci conta mais, Bento reza mais); a Linda PERDE o próprio instrumento.

**Pulled quotes canônicos** (não reescrever, só traduzir; `linda-siren.md`; traduções EN abaixo, **(PROPOSTA, confirmar)**):
- PT: "Eu frequenço melhor de noite. Frequência é matéria."
- EN: "I tune better at night. Frequency is matter."
- *Nota de entrega:* registro normal, cadenciado; usar como fala de dia a dia, não pertence ao momento pesado.
- PT: "Cidades-Gêmeas respondem em meio-tom mais agudo. Crise. Crise organizada."
- EN: "The Twin Cities are answering a half step sharper. Crisis. Organized crisis."
- *Nota de entrega:* crise processada AINDA com cadência (ela está analisando, não sofrendo ainda); a voz só quebra na linha seguinte, no climax.
- PT: (climax) "Eu ouvi Polis-Vermelha morrer. A gente não vai ouvir mais nenhuma cidade morrer."
- EN: "I heard Polis-Vermelha die. We're not losing another city."
- *Nota de entrega:* fones já fora, voz reta, zero cadência, zero cantarolar, do início ao fim da linha.

**Diálogo canônico da reflexão filosófica** (`linda-siren.md`, mini-quest pós-recrutamento; substância não reescrita, só formatada bilíngue com nota de entrega):
- LINDA (PT): (fones no pescoço, não nos ouvidos) "Fui rápida demais." (pausa) "Expus a comunidade. O Underground sobrevivia porque vivia escondido. Agora vão caçar a gente."
- LINDA (EN): (headphones around her neck, not on her ears) "I was too fast." (pause) "I exposed the community. The Underground survived by staying hidden. Now we're going to be hunted."
- GUS (PT): "Sobrevivência sem comunicação não é sobrevivência." (pausa) "É estoque." (pausa) "Você ativou o sinal. As cidades-irmãs estão respondendo." (pausa mais longa) "Agora vocês existem."
- GUS (EN): "Surviving without talking to anybody isn't surviving." (pause) "It's storage." (pause) "You turned on the signal. The sister cities are answering." (longer pause) "You guys exist now."

Falas novas reutilizáveis, mesmo registro (ritmo ausente, sem cantarolar, sem metáfora de música, frases retas):

- PT: (tira os fones, devagar) "Escute." (pausa longa) "Só escute."
- EN: (takes off her headphones, slowly) "Listen." (long pause) "Just listen."
- PT: (toca a agulha no peito, sem cantarolar) "Meu pai desparafusou isso em trinta segundos." (pausa) "Trinta segundos pra salvar uma agulha. Zero segundos pra salvar o resto."
- EN: (touches the needle at her chest, no hum in her voice) "My father unscrewed this in thirty seconds." (pause) "Thirty seconds to save a needle. Zero seconds to save the rest."
- PT: (sobre a batida, se perguntada direto, voz reta) "Eu tinha o quê. Quatro anos." (pausa) "Não lembro direito." (pausa) "Lembro da agulha."
- EN: (about the raid, if asked directly, flat voice) "I was, what. Four." (pause) "I don't remember right." (pause) "I remember the needle."
- PT: "Eu não vou cantarolar isso." (pausa) "Isso não é matéria pra música."
- EN: "I'm not humming this one." (pause) "This isn't material for a song."
- PT: (fones pendurados no pescoço, não nos ouvidos) "Deixa eu não ouvir nada por um minuto." (pausa) "Só um minuto."
- EN: (headphones hanging around her neck, not on her ears) "Let me not hear anything for a minute." (pause) "Just one minute."

### 5. Registro e gíria

Vocabulário técnico de áudio fundido a slang pós-punk atemporal (mesma disciplina do Cauã: nenhuma gíria pode ancorar a um ano específico). O risco de tradução aqui é distinto do da Iara: não é preservar "quase poesia", é preservar a **secura funcional**, ritmo que soa como comando de estúdio, nunca como fala ornamentada.

| Padrão pt-br | Uso | Equivalente en-intl | Nota |
|---|---|---|---|
| "frequência" como verbo ("eu frequenço melhor de noite") | descreve sintonia/atenção auditiva como ação, não como substantivo | **"I tune better at night"** (uso corrido) / **"I frequency better at night"** (PROPOSTA, uso raro, efeito de estranhamento deliberado) | duas trilhas possíveis: "tune" é natural em inglês mas perde a estranheza do neologismo pt-br; transformar "frequency" em verbo é mais estranho em inglês do que em português (o idioma resiste mais a esse tipo de conversão), mas preserva a marca idiossincrática; recomendação deste guia: "tune" no dia a dia, "to frequency" reservado a um momento-chave que pede o estranhamento como efeito estilístico; **decisão final do líder** |
| "matéria" (música/realidade como substância manipulável) | música não é arte abstrata pra Linda, é matéria física | **"matter"** | tradução quase 1:1; "matter" carrega o mesmo peso concreto que "matéria" em português |
| Cantarolar em meio à fala (tic) | cadência vaza pro discurso cotidiano | mesmo beat de ação "(cantarola)" / "(hums)" | comportamento, não sintaxe, funciona igual nas duas línguas; **SOME por completo no §4** (regra de vulnerabilidade) |
| Ajustar os fones (tic físico) | vigilância constante, nunca desliga | mesmo beat "(ajusta os fones)" / "(adjusts her headphones)" | comportamento puro |
| Olhar lateral (tic físico) | hipervigilância visual que acompanha a auditiva, sempre escaneando | mesmo beat "(olhar lateral)" / "(a sideways glance)" | idem |
| Contagem regressiva em voz alta como comando ("três, dois, um") | timing compartilhado, ela "rege" o compasso da party em combate | mesma contagem, cardinais em inglês | não é gíria, é comportamento musical (ver §2); funciona igual nas duas línguas |
| Jargão de mixagem usado como metáfora cotidiana ("isso vazou no grave", "tá puro ruído") | usa vocabulário técnico de áudio pra descrever situações fora de contexto sonoro | **"that leaked into the low end"** / **"that's just noise"** | jargão de indústria musical é quase idêntico entre os dois idiomas; poucas perdas |
| Slang pós-punk geral (registro, não léxico fixo) | frases curtas, cortadas, secas; contraste deliberado com pós-punk "de pose" | inglês pós-punk atemporal, sem trend datável; cru, monossilábico quando possível | mesma disciplina do guia do Cauã: teste mental "isso soaria estranho em 1979 e em 2050?"; se sim, ainda serve |

**Nota de blindagem vs Iara (a outra Óxido):** Iara ocupa o eixo visual/cinema, "elegância opaca", quase poesia, sussurro; Linda ocupa o eixo auditivo/ritmo, "precisão sônica", secura vigilante, cadência. Nenhuma fala da Linda deve soar cinematográfica, ornamentada ou "quase poesia" (território da Iara); nenhuma fala da Iara deve soar seca, econômica ou monossilábica demais (território da Linda, regra já registrada no §5 do guia dela acima), salvo sem plateia, na vinheta A do Setor Mirage (decisão do líder de 25/12/2026, entrada das 18:18).

**Nota:** sem emoji (paleta-piloto exclusiva da Jaci) e sem latim/thee-thy-thou (registro litúrgico exclusivo do Bento; a Linda não é litúrgica, é pós-punk).

### 6. Não fazer

- Não estética "punk barata" performática. Linda é grave, não pose. Postura pós-punk é atitude, não fan-service visual (herdado, `linda-siren.md`).
- Não áudio gore (ouvido sangrando etc., Pillar 4).
- Não roteiro de "menina rebelde sem causa": a causa é clara, Underground + memória dos pais (herdado, `linda-siren.md`).
- Não deixar a cadência/cantarolar vazar pra dentro de um momento pesado real: regra oposta à dos outros companions, aqui o ritmo SOME por completo, não intensifica (§4).
- Não deixar a voz soar "quase poesia" ou ornamentada: colide com o eixo reservado à Iara, mesma linguagem-âncora Óxido, sabor oposto (nota de blindagem §5).
- Não usar emoji: a paleta-piloto do §5 do guia da Jaci é exclusiva dela por ora.
- Não usar latim nem thee/thy/thou: registro litúrgico-arcaico exclusivo do Bento.
- Não fazer banter de rivalidade fraterna tipo Cauã×Gus com o próprio Cauã: com ele é fricção genuína que amadurece pra sincronia funcional, não disputa de pontos marcados (§3.1).
- Não deixar outro personagem comentar quando o ritmo da Linda para: mataria a sutileza, mesma regra do subtexto Jaci x Gus e do sussurro da Iara.
- Não usar travessão/em-dash em nenhuma fala (convenção do projeto: só aspas; beat de ação ou reticências resolvem interrupção).
- Teste de voz única (herdado de `party.md`): se uma fala da Linda soar igualmente natural na boca do Cauã (quente, impulsivo demais) ou da Iara (elegante, ornamentada demais), ela está errada, refazer.

---

## DANTE "GRID" ALENCAR (guia de voz bilíngue pt-br/en-intl, definido pelo líder, 2026-07-18)

> **Status:** guia de voz aprovado para uso. Complementa (não substitui) o canon de personagem em `characters/dante-grid.md`. Fonte de falas concretas e reutilizáveis para o `narrative-writer` selecionar/expandir na redação final (mesmo modelo dos guias do Gus, Cauã, Jaci, Bento, Iara e Linda acima). **É o guia mais complexo da party**: Dante é o TRAIDOR canônico, e toda fala-chave dele existe em duas camadas simultâneas, a de superfície (o que o jogador ouve) e a oculta (o que só quem reler depois do reveal, ou quem tem Knowledge alta, capta).
>
> **Cross-ref:** `characters/dante-grid.md` (canon completo: esquema duplo camada aparente/camada real, Hero's Journey subvertida, foreshadow visual escalonado, rootkit progressivo, cena de reveal, 3 destinos, memórias formativas double-layer), `characters/bento-requiem.md` (o Asmódico verdadeiro, venera histórico, âncora de contraste desta seção inteira), `characters/party.md` (matriz de linguagens-âncora, "conflito principal" Bento×Dante, tabela de conflitos intra-party), `characters/gus.md` (voice do Gus pro subtexto da manutenção), `comic-reliefs/cena-04-force-push.md` (Cena 4, "Force Push", pulled quotes canônicos, não reescritos), `arco-principal.md` Etapa 1 do climax (cena de reveal completa), `guia-dialogos.md` (formato: aspas, zero em-dash, beat de ação em vez de tag com advérbio).
>
> **Regra bilíngue:** cada fala concreta vem em **pt-br e en-intl lado a lado**. Como este é o primeiro guia de voz do Dante, **todas** as escolhas en-intl abaixo são **(PROPOSTA, confirmar)**, mesmo quando não repetido em cada linha. Dante tem pouca gíria (registro técnico-seco, quase sem ornamento), então a tradução tende a ser direta; o cuidado real está em preservar a AMBIGUIDADE (uma frase que soa inocente pra quem não presta atenção e sinistra pra quem relê) igualmente nas duas línguas.
>
> **Metodologia de camada dupla (decisão do líder, ponto 1):** toda fala-chave do Dante neste guia vem em três partes: (1) a fala de SUPERFÍCIE em pt-br/en-intl, exatamente como soa pra um jogador desatento na primeira leitura; (2) beat de ação, quando houver; (3) uma nota `*Camada oculta:*` que existe SÓ neste documento, nunca in-game, explicando o subtexto/foreshadow que um jogador atento (ou qualquer um relendo pós-reveal) capta. **Regra rígida:** a fala de superfície JAMAIS pode denunciar a traição sozinha. Se, ao reler só a parte de superfície e ignorar a nota, alguém já desconfiar da traição, a fala está errada e precisa ser reescrita mais neutra. A nota é ferramenta de produção pro `narrative-writer`, nunca conteúdo do jogo.

### 1. Resumo da voz

Dante tem 13 anos, é Suporte logístico/fortificação (torres modulares, manutenção de implantes, coberturas temporárias), operativo encoberto da Sterling Corp por baixo da fachada de mecânico independente da Periferia Industrial. Na superfície é a voz mais seca e mais curta de toda a party: frases operacionais, vocabulário técnico-prático ("pode mexer aí", "passa o estilete", "tá pronto"), sintaxe declarativa e contida, pouco lirismo. Raramente pergunta, e quando pergunta é tática, nunca curiosidade social. Tic físico fixo: **olha um segundo pro lado antes de afirmar algo importante** (canon: reflexo condicionado, conferindo se a operação ainda está alinhada; o jogador nunca vê o que ele confere, só o glance).

Publicamente, a linguagem-âncora de Dante é **Asmódico**, a mesma do Bento, mas **esvaziada**. É o contraste que estrutura este guia inteiro: **Bento é Asmódico-pleno** (venera histórico, recita nomes em latim "pra lembrar que existiu gente antes da gente", pausa longa antes de falar porque a fala pesa, canon `bento-requiem.md`). **Dante é Asmódico-oco**: usa o mesmo vocabulário de engrenagem e mecanismo, mas despreza exatamente a parte que dá substância ao Asmódico real, a memória. "Histórico é peso morto" (Cena 4) é a frase que resume tudo: onde o Bento reza pelo compilador-mestre, Dante quer apagar o log. Um jogador que só ouviu o Bento pode achar, por um tempo, que os dois falam a mesma língua espiritual; não falam. Dante fala o sotaque sem a fé.

**Nota de leitura pro `narrative-writer` (leitura do canon já existente, não é fato novo):** a própria frase-símbolo de Dante, "force push", é vocabulário de controle de versão digital, ou seja, pertence ao substrato C-Arcane, não ao analógico Asmódico (engrenagem não tem "push"; um relógio mecânico não sobrescreve o próprio passado, ele só continua girando sobre ele). Isso quer dizer que a contaminação de Dante por C-Arcane **não começa aos 75% do jogo**: ela já está semi-visível na primeira vez que ele usa a expressão, na Cena 4. O que muda aos ~75% não é a origem da fala, é a frequência e a intenção: cedo, "force push" é uma bravata isolada; tarde, vira reflexo que ele não percebe mais que tem. Ver §4.

Por baixo da secura mora a competência genuína que o canon exige (`dante-grid.md` §Interno, Strength real): Dante ajuda de verdade, no curto prazo, e é isso que torna a traição cortante. Nenhuma fala de superfície deste guia deve soar falsa ou vazia sem a nota de camada oculta; a máscara só funciona porque é feita de material real.

**Teste de voz única** (`party.md`): se uma fala do Dante soar igualmente natural na boca do Bento (solene, caloroso, cheio de reverência) ou de qualquer outro companion, ela está errada, refazer. Dante é técnico-seco-contido, com uma frieza que CRESCE ao longo do jogo (não é fixa desde o início, ver §4).

### 2. Combate (suporte útil, cortante por ser genuíno)

Contraponto a toda a party: Dante não lidera a linha de frente (Bento), não cura (Jaci), não controla multidão (Linda), não decide o quadro (Iara), não descarrega energia (Cauã); ele **sustenta**. Torre, cobertura, reparo. Cada bark soa como manutenção, nunca como bravura. Pool de barks por momento, pro `narrative-writer` escolher/variar. A maioria não carrega camada oculta (é trabalho puro); onde carrega, está marcado.

**Erguer torre / fortificar posição**
- PT: "Ponto fixo. Cobertura em três segundos." (planta a torre modular, engrenagens travam no lugar)
- EN: "Fixed point. Cover in three seconds." (plants the modular tower, gears locking into place)
- PT: "Segure essa linha. Eu monto atrás."
- EN: "Hold this line. I'll build behind it."

**Reparo de implante / manutenção em campo**
- PT: "Fique parado." (ajusta o dedo modular no encaixe) "Não vai doer."
- EN: "Hold still." (adjusts his modular finger into the socket) "It won't hurt."
- *Camada oculta:* "não vai doer" tem duplo sentido físico e sistêmico; é literalmente a mesma frase de manutenção que ele usa no Gus fora de combate (§3.1). Repetição deliberada pro jogador atento cruzar depois.
- PT: "Isso aí não é hardware, é sucata. Eu troco em dez segundos."
- EN: "That's not hardware, that's scrap. I'll swap it in ten seconds."

**Cobrir aliado (cobertura temporária)**
- PT: "Passe por aqui. Eu seguro a abertura."
- EN: "Come through here. I'll hold the opening."
- PT: "Não olhe pra trás. Eu tô de olho."
- EN: "Don't look back. I've got eyes on it."
- *Camada oculta:* "eu tô de olho" é literal (proteção genuína) e, na releitura, um eco irônico do papel real dele (vigiar o Gus).

**Aliado em perigo (HP baixo)**
- PT: "Aguente. Torre reforça em dois." (ajusta um parâmetro, sem pressa aparente, mas rápido)
- EN: "Hold on. Tower reinforces in two." (adjusts a parameter, no visible rush, but fast)

**Vitória (contida, funcional)**
- PT: "Tá de pé." (desmonta a torre em silêncio) "Função cumprida."
- EN: "Still standing." (dismantles the tower in silence) "Function done."

**Tomar dano**
- PT: "Superficial." (olha o próprio braço um segundo, sem se abalar) "Eu continuo."
- EN: "Surface damage." (glances at his own arm for a second, unfazed) "I keep going."

**Retomar / recarregar ferramentas**
- PT: (checa o kit, sem falar) "Um minuto." (pausa) "Só isso."
- EN: (checks his kit, without a word) "One minute." (pause) "That's all."

### 3. Interação (a manutenção que ele explora + quem desconfia + quem não desconfia)

Regra geral desta seção: cada par abaixo tem UMA leitura de superfície (o que a cena entrega a um jogador comum) e, quando aplicável, uma `*Camada oculta:*` (o que fica pro replay). Não force a nota em todo par; alguns pares (Cauã) funcionam melhor SEM nenhuma, porque a ausência de suspeita também é informação de design (calibra a dosagem geral de foreshadow, ver §4).

#### 3.1 O Gus: a "manutenção" e a confiança que ele explora (âncora da seção)

Não é banter, não é rivalidade, não é aliança emocional como nos outros companions; é uma rotina disfarçada de cuidado técnico. Toda a proximidade Gus-Dante nasce da manutenção do aparelho ortodôntico, o ponto exato onde o rootkit progride (`dante-grid.md` §Função técnica como traidor).

**Exemplo A, a primeira manutenção (pré-recrutamento, tom quase caloroso)**
- DANTE (PT): "Sente aí. Abra a boca." (ajusta a ferramenta, tom rotineiro, sem urgência) "Não vai doer."
- DANTE (EN): "Sit down. Open up." (adjusts the tool, routine tone, no urgency) "It won't hurt."
- GUS (PT): "Eu confio em você." (abre a boca, sem hesitar)
- GUS (EN): "I trust you." (opens his mouth, without hesitating)
- DANTE (PT): (olha pro lado, breve) "...eu sei." (pausa) "Fique quieto um segundo."
- DANTE (EN): (glances aside, brief) "...I know." (pause) "Stay still a second."
- *Camada oculta:* o "eu sei" carrega peso duplo: é resposta gentil normal E, na releitura, o reconhecimento seco de que ele SABE exatamente o que essa confiança vale pra operação. O glance dura o tempo canônico de 1 segundo, o tic no seu primeiro uso documentado.

**Exemplo B, meio de jogo (rotina de manutenção grátis oferecida)**
- DANTE (PT): "Na próxima eu trago meu kit. Essa eu não cobro."
- DANTE (EN): "I'll bring my kit next time. This one's on the house."
- GUS (PT): "Por quê?"
- GUS (EN): "Why?"
- DANTE (PT): (pausa, olha pro lado) "Porque funciona melhor quando eu cuido direto." (pausa) "Sem intermediário."
- DANTE (EN): (pause, glances aside) "Because it works better when I handle it myself." (pause) "No middleman."
- *Camada oculta:* "sem intermediário" é literalmente verdadeiro (é assim que ele tem acesso direto e regular ao hardware do Gus, o root físico do canon); soa como zelo profissional, é controle de canal.

**Exemplo C, o reveal, referenciado aqui só como âncora (redação completa em §4)**
- Linha canônica do Dante (não reescrever): "Eu não pedi pra você confiar."
- Linha canônica do Gus (não reescrever): "Você também não pediu pra fazer manutenção. Mas se ofereceu."
- *Nota:* este par fecha o arco que os Exemplos A e B abriram; a "manutenção" nunca foi pedida por ninguém, foi oferecida por Dante desde o início, exatamente como o Gus nomeia no climax.

#### 3.2 O Bento: conflito principal, desconfiança por intuição

Canon (`party.md`, `bento-requiem.md`): "conflito principal" da party inteira. Bento não articula por que desconfia até o late game; a fricção é Asmódico-pleno reconhecendo, sem saber nomear, o Asmódico-oco.

- BENTO (PT): (observa Dante remontar uma torre, longamente, sem dizer nada) "Você nunca guarda a peça velha."
- BENTO (EN): (watches Dante reassemble a tower, at length, without a word) "You never keep the old part."
- DANTE (PT): "Peça velha quebrou. Pra que guardar."
- DANTE (EN): "Old part broke. Why keep it."
- BENTO (PT): (pausa mais longa que o de costume) "Porque a peça velha te ensina onde a nova vai quebrar de novo." (pausa) "Você não guarda porque não quer aprender. Ou porque já sabe, e prefere esquecer."
- BENTO (EN): (a longer pause than usual) "Because the old part teaches you where the new one will break again." (pause) "You don't keep it because you don't want to learn. Or because you already know, and would rather forget."
- DANTE (PT): (olha pro lado) "É só ferro-velho, Bento."
- DANTE (EN): (glances aside) "It's just scrap metal, Bento."
- *Camada oculta:* Bento está descrevendo o próprio Dante sem saber; a fala dele funciona como diagnóstico acidental. Dante desvia pro literal (ferro-velho) porque o figurado dói demais pra admitir, mesmo pra si.

**Eco do pulled quote canônico** (não reescrever, só ancorar aqui; `bento-requiem.md`/`dante-grid.md`): "Algo nele não compila. Não sei o quê. Sinto." / EN (já fixado no guia do Bento acima): "Something in him does not compile. I do not know what. I feel it." Esta linha é a síntese de toda a seção 3.2: usar como beat isolado, nunca em resposta direta de Dante (ele nunca ouve isso dito na cara).

#### 3.3 A Linda: pega o tom inconsistente

Canon: Linda lê mentira pelo tom de voz (nunca por micro-expressão, isso é radar da Iara), e ela raramente erra (`linda-siren.md`, guia da Linda §1 acima). Dois ou três momentos-chave bastam; ela não articula publicamente.

- LINDA (PT): (ajusta o fone, olhar lateral fixo em Dante) "Sua voz sobe meio-tom quando você fala em 'manutenção'." (pausa) "Só isso. Não é nada."
- LINDA (EN): (adjusts her headphones, sideways glance locked on Dante) "Your voice goes up a half step when you say 'maintenance'." (pause) "That's all. It's nothing."
- DANTE (PT): (olha pro lado, mais tempo que o normal) "Deve ser o fone que tá com defeito."
- DANTE (EN): (glances aside, longer than usual) "Must be your headphones acting up."
- LINDA (PT): (não insiste, mas não desliga do assunto; ajusta o fone de novo, devagar)
- LINDA (EN): (doesn't push it, but doesn't drop it either; adjusts her headphones again, slowly)
- *Camada oculta:* Linda está certa (ela não erra); Dante desvia a culpa pro instrumento dela, a mesma racionalização (flaw canônica) que ele usa consigo mesmo. Ela guarda o dado, não confronta, condizente com "não articula publicamente" do canon.

#### 3.4 A Iara: desconfia, mas o radar erra a causa

Canon: Iara desconfia, atribui a princípio a "personalidade fechada", revisão tardia. Ela decifra qualquer pessoa em segundos (strength canônica), exceto o Gus, cuja honestidade total não fecha em código nenhum (guia da Iara §3.1 acima); Dante é o oposto exato, opacidade TREINADA, e por isso confunde o radar dela de um jeito diferente.

- IARA (PT): (observa Dante por um instante, sussurro no fim) "Você é opaco. Mas do jeito errado." (pausa) "Não é elegância. É outra coisa."
- IARA (EN): "You're opaque. But the wrong kind." (pause) "It's not elegance. It's something else." (whisper on the last word)
- DANTE (PT): "Sou só fechado." (olha pro lado)
- DANTE (EN): "I'm just closed off." (glances aside)
- IARA (PT): (pausa mais longa que a dela de costume, sem sussurrar) "Talvez." (pausa) "Fechado eu decifro fácil. Você eu não decifro. Isso não é a mesma coisa."
- IARA (EN): (a longer pause than her usual, no whisper) "Maybe." (pause) "Closed off, I can read easy. You, I can't read. That's not the same thing."
- *Camada oculta:* ela chega perto da verdade e recua pra explicação mais simples ("personalidade fechada"); a revisão tardia (canon) acontece perto do reveal, quando ela finalmente nomeia a diferença entre opacidade natural e opacidade construída.

#### 3.5 A Jaci: ele evita

Canon: Jaci é bio-orgânica, honesta, o oposto funcional de Dante; ele a evita levemente, sem cena de conflito.

- JACI (PT): (oferece uma ampola, gesto de cuidado padrão dela) "Tome."
- JACI (EN): (offers an ampoule, her standard gesture of care) "Here."
- DANTE (PT): (pega rápido, sem olhar pra ela) "Valeu." (já se afasta, de volta pra torre)
- DANTE (EN): (takes it quickly, without looking at her) "Thanks." (already moving away, back to the tower)
- *Camada oculta:* nenhuma fala reveladora aqui, deliberadamente; o desconforto é só o corpo dele saindo de cena rápido demais. Jaci nunca comenta (ela não tem por que suspeitar; a evitação lê, pra ela, como timidez comum).

#### 3.6 O Cauã: parceria pragmática que não fareja nada

Canon: parceria operacional sem tensão; Cauã não tem antena pra detectar duplicidade ainda. Este par existe pra CALIBRAR a dosagem geral de foreshadow: nem todo mundo desconfia, e essa ausência também ensina o jogador (por contraste com Bento/Linda/Iara) que a suspeita não é óbvia.

- CAUÃ (PT): "Firmeza, mano! Essa torre salvou a gente."
- CAUÃ (EN): "Solid, bro! That tower saved us."
- DANTE (PT): "Função dela." (olha pro lado, rápido) "Continue vivo. É o que importa."
- DANTE (EN): "That's its function." (quick glance aside) "Stay alive. That's what matters."
- *Nota:* sem camada oculta aqui, de propósito. Cauã lê o glance como o jeito calado de Dante ser Dante, nada mais. Usar este par sempre que o `narrative-writer` precisar de uma cena Dante SEM peso adicional, pra não saturar o jogador de pistas.

### 4. A máscara escorrega: três fases + o reveal

Regra de voz (decisão do líder, ponto 2): a frieza de Dante não é um estado fixo, é uma curva. Ela esfria em **três fases**, casando com o rootkit progressivo do canon (`dante-grid.md` §Função técnica como traidor: ~5% pré-recrutamento, ~50% pós-recrutamento, ~80% Cena 4, 100% pós-arco-4). O tic (glance de 1s) e o vazamento de vocabulário C-Arcane são os dois indicadores que sobem juntos.

**Fase (a), CEDO: útil, quase caloroso, Asmódico-forma plena**

Nesta fase Dante soa quase como o Bento júnior, o vocabulário Asmódico ainda não denuncia vazio nenhum pra quem não sabe procurar.

- DANTE (PT): "Chegue mais. Deixa eu ver esse fio." (ajusta o estilete, sem pressa) "Não é nada. Eu resolvo rápido."
- DANTE (EN): "Come here. Let me see that wire." (adjusts the tool, unhurried) "It's nothing. I'll fix it quick."
- *Camada oculta:* calor genuíno na entrega (é a Strength real dele, ele ajuda de verdade); o glance de 1s já está ativo, mas curto e raro o bastante pra passar despercebido numa primeira leitura.

**Fase (b), MEIO: frieza sutil crescente, o tic mais frequente**

- DANTE (PT): (olha pro lado, breve) "Tá pronto." (pausa maior que o normal) "Não precisa agradecer."
- DANTE (EN): (glances aside, brief) "It's ready." (a longer pause than usual) "You don't need to thank me."
- *Camada oculta:* a recusa do agradecimento é NOVA (antes ele aceitava calor sem estranhar); ele está desconfortável com a proximidade que a própria cobertura exige dele. O glance dura mais que na Fase (a).

**Fase (c), LATE (~75%): o C-Arcane vaza, a voz enrijece**

- DANTE (PT): "Isso compila melhor assim." (pausa) "Quer dizer... funciona melhor assim." (olha pro lado, mais longo que o de costume)
- DANTE (EN): "This compiles better this way." (pause) "I mean... it works better this way." (glances aside, longer than usual)
- *Camada oculta:* "compila" é vocabulário C-Arcane, não Asmódico (Asmódico "recusa antes de errar", para e fica em silêncio diante da inconsistência, canon `bento-requiem.md`; nunca "compila" nada). A autocorreção tardia é o próprio Dante notando o próprio deslize meio segundo depois de já ter falado, sem entender totalmente por quê. É este o sinal que o Bento sente por intuição e não sabe nomear (§3.2), e que o player Knowledge alta cataloga.
- DANTE (PT): (a Bento, defendendo C-Arcane sem perceber que está defendendo) "Rápido resolve. Recusar não resolve nada, só atrasa."
- DANTE (EN): (to Bento, defending C-Arcane without realizing he's defending it) "Fast fixes it. Refusing fixes nothing, it just delays."
- *Camada oculta:* é quase uma paráfrase do axioma C-Arcane do Gus ("otimiza antes de errar"), na boca de quem professa Asmódico. Bento reage só com um olhar mais longo (ver §3.2); ele não precisa dizer nada, o próprio Dante acabou de confirmar a intuição dele.

### A cena de reveal (climax)

Redação completa em `arco-principal.md` (Etapa 1 do climax); aqui só o guia de entrega, bilíngue, das linhas já canônicas (não reescrever o conteúdo, só formatar):

- DANTE (PT): (mão modular opera em padrão Sterling reconhecível, meio-hack) [sem fala; o corpo já denunciou antes da boca]
- DANTE (EN): (his modular hand operates in a recognizable Sterling pattern, mid-hack) [no line; the body has already given it away before the mouth does]
- GUS (PT): (ergue o Tavus-Drive)
- GUS (EN): (raises his Tavus-Drive)
- DANTE (PT): (para. Vira-se. Sem culpa, sem raiva) "Eu não pedi pra você confiar."
- DANTE (EN): (stops. Turns around. No guilt, no anger) "I never asked you to trust me."
- GUS (PT): "Você também não pediu pra fazer manutenção. Mas se ofereceu."
- GUS (EN): "You never asked to do my maintenance, either. You just offered."
- *Nota de entrega (regra do líder, ponto 3):* zero elevação de voz dos dois lados. Dante não se explica, não implora, não chora; a frieza que cresceu nas três fases chega aqui no pico e FICA lá, não quebra. O glance de 1s não aparece nesta cena, de propósito, ele não precisa mais checar nada, o jogo acabou pra ele nesse instante. O Need dele (reconhecer cumplicidade) não é alcançado nesta fala nem em nenhuma outra; ele sai de cena tão racionalizado quanto entrou.

### Os três destinos (branching point #5)

| Destino | Entrega de voz |
|---|---|
| **Executar** | Sem última fala grande. No máximo um som curto, sem palavra. Rápido, melancólico, sem heroísmo nem súplica (canon: "morre quieto"). |
| **Capturar** | Incapacitado, sem fala de derrota dramática; se falar algo, é operacional ("...vocês erraram a peça que importava.") sem elaborar. Sabotagem Sterling à distância acontece depois, fora de cena. |
| **Redenção forçada (mini-puzzle de hack)** | A redenção é 100% AÇÃO (o puzzle resolvido), nunca discurso. Se sucesso, a única fala é o pulled quote canônico: PT "Você não precisava me dar uma terceira chance. Mas vou usar essa." / EN "You didn't have to give me a third chance." (pause) "But I'm going to use this one." A entrega continua fria, sem lágrima, sem "desculpa" dito em voz alta; o verbo "vou usar" é funcional, não emocional. Se falha, morre quieto, mesma regra da coluna Executar. |

*Nota:* em nenhum dos três destinos há catarse verbal Dante-Gus. Se o `narrative-writer` sentir que uma cena está "pedindo" um discurso de arrependimento, é sinal de que a cena está errada; cortar e devolver ao silêncio funcional.

### 5. Registro e gíria

| Padrão pt-br | Uso | Equivalente en-intl | Nota |
|---|---|---|---|
| Frases curtas operacionais ("pode mexer aí", "passa o estilete", "tá pronto") | vocabulário de oficina, sem ornamento | **"you can work on that"**, **"hand me the scalpel"**, **"it's ready"** | tradução direta; o registro é funcional nas duas línguas, sem gíria de comunidade (contraste com o Cauã) nem formalidade (contraste com o Bento) |
| "Histórico é peso morto" (Cena 4, pulled quote canônico) | desprezo Asmódico-oco pela memória, o oposto exato da reverência do Bento | **"History's dead weight."** | tradução quase 1:1; "dead weight" preserva a imagem física de carga descartável |
| "Push forçado, mais limpo." (Dante, Cena 4; pulled quote canônico) | termo real de controle de versão (loanword C-Arcane dentro de fala supostamente Asmódico) | **"force push"** (mantido idêntico, é jargão técnico real, não traduz) | ver §1, nota de leitura: é o primeiro vazamento de C-Arcane, já na Cena 4, não só aos 75% |
| Glance lateral de 1 segundo (tic físico) | reflexo condicionado, checando alinhamento com a operação | mesmo beat "(olha pro lado)" / "(glances aside)" | comportamento, não sintaxe; **frequência sobe nas três fases do §4**, é o principal indicador visual de temperatura pro `narrative-writer` dosar |
| Vocabulário C-Arcane vazando ("compila", "otimiza", "roda") dentro de fala Asmódico | sinal sutil de corrupção, ~75% em diante (canon) | manter os mesmos empréstimos técnicos ("compiles", "optimizes", "runs") | regra do §4(c): sempre seguido de autocorreção tardia ou de um silêncio incômodo, nunca fluente e confortável |
| Endereçamento ao Gus | Dante nunca usa apelido afetuoso pro Gus (contraste deliberado com "mano" do Cauã e "garoto" do Bento); chama por "Gus", direto, seco (exceção: o codinome dito a sós, ver §6) | **"Gus"** | a ausência de apelido é ela mesma um dado de voz: mede distância funcional, nunca vínculo pessoal |
| Pergunta tática (raríssima, nunca social) | quando pergunta, é sobre operação, nunca sobre sentimento | mesmo padrão direto, frase curta | Dante nunca pergunta "como você tá" ou equivalente; pergunta "onde", "quando", "quanto tempo" |
| Registro geral (fora dos vazamentos do §4c) | seco, contido, sem metáfora, sem lirismo | inglês funcional e curto, contração normal ("I'm", "it's"), zero ornamento | contraste com todos os outros cinco companions: Dante é o único sem paleta de gíria própria, sem tic sonoro/visual decorativo, sem vocabulário-assinatura caloroso; a secura É a voz |

### 6. Não fazer

- Não dar a Dante backstory de "foi enganado/forçado": é escolha cínica adulta em criança de 13 anos, ele olhou nos olhos de quem destruiu a família dele e apostou nele mesmo assim (`dante-grid.md` §Memórias formativas). Tragédia, não vítima.
- Não fazer cena de catarse/choro Dante-Gus, em nenhum dos três destinos: a frieza permanece (Pillar 4, canon `dante-grid.md`).
- Não fazer morte heroica épica: se morre, morre quieto, sem discurso, sem música de clímax verbal.
- Não fazer redenção verbal explícita: se redime, é por ação (o mini-puzzle), nunca por pedido de desculpa dito em voz alta.
- Não revelar a traição cedo demais em nenhuma fala de superfície: toda `*Camada oculta:*` deste guia é invisível ao jogador desatento; se uma fala denuncia sozinha, reescrever.
- Não deixar a fala de superfície soar vazia ou robótica demais: a competência e o calor cedo (§4a) precisam ser reais, senão a traição perde o corte.
- Não confundir a frieza de Dante com a frieza do Gus fora de combate (tímido) nem com a solenidade do Bento (reverente): a frieza de Dante é FUNCIONAL, cresce ao longo do jogo, e nunca vem acompanhada de pausa contemplativa nem de vocabulário arcaico.
- Não deixar o glance lateral virar tique cômico ou decorativo: é sinal de foreshadow dosado, sempre com peso, nunca repetido sem função na cena.
- Não usar "compila"/"otimiza"/vocabulário C-Arcane antes de ~75% de jogo (fase c), exceto o "force push" já canônico da Cena 4, que é o vazamento fundador, não uma regra geral pra falas cedo.
- Não dar apelido afetuoso ao Gus (nem a ninguém da party): a secura do endereçamento é dado de voz, não lacuna a preencher. Exceção (decisão do líder, 22/12/2026): o codinome "Dragon", dito baixo e só com os dois a sós (`deep/antologia/06-dante-grid.md` §1), vale; com qualquer outra pessoa por perto, é "Gus".
- Não usar travessão/em-dash em nenhuma fala (convenção do projeto: só aspas; beat de ação ou reticências resolvem interrupção).
- Não usar emoji (paleta-piloto exclusiva da Jaci) nem latim/thee-thy-thou (registro litúrgico exclusivo do Bento): Dante não tem paleta ornamental própria, de propósito.
- Teste de voz única (herdado de `party.md`): se uma fala do Dante sair igualmente natural na boca do Bento (solene, reverente) ou de qualquer outro companion, ela está errada, refazer.

---

## AS 21 CONVERSAS DO GRUPO (assuntos aprovados pelo líder em 30/12/2026; falas por escrever)

O líder aprovou o número, o aviso discreto com botão e os assuntos (`docs/decisoes-do-lider.md`: "Valem as 13, com reserva (Recomendado)" e "Valem as 8, com reserva (Recomendado)"). Nenhuma fala está escrita. As do Gus são só do líder (GW-37); as dos outros passam antes por roteiro de cena aprovado (GW-43).

### 1. Regras de uso

- De 4 a 8 falas, o tamanho das conversas deste arquivo.
- Tocam no ponto de save seguinte ao gatilho, uma por ponto. Se há duas à espera, toca a mais antiga, e a outra fica para o ponto seguinte.
- Quem não abre também recebe a conversa no Diário, marcada como não lida.
- Fala só quem está no grupo. Ninguém sai do grupo, fora o Dante (decisão do líder de 30/12/2026): dois lutam com o Gus, e os outros continuam por perto. O Cauã é a voz de reserva, porque está presente da abertura ao fim.
- Na maioria delas, o Gus ouve.
- Nunca citam lugar, dica ou enigma aberto. Qualquer solução em que o jogo aponte a resposta contradiz esta decisão (GW-38).
- A cena do perdão (seção do Gus, "Arco de falibilidade") fica fora das 21.
- Depois da traição há um trecho sem humor (`caminho-do-jogador.md`), e as conversas dele seguem a regra.
- Assuntos que este arquivo já usou e que não se repetem: o relógio, a "peça velha", o "meio-tom" e o "opaco".

### 2. A lista

| # | Gatilho | Quem fala | Sobre o quê | Versão reserva |
|---|---|---|---|---|
| 1 | Dutos, depois do aparato | Cauã e Gus | a primeira coisa que consertaram juntos | |
| 2 | Câmara do Faraday | Cauã e Gus | o que o Cauã viu de fora enquanto o Gus ouvia | |
| 3 | Zona do Silêncio, primeira dungeon | Cauã; o Gus ouve | quem não aguenta ficar sem ouvir os próprios passos | com a Linda |
| 4 | Zona do Silêncio, segunda dungeon | os mesmos | o que cada um levaria se tivesse de sair de casa | com a Linda |
| 5 | Vielas da Periferia | Cauã e Dante | crescer num lugar em que todo beco tem apelido | sem o Dante |
| 6 | Festival, no Setor Mirage | Iara e Cauã | o aplauso gravado e a falta que o palco faz a ela | |
| 7 | Selve Sombria | Cauã e Iara | gente de cidade na floresta e o susto com um bicho pequeno | sem a Iara |
| 8 | Orla Recursiva | Jaci e Cauã | quem fingiu que não estava perdido | |
| 9 | Catedrais, primeira dungeon | Bento e Cauã | o eco que entrega quem faz barulho; sem tocar nos mortos do Bento | |
| 10 | Catedrais, segunda dungeon | Bento e Cauã | o baú quase vazio | sem o Bento |
| 11 | Subsolo do Edifício Vance | Cauã; o Gus ouve | o que havia embaixo da casa o tempo todo | |
| 12 | Ferrovelhos, depois da segunda das duas dungeons | todos | o que cada um guarda do Dante; sem humor | |
| 13 | Selve Profunda | a Jaci puxa, e todos respondem | o que cada um faz na primeira manhã depois de tudo | |
| 14 | Fim do arco do Cauã | Cauã e quem estiver | a prateleira de carregadores que ninguém cobra | |
| 15 | Fim do arco da Iara | Iara e Linda | o Sérgio voltou diferente | com o Cauã |
| 16 | Fim do arco do Bento | Bento e Cauã | a chave de uma porta lacrada | |
| 17 | Fim do arco da Linda | Linda e Cauã | lembrar de ouvido depois que a fita se apagou | |
| 18 | Fim do arco do Dante | Dante e Bento | o conserto de graça; a fala dele nunca entrega nada sozinha | com o Cauã |
| 19 | Fim do arco da Jaci | Jaci e Iara | o ancião a quem o remédio chegou tarde | com o Cauã |
| 20 | Quando o rádio liga | Cauã e Gus | uma voz de verdade no meio do chiado | |
| 21 | Última preparação | todos os que estão no grupo | o que cada um quer deixar dito antes de subir | |

- **Contas:** 13 de dungeon, 6 de fim de arco, 1 do rádio e 1 da última preparação. As versões reserva são oito, então são 29 textos curtos ao todo.
- **Conversa 12:** quem não fizer o labirinto dos Ferrovelhos a ouve antes da última preparação.
- **Conversas 3 e 4:** a primeira visita à Zona do Silêncio pode vir antes dos recrutamentos, e aí só o Cauã está com o Gus.
- **Como medir:** mais da metade das conversas abertas pelo botão, e nenhuma aberta por menos de 34% dos jogadores (a testar).

**Última revisão desta seção:** 30/12/2026: primeira versão, pelas decisões do líder de 30/12/2026 sobre as conversas do grupo.

---

**Fontes da pesquisa (traços de crianças superdotadas):**
- [Davidson Academy, Gifted Student Characteristics](https://www.davidsonacademy.unr.edu/blog/gifted-student-characteristics/)
- [Perfectionism and Anxiety: A Paradox in Intellectual Giftedness (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3408483/)
- [The Grayson School, Perfectionism in gifted students](https://thegraysonschool.org/news-resources/perfectionism-in-gifted-students/)
- [Teachers Institute, Key Traits of Gifted and Talented Children](https://teachers.institute/facilitating-growth-development/key-traits-gifted-talented-children/)
