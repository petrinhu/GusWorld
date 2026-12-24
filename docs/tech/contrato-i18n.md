<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Contrato de i18n do GusWorld

> **Status:** canônico. Item `D20` da tabela de pendências, sem pré-requisito, com `B9` e `D19`
> dependentes dele.
>
> **Ordem do líder, 25/08/2026, verbatim:** *"lembre de colocar as marcacoes i18n nos arquivos
> para deixar tudo pronto para outras linguas possiveis apos lancamento"*.
>
> **O critério pelo qual este documento se julga:** acrescentar um idioma depois do lançamento é
> **acrescentar DADO, nunca mudar FORMATO**. Toda regra abaixo existe para que essa frase seja
> verdade quando o terceiro idioma chegar, não só o segundo.
>
> **Contexto de canon que motivou este documento:** em 25/08/2026 o líder alterou o corte `C-09`
> da `GODS_LAWS.md` GW-29, passando a exigir **pt-br e inglês na 1.0**, estrutura pronta para os
> idiomas que vierem depois. Medido nesta data: `resources/translations/en_intl.md` tem 1.650
> palavras contra 2.833 de `pt_br.md`; só o Diário do jogo (`docs/narrative/diary/`, 8 arquivos)
> são 54.772 palavras.
>
> **O que este documento NÃO é:** ele não desenha o formato de arquivo fonte nem o pacote binário
> selado — isso é trabalho do `B9` (`docs/tech/convencao-formatos-gw.md`, tipo `.gw.text`), que
> **depende** deste contrato e tem de satisfazer cada regra abaixo. Este documento fixa **o que**
> o formato precisa garantir; `B9` decide **como**, em texto fonte editável no repositório,
> compilado e selado no build (GW-18, GW-25).

---

## 1. Princípio central

> **Acrescentar idioma é acrescentar dado. Mudar de dois idiomas para três não pode exigir tocar
> em código, em schema de arquivo, no envelope selado ou em qualquer chave existente.**

Todo o resto deste contrato é a decomposição dessa frase em regras verificáveis. Onde uma regra
abaixo obrigaria re-trabalho de formato ao entrar um terceiro locale, a regra está errada e deve
ser levada ao líder antes de `B9` implementar.

**Por que isto é mais que preferência de arquitetura:** a GW-25 já fixa que save, configuração,
mapa e catálogo vivem num envelope binário único, versionado, selado. Mudar o formato do catálogo
de texto depois do lançamento colide de frente com compatibilidade de versão de formato — o mesmo
motivo por que `LOAD_MIGRATION_REQUIRED` existe para save. Locale como dimensão fechada de dois
elementos seria uma bomba-relógio de migração de formato; locale como dimensão aberta evita que
ela exista.

---

## 2. Locale como dimensão aberta

**A lista de locales nunca é um número fixo no código nem no schema do arquivo.** Hoje existem
dois: `pt_br` (referência) e `en_intl`. O contrato vale igual para dois ou para vinte.

### 2.1 O identificador de locale é uma string estável, não um enum fechado

O mecanismo (seja lá qual `B9` desenhar) lê a lista de locales existentes **de um registro de
dados**, nunca de um `switch`/`if locale == "en"` no código ou de um número de campos fixo no
envelope. Isto é o análogo direto do que a GW-25 já faz para conquista (`.gw.achv`) e para item de
mundo (`.gw.box`): o catálogo tem N entradas, e N é dado, não constante de compilação.

**Os idiomas futuros são só espanhol, francês, italiano e alemão** (decisão do líder,
23/12/2026), os latinos que a fonte do jogo desenha (§8.5). Qualquer outro pede ordem nova do
líder, com o custo de outra fonte e de outra quebra de linha na mesa.

**Recomendação, não decisão fechada:** manter `pt_br` e `en_intl` como identificadores já em uso
(são estáveis e citados em código, dado e nos dois catálogos vigentes, e os nomes internos atuais
congelam, §4.4) e adotar, para locales **futuros**, identificador no padrão BCP 47 em
minúsculas-com-underscore (`es_419`, `fr`, `it`, `de`) em vez de inventar convenção nova a cada
idioma. Isto é recomendação de estilo, não arquitetura: renomear os dois identificadores
existentes para caber num padrão retroativo tocaria toda referência já escrita (código, dado, os
dois `.md`) por ganho zero. **Decisão pendente do líder, quando o terceiro locale for de fato
despachado.**

**Arquivo da pasta dos catálogos que não é locale nunca vira locale:** a lista sai do registro, não
da pasta, e por isso o `README.md` e o `guia-de-estilo.md` de `resources/translations/` nunca são
lidos como idioma.

### 2.2 Todo locale carrega um pequeno registro de metadado, não só o texto

Para o fallback (§3) e para plural/gênero (§6) funcionarem sem hardcode, cada locale precisa
declarar, como **dado** (dentro do que `B9` desenhar, não neste documento):

| Campo | Para quê |
|---|---|
| identificador estável | chave de lookup do locale |
| é a referência? (booleano) | só um locale tem isto verdadeiro; hoje é `pt_br` |
| cadeia de fallback | ver §3; hoje trivial (qualquer locale → referência), campo existe para quando deixar de ser |
| categorias de plural CLDR aplicáveis | ver §6; medido no CLDR 48 em 23/12/2026: `pt_br` usa `one`, `many` e `other` (o `one` cobre o 0 e o 1, e o `many` só aparece em múltiplo exato de milhão), e `en_intl` usa `one` e `other` |

**Isto não é engenharia adiantada para um problema que não existe:** o campo nasce hoje, vazio ou
trivial, porque adicioná-lo depois é o próprio re-trabalho de formato que este contrato existe
para evitar. O que **não** nasce hoje é mensagem que escreva categoria além de `one`/`other`: a
categoria que a mensagem não escreve cai em `other`, como no próprio ICU, e isso cobre o `many` do
português. Mensagem que precise de mais espera o locale que precisar dela, como qualquer teto
técnico faseado da GW-25.

### 2.3 Locale é diferente de idioma

`pt-BR` ≠ `pt-PT`; `en-US` ≠ `en-GB` (o inglês do jogo é o americano, decisão do líder de
23/12/2026, com as regras em `resources/translations/guia-de-estilo.md`); um futuro `es` do jogo
não pode presumir que serve para `es-MX` e `es-ES` ao mesmo tempo sem revisão de vocabulário. O
registro de locale (§2.2) é por **locale**, não por idioma-macro, precisamente para que essa distinção seja representável quando
surgir. Não se cria dado para variantes regionais hoje (dimensão aberta não é dimensão povoada
sem necessidade); registra-se que o campo suporta a distinção quando ela for real.

---

## 3. Cadeia de fallback

Três situações são **diferentes entre si** e não podem cair no mesmo comportamento — confundir
uma "tradução ainda não feita" (normal, esperado durante o desenvolvimento, em chaves de
`en_intl.md`) com uma "chave que não existe em lugar nenhum" (sempre um bug) é o erro que
este contrato existe para impedir.

### 3.1 O locale inteiro está ausente

O jogador só pode escolher, na tela de idioma (`SETTINGS_LANGUAGE`), um locale que **existe** no
pacote instalado — a lista vem do registro (§2.2), nunca é digitável nem inferida livremente do
SO. Se um save mais novo referenciar um locale que este build não tem (por exemplo, o jogador
voltou a uma versão anterior depois de ter jogado numa que trazia um terceiro idioma), a mesma
doutrina da GW-25 para configuração selada se aplica: **nunca recusar o boot**. Cai silenciosamente
para o locale de referência (`pt_br`), com aviso visível, exatamente como configuração corrompida
já cai para o padrão de fábrica com aviso, e não crash.

### 3.2 A chave existe no locale, mas o valor está vazio (tradução pendente)

Este é o caso comum durante o G1: `en_intl.md` tem chaves com valor vazio, esperando o
`D19`. **Não é erro, é estado de trabalho em andamento.** O comportamento é: percorrer a cadeia de
fallback do locale (§2.2) até achar um valor não vazio, terminando sempre no locale de
**referência**, que por contrato é o único que **DEVE estar sempre 100% completo** (regra já em
vigor em `resources/translations/pt_br.md`, mantida aqui). Hoje, com dois locales, a cadeia é
trivial: `en_intl` vazio cai direto em `pt_br`. Nada aparece em branco para o jogador nunca —
branco é indistinguível de "nada devia estar aqui", e é exatamente o oposto do que se quer numa
UI: melhor mostrar pt-br do que mostrar nada.

É também o estado da fala do Gus em inglês que o líder ainda não aprovou: a chave inglesa fica
vazia e o jogo mostra o português (decisão do líder, 23/12/2026). O texto se escreve por área, com
o inglês logo depois do português de cada cena, e a área só fecha com os dois (decisão do líder,
23/12/2026).

### 3.3 A chave não existe em locale NENHUM

Chave referenciada pelo código ou por dado de conteúdo (`.gw.card`, `.gw.foe` etc., a `DisplayName`
que `pt_br.md` §8 já documenta) mas ausente do catálogo inteiro — típico de erro de digitação, ou
de chave apagada enquanto algo ainda a referenciava. Isto **é sempre bug**, nunca estado de
tradução pendente, e o tratamento é deliberadamente diferente do §3.2:

- **Em runtime, o texto mostrado é a própria chave, crua**, por exemplo `DIALOGUE_CENA15_M1_N07_LEITURA`
  aparecendo na tela como se fosse a fala.
- **Um diagnóstico alto sai no log** (e, em build de debug, um assert), sempre — nunca falha
  silenciosa.

**Por que "aparecer a chave crua" é a escolha certa, e não vazio nem um texto genérico tipo
"[erro]":** vazio é invisível — o jogador vê um botão sem rótulo ou uma caixa de diálogo em
branco e não tem como nomear o problema num relato de bug, e o QA não consegue `grep` por "nada".
A chave crua, ao contrário, **é** o nome do bug: quem reporta cola o texto exato que apareceu na
tela, e isso já é o identificador que localiza a linha de código ou de dado errada, sem
investigação adicional. É a mesma lógica de honestidade que a GW-25 já aplica a save corrompido —
declarar o defeito em vez de mascará-lo — aplicada ao texto em vez de ao arquivo.

### 3.4 Resumo do critério

| Situação | É bug? | Comportamento |
|---|---|---|
| Locale inteiro ausente (save/config aponta pra locale que este build não tem) | Não | Cai para o locale de referência, com aviso; nunca recusa abrir |
| Chave existe na referência, vazia no locale atual | Não (é trabalho em andamento) | Sobe a cadeia de fallback até achar valor; termina sempre na referência, que é 100% completa por contrato |
| Chave não existe em locale nenhum | **Sim** | Mostra a chave crua na tela + log de erro alto (assert em debug) |

---

## 4. Convenção de chave

### 4.1 Nomenclatura por domínio, já em uso e aqui endossada

`resources/translations/README.md` já fixa prefixos por domínio (`MENU_`, `SETTINGS_`, `A11Y_`,
`SAVE_`, `HUD_`, `COMBAT_`, `ERROR_`, `INFO_`, e o padrão `LORE_<DOC>_<KEY>` para o Diário) e a
convenção mecânica de diálogo fixada no piloto da Cena 15
(`docs/narrative/propostas/cena15-dlgtxt-PILOTO-PROPOSTA.md`, item `DLG-03`):

> `DIALOGUE_` + `<dialogue_id em MAIÚSCULAS>` + `_` + `<node_id em MAIÚSCULAS>`

Este contrato **endossa e generaliza** essas duas convenções para todo domínio futuro (`.gw.card`,
`.gw.foe`, `.gw.quest`, `.gw.achv` — a lista de treze tipos de `convencao-formatos-gw.md`): **um
prefixo por domínio de UI ou por elemento de jogo, nunca uma chave genérica reaproveitada entre
domínios.** A tabela de nomes de dado de combate em `pt_br.md` §8 (`FAMILY_<id>_NAME`,
`STATUS_<id>_NAME`, `CARD_<id>_NAME`) já segue exatamente este princípio e é o modelo a copiar
para os tipos ainda não criados.

### 4.2 Granularidade: uma chave por unidade de atenção do tradutor

A régua não é tamanho do texto, é a mesma da GW-33 aplicada a documento: **uma chave cobre a menor
unidade que ainda faz sentido isolada para quem traduz.**

- **UI curta** (botão, rótulo, título): uma chave por string completa. Nunca concatenar duas
  chaves para formar uma frase (`"Sair" + " " + "do jogo?"` quebraria em qualquer língua com ordem
  de palavras diferente) — a chave inteira é a frase, como `MENU_QUIT_CONFIRM` já faz.
- **Diálogo**: uma chave por nó do grafo (`DIALOGUE_<id>_<node>`), nunca uma chave para o diálogo
  inteiro nem uma chave partida no meio de uma fala. O nó já é a unidade que o parser do motor
  consome, e é também a unidade que faz sentido pro tradutor
  ler isolada.
- **Prosa longa** (Diário, docs in-world): uma chave por **parágrafo**, não por documento inteiro
  nem por sentença. A convenção já citada em `README.md`
  (`LORE_PACTO_SENSORIAL_PARAGRAPH_03`) é o padrão certo, e a razão é dupla: (a) a mecânica de
  fragmento-antes-de-completo do Diário (`docs/narrative/diary/entries-docs-descobriveis.md`,
  "docs longos aparecem fragmentados no pickup") já exige granularidade de parágrafo para poder
  mostrar 1-3 trechos antes do documento inteiro; (b) uma correção de texto num parágrafo não pode
  forçar a retradução do documento inteiro nos outros locales.
- **Nome curto de dado de jogo** (carta, status, família, combo, ator): uma chave por entidade,
  como `pt_br.md` §8 já pratica.

### 4.3 Estabilidade: uma chave nunca muda de sentido

Duas operações são diferentes e o contrato as trata diferente:

1. **Reescrever o VALOR de uma chave existente** (corrigir texto, ajustar tom, alinhar copy a um
   mock aprovado) é seguro e já é prática corrente do projeto — o comentário em `pt_br.md` sobre
   `SAVE_SLOT_EMPTY`/`SAVE_SLOT_LABEL` documenta exatamente isso: o time confirmou, por grep, que
   nenhum call-site dependia do texto antigo, e trocou a palavra sem tocar a chave. **Reword não é
   rekey.**
2. **Repurposear uma chave** — usar a mesma identidade para um sentido diferente do que ela tinha
   quando qualquer locale (inclusive só a referência) já a traduziu — é proibido. Se o sentido
   mudou, **nasce uma chave nova**; a antiga fica marcada como não usada e só é removida depois de
   confirmado por grep que nada mais referencia (código nem dado), e com o líder informado — nunca
   apagada por presunção de agente (GW-14).

**Por que isto é mais caro para chave do que para valor:** uma chave tem consumidor duplo — o
código/dado (`ACTION_<nome>`, que no projeto anterior era lido por `gus/domain/input/action_registry.cpp`,
GW-01; o consumidor novo ainda não existe) e cada locale que já a traduziu. Renomear ou repurposear
quebra os dois ao mesmo tempo: o código que busca a chave antiga e o trabalho de tradução já feito
em cada idioma vivo.

**A ordem de exibição nunca depende do nome da chave.** No formato de diálogo, o `id` do nó é só
identidade; a ordem real vem dos links `->` do grafo. Isso significa que inserir um
nó novo no meio de uma cena publicada **não exige renumerar** os nós vizinhos — anexa-se o
nó novo com um `id` que ainda não existe e emenda-se o grafo, sem tocar identificador nenhum já
traduzido. A numeração de dois dígitos do piloto da Cena 15 (`n01`...`n27`) existe para
ordenação alfabética de arquivo, não para ordenação de jogo — não confundir as duas.

### 4.4 Nome interno novo: em inglês, e fala de cena por cena e número

**Decidido pelo líder em 23/12/2026:** *"Nomes internos: os atuais congelam; daqui em diante, em
inglês, e fala de cena por cena e número."*

- **Os nomes que já existem congelam.** As 362 chaves de cada catálogo (medido em 23/12/2026) ficam
  como estão, em português ou em inglês, inclusive as que carregam pedaço da frase
  (`DIALOGUE_CENA15_M1_N03_ERRADO`), e o mesmo vale para os identificadores `pt_br` e `en_intl`.
  Renomear seria o rekey que o §4.3 proíbe.
- **Nome novo é em inglês**, com o prefixo de domínio do §4.1: a chave do nome do perfil de
  jogador, que ainda não existe, nasce `PROFILE_NAME_LABEL`, nunca `PERFIL_NOME_...`. Nenhuma chave
  nova duplica uma congelada só para ter o nome em inglês. Nome próprio do mundo entra como é
  (`ACTOR_DORALICE`), e lugar com palavra comum entra pela forma inglesa da tabela de nomes
  (`resources/translations/guia-de-estilo.md` §5). Se o nome que o jogador vê mudar depois, a
  chave fica.
- **Fala de cena é identificada só pela cena e pelo número.** O `dialogue_id` nomeia a cena, em
  inglês, e nunca um pedaço de fala; o `node_id` é só o número, na numeração de dois dígitos de
  `spec-gw-text.md` §6. A escolha do jogador mantém o nome, como o líder decidiu (P-4, "Nome por
  nó, mais seguro", `spec-gw-text.md` §12), agora em inglês.

**Forma concreta, proposta para o CTO ratificar (GW-11):** `DIALOGUE_<SCENE_ID>_N01` para a fala e
`DIALOGUE_<SCENE_ID>_N04_CHOICE_CURIOUS` para a escolha, com o `<SCENE_ID>` em snake_case inglês no
arquivo (por exemplo, `opening_bedroom`). Conta como nome existente, e por isso congela, a chave que
um arquivo de dado já cita sem valor no catálogo, como o `CARD_ECO_SONICO_NAME` de
`resources/cards/eco_sonico.gw.card`.

---

## 5. Contexto para quem traduz

**A mesma palavra em botão e em prosa são chaves distintas — sempre.** O corpus já pratica isso:
"Cancelar" aparece em pelo menos oito chaves diferentes (`MENU_QUIT_CONFIRM_NO`,
`SAVE_OVERWRITE_CONFIRM_NO`, `CONTROLS_RESTORE_CONFIRM_NO` etc.), cada uma podendo variar
independente se um idioma futuro precisar de uma palavra diferente por contexto gramatical
(concordância de gênero, registro formal/informal). Isto não é redundância a limpar — é a proteção
que faz uma chave nunca precisar servir dois papéis.

**Mecanismo de contexto: formalizar o que já existe, não inventar sintaxe nova.** Os dois
catálogos já usam uma convenção informal — uma linha iniciada por `#` ou `###` imediatamente
acima de uma chave, ignorada pelo parser (regra 4 do `README.md`) — para documentar decisão de
copy, call-site, ou nota de tom (ver os comentários acima de `SAVE_SLOT_EMPTY`, de
`DIALOGUE_NPC_INTRO_*`, e o cabeçalho da Cena 15). **Este contrato torna obrigatório** o que já era
prática esporádica: toda chave cujo sentido dependa de contexto não óbvio pelo texto sozinho —
quem fala, o registro (`warm` × `terminal`, já em uso), gênero gramatical do falante, ambiguidade
lexical, ou limite de caracteres de um botão — carrega uma linha de comentário imediatamente acima
dizendo isso. Quem traduz lê o comentário antes da chave; quem não precisa de contexto (a maioria
das chaves de UI curtas, autoexplicativas pelo próprio texto) não é obrigado a escrever nada.

Ver também `docs/narrative/guia-dialogos.md` §11 (trocadilho e jargão) — regra irmã, tratada
à parte no §7 abaixo porque tem mecanismo próprio, não é caso geral de contexto.

---

## 6. Placeholder, plural e gênero

### 6.1 O que existe hoje, e o problema que carrega

Os dois catálogos usam interpolação posicional (`{0}`, `{1}`, ...), herdada do parser da engine
anterior e mantida como convenção mecânica do formato `## CHAVE` (regra 6 do `README.md`).
Pluralização hoje é feita **por escrita manual**, caso a caso:

- Evitando o problema por design: `SAVE_SCREEN_SUBTITLE_SAVE` diz *"{0} espaços (lista rola)"*
  sempre no plural, porque o número de espaços de save nunca é 1 na prática. Isto é uma escolha
  válida quando o singular genuinamente não ocorre.
- Escondendo o problema com uma marca de "(s)" hardcoded: `INFO_AUTOSAVE` diz *"Salvamento
  automático em {0} minuto(s)."* — isto **quebra** em qualquer idioma cuja regra de plural não
  seja "sufixo opcional", que é a maioria delas fora do inglês simplificado. Português já erra
  aqui de verdade: "em 1 minuto(s)" lido em voz alta soa errado, e um idioma com mais categorias
  de plural que o inglês (o próprio português tem três no CLDR, e o espanhol, o francês e o
  italiano também) não tem como caber nesse padrão de jeito nenhum.

### 6.2 Decisão: ICU MessageFormat, num subconjunto escrito em casa

**Decidido pelo líder em 01/09/2026, por `AskUserQuestion`:** adotar a sintaxe proposta abaixo.
Verbatim da descrição que ele leu antes de decidir: *"O jogo passa a marcar plural e gênero na
convenção que a indústria já usa, implementada em casa, sem dependência externa."*

Adota-se **a sintaxe de plural e seleção do ICU MessageFormat** para toda chave nova que
precise de número variável ou de concordância de gênero, com placeholder **nomeado** em vez de
posicional:

```
{count, plural,
  =0   {Nenhum espaço}
  one  {# espaço}
  other {# espaços}
}
```

```
{gender, select,
  female {Ela salvou {count, plural, one {# jogo} other {# jogos}}}
  male   {Ele salvou {count, plural, one {# jogo} other {# jogos}}}
  other  {Salvou {count, plural, one {# jogo} other {# jogos}}}
}
```

**Por quê ICU e não uma sintaxe própria:** as categorias de plural (`zero`, `one`, `two`, `few`,
`many`, `other`) são as do CLDR, o mesmo vocabulário que qualquer ferramenta de tradução
profissional (e qualquer tradutor humano familiarizado com localização) já reconhece — não se
inventa uma taxonomia de plural própria quando a Unicode já mantém uma, testada contra centenas de
idiomas.

**Por que "num subconjunto escrito em casa" e não a biblioteca ICU4C:** o projeto é zero-dependência
por decisão já tomada (`ADR-006`, ratificada pela GW-25 para a própria criptografia — "nenhuma
biblioteca de terceiro"), e ICU4C é uma dependência pesada para o que o jogo precisa. A
**sintaxe** ICU MessageFormat pode ser adotada sem a **biblioteca** ICU: um parser pequeno,
escrito em `domain/i18n/` junto do carregador de catálogo,
que entende `{arg}`, `{count, plural, ...}` com as categorias CLDR e `{..., select, ...}`, com a
tabela de qual categoria vale para qual locale sendo exatamente o "campo de plural CLDR" do
registro de locale do §2.2 — dado, não código condicional por idioma.

**Migração dos placeholders posicionais para nomeados:** recomendo que toda chave **nova** use
nome (`{player_name}`, `{count}`) em vez de posição (`{0}`, `{1}`), porque nome comunica ao
tradutor o que o valor **é**, e permite que um idioma com ordem de palavras diferente reordene os
argumentos livremente — coisa que posição não permite. **Isto não obriga a tocar nas chaves já
publicadas**: a sintaxe do placeholder vive dentro do **valor**, não na chave, então migrar uma
chave existente de `{0}` para `{count}` é uma edição de valor por locale, exatamente o tipo de
mudança que o §4.3 já classifica como segura (reword, não rekey) — e pode ser feita
progressivamente, sem pressa e sem quebrar nada, à medida que cada chave for revisitada.

### 6.3 O que fica pendente, para quem implementar `B9`

- **Adoção do subconjunto ICU: decidida** pelo líder em 01/09/2026 (§6.2). Fica pendente só a
  implementação do parser em `B9`/`domain/i18n/`.
- Decidir o momento da migração de `{0}`/`{1}` para nomeado nas chaves já publicadas — pode ser
  gradual, já que §4.3 mostra que isto não quebra nada.

---

## 7. Termo de lore sem tradução honesta

A GW-22 já fixa a regra geral: **nome próprio do mundo do jogo, unidade inventada e palavra da
língua construída não se traduzem** — os exemplos citados na lei são `runa`, `tavus_drive`,
`selve`. O piloto da Cena 15 já encontrou um caso concreto e resolveu do jeito certo
(`cena15-dlgtxt-PILOTO-PROPOSTA.md`, item DLG-12): o par `compilar`/`compile` sobrevive traduzido
normalmente porque a piada atravessa a fronteira de idioma, enquanto o nome do lugar
(**Dutos Infernais**, **Neo-Sylvania**) é decisão de canon de nomenclatura, não de tradução — nome
próprio pode ganhar forma equivalente em outro idioma (`Infernal Ducts`) ou permanecer idêntico
(`Neo-Sylvania`), e quem decide isso é quem administra o canon do mundo, não quem traduz.

**Mecanismo, para não depender de memória de quem traduz:** um termo desta classe recebe, **no
valor de cada locale, o mesmo termo (ou a forma que o canon já fixou para aquele idioma)**, nunca
uma paráfrase nem uma tradução literal palavra-por-palavra. A chave carrega o comentário de
contexto do §5 explicando que aquele termo é intencionalmente preservado — sem esse comentário, um
tradutor futuro (ou um MT com revisão) não tem como distinguir "esqueceram de traduzir" de "é pra
ficar assim", e a segunda leitura errada é pior que a primeira porque silenciosamente destrói lore.

**A regra de nomes por classe e a tabela dos dois idiomas**, que o líder aprova (decisão de
23/12/2026), ficam em `resources/translations/guia-de-estilo.md` §5.

**Consequência para granularidade (§4.2):** um termo de lore sem tradução honesta **não abre chave
própria** — ele é parte do valor de uma chave normal (de UI, de diálogo, de prosa), com o
comentário de contexto ao lado. Não se cria uma classe de chave "glossário protegido"; o que
protege é o comentário, não o formato.

---

## 8. Orçamento de expansão, limite de caixa e caracteres

### 8.1 Regra geral

Nenhum contêiner de texto pode ser dimensionado no tamanho exato do texto em pt-br. O inglês não é
mais curto: em 97 das 357 chaves preenchidas ele passa o português (medido em 23/12/2026). Alemão e
francês costumam passar o inglês em 30% a 40%, e essa é a folga que o idioma falso de 40% (§8.4)
cobra de toda caixa de diálogo, rótulo de botão ou HUD. Truncar com reticências é falha de design,
não solução — a caixa cresce, faz *word-wrap*, ou o elemento usa largura mínima flexível; nunca
corta o texto de um idioma porque coube no idioma de desenvolvimento.

### 8.2 Limite de letras e de linhas por tipo de caixa

**Decidido pelo líder em 23/12/2026:** *"Caixa de texto com limite de letras e linhas conferido por
máquina, com idioma falso 40% mais longo."* Na opção que ele escolheu, cada texto diz em que caixa
mora, a conferência reprova o que estoura, em qualquer idioma, e os limites são fechados com quem
desenha as telas, depois da decisão do tamanho de letra.

A regra de tamanho já está decidida (decisão de acessibilidade do líder de 23/12/2026;
`docs/design/pillars.md`, Pilar 4, seção "Acessibilidade"): todo texto fica no tamanho natural da
fonte ou no dobro, nunca menor, e a opção "letra grande" dobra as falas, o Diário e o texto de
carta.

- A caixa é dado da chave, no formato que `B9` desenhar; o limite é dado do tipo de caixa.
- A conferência quebra a linha pela mesma regra do jogo. Quem mede e escreve texto na tela é o
  GlintFx (LEI ZERO), e a conferência usa a mesma regra de quebra dele. A fonte não tem o hífen
  suave, então nenhuma quebra hifeniza.
- Nenhum limite vem do código do projeto anterior (GW-01): o teto de 45 letras do registro de luta
  em `docs/design/propostas/copy-stubs-combate.md` §2 foi medido nesse código e não vale.

| Tipo de caixa | Já fixo por decisão do líder (23/12/2026) | Espera a tela e o tamanho de letra |
|---|---|---|
| Nome do perfil | até 13 letras, números e espaço | nada |
| Nome completo do Gus | `Gus "Dragon" [perfil] Vector Tavus Vance`; com perfil de 13, são 45 caracteres (conta) | a largura de cada tela que o mostra, que tem de caber os 45 |
| Menu de luta | dois andares, até sete itens à vista | letras por item |
| Resultado da luta | uma frase clara, com a mensagem de programador menor | letras por linha de cada uma |
| Ficha do alvo | duas ou três linhas | letras por linha |
| Dificuldade | duas linhas por modo | letras por linha |
| Registro de luta | linha limpa | letras por linha e linhas à vista |
| Carta | título na faixa, apelido menor na linha de tipo | letras da faixa, da linha de tipo e da caixa de efeito |
| Fala e narração (`warm`, `terminal`) | só avança por comando | letras por linha e linhas por caixa |
| Botão, rótulo e dica | nada | letras |
| Diário e telas da família caderno | fonte própria | tudo: a fonte do caderno ainda não foi escolhida, e, se não tiver largura fixa, o limite vira medida em vez de conta |

### 8.3 A conta na fonte do aparelho

A fonte das telas da família aparelho (**PixelOperatorMono**, `resources/fonts/`) tem largura fixa.
Medido no arquivo em 23/12/2026: toda letra avança meio em (800 de 1600 unidades), a maiúscula tem
900 unidades de altura, e a linha soma 1672 (ascendente 1300, descendente 300, entrelinha 72). No
tamanho natural (16 pontos por em), cada letra ocupa 8 pontos de largura e a linha 16,7 de altura;
no dobro, 16 e 33,4. O espaçamento exato de linha é o do GlintFx.

Para uma caixa com largura interna `L` e altura interna `A`, em pontos da tela-base, a conta é
aritmética, não decisão, com a linha arredondada para cima: letras por linha = piso(`L` ÷ (8 ×
`e`)) e linhas = piso(`A` ÷ (17 × `e`)), com `e` = 1 no tamanho natural e `e` = 2 no dobro. Na
tela-base de 1920 por 1080 (decisão do líder, 23/12/2026), uma linha da largura inteira teria 240
letras no natural e 120 no dobro, antes das margens.

**O que impede fixar qualquer número hoje:** a regra *"Texto no tamanho natural da fonte ou no
dobro, nunca menor"* (decisão do líder, 23/12/2026) foi proposta sobre a tela-base de 960 por 540,
e a tela-base passou a 1920 por 1080 no mesmo dia. Na base nova, o tamanho natural ocupa metade da
altura na tela do jogador. Enquanto o líder não disser em qual das duas bases o "natural" se mede,
os limites de letras ficam abertos.

### 8.4 O idioma falso

Uma rodada da conferência usa um idioma falso, 40% mais longo (decisão do líder, 23/12/2026), para
testar os idiomas futuros antes de pagar tradução. **Forma concreta, proposta para o CTO ratificar
(GW-11):**

- Gerado na hora da conferência, a partir do mais longo dos dois valores de cada chave; nunca
  versionado, nunca escolhível pelo jogador, nunca entregue no jogo.
- Cresce 40%, arredondado para cima, e troca letras por acentuadas que a fonte desenha (á, ç, ñ, ü,
  ß), para testar também o repertório dos idiomas futuros.
- Preserva a parte variável e a sintaxe de plural e de `select` (§6.2).
- Marca começo e fim com colchetes, para o corte aparecer.
- Identificador fora da faixa de idioma real: `qps_ploc`, o pseudo-idioma que o Windows usa, num
  código que o BCP 47 reserva para uso privado (`qaa` a `qtz`).
- O estouro no idioma falso reprova, como nos idiomas reais, porque a folga já é exigida no §8.1.

### 8.5 Caracteres

Medido em 23/12/2026: a fonte do aparelho desenha 238 caracteres, e nenhum valor dos dois catálogos
usa caractere fora dela. Ela tem as letras do espanhol, do francês, do italiano e do alemão (ñ, ç,
œ, ß, ä, ö, ü, ¿, ¡, « »), e por isso são esses os idiomas futuros (§2.1). Faltam, entre os que o
texto planejado usa: ª, º, §, as setas, π, √, ², ³, ≤, ≥, ≠ e o sinal de alerta `U+26A0` (por isso
o `!` ASCII de `SAVE_LOAD_WARN_DAMAGED`, comentado em `pt_br.md`). Falta também o traço sobre vogal
longa (ā), que a língua inventada admite ao lado do acento agudo.

**Decidido pelo líder em 23/12/2026:** os caracteres que faltam são acrescentados, e o líder disse,
verbatim, *"gerar texto é para o glintfx"* (pedido enviado). Pela opção escolhida, entram ª, º, as
setas, π e o mínimo de sinais de conta, numa lista fechada depois de varrer os textos, e uma
conferência automática reprova qualquer texto com caractere que a fonte da caixa não tem.

**A fonte da família caderno** (decisão do líder de 23/12/2026: *"Duas famílias de tela (aparelho e
caderno), cada uma com sua fonte"*), quando for escolhida, tem de desenhar as mesmas letras do
português, do inglês e dos quatro idiomas futuros; sem isso, a promessa do §2.1 falha nas telas do
Diário.

---

## 9. Relação com o que já existe

| Documento | O que ele é | Relação com este contrato |
|---|---|---|
| `resources/translations/README.md` | Manual operacional dos catálogos `.md` atuais (formato `## CHAVE`, workflow de adicionar chave, naming por prefixo) | Este contrato **endossa** a nomenclatura e a formaliza (§4, §5); tem autoridade de **regra**, o README continua como **manual de operação do dia a dia** enquanto o formato `.gw.text` de `B9` não substitui os `.md` atuais. Onde os dois divergirem, este contrato vence, porque `B9` depende dele. |
| `docs/narrative/propostas/cena15-dlgtxt-PILOTO-PROPOSTA.md` | Proposta (não canon) de conversão de uma cena para o formato `.gw.text` | A convenção de chave de diálogo dela (`DLG-03`) é generalizada aqui (§4.1); a triagem de trocadilho/jargão (`DLG-12`, e `guia-dialogos.md` §11) é referenciada no §7 como o precedente correto de tratamento caso a caso |
| `docs/narrative/guia-dialogos.md` §11 | Regra de trocadilho/jargão: duas regras por tipo de fala (decisão do líder, 23/12/2026); na fala de cena e de personagem, caso a caso, com o inglês recriando o efeito | Complementar a este contrato, não sobreposta: §11 decide **quando reescrever o efeito em vez de traduzir literalmente**; este contrato (§7) decide **como o termo intraduzível fica marcado na chave** |
| `resources/translations/guia-de-estilo.md` | Glossário e guia de estilo por idioma, regra de nomes por classe e tabela de nomes (proposta à espera do líder) | Complementar: o guia decide **como o texto se escreve** em cada idioma; este contrato, **como a chave e o formato o carregam** |
| `docs/tech/convencao-formatos-gw.md` | A convenção `.gw.<tipo>` e a lista de treze tipos | `B9` (dependente deste contrato) escreve a spec de `.gw.text` dentro dessa convenção |
| `GODS_LAWS.md` GW-18, GW-22, GW-25, GW-29 (`C-09`), GW-30 | Leis vinculantes | Este contrato é a leitura operacional delas para o domínio de texto; não substitui nenhuma |

**O que este contrato NÃO decide, porque é decisão de outro item ou do líder:**

- O formato de arquivo fonte e o layout do envelope binário selado — `B9`.
- A biblioteca ou algoritmo exatos do parser ICU-lite — implementação de `B9`/`domain/i18n/`.
- Se e quando migrar `{0}`/`{1}` existentes para placeholder nomeado — pode ser gradual (§6.3).
- Esquema de identificador de locale para o terceiro idioma em diante — recomendação dada, decisão
  fica para quando o terceiro locale for despachado (§2.1).
- Os limites de cada caixa — fechados com quem desenha as telas, depois do tamanho de letra (§8.2,
  §8.3).

---

## 10. Checklist de aceite para `B9`

O estado deste trabalho vive na tabela de pendências, sob o identificador `B9`; a lista abaixo é
o critério de aceite dele, não a fila. O formato que `B9` desenhar só cumpre este contrato se,
para os itens abaixo, a resposta for sim:

- A lista de locales é lida de um registro de dados, não de um número fixo de campos ou de
      `if`/`switch` por identificador de idioma no código.
- Cada locale carrega os campos do §2.2 (identificador, é-referência, cadeia de fallback,
      categorias de plural), mesmo que hoje só dois locales existam e os campos sejam triviais.
- O comportamento dos três casos do §3.4 é implementado e é **auditável**: dá para provar, por
      teste, que locale ausente cai na referência, que chave vazia sobe a cadeia, e que chave
      inexistente aparece crua com log de erro.
- O locale de referência (`pt_br`) é a única entrada cuja completude é exigida em CI (gate de
      paridade estrutural, já citado em `README.md`, e a auditoria de conteúdo vazio é aceitável só
      para locales não-referência).
- A chave nunca é o campo que muda quando o idioma muda — só o valor. Nenhuma lógica no
      formato deriva comportamento do **nome** de uma chave (fora do prefixo de domínio do §4.1,
      que é convenção de organização, não de runtime).
- O parser aceita `{arg}` nomeado e o subconjunto ICU de `plural`/`select` do §6.2 (ou a
      alternativa que o líder aprovar no lugar).
- Cada chave diz em que caixa o texto mora, e a conferência de limite (§8.2) e de caractere
      (§8.5) roda em todos os locales e no idioma falso (§8.4).
- Nada do texto do jogador chega em texto puro na distribuição — a fonte fica no repositório,
      o artefato entregue é o pacote compilado e selado (GW-18, GW-25), sem exceção para
      locale nenhum, inclusive os que ainda não existem.

---

## 11. Pendências registradas neste documento

1. Esquema de identificador para locales futuros (BCP 47 ou manter convenção livre) — §2.1.
2. Limites de letras e de linhas de cada caixa, depois do tamanho de letra e das telas — §8.2 e
   §8.3.
3. Momento de migrar placeholder posicional para nomeado nas chaves já publicadas — §6.3, pode ser
   gradual.
4. Forma concreta do nome interno novo (§4.4) e do idioma falso (§8.4), para o CTO ratificar.

**Decidido, fora desta lista:** adoção do subconjunto ICU MessageFormat como sintaxe de
placeholder/plural/gênero — decisão do líder em 01/09/2026, registrada no §6.2. Idiomas futuros
(§2.1), nome interno (§4.4), limite de caixa com idioma falso e caracteres (§8) — decisões do líder
de 23/12/2026.
