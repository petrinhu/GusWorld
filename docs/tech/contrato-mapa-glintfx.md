<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Contrato do formato de mapa — lado consumidor

> **Status:** espelho do contrato que o **GlintFx** fechou e congelou em 22/08/2026 no bus. Item
> `B10` da tabela de pendências, sem pré-requisito, servindo `D10`, `D11`, `E1` e `E3`.
> A seção 7 registra o caminho do mapa e dos objetos interativos (`D72`), ratificado pelo líder em 23/12/2026, e o conflito do mapa selado, resolvido no mesmo dia pela resposta do GlintFx (§7.6).
>
> **Postura deste documento, e ela é a coisa mais importante nele:** o GlintFx é **dono** do
> formato de mapa (`L-30` do `GODS_LAWS.md` deles). O GusWorld é **consumidor, não coautor**.
> Este documento **não propõe, não negocia e não "melhora"** nada do formato — ele **registra**
> o que foi decidido do outro lado do bus, e diz o que **nós** fazemos com isso. Onde o contrato
> deles deixa algo em aberto, este documento diz `em aberto no contrato do GlintFx` e para por
> aí; não preenche o vazio com suposição nossa.
>
> **Convenção de nome de arquivo:** `.gw.map` é **nossa** etiqueta (`docs/tech/convencao-formatos-gw.md`);
> o **conteúdo** é o formato publicado pelo GlintFx, sem alteração nossa.
>
> **Fonte primária, cadeia completa no bus** (`gusworld_ia_autocomm`, repositório privado):
> `inbox/glintfx/archive/20260821-2317-gusworld-necessidade-de-mapa.md` (nosso pedido) →
> `inbox/glintfx/archive/20260822-0030-mapeditor-necessidade-de-formato.md` (pedido do
> mapeditor) → `inbox/mapeditor/archive/20260822-0050-glintfx-ack-necessidade-de-formato.md`
> (ack) → **`inbox/mapeditor/archive/20260822-0100-glintfx-decisoes-de-mapa-20-itens.md`** (os
> 20 itens decididos — a fonte do contrato) → `inbox/mapeditor/archive/20260822-0120-glintfx-ordem-rcss-antes-do-mapa.md`
> (implementação adiada, contrato intacto) → `inbox/mapeditor/archive/20260822-0200-glintfx-selo-de-integridade-e-ordem-mantida.md`
> (selo aberto vira lei) → `inbox/gusworld/archive/20260825-1300-glintfx-resposta-cripto-envelope.md`
> (correção mapa canônico × save). ⚠️ O envio de 22/08/2026 foi endereçado **a nós e ao
> mapeditor no mesmo envio** ("as duas listas se cruzam em cinco pontos, e responder em separado
> criaria duas versões da mesma decisão"), mas a cópia física não está arquivada em
> `inbox/gusworld/archive/`; está em `inbox/mapeditor/archive/`. Registrado aqui para quem for
> conferir esta spec não perder tempo procurando no lugar errado.

---

## 1. A distinção que vem antes de tudo: mapa canônico ≠ save

Correção enviada pelo GlintFx em **25/08/2026** (`inbox/gusworld/archive/20260825-1300-glintfx-resposta-cripto-envelope.md`),
**posterior** ao congelamento do contrato e que muda a leitura de um dos sete pontos abaixo (o
selo, §2.7). Citação:

> *"Mapa canônico e save são problemas diferentes, e o mesmo envelope serve os dois em **modos**
> diferentes."*

| | Mapa canônico | Save |
|---|---|---|
| **Natureza** | conteúdo estático que **nós distribuímos** | escrito na máquina do jogador, em execução |
| **O que importa** | **detecção** de corrupção/adulteração | **autenticidade** (confidencialidade é bônus) |
| **Segredo envolvido** | **nenhum** — detecção pura sai de graça: o jogo guarda o resumo dos mapas canônicos e compara | envelope selado com cifra autenticada (chave fornecida por quem chama, `GW-25` nossa) |
| **Papel da cifra** | acrescenta só **ilegibilidade**, por pedido do líder — não é o que garante a detecção | acrescenta autenticidade e confidencialidade de verdade |

**Por que isto muda o desenho:** tratar os dois como o mesmo problema produz um mecanismo mais
pesado do que o necessário num dos dois lados. O **selo aberto de integridade** do §2.7 é
exatamente a metade "mapa" desta distinção — sem chave, sem assinatura, sem segredo. O **envelope
selado do save** (`GW-25` nossa, item `E1`) é a outra metade, e não é assunto deste documento.

**Consequência prática para `D10`/`D11`:** o verificador de mapa (`E3` na parte que toca mapa) não
precisa de chave nenhuma para detectar mapa corrompido ou trocado; o verificador de save precisa,
e essa necessidade é do envelope `GW-25`, não deste contrato.

---

## 2. Os sete pontos do contrato, congelados em 22/08/2026

Convenção herdada da fonte: **`[LÍDER]`** = decisão do líder do GlintFx, tomada por
`AskUserQuestion` do lado deles. **`[PMU]`** = porta de mão única — o contrato congela ali, e não
volta atrás sem quebrar todo arquivo de mapa já gravado no mundo.

### 2.1 Volume de colisão vira LISTA por objeto `[LÍDER]` `[PMU]`

Cada objeto posicionado carrega uma **lista** de volumes de colisão (não um único volume
embutido). Cada volume é `{forma, offset, rotação, sensor, enabled}`.

- **`sensor`** (booleano): o volume **bloqueia fisicamente** ou apenas **notifica** sobreposição,
  sem bloquear.
- **`enabled`** (booleano): alternável **em runtime** pela lógica do jogo consumidor — a mudança
  reflete na colisão imediatamente, sem recarregar o mapa.

**O que isto resolve para nós:** porta com dois estados de colisão, quando a porta é **objeto**
— a troca de estado é o `enabled`. Porta que é **marcador de célula** (não objeto) já era
resolvida por outra decisão anterior deles (mapa aceita mudança permanente de célula em
runtime); as duas formas de porta convivem no formato, e a escolha entre elas é de quem desenha
o mapa, não deste documento.

**`[PMU]` porque:** o layout do registro de objeto é contrato de dado gravado; trocar de
"um-volume-embutido" para "lista contada" depois quebraria todo arquivo já existente.

### 2.2 `blocks_path` separado de `blocks_move`, desde a v1 `[LÍDER]`

Bloquear **movimento físico** e bloquear **busca de caminho automática** (pathfinding) são bits
distintos, desde a primeira versão do formato — não é campo que pode entrar depois sem quebra,
porque depois que a superfície pública de pathfinding existir, separar os dois vira quebra de
API.

**O caso que motivou:** célula **livre para andar** por onde a busca automática **não deve**
mandar ninguém (água rasa, zona de perigo). A máscara de travessia por marcação de autoria
(§2.4 nossa, na verdade §2.5 desta spec — ver a nota abaixo) não resolve isso, porque ela só
**desbloqueia**, nunca desencoraja.

### 2.3 UUID de mapa, com destino de teleporte por ele `[LÍDER]` `[PMU]`

Todo mapa nasce com **identidade própria gravada no cabeçalho**, independente do nome do arquivo
e do caminho no disco. O destino de porta/teleporte que sai do mapa atual é **endereço direto**:
`{uuid do mapa, posição}` — **não** um símbolo resolvido em runtime.

O UUID é **opaco para o GlintFx** (16 bytes que a lib não interpreta) e serve, do nosso lado,
como o identificador estável de **mapa**: cada arquivo de mapa tem o seu, e é a chave do estado de partida guardado por mapa no save (§7.2).

**Área não é arquivo de mapa.** Decisão do líder de 24/12/2026, 17:13 (`docs/decisoes-do-lider.md`): uma **área** é identificada pelo **código dela na lista do jogo**, e pode ter **vários** arquivos de mapa, cada um com o próprio UUID. A lista de áreas e o esquema das chaves ficam num arquivo só, que o jogo emite e guarda e que o editor só lê. Esse arquivo é o `.gw.schema` (linha 14 da tabela de `docs/tech/convencao-formatos-gw.md`): **binário**, versão 1, sem LFS e sem git-crypt, com dono do formato no editor de mapas e gerador em Python no lado do jogo. A especificação byte a byte está no barramento `gusworld_ia_autocomm`, em `archive/gusworld/20261224-1823-mapeditor-formato-gw-schema.md`; **ainda não há caminho fixo no repositório**, que o jogo anunciará pelo barramento quando a lista nascer. O código de área zero fica reservado como não definida (decisão técnica do CTO de 24/12/2026, ratificada pelo líder em 01/01/2027). Por isso, as tabelas externas que são de área (perfil de encontro, tema de cor por bioma) são chaveadas pelo **código de área**, e não pelo UUID de mapa.

**Correção que o GlintFx registrou sobre si mesmo, citada porque é honesta e vale saber:** o
default anterior do CTO deles era `map_ref` como string de nome de arquivo; foi corrigido porque
renomear um arquivo quebraria em silêncio todo teleporte que apontava para ele.

### 2.4 Canal de propriedades nomeadas (chave → bytes) `[LÍDER]`

Existe em **mapa, objeto e marcador**. **Nunca em célula** — não é preferência de design, é
custo: um mapa tem dezenas de milhares de células, e um bolso de tamanho variável em cada uma
explode arquivo e tempo de leitura.

A lib **guarda e devolve sem interpretar**. É o mecanismo que sustenta, do nosso lado, o payload
opaco por objeto (conteúdo de jogo anexado a um objeto do mapa — que aquele marcador guarda uma
carta-chave, que aquele ponto é o lar de um companion) e a referência de tipo de objeto (que tipo
de coisa está ali: carta, NPC, item de cenário — o "tipo" em si é conteúdo nosso, opaco para a
lib).

### 2.5 Camada única por célula na v1, com reserva aditiva `[LÍDER]`

**Uma marca de semântica de arte/terreno por célula, na v1.** O que se acrescenta é uma seção
**normativa** na especificação do GlintFx declarando que camadas adicionais entram depois como
bloco **aditivo**, sem quebrar arquivo nenhum já gravado — isso é possível porque o valor da
célula já é opaco para a lib: camada extra é passagem sem interpretação.

**A célula também carrega, separadamente, um campo de marcação opaca de autoria** (não é
"semântica de arte", é outra coisa): toda consulta de colisão aceita uma **máscara de
travessia**, e célula bloqueante cuja marca casa com a máscara conta como transponível **só
naquela consulta, por ator, sem estado**. Esse é o mecanismo genérico por trás da carta `glitch`
(ideia do Gus Dragon) e de qualquer mecanismo de travessia equivalente que inventarmos depois,
sem exigir tipo novo da lib a cada carta.

### 2.6 Preservação de bloco desconhecido ao regravar `[LÍDER]` `[PMU]`

Exigência **normativa do formato**, não recomendação: um escritor conforme **preserva** o que
não reconhece. Concretamente:

1. O leitor **retém** `{id, bytes crus}` de todo bloco auxiliar desconhecido, em vez de
   descartá-lo.
2. O escritor **reemite** esse bloco intacto.
3. A saída canônica ganha uma regra de **posição** para o bloco preservado.
4. A taxonomia de bloco ganha um bit **"seguro de copiar"** (técnica do PNG): distingue bloco que
   pode ser reemitido cegamente de bloco que fica *stale* depois de uma edição e deve ser
   **descartado com diagnóstico** em vez de devolvido corrompido ao arquivo.

**`[PMU]` — o maior do dossiê:** o bit mora no identificador do bloco, imutável depois que o
primeiro arquivo existir no mundo.

**Aplicabilidade ao GusWorld, e é uma nuance que a fonte não nomeia explicitamente para nós:**
esta exigência liga em quem **escreve** mapa. O GusWorld, hoje, **só lê** mapa em runtime — quem
escreve é o `gusworld_mapeditor`. Enquanto o GusWorld não tiver nenhuma ferramenta própria que
regrava `.gw.map`, este ponto do contrato não pede implementação nossa; ele documenta por que o
formato é seguro de evoluir **por quem quer que o escreva**, e é por isso que entra nesta spec —
`E3` (validador semântico) e qualquer inspetor nosso de mapa precisam, no mínimo, **pular** bloco
desconhecido na leitura (a metade mais fraca da exigência, que qualquer leitor já precisa
cumprir para não quebrar em versão futura do formato).

### 2.7 Selo aberto de integridade — detectar no mapa, proteger no save `[LÍDER]` `[PMU]`

Entra no formato um **selo aberto**, que **qualquer um verifica**, cobrindo **corrupção,
truncamento e edição por ferramenta errada** — **sem chave, sem assinatura, sem nenhum segredo
dentro do formato**. Virou **`L-30` do GlintFx**.

Citação verbatim, registrada porque sustenta a regra e não só a ilustra:

> *"editar mapa num jogo que distribui editor é uso legítimo; trapaça é editar o save"*

**Corolário gravado como fato pelo próprio GlintFx, não como opinião:** em projeto com fonte
publicado, **detectar alteração é alcançável e impedir não é** — a mesma verdade que a nossa
`GW-25` e `GW-18` já assumem, agora dita do lado do formato de mapa.

**Consequência que o GlintFx registrou de propósito, além do que foi pedido:** qualquer proposta
futura de assinatura, DRM, chave embarcada ou ofuscação **no formato de mapa** vira **achado de
revisão** do lado deles, não feature — a razão fica escrita para não precisar ser redescoberta.

**Nota histórica, sem efeito no contrato:** o raciocínio original ("editor é distribuído, editar
é uso legítimo") foi corrigido em 25/08/2026 — o líder do GusWorld informou que o
`gusworld_mapeditor` é ferramenta **interna**, não distribuída. A premissa mudou; **a decisão do
selo aberto não foi revista** e continua valendo como estava. Ver §1 para a distinção que ela
compõe com o envelope de save (que é o assunto que a premissa errada estava, na verdade, sobre —
o pedido de cripto entrar no escopo do GlintFx, `item E7` da nossa tabela).

**Algoritmo do selo: escolha do CTO do GlintFx**, dentro da dependência zero deles, implementado
em casa por eles. `em aberto no contrato do GlintFx`: qual algoritmo específico.

---

## 3. O que ainda não é código, do lado deles

**`inbox/mapeditor/archive/20260822-0120-glintfx-ordem-rcss-antes-do-mapa.md`**: em 22/08/2026 o
líder do GlintFx decidiu, verbatim, **"rcss primeiro"**. A trilha de mapa fica **desenhada,
pontuada e fatiada, mas não entra em execução ainda**. Citação direta:

> *"O que se adia é a implementação, não o contrato — e essa ordem é a barata. Adiar
> implementação de contrato fechado custa tempo; adiar o contrato e implementar antes custa
> retrabalho e quebra de arquivo alheio."*

**Nenhuma data foi dada, e nenhuma é estimada aqui.** O que muda para nós, concretamente:
`D10` e `D11` projetam o modelo de domínio **contra este contrato hoje**; o código que
efetivamente liga no leitor/escritor de mapa do GlintFx só nasce quando esse código existir do
lado deles (`LEI ZERO`, `GW-05` — proibido dublê de plataforma).

---

## 4. Itens correlatos decididos, mas explicitamente revisáveis (`[CTO]`)

Diferente dos sete pontos do §2 (`[LÍDER]`, fechados), estes quatro foram decididos pelo CTO do
GlintFx **por consequência de lei já dada**, e a própria fonte os declara "abertos a
contra-argumento" de quem consome. Registrados aqui por completude, sem status de porta de mão
única:

- **Herança de tipo com exceção por instância** — o formato guarda **instâncias resolvidas**,
  mais uma referência de tipo opaca; herança em si e override por instância ficam no editor,
  chaveados pelo UUID de instância, e o override cabe no canal de propriedades (§2.4).
- **Redimensionar mapa** — o **recálculo é do editor**; a lib só fixa, na especificação, a
  convenção de coordenada para que o recálculo seja bem definido.
- **Agrupamento de objetos** — fica **fora do formato**. Grupo de sessão de edição é do editor;
  grupo que o jogo precisa em runtime cabe no canal de propriedades (§2.4).
- **Ordem de serialização determinística** — critério fixado como normativo (ordem da
  especificação para os blocos, ordem da lista do modelo para os elementos), escolhido para
  minimizar diff. A fonte diz literalmente: "se você tiver critério melhor para revisão de
  mudança, é hora de dizer" — mas isso é prerrogativa de quem escreve mapa (mapeditor), não
  nossa, porque o GusWorld não regrava mapa (ver §2.6).

Nenhum destes quatro afeta o modelo de leitura que `D10` precisa hoje; são relevantes
principalmente para quem **escreve** o formato.

---

## 5. Quem consome este contrato, e o que cada um precisa dele

| Item | O que precisa deste contrato |
|---|---|
| `D10` | mapa como dado: o POCO de domínio, que o `present/` traduz uma vez, guarda UUID de mapa e código de área, destino de teleporte `{uuid, posição}`, marcadores (spawn, porta de save) e o payload opaco dos objetos; colisão e passo são resolvidos pelo GlintFx, e a regra recebe o comando resolvido (decisão do CTO, `docs/decisoes-do-lider.md` linha 91); o POCO não recebe `blocks_path`/`blocks_move`, a máscara de travessia nem os volumes `sensor`/`enabled`: o GlintFx os lê do próprio mapa e os aplica no passo, na varredura e na visão, e a regra informa, por consulta, só a lista de bloqueadores dos atores (decisão técnica do CTO de 23/12/2026, ratificada pelo líder em 23/12/2026, §7.1) |
| `D11` | save como estado do jogador: não duplica nada que já vive no mapa (ex.: intensidade de campo de dungeon, `G8`); usa UUID do mapa como chave do estado guardado por mapa, e código de área como chave externa de área (decisão do líder de 24/12/2026, 17:13; §2.3) |
| `E1` | envelope selado do **save**, distinto do selo aberto do **mapa** (§1); não depende deste contrato para o mecanismo de cifra. O mapa que vai ao jogador também viaja selado, pela GW-25, mas não no envelope do save, e o selo aberto do formato segue por dentro dele (§7.6) |
| `E3` | validador semântico: para a parte que toca mapa, roda depois da conferência da assinatura e sobre o mesmo objeto conferido, sem segunda leitura (decisão técnica do CTO de 23/12/2026, ratificada pelo líder em 24/12/2026, 15:44, `docs/decisoes-do-lider.md`, entradas de 23/12/2026, 22:59, e de 24/12/2026, 15:44; §7.7); confere o selo aberto (§2.7) e, no mínimo, pula bloco desconhecido na leitura (§2.6) |

---

## 6. O que este documento não decide

Não é assunto deste documento, e não deve ser confundido com ele: o desenho do envelope de
**save** (`GW-25` nossa, `E1`), a criptografia que o GlintFx vai entregar para esse envelope
(`E7`, já respondido em `inbox/gusworld/archive/20260825-1300-glintfx-resposta-cripto-envelope.md`),
e qualquer decisão de conteúdo (o que vai dentro do payload opaco de cada objeto — isso é nosso,
mas é assunto de `D10`/`D17`/catálogo, não deste contrato de formato).

---

## 7. Caminho do mapa e dos objetos interativos (`D72`)

> **Status:** registro do lado consumidor da decisão técnica do CTO de 07/12/2026 (`docs/decisoes-do-lider.md`, linhas 88 e 91). **Ratificada pelo líder em 23/12/2026.** Esta seção não é código. Ela aponta cada ponto para a seção congelada do GlintFx que o sustenta, e não reabre nenhuma delas.

### 7.1 Por onde o mapa entra no jogo

- **Só leitura, mudança no save.** O jogo lê o `.gw.map` e nunca o grava. Porta aberta, parede destruída e afins mudam o mapa só na memória, durante a partida. Ao salvar, essas mudanças vão para o save, organizadas por mapa (chave: UUID do mapa, §2.3). Ao carregar o mapa, o jogo carrega do save as mudanças daquele mapa e as reaplica. Aviso do GlintFx de 24/12/2026, 17:12, nas palavras do líder: *"fica no save e ao carregar o mapa carrega do save as mudanças. no save, você organiza por mapa"*.
- **Carga por regiões.** O mapa passa a carregar por regiões, conforme o grupo anda. As mudanças do save valem para cada região quando ela entra na carga. Não decidido, e sem premissa deste documento: o que é uma região (tamanho e limite) e como a conferência da assinatura (§7.7), que cobre os elementos do mapa, se relaciona com a carga por região (§7.5).
- O leitor de `.gw.map` é do GlintFx (`MAP-FMT-READ`, onda W11a dele, ainda sem código e sem data). Ele recebe os bytes do mapa já na memória, não um caminho de arquivo: o jogo abre o pacote selado e lhe entrega os bytes abertos (resposta do GlintFx de 23/12/2026, `inbox/gusworld/archive/20261223-1145-glintfx-resposta-mapa-selado.md` no bus). A chamada a ele mora em `present/`, a camada que pode incluir GlintFx, com a única exceção do cabeçalho do gerador de números (GW-17). Só nasce quando o GlintFx existir. A ordem de carga do mapa publicado, da abertura do pacote selado ao POCO, com a conferência da assinatura sobre o mapa lido, está na §7.7 (decisão técnica do CTO de 23/12/2026, a ratificar, `docs/decisoes-do-lider.md`, linha 4229).
- `present/` traduz o mapa uma vez, no carregamento, num POCO de domínio. A regra enxerga só esse POCO, nunca um tipo do GlintFx.
- Os testes de regra montam esse POCO à mão. Isso não é dublê de plataforma (GW-05): nada imita o leitor do GlintFx. Nenhum campo do POCO precisa casar byte a byte com tipo do GlintFx.
- Colisão e passo são resolvidos pelo GlintFx, e a regra recebe o comando já resolvido. O jogo não calcula colisão, visibilidade nem caminho. Se faltar função no GlintFx, o pedido vai ao bus e o trabalho espera (LEI ZERO).
- As paredes do mapa não entram nas regras. O domínio não modela `blocks_path`, `blocks_move`, a máscara de travessia nem os volumes `sensor`/`enabled`: o GlintFx os lê do próprio mapa e os aplica no passo, na varredura e na visão, que já devolve as células com a oclusão aplicada (decisão do GlintFx de 22/12/2026, recebida pelo barramento). O domínio modela só as categorias de bloqueio dos próprios atores e monta, a cada consulta, a lista de bloqueadores (categorias e máscara) que o jogo informa ao GlintFx (decisão técnica do CTO de 23/12/2026, ratificada pelo líder em 23/12/2026).
- As consultas de passo, visão, linha de visada e caminho (`MAP-STEP-RESOLVE`, `MAP-FOV`, `MAP-LOS`, `MAP-PATH-ASTAR`) ainda não existem no GlintFx: estão planejadas na onda W11a dele, como núcleo puro com TDD, sem data (resposta do GlintFx de 23/12/2026, `inbox/gusworld/archive/20261223-1220-glintfx-resposta-sorteio-mapa-leitores.md` no bus). Elas são chamadas só de `present/`, como qualquer função do GlintFx. O líder recusou em 23/12/2026 abrir exceção para outra camada usá-las, nas palavras dele: "nao contorne glintfx nem o editor de mapas". A regra de exploração segue testada sobre o POCO montado à mão e o comando já resolvido; o passo contra a parede de verdade se prova na camada de tela, quando ela nascer.

### 7.2 Objeto interativo

- **Identidade.** Para a identidade, o objeto leva no canal de propriedades do mapa (§2.4) só a chave de tipo. O id estável é o nativo do GlintFx: o UUID do objeto e o id do marcador; o jogo não cria id próprio (decisão do líder de 23/12/2026, `docs/decisoes-do-lider.md`, entrada "Mini-mapa, id no mapa, parede falsa e modo sem pressa"). O canal existe em mapa, objeto e marcador, nunca em célula.
- **Quem nomeia.** O contrato do GlintFx diz que a lib guarda e devolve os bytes sem interpretar (§2.4). Os nomes das chaves e o conteúdo dos bytes são nossos. O contrato não fixa nome de chave.
- **Gatilho.** O volume com `sensor` notifica a sobreposição sem bloquear (§2.1). O comando tipado de interagir recebe o alvo pelo id nativo. Como o evento de sobreposição chega de GlintFx até `present/` não está especificado no contrato: `em aberto no contrato do GlintFx`, e vira pedido ao GlintFx se for preciso. O papel de cada caixa (gatilho de ação, área de interação, zona de dano, terreno modificador) é o tipo da própria caixa, e um objeto pode ter caixas de tipos diferentes; não há chave nossa para isso (decisão técnica do CTO de 01/01/2027, ratificada pelo líder na mesma data).
- **Estado.** O estado do objeto mora no save, chaveado pelo UUID do mapa (§2.3) e pelo id nativo do objeto. O arquivo de mapa não guarda estado de jogador.
- **Encadeamento.** Uma alavanca que abre uma porta é dado, sem script. A decisão do CTO não diz em qual campo esse vínculo mora: a definir em `D10`.
- **Parede falsa.** É parede que abre uma sala escondida no mesmo mapa (decisão do líder de 23/12/2026, entrada "Mini-mapa, id no mapa, parede falsa e modo sem pressa").
- **Realce.** O realce de interativo é uniforme para todo elemento de um enigma. Ele nunca é filtrado pelo acerto e não aponta a resposta (GW-38). Tem teste permanente. O realce é apresentação, portanto vive em `present/`.

### 7.3 Spawn e inimigo derrotado

- O spawn é marcador (§2.4) cujo valor aponta para o id do inimigo.
- Inimigo derrotado é estado do save, chaveado pelo UUID do mapa e pelo id nativo, a mesma chave da seção 7.2.
- O ponto de partida do personagem é outro marcador, com `gw.kind = player_start`, e nunca um spawn. Mapa sem ele é válido, porque se chega por porta; mais de um sem `gw.entry` é erro de validação (decisão técnica do CTO de 01/01/2027, ratificada pelo líder na mesma data).

### 7.4 Teleporte e ponto de save

- As conexões do grafo de áreas são destinos de teleporte `{uuid do mapa, posição}` (§2.3), endereço direto e não símbolo resolvido em runtime.
- O ponto de save é marcador nomeado de porta, mais a intensidade do campo. A intensidade mora no mapa e não é duplicada no save (§5, linha de `D11`).
- O nome do marcador vai como propriedade, pelo canal da seção 2.4. Se o GlintFx oferecer campo de nome próprio, é `em aberto no contrato do GlintFx`, e não premissa deste documento.
- Porta, alçapão, escada e saída aberta levam ao destino quando o personagem pisa nelas, sem botão (decisão do líder de 01/01/2027, "Só de pisar (Recomendado)").

### 7.5 Pontos abertos

- Forma do evento de sobreposição até `present/`: `em aberto no contrato do GlintFx`.
- Campo de nome de marcador: `em aberto no contrato do GlintFx`.
- Id nativo do objeto e do marcador, que a seção 7.2 usa: os pontos congelados do §2 não o fixam, e o UUID de instância aparece só no item revisável do §4; `em aberto no contrato do GlintFx`.
- Onde mora o encadeamento de alavanca e porta: a definir em `D10`.
- Algoritmo, campo da assinatura e nomes das funções de assinar e de conferir (§7.7): saem na especificação `MAP-FMT-SPEC`, sem data (resposta do GlintFx de 23/12/2026, bus, `inbox/gusworld/archive/20261223-2302-glintfx-assinatura-do-mapa.md`, linha 14); `em aberto no contrato do GlintFx`.
- Bit "seguro de copiar" (§2.6) diante da assinatura que cobre os blocos desconhecidos preservados: o CTO do GlintFx aponta que a ferramenta que copia ou acrescenta bloco que não entende invalida ou reassina conteúdo que não inspecionou, e deixa a escolha para a especificação (GlintFx, ramo `w9c-cto-duvidas-2312`, não mesclado em `main`, `TODO.md`, linha 861 no commit `b3a8bcbe`, linha `MAP-FMT-SPEC`); `em aberto no contrato do GlintFx`.
- Exclusão que não pode alcançar chave `gw.` (§7.7): o GlintFx aceitou como requisito da `MAP-FMT-SPEC` que nada que o jogo lê fique fora da assinatura (resposta do GlintFx de 23/12/2026, linha 11), e a especificação que diz como os dados só de reedição ficam fora está pendente (GlintFx, mesmo ramo e commit, `TODO.md`, linha 861); `em aberto no contrato do GlintFx`.
- Registro das mudanças no save, por mapa (§7.1): formato e chave de cada mudança (por id nativo do objeto ou por célula). Sem decisão do líder; o formato cabe a E1 e a D11.
- Região de carga (§7.1): tamanho e limite de cada região, e se a conferência da assinatura (§7.7) cobre o mapa inteiro antes da primeira região ou região a região. Sem decisão do líder e sem contrato do GlintFx.

### 7.6 Conflitos registrados

- **Mapa no envelope selado (GW-25 x §1 e §2.7 deste contrato): resolvido em 23/12/2026, sem emenda de lei.** A GW-25 põe o mapa, junto com save, configuração e catálogo, no envelope binário com selo criptográfico, e este contrato dá ao mapa um selo aberto, sem chave. O líder decidiu em 23/12/2026 perguntar antes ao GlintFx se o leitor de mapa aceita um mapa tirado do pacote selado. A resposta veio no mesmo dia: sim, o leitor recebe os bytes já na memória; o selo sem chave só detecta corrupção, dentro do formato, e a cifra fica por fora dele, no envelope selado (`CRYPTO-SEALED-ENVELOPE`, onda W9-J dele, por fazer), com a chave e a política sempre do jogo. Valem então as duas camadas: o mapa que vai ao jogador viaja no envelope selado da GW-25, que o jogo abre antes de entregar os bytes ao leitor, e o selo aberto do §2.7 segue por dentro, como verificação do próprio formato, usada pelo editor de mapas e pelo validador semântico (`E3`).
- **Assinatura dentro do formato (texto do GlintFx espelhado no §2.7 x decisão do líder de 23/12/2026): vale a decisão.** O texto do GlintFx ainda diz que o selo entra sem chave, sem assinatura e sem nenhum segredo dentro do formato, e que qualquer proposta de assinatura no formato de mapa é achado de revisão (GlintFx, `ESCOPO.md`, linhas 752 e 758 em `main`, 756 e 762 no ramo `w9c-cto-duvidas-2312`, commit `b3a8bcbe`); o §2.7 deste contrato espelha esse texto. A decisão do líder de 23/12/2026 o supera: a assinatura fica dentro do `.gw.map` (GlintFx, ramo `w9c-cto-duvidas-2312`, não mesclado em `main`, `TODO.md`, linha 208 no commit `b3a8bcbe`, verbatim *"Dentro do .gw.map (Recomendado)"*; `gusworld_mapeditor`, ramo `wave-1`, não mesclado em `main`, commit `4d47d72`, `GODS_LAWS.md`, linha 65, verbatim *"Só dentro (Recomendado)"*, e linha 77, GM-03), e a resposta do GlintFx a dá por decidida (bus, `inbox/gusworld/archive/20261223-2302-glintfx-assinatura-do-mapa.md`, linha 14). Segue atendida a fronteira do mesmo texto pela qual a chave vem sempre de quem chama, porque o framework não guarda chave (`ESCOPO.md`, linha 780 em `main`, 784 no ramo; resposta, linha 10). O selo aberto fica no formato ao lado da assinatura, que o exclui (GM-03, linha 77).
- **Texto ou binário (GW-18), não resolvido.** A GW-18 proíbe texto na distribuição. O contrato não diz se o `.gw.map` é binário ou texto: `em aberto no contrato do GlintFx`.

### 7.7 Mapa publicado: assinatura e ordem de carga

> **Status:** registro do lado consumidor da decisão técnica do CTO de 23/12/2026 sobre a ordem de carga (`docs/decisoes-do-lider.md`, entrada de 23/12/2026, 22:59), **ratificada pelo líder em 24/12/2026, 15:44** (entrada "Emendas do C-06 e da GW-25; mapas: anotações, versão e peça provisória"). O resto da proposta de chaves segue aberto. A assinatura dentro do `.gw.map` já é decisão do líder (§7.6). Esta seção não é código.

- **A assinatura.** O mapa publicado leva uma assinatura assimétrica dentro do próprio `.gw.map`, num campo que o GlintFx define, calculada e conferida por funções do GlintFx sobre os elementos do mapa em ordem canônica (tamanho do mapa e da célula, células, objetos com volumes e propriedades, marcadores e teleportes, trechos inclinados, rótulos), nunca sobre os bytes do arquivo; ficam fora o selo aberto, a própria assinatura e os dados só de reedição do editor (`gusworld_mapeditor`, ramo `wave-1`, não mesclado em `main`, commit `4d47d72`, `GODS_LAWS.md`, linha 77, GM-03, que é a linha 76 em `main`). É uma assinatura só, sem embrulho externo de assinatura (DEC-17, `TODO.md` do mesmo ramo, linha 87).
- **O que ela cobre também.** As propriedades do mapa, as dos marcadores e os blocos desconhecidos preservados (resposta do GlintFx de 23/12/2026, bus, `inbox/gusworld/archive/20261223-2302-glintfx-assinatura-do-mapa.md`, linha 14; DEC-16, `TODO.md` do editor no mesmo ramo, linha 82; linha `MAP-FMT-SPEC`, GlintFx, ramo `w9c-cto-duvidas-2312`, não mesclado em `main`, `TODO.md`, linha 861 no commit `b3a8bcbe`).
- **As chaves.** A chave pública é constante no executável, sob a licença do código, e não é segredo (proposta de nomes de chave do CTO, ratificada pelo líder em 01/01/2027, bus, `inbox/mapeditor/20261223-2135-gusworld-nomes-de-chave-atualizados.md`, linha 113; o jogo leva só a chave pública, GM-03, linha 77). A chave privada é só do líder, dada no gesto de publicar e nunca embarcada (GM-03, linha 77; mesma proposta, linha 123).
- **A ordem de carga.** O jogo carrega o mapa publicado em cinco passos, na ordem da opção (1) do CTO (`docs/decisoes-do-lider.md`, linhas 4231 e 4232). Todos moram em `present/`, porque cada um chama o GlintFx ou toca um tipo dele, e só `present/` inclui GlintFx, fora a exceção do cabeçalho do gerador de números (GW-17, `GODS_LAWS.md`, linha 162; a regra enxerga só o POCO, §7.1):
  1. abrir o pacote selado da GW-25 (`GODS_LAWS.md`, linha 219), que autentica os bytes antes da leitura (`docs/decisoes-do-lider.md`, linha 4233);
  2. ler pelo GlintFx: entregar os bytes abertos ao leitor de `.gw.map` dele, que devolve o mapa lido (§7.1);
  3. conferir a assinatura sobre esse mesmo objeto lido, com a função de conferência do GlintFx e a chave pública do jogo (resposta do GlintFx, linha 10; primitiva criptográfica só do GlintFx, GW-25, `GODS_LAWS.md`, linha 223);
  4. validar com o `E3`, sobre o mesmo objeto (§5, linha do `E3`; validação em dois níveis, GW-25, `GODS_LAWS.md`, linha 219);
  5. montar o POCO desse objeto (§7.1).
- **Falha.** Falha em qualquer passo, inclusive mapa sem assinatura, com assinatura inválida ou com campo de assinatura malformado, é recusada, salvo o mapa de trabalho na versão de desenvolvimento (abaixo), com aviso para reeditar o mapa (mesma origem: aviso do GlintFx no bus de 24/12/2026, decisão do líder de 24/12/2026, `docs/decisoes-do-lider.md`, entrada de 17:02): o jogo só lê conteúdo assinado (`docs/decisoes-do-lider.md`, linha 4232), salvo o mapa de trabalho na versão de desenvolvimento (abaixo), e a proposta de nomes de chave do CTO, ratificada pelo líder em 01/01/2027, trata como dado corrompido o erro da validação no carregamento e a assinatura ausente ou inválida (bus, `inbox/mapeditor/20261223-2135-gusworld-nomes-de-chave-atualizados.md`, linhas 94 e 96).
- **Conferir e consumir o mesmo objeto.** O objeto conferido é o consumido, sem segunda leitura (`docs/decisoes-do-lider.md`, linha 4232). A regra se sustenta porque o leitor do GlintFx recusa bloco crítico duplicado e campo de assinatura duplicado (resposta do GlintFx, linha 12), que é o que pedimos para que o conferido e o consumido coincidam (bus, `inbox/glintfx/archive/20261223-2259-gusworld-conferir-assinatura-do-mapa.md`, linha 13).
- **O POCO só lê conteúdo assinado, salvo o mapa de trabalho na versão de desenvolvimento (abaixo), e o excluído nunca cobre `gw.`.** O jogo só lê conteúdo assinado (`docs/decisoes-do-lider.md`, linha 4232), salvo o mapa de trabalho na versão de desenvolvimento (abaixo), e nada que o jogo lê pode ficar fora da assinatura (resposta do GlintFx, linha 11; nosso pedido, linha 12). As chaves que o jogo lê começam por `gw.`, e as demais ele ignora (proposta do CTO, ratificada pelo líder em 01/01/2027, bus, `inbox/mapeditor/20261223-2135-gusworld-nomes-de-chave-atualizados.md`, linha 15); por isso os dados só de reedição, excluídos da assinatura, nunca incluem chave `gw.`.
- **O empacotador.** Segue a mesma ordem e recusa mapa sem assinatura (`docs/decisoes-do-lider.md`, linha 4232).
- **O pedido ao GlintFx.** O pedido da função de conferência foi ao GlintFx pelo bus em 23/12/2026 (`inbox/glintfx/archive/20261223-2259-gusworld-conferir-assinatura-do-mapa.md`, linhas 10 a 15), e o GlintFx o aceitou no mesmo dia como três requisitos da `MAP-FMT-SPEC` (resposta, linhas 8 a 12): conferir a assinatura sobre o mapa já lido, com a chave pública dada por quem chama, respondendo sem assinatura, inválida ou válida, com erro próprio para campo malformado, sem que o framework guarde chave; nada que o jogo lê fica fora da assinatura; o leitor recusa bloco crítico duplicado e campo de assinatura duplicado. A `MAP-FMT-SPEC` está pendente e já registra o pedido (GlintFx, ramo `w9c-cto-duvidas-2312`, não mesclado em `main`, `TODO.md`, linha 861 no commit `b3a8bcbe`), e os nomes, o algoritmo e o campo saem nela, sem data (resposta, linha 14; §7.5). Até a função existir, o que depende dela espera (LEI ZERO, `GODS_LAWS.md`, linha 9).
- **Por que esta ordem.** Conferir sobre os bytes, antes de ler, é impossível, porque a assinatura cobre elementos; ler antes de conferir é aceito porque o envelope autentica os bytes antes da leitura (`docs/decisoes-do-lider.md`, linha 4233). Porta de mão dupla; reverter custa uma seção do contrato de mapa (mesmo arquivo, linhas 4234 e 4235).
- **Carga por região.** A ordem acima descreve o mapa inteiro. Com a carga por região (§7.1), se ela vale por mapa ou por região é ponto aberto (§7.5), e não muda nenhum dos cinco passos por si.
- **Mapa de trabalho em desenvolvimento.** A versão de desenvolvimento pode abrir mapa de trabalho sem assinatura e sem lacre, com o aviso "mapa de trabalho" na tela. A versão entregue a testadores ou jogadores não contém esse caminho, e a montagem recusa o pacote que o contenha (exceção da GW-25, decisão do líder de 01/01/2027).

### 7.8 Valores de célula da primeira sala

> **Status:** decisão técnica do CTO de 01/01/2027, ratificada pelo líder na mesma data.

| Valor | Significado | Bloqueios nativos (andar, caminho, visão) |
|---|---|---|
| 0 | vazio, célula não pintada | desligados |
| 1 | chão simples | desligados |
| 2 | parede simples | ligados |

- Os três números não mudam de sentido. O catálogo do jogo diz a cor provisória e, depois, a arte de cada um, sem regravar o mapa.
- O bloqueio vem dos bits da célula, lidos pelo GlintFx, e nunca é deduzido do número.
- Na versão final, a montagem do pacote recusa valor de célula que ainda aponte para cor provisória, como já recusa objeto provisório.
