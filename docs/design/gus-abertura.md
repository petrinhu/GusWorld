# GUS-ABERTURA: Esqueleto da Abertura de GusWorld

> **Status:** PROPOSTA (decisões do criador 2026-07-12, esqueleto; detalhes finos a brainstormar). **Atualizado 2026-07-12:** adicionada a §13 (Missão solo de abertura "O Mistério dos Aparatos" → 1º companion Cauã), decidida em brainstorm interativo.
>
> **Tipo de documento:** blueprint estrutural (beat sheet + ludonarrative analysis + foreshadowing tracker + missão solo de abertura §13). NÃO contém redação final de diálogo, cutscene ou texto do recado. Redação final é responsabilidade do `narrative-writer`, em handoff futuro, após aprovação deste esqueleto e resolução dos pontos marcados "a brainstormar depois".
>
> **Item TODO.md:** `GUS-ABERTURA` (linha 434). Depende de `LORE-ORIGEM-MULTIVERSO` (parcialmente canonizada, seed #1 do brainstorm-backlog).
>
> **Cross-refs:** `sinopse.md` §3 (Protagonista), §4 (Família Vance); `docs/design/gdd.md` §6 (Mecânicas-âncora), §7.1 (Topologia de acesso ao mundo); `docs/narrative/arco-principal.md` §Ato 1 Diagnóstico (ver §10 deste doc, reconciliação); `docs/narrative/characters/brunus-vetorial.md` + `brunus-vetorial-conto.md`; `docs/design/brainstorm-backlog.md` #8; memórias `project_nome_gus_canon`, `project_familia_vance_canonica`.

---

## 0. Escopo e princípio de leitura

Este documento fixa **cinco beats obrigatórios**, decididos pelo criador em 2026-07-12, na ordem dada. Ele NÃO decide:

- o conteúdo exato do recado do Brunus;
- a identidade da "força antiga" (fica velada, é lore de endgame);
- o primeiro companion e a primeira área (isso é o item `MUNDO-TOPOLOGIA`, documento à parte);
- a cena e o scripting fino do tutorial (blocking exato, timing, câmera).

Cada um desses pontos aparece marcado como **[A BRAINSTORMAR]** nas seções correspondentes, e consolidado na lista final (§11).

---

## 1. Beat sheet macro

| # | Beat | Função narrativa | Localização | Duração alvo | Ponto de framework |
|---|---|---|---|---|---|
| 1 | Tutorial (dia comum) | Estabelece caráter + Pillar 1/2 (magia = software) desde o minuto 1 | Apartamento Vance, Edifício Vance, 6º andar leste, Núcleo Metropolitano | 4-7 min | Story Circle: zona de conforto |
| 2 | A interrupção (sumiço) | Quebra o dia comum; catalisador do arco | Apartamento Vance -> botica-laboratório do Brunus | 2-3 min | Story Circle: necessidade / Catalyst (Save the Cat) |
| 3 | A investigação | Gus resolve por lógica, não por susto (Pillar 4) | Botica-laboratório do Brunus | 3-5 min | Debate / busca de pista |
| 4 | O gancho velado | Planta ameaça de endgame sem confirmar nada | Botica-laboratório do Brunus (leitura do recado) | 1-2 min | Foreshadow plant |
| 5 | O fecho (partida) | Cruza o limiar; abre o mundo | Botica -> rua -> saída do Núcleo Metropolitano | 1-2 min | Story Circle: cruzar o limiar / Break into Two |

**Duração total estimada da abertura:** 12-19 minutos de gameplay real, dentro do orçamento de "Setup (1-1.5h gameplay)" já previsto em `arco-principal.md` §Ato 1 (a abertura é a fração inicial desse bloco maior, não o bloco inteiro).

---

## 2. Beat 1: Tutorial (dia comum)

### Função

Estabelecer o Gus como tinkerer analítico (Pillar 4) e o pilar "magia = sistema formal computável" (Pillar 2, TechnoMagik) antes de qualquer conflito. O jogador aprende scan e controles fazendo, não lendo texto de tutorial.

### Conteúdo estrutural

- **Ação central:** Gus está em casa, no próprio quarto/bancada, **refinando o software do próprio Tavus-Drive**. Não é uma cutscene passiva; é gameplay mínimo desde o segundo 1 (o jogador já controla o Gus mexendo em algo).
- **Ensino orgânico sugerido** (ligar aos verbos de `gdd.md` §6, sem fixar sequência exata):
  - Scan (`gdd.md` §6.1, Sintonização Ortodôntica) ensinado ao Gus escanear os próprios objetos do quarto (peças de reposição, deck de cartas guardado, foto da família) em vez de um inimigo. Reforça o pilar antes do combate existir na sessão.
  - Compilação (`gdd.md` §6.2) pode aparecer em miniatura: Gus testa uma carta-token sozinho, no ar do próprio quarto, sem alvo (efeito cosmético/diagnóstico, não combate).
  - Controles de movimento ensinados andando pelo apartamento, não por prompt de texto; a câmera é 3/4 fixa e não se ensina (GW-26; decisão do líder de 07/12/2026).
- **Environmental storytelling (mostrar, não contar):** o quarto/bancada carrega a caracterização sem monólogo:
  - Peças de Tavus-Drive espalhadas, ferramentas de solda (ecoa o "Opening Image" preexistente em `arco-principal.md`, ver §10).
  - O que o Gus usa no corpo é obra dele: os óculos, a antena no lado esquerdo da cabeça e o Tavus-Drive, mini computador no antebraço esquerdo, montado sobre uma placa Lemon-Gama, que precisa de módulos para funcionar. Tudo é vestível e nada é implantado; o único fixo é o aparelho dentário (decisões do líder de 26/12/2026).
  - Jogo de xadrez visível (tio Yakov, sinopse §4).
  - Retrato de família separada mas afetuosa (Pyotor + Gargi + Gus, sem clima de ruptura, cf. `project_familia_vance_canonica`).
  - Um objeto de origem do Brunus (frasco, reagente, ou bilhete antigo de visita) plantado no cenário **antes** do sumiço, como Chekhov's gun barata: o jogador vê e esquece; beat 2 reativa.
- **Presença da mãe (Gargi):** cf. sinopse §4, Gargi é "presença cotidiana primária do filho"; cena doméstica com ela (silenciosa ou curta) reforça família funcional descentralizada sem dramatizar a separação dos pais. Pyotor pode estar ausente por rotina normal (itinerante, cf. sinopse §4), não por conflito.

### Ludonarrative harmony

Ensinar scan/compilação num momento de manutenção caseira, não de combate, casa mecânica e tema desde o primeiro contato: o jogador aprende que a "magia" do Gus é, literalmente, o ofício dele. Isso é harmony deliberado (mecânica = tema), não dissonância.

### [A BRAINSTORMAR]

Blocking exato, ordem exata dos passos de tutorial, se há ou não um mini-combate de teste (havia um no rascunho antigo, ver §10), diálogo final da cena.

---

## 3. Beat 2: A interrupção (sumiço)

### Função

Quebrar o dia comum. Catalyst (Save the Cat) / chamado à aventura que ainda não é aventura, é preocupação concreta com uma pessoa específica.

### Conteúdo estrutural

O mentor **Brunus Vetorial** (boticário itinerante, ~700 anos, cf. `brunus-vetorial.md`) **desaparece**. Ele é mentor do Gus há poucas semanas quando some, e o pai do Gus sabe mais do que diz (decisão do líder de 23/12/2026). O sumiço precisa ser sentido, não anunciado por HUD. Três mecanismos candidatos de descoberta foram considerados, estruturalmente equivalentes:

| Opção | Mecanismo | Prós | Contras |
|---|---|---|---|
| A | Brunus tinha visita agendada/rotineira ao apartamento Vance e não aparece; Gargi ou o próprio Gus estranha o atraso | Reforça vínculo cotidiano já estabelecido em `brunus-vetorial.md` (§ "Ponte com o pai ausente", relação de confiança) | Exige estabelecer a rotina de visitas no próprio beat 1, sem tempo de tutorial sobrando |
| B | Gus tenta contato de rotina (rádio, mensagem, qualquer canal diegético já estabelecido) e não recebe resposta | Econômico, cabe dentro do próprio quarto, sem mudar de cena | Depende de existir um canal de comunicação diegético já definido (a confirmar em design técnico) |
| **C** | Gus vai à botica-laboratório por outro motivo (buscar reagente, entregar recado do pai) e encontra o lugar vazio/trancado/em desordem | Motiva a transição espacial pro beat 3 organicamente; permite environmental storytelling forte (loja bagunçada, sinais de saída apressada) | Precisa de um motivo prévio plausível pro Gus ir até lá logo cedo |

**Decisão do líder, 01/09/2026, por `AskUserQuestion`:** opção **C**. Verbatim: *"Ele vai até lá por outro motivo, buscar um reagente ou entregar recado do pai, e encontra o lugar vazio ou revirado."* Coincide com a recomendação estrutural que o `narrative-designer` já havia apontado como não vinculante: resolve dois problemas de uma vez, motiva a transição espacial (beat 2 -> beat 3 no mesmo local) e entrega environmental storytelling sem exigir infraestrutura nova de comunicação diegética.

### Tom

Curto. Não é jump scare, é vazio errado: a ausência de alguém confiável, presente na rotina, registrada por um detalhe fora do lugar (porta destrancada quando devia estar trancada, luz apagada na hora errada, poeira em cima de algo que devia estar em uso).

### [A BRAINSTORMAR]

Blocking, se há diálogo de terceiros (Gargi comentando) nesse beat ou se é solitário desde já.

---

## 4. Beat 3: A investigação

### Função

Resolver por lógica, não por pânico (Pillar 4 intacto mesmo em cena de tensão). Gus lê o ambiente como leria um sistema, não corre gritando.

### Conteúdo estrutural

- **Espaço:** botica-laboratório do Brunus (cf. `brunus-vetorial.md` § "Ofício e axiologia": "tem uma botica-laboratório como base"). **Nota de continuidade:** o local está cadastrado em `PLACES.md` como "Botica do Brunus", no Núcleo (aprovado em 02/01/2027, 04:27).
- **Gameplay sugerido:** reutilizar o verbo scan (`gdd.md` §6.1) recém-ensinado no beat 1, agora aplicado a um cenário real com stakes. Diegeticamente elegante: o jogador já sabe scanear, e o jogo pede que ele use a ferramenta pra achar o recado escondido ou parcialmente oculto, em vez de simplesmente andar até um objeto brilhante.
- **O que a investigação revela:** sinais de partida apressada mas não de violência explícita (evitar dark gratuito sem propósito, cf. anti-pattern do canon), e o **recado pessoal** deixado pelo Brunus para o Gus especificamente (não um bilhete genérico; endereçado).
- **Reforço de caracterização:** a cena pode reaproveitar o objeto plantado no beat 1 (o frasco/reagente/bilhete antigo do Brunus visto no quarto do Gus) como o gatilho que faz o Gus pensar em ir à botica primeiro, antes de qualquer outra hipótese. Amarra os três primeiros beats num fio de causa e efeito único, sem exposição.

### Especificação estrutural do recado (formato, não conteúdo)

Segue o padrão de "documento descobrível" já usado em `docs/narrative/in-world-docs.md` (formato, não conteúdo):

| Campo | Valor estrutural |
|---|---|
| Tipo de documento | Recado pessoal, endereçado ao Gus nominalmente |
| Suporte | A definir: papel físico (coerente com o "químico analógico" do Brunus) ou gravação em suporte não-digital (coerente com "não é testemunha-enciclopédia digital") |
| Tom de voz | Precisa e econômica, cf. voice sample de `brunus-vetorial.md` (frases médias, cadência lenta, tic de medir o tempo) |
| Função de plot | Confirma o sumiço como deliberado/consciente (não acidente, não sequestro banal), sem entregar quem ou o quê |
| Função emocional | Ecoa a voz do Brunus já estabelecida (o jogador que já leu falas dele, se houver, reconhece o tom; quem não leu, sente a economia de palavras como característica, não como falha de escrita) |

### Texto do recado (versão A, aprovada em 02/01/2027, 03:57)

O recado é um papel que embrulha o vidro com o nome "Gus", escrito por dentro. Só o Gus o lê.

```text
Gus,
seu reagente tá no vidro. Deixe parado até amanhã, e só abra com a sua mãe do lado.
Vou passar um tempo longe. Explicar ia pedir três folhas, e eu só tenho esta.
Se alguém falar da força antiga perto de você, não pergunte nada. Escute, e depois vá pra casa.
A planta da janela bebe dia sim, dia não. Hoje eu já dei.
Brunus
```

*EN:*

```text
Gus,
Your reagent's in the jar. Let it sit till tomorrow, and only open it with your mom right there.
I'm going to be away for a while. Explaining would take three sheets, and this is the only one I've got.
If anybody brings up the old force around you, don't ask about it. Listen, and then go home.
The plant in the window drinks every other day. I already watered it today.
Brunus
```

**Se o jogador examinar a margem do papel:** "Na margem tem uma conta, feita com a folha virada. Ele fez três vezes. Deu diferente nas três."

*EN:* "There's some math in the margin, done with the sheet turned sideways. He did it three times. It came out different all three."

**Se o jogador examinar o vaso da janela:** "A terra ainda está molhada."

*EN:* "The soil's still wet."

**Depois de ler (aprovado, sem fala):** (O Gus lê, vira a folha e lê de novo. Encosta o dedo na terra do vaso. Dobra o papel e põe no bolso.)

### [A BRAINSTORMAR]

Se há puzzle leve pra encontrar o recado ou se ele está à vista.

---

## 5. Beat 4: O gancho velado

### Função

Plantar a intriga de endgame sem confirmar nada. Foreshadowing pago (mandato do narrative-designer: toda seta plantada cobra resolução, mas nem toda seta é puxada na abertura).

### Conteúdo estrutural

O recado insinua que:

1. Existe uma **força antiga** que persegue quem "sabe demais".
2. **O Brunus sabia de algo perigoso** e, implicitamente, foi atrás disso ou fugiu disso.

### Disciplina de velado (regra dura, não negociável neste documento)

- **NÃO nomear nem confirmar** o Dragon Victory, a linhagem Pyotor I Draco Vance, Vyrdragon, ou qualquer ramificação de origem (Transbordamento / `LORE-ORIGEM-MULTIVERSO`) nesta cena.
- O recado pode usar linguagem ambígua compatível com o que o Brunus já é, canonicamente, capaz de dizer sem quebrar o próprio personagem: ele "esqueceu o técnico e os fatos antigos" (cf. `brunus-vetorial.md` § "O esquecimento") mas "retém vínculo, amizade, culpa". Ou seja: o recado pode soar como aviso pessoal e afetivo ("cuide-se", "não procure isso sozinho", "há coisas que voltam") sem virar aula de lore.
- Tom: sombrio, ameaçador, mas nunca didático. O jogador deve sentir que uma peça maior existe, sem receber o nome da peça.

### Foreshadowing tracker (entrada desta abertura)

| # | Setup (beat/cena) | Payoff alvo | Tipo | Status |
|---|---|---|---|---|
| ABERTURA-1 | Beat 4, recado do Brunus, menção velada à "força antiga" | Endgame (reveal ligado a Dragon Victory / lore de origem, beat exato TBD em `arco-principal.md`) | Diálogo/texto | plantado, payoff a determinar |
| ABERTURA-2 | Beat 4, "Brunus sabia de algo perigoso" | O motivo da fuga do Brunus se revela na masmorra final, no coração da Selve Profunda, depois dos rastros dele em cada região no Ato 2; no caminho do Dragão, a revelação do segredo dele, na Cúpula, é do Yakov e dos companheiros (decisões do líder de 23/12/2026; `arco-principal.md`, Ato 3, Etapas 3 e 5) | Diálogo/texto | plantado, payoff decidido |
| ABERTURA-3 (opcional) | Objeto plantado no beat 1 (item do Brunus no quarto do Gus) | Reencontro ou reconhecimento do mesmo objeto em cena futura com o Brunus, que reaparece no Ato 3 em todos os caminhos (decisão do líder de 23/12/2026); a cena exata segue a determinar | Visual/mecânico | plantado, payoff a determinar |

### [A BRAINSTORMAR]

Identidade da força antiga (fica velada por design; não é pra esta sessão nem pra este documento). Exato ponto de payoff no arco principal.

---

## 6. Beat 5: O fecho (enxuto)

### Função

Cruzar o limiar (Story Circle) / Break into Two (Save the Cat), mas **sem** recrutar companion e **sem** abrir a primeira área de setting. Este beat termina a abertura propriamente dita; o que vem depois é escopo do item `MUNDO-TOPOLOGIA`.

### Conteúdo estrutural

- Gus, sozinho, com o recado (fisicamente carregado ou registrado no Tavus-Drive) e o peso da ameaça velada, decide sair para investigar.
- **Sem recusa do chamado:** o Gus sai para procurar o Brunus sem hesitar, e não entra cena de dúvida (decisão do líder de 30/12/2026).
- **Sem gating artificial hard** (cf. `gdd.md` §7.1): não há porta trancada com aviso de "área liberada". O jogador sai da botica/apartamento para a rua.
- **Enxuto por design:** este beat não introduz o primeiro companion nem a primeira área de setting. Esses dois elementos são responsabilidade do documento `MUNDO-TOPOLOGIA` (que decide onde o Gus vai primeiro e quem encontra), consistente com a estrutura já existente em `arco-principal.md` §Ato 1 ("Recrutamento Companion #1: ... dependendo de onde Gus vai primeiro").
- **Opcional, a considerar em brainstorm futuro, não decidido aqui:** uma despedida curta com a Gargi, ecoando o "Mãe pede pra Gus não ir" já presente em `arco-principal.md` (ver §10), mas recontextualizada em torno da ameaça ao Brunus, não da anomalia genérica antiga.

### [A BRAINSTORMAR]

Se há ou não beat de despedida com a mãe, blocking da saída, se o recado fica visível na UI/inventário desde já ou só reaparece em momento narrativo específico.

---

## 7. Diagrama de pacing emocional

```
Tensão
alto   |                    *
       |                   / \
médio  |        *         /   \
       |       / \       /     \
baixo  | *----*   *-----*       *---->
       |
       Beat1  Beat2 Beat3  Beat4   Beat5
       calmo  susto vale   pico    vale
       setup  curto invest dread   resolução
                    -igação         (decisão,
                                     não alívio)
```

- **Beat 1 (baixo):** calma doméstica, estabelece linha de base emocional.
- **Beat 2 (pico curto):** susto controlado, não jump scare gráfico, é vazio errado.
- **Beat 3 (vale, mas com tensão residual):** investigação analítica, ritmo mais lento, jogador processa pistas.
- **Beat 4 (pico de dread):** ápice emocional da abertura, mas contido (é leitura de um recado, não uma revelação visual grande).
- **Beat 5 (vale de resolução determinada):** não é alívio, é decisão. O jogador sai da cena com peso, não com paz.

Técnica de horror psicológico aplicável ao beat 2-4 (cf. mandato do narrative-designer): **antecipação e mundano subvertido** (o cotidiano da botica, corrompido pela ausência) rendem mais do que qualquer revelação explícita. Evitar imagem de violência gráfica; a ameaça é sugerida, nunca mostrada.

---

## 8. Ludonarrative: diagnóstico

| Elemento | Harmony ou dissonância | Nota |
|---|---|---|
| Ensinar scan/compilação em cena doméstica (beat 1) | Harmony | Mecânica ensinada = ofício do personagem = tema do jogo (Pillar 1/2), sem hiato entre o que se aprende e o que o personagem é |
| Reusar o scan pra achar o recado (beat 3) | Harmony | O jogador resolve como o Gus resolveria: por instrumento, não por sorte ou by-the-numbers de UI |
| Resolução por lógica, sem combate forçado na abertura | Harmony (Pillar 4) | Gus de 11 anos não vira herói de ação na cena que define seu caráter; a tensão é cognitiva/emocional, não de combate |
| Eventual mini-combate de tutorial herdado do rascunho antigo (ver §10) | A verificar | Se mantido, precisa ficar claramente separado da cena de tensão do sumiço, pra não misturar "combate-tutorial mecânico" com "cena de ameaça emocional real"; risco de diluir o peso do beat 2-4 se elas colidirem no mesmo espaço de jogo |

---

## 9. Continuidade com a família Vance

Regra explícita deste esqueleto, reforçando a instrução do criador: **o sumiço é do mentor Brunus, não da família.** A família Vance permanece canonicamente "separada mas funcional" (cf. `project_familia_vance_canonica`, `sinopse.md` §4):

- Gargi (mãe) pode aparecer no beat 1 e, opcionalmente, no beat 5, sem dramatizar a separação dos pais.
- Pyotor (pai) pode estar ausente por rotina normal de médico-cyber itinerante (não é abandono, é ofício, cf. sinopse §4), sem precisar aparecer fisicamente na abertura.
- Nenhum dos dois pais é fridgeado, ferido ou ameaçado nesta abertura. A ameaça recai inteiramente sobre uma figura fora do núcleo familiar (o mentor), preservando a família como base segura (safe base canônica, cf. sinopse §4, ficha da Gargi) à qual o Gus pode, narrativamente, ainda voltar.

---

## 10. Reconciliação com `docs/narrative/arco-principal.md` (Ato 1, Setup)

O documento `arco-principal.md` (canônico, Revisão 1) já contém um rascunho de abertura pré-existente, no bloco "Ato 1: Diagnóstico (setup)", sub-beats "Opening Image", "Tutorial diegético", "Catalyst", "Mãe", "Recrutamento Companion #1", "Foreshadow Sterling", "Foreshadow Dante", "Break into Two". Esse rascunho **precede** a decisão do criador de 2026-07-12 registrada neste documento, e diverge em pontos estruturais importantes:

| Ponto | Rascunho antigo (`arco-principal.md`) | Esqueleto novo (este documento) |
|---|---|---|
| Cena de abertura | Gus soldando upgrade na Matriz Ortodôntica; mãe traz chá, sem palavras | Gus refinando o software do próprio Tavus-Drive (foco em software, não hardware físico) |
| Tutorial | Combate-tutorial contra drone Sterling Corp com "comportamento emergente inesperado" | Tutorial doméstico via scan/compilação nos próprios objetos, sem combate necessariamente |
| Catalyst | Anomalia massiva detectada via Matriz Ortodôntica, sinal da Orla Recursiva, ruído incoerente (pré-anuncia Patch-Zero) | Sumiço do mentor Brunus Vetorial |
| Recrutamento | Companion #1 recrutado ainda dentro do Ato 1 Setup, antes do "Break into Two" | Nenhum companion recrutado na abertura; recrutamento e primeira área ficam no item `MUNDO-TOPOLOGIA`, à parte |
| Papel da mãe | "Mãe pede pra Gus não ir. Não é briga; é cuidado contido." | Preservável, mas a reconectar à ameaça ao Brunus em vez da anomalia genérica |

**Recomendação estrutural (não decisão):** após aprovação deste esqueleto pelo criador, `arco-principal.md` §Ato 1 Setup precisa de uma passada de sincronização (fora do escopo deste documento) para alinhar os sub-beats "Catalyst" e "Recrutamento Companion #1" à nova decisão. Até lá, este documento (`gus-abertura.md`) é a fonte mais recente para a abertura; `arco-principal.md` §Ato 1 Setup fica marcado como defasado nesse trecho específico, sem prejuízo do resto do documento (que segue canônico).

> **RESOLVIDO (2026-07-12):** a sincronização foi APLICADA no `arco-principal.md` + `caua-volt.md` (via `narrative-designer`, verificada; commit `6d51ca1`) conforme as decisões da §13.9. Resíduos posteriores fechados: `comic-reliefs/cena-03-funciona-no-meu-drive.md` e `comic-reliefs/cena-10-nao-e-magia-e-cache.md` verificadas limpas, `comic-reliefs/cena-04-force-push.md` sincronizada; spec do Cauã (vault) verificada limpa; **calibragem do gatilho Dante** = três recrutamentos depois da entrada do Dante, sem contar o retorno do Cauã, ou o fim do último arco do Ato 2, o que vier primeiro, como em `arco-principal.md` § "Foreshadow Dante: timing detalhado" (decisões do líder de 23/12/2026 e 25/12/2026). `arco-principal.md` §Ato 1 deixa de estar defasado.

---

## 11. Itens marcados "a brainstormar depois" (lista consolidada)

1. Conteúdo exato do recado do Brunus (redação final cabe ao `narrative-writer`).
2. Identidade da "força antiga" (fica velada; lore de endgame, ligada a `LORE-ORIGEM-MULTIVERSO`).
3. Primeiro companion e primeira área (item `MUNDO-TOPOLOGIA`, documento à parte).
4. Cena e scripting fino do tutorial (blocking exato, timing, câmera, diálogo final).
5. **RESOLVIDO (01/09/2026):** mecanismo de descoberta do sumiço = opção **C** (decisão do líder, ver §3).
6. Se há ou não beat de despedida com a Gargi no beat 5, e seu conteúdo exato.
7. Suporte físico do recado (papel vs outro meio) e se há puzzle leve para encontrá-lo.
8. Local canônico da botica-laboratório do Brunus em `PLACES.md`: cadastrado em 02/01/2027, 04:27, como "Botica do Brunus", no Núcleo.
9. Ponto exato de payoff das entradas ABERTURA-1 e ABERTURA-3 do foreshadowing tracker (§5) em `arco-principal.md`; o da ABERTURA-2 está decidido (§5; decisões do líder de 23/12/2026).
10. Sincronização formal de `arco-principal.md` §Ato 1 Setup com este esqueleto (§10).

---

## 12. Próximo passo sugerido

Após aprovação deste esqueleto pelo criador (incluindo resolução dos pontos do §11 que forem necessários antes de redigir), o pacote de handoff ao `narrative-writer` deve incluir: os cinco beats fixados, o tom (sombrio contido, sem gore, Pillar 4 intacto), a voz do Brunus já estabelecida em `brunus-vetorial.md`, a disciplina de velado do §5, e a nota de continuidade familiar do §9. Este documento não inclui os parâmetros AEN de handoff porque a redação final ainda depende de decisões pendentes (§11); preencher o pacote de handoff é passo seguinte, não deste documento.

---

## 13. Missão solo de abertura — "O Mistério dos Aparatos" (Distritos Inferiores → Dutos Infernais)

> **Status:** PROPOSTA (decisões do criador 2026-07-12, brainstorm interativo). Esqueleto estrutural; conteúdo fino (falas, layout do puzzle, nome do catador) a brainstormar/redigir depois.
>
> **O que esta seção resolve:** o §6 (Beat 5) e o §0 diziam que "o primeiro companion e a primeira área" ficavam adiados pro item `MUNDO-TOPOLOGIA`. Esta seção **decide** esses dois pontos PARA A ABERTURA: a primeira missão jogável após cruzar o limiar é uma **investigação solo** nos Distritos Inferiores que termina no primeiro companion (**Cauã "Volt"**) nos Dutos Infernais. `MUNDO-TOPOLOGIA` segue dono da topologia macro das 13 áreas; esta seção é só o primeiro fio.
>
> **Filtro de produção (regra dura do criador, `feedback_solo_baixa_infra_escopo`):** dev solo, recursos poucos. Toda peça abaixo foi escolhida por ser **BARATA** de implementar na stack C++23 sobre GlintFx, em 2D — resolvida com **estado de sprite + SFX + diálogo + lógica**, sem animação quadro-a-quadro, partículas, shader custom ou física complexa. Onde uma opção mais cara for escolhida no futuro, ela vira **pedido pra glintfx** na TODO.md (não implementação inline).

### 13.1. Onde entra no fluxo

Encaixa **imediatamente após o Beat 5** (§6): o Gus sai do apartamento Vance, no Núcleo Metropolitano, e desce até os Distritos Inferiores, a vizinhança contígua onde mora o mistério dos aparatos. Não há salto de cena nem gating hard: o mundo abre e a primeira coisa "errada" que o Gus encontra é o mistério dos aparatos dos vizinhos.

### 13.2. Âncora de cenário (canon)

| Elemento | Local canônico | Fonte | Reaproveitamento |
|---|---|---|---|
| Casa do Gus | **Edifício Vance**, apartamento Vance, 6º andar lado leste, Núcleo Metropolitano | `PLACES.md` §5 (linha "Edifício Vance"); `sinopse.md` §4 | 100% dos assets já em produção |
| Bairro do mistério (vizinhança da Doralice) | **Distritos Inferiores** (área-âncora do Vertical Slice; o bairro baixo logo abaixo da Praça da Compilação, que é do Núcleo, decisão do líder de 23/12/2026) | `PLACES.md` §5 (linha "Distritos Inferiores"); `blockout-distritos-inferiores.md`; `environments/01-cidade-cyber-gotica.md` | 100% dos assets já em produção |
| A descida | A boca dos Dutos no Pátio de Sucata, na metade norte dos Distritos Inferiores (decisão do líder de 23/12/2026) → **Dutos Infernais** (subterrâneo industrial-arcano) | `PLACES.md` L26; `environments/04-dutos-infernais.md` | topologia cidade-em-cima → subterrâneo já canônica |
| O aparato (aparato Era 1) | Um pilar menor da mesma obra do **"Pilar Era 1 (canal esculpido)"**, nos níveis de cima dos Dutos; o pilar grande, no quinto nível, fica para uma visita posterior (decisão do líder de 23/12/2026) | `PLACES.md` §5 (linha "Pilar Era 1 (canal esculpido)"), que ainda não registra o pilar menor | cenário-vestígio já previsto |
| Peso temático do Cauã | **Subestação 7** (destruída pelo Sterling, morte de Davi Berenger, Cauã tinha 8) fica nos Dutos | `PLACES.md` §5 (linha "Subestação 7"); `characters/caua-volt.md` | encontrar o Cauã no lar-ferido dele carrega sentido de graça |

O aparato dos Dutos é a **máquina de passagens**, não a fonte da interferência (decisão do líder de 01/01/2027, 16:43, verbatim: "A das passagens (Recomendado)"). Na abertura, o Gus e o Cauã o desligam, e ele fica desligado no Ato 1. O aparato estraga os aparelhos dos vizinhos nos Distritos; como ele faz isso segue aberto. A interferência da dungeon continua lá, como em toda dungeon (`docs/design/mecanicas/save-por-local.md` §2.1).

### 13.3. Espinha da missão (8 passos)

| # | Passo | Pillar / função | Custo de produção |
|---|---|---|---|
| 1 | Gus sai de casa (Edifício Vance, Núcleo Metropolitano) e desce à rua dos Distritos Inferiores pela escada do prédio, em uma tela, com a volta sempre aberta (sozinho, pós-sumiço do Brunus; decisão do líder de 23/12/2026) | Cruza o limiar; continuidade com Beat 5 | BARATO (reuso) |
| 2 | Os **aparatos pessoais dos vizinhos** começam a se comportar "possuídos" (ferramenta que liga sozinha, implante que fala); os adultos acham defeito solto | Pillar 2 (anomalia = bug/vírus); Pillar 4 (o Gus vê o padrão que os adultos não veem) | **BARATO**: cada "possessão" = troca de estado de sprite + SFX + linha de diálogo. Zero VFX |
| 3 | Gus faz **scan + triangulação** com os óculos táticos: cada aparato lido dá um dado (hora, direção do "sinal", tipo de corrupção), e a direção aponta para um marco do bairro, nunca para um ponto cardeal (decisão do líder de 23/12/2026); ele cruza pra deduzir o foco | Pillar 3 (hardware do Gus) + Pillar 4 (lógica); reusa o verbo scan do Beat 1 | **BARATO**: interação com objeto + caderno de pistas no HUD + 1 dedução (escolher a resposta) |
| 4 | O que a trilha revela é área cifrada, `docs/_secret/investigacao-da-abertura-solucao.md` | Raiz do mistério; teia com Ferrovelhos/FIR canon | BARATO (ver §13.4) |
| 5 | O que vem depois da descoberta é área cifrada, no mesmo arquivo. Escala a aposta e amarra no gancho da força antiga (algo grande sob o mundo) | Foreshadow velado (§5); motiva a descida | BARATO (é lore + reação) |
| 6 | Gus **desce aos Dutos**. O que ele acha nos níveis de cima é área cifrada, `docs/_secret/investigacao-da-abertura-solucao.md` (decisão do líder de 23/12/2026). Lá há um **ruído/padrão sutil e não-nomeado** (foreshadow velado do Patch-Zero — ver §13.9), com par visual tão discreto quanto o som, sempre ligado e também não-nomeado (decisão do líder de 23/12/2026; `docs/narrative/characters/patch-zero.md`, canal 2) | Conecta à tecnologia perdida da Era 1 (mundo dos mestres do Codex), velando o segredo grande; planta o Patch-Zero sem nomear | BARATO-MÉDIO: 1 objeto-cenário destacado + 1 linha de Diário/log |
| 7 | **Cauã "Volt"** aparece **hostil** (forasteiro mexendo no lar dele → acha que o Gus causou o defeito) → atrito → resolvem o aparato **juntos** → primeiro companion | Introdução do companion #1 (rivais→amigos); complementaridade lógica+energia | BARATO (diálogo) + o puzzle de §13.5 |
| 8 | **Na saída, juntos:** um **autômato corrompido** (drône de manutenção "possuído" pelo mesmo sinal) bloqueia um **corredor estreito** — o **primeiro combate do jogo, COOPERATIVO** (Gus + Cauã), não solo. **Aviso:** ao saírem pela boca dos Dutos, já no começo do Ato 2, o Gus acha preso na cerca do Pátio de Sucata o bilhete do vilão, assinado só com o selo da Sterling Corp, e esse é o primeiro contato da Sterling com o Gus (decisão do líder de 24/12/2026; `docs/narrative/arco-principal.md`, estrutura de três atos). | Ensina combate no primeiro momento em que ele é narrativamente necessário, já com a party; amarra o combate ao mistério (não à Sterling) | BARATO-MÉDIO: 1 encontro de combate reusando o inimigo-autômato |

### 13.4. A catadora: **Doralice** (NPC novo, trágico-simpático)

- **Nome:** **Doralice** (sobrenome opcional, não fixado; NPC humilde, de nome único; nomear depois se necessário).
- **Perfil:** **Avó catadora dos Distritos Inferiores**, com o monte dela no Pátio de Sucata. Cata peça nos Ferrovelhos pra **sustentar os netos**; o papel dela no mistério é área cifrada, `docs/_secret/investigacao-da-abertura-solucao.md`.
- **Função:** humaniza o custo do mistério (não é vilã — é gente comum ganhando a vida, coerente com a axiologia canônica) e eleva o peso (uma família depende dela); é o espelho que revela a **empatia** do Gus (11 anos, analítico mas gentil — não humilha a coitada, resolve o problema). Subverte a expectativa de "catador = homem velho".
- **Custo:** BARATO — 1 NPC + diálogo. Sem arco de vilão, sem sistema de confronto.
- **Registro:** cadastrada em `CHARS.md` (NPCs).
- **Reaparição (respondido em 01/01/2027, 22:02):** volta ao próprio monte, no pátio de sucata dos Distritos, pelo resto do jogo.
- **[A BRAINSTORMAR]:** sobrenome (se algum dia precisar).

### 13.5. O puzzle-clímax: roteamento de energia (Gus + Cauã)

- **Premissa diegética:** o aparato da Era 1 transmite porque a energia flui por um **caminho corrompido** dentro dele.
- **Loop cooperativo:** o **Gus LÊ** (scan) a topologia do circuito; como os dois resolvem é área cifrada, `docs/_secret/dungeons/dutos-aparato-tres-circuitos-solucao.md`; o **Cauã é a corrente**. Complementaridade literal: um pensa, o outro executa a descarga.
- **Formato: cadeia de 3 sub-circuitos (escalada tutorial).** Três mini-circuitos em sequência, cada um introduzindo UMA regra nova:
  1. **Ordem**: o scan revela a topologia do circuito, quais nós existem e como estão ligados; a sequência é o jogador quem acha, sem o jogo apontá-la.
  2. **Evitar o nó corrompido**: a regra nova é um nó corrompido no circuito; a solução é área cifrada, `docs/_secret/dungeons/dutos-aparato-tres-circuitos-solucao.md`.
  3. **Redirecionar**: a regra nova é redirecionar a corrente; a solução é área cifrada, no mesmo arquivo.
  A escalada ensina por fazer e culmina no desligamento do aparato.
- **Encaixe de pilares:** puro Pillar 1/2 (magia = circuito/script compilado); ensina, na prática, a fantasia de party (lógica + força/energia) no primeiro grande momento de gameplay cooperativo.
- **Custo:** **BARATO-MÉDIO** — 3 telas pequenas de nós/switches com estados on/off + som; o "raio" do Cauã pode ser um **highlight/linha simples**, sem partícula nem shader. Sem combate.
- **Gancho de conteúdo velado (opcional, barato):** área cifrada, `docs/_secret/dungeons/dutos-aparato-tres-circuitos-solucao.md`.
- **[A BRAINSTORMAR]:** layout exato de cada sub-circuito, número de nós por tela.

### 13.5b. Aparência do fragmento e do aparato (spec de arte barata)

- **Estética: "pedra com veios tecno" (híbrido).** Um **ashlar** de pedra lavrada **atravessado por veios metálicos/cristal** que acendem — a Era 1 onde a **cantaria e o circuito eram a mesma coisa** (pedra sagrada = máquina). Sintetiza os dois pilares (magia + tecnologia) num objeto só.
- **Fragmento:** um caco pequeno dessa pedra-veio, com cripto-glifos gravados; vela o conjunto arquitetural-ritual do projeto (ashlar/cripto-glifo).
- **Aparato da Era 1:** um pilar menor da mesma obra do **Pilar Era 1 (canal esculpido)**, nos níveis de cima dos Dutos (decisão do líder de 23/12/2026): o mesmo material em escala de console/pilar, com os veios formando o "circuito" que o puzzle percorre.
- **Custo:** BARATO-MÉDIO — sprite um pouco mais detalhado (pedra + veios) + 1 pulse de brilho de 2 frames. Zero partícula/shader.

### 13.6. Introdução do Cauã (rivais → amigos)

- **Primeiro contato hostil:** o Cauã vê um forasteiro dos setores de cima mexendo no território/lar dele (os Dutos são da Pythia) e presume que o Gus **causou** o defeito. Começam em atrito.
- **Virada:** o respeito nasce de **resolverem o aparato juntos** (o puzzle de §13.5). Nenhum resgate — o Cauã não é passivo; ele é metade da solução.
- **Contra-argumento considerado e descartado:** "Gus resgata o Cauã" foi rejeitado por pôr um Striker durão em posição passiva logo na entrada, contradizendo o caráter dele.
- **Subestação 7 (tragédia do Cauã): velada, só no ambiente.** O jogador **passa pelos destroços** da Subestação 7 nos Dutos (environmental storytelling) e o Cauã **reage mal ao lugar** — mas **nada é explicado** no 1º encontro. Planta a semente do backstory sem gastar o payoff cedo e respeita o pacing rivais→amigos (não é hora de intimidade). Custo BARATO: cenário (destroços já são canon, `PLACES.md` §5, linha "Subestação 7") + 1 reação de diálogo. Foreshadow que paga depois, quando a relação com o Cauã amadurecer.

### 13.7. Fios abertos desta seção (consolidado)

Resolvidos em 2026-07-12: catadora = **Doralice** (§13.4, cadastrada em `CHARS.md`); puzzle = **cadeia de 3 sub-circuitos** (§13.5); fragmento/aparato = **pedra com veios tecno** (§13.5b); Subestação 7 = **velada, só no ambiente** (§13.6); 1º combate = **autômato corrompido cooperativo na saída** (passo 8); reconciliação com `arco-principal.md` = **decidida** (§13.9).

Restam:

1. Layout exato de cada um dos 3 sub-circuitos e nº de nós por tela (§13.5).
2. Falas (redação final via `narrative-writer` em handoff; aqui só estrutura).
3. Sincronizar com o item `MUNDO-TOPOLOGIA-AREAS` (esta missão é a primeira "aresta" concreta das 13 áreas).

### 13.9. Reconciliação com `arco-principal.md` §Ato 1 — decisões do criador (2026-07-12)

Após a proposta do `narrative-designer`, o criador decidiu os pontos de reconciliação. A APLICAÇÃO no `arco-principal.md` + `characters/caua-volt.md` é handoff de execução ao `narrative-designer` (não altera o que está fixado abaixo):

| Ponto | Decisão | Efeito |
|---|---|---|
| **Recrutamento do Cauã** (colidia com o "Arco Cauã" do Ato 2) | O Cauã é recrutado na abertura (esta missão). O antigo "Arco Cauã" do Ato 2 vira **quest de aprofundamento** (retorno aos Dutos: disputa de facção dos runners + laboratório FIR + **payoff da Subestação 7**). O conjuro **Pulso EM Concêntrico** o Cauã aprende no meio da aventura, na volta aos Dutos (decisão do líder de 01/01/2027, 16:32, verbatim: "No meio (Recomendado)") | Aproveita o conteúdo já escrito; dá lar ao payoff velado da Subestação 7 (§13.6); Ato 2 mantém 6 slots (5 recrutamentos + 1 aprofundamento) |
| **Foreshadow do Patch-Zero** (era o Catalyst antigo) | Vai **pra dentro desta missão**: um ruído/padrão sutil e **não-nomeado** no aparato Era 1 (passo 6). **Distinto** do gancho da "força antiga" (Patch-Zero ≠ segredo de origem — não fundir) | Preserva o "double hook" sem embaralhar canon; custo baixo (1 linha de Diário/log) |
| **Combate-tutorial do drone Sterling** | Reflavorado: **não é Sterling**, é um **autômato corrompido pelo aparato**, e aparece **na saída, como 1º combate COOPERATIVO** Gus+Cauã (passo 8) | Resolve "sem combate solo na abertura"; amarra o combate ao mistério; não reintroduz a Sterling cedo |
| **Foreshadow Sterling** | **Adiado pro Ato 2** (primeira visita ao Setor Mirage, Arco Iara) | Preserva a associação Sterling↔Setor Mirage; Ato 1 abre mão do antagonista-onipresente-desde-cedo. **Aviso:** o bilhete do vilão, que o Gus acha ao sair desta missão, já no começo do Ato 2, é o primeiro contato da Sterling, só com o selo da Sterling Corp e sem o rosto dele (decisão do líder de 24/12/2026; `docs/narrative/arco-principal.md`, estrutura de três atos). |
| **Escolha do companion #1** (branching foldback #1) | **Removida** (Cauã é fixo como #1) — consequência aceita da decisão da abertura | Rejogabilidade de ordem passa a valer só pros 5 companions restantes (#2-6); a tabela de branching foldback do `arco-principal.md` perde/reescreve o ponto #1 |

**Handoff de execução ao `narrative-designer`** (aplicar, não redecidir): editar `arco-principal.md` §Ato 1 Setup (Opening Image → software; Tutorial → doméstico sem combate; Catalyst → sumiço do Brunus; Recrutamento #1 → Cauã via esta missão; mover foreshadow Sterling pro Ato 2; reescrever o "Arco Cauã" do Ato 2 como aprofundamento; recalcular o "50%" do foreshadow Dante sobre a nova base; reancorar o conjuro Pulso EM e a cena "Não é magia, é cache" no retorno) e `characters/caua-volt.md` (reescrever a tabela Story Circle pro novo recrutamento na abertura + retorno de aprofundamento). ZERO em-dash, segredo de origem velado, sem push.

---

**Última revisão:** 01/01/2027, 16:32 e 16:43: o aparato dos Dutos é a máquina de passagens, desligada no Ato 1 (§13.2), e o Pulso EM Concêntrico é aprendido no meio da aventura, na volta aos Dutos (§13.9), pelas decisões do líder de 01/01/2027. Revisão anterior: 30/12/2026: o Gus sai para procurar o Brunus sem hesitar (§6), pela decisão do líder de 30/12/2026. Revisão anterior: 26/12/2026: o hardware que o Gus usa no corpo na cena do quarto (§2, environmental storytelling), todo vestível e criado por ele, com a antena no lado esquerdo da cabeça, o Tavus-Drive como mini computador no antebraço esquerdo sobre a placa Lemon-Gama e só o aparelho dentário fixo, pelas decisões do líder de 26/12/2026 sobre os gadgets.
