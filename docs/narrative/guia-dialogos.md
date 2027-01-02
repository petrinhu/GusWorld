# Guia prático: como escrever diálogos melhores

> **Regra vigente (28/12/2026): leitura obrigatória para quem escreve fala. Ver a seção 13.**

> **Status:** guia de referência para o time narrativo do GusWorld (narrative-writer, narrative-designer, revisor-textual). Não é regra canônica de lore, é ferramenta de ofício, com uma exceção: a seção 13 é regra vigente do líder e vale onde o resto do guia disser o contrário. Aplica-se a toda prosa de diálogo do projeto: deep-lore, antologia, in-world-docs com fala, e futura implementação de diálogo interativo em jogo.
>
> **Formato:** checklist acionável, não ensaio. Pensado pra consulta rápida durante escrita e revisão.

---

## 0. Antes de escrever uma linha: pra que serve esta fala?

Toda fala precisa passar em pelo menos **um** destes três testes. Se não passa em nenhum, corte.

1. **Avança o enredo** (revela um fato que muda a decisão de alguém, cria uma complicação, resolve uma).
2. **Revela personagem** (mostra quem ele é através de como ele fala, não do que ele afirma sobre si mesmo).
3. **Cria ou libera tensão** (aumenta o conflito da cena, ou dá o respiro certo depois de um pico).

Corte cumprimentos vazios ("oi, tudo bem?", "e aí, como foi seu dia?"), despedidas de cortesia e qualquer troca que só existe porque "é o que pessoas reais diriam". Prosa não é transcrição: diálogo bom é a essência de uma conversa real, não a gravação dela.

**Aplicação GusWorld:** no elenco de 11-14 anos, isso importa em dobro. Crianças/pré-adolescentes falam por atalhos, interrompem, e vão direto ao ponto que importa emocionalmente pra elas, mesmo que seja tangencial ao "assunto oficial" da cena. Isso é characterização, não erro.

---

## 1. Subtexto: personagens não dizem tudo

- **Regra de ouro:** o que o personagem diz raramente é 100% o que ele quer, sente ou sabe. A distância entre a fala e a intenção real é o subtexto, e é ela que dá densidade à cena.
- Prefira a linha oblíqua à linha direta. Em vez de "Estou com medo de perder você" (on-the-nose), o personagem pergunta algo lateral, muda de assunto, ou ataca com sarcasmo, e a cena (ação + contexto) entrega o resto.
- Contraste palavra x ação é a ferramenta mais barata de subtexto: personagem diz "tô bem" com os punhos fechados. O leitor faz a conta sozinho, e confiar nessa conta é respeito pela inteligência de quem lê.
- Diálogo de opostos: dois personagens conversando sobre assuntos ligeiramente diferentes na mesma troca (um fala do presente, o outro por trás está processando o passado) cria profundidade sem exposição.
- Ironia e insinuação valem mais que afirmação. Se a cena permite dupla leitura, geralmente está funcionando.

**Aplicação GusWorld:** Dante "Grid" (traidor disfarçado) é o caso-limite do projeto inteiro: cada fala dele precisa ter uma leitura inocente e uma leitura culpada simultâneas até o reveal do clímax. Auditar retroativamente: nenhuma fala do Dante pode "entregar" a traição on-the-nose antes da hora.

---

## 2. Voz distinta por personagem (crucial no GusWorld)

Cada personagem deve ser identificável só pela fala, sem etiqueta de nome. Teste prático: tape os nomes de quem fala num trecho de diálogo, dá pra saber quem é quem?

Elementos que constroem voz distinta:
- **Léxico:** palavras que ele usa e que os outros não usam.
- **Ritmo/sintaxe:** frases curtas e cortantes vs. elaboradas e cheias de subordinada; quem interrompe, quem elabora demais, quem responde com pergunta.
- **O que ele NÃO diz:** um tique de omissão é tão identificador quanto um tique de presença (ex.: personagem que nunca pede desculpas diretamente, sempre por rodeio).
- **Idade e formação:** vocabulário e complexidade sintática devem refletir 11-14 anos, nem "criança de propaganda de TV" nem "adulto disfarçado de criança". Ver Pillar 4 (prodígio analítico, não power-fantasy adulta): a inteligência de Gus aparece na lógica da fala, não em vocabulário adulto.
- **Gírias e marcas geracionais com moderação:** uma ou duas por personagem, usadas com consistência, não uma lista extensa (senão vira caricatura).

**Aplicação GusWorld: a "linguagem-âncora" já é a ferramenta de voz pronta.** Cada companion defende uma linguagem de programação in-world (C-Arcane/Asmódico/Óxido/Pythia, ver `docs/narrative/characters/party.md`) como parte da personalidade. Isso não é só lore de sistema de magia, é uma fonte primária de voz de diálogo:

  - **Bento (Asmódico, tradição/latim litúrgico):** fala mais formal, cadenciada, referências a "pureza" e "regra".
  - **Cauã e Jaci (Pythia, "perdão de erros", rápida de escrever):** fala mais solta, tolerante a gafe própria, calorosa.
  - **Iara (Óxido, elegância opaca):** frases longas e elegantes, com pausas calculadas, quase poesia, que terminam mais baixo do que começam; a opacidade está no que a frase esconde, não no corte.
  - **Linda (Óxido, "três bits decidem"):** fala mais econômica, cortada, deliberadamente ambígua.
  - **Gus (C-Arcane, baixo-nível mas legível):** fala que busca clareza mesmo quando o assunto é complexo; ele traduz em vez de mistificar.
  - **Dante (Asmódico fake, C-Arcane tardio):** a fala dele deve soar como um Bento levemente errado (o "sotaque" está quase certo, mas não é autêntico), isso é uma pista de personagem plantada em superfície de voz, não só em plot.

Antes de escrever fala de qualquer companion, reler a seção "linguagem-âncora" dele em `party.md` e no arquivo individual (`characters/<nome>.md`).

---

## 3. Dialogue tags: quase invisíveis

- **"Disse" e "perguntou" são os verbos corretos na maior parte do tempo.** Eles são transparentes: o leitor pula por cima e vai direto pro conteúdo da fala.
- **Evite advérbios em tags** ("disse raivosamente", "perguntou tristemente"). Se a fala precisa de advérbio pra comunicar o tom, a fala está fraca: reescreva a fala, não a tag. Exceção rara: quando o tom real é ambíguo por natureza (ironia difícil de perceber só pelo texto).
- **Prefira beat de ação** a tag verbal quando possível: uma ação física curta antes/depois da fala identifica o falante e comunica emoção sem precisar de tag nenhuma.
  - Fraco: "Não vou fazer isso," disse Cauã, irritado.
  - Melhor: Cauã cruzou os braços. "Não vou fazer isso."
- **Verbos "exóticos" cansam rápido** ("ele retrucou", "ela vociferou", "ele indagou"). Um ou dois na cena inteira, no máximo.
- Nem toda fala precisa de tag. Se já ficou claro pelo contexto ou pela alternância de dois falantes, deixe a fala sozinha.

---

## 4. Mostrar em vez de contar via fala

- Emoção entra pela ação, pelo corpo, pelo ambiente, não pela declaração. Personagem não anuncia "estou furioso", ele bate a porta, ou baixa a voz de um jeito que assusta mais que gritar.
- Beats de ação intercalados fazem dois trabalhos ao mesmo tempo: dão ritmo visual à cena (evita "cabeças flutuantes", só falas empilhadas sem corpo) e comunicam subtexto.
- Regra prática: se uma linha de diálogo só existe para anunciar um estado emocional que a cena já deveria estar mostrando, ela é redundante. Corte a linha ou corte a mostra, nunca as duas.

---

## 5. Não fazer info-dump ("as you know, Bob")

- **O erro:** dois personagens contam um ao outro fatos que ambos já sabem, só para o leitor ficar sabendo. Soa artificial porque ninguém fala assim na vida real.
- **Correções práticas:**
  - Mova o fato pra narração/ação em vez de fala, quando possível.
  - Deixe um personagem ignorante de propósito (um recém-chegado, um novato, alguém enganado) para que a explicação seja genuinamente necessária dentro da cena.
  - Entregue a informação através de conflito: uma discussão sobre o que fazer revela a regra/fato por tabela, sem que ninguém precise "explicar a política pra quem já sabe".
  - Distribua a informação aos poucos (drip-feed), nunca tudo de uma vez.
  - Teste: essa fala é dita porque o personagem precisa dizer isso pro outro personagem, ou porque o leitor precisa saber? Se é a segunda, reescreva.

**Aplicação GusWorld:** deep-lore e in-world-docs têm muita exposição de sistema (linguagens de programação-magia, facções, hardware). Regra: exposição de sistema entra por ação/observação/documento in-world (já é convenção do projeto, ver `in-world-docs.md`), nunca por dois personagens "recapitulando o manual" um pro outro em diálogo de cena.

---

## 6. Cada fala tem um objetivo (conflito na conversa)

- Toda cena de diálogo funciona melhor quando cada personagem quer algo diferente da troca, mesmo que pequeno (quero que ele pare de falar, quero mudar de assunto, quero uma desculpa, quero provar que estou certo).
- Se os dois personagens querem exatamente a mesma coisa e concordam o tempo todo, a cena não tem atrito, e sem atrito não há motivo pra ela existir em prosa (mesma regra do item 0, função do diálogo).
- Personagens discordando, mesmo em detalhe pequeno, empurra a cena adiante. Contraposição vale mais que consenso.
- "Diálogo é a expressão verbal da ação": pensar em cada fala como uma tentativa de fazer algo ao outro personagem (convencer, provocar, proteger, testar), não como uma frase que só "soa bem".

---

## 7. Ritmo: frases curtas na tensão, silêncio como recurso

- Em momentos de alta tensão, encurte. Frases longas e elaboradas soam calmas, o que é errado pro momento de pico.
- Máximo prático: três frases por fala em cena de tensão; se o personagem "discursa", quebre com uma interrupção, uma reação do ouvinte, ou um beat de ação.
- **Silêncio é um recurso ativo, não um vazio.** Uma pausa não preenchida (marcada por reticências, ação, ou simplesmente a próxima fala não respondendo à pergunta) comunica mais do que enchimento verbal.
- Interrupções soam naturais e ativas: pessoas de verdade cortam a fala umas das outras. Usar com moderação em prosa (excesso vira ruído visual), mas não ter medo de interromper quando a emoção da cena pede.
- Varie o comprimento de fala entre personagens na mesma cena. Se todos falam no mesmo metrônomo, a cena soa monótona mesmo com vozes lexicalmente diferentes.

---

## 8. Formatação: aspas, não travessão (convenção GusWorld)

Fontes de mercado brasileiro (Wagner RMS, Editora Flyve) recomendam o traço longo de abertura de fala (o "travessão", caractere de pontuação típico do padrão editorial brasileiro para romance impresso) como padrão de mercado. **Esta é a prática de mercado, não a convenção deste projeto.**

**O GusWorld usa aspas para fala, com zero em-dash em toda a prosa narrativa** (regra de projeto já consolidada, ver memória `feedback_dialogo_travessao_vol2`, que registra que a prática real em Vol. 2/contos já é só aspas, sem exceção de travessão). Isso está alinhado à regra anti-em-dash mais ampla do projeto, aplicada a toda prosa, com única exceção documentada em `docs/narrative/in-world-docs.md` para prosa autoral in-character (que também não usa travessão, usa outros recursos).

**Prática recomendada para o GusWorld:**
- Fala entre aspas duplas: "Não vou fazer isso," disse Cauã.
- Beat de ação como frase própria, sem precisar de vírgula/travessão de interrupção: Cauã cruzou os braços. "Não vou fazer isso."
- Interrupção de fala dentro da própria fala: usar reticências resolve sem quebrar a regra anti-em-dash; cortar a frase e retomar com ação também funciona.
- **Nunca introduzir o traço de abertura de fala como "correção de estilo"** ao revisar diálogo existente, mesmo que a fonte de mercado recomende. Se um revisor externo (ou fonte de craft) sugerir esse traço, a resposta é: convenção GusWorld é aspas, mantido deliberadamente.

---

## 9. Erros comuns (o que faz diálogo soar ruim)

| Erro | Sintoma | Correção |
|---|---|---|
| On-the-nose | Personagem diz exatamente o que sente/pensa | Trocar por ação, ironia, ou fala oblíqua |
| Voz intercambiável | Duas falas trocam de personagem sem soar errado | Reforçar léxico/ritmo únicos por personagem (teste do item 2) |
| Info-dump / "as you know, Bob" | Personagens recontam fatos que já sabem | Mover pra narração, criar personagem ignorante, ou revelar por conflito |
| Advérbio de tag | "disse raivosamente" | Reescrever a fala ou trocar por beat de ação |
| Monólogo sem interrupção | Um personagem fala parágrafos sem resposta | Quebrar com reação do ouvinte, pergunta, ou beat físico |
| Realismo tedioso | Cumprimentos, "oi tudo bem", hesitações reais completas | Cortar; prosa não é transcrição |
| Sem conflito de objetivo | Os dois personagens concordam o tempo todo | Dar a cada um algo diferente que ele quer da troca |
| Sotaque fonético pesado | Escrever "cê" "num" "spera" excessivamente | Sinalizar registro/classe/região com léxico e ritmo, não ortografia fonética |

### Antes / depois rápido

**Antes (on-the-nose, tag com advérbio, voz genérica):**
> "Estou com muito medo de que o Sterling descubra o plano," disse Jaci, nervosamente.
> "Não se preocupe, vai dar tudo certo," respondeu Cauã, calmamente.

**Depois (subtexto, beat de ação, vozes diferenciadas via linguagem-âncora Pythia):**
> Jaci girou o bio-scanner entre os dedos, sem olhar pra ninguém. "E se ele já sabe?"
> "Então a gente reescreve o script." Cauã deu de ombros, mas os olhos não saíram da porta. "Pythia perdoa erro. A gente é que não pode."

---

## 10. Como aplicar este guia às falas já existentes do GusWorld

Passo a passo pra revisão retroativa (uso pelo `revisor-textual` ou `narrative-writer` em auditoria de diálogo):

1. **Isolar todas as falas de um personagem** num doc/capítulo e ler só elas em sequência (sem o resto da prosa). Pergunta: soa consistente com a linguagem-âncora e a idade dele? Alguma fala poderia pertencer a outro companion sem soar errado?
2. **Rodar o teste do item 0** em cada troca de diálogo: essa fala avança enredo, revela personagem, ou cria/libera tensão? Se não, marcar para corte.
3. **Caçar advérbios de tag e verbos dicendi exóticos** (busca de texto por "-mente" perto de aspas de fechamento, e por verbos como "vociferou", "esbravejou", "indagou").
4. **Caçar info-dump:** qualquer troca onde os dois personagens já deveriam saber o que estão dizendo um ao outro.
5. **Conferir zero em-dash** em blocos de diálogo (regra de formatação do projeto).
6. **Casos-sensíveis:** falas do Dante "Grid" (checar duplo sentido inocente/culpado), falas de exposição de sistema de magia/facção (checar se estão em diálogo, deveriam estar em documento in-world ou ação, não em fala recapitulativa).
7. Registrar achados no formato já usado pelo `revisor-textual` (severidade CRÍTICO/MÉDIO/LEVE) se a auditoria for formal.

---

## 11. Trocadilho e jargão na passagem de idioma: duas regras por tipo de fala

**As duas regras (decisão do líder, 2026-12-23):**

1. **Fala sorteada e repetida não usa trocadilho preso a um idioma.** Resposta de código de trapaça e farpa de evento são muitas, se repetem e às vezes se combinam (o código de trapaça cola uma fala sorteada num fechamento sorteado), então a graça tem de passar para qualquer idioma com tradução normal. Nos códigos de trapaça, vale também para fala já aprovada (regra do líder, 2026-12-11).
2. **Fala de cena e de personagem pode usar trocadilho, e o inglês recria o efeito** com outro trocadilho, em vez de traduzir ao pé da letra e entregar uma frase sem graça (política do líder, 2026-08-28, para a classe inteira de piada, trocadilho e jogo sonoro). A triagem abaixo e o teste do item 3 de "Como aplicar" (regra do criador, 2026-07-26) valem para esta regra.

**A triagem da regra 2 é caso a caso: alguns trocadilhos SE traduzem, outros não. Resolve-se um a um, nunca por atacado.**

Fala cuja graça depende de **trocadilho, jargão técnico ou par de termos** entra numa triagem antes de ir para tradução:

1. **O par sobrevive nos dois idiomas?** Então **traduz normal**, e não se inventa versão nova (versão desnecessária é dívida de manutenção e risco de as duas línguas contarem coisas diferentes).
2. **O par morre na passagem?** Então aquele idioma recebe **versão própria**, que preserva o EFEITO (o que a fala faz na cena) e não as palavras.

Não presuma nenhum dos dois lados. **Testar o caso concreto** é o único método, e o teste é o critério de aceitação do item 3 abaixo.

**Por que existe:** é o problema clássico do filme americano dublado, em que o trocadilho morre na passagem e sobra uma frase sem graça que ninguém entende. Aqui o risco é maior, porque a piada costuma carregar informação de personagem.

**O caso que gerou o teste (farpa F09, deslize do Dante).** O deslize precisa que uma palavra da linguagem errada escape da boca dele e ele se corrija tarde demais.

- **Em inglês funciona `compile` → `assemble`:** o par é imediato, porque *assembler* é o nome da ferramenta e o verbo existe no uso corrente.
- **Em pt-br esse par MORRE.** Ninguém diz "montar" para assembly em português; usamos a palavra "assembly" e derivados como "assemblar". Traduzir "assemble" por "monta" produz uma frase que **nem quem entende de linguagens decifra** (foi exatamente o que aconteceu quando isto foi testado com o criador).
- **A versão pt-br usa outro par:** `ponteiro` → `endereço`. Ponteiro é a marca do C-Arcane e já é canon; endereço é o que o Asmódico manipula e é palavra do dia a dia.
- **A F09 é farpa de evento, da regra 1.** O par do pt-br também funciona em inglês (`pointer` → `address`). Se a farpa passa a usar esse par nos dois idiomas, no lugar da versão `compile` → `assemble` registrada nela, é decisão do líder, porque a farpa foi aprovada palavra por palavra.

**Como aplicar:**

1. Ao escrever fala de cena ou de personagem com trocadilho ou jargão, **marque-a como "checar na passagem de idioma"**, e faça a triagem acima **uma a uma**. Marcar tudo como "versão por idioma" é tão errado quanto mandar tudo para tradução literal. Na fala sorteada e repetida, não escreva trocadilho preso a um idioma (regra 1).
2. Escreva a versão pt-br **primeiro** (é a língua de desenvolvimento) e registre ao lado, quando já souber, o par que funciona em inglês. Não force o mesmo par nos dois.
3. Critério de aceitação: **um falante nativo daquele idioma que entende do assunto tem que pegar a piada sem explicação.** Se precisa de nota de rodapé, a versão está errada. No inglês, quem aplica o teste é a sessão do Claude, na revisão antes da venda (decisão do líder, 2026-12-23; não há falante nativo contratado).
4. Vale para o `i18n-l10n-specialist` e para qualquer tradução futura: **não traduza estas falas, peça a versão**. Fala da regra 1 que chegar com trocadilho preso a um idioma volta para quem escreveu.

---

## 12. Escrita do Gus sob o canon de personalidade AHSD (2026-08-01)

> Fonte e detalhe completo: `docs/narrative/characters/gus.md`, seção "Canon de personalidade (AHSD), adição 2026-08-01". Aqui só ficam as regras de ESCRITA derivadas dela. Perguntas ainda em aberto: `docs/narrative/PERGUNTAS-CANON-GUS-AHSD-2026-08-01.md`.

Quatro regras, extraídas do exemplo do líder (a cena inteira NÃO é reproduzida aqui nem em lugar nenhum do jogo, ver a proibição correspondente em `gus.md`; só o padrão que ela ensina):

1. **A fala nunca vira grosseria.** A agressão do Gus sai **embrulhada em educação**, nunca em xingamento ou rispidez explícita. Se uma fala dele soa mal-educada de forma direta, ela errou o personagem: reescreva embrulhando a mesma agressão em cortesia.
2. **O pensamento (`//`) faz o trabalho inteiro, e vai perdendo a pontuação civilizada conforme desce.** A fala pode ficar cada vez mais curta e educada; o pensamento não dito é onde a impaciência real aparece, e ele fica **mais cru e menos filtrado** à medida que a cena avança (maiúsculas, pontuação truncada, interjeições), nunca o contrário.
3. **As rubricas de corpo carregam mais que as falas.** Sorriso sem graça, olhar de baixo pra cima, olhar fixo, silêncio com olhar: essas ações comunicam mais impaciência do que qualquer linha dita. Priorize o beat de corpo (ver item 4 acima neste guia) ao escrever a escalada de desconforto do Gus especificamente.
4. **O tiro final é uma gentileza com uma faca dentro.** Quando o Gus encerra de vez uma troca em que foi pressionado, a última fala dele continua educada na superfície, mas carrega a ironia mais afiada da cena.

Lembrar, ao escrever qualquer fala dele: **fala curta não é o padrão dele, é o sintoma de desinteresse mascarado ou de máscara rachando sob insistência.** Em assunto do próprio interesse (contexto espontâneo, não induzido), ele fala **muito**, não pouco; ver a seção completa em `gus.md` antes de decidir o comprimento de uma fala do Gus numa cena nova.

**Escopo da escada, resolvido pelo líder em 2026-08-01:** a escada de 8 degraus e o traço passivo-agressivo valem só para gente **de fora** do círculo de confiança da party. Dentro do círculo, o Gus é direto (canon antigo, intacto). Não escrever a escada acontecendo entre ele e um companion de confiança.

**A régua entre "vira prosa" e "vira sistema" é CASO A CASO, não uma lei geral (registrado em 2026-08-04, para ninguém "corrigir" depois).** A escada de 8 degraus (Q3) ficou decidida como só prosa: nada de medidor de paciência, nada de estado numérico derivado dela, porque ela **perde** ao virar número. Mas duas outras respostas do líder, na mesma leva de perguntas, foram o oposto: insistir num assunto imposto ao Gus (Q5) passou a fazer um NPC perder afinidade e mudar de estado de diálogo, e o "eu avisei" (Q6) passou a ser escolha do jogador (ouvir ou ignorar o aviso), com consequência distinta e reconhecimento de mérito quando ouvido a tempo. **As três respostas não se contradizem.** A régua não é "personalidade do Gus não vira sistema"; é que a afinidade e a escolha do aviso são **decisões do jogador**, e decisão do jogador é justamente o que merece sistema, enquanto a escada é textura de cena que só existe para ser lida em prosa. Ao decidir se um traço novo do Gus vira mecânica, perguntar: isto é o jogador escolhendo algo, ou é o personagem sendo descrito? Detalhe completo das quatro perguntas (Q4 a Q7): `docs/narrative/PERGUNTAS-CANON-GUS-AHSD-2026-08-01.md`. **O desenho das três, aprovado pelo líder em 30/12/2026, não mora neste guia:** `docs/design/mecanicas/pessoas-que-lembram.md` §3, `docs/design/mecanicas/aviso-do-gus.md` e `docs/design/mecanicas/cena-do-palco-do-festival.md`.

**A palavra alterada de propósito (traço dado pelo líder em 30/12/2026).** De vez em quando, o Gus altera uma palavra por gosto. O exemplo do líder é "intesserante". **A grafia é proposital, e nenhuma revisão a corrige**, nem corretor automático nem revisor de texto. Não é toda hora, e quem escolhe a palavra e o lugar é o líder, como em toda fala do Gus (GW-37). As três trocas dadas pelo líder em 30/12/2026, 21:06, são: interessante vira "intesserante"; cavalo vira "vacalo"; passarinho vira "saparinho". Só essas três. Detalhe em `gus.md`, seção "A palavra alterada de propósito".

### 12.1 O estudo dele é apetite, não esforço (adendo do líder, 2026-08-01)

Verbatim: *"o estudo dele sobre jogos é satisfação de curiosidade, não obrigação, como quase tudo que ele gosta de estudar."*

Há duas portas de erro ao escrever qualquer cena em que o Gus demonstra saber algo com antecedência (ex.: prever um bug antes de acontecer). A primeira é óbvia e já estava fechada: **infantilizar** ("que fofo, a criança achou um bug"). A segunda é sutil e **parece elogio**, o que a torna mais fácil de escrever por engano: **inventar um esforço que não houve** ("o menino aplicado, que estudou muito"). As duas diminuem o personagem; a segunda desenha o prodígio que se sacrifica, que não é ele. **Ele não se dedicou: ele quis saber, então foi saber.**

| ⛔ nunca | ✅ sempre |
|---|---|
| "estudou muito", "se dedicou", "aplicado", "esforçado", "disciplinado", "focado nos estudos" | "ele já sabia", "ele tinha lido sobre isso", "ele foi atrás", "ele conhecia" |
| estudo como **preparo** para uma tarefa | estudo como **prazer**; o que sobrou disso serviu de brinde |
| o menino que **trabalhou** para acertar | o menino que **conhecia o terreno** porque gosta de andar nele |

Vale para **qualquer** assunto que ele persiga, não só jogos ("como quase tudo que ele gosta de estudar"; o líder não listou quais outros assuntos além de TI/jogos, ver `PERGUNTAS-CANON-GUS-AHSD-2026-08-01.md`, Q4). Casa com o hiperfoco eterno já registrado em `gus.md`: a busca é "eterna busca **prazerosa** por conhecimento". **Se o texto fizer o estudo dele soar como dever, contradiz o canon.**

O ganho de escrever certo: a previsão dos bugs fica **mais** impressionante, não menos. Se ele tivesse montado a lista *para* o projeto, seria trabalho bem-feito, comum. Como a lista já estava na cabeça dele porque o assunto o diverte, o aviso não é entrega de dever de casa: é alguém comentando o óbvio de quem já esteve ali.

### 12.2 A cadeia do estudo e as três portas do mesmo erro (adendo do líder, 2026-08-01)

Fonte e detalhe completo (os 6 passos da cadeia, a leitura dinâmica em duas línguas, a assinatura de comportamento): `docs/narrative/characters/gus.md`, seções "A cadeia do estudo" e "Assinatura de comportamento". Aqui ficam só as regras de escrita.

**As três portas do mesmo erro, registradas juntas para o padrão ficar visível** (a 12.1 já cobriu as duas primeiras; a terceira é nova):

1. **Infantilizar:** "que fofo, a criança achou um bug".
2. **Inventar esforço que não houve:** "o menino aplicado, que estudou muito".
3. **Somar as duas metades numa palavra só:** escrever "ele estuda muito" sem qualificar. Ele estuda **pouco** o que é obrigatório e **muito** o que quer, e o texto não pode juntar os dois regimes numa frase que soa neutra.

**Três consequências de escrita sobre escola e dever de casa:**

- ⛔ **Ele NÃO reclama de dever de casa como fardo.** Para ele é entediante e rápido, não pesado. Nada de "ele odeia a escola", nada de sofrimento.
- ⛔ **Escola não é antagonista.** Ela é irrelevante e chata, o que é diferente de hostil. Escrever a escola como vilã cria um conflito que não existe no canon.
- ⛔ **Nunca escrever "ele estuda muito" sozinho.** É a terceira porta acima: qualifique sempre qual regime está em jogo (o pouco obrigatório vs. o muito que ele escolhe).

---

## 13. Regra vigente do líder (2026-12-28): leitura obrigatória para quem escreve fala

> **Regra vigente, não sugestão.** Quem escreve ou revisa fala lê esta seção antes de começar. Se algum trecho do guia contradisser esta regra, a regra vence e o trecho é ajustado.

Verbatim do líder (28/12/2026):

> "Como evitar que fique "cara de robo"
> • Dê restrições de fala: peça frases curtas, interrupções, autocorreções e gírias moderadas em vez de "escreva informal".
> • Ancore o regionalismo: especifique o contexto (ex.: papo de balcão no Nordeste, conversa de grupo de trabalho remoto, amigos de infância).
> • Separe funções: peça primeiro um beat sheet (quem quer o quê na cena) e só depois as falas."

### 13.1 Restrições de fala

- Frases curtas. Interrupções e autocorreções (a fala se corrige, retoma ou se atropela) quando a cena pedir. Gíria moderada: uma ou duas por personagem, como já diz a seção 2.
- Não se pede "escreva informal" como instrução de estilo. A informalidade vem das restrições acima, aplicadas à cena.

### 13.2 Regionalismo ancorado

- Regionalismo só com contexto declarado no beat sheet: o lugar e a situação (ex.: papo de balcão no Nordeste, conversa de grupo de trabalho remoto, amigos de infância). Sem contexto declarado, não entra sotaque nem gíria regional.

### 13.3 Beat sheet antes das falas

1. Primeiro, o beat sheet: para cada beat, quem quer o quê, o que atrapalha e o que muda.
2. O beat sheet vai ao líder antes de qualquer fala, por ser proposta de cena.
3. Só depois da aprovação se escrevem as falas, seguindo o beat sheet aprovado.

### 13.4 O que denuncia texto de máquina numa fala

Marcas da skill /humanizar que valem para diálogo. Os números são os da skill, e a lista completa de detecção e correção fica no arquivo `marcas.md` dela.

- **Marca 1, ritmo uniforme:** falas de tamanho parecido, todas no mesmo compasso. Ex.: três falas seguidas de duas frases cada, com o mesmo corte. Corrija com uma fala de uma palavra.
- **Marca 2, fecho moral:** fala que recapitula a lição da cena. Ex.: "Então a gente aprende a confiar." Corte.
- **Marca 4, simetria artificial:** o paralelo "você fez X, eu não fiz". Ex.: "Você sumiu, eu fiquei." Quebre o paralelo, ou deixe a fala dizer o que o outro não disse.
- **Marca 7, paralelismo negativo:** "não é X, é Y". Ex.: "Não é medo, é cansaço." Diga Y direto: "Estou cansada."
- **Marca 8, agrupamento de três:** "rápido, barulhento e sem graça" sem ideias distintas. Mantenha só o que tem ideia própria.
- **Marca 10, importância inflada, e marca 14, vocabulário típico de IA:** "crucial", "panorama", "nuance" na boca de um menino de 12 anos. Troque pela palavra que a personagem usaria.
- **Marca 17, falta de variação brusca:** nenhuma fala curtíssima perto de fala longa. Ex.: um parágrafo de Iara seguido de outro parágrafo. Intercale um "Não." onde o sentido permitir.
- **Marca 18, falta de expressão popular:** o erro oposto é forçar gíria. Só entra expressão que o contexto do beat sheet sustenta.
- **Marca 19, falta de oralidade:** todas as falas em frase completa, como texto escrito. Deixe a fala soar falada, sem enfeite.
- **Marca 21, eficiência sem redundância:** a gente repete palavra e se embola. Aceite a repetição natural.
- **Marca 26, fragmentos de efeito:** "Sem medo. Sem volta." Junte numa frase com afirmação concreta.
- **Marca 27, verdade profunda de fachada:** "no fundo, a questão é..." Diga o fato específico da cena.

### 13.5 Sotaque por lugar (decisão do líder, 2026-12-28)

- **Verbatim do líder (28/12/2026):** *"vamos ligar cada lugar a um sotaque marcante brasileiro. Em inglês, a sotaques americanos. QUero escolher todos. Onde Gus mora usa nordestino brasileiro e texano americano. Pesquise na web os sotaques que existem e sorteie entre os outros locais. Depois pesquise o que muda nas falas nos sotaques e regionalismos para fazer as falas"*
- **Regra:** cada lugar do GusWorld recebe um sotaque marcante: brasileiro nas falas em português, americano nas falas em inglês. Só os moradores falam com sotaque; o Gus e os seis companheiros mantêm o jeito de falar já definido. Onde o Gus mora (Núcleo, Edifício Vance): nordestino brasileiro e texano americano, fixos.
- **Sorteio aceito pelo líder ("Aceito o sorteio", 28/12/2026):** os demais lugares receberam sorteio entre os sotaques pesquisados na web. Esta é a tabela vigente:

| Lugar | pt-BR | en-US |
|---|---|---|
| Núcleo Metropolitano | nordestino (fixo) | Texan (fixo) |
| Distritos Inferiores | paulistano | Maine |
| Dutos Infernais | paraense | New Orleans |
| Setor Mirage | manauara | Southern (Deep South) |
| Periferia | mineiro | New York City |
| Ferrovelhos | gaúcho | Maine |
| Zona do Silêncio | paraense | New Orleans |
| Orla Recursiva | curitibano | Boston |
| Selve Sombria | florianopolitano | Southern (Deep South) |
| Catedrais Neo-Sylvania | caipira | Chicago (Inland North) |
| Montadora Confluência | curitibano | Appalachian |
| Selve Profunda | manauara | Minnesota (Upper Midwest) |
| Pelicano Branco | caipira | Philadelphia |
| Acaceiro Antigo | manauara | New York City |
| Vale Ferraz | carioca | California |
| Margem-do-Pelicano | paulistano | Boston |
| Selve-do-Norte | brasiliense | Maine |
| Pedra-Cantante | florianopolitano | Pittsburgh |
| Vale Boroshova | baiano | California |
| Garça-Preta-Nova | baiano | Pittsburgh |
| Caracará-Cinza | brasiliense | Minnesota (Upper Midwest) |
| Sabiá-de-Bronze | florianopolitano | Boston |
| Tucano-Cinza | carioca | Philadelphia |
| Pelicano Roxo | mineiro | Appalachian |
| Tartaruga-Fractal | gaúcho | Chicago (Inland North) |

- **Escopo:** o sotaque vale para as falas dos moradores (as 54 falas de primeira visita e as 25 saudações, já aprovadas, ganham sotaque; o texto ajustado volta para aprovação do líder). O sotaque ligado ao lugar é o contexto declarado de 13.2.
- **Como se aplica:** antes de escrever as falas, pesquisa-se o que muda na fala de cada sotaque e nos regionalismos (pesquisa em rascunho fora do repositório, seção 11, ainda sem commit), e só então se escrevem as falas.
- **Pendente:** resolvido. A pesquisa dos sotaques e o sorteio estão feitos e aceitos; o que falta é o texto ajustado das falas, que volta para aprovação.
- **Pronome no sotaque caipira (resposta do líder, 28/12/2026, "Usar \"mecê\" (Recomendado)"):** nas falas dos moradores de sotaque caipira (Catedrais Neo-Sylvania e Pelicano Branco), "mecê" troca "você", por exemplo "Mecê vai entrar ali?". Vale também para as falas de chegada já aprovadas desses dois lugares, que voltam para aprovação com "mecê" no lugar de "você". O Gus e os companheiros não usam "mecê".

- **Nomes e cumprimentos em inglês (aprovados em 01/01/2027, 22:13, "Aprovo tudo (Recomendado)"):** Cúpula = "Dome"; Setor Mirage = "Mirage Sector"; "Boa raiz" (M62) = "Good root."; "Frequência boa" (M54) = "Good frequency."; "A engrenagem te guie" (M74) = "May the gear guide you."
- **Mercado da Sucata Honesta:** o português segue mineiro. No inglês, o Mercado tem sotaque de Nova York (aprovado em 01/01/2027, 22:13). É exceção à linha dos Ferrovelhos da tabela, que é Maine.

### 13.6 Gesto escrito, como em roteiro de teatro (regra do líder, 2026-12-30)

- **Verbatim do líder (30/12/2026, 21:00):** "como nao posso fazer tantas animacoes para os sprites, muita coisa fica como escrita de roteiro teatral com os gestos incluidos."
- **Regra:** o gesto vai entre parênteses, depois do nome da personagem e antes da fala.
- **Exemplo do líder, inteiro:**

```text
Cauã: "Que número é esse do lado do nome, mano? Deve ser o jeito que eles guardam os livros aqui. Ninguém entende, só bibliotecário."
Gus (olhando por cima dos ombros de Cauã): "É, deve ser isso."
```

- **Ligação:** é a mesma decisão do gesto escrito sem animação de 28/12/2026 (`docs/decisoes-do-lider.md`, "2026-12-28, fala 3 da Zona do Silêncio: gesto escrito, sem animação").
- **Lei:** GW-44 em `GODS_LAWS.md`, com o texto aprovado em 30/12/2026 ("Gravar assim (Recomendado)"). Vale para toda fala nova; as prontas ganham o gesto quando forem mexidas.

### 13.7 Gíria do lugar: dutos e pipe (resposta do líder, 30/12/2026, 22:06)

- **Verbatim do líder (30/12/2026, 22:06):** "Na cena do Cauã com o Bento e em algumas falas de rua (Recomendado)", com a aprovação "falas uma a uma".
- **Regra:** a gíria dos Dutos, em que "pipe" e "dutos" querem dizer o mesmo cano e a palavra "pipe" também nomeia um mecanismo de programação, fica só em duas situações: na cena do Cauã com o Bento e em algumas falas de rua.
- **Aprovação:** cada fala que usa a gíria vai ao líder uma a uma, com o beat sheet da cena (13.3). Nenhuma fala de gíria entra em lote.
- **Onde estão as falas:** as falas 43 a 50 foram aprovadas em 01/01/2027, 21:35, e estão em `docs/narrative/falas-dos-conjuntos.md`, conjunto 4. Essa aprovação veio de uma vez só, o que este bloco não prevê; ver o registro do líder.
- **Fora dessas situações:** nenhuma fala usa a gíria. Nome de lugar ("Dutos Infernais") continua igual; o que se restringe é a gíria nas falas.

---

### 13.8 Fala brasileira e informal (líder, 01/01/2027)

- **Verbatim do líder (01/01/2027):** "Seu português é muito formal e lusitano. Seja mais informal e brasileiro. Exemplo: “Entra!” Troque por “Entre!”"
- **Regra:** as falas soam brasileiras e informais, não lusitanas. Valem estas seis regras de forma, aprovadas pelo líder em 01/01/2027:
  1. Pedido e ordem na forma de "você": entre, espere, fique, bata, olhe. Ficam as expressões que todo mundo fala assim: "deixa eu", "vem cá", "olha só", "peraí".
  2. Usar "tá", "tô", "pra", "pro", "cadê", "né" e "a gente".
  3. Pronome antes do verbo: "me carregando", nunca "carregando-me".
  4. "seu" e "sua", nunca "teu" e "tua". Nenhum lugar usa "tu", com uma só exceção: os textos muito antigos (o Vyr, os cronistas e as cartas da primeira era) podem usar o "tu" solene. Nenhum personagem vivo no tempo do jogo usa "tu" (emenda da GW-45, 01/01/2027, "Confirmo (Recomendado)").
  5. Palavra de conversa no lugar da palavra de livro.
  6. O sentido, a pista, o gesto e o sotaque de cada um não mudam.
- **Exceção:** as figuras que falam de um jeito mais sério de propósito perdem só o jeito lusitano, e o tom sério fica. São elas: os Mestres históricos, o Bento na liturgia, o Patch-Zero, o Sterling em público, e os livros, cartas antigas e papéis da empresa (verbatim do líder, 01/01/2027: "Só tirar o jeito lusitano (Recomendado)").
- **Bento e Iara (líder, 01/01/2027, 18:50):** dizem "está" e "estou" por inteiro.
- **Sem "tu" (líder, 01/01/2027, 18:50):** nenhum lugar usa "tu", nem o gaúcho. Os pedidos ficam na forma de "você", inclusive os da Tartaruga-Fractal.
- **Pares de troca:**
  - "Ele caiu carregando-me." → "Ele caiu me carregando." (regra 3)
  - "Fica parado dois segundos. Só dois." → "Fique parado dois segundos. Só dois." (regra 1)
  - "Por que a tua carta pesa três vezes mais que a minha pra fazer a mesma coisa?" → "Por que a sua carta pesa o triplo da minha, se as duas fazem a mesma coisa?" (regras 4 e 5)
- **Aplicação:** as trocas simples entram direto. Frase reescrita, e toda fala do Gus, vão ao líder com o antes e o depois (verbatim do líder, 01/01/2027: "Só as que mudam de verdade (Recomendado)"). GW-37 continua valendo para o Gus: nenhuma fala dele muda sem o líder ver.
- **Inglês americano informal (líder, 01/01/2027, 20:13):** ordem, verbatim: "a traducao em inglês deve ser o informal americano". Emenda da GW-45, com o texto abaixo mostrado e aprovado ("Confirmo, com esse texto (Recomendado)"):

  > Todo texto em inglês do jogo é inglês americano informal, do jeito que se fala: contrações (don't, gonna, it's), 'you guys', palavra do dia a dia e grafia americana (color, favorite). Nunca inglês britânico nem formal. A tradução recria o jeito da fala, e não copia palavra por palavra. Valem as mesmas exceções do português: os Mestres, a liturgia do Bento, os livros, as cartas antigas e os papéis da empresa ficam sérios, mas americanos. Os textos muito antigos podem soar solenes. Os menus ficam simples e claros. O sotaque americano de cada lugar continua valendo.

  Os três exemplos aprovados:
  - "Você dormiu essa noite?" = "You get any sleep last night?"
  - "Gente, eu só preciso de um jeito. Qualquer um." = "Guys, I just need one way. Any way."
  - "Ih, a gente sujou o chão." = "Uh-oh, we got the floor dirty."

---

## 14. Termo "compilar" (regra do líder, 2026-12-30)

- **Decisão do líder (30/12/2026, 21:49):** "Ficam as duas, com uma regra escrita (Recomendado)".
- **Regra:** todo mundo diz "compilar" para selar uma carta. Os técnicos dizem também para preparar um programa. Os dois sentidos valem, e o contexto da fala ou da cena diz qual é.
- **Exemplo:** na cena 16 (`docs/narrative/comic-reliefs/cena-16-ela-esta-pensando.md`), "compila antes de rodar" é o sentido do técnico, de programa.

---

## Fontes consultadas

**As 7 fontes indicadas:**
1. Writing Dialogue: How to Master Dialogue in Fiction, Jericho Writers: https://jerichowriters.com/writing-dialogue/
2. Como escrever diálogos, Vil Toreis: https://viltoreis.com/escrever-dialogos/
3. A arte do diálogo: criação e formatação de diálogos impactantes, Wagner RMS: https://wagnerrms.com/a-arte-do-dialogo-criacao-e-formatacao-de-dialogos-impactantes/
4. Como escrever diálogos, Editora Flyve: https://www.editoraflyve.com/post/como-escrever-diálogos
5. Como criar diálogos realistas para seu livro, Blog Clube de Autores: https://blog.clubedeautores.com.br/2020/09/como-criar-dialogos-realistas-para-seu-livro.html
6. 9 dicas para escrever diálogos melhores, Roni Zealine: https://www.ronizealine.com/9-dicas-para-escrever-dialogos-melhores/
7. Dicas para o seu primeiro livro, 6º passo: Diálogo, Wattpad: https://www.wattpad.com/307982825-dicas-para-o-seu-primeiro-livro-6º-passo-diálogo

**Fontes adicionais (busca web):**
8. Subtext in Writing: The Hidden Depths, Atmosphere Press: https://atmospherepress.com/subtext-in-writing/
9. Adverbs for Dialogue: Do You Need Them in Dialogue?, ProWritingAid: https://prowritingaid.com/adverbs-for-dialogue
10. Everything Authors Need to Know About Dialogue Tags, Nathan Bransford: https://nathanbransford.com/blog/2020/05/everything-authors-need-to-know-about-dialogue-tags
11. Top 14 Tips and Tools for Creating Unique Character Voices, Helping Writers Become Authors: https://www.helpingwritersbecomeauthors.com/character-voices/
12. Good branching dialogue: the basics, Video Games Writing (rharwick.com): https://www.rharwick.com/blog/good-branching-dialogue-the-basics
13. How to Avoid the "As You Know, Bob" Trope in Dialogue, Helping Writers Become Authors: https://www.helpingwritersbecomeauthors.com/as-you-know-bob/

**Cross-ref interno:** `docs/narrative/characters/party.md` (matriz de linguagens-âncora), `docs/design/pillars.md` (Pillar 4), `docs/narrative/in-world-docs.md` (exceção de em-dash), memória de projeto `feedback_dialogo_travessao_vol2.md`.

---

**Autoria:** compilado por agente de pesquisa a pedido do time narrativo GusWorld, 2026-07-08. Guia de ofício, não documento canônico de lore, atualizável sem processo de aprovação de criador supremo (mas mudanças de convenção de formatação, se propostas, seguem a regra normal do projeto).
