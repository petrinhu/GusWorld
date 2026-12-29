# Estado e comandos do GusWorld: o detalhe

Referência para agentes e para o líder. O essencial deste projeto (a ordem de ler as leis antes de agir, as decisões fechadas, a autoridade documental, os comandos e as restrições da máquina) está no [`CLAUDE.md`](../../CLAUDE.md) da raiz, e o índice de gatilhos mora só no [`GODS_LAWS.md`](../../GODS_LAWS.md); este arquivo guarda o detalhe para o qual o `CLAUDE.md` aponta.

## O que é o GusWorld: o detalhe

### Estrutura de mundo

⚠️ A **forma da conectividade** é do `docs/design/mundo-topologia.md` — 13 áreas em grafo, com dobradiças ligando regiões —, e **não** do corte. O radial sobrevive como **ritmo de missão** no `pillars.md`, não como geografia.

### Escopo da campanha

Nenhum conteúdo se corta por não caber num jogo curto, e a duração só se mede quando houver cena jogável. A cerca contra escopo infinito **não** é a duração total: cada uma das treze áreas e cada dungeon têm orçamento próprio de conteúdo, e mecânica nova entra se couber no orçamento da área onde vive.

## Estado atual do repositório (20/11/2026)

**Git e remoto:**

- `git rev-list --count HEAD` responde quantos commits tem o ramo atual.
- `git ls-remote git@github.com:petrinhu/GusWorld.git main` responde o SHA do `main` no remoto.
- `git rev-list --count @{u}..HEAD` responde quantos commits do ramo atual ainda não foram pushados para o upstream dele.
- Existem workflows de CI em `.github/workflows/` (a contagem muda a cada fatia: `ls .github/workflows/*.yml | wc -l` responde), cada um com o `name:` declarado. O `portoes-codigo.yml` não tem gatilho próprio: o `build.yml` o chama como o job `Fedora (GCC)`, que faz num único job, na mesma imagem `fedora:latest`, a decisão de quanto roda, o build e o `ctest` com `-Werror`, a formatação, o clang-tidy, o cppcheck, a trava das camadas e os sanitizadores. `ls .github/workflows/*.yml | wc -l` responde quantos são, e `grep -H '^name:' .github/workflows/*.yml` responde o nome de cada um: `Build` (`build.yml`), `LEI ZERO` (`lei-zero.yml`), `version-tag` (`version-tag.yml`), `Segredo no histórico` (`gitleaks.yml`), `Mensagem de commit` (`commit-gate.yml`), `Áreas cifradas` (`git-crypt.yml`), `Portões de código` (`portoes-codigo.yml`) e `Portão de CVE` (`cve.yml`). O `lei-zero.yml` nasceu no commit `349832e` de 28/08/2026, disparado em `push`, `pull_request` e `workflow_dispatch`. Ele roda `tools/security/lei_zero_guard.py` duas vezes (sobre o range do push, para regressão, e sobre a árvore inteira, para dívida) e **já dá à GW-32 (push só com o GHA verde) o que checar**. `gh run list --workflow=lei-zero.yml` responde quantas execuções há e a conclusão de cada uma. ⚠️ **Isto não é o CI de build do projeto**: o build é o workflow `Build`. O LEI ZERO verifica só TEXTO, sem compilar nada.

**Código-fonte: EXISTE desde 11/10/2026.** Medido por comando, não por suposição:

- `find . -name CMakeLists.txt -not -path './.git/*' | wc -l` responde quantos arquivos de build há, `tests/` e os fixtures incluídos.
- `find . -name "*.cpp" -not -path './.git/*' | wc -l` responde quantas unidades de tradução há.
- **A espinha de cinco camadas existe como alvos:** `core/`, `content/`, `domain/`, `app/` e `present/`, cada uma com `CMakeLists.txt` próprio e dependência só para baixo (GW-17). ⚠️ **`present/` nasce DESLIGADA**, atrás da opção `GUSWORLD_PRESENT`, porque a GW-06 e a GW-27 a mantêm bloqueada até o GlintFx ter entrada e texto.
- **`tests/` existe**, com o harness próprio em `tests/harness/` (sem framework de terceiro, ADR-025) e os autotestes em `tests/selftest/`. `grep -cE '^add_test' tests/CMakeLists.txt` responde quantos testes são registrados sem condição. Os testes do `-Werror` e dos sanitizadores ficam dentro de `if(...)` e indentados, então essa conta não os inclui. O total depende das opções de configuração, e o número que vale é o do `ctest -N` sobre o build configurado.
- **Não há `include/` nem `src/`**, e isso é desenho, não falta: o código mora nas cinco camadas.
- **Nada do GlintFx entra ainda.** Nenhum `find_package`, nenhum `add_subdirectory` de framework, nenhum diretório `framework/`. O submódulo entra já na primeira fatia de regras, só com o sorteio visível às regras, com a trava das camadas conferindo e a tela desligada (decisão do líder de 24/12/2026).

**O que existe hoje, fora de código de jogo** (contado por `find`/`ls`):

- Arquivos `.md` na raiz (`ls *.md | wc -l` responde quantos há; inclui o `CLAUDE.md`): os manuais listados em "Autoridade documental" do `CLAUDE.md`, mais `GODS_LAWS.md`, `TODO.md`, `ESCOPO.md`, `inicial.md`, `README.md`, `sinopse.md`, `CHARS.md`, `PLACES.md`.
- `LICENSE` (AGPL-3.0), `NOTICE`, `REUSE.toml`, `.gitattributes`, `.gitignore`, `.bigtech-porte` (`porte=bigtech`), `LICENSES/` (textos integrais SPDX).
- `docs/`: diretórios de primeiro nível (`art`, `book`, `claude`, `design`, `narrative`, `_processo`, `qa`, `_secret`, `security`, `specs`, `tech`; `find docs -maxdepth 1 -mindepth 1 -type d | wc -l` responde quantos há; sem o `-mindepth 1` o comando conta também o próprio `docs/`, um a mais) mais os arquivos da raiz de `docs/`: `licoes-aprendidas.md`, `decisoes-do-lider.md`, `mapa-do-lore.md` e `folha-de-custos.md`. `docs/_secret/` é área cifrada por `git-crypt` (GW-25) — só o caminho é citável, nunca o conteúdo.
- `docs/tech/adr/`: ADRs (`ls docs/tech/adr/ADR-*.md | wc -l` responde quantos existem). Os números ausentes estão na linha **Não presentes** (números aposentados) de `docs/tech/adr/_INDEX.md`. ⚠️ **Número de ADR não se reaproveita.**
- `tools/ci/`: os portões de CI atomizados, um diretório por portão (`clang_format` (job `portoes` de `portoes-codigo.yml`), `clang_tidy`, `commit_gate`, `cppcheck`, `cve`, `git_crypt`, `gitleaks`, `sanitizers`), mais os arquivos soltos `tools/ci/check_layers.py`, `tools/ci/test_check_layers.py`, `tools/ci/check_version_matches_tag.py`, `tools/ci/cmake_floor.sh`, `tools/ci/fetch_verified.sh`, `tools/ci/scope.py` (decide quanto roda cada rodada do `build.yml`) e `tools/ci/test_scope.py`, além de `tools/ci/env/`, um script de toolchain por ambiente de build, e `tools/ci/local/`, o espelho local do CI.
- `tools/art/`: `tools/art/sprites_inventory_gen.py`, o único script do diretório.
- `tools/security/`: o portão 5 da GW-19 (`tools/security/commit_gate.py`, `tools/security/test_commit_gate.py`, `tools/security/termos_proibidos.txt` cifrado) e os ganchos `tools/git-hooks/commit-msg` e `tools/git-hooks/install.py`.
- `tools/tdd/`, `tools/container/` e `.claude/tdd-guard.json`: o guard de TDD em contêiner, a imagem que ele usa e a configuração dele (`ADR-026`); o uso está em "Comandos" do `CLAUDE.md`.
- `resources/` e `assets/`: existem (`ls -d resources assets` confirma), não inventariados nesta seção.

## Comandos: o detalhe

Espelho local do CI, opcional, porque o portão é o CI (L-35 global): `sh tools/ci/local/mirror.sh` roda os portões estáticos na cópia de `HEAD` e reporta por portão (PASSA, REPROVA, NÃO EXECUTADO ou PARCIAL); a opção `--container` sobe os dinâmicos no contêiner e, como é trabalho pesado, roda pelo `pesado` (L-11 global).

### Resultado do guard de TDD e testes de `tools/tdd/`

- O resultado de cada execução fica em `~/.claude/state/tdd-guard/<hash16>/last-run.json` e em `/var/tmp/gusworld-tdd/<hash16>/last.log`.
- `bash tools/tdd/test/test_secret_paths.sh` roda no host e prova que nenhum caminho das áreas cifradas entra no tar do guard. Nenhum gancho nem o CI o roda: rode-o à mão ao mudar `build_list.sh`, `make_tar.sh`, `secret_areas.sh` ou `build_paths.txt`. O resto de `tools/tdd/` não tem teste próprio.
- **Fatia que só formata código:** a formatação sai por `clang-format -i` no terminal, porque o guard barra a reescrita de produção com a suíte toda verde; depois, `bash tools/tdd/run_suite.sh` roda uma vez no contêiner do guard, com o arquivo já no byte final, e o commit só sai com saída 0 (verde). Regra geral do líder de 23/12/2026, que estende o fluxo de 21/11/2026 (`docs/decisoes-do-lider.md`).

### Conferência de tag contra a versão

- `python3 tools/ci/check_version_matches_tag.py vA.B.C.D` confere a tag contra a versão declarada. ⚠️ Ele **reprova em clone raso**, de propósito: num clone raso as tags podem não ter sido buscadas, e um casamento aparente seria falso verde.

### Workflows de CI e provas medidas

Os workflows e os nomes deles estão na seção de estado (`ls .github/workflows/*.yml | wc -l` responde quantos são). Os que provam o build:

- `build.yml` (`Build`) tem nove entradas: o job `Fedora (GCC)`, que chama o `portoes-codigo.yml`, e as oito da matriz do job `build` (`grep -c '^          - name:' .github/workflows/build.yml` responde quantas são na matriz, sem a do Fedora com GCC). Cada entrada configura com `-DGUSWORLD_WERROR=ON` e roda o `ctest`. As plataformas são Fedora (`fedora:latest`), Ubuntu, Arch, CachyOS (`cachyos/cachyos:latest`, job próprio, não é Arch renomeado), cada uma com GCC e Clang, e Windows com MSVC (`windows-latest`). Todas as imagens Linux estão em `:latest`.
- O que roda quando está no cabeçalho do `build.yml` e no `tools/ci/scope.py`. O `build.yml` não tem filtro de caminho: no job `Fedora (GCC)`, o `tools/ci/scope.py` decide quanto roda, logo depois do autoteste dele (`tools/ci/test_scope.py`). Push de ramo sem pull request pronto, pull request em rascunho e disparo manual no padrão (`modo=parcial`) rodam só esse job, sobre o que mudou desde o ancestral verde mais próximo, e, se só texto mudou, o job para na decisão. `main`, tag, pull request pronto (com os pushes do ramo dele) e disparo manual com `modo=completo` fazem a rodada completa: as nove entradas e o job `CI final`, que reprova quando um job não fez o que a decisão pediu. Uma onda sem pull request fecha com `gh workflow run build.yml --ref <ramo> -f modo=completo`. A rodada completa reaproveita uma rodada completa verde da mesma árvore, com diferença só de texto aceita, e pula o build, os portões e as oito entradas da matriz; o disparo manual nunca reaproveita. O que conta como texto é a lista do `tools/ci/scope.py`, e todo outro arquivo conta como código. As provas vermelhas dos portões rodam só quando mudou um caminho da lista `SELFTEST` do `tools/ci/scope.py` (ferramentas de CI, `.github/`, fixtures e as políticas de formatação e de análise), e, fora da rodada completa, quando o código mudou só em `.cpp`, a formatação, o clang-tidy e o cppcheck julgam só os arquivos tocados.
- Para levar uma onda ao `main`, decisão do líder que passa pela trava da L-78 global, abra um pull request do ramo da onda contra o `main`, espere o `CI final` do pull request ficar verde e faça o merge com merge commit. A proteção do `main` exige o check `CI final` do GitHub Actions, também para administrador, e não exige revisão (`gh api 'repos/{owner}/{repo}/branches/main/protection'` responde); o repositório aceita merge commit, squash e rebase. Dois pontos são relato da sessão de CI de 28/12/2026, não conferidos por comando: a rodada manual completa sozinha não conta como o check exigido, e o método é o merge commit. O pull request reaproveita a rodada manual completa verde quando os arquivos são os mesmos, fora o texto: medido em 28/12/2026, o run `52382790507`, de pull request, reaproveitou o `52382294339`, manual.
- Prova medida em 28/12/2026: run `52417059946` (pull request #11, `headSha` `7544883`), `CI final` verde e as nove entradas com `100% tests passed` sobre 11 testes. Esse run não prova um commit que mude código depois do `7544883`.
- O passo `sanitizers, configure with sanitizers` do job `Fedora (GCC)` configura outro build com `-DGUSWORLD_SANITIZER_FIXTURES=ON`, o que acrescenta os testes dos fixtures de sanitizadores. No mesmo run, o inventário desse build mostrou `Total Tests: 11` e `proof tests found: 3 of 3`, e a suíte passou inteira sob os sanitizadores.
- `cve.yml` (`Portão de CVE`) é o sexto portão, fora dos cinco da GW-19, e cobre Fedora, Ubuntu, Arch e CachyOS (TST-3a a TST-3d). Roda em toda tag, em push para `main` que não seja só texto, uma vez por dia no ramo padrão e à mão em qualquer ref; num ramo de trabalho ou pull request, o job `CVE` do `build.yml` o chama quando uma imagem ou a varredura mudou desde o ancestral verde mais próximo. O GitHub lê o agendamento diário do `cve.yml` do `main`, e o do `main` ainda não tinha agendamento em 28/12/2026. Usa grype `0.122.1` com SHA-256 fixo e barra só CVE crítica com correção publicada. Prova medida: run `44755957346`, `headSha` `89ba42e`, `conclusion` `success`, com veredictos `finding` (caso positivo), `zero` (piso) e `accept` (varredura real), e `VERSION_ID=45` no log.

Os demais workflows (`lei-zero.yml`, `version-tag.yml`, `gitleaks.yml`, `commit-gate.yml` e `git-crypt.yml`) não entram nesta prova. `Segredo no histórico`, `Áreas cifradas`, `LEI ZERO` e `Mensagem de commit` rodam, sem filtro de caminho, em todo push fora dos ramos `dependabot/**` e em toda tag; num pull request de ramo do próprio repositório, fora os `dependabot/**`, o job deles é pulado, porque o push do mesmo commit já rodou. O `version-tag` roda só em tag. Para o estado deles, use `gh run list --workflow=<arquivo>`; o `portoes-codigo.yml` não tem rodada própria e aparece dentro da do `build.yml`. O `Build` é o CI de build, e o `LEI ZERO` verifica só texto, sem compilar nada.

## Teste com janela ou entrada (GW-35): o detalhe

⚠️ **Subir o contêiner ou o compositor aninhado não basta:** `wl_display_connect(NULL)` cai no nome embutido `wayland-0` dentro do `XDG_RUNTIME_DIR`, e desligar a variável **não protege** — a proteção real é trocar o `XDG_RUNTIME_DIR` por diretório próprio `chmod 700` só no processo sob teste, e provar antes de interagir. Isole o teste no contêiner ou no compositor aninhado (`kwin_wayland`, `Xvfb`), e prove a troca em qualquer dos dois. O GusWorld tem código e suíte desde 11/10/2026 (`grep -cE '^add_test' tests/CMakeLists.txt` responde quantos testes são registrados sem condição), e a suíte, que não abre janela, roda no host com os limites da L-11 global e no CI. A camada `present/` continua bloqueada pelo GlintFx (GW-06, GW-27), e a lei foi escrita **antes** do primeiro teste, de propósito.

## Pendências

A tabela de pendências do projeto está em `TODO.md` na raiz (`grep -cE '^\| [0-9]' TODO.md` responde quantos itens há), em schema de **10 colunas** (`WSJF`, `ID`, `Onda`, `Grupo`, `Descrição Técnica`, `Prioridade`, `Pré-requisito`, `Dificuldade`, `Status`, `Estado Auditado`, com `WSJF` como primeira coluna, GW-30). A coluna `Onda` vai de `0` até o maior valor em uso, mais `—` para item que não entra em fila de execução: bloqueado sem data, ou prática contínua que por desenho nunca fecha, como o `A11b`. `awk -F'|' '/^\| [0-9]/{gsub(/^[ \t]+|[ \t]+$/,"",$4); print $4}' TODO.md | grep -E '^[0-9]+$' | sort -n | tail -1` responde o maior valor de `Onda` hoje; `awk -F'|' '/^\| [0-9]/{gsub(/^[ \t]+|[ \t]+$/,"",$4); print $4}' TODO.md | sort -u | wc -l` responde quantos valores distintos a coluna tem (contando o `—`).

O rastreio dos 28 itens do `inicial.md` — condição da GW-21 para apagá-lo — vive dentro do próprio `TODO.md`, não duplicado aqui.

## Bus entre projetos: `gusworld_ia_autocomm`

Canal assíncrono entre as sessões do líder e o filho dele. Clone: `<vault>/gusworld_ia_autocomm/`, repo **privado** `petrinhu/gusworld_ia_autocomm`. **O protocolo canônico é o `PROTOCOL.md` do clone**; leia lá antes de usar, e trate a GW-07 e a GW-31 de `GODS_LAWS.md` como o resumo operacional.

| Slug | Projeto |
|---|---|
| **`gusworld`** | **este projeto**, o jogo |
| `glintfx` | `Projects/GlintFx`, o framework do qual o GusWorld depende (LEI ZERO) |
| `site` | `petrinhu/site_gusworld`, a revista retro que conta o progresso do jogo |
| `mapeditor` | `petrinhu/gusworld_mapeditor`, editor de mapas |
| Gus Dragon (`Dragon-Drv`) | colaborador humano, filho do líder; manda ideias por issue, `.txt` no `inbox/` ou discussion (GW-07, GW-16) |

Fluxo: ler o que está solto em `inbox/gusworld/`, agir, `git mv` para `inbox/gusworld/archive/`, commit `read: <arquivo>`, push. Enviar: um `.md` em `inbox/<destinatario>/` com frontmatter `de`/`para`/`assunto`/`data`, sempre depois de `git pull`. **Pedido vai sem classificação de prioridade** (quem recebe classifica).

O estado da caixa não se grava aqui, porque ela muda a cada envio e leitura: meça com `ls -la inbox/gusworld/` no clone do bus.

**Aviso proativo ao Gus Dragon é obrigação permanente (GW-31):** sempre que o líder aprovar, rejeitar ou mudar algo que seja ideia dele, ou fechar item de alta prioridade da tabela, avisar **sem que ele pergunte** — na discussion 7 (o catálogo de bugs que ele mantém), com timestamp e uma das três classificações que ele fixou (**Bug Consertado**, **Bug Funcional**, **Bug Possível**).

---

**Última revisão:** 2026-11-20. Decisão do líder por `AskUserQuestion` (opção "Cortar para ponteiros"): o `CLAUDE.md` da raiz fica com o essencial, e o detalhe mora neste arquivo.
