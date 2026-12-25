# Modos de Morte (MODOS-MORTE) — sistema de fail-state escalonado por dificuldade

**Status:** CANÔNICO em §1 a §5, por decisão do líder em 24/08/2026 (`TODO.md`, item `G3`): "do desenho antigo dos modos de morte sobrevive todo o design (§1 a §5 de `docs/design/mecanicas/modos-morte.md`: os quatro modos, dificuldade fixa por save, quebra-cabeça de última chance no Hardcore, três marcos do Difícil, enquadramento narrativo, e as sete sinalizações abertas do §5)". ⚠️ **Ressalva de contagem, decidida pelo líder em 25/08/2026:** o `G3` conta sete, mas duas delas já estavam fechadas dentro do §5 quando ele foi escrito; **as abertas são CINCO**, e a lista está logo abaixo.

**Nada aqui está implementado.** Canonizar o design não é o mesmo que construir: não existe uma linha de código de jogo neste projeto (confirmado em `CLAUDE.md`, seção "Estado atual do repositório"). O plano de implementação ainda não foi escrito: nasce como item novo da tabela, re-derivado sobre a espinha de cinco camadas (GW-17), quando a onda do núcleo de regra chegar.

**Cinco das sete sinalizações do §5 continuam abertas: quatro por inteiro, uma agora só em parte.** A canonização do design (`G3`) não tinha decidido nenhuma delas; são decisões do líder. **Duas já estavam fechadas dentro do próprio §5, e por isso não contam:** a (1), unlock do Hardcore em arquivo editável, foi **rejeitada pelo líder**; a (2), a contradição do kernel-panic puzzle, foi **resolvida em 10/07/2026**. Seguem **totalmente** abertas a (3) locais reais de respawn do Difícil, a (5) magnitude dos percentuais e do `N=3`, a (6) mecanismo da âncora e da chave de máquina, e a (7) o que "sobrevive" significa no puzzle. **Decisão do líder em 25/08/2026: essas quatro ficam paradas até a onda de combate**, porque dependem de coisa que ainda não existe (level design, balanceamento medido), e decidir agora seria decidir no escuro. **A (4), gatilho "Dormir", teve DUAS decisões fechadas pelo líder nesta mesma data (25/08/2026), na rodada seguinte da mesma conversa:** dormir vira mecânica própria (não beat narrativo) e custa tempo (o relógio do jogo corre enquanto se dorme), mas o RESTO dela (onde se dorme, se pode ser interrompido, quanto tempo custa, se o jogador usaria) ficou **bloqueado aguardando resposta do Gus Dragon pelo bus** (issue 8, enviada em 25/08/2026), não a onda de combate. Texto completo da (4) no fim do §5.

**Referências a código do projeto anterior, em §1 a §5, são intenção descrita, não arquivo consultável (GW-01):** o texto cita, ao longo do corpo, infraestrutura do `gusworld_legacy` que não existe aqui ou que mudou de identidade neste projeto. `FsSaveStore`, o esquema de save V4 para V5 com o migrador dele, e caminhos como `gus/domain/save/save_data.hpp` são código do projeto anterior: pela GW-01 não são arquivo consultável, são descrição de intenção. `ADR-006` existe hoje em `docs/tech/adr/` (importado do `gusworld_legacy`), mas descreve HMAC-SHA256 escrito em casa, revogado pela GW-25 (a cripto vem do GlintFx, não se escreve em casa nem se vendoriza). A spec de segurança de save vigente é a GW-25 do `GODS_LAWS.md` (não confundir com `ADR-014`, o *Runtime de diálogo POCO*), que o `pillars.md` já cita corretamente. A criptografia vem do **GlintFx**, nunca de biblioteca de terceiro vendorizada.

**Escopo:** expande o Pillar 4 (`pillars.md`, seção "Game over") de 2 níveis (Normal/Hard) pra **4 níveis** (Fácil/Médio/Difícil/Hardcore), cada um com consequência mecânica própria pra morte de Gus. NÃO é escopo do M7-COSTURA (canon já registrado — o M7 mantém o placeholder simples "volta pra cidade").

**Cross-refs:** `docs/design/pillars.md` Pillar 4; `docs/design/mecanicas/economia.md` §3 (Hospital/derrota — base do Médio); memória `project_morte_dificuldade_canon` (decisão original do líder, 2026-07-03); `docs/narrative/deep/dragon-victory-deep.md` (o clímax que nenhum modo pode furar); item `MODOS-MORTE` no `TODO.md` (hoje só referenciado no roadmap PI10 + no item COMBATE-TEORIA-JOGOS #6, sem linha de tabela própria ainda — sugiro abrir a linha ao canonizar esta spec).

---

## §1. Os 4 modos (recap do canon fechado)

| Modo | Trigger de morte | Consequência mecânica | Depende de |
|---|---|---|---|
| **Fácil** | Gus HP=0 | Volta o **último save** (game over clássico JRPG) | Save I/O em disco (✅ já existe, M2) |
| **Médio** *(default, §2.1)* | Gus HP=0 | **Whiteout estilo Pokémon**: acorda no Hospital com perdas (safe mode 13% HP-máx grátis OU dívida plafonada ~72cr — `economia.md` §3.3) | Motor de Hospital/dívida implementado (canon no doc, código ainda não construído) |
| **Difícil** | Gus HP=0 | **Respawn deslocado + stats quase-zero**, local depende de quem deu o golpe final: criatura → Selve Sombria; humano → casa destruída. Recuperação por marcos (§2.4) | Sistema de dificuldade (§2.2) + detecção criatura/humano (§3.1) + locais reais (level design) |
| **Hardcore/Hell** | Gus HP=0 (destravado por perfil, só depois de terminar no Difícil sem baixar a dificuldade, e só na máquina em que isso aconteceu, §2.3b) | **Kernel-panic puzzle como última chance** (RESOLVIDO 2026-07-10, §2.3a): resolve = sobrevive; falha = **permadeath**. Save isolado, anti-rollback offline (âncora out-of-band + machine-binding) + wipe por trechos (§2.3) | Vitória final no Difícil (conteúdo de fim-de-jogo, bem à frente no roadmap) |

**Oferta do Fácil (decisões do líder de 23/12/2026 e de 24/12/2026; regra geral em `docs/design/pillars.md`, Pilar 4, seção "Game over"):** só no Fácil, depois de três derrotas na mesma luta, o jogo oferece seguir a história como se o jogador tivesse vencido, sem prêmio. Essa vitória sem prêmio ainda entrega o que a história exige (`docs/decisoes-do-lider.md`, entrada "Porta soterrada, rotas, sussurro e vitória sem prêmio"). Quem recusa continua tentando, com a volta ao último save de sempre. As duas lutas finais, a do Sterling e a do Patch-Zero, ficam fora da oferta. Aceitar a oferta conta como luta pulada (`docs/decisoes-do-lider.md`, entradas "Respostas ao acordar: conquistas, catedrais, final e save" e "Dificuldade: baixar, Hardcore e luta final", de 24/12/2026; o efeito nas conquistas está em `conquistas.md` §5.11). É uma oferta que o jogador aceita ou recusa, à vista, e a dificuldade não muda sozinha (corte `C-06`).

---

## §2. Decisões do líder (2026-07-10) — congeladas, incorporadas

### 2.1 Dificuldade default = Médio

Jogo novo nasce em Médio. Fácil e Difícil são escolha explícita; Hardcore não aparece nessa lista (é unlock separado, §2.3).

### 2.2 Dificuldade escolhida na criação do save, que só pode baixar + UX de aviso

A dificuldade é escolhida na criação do save, e o jogo nunca a muda sozinho (corte `C-06`). Depois, o jogador pode **baixá-la** a qualquer hora e **quantas vezes quiser**, sempre com aviso e confirmação, e **nunca subi-la**; no save Hardcore ela **não muda** (decisões do líder de 23/12/2026, entrada "Revisão do desenho do jogo, itens 1 a 17", item 15, e de 24/12/2026, entradas "Dificuldade: baixar, Hardcore e luta final" e "Baixar quantas vezes quiser, e aviso do GlintFx sobre o mapa"). O aviso de baixar diz que as conquistas das dificuldades mais altas se perdem naquele jogo salvo (`conquistas.md` §5.8 e §5.12). Onde/quando se escolhe: ver §3.2 (encaixe na tela de título / SAVE-LOAD-UI).

**Aviso #1 — texto inline, sempre visível enquanto o jogador navega as opções** (legenda fixa abaixo da lista de dificuldades, mesmo padrão visual de legenda da tela de título):

> *"Depois de começar, você pode baixar a dificuldade quantas vezes quiser, mas nunca subir."*

**Aviso #2 — splash de confirmar/cancelar**, disparado ao selecionar uma dificuldade (ANTES de criar o save de fato). Reusa o componente `.confirm-pill`/`.confirm-title` já estabelecido (mesma família visual do "comecar novo jogo?" do `title_menu.hpp` e do "sobrescrever save?" do `save_load_menu.hpp`) — variante **informativa**, não `danger` (não é uma ação destrutiva, é uma decisão positiva):

> **Título:** "Confirmar dificuldade: [Médio]"
> **Corpo:** "Depois, dá pra baixar a dificuldade, mas nunca subir. Se baixar, este save deixa de ganhar algumas conquistas."
> **Botões:** `[Confirmar]` `[Cancelar]`

Quando a escolha é **Fácil**, o corpo do aviso #2 é outro (o título e os botões ficam como acima): "O Fácil é a dificuldade mais baixa: ela não muda neste save. Algumas conquistas não acontecem no Fácil."

`Cancelar` volta pra tela de seleção (não pra tela de título). `Confirmar` grava a dificuldade escolhida no `SaveData` novo (§3.2) e prossegue pro jogo.

**Aviso de baixar: confirmação quando o jogador pede para baixar a dificuldade.** Não aparece no save Hardcore, em que a dificuldade não baixa. `[Fácil]` é o lugar do nome da dificuldade para a qual o save baixa.

> **Título:** "Baixar para [Fácil]?"
> **Corpo:** "Depois não dá pra subir de novo. Este save deixa de ganhar as conquistas que pedem uma dificuldade maior. As de história e de coleta continuam. As que você já ganhou ficam no seu álbum."
> **Ao sair do Difícil, o aviso diz também:** "Este save também não vai mais destravar o Hardcore."
> **Botões:** `[Baixar]` `[Cancelar]`, com o foco em `Cancelar`

O corpo do aviso #2 e o aviso de baixar, com a linha a mais ao sair do Difícil, são os textos aprovados pelo líder em 24/12/2026 (`docs/decisoes-do-lider.md`, entrada "Dificuldade mínima das conquistas de luta e textos de aviso"). A linha a mais acompanha o §2.3b: o save que sai do Difícil antes do fim não destrava o Hardcore. A variante visual do aviso de baixar, informativa ou de perigo, ainda não foi decidida.

**Descrições curtas por opção** (texto de apoio na própria lista, uma linha por modo — proposta de copy, `narrative-designer`/líder pode polir depois):

- **Fácil** — "Se você perder, volta pro seu último save."
- **Médio** *(recomendado)* — "Se você perder, acorda no Hospital. Custa um pouco de crédito."
- **Difícil** — "Se você perder, acorda longe e bem fraco. Precisa se recuperar aos poucos."

### 2.3 Hardcore isolado + puzzle de última chance + anti-rollback offline + wipe por trechos

**Atualização do líder (2026-07-10, após pesquisa de referência):** o objetivo passou a ser o **máximo de anti-rollback que dê pra fazer OFFLINE**. Servidor/always-online foi **rejeitado deliberadamente** — furaria a soberania de dado do projeto (regra cross-project de execução local, memória `feedback_execucao_local_cross_platform`: o mecânico pode ser 100% offline, só a inferência de LLM é dependência externa irredutível — não é o caso aqui). A ameaça real que esta mecânica precisa derrotar é o **cheater CASUAL** (copiar a pasta de save antes de arriscar a run, restaurar se morrer) — não um adversário forense. 3 camadas complementares, defesa-em-profundidade; **nenhuma delas, nem as 3 juntas, é forense-proof offline** (ver caveat no fim).

**Isolamento:** Hardcore vive num **slot dedicado próprio**, fora da lista de 6 manuais + Auto do SAVE-LOAD-UI — os saves normais nunca são tocados por essa mecânica. Proponho **1 único slot Hardcore** (nome lógico `"hardcore"`, guardado com os outros espaços de save no arquivo único do perfil), não uma lista — coerente com a moldura narrativa ("a run canônica já terminou", é um epílogo de uma vida só por vez). Se o líder quiser múltiplas runs Hardcore simultâneas, vira `hardcore_1..hardcore_N`, e a regra de no máximo uma seção Hardcore e a âncora passam a ser por run em vez de por perfil; deixo como proposta mínima. O arquivo único do perfil se chama `[hash16].gw.sv`: o hash de 16 sai do nome do perfil, e o jogo recusa nome de perfil repetido (`docs/decisoes-do-lider.md`, entradas "Extensão dos saves", "Nome dos arquivos de save", "Hash do nome do save e um arquivo por perfil" e "Nome de perfil, letra grande e mini-mapa", de 23/12/2026). Nomes de perfil que diferem só em maiúscula ou acento são nomes diferentes (entrada "Respostas ao acordar: ratificação, código e perfis de jogador", de 24/12/2026).

**O arquivo do perfil em seções seladas em separado** (decisão técnica do CTO de 23/12/2026, a ratificar pelo líder; `docs/decisoes-do-lider.md`, entrada "Save do perfil em seções seladas em separado"; os pontos da revisão de segurança do mesmo dia vão junto na ratificação; disposição completa em `docs/tech/adr/ADR-029-save-do-perfil-em-secoes-seladas.md`). O `[hash16].gw.sv` tem um cabeçalho, um índice selado e N seções, uma por espaço de save, com no máximo uma seção Hardcore. Cada seção é um envelope próprio, com nonce e selo só dela, alinhada a 4 KiB: nenhum bloco de 4 KiB guarda bytes de duas seções. O corpo de cada seção vai cifrado e autenticado, não só selado: o envelope que o GlintFx descreveu usa ChaCha20-Poly1305 e HKDF-SHA-256 (bus `gusworld_ia_autocomm`, mensagem do GlintFx de 23/12/2026, 18:55, sobre a proteção do save), e nada dele existe hoje.

Dentro do conteúdo selado de cada seção vão a identidade do perfil (o nome na mesma forma que o jogo usa para recusar nome repetido), o slot, o tipo e a geração, sem depender de dado associado da cifra. A carga compara a identidade inteira com a do índice e com a do perfil aberto, e o hash16 dela com o nome do arquivo, porque comparar só o hash16 deixaria passar dois nomes de mesmo hash16; confere slot, tipo e geração contra o índice; e assim detecta seção trocada de slot, seção enxertada e arquivo renomeado. A chave que confere o selo sai da posição no índice, nunca de campo da seção: a posição do Hardcore usa a chave de máquina, e as outras, a chave comum. Seção normal com dificuldade Hardcore no estado é recusada, e o contrário também. A falha é por seção: aos motivos da T1.1 do `ADR-007` somam-se "perfil trocado", "máquina diferente", "âncora descasada" e "âncora ausente", e uma seção incarregável não derruba as outras. Um índice perdido é refeito lendo as seções: cada seção é provada contra as duas chaves e só vale se o tipo selado bater com a chave que a provou; um slot que aparece duas vezes é recusado, sem escolher entre as seções; e a seção Hardcore continua conferida pela chave de máquina e pela âncora.

A âncora da run Hardcore (Camada 1 e §2.3a: identificador da run, sequência, run morta, quebra-cabeça usado) é uma por perfil, fora do arquivo, e o destravamento (§2.3b) vale por perfil e fica na máquina em que foi ganho, sem acompanhar o perfil para outro computador (decisões do líder de 24/12/2026, entrada "Respostas ao acordar: conquistas, catedrais, final e save", e das 16:45).

As três garantias do isolamento, cada uma com o mecanismo que a sustenta:

- **Os saves normais nunca são tocados pelo Hardcore.** Gravar o slot Hardcore reescreve só a seção dele: as seções normais passam byte a byte para o arquivo novo, sem serem abertas nem reseladas, pela escrita atômica da GW-25, e a cadeia de backup anda só na seção gravada. O apagamento por trechos (Camada 3) escreve só nos blocos da seção Hardcore, e o alinhamento a 4 KiB deixa os blocos das seções normais fora dessa escrita, mesmo que ela seja cortada no meio.
- **Só o slot Hardcore fica preso à máquina.** A chave de máquina entra só no selo da seção Hardcore (Camada 2). O índice e as seções normais usam a chave comum do selo, que não depende da máquina, e não consultam a âncora.
- **Apagar o Hardcore não apaga o perfil.** A Camada 3 age só na seção Hardcore dos quatro exemplares (o principal e os três backups) e não remove perfil nem exemplar. Como a falha é por seção, as seções normais carregam mesmo com a seção Hardcore incarregável.

#### 2.3a Kernel-panic puzzle como última chance — RESOLVIDO 2026-07-10

Contradição do §4 (pillars.md original vs canon 2026-07-03) **resolvida a favor da opção (a)** que eu havia recomendado: o Hardcore **NÃO** é permadeath incondicional no instante em que HP=0. Ao chegar HP=0 em Hardcore, dispara-se o **kernel-panic puzzle** (o mini-jogo de recompilação já previsto no `pillars.md` original — sequência puzzle pra "reboot"):

- **Resolve o puzzle → sobrevive.** Proposta de detalhe (não fechada, ver §5): Gus revive no lugar, sem wipe, com HP/stats no mesmo piso "quase-zero" do respawn do Difícil (§2.4, 5% — reusa o número, não duplica conceito).
- **Falha o puzzle → permadeath de verdade**, dispara as 3 camadas abaixo (anti-rollback + wipe por trechos).
- **A chance é ÚNICA por run (decisão do líder 2026-07-10):** o puzzle só aparece na PRIMEIRA vez que HP=0 no Hardcore. Sobreviveu ao puzzle uma vez → se morrer DE NOVO depois, NÃO há puzzle: **permadeath direto**. Impl (Fase 4): flag `puzzle_used` na **ÂNCORA selada** (4º campo, junto do `run_dead` — decisão do líder 2026-07-10), setada ao resolver — a partir daí HP=0 = fim. É o que a copy do aviso comunica ("última chance de retorno", chance única).
- **Fechar o jogo no meio do quebra-cabeça não é fuga** (decisão do líder, 07/12/2026, por `AskUserQuestion`, opção escolhida: *"Volta no mesmo ponto (Recomendado)"*; `docs/decisoes-do-lider.md`, linha 46). Se o jogo deixa de rodar no meio do quebra-cabeça, por fechamento ou por queda de energia, ao reabrir o slot Hardcore o quebra-cabeça volta exatamente como estava, com os movimentos já feitos. A chance única fica sem fuga, e queda de energia não pune.
  - **O andamento é guardado no slot Hardcore a cada movimento**, e também no instante em que o quebra-cabeça começa, antes do primeiro movimento: sem essa primeira gravação, fechar antes de mexer devolveria o jogador ao último save anterior à luta, e a chance única teria fuga.
  - **Cada gravação usa a escrita atômica com cadeia de backups da GW-25.** Se a energia cai durante uma gravação, reabre o último movimento gravado por inteiro, e a queda não conta como falha do quebra-cabeça.
  - **Carregar o slot Hardcore com o quebra-cabeça em andamento reabre o quebra-cabeça**, nunca o mapa nem o último save anterior à luta. É a única exceção à regra de que a luta não entra no save (`docs/design/mecanicas/save-por-local.md` §1.3) e fica fora da regra de lugar (`save-por-local.md` §1.2): dentro de uma dungeon de intensidade total, o quebra-cabeça não é trocado pela porta.
  - **Exigência para a Camada 1 (abaixo):** a âncora precisa acompanhar cada gravação do andamento, senão restaurar uma cópia do arquivo do perfil feita no meio do quebra-cabeça reabriria a fuga. O como fica com o `security-engineer` (§5, item 6) e depende da primitiva de cifra que o GlintFx ainda não tem (GW-25): é pedido já registrado ao GlintFx, sem contorno.
  - **Decisão pendente do líder:** onde e em que estado o Gus volta ao jogo depois de resolver um quebra-cabeça retomado, em especial dentro de uma dungeon de intensidade total, onde o save normal só existe na porta. Depende do detalhe do "sobrevive", que segue aberto (§5, item 7).

**Copy do aviso HARDCORE_WARN_* — APROVADA pelo líder 2026-07-10 (ux-writer; entra no catálogo i18n na Fase 4, quando o Hardcore for construído):** splash denso, 4 bullets (1 por risco), variante `.danger`, card MAIOR que o `.confirm-pill` padrão, **foco default = Cancelar**. Título "Jogar em Hardcore?" / intro "Antes de continuar, veja o que muda:". Bullets: (1) **permadeath-chance-única** = *"Ao chegar a 0 de HP, você tem UMA última chance de retorno: resolver um puzzle. Conseguir = sobrevive. Mas é única — falhar, ou morrer de novo depois, = fim definitivo, sem volta."* (ajuste do líder ao rascunho do ux-writer, incorporando a unicidade); (2) save apagado na morte, que o jogo não consegue mais carregar (decisão do líder de 24/12/2026, entrada "Respostas ao acordar: save Hardcore"); (3) unlock preso à máquina (reinstalar/trocar PC perde); (4) save isolado + dificuldade fixa. Botões "Sim, jogar Hardcore" / "Cancelar".

Antes de começar o Hardcore, o aviso diz também ao jogador que reinstalar o sistema ou trocar peça pode invalidar o save, que fica preso a um valor do computador (decisão do líder de 24/12/2026, entrada "Valor que prende o save do Hardcore").

O puzzle **É** a "morte condicional" que o Pillar 4 original já previa — não é elemento novo, é o gancho antigo reencaixado no Hardcore em vez de ficar solto num "Hard mode" genérico que os 4 níveis substituem. Preserva a agência mecânica coerente com Pillar 1 (lógica vence força) em vez de a run acabar só por um dado de HP.

**Camada 1 — âncora monotônica out-of-band (a que de fato rejeita a cópia restaurada; as outras 2 são reforço):**

- Um contador/hash de sequência é guardado **FORA do arquivo do perfil**, numa âncora por perfil, num local diferente da pasta de saves (ex.: keychain do SO, ou um arquivo escondido em outra pasta — a escolha exata do mecanismo por SO é detalhe de implementação). O GlintFx ofereceu a segunda marca da recusa de cópia antiga em outro lugar da pasta de dados e recusou o cofre de senhas do sistema (bus, mensagem de 23/12/2026, 18:55).
- O save Hardcore embute a MESMA sequência e o MESMO identificador de run da âncora + um nonce, selados junto com o payload, no envelope da seção Hardcore (envelope do GlintFx, GW-25, `ADR-029`; cross-ref também `ASSETS-SELO-F2`, que reusa a mesma base de selo pra outro fim). O identificador de run é sorteado a cada run nova, com os bytes aleatórios que o GlintFx entrega, e uma seção de outra run não bate com a âncora.
- **Ao carregar:** a sequência dentro do save precisa **bater** com a âncora externa, ou ser a âncora mais um: nesse caso a carga puxa a âncora para ela antes de o jogo seguir, porque é a gravação que uma queda de energia cortou entre a seção e a âncora. Restaurar só o save Hardcore (backup antigo, cópia manual da pasta) sem a âncora correspondente — ou com sequência mais antiga que a âncora viva — causa descasamento e o load é **REJEITADO** (motivo "âncora descasada", novo ao lado dos da T1.1 do `ADR-007`).
- **Abrir e avançar:** o save Hardcore usa o "abrir e avançar" que o GlintFx oferece, em que a geração sobe ao carregar, mesmo que, conforme a forma exata, uma queda de energia entre a carga e a gravação seguinte possa recusar a run (decisão do líder de 24/12/2026, entrada "Respostas ao acordar: save Hardcore"). Nesse caso, e só nele, a queda de energia pode punir: é a exceção à regra do §2.3a de que ela não pune (decisão do líder de 07/12/2026).
- **Ordem da gravação normal do Hardcore:** a seção com a sequência N+1 vai primeiro, pela escrita atômica; só depois a âncora avança para N+1, com descarga forçada ao disco. Marca que tira uma chance (run morta, quebra-cabeça usado) segue a ordem inversa: vai para a âncora primeiro, com descarga forçada ao disco, e só depois para a seção (a morte, abaixo e na Camada 3). A puxada de um passo na carga só avança a sequência e nunca limpa marca. A assimetria é declarada: na gravação, uma queda de energia deixa a seção um passo à frente, o que a carga aceita; numa marca, uma queda depois da descarga deixa a marca já valendo. O resultado de um movimento do quebra-cabeça só aparece na tela depois que a marca dele está no disco, como a gravação do início do quebra-cabeça (§2.3a): uma queda antes disso reabre o último movimento gravado, sem o jogador ter visto se o movimento falhava.
- **Âncora ausente ou corrompida:** a seção Hardcore fica incarregável, com o motivo próprio "âncora ausente", e isso não libera o destravamento do Hardcore.
- **No permadeath (falha do puzzle §2.3a):** a âncora é atualizada pra marcar aquela run como **MORTA** (sequência final), num campo próprio, gravada com descarga forçada ao disco (fsync ou o equivalente de cada sistema) e relida antes de qualquer sobrescrita. Uma seção Hardcore de run marcada morta é recusada com qualquer sequência, inclusive a âncora mais um. Qualquer cópia do save Hardcore restaurada depois — mesmo intacta byte-a-byte — não bate mais com a âncora viva e é recusada. Por isso a tolerância de um passo não revive run morta: a marca de morta recusa qualquer sequência, uma seção de outra run tem outro identificador, e uma cópia restaurada é sempre mais velha que a âncora, nunca um passo à frente. Pelo mesmo motivo a puxada não devolve o quebra-cabeça: a marca de quebra-cabeça usado chega à âncora antes da seção que a reflete, e a puxada nunca limpa marca.
- **A MESMA âncora guarda o unlock do Hardcore** (ver §2.3b — sem arquivo soft separado); o destravamento vale por perfil e não acompanha o perfil para outro computador (§2.3b; decisões do líder de 24/12/2026).

**Camada 2 — machine-binding:** o selo da **seção Hardcore** passa a incorporar uma chave derivada **da máquina**, não só do conteúdo; essa chave continua derivada por KDF, como a T2.2 do `ADR-007` pede, com a primitiva vinda do GlintFx (GW-25). O índice e as seções normais usam a chave comum do selo, que não depende da máquina: os saves normais viajam com o dono, e só o slot Hardcore fica preso à máquina. Se o índice usasse a chave de máquina, o perfil inteiro ficaria preso a ela. Efeito colateral desejado: levar o arquivo do perfil pra outro PC deixa a seção Hardcore incarregável, com o motivo "máquina diferente", enquanto as seções normais carregam lá como aqui; reforça a Camada 1 sem depender de rede. Um selo que falha não diz sozinho se a chave é de outra máquina ou se a seção foi adulterada. Para a mensagem, o cabeçalho da seção Hardcore leva um identificador curto da chave, derivado por KDF da chave de máquina junto com a identidade do perfil e coberto pelo selo, que não expõe o identificador da máquina nem é o mesmo em todos os perfis dela: se ele difere do desta máquina, o motivo é "máquina diferente"; se é igual e o selo falha, "selo inválido". Ele só escolhe a mensagem, nunca a chave, que sai da posição no índice (isolamento, acima), e nos dois casos a seção fica incarregável. A parte por seção desta camada é decisão técnica do CTO de 23/12/2026, a ratificar pelo líder (`ADR-029`); o identificador de chave e a chave pela posição vêm da revisão de segurança do mesmo dia.

**Camada 3 — wipe por trechos (otimização aprovada pelo líder):**

A parte por seção abaixo (só a seção Hardcore, a reescrita dos exemplares sem ela e nada removido) é decisão técnica do CTO de 23/12/2026, a ratificar pelo líder (`ADR-029`); a ordem, com a âncora primeiro, e a retomada na carga vêm da revisão de segurança do mesmo dia e vão junto na ratificação. A exceção à escrita atômica é decisão do líder de 24/12/2026 e está escrita na GW-25.

- Não é preciso zerar a seção Hardcore inteira, nem mexer no resto do arquivo do perfil. Basta sobrescrever, no lugar, **o selo + o nonce anti-rollback + o cabeçalho da seção Hardcore**, que é o cabeçalho do envelope dela, nunca o cabeçalho do arquivo nem o índice, porque esses deixariam o perfil inteiro incarregável. Isso já torna a seção **incarregável** (a carga recusa toda seção sem selo válido, pela T1.1 do `ADR-007`), e, como a falha é por seção, o perfil segue abrindo com as seções normais. Instantâneo mesmo em mídia lenta (HDD antigo) — o objetivo é "incarregável", não "sem resquício de dado em disco" (saves são poucos KB; zerar tudo não protegeria mais que zerar o essencial).
- Cobre os 4 exemplares do arquivo do perfil (primário + `backup1..backup3`, os três backups em arquivos ao lado do primário, pela decisão do líder de 24/12/2026 — senão a morte "final" seria revertível pela carga a partir de um backup).
- A sobrescrita escreve só nos blocos da seção Hardcore: com o alinhamento a 4 KiB, uma sobrescrita cortada no meio por queda de energia não alcança os blocos das seções normais.
- **Ordem:** primeiro a âncora marca a run como morta (Camada 1), com descarga forçada ao disco, e o jogo relê a âncora para confirmar a marca; só então vem a sobrescrita nos 4 exemplares; depois cada exemplar é reescrito, pela escrita atômica, sem a seção Hardcore e com índice novo, com as seções normais copiadas byte a byte. Com a âncora marcada primeiro, um exemplar que uma queda de energia deixe de fora continua incarregável, por âncora descasada.
- **Apagamento idempotente, retomado na carga:** se a carga acha a run morta na âncora e ainda há seção Hardcore, inteira ou já sobrescrita, num dos exemplares, ela recusa a seção e refaz a sobrescrita e a reescrita; repetir um passo já feito não muda o resultado.
- **Exceção à escrita atômica da GW-25:** a sobrescrita no lugar é o único passo que não passa pela escrita atômica, e só existe no apagamento. Ela é segura porque não grava dado que vá ser carregado: a âncora já marca a run como morta antes dela, então qualquer estado que uma queda deixe (nada sobrescrito, metade ou tudo) mantém a seção Hardcore incarregável; ela escreve só nos blocos da seção Hardcore; e a reescrita atômica vem logo depois, retomada na carga se faltar. A GW-25 admite essa exceção, só para esse caso (emenda de 24/12/2026, aprovada pelo líder).
- Zerar o corpo inteiro da seção Hardcore segue permitido como reforço barato opcional, **N=3 passadas** (mesma profundidade da cadeia de três backups, por consistência de convenção): zero / random / zero. O reforço fica dentro dos blocos da seção Hardcore, porque o resto do arquivo guarda os saves normais. Não é o mecanismo principal (a Camada 3 essencial é o overwrite do selo/cabeçalho); **N=3 é proposta minha, a fixar na onda de balanceamento junto com os percentuais do §2.4** (não canon fechado).
- Depois do wipe: **nenhum perfil nem exemplar é removido**, e os 4 exemplares seguem com os saves normais e sem a seção Hardcore + **limpa da RAM o estado** da sessão ativa + devolve o jogador pra tela de título (não há "continuar" possível pra aquele run).

**Caveat honesto (documentar sempre que essa feature for citada/exibida):**

- **Nenhuma das 3 camadas, nem juntas, é forense-proof offline.** Contra quem **snapshota a máquina inteira** (clone de disco, snapshot de VM, backup do SO antes de morrer — âncora out-of-band incluída no snapshot), nada impede restaurar tudo junto de volta a um estado anterior. **Só um servidor autoritativo resolveria isso de verdade** — é por isso que o Diablo hardcore usa servidor — e essa rota foi **rejeitada deliberadamente** pela soberania de dado do projeto: trade-off consciente, não descuido.
- Em **SSD/CoW/journaling**, o bloco físico antigo do trecho sobrescrito pode não ser fisicamente destruído (mesma ressalva de sempre — vale menos aqui, porque o alvo agora é "invalidar o selo", não "destruir o dado").
- **O que isso DE FATO derrota:** o cheater casual — copiar a pasta de saves antes de arriscar a run, restaurar se morrer. Cobre a esmagadora maioria dos jogadores; não cobre quem ativamente clona a máquina/VM pra burlar.
- Nunca vender essa feature como "impossível recuperar" em texto pro jogador — a copy do "Game Over Hardcore" (fora do escopo desta spec, narrativo) deve refletir "esse jogo salvo acabou" sem prometer indestrutibilidade técnica.

#### 2.3b Unlock do Hardcore — SEM profile.json (rework 2026-07-10)

A proposta anterior desta spec (arquivo `profile.json` novo, JSON legível, fora do save) foi **rejeitada pelo líder**: um flag "zerou o Difícil" num arquivo soft/editável a mão destruiria a integridade do Hardcore — destravar viraria trivial (edita o JSON, pronto). **Rework:** o unlock ("zerou o Difícil → Hardcore disponível") mora **DENTRO da mesma âncora selada+machine-bound do save-crypto** (Camada 1 acima) — mesma proteção que já protege o próprio save, sem soft-spot novo. Alternativa considerada e descartada como proposta principal (mas registrada): o unlock "morre" junto com o save do Difícil-zerado (temático — "a prova é o próprio save vencido" — mas frágil: se o jogador apagar aquele save depois, perde o unlock sem querer). A âncora selada é a opção recomendada.

**Alcance do destravamento (decisões do líder de 24/12/2026, entrada "Respostas ao acordar: conquistas, catedrais, final e save", e das 16:45):** o Hardcore é destravado por perfil e só abre depois de terminar no Difícil. Terminar no Difícil é chegar ao fim com o jogo salvo ainda no Difícil: quem começou no Difícil e baixou a dificuldade antes do fim não destrava o Hardcore. O destravamento não acompanha o perfil para outro computador: os saves normais viajam com o perfil (Camada 2), e o destravamento fica na máquina em que foi ganho. Um perfil apagado e recriado com o mesmo nome não herda a morte nem o destravamento do perfil antigo.

**Nível de detalhe desta spec:** aqui fica só o DESIGN (o quê + por quê + o trade-off). A disposição do arquivo do perfil em seções (cabeçalho, índice selado, seções alinhadas a 4 KiB, campos dentro do selo, falha por seção, índice refeito, cadeia de backup por seção) fica no `docs/tech/adr/ADR-029-save-do-perfil-em-secoes-seladas.md`, decisão técnica do CTO de 23/12/2026, a ratificar pelo líder. Os detalhes de CRYPTO/implementação (derivação da chave de máquina, formato exato da âncora out-of-band incluindo o bit de unlock, mecanismo por SO, quais bytes exatos do cabeçalho e do selo da seção Hardcore contam pro wipe por trechos, a derivação do identificador de chave da Camada 2, e como a âncora se monta sobre a recusa de cópia antiga que o GlintFx descreveu) ficam pro **`security-engineer`** (cifra AEAD + machine-bind + âncora anti-rollback + wipe por trechos, com a primitiva criptográfica vinda do GlintFx — GW-25), na hora de **construir** o Hardcore — que só é buildável pós-Difícil jogável (Fase 4), não agora; os itens 1 e 6 do §5 seguem abertos. A ferramenta de inspeção e re-selo da GW-25 nasce na mesma fatia do formato e lê o arquivo seção por seção.

**Pendente do líder:** se dois nomes de perfil que diferem só no espaço são o mesmo nome, porque a identidade e o hash16 usam essa mesma forma do nome.

### 2.4 Difícil: stats quase-zero + recuperação por marcos (não por tempo)

**Magnitude no respawn (PROPOSTA — a fixar na onda de balanceamento, `economy-designer`/playtest, sequência numérica recorrente — mesmo idioma de `economia.md`):** **5%** de HP-máx e de cada stat de combate (Atk/Def/Spd) de Gus, arredondado pra baixo, **piso 1**. É deliberadamente mais severo que o "safe mode" do Médio (13% — `economia.md` §3.3.1): a escolha de jogar em Difícil deve doer mais que um wipe acidental em Médio, senão os dois modos convergem.

**Recuperação por 3 marcos** (nunca por tempo passivo/passos andados — canon já fechado pelo líder), curva Fibonacci-flavored consistente com o resto da economia. **Os 4 percentuais abaixo são PROPOSTA, a validar/ajustar na onda de balanceamento** (não canon fechado):

| Marco | Gatilho | Stats sobem para |
|---|---|---|
| (respawn) | morte no Difícil | **5%** |
| 1 — Voltar à cidade | cruzar o hub GusWorld City | **34%** |
| 2 — Dormir | evento de descanso/pernoite (gatilho NOVO) | **89%** |
| 3 — Cura completa | Hospital pago OU beat narrativo de cura plena (`economia.md` §3.2) | **100%** |

Cada marco é permanente até o próximo (não decai de volta). Se o jogador morrer de novo ANTES de atingir 100%, o respawn reresseta pra 5% (não "acumula punição" além disso — mesma lógica anti-bola-de-neve da dívida do Hospital, `economia.md` §3.3.3).

### 2.5 Difícil: framing narrativo do despertar (5 amarras — proteção do Dragon Victory)

O momento do respawn NÃO é uma cutscene — é um **log glitchado mínimo**, formato log de sistema, não prosa emotiva. Copy-exemplo:

> `SINAL PERDIDO... RECONECTANDO... LOCALIZAÇÃO: DESCONHECIDA`

**5 amarras** (constraints do `narrative-designer`, protegem a exclusividade do clímax Dragon Victory — `docs/narrative/deep/dragon-victory-deep.md`):

1. **Sem testemunha** — ninguém da party vê o momento do respawn.
2. **Sem diálogo de reconhecimento** — Gus não comenta/processa emocionalmente na hora (nada de "eu quase morri...").
3. **Framing técnico de fail-safe corrompido** — é um mecanismo de sistema falhando (coerente com Pillar 2, magia=sistema formal), **NÃO** onírico/milagroso.
4. **Tom confuso/inconveniente**, não dramático/trágico — o jogador sente "que droga, preciso me reerguer", não um momento de peso narrativo.
5. **ZERO elemento visual do Dragon** — sem aura, sem gradient cyan→vermelho, sem leitmotiv musical. Esses elementos são **exclusivos** do clímax (Dragon Victory) — reusá-los aqui esvaziaria o payoff.

**Ponto de continuidade registrado (checar quando os beats forem escritos):** a iconografia Selve Sombria / casa destruída usada neste respawn pode ser reaproveitada em outros beats futuros (ex.: cenas de exploração, side-content) — vale conferir consistência visual/tonal quando esses beats forem de fato roteirizados, pra não criar uma leitura "todo respawn feio = presságio do Dragon".

---

## §3. Detalhes resolvidos

### 3.1 Detecção criatura-vs-humano

**Onde vive o dado:** novo enum + campo no template de inimigo, `enemy_template.hpp` (POCO puro, mesmo arquivo de `BrainKind`/`is_boss`):

```cpp
// Natureza diegética do inimigo (Difícil §2.4): decide o LOCAL de respawn na
// morte de Gus. Ordinal EXPLICITO (contrato binário do serializer, mesmo padrão
// de BrainKind). Default = Creature (a maioria dos encontros do VS é Selve).
enum class EnemyKind : std::uint32_t {
    Creature = 0,
    Human = 1,
};

// dentro de EnemyTemplate:
EnemyKind kind = EnemyKind::Creature;
```

Campo aditivo, `validate()` não precisa mudar (todo ordinal do enum é válido por construção). Cada `EnemyTemplate` canônico em `canonical_templates.cpp` recebe `kind` explícito na hora de canonizar (fauna Selve = `Creature`; NPCs/inimigos humanos de facção = `Human`).

**Como o combate expõe "quem deu o golpe final":** NÃO precisa de campo novo em `combat_records.hpp`. `CombatResult::log` (vetor de `CombatLogEntry`) já registra `actor_id` + `target_id` + `value` (dano) por ação. Resolução: ao Gus chegar a HP=0 (`CombatOutcome::Defeat`), o código de app (fora do domain — o domain não sabe de Selve/casa destruída) percorre `log` **de trás pra frente** procurando a última entrada com `target_id == gus_id` e `value > 0` (dano real); pega o `actor_id` dela, resolve o `EnemyTemplate` correspondente via `TemplateSource`, lê `.kind`.

**Fallback defensivo:** se por algum motivo nenhuma entrada bater (log vazio/corrompido — não deveria acontecer em fluxo normal), assume `EnemyKind::Creature` (mesmo valor do default do enum — consistente, e narrativamente o caso mais genérico/seguro).

### 3.2 Seleção de dificuldade — onde/quando/armazenamento

**Onde:** tela nova, inserida no fluxo de **Novo Jogo** da tela de título (`title_menu.hpp`, já existe — SAVE-LOAD-UI etapa 4). Hoje: `Novo Jogo` → (se há save existente) mini-diálogo Sim/Não → `StartNewGame`. Proposta: entre a confirmação de "Novo Jogo" e o `StartNewGame` de fato, entra uma **tela de seleção de dificuldade** (3 opções: Fácil / Médio / Difícil — Hardcore não aparece aqui, §2.3), foco inicial em **Médio** (§2.1), navegação idêntica ao padrão já estabelecido (setas/WASD + Enter, clique = foco+confirma). Selecionar dispara o Aviso #2 (§2.2); `Confirmar` grava a escolha e só ENTÃO o jogo começa do zero.

Novo POCO análogo a `TitleMenuState`: `DifficultyMenuState` (arquivo sugerido `gus/app/screens/difficulty_menu.hpp`, mesmo espírito de `title_menu.hpp`/`save_load_menu.hpp` — 100% testável sem GlintFx/disco), documento de estilo dedicado (`difficulty_menu.hpp/.cpp`) e o loop GL (`difficulty_menu_loop.hpp/.cpp`).

**Armazenamento (`SaveData`, `gus/domain/save/save_data.hpp`):** campo novo, aditivo, schema **V5** (mesmo padrão dos bumps V2→V3→V4 já documentados no header do arquivo):

```cpp
enum class DifficultyLevel : std::uint32_t {
    Facil = 0,
    Medio = 1,
    Dificil = 2,
    Hardcore = 3,
};

// dentro de SaveData:
// Dificuldade deste save (§2.2) — setada na criação; depois, só o comando do
// jogador de baixar a reescreve, nunca para cima e nunca no save Hardcore.
// Migrator V4->V5: saves antigos (pré-dificuldade) sobem como Medio
// (default canônico §2.1 — não havia escolha explícita antes, Medio é o
// "meio-termo" mais coerente pra não punir nem trivializar saves legados).
DifficultyLevel difficulty = DifficultyLevel::Medio;

// Estágio de recuperação pós-morte no Difícil (§2.4). 0 = sem penalidade ativa
// (ou modo != Dificil); 1 = acabou de respawnar (5%); 2 = cruzou Marco 1 (34%);
// 3 = cruzou Marco 2 (89%); 4 = Marco 3 completo, 100%, volta a 0 (sem penalidade).
// Irrelevante fora do modo Difícil.
int difficult_recovery_stage = 0;
```

`difficulty` **só desce**, por contrato: além da escrita no momento de `StartNewGame`, antes do primeiro `save_game`, a única escrita legítima é a transição do comando do jogador de baixar a dificuldade, depois do aviso e da confirmação (§2.2), que recebe estado e comando e devolve estado novo (GW-17). Essa transição pode acontecer quantas vezes o jogador quiser, sempre para um nível mais baixo que o atual, e recusa qualquer troca no save Hardcore. Como a dificuldade nunca sobe, o valor atual já é a dificuldade mais baixa usada no jogo salvo: é o valor que a conquista de dificuldade lê (`conquistas.md` §5.8), que a conquista de vencer luta confere no instante da vitória (`conquistas.md` §5.12) e que o destravamento do Hardcore confere no fim do jogo (§2.3b). `difficult_recovery_stage` avança conforme os marcos do §2.4.

### 3.3 Interação com o resto

- **O motor de morte (dispatcher central)** lê `SaveData.difficulty` no momento em que `CombatOutcome::Defeat` chega com o alvo = Gus, e roteia:
  - `Facil` → `load_game` do slot ativo (reload puro).
  - `Medio` → fluxo Hospital (`economia.md` §3.3 — safe mode 13% / dívida).
  - `Dificil` → respawn deslocado (§3.1 pra local + §2.4 pra magnitude/recuperação; framing narrativo §2.5), grava `difficult_recovery_stage = 1`.
  - `Hardcore` → dispara o kernel-panic puzzle (§2.3a); resolve = sobrevive (revive no lugar, sem wipe); falha = wipe por trechos + anti-rollback (§2.3) + volta pra título.
- **O placeholder atual do M7** ("morte comum = volta pra cidade no ponto") **continua intocado durante o M7** — canon já registrado ("NÃO é escopo do M7-COSTURA"). Ele é substituído pelo dispatcher acima **quando MODOS-MORTE for implementado como feature própria**, POSTERIOR ao M7 (ver roadmap PI10, já lista `MODOS-MORTE` em paralelo ao M7, não como pré-requisito dele). Até lá, TODOS os saves (sem `difficulty` setado, ou com o placeholder ativo) se comportam como hoje.
- **Companions** não mudam: HP=0 de companion continua "incapacitado, não morto" em **todos os 4 níveis** (regra separada do Pillar 4, não afetada por esta spec — só a morte de GUS é escalonada).

---

## §4. Atualização do Pillar 4 (`pillars.md`), APLICADA em 10/07/2026

A atualização abaixo já está aplicada em `docs/design/pillars.md`, seção "Game over, 4 modos escalonados por dificuldade" (linhas 136 a 143, conferido em 24/12/2026). **Ela foi aplicada em 10/07/2026, no projeto anterior**, pelo commit `1ebd2734` (*"docs(pillars): Pillar 4 'Game over' de 2 -> 4 modos de morte"*), no mesmo dia das decisões do líder que o §2 registra; chegou a este repositório **já aplicada**, dentro do commit fundador do corpus (`8d81293`, 22/08/2026). O item `G3`, de 24/08/2026, é ato separado e posterior: ele canonizou §1 a §5 deste documento, não aplicou a mudança no `pillars.md`. O trecho de 2 níveis (Normal/Hard) não existe mais no arquivo; `pillars.md` hoje descreve os 4 modos e aponta de volta para este documento, chamando-o de "detalhe canônico". A seção "Sistemas-âncora > Dificuldade, 4 modos" (linhas 275 a 278 de `pillars.md`) também já reflete os 4 níveis, e não repete mais o texto antigo de Normal/Hard.

Trecho hoje vigente em `pillars.md` (citado sem alteração):

> A morte de Gus tem consequência mecânica distinta por nível (default = **Médio**; detalhe canônico em `docs/design/mecanicas/modos-morte.md`, decisões do líder 2026-07-03/10). O jogo nunca muda a dificuldade sozinho: o jogador a escolhe ao criar o save e pode baixá-la a qualquer hora, com aviso e confirmação, mas nunca subi-la, e no save Hardcore ela não muda (corte `C-06`; decisões do líder de 23/12/2026 e de 24/12/2026). Os quatro níveis:
>
> - **Fácil**: HP=0 → reload do último save (game over JRPG clássico). Depois de três derrotas na mesma luta, o jogo oferece seguir a história como se o jogador tivesse vencido, sem prêmio, e essa vitória sem prêmio ainda entrega o que a história exige; quem recusa continua tentando, e as duas lutas finais ficam fora da oferta. Aceitar a oferta conta como luta pulada (decisões do líder de 23/12/2026 e de 24/12/2026; detalhe em `docs/design/mecanicas/modos-morte.md` §1, e o efeito nas conquistas em `docs/design/mecanicas/conquistas.md` §5.11). É uma oferta que o jogador aceita ou recusa, e a dificuldade não muda sozinha (corte `C-06`).
> - **Médio** *(default)*: HP=0 → whiteout no Hospital com perdas (economia Fibonacci, `economia.md` §3).
> - **Difícil**: HP=0 → respawn deslocado + stats quase-zero (Selve Sombria se criatura matou / casa destruída se humano), recuperação por marcos. Enquadramento **técnico** (fail-safe corrompido, log glitchado, sem testemunha nem reconhecimento de "quase-morte") — protege a exclusividade do Dragon Victory.
> - **Hardcore/Hell** *(unlock pós-zerar o Difícil, preso à máquina)*: HP=0 → **kernel panic puzzle** como ÚLTIMA CHANCE (resolve = sobrevive; falha = **permadeath** real). Save isolado, cifrado+selado, apagado na morte: depois dela, o jogo não consegue mais carregar o save (decisão do líder de 24/12/2026).

**RESOLVIDO 2026-07-10 (contradição entre 2 canons):** o Pillar 4 original (2026-05-15) descrevia o Hard mode com um **kernel panic puzzle** como última chance antes do permadeath ("falhar = game over real" — morte condicional, não incondicional). O canon do Hardcore de 2026-07-03 (memória `project_morte_dificuldade_canon`) dizia que a morte era incondicionalmente final, sem mencionar o puzzle. Eu havia recomendado a opção **(a)** — manter o puzzle como última chance — e o **líder aprovou (a)**: o kernel-panic puzzle sobrevive no Hardcore (§2.3a), o wipe só dispara se o jogador falhar o puzzle. Preserva o gancho mecânico original e dá agência coerente com o Pillar 1 (lógica vence força) em vez de um dado puro de sorte-ou-fim.

---

## §5. Sinalizações novas pro líder (não decidido sozinho)

1. **Unlock do Hardcore:** mora dentro da âncora selada+machine-bound (§2.3b) — não em flag soft/editável (rejeitado pelo líder: furaria a integridade do Hardcore). É a opção recomendada, mas **ainda é um ponto que volta pro líder confirmar** (não é 100% fechado).
2. ~~A contradição do kernel-panic-puzzle~~ — **RESOLVIDA 2026-07-10**: líder aprovou a opção (a), puzzle mantido como última chance (§2.3a, §4).
3. **Locais reais de respawn do Difícil** ("dentro da Selve Sombria" / "casa destruída") não existem ainda como cena/coordenada — dependem do `level-designer`. Até lá, a implementação do dispatcher pode usar um respawn-point placeholder por `EnemyKind` (mesma filosofia do placeholder do M7), e o líder decide quando essa dívida entra na fila do level-designer.
4. **O gatilho "Dormir" (Marco 2, §2.4), PARCIALMENTE FECHADO pelo líder em 25/08/2026: dormir é mecânica própria, não beat narrativo.** Razão do desenho: dormir é o Marco 2 desta mesma escada de recuperação (§2.4: 5% no respawn, 34% ao voltar à cidade, **89% ao dormir**, 100% no Hospital ou por beat narrativo). Se dormir fosse beat narrativo, os Marcos 2 e 3 colapsariam no mesmo gatilho e a escada perderia um degrau.
   - **Segunda decisão fechada na mesma rodada: dormir CUSTA TEMPO, e o relógio do jogo corre enquanto se dorme.** Isso amarra direto no item `F4` do `TODO.md` (missão cronometrada, ideia do Gus Dragon, autoria dele, GW-07): o jogador machucado numa missão com prazo passa a escolher entre chegar inteiro (dormir para subir de Marco) e chegar a tempo (não dormir, ou dormir menos). **Sem choque com o canon já fechado do F4:** `missoes-cronometradas.md` já registra que "fora da batalha o relógio corre em todos os quatro modos de dificuldade" (decisão `G5`, 24/08/2026); dormir não é batalha, então esta decisão estende um princípio já vigente, não contradiz nada.
   - **O RESTO da mecânica fica bloqueado, e não por decisão de design: por ordem expressa do líder de consultar antes.** Onde se dorme, se pode ser interrompido, quanto tempo custa, e se o jogador (Gus Dragon) usaria. O líder mandou perguntar a opinião dele pelo bus **antes** de fechar o resto, e segurar o item até a resposta. A pergunta já foi enviada (**issue 8 do bus `gusworld_ia_autocomm`, 25/08/2026**), cobrindo exatamente esses quatro pontos. Este documento não desenha onde se dorme, nem duração, nem interrupção: isso está com ele.
5. **Magnitude dos percentuais do Difícil (5% / 34% / 89% / 100%, §2.4) e N=3 passadas do reforço opcional do wipe (§2.3a Camada 3)** são PROPOSTA minha — **marcadas explicitamente pra fixar na onda de balanceamento** (`economy-designer` + playtest), não canon fechado.
6. **Mecanismo exato da âncora out-of-band, do bit de unlock dentro dela, e da chave de machine-binding (§2.3)** — o QUÊ e o PORQUÊ estão fixados nesta spec (decisão do líder), o COMO fica a cargo do `security-engineer` (cifra AEAD, com a primitiva vinda do GlintFx — GW-25) — não é uma decisão que eu (lead-game-designer) deva ou possa fechar sozinho.
7. **Detalhe do "sobrevive" no kernel-panic puzzle (§2.3a)**: proponho HP/stats no mesmo piso de 5% do respawn do Difícil (reusa o número, §2.4) em vez de inventar uma 2ª magnitude — mas é proposta, não fechada; também cabe na onda de balanceamento do item 5.

---

**Última revisão:** 24/12/2026: a dificuldade escolhida na criação do save, que o jogador pode baixar quantas vezes quiser, com aviso e confirmação, e nunca subir, e que no save Hardcore não muda (§2.2, §3.2), pelo corte `C-06` emendado em 24/12/2026 e pelas decisões do líder de 23/12/2026 e de 24/12/2026; as duas lutas finais fora da oferta do Fácil e a oferta aceita contando como luta pulada (§1); o destravamento do Hardcore por perfil e o perfil recriado com o mesmo nome sem herdar morte nem destravamento (§1, §2.3, §2.3b), os três backups em arquivos ao lado do primário e os nomes de perfil que diferem só em maiúscula ou acento (§2.3), o "abrir e avançar" do GlintFx (§2.3, Camada 1) e o item (2) do aviso do Hardcore (§2.3a), pelas decisões do líder de 24/12/2026; a exceção à escrita atômica no apagamento (§2.3, Camada 3), pela emenda da GW-25 de 24/12/2026; o destravamento do Hardcore que fica na máquina em que foi ganho e que não sai de jogo salvo que começou no Difícil e baixou (§1, §2.3, §2.3b) e os textos novos dos avisos de dificuldade, que um escritor propõe e o líder aprova, com o corpo do aviso #2 e o aviso de baixar já aprovados (§2.2), pelas decisões do líder de 24/12/2026; o trecho vigente do `pillars.md` no §4; o aviso, antes de começar o Hardcore, de que reinstalar o sistema ou trocar peça pode invalidar o save (§2.3a), pela decisão do líder de 24/12/2026, 18:48.

**Revisão anterior:** 23/12/2026: oferta do Fácil depois de três derrotas na mesma luta (§1), pela decisão de acessibilidade do líder de 23/12/2026, com a vitória sem prêmio que ainda entrega o que a história exige, pela decisão do líder do mesmo dia; slot Hardcore no arquivo único do perfil, `[hash16].gw.sv` (§2.3), pelas decisões do líder de 23/12/2026 sobre os arquivos de save; o arquivo do perfil em seções seladas em separado (§2.3: isolamento, Camadas 1 a 3, nível de detalhe), pela decisão técnica do CTO de 23/12/2026 e pela revisão de segurança do mesmo dia, a ratificar pelo líder (`ADR-029`).
