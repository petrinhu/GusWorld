# ADR-023: GlintFx entra no build como submódulo git, pinado num commit, e embutido no executável do jogo

| | |
|---|---|
| **Status** | Accepted (decisão do líder, 25/08/2026, quanto ao submódulo e ao caminho; decisão do líder de 23/12/2026 quanto ao vínculo: o GlintFx vai dentro do executável do jogo; decisão do líder de 24/12/2026 quanto ao momento: o submódulo entra já na primeira fatia de regras) |
| **Data** | 2026-08-25 (vínculo: 2026-12-23; momento: 2026-12-24) |
| **Decisor** | petrinhu (líder supremo) |
| **Reversibilidade** | Two-way door quanto ao mecanismo de consumo (submódulo, `FetchContent`, vendorizado) e quanto ao modo de vínculo (embutido ou arquivo à parte): os dois são opções do `CMakeLists.txt`, reversíveis sem retrabalhar lógica de jogo, e nenhum código de jogo hoje depende de nenhum dos dois. |

## Contexto

A LEI ZERO do `GODS_LAWS.md` fixa que o GusWorld "liga em exatamente duas
coisas: o GlintFx e o sistema operacional", e cita verbatim o líder: "aceita
apenas link com framework GlintFx em `../Glintfx` e `[github]/petrinhu/GlintFx`
e com o SO". Isso decide **de onde** o código vem. Não decidia **como o build
do GusWorld busca e fixa** esse código — se por submódulo git, por
`FetchContent` do CMake, por um gerenciador de pacote C++, ou por cópia
vendorizada manual. Essa lacuna é distinta da decisão de versão mínima de
CMake (ADR-022): uma é "qual ferramenta de build", a outra é "como uma
dependência de outro repositório do mesmo líder entra nessa ferramenta" —
razões de mudar diferentes, por isso ADRs diferentes (GW-33).

Os dois repositórios (GusWorld e GlintFx) são do mesmo autor e evoluem juntos,
em sessões e dias diferentes. Sem um mecanismo de fixação explícito, o
GusWorld compilaria contra "o que quer que o GlintFx seja hoje" — e
divergência de comportamento entre uma sessão e outra vira impossível de
diagnosticar: qual dos dois repositórios mudou primeiro?

## Decisão

**O GlintFx entra no build do GusWorld como submódulo git, pinado num commit
específico, em `framework/GlintFx`.** `git submodule add
https://github.com/petrinhu/GlintFx.git framework/GlintFx`, seguido de
`add_subdirectory(framework/GlintFx)` no `CMakeLists.txt` do GusWorld — o
mesmo mecanismo de consumo que os testes `tests/embed/` e
`tests/embed_name_collision/` do próprio GlintFx já exercitam e provam
funcionar (`add_subdirectory`/`FetchContent` embutido, ver `FIX-CONSUMO` nos
comentários do `CMakeLists.txt` raiz do GlintFx). A razão do nome
`framework/`, escolhido pelo líder em vez das três convenções oferecidas,
está na seção "Caminho do submódulo" abaixo.

**O GlintFx vai dentro do executável do jogo** (decisão do líder de
23/12/2026): o submódulo é configurado como biblioteca estática, e o jogo
sai como um arquivo só. A seção "Vínculo" abaixo traz as razões.

**Atualizar o ponteiro do submódulo é ato deliberado**, nunca automático:
avançar para um commit novo do GlintFx é um commit próprio no GusWorld
(`git submodule update --remote` seguido de `git add framework/GlintFx`),
revisável e reversível como qualquer outro.

**Quando o submódulo entra na árvore:** já na primeira fatia de regras, sem
esperar a camada `present/` (decisão do líder de 24/12/2026,
`docs/decisoes-do-lider.md`, linha 4454). Das regras, só o cabeçalho do gerador
de sorteio fica visível: é o único do GlintFx que a lista fechada da GW-17
libera às regras, e elas o usam no `D2` e no `MA3` do `TODO.md`. A trava das
camadas da GW-17 (`tools/ci/check_layers.py`) confere que nada mais do GlintFx
chega às regras. A tela segue desligada: `present/` tem só o marcador da
espinha, desligado por padrão, e a camada não nasceu (GW-06).

## Por que reprodutibilidade exata, dita sem retórica

Sem pino, dois clones do mesmo commit do GusWorld em dias diferentes podem
compilar contra GlintFx diferentes, porque `main` do GlintFx pode ter
avançado entre um clone e outro. Com pino, **o mesmo commit do GusWorld
sempre compila contra o mesmo commit do GlintFx**, em qualquer máquina, em
qualquer data. Quando algo quebra, a pergunta "o que mudou" tem resposta
mecânica: `git log` do ponteiro do submódulo mostra exatamente quando o
GusWorld pediu uma versão nova do framework, e o commit do lado do GlintFx
mostra o que mudou lá.

## Vínculo: embutido no executável (decisão do líder, 23/12/2026)

**O GusWorld configura o submódulo com `BUILD_SHARED_LIBS=OFF`, e o GlintFx
entra no executável do jogo como biblioteca estática.** O jogo é distribuído
como um arquivo só, sem `libglintfx.so` nem `glintfx.dll` ao lado.

**Por quê, nas razões da revisão técnica do CTO de 23/12/2026 (ponto 9):**

- **O selo e a cifra do save moram no GlintFx** (GW-25: toda primitiva
  criptográfica vem dele, e do jogo são só a chave e a política). Num arquivo
  à parte, ele é o ponto mais fácil de trocar por uma cópia adulterada que
  responde "selo válido" para tudo. Embutido, não há arquivo para trocar.
- **A entrega aos testadores fica mais simples:** um executável por sistema,
  sem o erro de "biblioteca não encontrada".
- **Some a classe de bug de ABI entre compiladores.** A lei do GlintFx avisa
  que exceção atravessando `.so` exige RTTI compatível entre a biblioteca e o
  consumidor, e quebra quando os dois vieram de compiladores ou bibliotecas
  padrão diferentes (L-22 do `GODS_LAWS.md` do GlintFx). Embutido, a fronteira
  de `.so` não existe dentro do binário final do jogo.
- **Nada tinha sido construído sobre o vínculo compartilhado**, então a troca
  custa quase nada agora.

**O argumento contrário, registrado:** quem recompila o jogo passa pelas duas
opções do mesmo jeito. A diferença vale só contra quem troca um arquivo sem
programar, que é justamente o curioso que o selo quer barrar.

**Licença:** o GlintFx tem a mesma licença do jogo, AGPL-3.0-or-later
(`THIRD-PARTY-LICENSES.md`), e o executável final já era obra combinada sob
ela; embutir não muda isso, e o pacote do jogo segue levando os avisos de
licença (GW-08).

**O GlintFx se constrói compartilhado por padrão** (L-19 do `GODS_LAWS.md`
dele, e a opção `BUILD_SHARED_LIBS`, ligada no `cmake/GlintfxOptions.cmake`
dele), mas o modo estático é o que o pré-CI dele também constrói
(`tools/preci.sh`). Os caminhos completos estão nos cross-refs. Dentro do nosso CI, cada entrada da matriz
(ADR-024) compila o GlintFx e o jogo com o mesmo compilador, no mesmo build.

### Alternativas de vínculo consideradas

**A. Embutido (`BUILD_SHARED_LIBS=OFF`), escolhida em 23/12/2026.**
**Prós:** um executável só; nenhum arquivo do selo para trocar; nenhuma
fronteira de RTTI entre compiladores dentro do binário final.
**Contras:** o GusWorld deixa de exercitar o caminho de consumo compartilhado
que o GlintFx testa (`tests/embed_dll_colocation/`, colocação de `.dll` no
Windows); o executável fica maior.
**Aceita.**

**B. Arquivo à parte (`BUILD_SHARED_LIBS=ON`), espelhando o padrão do GlintFx.**
**Prós:** o mesmo modo em que o framework se testa e se documenta.
**Contras:** o arquivo do selo pode ser trocado sem programar; reabre a classe
de bug de ABI entre compiladores para quem compila fora do nosso CI; a
entrega aos testadores ganha um arquivo a mais para faltar.
**Rejeitada pelo líder em 23/12/2026.**

## Alternativas consideradas (mecanismo de consumo)

### A. `FetchContent` do CMake, apontando para uma tag/commit do GlintFx

**Prós:** não exige comando `git submodule` separado; quem faz `git clone`
comum já recebe tudo via `cmake -S . -B build` (com `FETCHCONTENT_SOURCE_DIR`
opcional para apontar a um clone local).
**Contras:** baixa o GlintFx de novo a cada `build/` limpo (custo de rede e
tempo repetido, sem cache local por padrão); o ponteiro de versão fica
enterrado dentro do `CMakeLists.txt` em vez de ser um objeto de primeira
classe do git, que é como o líder já pensa nos dois repositórios ("evoluem
juntos").
**Rejeitada**, mas registrada porque o GlintFx já tem teste próprio
(`tests/package/`) provando que também funciona por este caminho — não é
mecanismo incompatível, é a segunda melhor opção.

### B. Gerenciador de pacote C++ (Conan, vcpkg)

**Prós:** ecossistema maduro de versionamento e cache binário.
**Contras:** GlintFx não publica pacote nesses gerenciadores (nem é objetivo
dele fazê-lo, por ser um framework em desenvolvimento ativo do mesmo autor);
adotar um gerenciador de pacote para consumir UM único repositório privado ao
autor é overengineering — resolve um problema (descoberta e distribuição
para terceiros) que não existe aqui.
**Rejeitada.**

### C. Cópia vendorizada manual (`cp -r` do GlintFx para dentro do GusWorld)

**Prós:** nenhuma dependência de ferramenta.
**Contras:** viola a reprodutibilidade que motivou a pergunta — não há
registro automático de qual commit do GlintFx foi copiado, atualizar vira
um `diff` manual sujeito a erro, e o histórico de "quem mudou o quê" se
perde. É exatamente o "dublê" que a GW-05 do `GODS_LAWS.md` proíbe em
espírito, ainda que a GW-05 fale de runtime, não de build: um vendor manual
sem rastreio é uma cópia que finge ser a coisa original.
**Rejeitada.**

### D. Submódulo git, pinado num commit (escolhida)

**Prós:** reprodutibilidade exata e nativa do git; o ponteiro do submódulo
é ele mesmo um objeto versionado, revisável em `git diff`/`git log`;
atualizar é um ato visível e deliberado, nunca silencioso; combina bem com
`add_subdirectory` já provado pelos testes `tests/embed*` do GlintFx.
**Contras:** exige que quem clona o GusWorld rode
`git submodule update --init --recursive` (ou `git clone --recurse-submodules`)
— um passo a mais documentado no `README`, não automático por padrão do git.
**Aceita.**

## Consequências

**Positivas:**
- Todo commit do GusWorld aponta para um GlintFx exato; bisecção de bug entre
  os dois repositórios vira mecânica, não arqueologia.
- Atualizar o framework é decisão visível (um commit dedicado no GusWorld),
  nunca acontece "de graça" ao puxar `main` do GlintFx.
- Consistente com `add_subdirectory`, já testado e funcionando dentro do
  próprio GlintFx (`tests/embed/`, `tests/embed_name_collision/`).
- O jogo sai como um executável só, com o GlintFx dentro: nenhum arquivo do
  selo para trocar, nenhuma biblioteca para faltar na máquina do testador e
  nenhuma fronteira de RTTI entre compiladores no binário final.

**Negativas / aceitas como custo:**
- Clone "ingênuo" (`git clone` sem `--recurse-submodules`) deixa o diretório
  do GlintFx vazio até rodar `git submodule update --init`; precisa constar
  no `README` e, idealmente, num script de bootstrap.
- Submódulo git tem reputação de superfície de erro humano (esquecer de
  commitar o avanço do ponteiro, ou commitar sem querer um ponteiro "solto"
  fora de qualquer branch do GlintFx). Mitigação: revisão de PR sempre olha
  o diff do ponteiro do submódulo como qualquer outra mudança de linha.
- O GusWorld não exercita o consumo compartilhado que o GlintFx testa
  (`tests/embed_dll_colocation/`), e o executável fica maior.

## Caminho do submódulo: `framework/GlintFx`, decidido pelo líder em 25/08/2026

O caminho exato do submódulo dentro da árvore do GusWorld não tinha sido
decidido na primeira leitura desta ADR — três convenções comuns foram
oferecidas ao líder (`external/GlintFx`, `vendor/GlintFx`, ou `GlintFx/` na
raiz, espelhando `../GlintFx` do ambiente de desenvolvimento).

**O líder não escolheu nenhuma das três. Escolheu `framework/GlintFx`.**

**A razão, registrada porque é boa e vale para qualquer consumidor futuro do
GlintFx, não só para este projeto:** `vendor/` sugere fornecedor de
terceiro — uma dependência de fora, cuja evolução não é responsabilidade de
quem a consome. O GlintFx **não é isso**: é projeto irmão deste, do mesmo
autor, e os dois evoluem juntos (ver "Por que reprodutibilidade exata"
acima). `external/` tem o mesmo problema em grau menor — descreve
localização, não natureza. `framework/` diz exatamente o que a pasta é, e
mantém legível, pelo próprio nome do diretório, a fronteira que a LEI ZERO
protege: o GusWorld liga em exatamente duas coisas, e uma delas mora num
diretório cujo nome não deixa dúvida sobre qual das duas é.

**Aplicação:** `git submodule add https://github.com/petrinhu/GlintFx.git
framework/GlintFx`, e `add_subdirectory(framework/GlintFx)` no
`CMakeLists.txt` raiz do GusWorld.

## Riscos / pontos de atenção

- Enquanto o GlintFx muda rápido (11 dias, 359 commits medidos em outro
  projeto irmão — ver memória de sessão), o GusWorld pode ficar "atrasado"
  de propósito, esperando uma função específica (GW-07: pedido só quando o
  jogo esbarrar de fato na falta). Isso é o comportamento desejado, não um
  bug do mecanismo de pino.
- CI precisa rodar `git submodule update --init --recursive` (ou
  `actions/checkout` com `submodules: true`/`recursive`) em toda entrada da
  matriz — item para a ordem de serviço que escrever o workflow de fato.
- O modo estático depende de o GlintFx seguir oferecendo a opção
  `BUILD_SHARED_LIBS=OFF`. Se um dia ele deixar de oferecer, a escolha volta
  ao líder.
- Embutir não protege contra quem recompila o jogo: o caminho da chave do
  selo é público pela licença, e o selo barra só quem troca ou edita um
  arquivo sem programar (GW-25).

## Reversibilidade

Two-way door. Nenhum código de jogo existe hoje que dependa do mecanismo de
consumo nem do modo de vínculo; trocar de submódulo para `FetchContent` (ou
vice-versa), ou de embutido para arquivo à parte, é reescrever um bloco de
`CMakeLists.txt` e um comando de clone, não retrabalhar lógica de jogo.

## Cross-refs

- [ADR-022](ADR-022-cmake-versao-minima-fixada.md) (o sistema de build que hospeda este `add_subdirectory`; ADR irmão, razão de mudar distinta por GW-33)
- [ADR-024](ADR-024-ci-cinco-plataformas-cachyos-container.md) (a matriz de nove entradas, em que cada célula compila o GlintFx e o jogo com o mesmo compilador)
- `../../../GODS_LAWS.md` LEI ZERO, GW-05, GW-06, GW-07 (de onde vem a função, não como ela chega ao build), GW-08 (AGPL-3.0-or-later, a licença do jogo e do GlintFx), GW-17 (a lista fechada do cabeçalho do sorteio), GW-25 (o selo e a cifra do save moram no GlintFx), GW-33
- `../../../GlintFx/CMakeLists.txt` (comentários `FIX-CONSUMO`, `PROJECT_SOURCE_DIR`/`PROJECT_BINARY_DIR` — o desenho do GlintFx já assume ser consumido por `add_subdirectory`)
- `../../../GlintFx/tests/embed/`, `tests/embed_name_collision/`, `tests/embed_dll_colocation/`, `tests/package/` (os quatro modos de consumo que o próprio GlintFx já testa)
- `../../../../GlintFx/GODS_LAWS.md` L-19 (biblioteca compartilhada por padrão, superfície pública opaca) e L-22 (a nota de ABI e RTTI sobre exceção atravessando `.so`)
- `../../../../GlintFx/cmake/GlintfxOptions.cmake` (a opção `BUILD_SHARED_LIBS`) e `../../../../GlintFx/tools/preci.sh` (o pré-CI dele, que também constrói o modo estático)

**Última revisão:** 24/12/2026, decisão do líder: o submódulo entra na árvore já na primeira fatia de regras, só com o cabeçalho do sorteio visível às regras, a trava das camadas conferindo e a tela desligada. Revisão anterior: 23/12/2026, decisão do líder (revisão técnica do CTO, ponto 9): o GlintFx vai dentro do executável do jogo.
