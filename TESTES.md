# Guia Completo de Testes, Qualidade e Auditoria


---

> Documento instrucional para qualquer agente de IA ou engenheiro executar a suíte
> completa de verificação em projetos **C · C++ · Python · Rust · Node.js/TypeScript**.
> As seções T1-T12 e A1-A10 cobrem C/C++. As seções T13-T15 e A11-A13 cobrem os demais stacks.
> Adapte os caminhos e nomes de módulos conforme o projeto alvo.

---

## Exceções do GusWorld: leia antes do resto

Decisão do líder de 23/12/2026 (revisão técnica do CTO, ponto 3): esta página diz o que deste manual não vale no GusWorld e qual lei ou registro de decisão manda no lugar; o corpo do manual não muda. Toda ordem de serviço de código cita esta página. Onde uma seção diverge do [GODS_LAWS.md](GODS_LAWS.md), vale a lei, mesmo fora desta lista.

| Onde no manual | O que não vale no GusWorld | O que manda no lugar |
|---|---|---|
| Cabeçalho, T15.1, T15.3 e T15.4 | Python, Rust e Node/TypeScript | o jogo é só C++23 (GW-03); ferramenta de apoio ao build que não vai ao jogador fica fora dessa proibição |
| T1 | Google Test | harness de teste próprio e mínimo, sem framework de terceiro (`docs/tech/adr/ADR-025-harness-teste-proprio-minimo.md`), em TDD estrito, vermelho e depois verde (GW-19) |
| T8 | `trufflehog` | a busca de segredo do CI é o `gitleaks`, sobre o histórico inteiro (GW-19, portão 4) |
| T10 | SQL injection | o jogo não tem banco de dados |
| T12 | o conjunto de ferramentas e a consulta direta a NVD e OSV | a varredura de CVE do CI (`.github/workflows/cve.yml`), com `grype` e `trivy`; a conferência do OSV é limite declarado |
| T14, "dumps binários" | formato de dump como fonte de verdade | não há formato de dump próprio: estados se comparam pelos bytes do save, e a luta, pela lista de acontecimentos (`docs/tech/adr/ADR-028-contrato-tecnico-das-regras.md`, ponto 8) |
| T15.0 | contêiner de CI capado, portão de memória e comandos de instalação | teste sem janela roda na máquina, pela fila de trabalho pesado e com os limites da L-11 global, e teste com janela, teclado ou foco roda isolado, nunca na sessão do líder (GW-35); instalar qualquer pacote pede o líder antes (GW-28) |
| T15.2 | `scripts/preci.sh`, a pasta `src/` e as flags do exemplo | o espelho local do CI é `tools/ci/local/mirror.sh`; o build é `cmake -S . -B <dir> -G Ninja -DGUSWORLD_WERROR=ON`, e as flags moram em `cmake/GusworldCompileOptions.cmake` |
| T15.5 | gancho `pre-push` | os ganchos do projeto são `commit-msg` e `pre-commit`, instalados por `tools/git-hooks/install.py` |
| T15, "Limitação" | fixar a imagem do CI por digest | toda imagem do CI acompanha `:latest`, sem pino, com o custo aceito (GW-09) |
| A2 | o critério "API em widget, SQL em domínio" | dependência só para baixo entre as cinco camadas e o GlintFx só em `present/`, conferidos pelos portões de camada e de direção (GW-17) |
| A3 | UI/UX e acessibilidade agora | espera a camada `present/`, que só nasce com o GlintFx (GW-06, GW-27); as boas práticas do objetivo são o nível básico da lista pública de acessibilidade em jogos (Game Accessibility Guidelines, nível "Basic") mais os números de contraste e de clarões da WCAG 2.2, e os clarões se contam em gravações do jogo por um programa livre que só confere e não entra no jogo; no primeiro teste com a família, um trecho se joga com uma mão só, outro sem som, e as telas passam por um filtro de daltonismo (decisão do líder de 23/12/2026; `docs/design/pillars.md`, Pilar 4, e `docs/qa/playtest_plan_vs.md` §5) |
| Índice | as seções T3, T5, T6, T7, T9, T11, A1 e A4 a A9, "Classificação de Problemas" e "Formato de Patch" | não existem neste arquivo; a cobertura não tem meta numérica (GW-19) |

---

## Índice

1. [Pré-requisitos e Instalação](#1-pré-requisitos-e-instalação)
2. [T1  -  Testes Unitários](#t1--testes-unitários)
3. [T2  -  Análise Estática](#t2--análise-estática)
4. [T3  -  Fuzzing de Inputs](#t3--fuzzing-de-inputs)
5. [T4  -  Análise Dinâmica de Memória](#t4--análise-dinâmica-de-memória)
6. [T5  -  Scanning de Dependências](#t5--scanning-de-dependências)
7. [T6  -  Teste de APIs](#t6--teste-de-apis)
8. [T7  -  Scanning de Binário](#t7--scanning-de-binário)
9. [T8  -  Verificação de Secrets](#t8--verificação-de-secrets)
10. [T9  -  Teste de Rede](#t9--teste-de-rede)
11. [T10  -  SQL Injection](#t10--sql-injection)
12. [T11  -  Fuzzing de Protocolos de Rede](#t11--fuzzing-de-protocolos-de-rede)
13. [T12  -  Busca de CVEs nas Dependências](#t12--busca-de-cves-nas-dependências)
14. [A1  -  Descoberta e Modelagem](#a1--descoberta-e-modelagem)
15. [A2  -  Auditoria de Arquitetura e Camadas](#a2--auditoria-de-arquitetura-e-camadas)
16. [A3  -  UI/UX e Acessibilidade](#a3--uiux-e-acessibilidade)
17. [A4  -  QA Geral C++](#a4--qa-geral-c)
18. [A5  -  Análise Estática e Dinâmica C/C++](#a5--análise-estática-e-dinâmica-cc)
19. [A6  -  Cobertura de Testes](#a6--cobertura-de-testes)
20. [A7  -  Dependências e Acoplamento](#a7--dependências-e-acoplamento)
21. [A8  -  Consistência .h vs .cpp](#a8--consistência-h-vs-cpp)
22. [A9  -  Análise Arquitetural Geral](#a9--análise-arquitetural-geral)
23. [A10  -  Relatório Final de Auditoria](#a10--relatório-final-de-auditoria)
24. [Classificação de Problemas](#classificação-de-problemas)
25. [Formato de Patch](#formato-de-patch)

---

## T1  -  Testes Unitários

**Objetivo:** verificar que cada módulo se comporta conforme especificado de forma isolada.

**Ferramenta:** Google Test.

**Critério de aprovação:** 0 falhas.

---

## T2  -  Análise Estática

**Objetivo:** detectar bugs, má práticas e problemas de segurança sem executar o código.

**Ferramentas:** `cppcheck` + `clang-tidy`.

---

## T4  -  Análise Dinâmica de Memória

**Objetivo:** detectar vazamentos de memória, acessos inválidos e comportamento indefinido em runtime.

**Ferramentas:** AddressSanitizer (ASan) + UndefinedBehaviorSanitizer (UBSan).

---

## T8  -  Verificação de Secrets

**Objetivo:** garantir que nenhuma credencial, token ou chave privada foi commitada no repositório.

**Ferramentas:** `gitleaks` + `trufflehog`.

---

## T10  -  SQL Injection

**Objetivo:** verificar que as queries a banco de dados são seguras contra injeção de SQL.

**Ferramenta:** `sqlmap` + revisão manual de prepared statements.

---

## T12  -  Busca de CVEs nas Dependências

**Objetivo:** identificar vulnerabilidades conhecidas (CVE) nas bibliotecas usadas pelo projeto.

**Ferramentas:** `trivy` + `grype` + consulta a NVD/OSV.

---

## T14  -  Integração (Sandbox)

**Objetivo:** Validação fim-a-fim contra fontes de verdade (Dumps binários).

---

## T15  -  Pré-CI · Espelhar CI Localmente

**Objetivo:** rodar a MESMA suíte que o CI roda, antes de push/tag, evitando ciclo "push, esperar 8 min, falhar, corrigir". Funciona em qualquer stack porque os comandos do CI são exatamente os mesmos comandos locais.

> **Escopo de uso:** Rodar APENAS como pré-flight antes de `git push` que dispara CI/release. NÃO substituem o CI remoto e NÃO devem ser usados como gate único de envio final: o envio definitivo do projeto SEMPRE passa pelo CI no servidor (fonte de verdade). Pré-CI local antecipa falhas óbvias para reduzir ida-volta; CI remoto valida que o build é reprodutível fora da máquina do dev. 

### T15.0  Instalar ferramentas necessárias

Cada stack exige um conjunto de ferramentas para os testes T15.X. Instale antes do primeiro uso; depois apenas atualizar quando precisar.
Crie o próprio container de CI capado em [8? - adapte à máquina atual]GB RAM e -j2. Crie um gate para CI local pesado como o primeiro step do job pesado: lê MemAvailable, espera com sleep até ≥[12? - adapte à máquina atual]GB RAM GiB livres (config por env), com timeout de [minutos adequados]min pra não travar a fila. Se o projeto precisar de conteiner maior ou menor ou de outra especificação como "Selftest sem esperar 45 minutos: um gate cuja única prova é rodar em produção não tem prova. Ele injeta um MemAvailable falso e demonstra os três caminhos: limiar já satisfeito (sai na hora), nunca satisfeito (estoura e falha), satisfeito depois de N leituras (reporta quanto esperou)." ou "Progresso legível a cada leitura. Um step mudo por 40 minutos parece travado, e alguém mata a fila achando que enguiçou. Defaults funcionam sem env nenhum. Se os números vivessem só no YAML, rodar o script à mão daria comportamento diferente do CI — e aí a ferramenta mente sobre si mesma.", pergunte ao líder usando AskUserQuestion sem painel lateral que adaptação você precisa fazer a essas configs do conteiner para caber ao seu projeto específico, dando a primeira opção como a mais recomendada, coloque "(Recomendada)" no final da opcao.

**Python (uv):**
```bash
# uv (gerenciador único; instala todo o resto via uv sync)
curl -LsSf https://astral.sh/uv/install.sh | sh
# Dentro do projeto: ruff, mypy, pytest, bandit, import-linter, coverage
# vêm de [project.optional-dependencies].dev e instalam com:
uv sync --extra dev
```

**C++:**
```bash
# Fedora
sudo dnf install cmake ninja-build clang clang-tools-extra cppcheck
# Debian/Ubuntu
sudo apt install cmake ninja-build clang clang-tidy clang-format cppcheck
```

**Rust:**
```bash
# Toolchain
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
# Componentes
rustup component add rustfmt clippy
cargo install cargo-audit
```

**Node/TypeScript:**
```bash
# Node 20+ (LTS)
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install nodejs
# Gerenciador de pacotes preferido (pnpm)
npm install -g pnpm
# Dentro do projeto: deps vêm de devDependencies
pnpm install
```

**Container-level (qualquer stack):**
```bash
# Fedora
sudo dnf install docker
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"  # relogar depois
# Debian/Ubuntu
sudo apt install docker.io
```

**Dois níveis de espelhamento:**

1. **Host-level (rápido).** Executar binário a binário no host. Idêntico ao CI exceto pelo OS subjacente (libs do sistema). Cobre 90 % das falhas de CI: lint, type-check, testes, contratos, security scan, build.
2. **Container-level (lento, idêntico).** Rodar a imagem Docker que o CI usa via `act` (GitHub Actions) ou `docker run` direto. Necessário quando se suspeita de deps de SO (ex.: bindings gráficos + libGL).

### T15.1  Python (uv + pyproject)

Crie `scripts/preci.sh` na raiz do repo, modelo abaixo. Rode `./scripts/preci.sh` antes de `git push`.

```bash
#!/usr/bin/env bash
set -euo pipefail

echo "== ruff check =="
uv run ruff check src/ tests/

echo "== ruff format check =="
uv run ruff format --check src/ tests/

echo "== mypy strict =="
uv run mypy src/

echo "== import-linter (hex/clean arch) =="
uv run lint-imports

echo "== bandit (high+) =="
uv run bandit -r src/ -c bandit.yaml --severity-level medium

echo "== pytest unit =="
uv run pytest -m unit -q --no-cov

echo "== build wheel + sdist =="
uv build

echo "ALL GREEN"
```

Replicar em container (1:1 com CI GitHub Actions). Sem volume de host: a árvore entra pela entrada padrão e o log sai pela saída de erro. O SELinux desta máquina está `Enforcing` e bloqueia `container_t`, e `-v` com `:Z` reetiqueta arquivos do host (fonte: `CLAUDE.md` do projeto GusWorld, seção de restrições desta máquina).

```bash
tar -C "$PWD" -cf - . | docker run --rm -i -w /work \
  catthehacker/ubuntu:act-22.04 bash -c '
  tar -xf - -C /work && exec 1>&2
  apt-get update -qq && apt-get install -y -qq libxcb-cursor0 libxcb-icccm4 \
    libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 \
    libxcb-shape0 libxcb-sync1 libxcb-xfixes0 libxcb-xinerama0 libxcb-xkb1 \
    libxkbcommon-x11-0 libegl1 libgl1 libfontconfig1 libdbus-1-3 >/dev/null
  curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null
  export PATH="$HOME/.local/bin:$PATH"
  uv sync --extra dev
  bash scripts/preci.sh
'
```

> Nesta máquina, volume de host não funciona com o SELinux em `Enforcing`: a árvore entra por `tar` na entrada padrão, como no exemplo acima (fonte: `CLAUDE.md` do projeto GusWorld).

### T15.2  C++ (CMake + Ninja)

`scripts/preci.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
BUILD=build/preci

echo "== clang-format check =="
find src/ tests/ -name '*.cpp' -o -name '*.h' | xargs clang-format --dry-run -Werror

echo "== cmake configure (strict warnings) =="
cmake -S . -B "$BUILD" -G Ninja \
  -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_CXX_FLAGS="-Wall -Wextra -Wpedantic -Werror -Wshadow -Wnull-dereference"

echo "== compile =="
cmake --build "$BUILD" --parallel

echo "== clang-tidy =="
find src/ -name '*.cpp' -exec clang-tidy {} -p "$BUILD" \;

echo "== cppcheck =="
cppcheck --enable=all --inline-suppr --error-exitcode=1 --suppress=missingIncludeSystem src/

echo "== ctest =="
ctest --test-dir "$BUILD" --output-on-failure

echo "ALL GREEN"
```

### T15.3  Rust (cargo)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "== fmt =="
cargo fmt --check
echo "== clippy =="
cargo clippy --all-targets --all-features -- -D warnings
echo "== test =="
cargo test --all-features
echo "== audit =="
cargo audit
echo "ALL GREEN"
```

### T15.4  Node/TypeScript (pnpm/npm)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "== type-check =="
pnpm exec tsc --noEmit
echo "== lint =="
pnpm exec eslint . --max-warnings 0
echo "== format =="
pnpm exec prettier --check .
echo "== test =="
pnpm test
echo "== audit =="
pnpm audit --audit-level=high
echo "ALL GREEN"
```

### T15.5  Hook git pre-push (opcional, recomendado)

Adicionar `.git/hooks/pre-push`:

```bash
#!/usr/bin/env bash
exec scripts/preci.sh
```

`chmod +x .git/hooks/pre-push`. Falha local bloqueia push, evitando viajar até o CI.

### Limitação

Container-level só é 100 % idêntico se a imagem do CI for pública e fixada por digest. Imagens latest podem divergir entre runs. Para reprodutibilidade total, fixar digest no CI (`image: catthehacker/ubuntu:act-22.04@sha256:...`) e usar o mesmo digest local.

---

## A2  -  Auditoria de Arquitetura e Camadas

**Objetivo:** validar que nenhuma camada viola as regras de dependência da arquitetura.

**Critério de aprovação:** zero violações críticas (API em widget, SQL em domínio).

---

## A3  -  UI/UX e Acessibilidade

**Objetivo:** verificar qualidade visual, contraste, navegação por teclado e conformidade com boas práticas.

---

## A10  -  Relatório Final de Auditoria

**Objetivo:** consolidar todos os resultados em um único documento com score, problemas e patches.

**Entregável obrigatório:** documento com score global (0-100), sumário de problemas e patches unificados.
