# ADR-029: Save do perfil em seções seladas em separado

| | |
|---|---|
| **Status** | Proposed (decisão técnica do CTO de 23/12/2026, a ratificar pelo líder; `docs/decisoes-do-lider.md`, entrada "Save do perfil em seções seladas em separado") |
| **Data** | 2026-12-23 |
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

As leis que pesam sobre a decisão:

- **GW-25:** envelope binário selado, serialização versionada, escrita atômica com cadeia de
  backups, validação em dois níveis (selo e validador semântico), ferramenta de inspeção e re-selo
  criada junto com o formato, só o slot Hardcore preso à máquina, toda primitiva criptográfica
  vinda do GlintFx e, em público, promessa só de detecção.
- **GW-18:** nada em formato texto na máquina do jogador.
- **LEI ZERO e GW-07:** a criptografia vem só do GlintFx, que ainda não a tem. O bus recebeu só um
  aviso de intenção, e o pedido formal sai quando a fatia do envelope começar (`TODO.md`, item
  `E7`); na ordem de pedidos que o líder fixou ao GlintFx em 23/12/2026, o selo vem por último
  (`docs/decisoes-do-lider.md`, entrada "Revisão técnica, pontos 1 a 4"). Este ADR não descreve
  assinatura de função do GlintFx.

## Decisão

Cada espaço de save do perfil vira uma seção selada em separado, dentro do arquivo único.

Três pontos abaixo não estão na entrada do CTO e são complementos da redação, a confirmar pelo CTO
junto com a ratificação: no apagamento, a âncora marcada como morta antes da sobrescrita; o tipo
amarrado à chave e à posição; e a conferência da dificuldade guardada contra o tipo da seção.

### Disposição do arquivo

- **Cabeçalho do arquivo:** identifica o formato e a versão.
- **Índice selado:** lista as seções, com o slot, o tipo, a geração e a posição de cada uma.
- **N seções**, uma por espaço de save. Cada seção é um envelope próprio, o envelope do item `E1`
  (magia, versão, tipo, nonce, dado e selo), com nonce e selo só dela. Cada seção começa num
  múltiplo de 4 KiB, contado do início do arquivo, e nenhum bloco de 4 KiB guarda bytes de duas
  seções.

Os quatro exemplares do arquivo (o principal e os três backups) seguem a mesma disposição.

### O que vai dentro do selo de cada seção

Dentro do conteúdo selado de cada seção vão quatro campos:

- a **identidade do perfil**, que é o nome na mesma forma que o jogo usa para recusar nome
  repetido;
- o **slot**;
- o **tipo** da seção (normal ou Hardcore);
- a **geração**, que cresce a cada gravação da seção.

Na carga, cada seção passa por estas conferências:

| Conferência | Detecta | Motivo |
|---|---|---|
| hash16 da identidade contra o hash16 do nome do arquivo | arquivo renomeado para o nome de outro perfil; seção enxertada de outro perfil | "perfil trocado" |
| slot e tipo contra o índice | seção trocada de slot dentro do arquivo, inclusive seção normal no lugar do Hardcore, ou o contrário | slot errado, o da T1.2 |
| geração contra o índice | seção enxertada de uma cópia mais velha do mesmo perfil | a nomear na fatia de código, ao lado dos da T1.1 |

O tipo amarra a seção à chave e à âncora. Uma seção de tipo Hardcore só carrega com o selo da chave
de máquina e com a âncora que bate, e é recusada na posição de um slot normal; uma seção de tipo
normal na posição do Hardcore também é recusada. O validador semântico confere ainda que a dificuldade
guardada no estado bate com o tipo da seção. Assim a carga detecta a seção que troca de lugar para
fugir da chave de máquina e da âncora.

A amarra não depende de dado associado. A documentação do Tink recomenda amarrar o conteúdo cifrado
ao contexto por dado associado; aqui a amarra vai dentro do conteúdo selado. Ela funciona mesmo que
a primitiva do GlintFx não ofereça dado associado, e os campos podem ser lidos da própria seção, o
que permite refazer o índice.

**A T1.2 dita de novo por seção.** O slot selado da T1.2 continua dentro de cada seção e ganha a
companhia da identidade do perfil, do tipo e da geração. Este ADR complementa a T1.2 sem revogá-la,
e o `ADR-007` fica como está.

### Falha por seção

Cada seção carrega ou falha sozinha: é a T1.1 do `ADR-007` aplicada a cada seção, sem exceção nem
travamento. Aos motivos da T1.1 somam-se três:

- **"perfil trocado":** a identidade dentro da seção não bate com o hash16 do nome do arquivo;
- **"máquina diferente":** a seção Hardcore foi selada com a chave de outra máquina;
- **"âncora descasada":** a sequência da seção Hardcore não bate com a âncora fora do arquivo
  (Camada 1 do §2.3).

Uma seção incarregável não derruba o perfil: as outras carregam, e a camada de aplicação decide como
avisar o jogador. Toda seção que passa no selo passa também pelo validador semântico, o segundo
nível da GW-25.

Um selo que falha não diz sozinho se a chave é de outra máquina ou se a seção foi adulterada. Como
a carga separa "máquina diferente" de "selo inválido" fica com o `security-engineer`
(`modos-morte.md`, §5, item 6).

**Índice perdido.** Se o índice falta ou falha no selo, o jogo o refaz lendo as seções: o
alinhamento a 4 KiB deixa achar cada uma no início de um bloco, e os campos dentro do selo dizem a
que perfil, slot e tipo ela pertence. A conferência de geração contra o índice não sobrevive a essa
reconstrução. A seção Hardcore continua presa à chave de máquina e à âncora depois dela.

### Gravação

- Gravar um slot reescreve só a seção dele. As outras seções passam byte a byte para o arquivo
  novo, sem serem abertas nem reseladas, e o índice novo vai na mesma troca.
- A troca é pela escrita atômica da GW-25 (`TODO.md`, item `E4`): o arquivo novo só substitui o
  velho depois de escrito por inteiro.
- A cadeia de três backups anda por seção: gravar um slot empurra só as versões anteriores da seção
  dele, e as outras seções dos backups ficam como estão.

### Hardcore

- **Chave de máquina só na seção Hardcore.** O selo da seção Hardcore incorpora uma chave derivada
  da máquina, ainda por KDF (T2.2). O índice e as seções normais usam a chave comum do selo, que não
  depende da máquina, e não consultam a âncora. Se o índice usasse a chave de máquina, o perfil
  inteiro ficaria preso à máquina, contra a GW-25.
- **Âncora por perfil.** A âncora da run Hardcore (sequência, run morta e quebra-cabeça usado;
  Camada 1 e §2.3a) é uma por perfil, fora do arquivo. Onde fica o bit de destravamento depende da
  resposta do líder (Pendentes do líder, abaixo).
- **Apagamento por trechos** (Camada 3 do §2.3), nesta ordem:
  1. a âncora do perfil marca a run como morta;
  2. o jogo sobrescreve, no lugar, o selo, o nonce e o cabeçalho do envelope da seção Hardcore nos
     quatro exemplares, e a seção fica incarregável; o cabeçalho do arquivo e o índice ficam de
     fora, porque sobrescrevê-los deixaria o perfil inteiro incarregável;
  3. o jogo reescreve cada exemplar, pela escrita atômica, sem a seção Hardcore e com índice novo,
     com as outras seções copiadas byte a byte;
  4. o jogo limpa da RAM o estado da sessão e volta à tela de título.

  Nenhum perfil nem exemplar é removido. Com a âncora marcada primeiro, um exemplar que uma queda de
  energia deixe de fora continua incarregável, por âncora descasada. O alinhamento a 4 KiB deixa uma
  sobrescrita cortada no meio longe dos blocos das seções normais.

### Ferramenta de inspeção e re-selo

A ferramenta da GW-25 (`TODO.md`, item `E6`) nasce na mesma fatia deste formato e lê o arquivo
seção por seção: cabeçalho, índice e cada seção, com o motivo de falha que o jogo daria. O re-selo
também é por seção. A ferramenta é de desenvolvimento e não vai no executável do jogador.

### As três garantias e o mecanismo de cada uma

| Garantia | Mecanismo que a sustenta | Critério de aceite |
|---|---|---|
| Os saves normais nunca são tocados pelo Hardcore | Gravar o Hardcore reescreve só a seção dele, as outras passam byte a byte, e a cadeia de backup anda só na seção gravada; o apagamento escreve só nos blocos da seção Hardcore, alinhados a 4 KiB | Gravar e apagar a seção Hardcore deixa iguais, byte a byte, todas as seções normais dos quatro exemplares |
| Só o slot Hardcore fica preso à máquina | A chave de máquina entra só no selo da seção Hardcore; o índice e as seções normais usam a chave comum e não consultam a âncora | Em outra máquina, todas as seções normais carregam, e só a seção Hardcore fica incarregável |
| Apagar o Hardcore não apaga o perfil | O apagamento age só na seção Hardcore dos quatro exemplares e não remove arquivo; a falha é por seção | Depois do apagamento, os quatro exemplares existem, carregam as seções normais e não têm seção Hardcore |

### Pendentes do líder

- **Onde ficam os três backups** do arquivo do perfil.
- **O alcance do destravamento do Hardcore:** por perfil ou por máquina. Por perfil, o destravamento
  cabe na âncora do perfil, como o §2.3b descreve. Por máquina, ele vale para todos os perfis da
  máquina e não cabe na âncora de um perfil só, então pede um registro próprio, com a mesma
  proteção. Nos dois casos ele fica fora de arquivo editável, como o §2.3b manda.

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
- O preenchimento até 4 KiB faz cada seção ocupar pelo menos um bloco inteiro, em cada um dos quatro
  exemplares.
- Cada gravação reescreve os exemplares por inteiro, porque a troca é atômica; as seções que não
  mudaram são só copiadas.

**Riscos / pontos de atenção:**

- A GW-25 pede um envelope binário único para save, configuração, mapa e catálogo. Este ADR o lê
  como um formato único de envelope, o do item `E1`, repetido em cada seção, e não como um envelope
  por arquivo. A leitura vai junto na ratificação, porque o alcance de uma lei é decisão do líder.
- O que conta como nome repetido (maiúscula, acento, espaço) é regra que o jogador encontra, e fica
  com o líder. A identidade dentro do selo e o hash16 usam essa mesma forma do nome; com formas
  diferentes, dois perfis aceitos como diferentes poderiam cair no mesmo arquivo.
- Apagar o índice de propósito tira das seções normais a conferência de geração. Elas não têm
  anti-rollback por desenho, porque viajam com o dono; a seção Hardcore continua presa à âncora.
- A ordem do apagamento, com a âncora primeiro, é o que fecha a janela de uma queda de energia no
  meio dele. Como a âncora é marcada sem ficar pela metade fica com o `security-engineer`.

## Reversibilidade

Hybrid. Two-way door até o primeiro save de jogador: hoje, reverter custa reescrever o §2.3 de
`modos-morte.md` e este ADR. One-way door depois: reverter pede um migrador de formato, função pura
de uma versão para a seguinte (`ADR-028`, ponto 7).

## Cross-refs

- `ADR-007` (T1.1, T1.2 e T2.2, em vigor e sem edição).
- `ADR-028`, pontos 5 (o que o save guarda) e 7 (migrador por salto).
- `docs/design/mecanicas/modos-morte.md`, §2.3 (isolamento e Camadas 1 a 3), §2.3a (quebra-cabeça
  e âncora), §2.3b (destravamento) e §5, itens 1 e 6.
- `docs/decisoes-do-lider.md`, entradas de 23/12/2026: "Extensão dos saves", "Nome dos arquivos de
  save", "Hash do nome do save e um arquivo por perfil", "Nome de perfil, letra grande e mini-mapa"
  e "Save do perfil em seções seladas em separado".
- `../../../GODS_LAWS.md`: LEI ZERO, GW-07, GW-18 e GW-25.
- `TODO.md`, itens `E1` (envelope), `E3` (validador semântico), `E4` (escrita atômica e cadeia de
  backups), `E6` (ferramenta de inspeção e re-selo), `E7` (pedido de criptografia ao GlintFx) e
  `E11` (amarra de máquina só no Hardcore).

## Fontes citadas na decisão do CTO

- Tink, amarrar o conteúdo cifrado ao contexto: https://developers.google.com/tink/bind-ciphertext.
  Recomenda dado associado, para que o conteúdo não mude de lugar sem ser notado; este ADR chega à
  mesma amarra pelo conteúdo selado, sem depender de dado associado.
- Tink, AEAD: https://developers.google.com/tink/aead.
- Meta Horizon, boas práticas de save:
  https://developers.meta.com/horizon/documentation/native/ps-save-game-best-practices/. Versão no
  save, conferência de integridade na carga, arquivo novo escrito por inteiro antes de o velho sair,
  e backup; a página não fala de seções.
- Microsoft, `ReplaceFileW`: https://learn.microsoft.com/windows/win32/api/winbase/nf-winbase-replacefilew.
  Troca de um arquivo por outro no Windows, uma das cinco plataformas da escrita atômica.

**Última revisão:** 23/12/2026: criação, pela decisão técnica do CTO de 23/12/2026, a ratificar pelo líder.
