# ADR-007: Camadas anti-tamper do save (detect-and-respond, slot-id selado, KDF na chave)

Status: Accepted
Data: 2026-06-22
Decisores: lider supremo (petrus), software-architect, backend-engineer

## Decisao

O lider adicionou 3 camadas de defesa ao save:

- **T1.1 detect-and-respond.** O carregamento do save nunca lanca excecao nem crasha diante de corrupcao ou adulteracao: distingue selo invalido, payload corrompido, versao futura demais, dado invalido e arquivo no slot errado, e devolve esse resultado para a camada de aplicacao decidir como avisar o jogador.
- **T1.2 slot-id selado.** O identificador do slot viaja DENTRO do payload selado. Carregar um save comparando o slot selado com o slot de onde o arquivo foi lido detecta arquivo copiado entre slots (por exemplo, pelo gerenciador de arquivos do sistema).
- **T2.2 KDF na origem da chave.** A chave de integridade do selo do save passa a ser DERIVADA por uma funcao de derivacao de chave, nunca embutida crua. Muda o valor do selo, nao o layout do envelope; a fonte do codigo da derivacao e trocavel sem quebrar compatibilidade, so a chave em si e sensivel.

## Consequências

**Positivas:**

- A carga do save não derruba o jogo diante de corrupção ou adulteração: devolve um motivo, e a
  camada de aplicação escolhe o aviso. É o mesmo piso do ponto 6(b) do `ADR-028`, em que dado
  externo inválido volta como resultado com erro; com o arquivo único do perfil, a falha fica do
  tamanho de uma seção (`ADR-029`, Proposed, a ratificar).
- Save gravado por versão mais nova do jogo vira recusa com motivo próprio, o de versão futura
  demais, porque os migradores só andam para a frente, um por salto (`ADR-006`; `ADR-028`, ponto 7).
- A T1.2 detecta save fora do slot de origem com um campo dentro do conteúdo selado, sem primitiva
  nova. Com um arquivo só por perfil (decisão do líder de 23/12/2026), a conferência é por seção,
  com a identidade do perfil, o tipo e a geração ao lado do slot, e pega também seção normal posta
  no lugar da seção Hardcore (`ADR-029`, Proposed, a ratificar).
- A T2.2 deixa a chave do selo sempre derivada por KDF, nunca embutida crua, e o mesmo mecanismo
  serve a outros contextos: a chave de máquina da seção Hardcore e o identificador curto dela
  também saem por KDF (`docs/design/mecanicas/modos-morte.md`, §2.3, Camada 2; `ADR-029`,
  Proposed, a ratificar).

**Negativas / aceitas como custo:**

- A T2.2 depende do selo, e o selo e a KDF só podem vir do GlintFx (LEI ZERO, GW-25), que
  ainda não os tem e não dá data. O selo é o último pedido da ordem que o líder fixou ao GlintFx em
  23/12/2026, e a GW-05 proíbe dublê até lá. Como a estrutura do envelope e o caminho de fallback
  da configuração, que o `TODO.md` dá como escrevíveis já (itens `E1` e `E5`), a classificação dos
  motivos e a comparação do slot lido com o slot selado não precisam do GlintFx.
- A lista de motivos vira contrato entre a carga, a camada de aplicação, a ferramenta de inspeção e
  re-selo (GW-25) e o catálogo de texto (GW-39): cada motivo novo mexe nos quatro e pede teste. O
  `ADR-029` (Proposed, a ratificar) já soma quatro motivos.
- A KDF não torna a chave secreta. O GusWorld é AGPL, e o código que carrega a chave é público
  (resposta do GlintFx pelo bus de 25/08/2026, registrada em `TODO.md`, item `E7`): quem lê o fonte
  e o executável refaz a derivação. O selo com chave derivada vale contra a corrupção acidental e o
  editor casual, não contra o editor determinado (adversários A1 a A3 de
  `docs/_processo/opcoes-protecao-save.md`), coerente com a GW-25, que só deixa prometer detecção.
- Na seção Hardcore, a chave de máquina sai de um valor do computador (decisão do líder de
  24/12/2026, 18:48). Reinstalar o sistema ou trocar peça pode mudar esse valor; se ele muda, muda
  a chave e a seção fica incarregável, e o jogador é avisado disso antes de começar o Hardcore.

**Riscos / pontos de atenção:**

- As três linhas não recusam cópia mais velha do mesmo slot devolvida ao lugar, porque ela tem selo
  válido, slot certo e chave certa. A geração do `ADR-029` (Proposed, a ratificar) pega a seção mais
  velha enxertada num arquivo novo, não o arquivo inteiro restaurado; as seções normais não têm
  anti-rollback por desenho, porque viajam com o dono; e, no Hardcore, quem devolve a pasta de dados
  inteira escapa da recusa de cópia antiga (`ADR-029`, Riscos), com o jogo mantido sem o chip de
  segurança (entrada de 24/12/2026, 20:03, de `docs/decisoes-do-lider.md`).
- "Camada", na proteção do save, nomeia três conjuntos no corpus: as T1.1, T1.2 e T2.2 deste ADR,
  as Camadas 1 a 3 do Hardcore (`modos-morte.md`, §2.3) e as três fases de proteção da GW-25, que a
  entrada de 23/12/2026, 18:45, de `docs/decisoes-do-lider.md` chama de "as três camadas". Citar
  cada linha pelo código evita a troca.
- **Em aberto:** a primitiva da KDF e os parâmetros dela. O HKDF-SHA-256 é só o que o GlintFx
  descreveu para o envelope dele (bus `gusworld_ia_autocomm`,
  `archive/20261223-1855-glintfx-resposta-protecao-do-save.md`), sem escolha do GusWorld; o pedido
  formal sai quando a fatia do envelope começar (`TODO.md`, item `E7`).
- **Em aberto:** de onde vem a base que a KDF deriva. O GlintFx deixa a chave e a política com o
  jogo, e o lugar da base não está decidido.
- **Em aberto:** como a chave troca depois do primeiro save de jogador: por caminho de migração que
  confere com a chave velha e sela de novo com a nova, ou por quebra de compatibilidade
  (Reversibilidade, abaixo).
- **Em aberto:** o que o jogador vê e o que o jogo oferece em cada motivo. O texto sai pelo
  catálogo da GW-39 e não promete mais que detecção (GW-25). O catálogo já tem dois avisos para
  save que não carrega: o de save danificado, com a opção de tentar recuperar pela cadeia de
  backups, e o de save de versão mais nova, só com Cancelar (`resources/translations/pt_br.md`,
  chaves `SAVE_LOAD_WARN_DAMAGED`, `SAVE_LOAD_RECOVER_TRY` e `SAVE_LOAD_WARN_VERSION`). Qual motivo
  usa qual aviso, e o texto dos motivos que não usarem nenhum dos dois, não estão decididos.
- **Em aberto:** o nome do motivo da geração, que o `ADR-029` deixa para a fatia de código.
- **Em aberto:** qual valor do computador entra na chave de máquina do Hardcore. A decisão de
  24/12/2026, 18:48, fixa só que é um valor do computador, e o GlintFx aceita o valor dado pelo
  jogo.

## Reversibilidade

Hybrid. Two-way door até o primeiro save de jogador: hoje o código não lê nem grava save, não tem
selo, e não existe save de jogador; reverter custa editar este ADR e o que se apoia nele, o
`ADR-006` (que remete a KDF para cá), o `ADR-029` e o §2.3 de
`docs/design/mecanicas/modos-morte.md`. One-way door depois, nas linhas que viram dado gravado
(`TODO.md`, item `E1`). A T1.2 põe o slot dentro do conteúdo selado, e mudá-lo de lugar ou
removê-lo pede um migrador de formato, função pura de uma versão para a seguinte (`ADR-028`,
ponto 7). A chave da T2.2 sela todo save gravado: a fonte do código da derivação troca sem quebrar
compatibilidade só enquanto derivar a mesma chave, porque o algoritmo, o contexto e os parâmetros
da derivação determinam a chave. Trocar a chave, ou qualquer um deles, sem caminho de migração
deixa todo save já gravado com selo inválido: é quebra de compatibilidade sentida pelo jogador, que
entra na Fase 0 de `DEPLOY_CHECKLIST.md` como quebra de compatibilidade sentida pelo jogador, sobe o
componente A da versão (GW-23; Fase 2 do mesmo checklist) e, ao ser publicada, cai na Fase 3 do mesmo
checklist, passo irreversível. A T1.1 não grava nada: é comportamento da carga, e a lista de
motivos e a forma de devolvê-los trocam com código e teste, sem migrador, dentro do ponto 6(b) do
`ADR-028`.
