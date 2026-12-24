# ADR-024: CI das cinco plataformas — dois compiladores no Linux, MSVC no Windows, CachyOS via container oficial

| | |
|---|---|
| **Status** | Accepted (decisão do líder, 25/08/2026) |
| **Data** | 2026-08-25 |
| **Decisor** | petrinhu (líder supremo) |
| **Reversibilidade** | Two-way door quanto ao mecanismo de CI (trocar imagem, runner ou compilador não afeta código de jogo); one-way door reputacional se a matriz declarar uma plataforma verde sem cobertura real (GW-09: "verde no Arch não autoriza declarar CachyOS suportado"), ou se declarar uma entrada de compilador não-bloqueante (GW-20). |

## Contexto

A GW-09 e a GW-20 do `GODS_LAWS.md` exigem cinco entradas distintas de CI
(Fedora, o primário, Ubuntu, Arch, CachyOS e Windows), todas em `:latest`, e
são explícitas: **"CachyOS não é Arch renomeado" e não é coberto pelo job de
Arch**. O que faltava decidir era **como rodar CachyOS de verdade** num
provedor de CI hospedado (GitHub Actions), que não oferece um runner nativo
CachyOS entre suas imagens padrão (`ubuntu-latest`, `windows-latest`,
`macos-latest`).

Sem uma imagem oficial, a tentação seria uma de duas saídas ruins: (a) rodar
o job de CachyOS sobre uma imagem Arch genérica reconfigurada para "parecer"
CachyOS, o que contradiz a GW-09 no espírito (a lei existe justamente para
distinguir toolchain e repositórios próprios do CachyOS do Arch puro); ou
(b) usar uma imagem de terceiro não afiliada ao projeto CachyOS, cuja
manutenção e fidelidade ninguém garante.

**Acréscimo de 25/08/2026, mesma ordem de serviço:** o líder tomou mais duas
decisões que pertencem a esta mesma ADR, por serem parte da mesma
preocupação (estratégia de CI/plataforma, GW-09/GW-20), e fecham o item `G6`
— a única decisão pendente dentro da cadeia crítica do projeto:

- **Compilador no Linux: GCC e Clang, os dois.** Razão do líder, verbatim
  em espírito: os dois compiladores pegam classes de bug diferentes, e com
  `-Werror` (portão 1 da GW-19) a divergência entre eles aparece cedo — no
  commit que a introduziu, não meses depois.
- **Compilador no Windows: MSVC.** ABI nativa do sistema, binário sem
  runtime de terceiro (nem MinGW, nem libc++ extra), e é o toolchain que
  mais diverge do mundo POSIX — o melhor detector, portanto, de código que
  silenciosamente só funciona em Linux/macOS.

## Decisão

**CachyOS entra na matriz de CI como container da imagem oficial
`cachyos/cachyos:latest`, dentro de um job hospedado num runner Linux comum
(`ubuntu-latest` como host, `container: cachyos/cachyos:latest` como
ambiente de execução).** É a mesma técnica usada para Fedora e Arch na
mesma matriz: o host apenas providencia a máquina, o container é o ambiente
de compilação real.

**Fedora e Ubuntu entram do mesmo jeito**, por consistência de matriz:
`container: fedora:latest` e `container: ubuntu:latest`. **Arch entra como
`container: archlinux:latest`.** Nenhuma imagem da matriz fixa versão,
inclusive a do Fedora, o alvo primário (GW-09, decisão do líder de
11/10/2026), com o custo que a lei aceita: o CI pode ficar vermelho por
atualização de distro, não só por mudança de código.

**Cada uma das quatro plataformas Linux compila com GCC E com Clang, os
dois** — cada combinação (plataforma × compilador) é uma entrada própria e
**bloqueante** da matriz, nunca informativa (GW-20: "a matriz de cinco
plataformas... nenhuma não bloqueante" — a mesma régua se estende, por
decisão do líder, ao par de compiladores dentro de cada plataforma Linux).

**Windows compila com MSVC, e é o único alvo sem container**, rodando
nativamente em `windows-latest`, porque não existe equivalente de container
Linux para o toolchain MSVC no mesmo sentido, e porque MSVC é justamente o
compilador que a decisão do líder escolheu para esse alvo (não GCC/Clang via
MinGW, que reintroduziria uma ABI POSIX-like sobre Windows e anularia o
propósito de ter MSVC como o detector mais divergente do POSIX).

## Contagem de entradas da matriz: NOVE

A matriz tem NOVE entradas, a leitura literal e uniforme das duas decisões
de compilador — **GCC e Clang, os dois, em CADA uma das quatro plataformas
Linux** —, sem exceção de plataforma:

| Plataforma | Compilador(es) | Entradas |
|---|---|---|
| Fedora (primário) | GCC **e** Clang | 2 |
| Ubuntu | GCC **e** Clang | 2 |
| Arch | GCC **e** Clang | 2 |
| CachyOS | GCC **e** Clang | 2 |
| Windows | MSVC | 1 |
| **Total** | | **9** |

**Razão dele, registrada porque é a que sustenta a decisão: cobertura
desigual esconde bug.** Se só o Fedora rodasse Clang (ou qualquer outro
subconjunto), um aviso que só o Clang do **Arch** desse — por exemplo, uma
diferença de versão de libc/headers entre as distros — passaria despercebido
até alguém compilar manualmente naquela combinação específica. Testar os
dois compiladores em **todas** as quatro plataformas Linux é o que garante
que a divergência apareça em qualquer distro onde ela exista, não só
naquela que o CI escolheu arbitrariamente testar com os dois.

**As nove entradas são bloqueantes, sem exceção (GW-20).** Nenhuma delas é
informativa nem pode ficar de fora do gate de push (GW-32).

## Evidência de que a imagem oficial existe

Duas fontes, uma delas de precedente direto e mais forte que a outra:

1. **Busca web:** o projeto CachyOS mantém `CachyOS/docker` no GitHub
   ("CachyOS Docker Images for the x86-64, x86-64-v3") com releases
   publicadas, e publica a imagem resultante em `cachyos/cachyos` no Docker
   Hub.
2. **Precedente medido, mais forte:** o GlintFx — o framework do qual este
   próprio projeto depende (LEI ZERO) — **já usa esta exata imagem em
   produção**. Lido diretamente em
   `../GlintFx/.github/workflows/ci.yml`, linhas 134 e 143:
   `imagem: cachyos/cachyos:latest`, dentro do mesmo job `linux` que também
   cobre Fedora, Ubuntu e Arch. Não é uma imagem hipotética: é uma decisão
   idêntica, do mesmo líder, já rodando e (presumivelmente) verde no
   repositório irmão. Isto responde de forma direta ao ponto de parada que
   esta ordem de serviço previa ("se não existir imagem oficial, pare e
   reporte") — a imagem existe e já está em uso.

## O GlintFx embutido e o compilador único por célula (ADR-023)

Desde a decisão do líder de 23/12/2026, o GlintFx entra embutido no
executável do jogo (ADR-023). **Cada entrada desta matriz compila o GlintFx
(via `add_subdirectory` do submódulo) e o jogo com o mesmo
`CMAKE_CXX_COMPILER`**, nunca um em GCC e o outro em Clang dentro da mesma
célula. Embutido, o binário final não tem fronteira de `.so`, e a nota de ABI
do GlintFx (L-22 dele, sobre exceção atravessando essa fronteira) não tem
onde se aplicar dentro do jogo; a célula segue com um compilador só porque
ela existe para provar aquela combinação. As razões do vínculo estão no
ADR-023, para não duplicar o texto em dois ADRs sobre razões de mudar
diferentes (GW-33).

## Alternativas consideradas

### A0. Um único compilador no Linux (o default de cada distro), como estava implícito antes desta ordem de serviço

**Prós:** metade das entradas de matriz Linux, custo de CI menor.
**Contras:** não detecta código que compila num compilador e não no outro
até alguém compilar manualmente com o compilador não testado — exatamente a
classe de bug que o líder quer pegar cedo, no commit que a introduziu, via
`-Werror`.
**Rejeitada pelo líder.**

### A1. Rodar o job de CachyOS sobre `archlinux:latest`, com `pacman.conf` do CachyOS injetado manualmente

**Prós:** nenhuma dependência de uma imagem de terceiro.
**Contras:** é exatamente o "CachyOS renomeado" que a GW-09 proíbe — não é
CachyOS de verdade, é Arch com repositórios trocados na hora, sem os
compiladores, flags e otimizações que o CachyOS de fato distribui (o CachyOS
compila pacotes com otimizações de CPU próprias, ex. `x86-64-v3`, e um
`pacman.conf` remendado por cima do Arch não reproduz isso). Mentiria sobre
o que está sendo testado.
**Rejeitada.**

### A2. Imagem de terceiro não afiliada ao projeto CachyOS

**Prós:** poderia existir alguma pronta em algum registro público.
**Contras:** nenhuma garantia de fidelidade ao CachyOS real nem de
manutenção contínua; nenhuma auditabilidade de proveniência.
**Rejeitada** — nem chegou a ser necessária, porque a imagem oficial existe.

### A3. Container da imagem oficial `cachyos/cachyos:latest` (escolhida para a imagem; GCC+Clang decidido à parte, acima)

**Prós:** é CachyOS de verdade — mesmos repositórios, mesmos compiladores,
mesmas flags; mantida pelo próprio projeto CachyOS; já provada em produção
no repositório irmão GlintFx.
**Contras:** `:latest` é uma tag móvel, a mesma de todas as imagens da
matriz desde a GW-09 de 11/10/2026, e a mesma escolha já feita pelo GlintFx;
o custo de o CI ficar vermelho por mudança da distro é o que a GW-09 aceita.
**Aceita.**

## Consequências

**Positivas:**
- CachyOS testado de verdade, com os compiladores e repositórios que o
  jogador CachyOS de fato usa — nenhuma mentira de cobertura.
- Estrutura de matriz idêntica à do GlintFx: qualquer pessoa que já entenda
  o CI de um projeto entende o do outro.
- Item de parada previsto na ordem de serviço ("se não existir imagem
  oficial, pare e reporte") não se aplicou — a imagem existe e está provada.
- Divergência GCC/Clang some cedo: com `-Werror` (GW-19 portão 1), um
  aviso que só aparece num dos dois compiladores derruba o build no
  commit que o introduziu, não meses depois numa auditoria.
- MSVC no Windows detecta código que assume POSIX silenciosamente (paths,
  `#include` de cabeçalho não-padrão, comportamento de `signed`/`unsigned`
  divergente), porque é o compilador que mais se afasta desse mundo.
- Nenhuma célula da matriz mistura o compilador do GlintFx com o do jogo
  (ver a seção "O GlintFx embutido e o compilador único por célula" acima).

**Negativas / aceitas como custo:**
- Toda imagem da matriz é tag móvel (`:latest`): uma falha de CI pode vir de
  mudança upstream da distro, não do GusWorld. Mesmo custo que o GlintFx já
  paga hoje. A matriz usa `fail-fast: true` (L-35, 23/12/2026: parar na
  primeira falha), então uma entrada vermelha cancela as outras; depois de
  confirmar no log que a falha é de ambiente, `gh run rerun --failed <id>`
  roda de novo só as entradas que falharam.
- Container Linux não cobre teste de superfície gráfica real (janela,
  input): irrelevante hoje, porque a camada `present/` ainda não nasceu; ela
  tem só o marcador da espinha, desligado por padrão (GW-06, GW-27). Fica
  registrado para quando nascer: a prática já em uso no GlintFx
  é compositor Wayland aninhado dentro do container, nunca a sessão viva.
- **A matriz cresce de cinco para nove entradas**, confirmado pelo líder
  (ver seção de contagem acima). Custo de tempo e minutos de CI por push
  aumenta proporcionalmente, e nenhuma das nove entradas pode ser não
  bloqueante (GW-20) — custo aceito conscientemente em troca de cobertura
  uniforme (cobertura desigual esconde bug, razão do líder).

## Riscos / pontos de atenção

- **Nunca declarar CachyOS suportado a partir de um job verde de Arch.** A
  GW-09 é textual sobre isso; a matriz tem de manter as duas entradas
  fisicamente separadas, cada uma com seu próprio resultado de CI visível.
- Acompanhar se o CachyOS um dia publicar uma tag versionada estável (em vez
  de só `:latest`); se sim, é decisão do líder migrar, não automática.
- **Nunca misturar compiladores dentro da mesma célula da matriz** (GlintFx
  compilado por um, jogo pelo outro): a célula deixaria de provar a
  combinação que ela nomeia (ver ADR-023).
- A contagem exata da matriz **é nove entradas**, confirmado pelo líder
  (ver seção "Contagem de entradas da matriz" acima) — não fica mais
  pendente.

## Reversibilidade

Two-way door quanto ao mecanismo: trocar a imagem, o runner, o compilador ou
a forma de hospedar CachyOS no CI não toca em nenhum código de jogo. One-way
door reputacional se a matriz um dia disser "CachyOS suportado" sem esta
entrada verde e isolada (GW-09), ou se uma entrada de compilador virar
não-bloqueante (GW-20) — ambos os erros que as leis nomeiam explicitamente
para nunca acontecer.

## Cross-refs

- [ADR-022](ADR-022-cmake-versao-minima-fixada.md) (a versão de CMake que cada uma destas imagens precisa entregar, e o gerador de cada compilação: Ninja, com a exceção provisória do Windows, que monta com o gerador do Visual Studio até a missão de abertura passar; o piso medido ali usa exatamente estas mesmas imagens)
- [ADR-023](ADR-023-glintfx-submodulo-git-pinado.md) (o submódulo que cada job desta matriz precisa inicializar via `git submodule update --init --recursive` ou checkout recursivo, a partir da primeira fatia de regras, e o vínculo embutido no executável do jogo)
- `../../../GODS_LAWS.md` GW-09, GW-19 (portão 1, `-Werror`, a razão de testar dois compiladores), GW-20, GW-33
- `../../../GlintFx/.github/workflows/ci.yml` (o precedente medido, linhas 60-150 e 218 em diante)
- <https://github.com/CachyOS/docker>, <https://hub.docker.com/r/cachyos/cachyos> (a imagem oficial)

**Última revisão:** 24/12/2026: o submódulo entra na árvore já na primeira fatia de regras, e o Windows monta com o gerador do Visual Studio até a missão de abertura passar, pelas decisões do líder de 24/12/2026. Revisão anterior: 23/12/2026: todas as imagens em `:latest`, pela GW-09 (revisão técnica do CTO, parte 2, B.1), e o GlintFx embutido no executável, pela decisão do líder de 23/12/2026 (ponto 9).
