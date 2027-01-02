# ADR-029: Save do perfil em seções seladas em separado

| | |
|---|---|
| **Status** | Proposed (decisão técnica do CTO de 23/12/2026, a ratificar pelo líder; `docs/decisoes-do-lider.md`, entrada "Save do perfil em seções seladas em separado"). Os pontos da revisão de segurança de 23/12/2026 vão junto na ratificação. |
| **Data** | 2026-12-23; emendado em 2027-01-01 (seção "Emenda de 01/01/2027", a ratificar pelo líder) |
| **Decisor** | CTO (Caetano), com ratificação do líder pendente; redação do software-architect |
| **Reversibilidade** | Hybrid. Two-way door até o primeiro save de jogador: reverter custa reescrever o §2.3 de `docs/design/mecanicas/modos-morte.md` e este ADR. One-way door depois: reverter pede um migrador de formato. |

## Contexto

O líder decidiu em 23/12/2026 que cada perfil tem um arquivo só, `[hash16].gw.sv`, com todos os
espaços de save. O hash de 16 sai do nome do perfil, e o jogo recusa nome de perfil repetido.

O Hardcore (`docs/design/mecanicas/modos-morte.md`, §2.3) tem três garantias:

1. os saves normais nunca são tocados pela mecânica do Hardcore;
2. só o slot Hardcore fica preso à máquina, como a GW-25 manda;
3. o apagamento por trechos tira o Hardcore sem apagar o perfil.

Com todos os espaços num arquivo só, gravar, amarrar à máquina e apagar o Hardcore passam a mexer
no mesmo arquivo dos saves normais. Cada garantia precisa de um mecanismo dentro do arquivo.

Três linhas do `ADR-007` valem para o save, e as três seguem em vigor:

- **T1.1:** a carga nunca lança exceção nem trava diante de corrupção ou adulteração; distingue
  selo inválido, payload corrompido, versão futura demais, dado inválido e arquivo no slot errado;
  e devolve o resultado à camada de aplicação.
- **T1.2:** o identificador do slot viaja dentro do conteúdo selado, e a carga o confere com o slot
  de onde leu.
- **T2.2:** a chave do selo é derivada por KDF, nunca embutida crua.

O GlintFx respondeu pelo bus, em 23/12/2026 às 18:55, o que ele oferece para proteger o save
(`gusworld_ia_autocomm`, `archive/20261223-1855-glintfx-resposta-protecao-do-save.md`). Nada daquilo
existe hoje, e não há data:

- um envelope cifrado e autenticado, com ChaCha20-Poly1305 e HKDF-SHA-256, em que um byte mudado, um
  corte ou um arquivo de outro tipo faz a abertura recusar;
- os bytes aleatórios do sistema, por uma função do framework;
- a recusa de cópia antiga: um número de geração dentro do lacre e uma segunda marca, gravada em
  outro lugar da pasta de dados, com uma consulta que responde igual, mais nova, mais antiga que a
  última vista ou marca ausente, e uma ordem das duas gravações que evita alarme falso numa queda
  de energia. O próprio GlintFx avisa que quem copia de volta a pasta de dados inteira passa, e
  recusou o cofre de senhas do sistema, o chip TPM e a nuvem da Steam.

As leis que pesam sobre a decisão:

- **GW-25:** envelope binário selado, serialização versionada, escrita atômica com cadeia de
  backups, validação em dois níveis (selo e validador semântico), ferramenta de inspeção e re-selo
  criada junto com o formato, só o slot Hardcore preso à máquina, toda primitiva criptográfica
  vinda do GlintFx e, em público, promessa só de detecção.
- **GW-18:** nada em formato texto na máquina do jogador.
- **LEI ZERO e GW-07:** a criptografia vem só do GlintFx, que ainda não a tem. O bus recebeu um
  aviso de intenção e a resposta acima; o pedido formal sai quando a fatia do envelope começar
  (`TODO.md`, item `E7`), e na ordem de pedidos que o líder fixou ao GlintFx em 23/12/2026 o selo
  vem por último (`docs/decisoes-do-lider.md`, entrada "Revisão técnica, pontos 1 a 4"). Este ADR
  não descreve assinatura de função do GlintFx.

## Decisão

Cada espaço de save do perfil vira uma seção selada em separado, dentro do arquivo único.

Os pontos abaixo que não estão na entrada do CTO vêm da revisão de segurança de 23/12/2026 e vão
junto na ratificação: a ordem das gravações em relação à âncora e a tolerância de um passo, a âncora
ausente, o identificador de run, a recusa de run morta, a retomada do apagamento e a exceção à
escrita atômica, a regra de uma seção Hardcore, a recusa de slot duplicado, a dificuldade conferida
contra o tipo, a comparação do nome inteiro, a chave escolhida pela posição e o identificador de
chave.

### Disposição do arquivo

- **Cabeçalho do arquivo:** identifica o formato e a versão.
- **Índice selado:** guarda a identidade do perfil e lista as seções, com o slot, o tipo, a geração
  e a posição de cada uma. O perfil tem no máximo uma seção Hardcore. Emendado em 01/01/2027: o índice também leva o registro do dia (ver a emenda).
- **N seções**, uma por espaço de save. Cada seção é um envelope próprio, o envelope do item `E1`
  (magia, versão, tipo, nonce, dado e selo), com nonce e selo só dela. Cada seção começa num
  múltiplo de 4 KiB, contado do início do arquivo, e nenhum bloco de 4 KiB guarda bytes de duas
  seções.

Os quatro exemplares do arquivo (o principal e os três backups) seguem a mesma disposição.

### Confidencialidade

O corpo de cada seção vai cifrado e autenticado, não só selado. A GW-25 pede o selo e manda tirar do
GlintFx toda primitiva criptográfica, e o envelope que o GlintFx descreveu é cifrado e autenticado,
com ChaCha20-Poly1305 e HKDF-SHA-256 (a mensagem do bus citada no Contexto). O que fica à vista no
cabeçalho de cada seção (magia, versão, tipo, nonce e, na seção Hardcore, o identificador de chave)
não é segredo e é coberto pelo selo: no envelope do GlintFx, um byte mudado faz a abertura recusar.

### O que vai dentro do selo de cada seção

Dentro do conteúdo selado de cada seção vão quatro campos:

- a **identidade do perfil**, que é o nome na mesma forma que o jogo usa para recusar nome
  repetido;
- o **slot**;
- o **tipo** da seção (normal ou Hardcore);
- a **geração**, que cresce a cada gravação da seção.

A seção Hardcore leva ainda o identificador de run e a sequência da âncora (seção Hardcore, abaixo).

Na carga, cada seção passa por estas conferências:

| Conferência | Detecta | Motivo |
|---|---|---|
| identidade inteira contra a do índice e a do perfil aberto, e hash16 dela contra o nome do arquivo | arquivo renomeado para o nome de outro perfil; seção enxertada de outro perfil; dois nomes com o mesmo hash16 | "perfil trocado" |
| slot e tipo contra o índice | seção trocada de slot dentro do arquivo, inclusive seção normal no lugar do Hardcore, ou o contrário | slot errado, o da T1.2 |
| geração contra o índice | seção enxertada de uma cópia mais velha do mesmo perfil | a nomear na fatia de código, ao lado dos da T1.1 |
| dificuldade guardada no estado contra o tipo, pelo validador semântico | seção normal com dificuldade Hardcore, ou seção Hardcore com outra dificuldade | dado inválido, o da T1.1 |

A identidade é comparada inteira porque comparar só o hash16 deixaria passar dois nomes de mesmo
hash16.

**A chave sai da posição.** A chave que confere o selo é escolhida pela posição no índice, nunca
por campo da seção: a posição do Hardcore usa a chave de máquina, e as outras usam a chave comum.
Uma seção de tipo Hardcore é recusada na posição de um slot normal, e uma seção de tipo normal na
posição do Hardcore também é recusada. Assim a carga detecta a seção que troca de lugar para fugir
da chave de máquina e da âncora.

A amarra não depende de dado associado. A documentação do Tink recomenda amarrar o conteúdo cifrado
ao contexto por dado associado; aqui a amarra vai dentro do conteúdo selado. Ela funciona mesmo que
a primitiva do GlintFx não ofereça dado associado, e os campos podem ser lidos da própria seção, o
que permite refazer o índice.

**A T1.2 dita de novo por seção.** O slot selado da T1.2 continua dentro de cada seção e ganha a
companhia da identidade do perfil, do tipo e da geração. Este ADR complementa a T1.2 sem revogá-la,
e o `ADR-007` fica como está.

### Falha por seção

Cada seção carrega ou falha sozinha: é a T1.1 do `ADR-007` aplicada a cada seção, sem exceção nem
travamento. Aos motivos da T1.1 somam-se quatro:

- **"perfil trocado":** a identidade dentro da seção não bate com a do índice, com a do perfil
  aberto ou com o hash16 do nome do arquivo;
- **"máquina diferente":** a seção Hardcore foi selada com a chave de outra máquina;
- **"âncora descasada":** a seção Hardcore não bate com a âncora: identificador de run diferente,
  sequência fora do par aceito (igual à âncora, ou a âncora mais um) ou run marcada morta;
- **"âncora ausente":** a âncora do perfil falta ou não abre.

Uma seção incarregável não derruba o perfil: as outras carregam, e a camada de aplicação decide como
avisar o jogador. Toda seção que passa no selo passa também pelo validador semântico, o segundo
nível da GW-25.

**Identificador de chave.** Um selo que falha não diz sozinho se a chave é de outra máquina ou se a
seção foi adulterada. Para a mensagem, o cabeçalho da seção Hardcore leva um identificador curto da
chave, derivado por KDF da chave de máquina junto com a identidade do perfil e coberto pelo selo;
ele não expõe o identificador da máquina nem é o mesmo em todos os perfis dela, o que deixaria
ligar perfis à mesma máquina. Se ele difere do desta máquina, o motivo é "máquina diferente"; se é igual e o selo falha,
"selo inválido". O identificador só escolhe a mensagem, nunca a chave, e nos dois casos a seção
fica incarregável.

**Índice perdido.** Se o índice falta ou falha no selo, o jogo o refaz lendo as seções: o
alinhamento a 4 KiB deixa achar cada uma no início de um bloco. Sem índice não há posição para
escolher a chave, então cada seção é provada contra a chave comum e contra a de máquina, e só vale
se o tipo selado bater com a chave que a provou; nenhum campo da seção escolhe a chave. Um slot que
aparece duas vezes é recusado, sem escolher entre as seções, e duas seções Hardcore são recusadas
as duas. Um índice que liste o mesmo slot duas vezes, ou duas seções Hardcore, é tratado como
índice perdido. A conferência de geração contra o índice não sobrevive a essa reconstrução. A seção
Hardcore continua presa à chave de máquina e à âncora depois dela.

### Gravação

- Gravar um slot reescreve só a seção dele. As outras seções passam byte a byte para o arquivo
  novo, sem serem abertas nem reseladas, e o índice novo vai na mesma troca.
- A troca é pela escrita atômica da GW-25 (`TODO.md`, item `E4`): o arquivo novo só substitui o
  velho depois de escrito por inteiro.
- A cadeia de três backups anda por seção: gravar um slot empurra só as versões anteriores da seção
  dele, e as outras seções dos backups ficam como estão.

### Hardcore

Emendado em 01/01/2027: a seção Hardcore pode levar o bloco da luta (ver a emenda).

- **Chave de máquina só na seção Hardcore.** O selo da seção Hardcore incorpora uma chave derivada
  da máquina, ainda por KDF (T2.2). O índice e as seções normais usam a chave comum do selo, que não
  depende da máquina, e não consultam a âncora. Se o índice usasse a chave de máquina, o perfil
  inteiro ficaria preso à máquina, contra a GW-25.
- **Âncora por perfil.** A âncora da run Hardcore guarda o identificador da run, a sequência, a
  marca de run morta e a de quebra-cabeça usado (Camada 1 e §2.3a), e é uma por perfil, fora do
  arquivo. O destravamento do Hardcore é por perfil e não acompanha o perfil para outro computador
  (decisão do líder de 24/12, 16:45).
- **Identificador de run.** Sorteado a cada run nova, com os bytes aleatórios do GlintFx, ele vai
  na âncora e no selo da seção Hardcore, e uma seção de outra run é recusada. A alternativa, uma
  sequência que nunca volta dentro do perfil, depende de a âncora nunca ser refeita. O perfil
  apagado e recriado com o mesmo nome não herda morte nem destravamento (decisão do líder de
  24/12, 07:25); o identificador sorteado não depende disso.
- **Gravação normal do Hardcore**, nesta ordem: a seção com a sequência N+1 vai pela escrita
  atômica; só depois a âncora avança para N+1, com descarga forçada ao disco (fsync ou o equivalente
  de cada sistema). Na carga, a seção vale com sequência igual à âncora, ou igual à âncora mais um:
  nesse caso a carga puxa a âncora para ela antes de o jogo seguir, porque é a gravação que uma
  queda de energia cortou entre as duas escritas. Mais de um passo à frente, ou atrás, é "âncora
  descasada". A puxada só avança a sequência e nunca limpa marca.
- **Marca que tira uma chance vai primeiro.** A marca de run morta e a de quebra-cabeça usado
  seguem a ordem inversa da gravação normal: vão para a âncora primeiro, com descarga forçada ao
  disco, e só depois para a seção.
- **Assimetria declarada.** Na gravação normal, a âncora vai por último; numa marca que tira
  chance, vai primeiro. Uma queda de energia na gravação deixa a seção um passo à frente, o que a
  carga aceita; uma queda depois da descarga de uma marca deixa a marca já valendo. Para que a queda
  antes da descarga não vire fuga, o resultado de um movimento do quebra-cabeça só aparece na tela
  depois que a marca dele está no disco, como a gravação do início do quebra-cabeça
  (`modos-morte.md`, §2.3a): uma queda antes disso reabre o último movimento gravado, sem o jogador
  ter visto se o movimento falhava.
- **O passo de um não revive run morta nem devolve o quebra-cabeça.** A marca de run morta recusa a
  seção com qualquer sequência, inclusive a âncora mais um; uma seção de outra run tem outro
  identificador; uma cópia restaurada é sempre mais velha que a âncora, nunca um passo à frente; e a
  marca de quebra-cabeça usado chega à âncora antes da seção que a reflete, sem que a puxada a
  limpe.
- **Âncora ausente ou corrompida.** A seção Hardcore fica incarregável, com o motivo "âncora
  ausente", e isso não libera o destravamento do Hardcore.
- **Apagamento por trechos** (Camada 3 do §2.3), nesta ordem:
  1. a âncora do perfil marca a run como morta, com descarga forçada ao disco, e o jogo relê a
     âncora para confirmar a marca antes de seguir;
  2. o jogo sobrescreve, no lugar, o selo, o nonce e o cabeçalho do envelope da seção Hardcore nos
     quatro exemplares, e a seção fica incarregável; o cabeçalho do arquivo e o índice ficam de
     fora, porque sobrescrevê-los deixaria o perfil inteiro incarregável;
  3. o jogo reescreve cada exemplar, pela escrita atômica, sem a seção Hardcore e com índice novo,
     com as outras seções copiadas byte a byte;
  4. o jogo limpa da RAM o estado da sessão e volta à tela de título.

  Nenhum perfil nem exemplar é removido. O apagamento é idempotente e retomado na carga: se a carga
  acha a run morta na âncora e ainda há seção Hardcore, inteira ou já sobrescrita, num exemplar, ela
  recusa a seção e refaz os passos 2 e 3; repetir um passo já feito não muda o resultado.
- **Exceção à escrita atômica da GW-25.** A sobrescrita do passo 2 é o único passo que não passa
  pela escrita atômica, e só existe no apagamento. Ela é segura porque não grava dado que vá ser
  carregado: a âncora já marca a run como morta antes dela, então qualquer estado que uma queda
  deixe (nada sobrescrito, metade ou tudo) mantém a seção Hardcore incarregável; ela escreve só nos
  blocos da seção Hardcore, alinhados a 4 KiB, longe das seções normais; e a reescrita atômica do
  passo 3 vem logo depois, retomada na carga se faltar. A exceção à GW-25 foi aceita pelo líder, só
  para o apagamento do save Hardcore (decisão de 24/12, 09:51); este ADR não muda a GW-25.

### Ferramenta de inspeção e re-selo

A ferramenta da GW-25 (`TODO.md`, item `E6`) nasce na mesma fatia deste formato e lê o arquivo
seção por seção: cabeçalho, índice e cada seção, com o motivo de falha que o jogo daria. O re-selo
também é por seção. A ferramenta é de desenvolvimento e não vai no executável do jogador.

### As três garantias e o mecanismo de cada uma

| Garantia | Mecanismo que a sustenta | Critério de aceite |
|---|---|---|
| Os saves normais nunca são tocados pelo Hardcore | Gravar o Hardcore reescreve só a seção dele, as outras passam byte a byte, e a cadeia de backup anda só na seção gravada; o apagamento escreve só nos blocos da seção Hardcore, alinhados a 4 KiB | Gravar e apagar a seção Hardcore deixa iguais, byte a byte, todas as seções normais dos quatro exemplares |
| Só o slot Hardcore fica preso à máquina | A chave de máquina entra só no selo da seção Hardcore, escolhida pela posição no índice; o índice e as seções normais usam a chave comum e não consultam a âncora | Em outra máquina, todas as seções normais carregam, e só a seção Hardcore fica incarregável |
| Apagar o Hardcore não apaga o perfil | O apagamento age só na seção Hardcore dos quatro exemplares, não remove arquivo e é retomado na carga; a falha é por seção | Depois do apagamento, os quatro exemplares existem, carregam as seções normais e não têm seção Hardcore |

### Pendentes do líder

- **O envelope único da GW-25:** este ADR lê o "envelope binário único" como um formato único de
  envelope, o do item `E1`, repetido em cada seção, e não como um envelope por arquivo. O alcance de
  uma lei é decisão do líder.
- **O que conta como nome de perfil repetido** (maiúscula, acento, espaço). A identidade dentro do
  selo e o hash16 usam essa mesma forma do nome; com formas diferentes, dois perfis aceitos como
  diferentes poderiam cair no mesmo arquivo.

## Opções consideradas

As quatro opções da entrada do CTO, com o texto dela entre aspas:

1. **"Seções seladas em separado, uma por espaço de save, com índice selado, chave de máquina só no
   Hardcore e cadeia de backup por seção" (escolhida).** Prós: mantém as três garantias e as linhas
   T1.1 e T1.2 do `ADR-007` com o arquivo único que o líder decidiu, sem enfraquecer proteção; um
   byte podre perde só a seção onde está. Contras: o formato tem mais peças (índice, alinhamento,
   cadeia por seção), e o preenchimento até 4 KiB aumenta o arquivo.
2. **"Um selo único sobre o arquivo, que quebra as três garantias" (descartada).** Prós: um selo só
   a conferir. Contras: gravar qualquer slot re-sela o arquivo inteiro e mexe nos saves normais; a
   chave de máquina no selo único prenderia todos os slots à máquina, contra a GW-25; e apagar o selo
   do Hardcore apagaria o selo do perfil inteiro.
3. **"Os seis slots normais num bloco e o Hardcore à parte, em que um byte podre perde os seis"
   (descartada).** Prós: dois selos em vez de um por espaço, e o Hardcore continua à parte. Contras:
   um byte podre no bloco normal perde todos os slots normais de uma vez, e gravar um slot normal
   re-sela os outros.
4. **"Hardcore em arquivo separado, o que só o líder pode escolher" (fora do alcance do CTO; a
   escolha é do líder).** Prós: o Hardcore fica isolado por arquivo, e as três garantias saem quase
   de graça. Contras: desfaz a decisão do líder de um arquivo só por perfil.

## Consequências

**Positivas:**

- As três garantias valem com o arquivo único do perfil, cada uma com mecanismo e critério de
  aceite próprios.
- A falha fica do tamanho de uma seção: um byte podre perde um slot, não o perfil.
- A amarra não depende de dado associado, e o índice pode ser refeito das seções.

**Negativas / aceitas como custo:**

- O formato tem mais peças que um selo único: cabeçalho, índice, seções alinhadas e cadeia por
  seção. A escrita, o validador e a ferramenta de inspeção precisam entender todas.
- A âncora ganha campos e regras (identificador de run, tolerância de um passo, marca de morta com
  releitura), e a carga ganha a retomada do apagamento.
- O preenchimento até 4 KiB faz cada seção ocupar pelo menos um bloco inteiro, em cada um dos quatro
  exemplares.
- Cada gravação reescreve os exemplares por inteiro, porque a troca é atômica; as seções que não
  mudaram são só copiadas.

**Riscos / pontos de atenção:**

- A Camada 1 mira quem copia a pasta de saves para restaurar depois. As três cópias do save ficam em arquivos ao lado do principal (decisão do líder de 24/12/2026, 07:25), então copiam-se junto com ele. Pela resposta do GlintFx, quem
  copia de volta a pasta de dados inteira passa pela recusa de cópia antiga. A âncora precisa ficar
  fora do que o jogador copia para restaurar os saves; onde ela fica é do `security-engineer`
  (`modos-morte.md`, §5, item 6), junto do lugar dos backups, que está com o líder.
- A consulta que o GlintFx descreveu responde "mais nova" sem dizer quantos passos. A tolerância de
  exatamente um passo pede o número; se a consulta não o der, a necessidade vai ao bus quando a
  fatia chegar (GW-07).
- A âncora pede mais que a geração e a segunda marca do GlintFx (identificador de run, marca de run
  morta e de quebra-cabeça usado). Como ela se monta sobre o que o GlintFx oferece fica com o
  `security-engineer`, e o que faltar vai ao bus quando a fatia chegar (GW-07).
- Apagar o índice de propósito tira das seções normais a conferência de geração. Elas não têm
  anti-rollback por desenho, porque viajam com o dono; a seção Hardcore continua presa à âncora.
- Resta uma janela no quebra-cabeça: um processo morto de propósito entre o movimento que falha e a
  descarga da marca reabre o último movimento gravado. Como o resultado só aparece depois da
  descarga, o jogador não viu a falha, e o que sobra é refazer o movimento às cegas; isso fica
  dentro do caveat do §2.3 de `modos-morte.md`, que não promete resistência a quem mexe na máquina.
- Um arquivo de saves antigo, copiado de volta, traz o limite de tempo e a liberação daquela época. O maior tempo do dia vem da conta do GlintFx, mas o limite não. Perguntado ao GlintFx em 02/01/2027 se o registro dele guarda os dois; enquanto não houver resposta, o furo fica declarado.

## Reversibilidade

Hybrid. Two-way door até o primeiro save de jogador: hoje, reverter custa reescrever o §2.3 de
`modos-morte.md` e este ADR. One-way door depois: reverter pede um migrador de formato, função pura
de uma versão para a seguinte (`ADR-028`, ponto 7).

## Emenda de 01/01/2027 (CTO, a ratificar pelo líder)

- **Registro do dia, no índice selado.** Decisão do líder de 30/12/2026, verbatim: "fica no save e entra no calculo do hash". A forma técnica é do CTO, a ratificar: a data, o tempo jogado no dia, o limite, a liberação em curso e um número que sobe a cada mudança do limite ficam no índice selado, e toda gravação de seção leva uma cópia dele dentro do selo. Na carga, o jogo lê o índice, as seções e os três backups e fica com a data mais nova; nela, com o maior tempo; e, para o limite e a liberação, com o maior número de mudança. A regravação a cada minuto grava o arquivo inteiro pela escrita atômica: o índice sai novo, e as seções são relidas do disco e passam byte a byte, sem serem abertas nem reseladas. A cadeia de backups não anda. Se o arquivo não puder ser lido inteiro, ou se a gravação falhar, fica o arquivo que já estava no disco, e o jogo tenta de novo no minuto seguinte. O índice não vai para arquivo próprio, porque o líder decidiu um só arquivo por perfil (23/12/2026, 21:45). Depende da `FILE-SAVE` e da `SAVE-DOUBLE-OPEN-LOCK` do GlintFx. Custo a medir na primeira cena jogável; se a gravação travar a tela, o intervalo sobe para 5 minutos, e o formato não muda. O registro é do perfil: "Uma conta por jogador (Recomendado)" (líder, 01/01/2027, 21:50). (Decisão técnica do CTO de 02/01/2027, a ratificar.)
- **Bloco da luta no Hardcore.** Decisão do líder de 01/01/2027, 16:41, verbatim: "Volta para a mesma luta (Recomendado)". A forma técnica é do CTO, a ratificar. Durante uma luta, o corpo da seção Hardcore leva, além do último save, o bloco da luta do `ADR-028`, ponto 5. Cada comando grava a seção pela ordem da gravação normal. O bloco sai na primeira gravação depois da luta. Seção normal com bloco da luta é recusada como dado inválido.

## Cross-refs

- `ADR-007` (T1.1, T1.2 e T2.2, em vigor e sem edição).
- `ADR-028`, pontos 5 (o que o save guarda) e 7 (migrador por salto).
- `docs/design/mecanicas/modos-morte.md`, §2.3 (isolamento e Camadas 1 a 3), §2.3a (quebra-cabeça,
  âncora e copy do aviso), §2.3b (destravamento) e §5, itens 1 e 6.
- `docs/decisoes-do-lider.md`, entradas de 23/12/2026: "Revisão técnica, pontos 1 a 4", "Extensão
  dos saves", "Nome dos arquivos de save", "Hash do nome do save e um arquivo por perfil", "Nome de
  perfil, letra grande e mini-mapa" e "Save do perfil em seções seladas em separado".
- Bus `gusworld_ia_autocomm`, `archive/20261223-1855-glintfx-resposta-protecao-do-save.md` (o que o
  GlintFx oferece para proteger o save).
- `../../../GODS_LAWS.md`: LEI ZERO, GW-07, GW-18 e GW-25.
- `TODO.md`, itens `E1` (envelope), `E3` (validador semântico), `E4` (escrita atômica e cadeia de
  backups), `E6` (ferramenta de inspeção e re-selo), `E7` (pedido de criptografia ao GlintFx) e
  `E11` (amarra de máquina só no Hardcore).

## Fontes

- GlintFx, resposta pelo bus sobre a proteção do save, 23/12/2026, 18:55:
  `gusworld_ia_autocomm/archive/20261223-1855-glintfx-resposta-protecao-do-save.md`. Envelope cifrado
  e autenticado com ChaCha20-Poly1305 e HKDF-SHA-256, bytes aleatórios do framework, e a recusa de
  cópia antiga com geração no lacre, segunda marca e ordem das duas gravações.
- Tink, amarrar o conteúdo cifrado ao contexto: https://developers.google.com/tink/bind-ciphertext.
  Recomenda dado associado, para que o conteúdo não mude de lugar sem ser notado; este ADR chega à
  mesma amarra pelo conteúdo selado, sem depender de dado associado. Citada na decisão do CTO.
- Tink, AEAD: https://developers.google.com/tink/aead. Citada na decisão do CTO.
- Meta Horizon, boas práticas de save:
  https://developers.meta.com/horizon/documentation/native/ps-save-game-best-practices/. Versão no
  save, conferência de integridade na carga, arquivo novo escrito por inteiro antes de o velho sair,
  e backup; a página não fala de seções. Citada na decisão do CTO.
- Microsoft, `ReplaceFileW`: https://learn.microsoft.com/windows/win32/api/winbase/nf-winbase-replacefilew.
  Troca de um arquivo por outro no Windows, uma das cinco plataformas da escrita atômica. Citada na
  decisão do CTO.

**Última revisão:** 01/01/2027: emenda do registro do dia no índice selado e do bloco da luta no Hardcore, pela forma técnica do CTO, a ratificar pelo líder. **Revisão anterior:** 23/12/2026: criação, pela decisão técnica do CTO de 23/12/2026 e pela revisão de segurança do mesmo dia, a ratificar pelo líder.
