<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# docs/tech/adr

Os ADRs do `gusworld_legacy`, trazidos verbatim. O código que eles descrevem não existe mais
(GW-01: código nasce do zero). O que cada bullet registra é **o que sobrevive** — decisão, padrão ou
lição — e não a stack morta em que cada um foi escrito.

- `ADR-001` — pausa do deep-lore como gating de engenharia. O princípio "lore não bloqueia código, puxe sob demanda" foi trazido
  para outro lugar em 01/09/2026, por decisão do líder: é a `GW-36` de `../../../GODS_LAWS.md`.
- `ADR-004` — contrato do `EnvironmentModifier` (ambientes de combate: terreno×clima×período,
  `multAmbiente`). A implementação antiga morreu; o conteúdo de fórmula já vive, atualizado, em
  `docs/design/mecanicas/combat.md` — redundante, não contraditório. Ver achado em `../_INDEX.md`.
- `ADR-005` — GPLv3 + CC-BY-SA + livros reservados. Morto por inteiro; o próprio documento já se
  marca **SUPERADO** (pela rotação de licença de código que, por sua vez, foi superada pela GW-08).
- `ADR-006` — editado em `G21` (28/08/2026): saiu a primitiva HMAC-SHA256 escrita em casa (a
  cripto vem do GlintFx, LEI ZERO/GW-25); ficaram o formato de serialização binário do `domain/`, o
  carimbo de data/hora por save e a semente de RNG por data/hora/milissegundo, mais a nota de que
  migrators forward-only operam sobre structs versionadas.
- `ADR-007` — editado em `G21` (28/08/2026): saiu o desenho inteiro em torno do arquivo de
  controles em JSON legível (formato texto proibido pela GW-18); ficaram as três camadas
  anti-tamper do save que não dependiam do JSON (detectar sem crashar, slot-id selado dentro do
  payload, chave do selo derivada por KDF em vez de embutida crua).
- `ADR-016` — motor `techMagic` de efeito data-driven (lista de instruções, não VM/bytecode). Morto
  como código; o princípio (dado antes de máquina virtual) é o mesmo que a GW-04/GW-17 de hoje
  consagram. Já tem edição de terminologia aplicada por outra passada (troca pontual de
  rótulo por "subtexto") — não é achado, já está tratado.
- `ADR-017`: combate unificado por Action-Clock (pedido do Gus Dragon + velocidade por carta).
  Decisão viva de feel de combate, emendada em 22/12/2026 (até três ações por vez, espera somada),
  com os pontos técnicos da emenda a ratificar junto do `ADR-028`. As seções de migração e de plano
  falam do motor do projeto anterior (GW-01).
- `ADR-019` — arquitetura de conteúdo atômica/data-driven (canonização de um padrão já emergente).
  Precursor direto da GW-04 ("proibido monolito; cada elemento do jogo é átomo com POCO próprio").
  Sem contradição; decisão viva, já refletida em lei.
- `ADR-020` — peças de dado componíveis em módulos estreitos + regra do mundo data-driven.
  Precursor direto da GW-04/GW-17. Sem contradição; decisão viva, já refletida em lei.

**Não presentes** — números aposentados, não reutilizar: `ADR-002`, `ADR-003`, `ADR-008`, `ADR-009`,
`ADR-010`, `ADR-011`, `ADR-012`, `ADR-013`, `ADR-014`, `ADR-015`, `ADR-018` e `ADR-021`.

## ADRs de fundação do GusWorld (código do zero, 25/08/2026)

Os quatro abaixo são decisões novas do líder, tomadas antes da primeira fatia de código, cada
uma com razão de mudar própria (GW-33): sistema de build, consumo de dependência, estratégia de
CI e harness de teste são preocupações distintas, ainda que as quatro nasçam da mesma ordem de
serviço.

- [`ADR-022`](ADR-022-cmake-versao-minima-fixada.md) — CMake como sistema de build, com
  `cmake_minimum_required(VERSION 4.1)` medido (não suposto) contra as cinco plataformas
  obrigatórias (GW-09, GW-20); o piso vem do que o GlintFx exige de quem o consome, e as quatro
  entradas Linux o atendem pelo próprio gerenciador de pacote, com o Windows pagando um passo
  de instalação. Ninja como gerador, ferramenta única de montagem das cinco plataformas, com uma
  exceção provisória decidida pelo líder em 24/12/2026: o Windows monta com o gerador do Visual
  Studio, o mesmo do job Windows do GlintFx, até a missão de abertura passar, e depois volta ao
  Ninja. Sem piso de versão fixado para o Ninja.
- [`ADR-023`](ADR-023-glintfx-submodulo-git-pinado.md) — o GlintFx entra no build como submódulo
  git, pinado num commit específico, em **`framework/GlintFx`** (nome escolhido pelo líder: nem
  `external/`, nem `vendor/` — `vendor` sugeriria fornecedor de terceiro, e o GlintFx é projeto
  irmão dele; `framework` diz o que a pasta é e mantém legível a fronteira da LEI ZERO); atualizar
  o ponteiro é ato deliberado, nunca automático. O GlintFx vai **dentro do executável do jogo**,
  como biblioteca estática (decisão do líder de 23/12/2026): o selo e a cifra do save moram nele,
  e um arquivo à parte seria o ponto mais fácil de trocar; o jogo sai como um arquivo só.
- [`ADR-024`](ADR-024-ci-cinco-plataformas-cachyos-container.md) — CachyOS entra na matriz de CI
  como container da imagem oficial `cachyos/cachyos:latest` (confirmada por precedente já em
  produção no próprio GlintFx), nunca como Arch reconfigurado. Linux compila com GCC **e** Clang,
  os dois, em cada uma das quatro plataformas, ambos bloqueantes (GW-20); Windows compila com MSVC.
  Matriz de **NOVE** entradas, confirmado pelo líder (a leitura literal e uniforme, corrigindo um
  "sete" que era erro aritmético do relay, não do trabalho já feito) — razão dele: cobertura
  desigual esconde bug.
- [`ADR-025`](ADR-025-harness-teste-proprio-minimo.md) — harness de teste próprio e mínimo
  (asserção, registro, `main`), e a correção registrada de que a LEI ZERO não fala sobre
  ferramenta de build nem de teste; a cultura de dependência zero vem da GW-07 do `GODS_LAWS.md`
  do GlintFx, não de uma lei do GusWorld.

## ADR de processo (20/11/2026)

- [`ADR-026`](ADR-026-tdd-guard-em-conteiner.md): guard de TDD roda a suíte em contêiner, sem volume de host, e falha de infraestrutura avisa o agente. Corrige o falso vermelho medido no guard, que liberava produção. Status Proposed; pela decisão do líder de 23/12/2026, o guard passa a rodar os testes das regras direto na máquina, pela fila de trabalho pesado, e a caixa fica para teste com janela, troca ainda não feita.
- [`ADR-027`](ADR-027-core-tipos-basicos.md): tipos básicos do `core/` (identificador tipado, erro e resultado). Status Proposed, com as decisões técnicas do CTO a ratificar pelo líder, e código já apoiado nelas.
- [`ADR-028`](ADR-028-contrato-tecnico-das-regras.md): contrato técnico das regras (saída por eventos como valor, estado por valor, dono único do catálogo, o que o save guarda, três classes de falha, evolução de enum, id e save, comparação por bytes, depuração fora do release). Status Accepted, ratificado pelo líder em 23/12/2026; emendado em 01/01/2027 (Hardcore: bloco da luta, ponto 5; ponto 8), a ratificar pelo líder; aceite de `D3`, `D5`, `D11`, `E2`, `E6`, `D13` e `D14`.
- [`ADR-029`](ADR-029-save-do-perfil-em-secoes-seladas.md): save do perfil em seções seladas em separado dentro do `[hash16].gw.sv` (cabeçalho, índice selado e uma seção por espaço de save, alinhada a 4 KiB, com perfil, slot, tipo e geração dentro do selo; falha por seção; chave de máquina só na seção Hardcore; apagamento do Hardcore sem apagar o perfil). Status Proposed, decisão técnica do CTO de 23/12/2026, com os pontos da revisão de segurança do mesmo dia, a ratificar pelo líder; emendado em 01/01/2027 (registro do dia no índice selado e bloco da luta no Hardcore), a ratificar pelo líder; diz de novo por seção a T1.2 do `ADR-007`, sem revogá-la nem mudar o texto dela. Os pendentes do líder estão listados no próprio ADR.
