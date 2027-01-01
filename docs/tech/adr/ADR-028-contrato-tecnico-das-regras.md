# ADR-028: Contrato técnico das regras de jogo (estado, eventos, catálogo, save e falhas)

| | |
|---|---|
| **Status** | Accepted (ratificado pelo líder em 23/12/2026, ponto a ponto, `docs/decisoes-do-lider.md`, entradas de 23/12/2026 das 11:00 às 11:04 e das 11:29; o ponto 5 na opção que guarda também dados de apoio no save; quais dados de apoio, e a comparação da luta pela lista de acontecimentos, nas entradas da revisão técnica de 23/12/2026 das 12:23 e das 12:28). Decisões técnicas do CTO de 07/12/2026 em `docs/decisoes-do-lider.md`, linhas 79 a 86 e 89 a 90 |
| **Data** | 2026-12-22 (ratificação: 2026-12-23); emendado em 2027-01-01 (seção "Emenda de 01/01/2027", a ratificar pelo líder) |
| **Decisor** | Software-architect (redação), a partir das decisões técnicas do CTO (Caetano) de 07/12/2026; ratificado pelo líder em 23/12/2026 |
| **Reversibilidade** | One-way door nos pontos de estado por valor, formato de id, enum e save, e saída das regras por eventos. Two-way door nas ferramentas de depuração e no orçamento de desempenho, que trocam sem mudar o contrato. |

## Contexto

O item `D78` do `TODO.md` pede o contrato técnico que as regras de jogo seguem antes de as
fatias de código começarem. O `ADR-017` descreve o relógio, e o `ADR-027` fixa só os tipos básicos
do `core/`; nenhum dos dois diz como a regra devolve estado, como o save é escrito e como uma falha
se comporta. Sem um contrato único, cada fatia decidiria isso sozinha, e as decisões divergiriam
entre fatias.

As leis que pesam sobre a decisão:

- **GW-17:** toda regra é transição determinística que recebe estado e comando e devolve estado
  novo e eventos; o estado do gerador de sorteio mora dentro do próprio estado; o replay é a
  semente mais a lista de comandos; existe um teste permanente de replay.
- **GW-18 e GW-25:** o save, o mapa e o catálogo chegam ao jogador em envelope binário selado, com
  serialização versionada e escrita atômica.

O contrato vira critério de aceite de `D3`, `D5`, `D11`, `E2`, `E6`, `D13` e `D14` no `TODO.md`, e das
fatias da missão de abertura, `MA1` a `MA6`.

## Decisão

Os dez pontos abaixo são as decisões técnicas do CTO de 07/12/2026, reunidas num lugar só, e o
líder ratificou os dez em 23/12/2026, um a um; no ponto 5 ele escolheu guardar também dados de
apoio no save. Nenhum muda a regra de jogo; todos fixam como o código a implementa.

1. **Saída das regras para a tela por eventos devolvidos como valor.** O domínio devolve os
   eventos tipados como valor de retorno e não publica em barramento. Os barramentos tipados moram
   em `app/`. Existem só o `CombatBus` e o `PlayerBus`; um barramento de mundo só nasce com
   consumidor real. `present/` lê o estado por referência const e escuta os eventos para animar e
   tocar som. Comando é tipo fechado por domínio e é gravável no replay. A lista dos eventos do
   combate fica em `docs/design/mecanicas/combat.md` §16, com o fechamento de rodada e o tiro da
   torre.
2. **Testes de invariante e simulação.** Sem biblioteca de teste de propriedade. Uma invariante que
   vale para qualquer semente vira laço sobre uma lista fixa de sementes no harness atual
   (`ADR-025`), para que a falha se reproduza. Teste sem janela roda só `domain/` e `app/`, sem
   janela falsa nem dublê. A simulação em lote é ferramenta de balanceamento sob demanda, pela fila
   de trabalho pesado, e fica fora do CI.
3. **Estado novo por valor.** A transição recebe o estado por valor, altera a própria cópia e
   devolve sempre o estado novo mais os eventos. A recusa de um comando é um evento desse retorno.
   Não há cópia na escrita nem log reversível: o replay sai da semente mais os comandos.
4. **Dono único do catálogo.** `app/` carrega o catálogo uma vez por processo e é a única dona; o
   catálogo fica imutável depois de carregado. O domínio o recebe por referência const, como
   parâmetro explícito, sem global. A instância guarda id forte, nunca ponteiro. Não há cópia do
   catálogo por combate nem por save.
5. **O que o save guarda.** Persiste o que não se recalcula do catálogo, mais o estado
   persistido: dificuldade, slot, carimbo, versão, posição, coleção, flags de progresso e de mundo,
   contadores, estado dos geradores persistidos, economia e dívida, e ids de conquista. Persiste
   também dados de apoio, para carregar mais rápido (decisões do líder de 23/12/2026): o resumo que
   a tela de escolher save mostra (lugar, tempo de jogo, nível, retrato), refeito a cada gravação e
   nunca lido pelas regras, e valores calculados das regras, jogados fora e recalculados sempre que
   a versão do jogo muda. A luta em andamento não entra, e são transitórios o estado inteiro
   do combate, a prévia de intenção e tudo de `present/`. Teste de fronteira: salvar, carregar e
   salvar de novo dá os mesmos bytes. Emendado em 01/01/2027 (ver "Emenda de 01/01/2027" antes de "Cross-refs").
6. **Três classes de falha.** (a) Comando inválido do jogador é situação de jogo: o estado fica
   inalterado e um evento de recusa tipado entra no replay. (b) Dado externo inválido volta como
   resultado com erro e nunca derruba o jogo. (c) Invariante interna violada falha na hora, com
   diagnóstico, em todas as builds; a função de checagem nasce no `core/` na fatia do primeiro
   consumidor. Não há exceção na regra de jogo.
7. **Evolução de enum, id e save.** Todo enum que vai ao save ou ao catálogo tem valor numérico
   explícito e checagem estática da contagem. O migrador é função pura de uma versão para a
   seguinte, um por salto, com fixture binária de cada versão publicada. Id de carta, bateria e item
   nunca se remove nem se reaproveita depois do primeiro save de jogador; conteúdo aposentado fica
   no catálogo como não obtível. Na fase 2 da proteção da GW-25, o save convertido ganha um ponto
   de conferência novo, e a re-execução do histórico refaz só o trecho depois desse ponto, com as
   regras atuais (decisão do líder de 23/12/2026).
8. **Comparação de estados.** Não há formato de dump próprio. Dois estados são iguais quando os
   bytes da serialização do save são iguais. Texto legível só existe na ferramenta de inspeção, fora
   do executável do jogador. A luta, que nunca entra no save, se compara pela lista completa de
   acontecimentos (quem agiu, em que ordem, quanto de dano, que estado entrou) contra a lista
   esperada, guardada no próprio teste, igual nas nove combinações de sistema e compilador do CI;
   esse teste de repetição nasce com a primeira regra que sorteia (decisão do líder de 23/12/2026). Emendado em 01/01/2027, ponto 8 (ver a emenda).
9. **Orçamento de desempenho só com medição.** Nenhum número de quadros, entidades ou partículas
   antes de existir cena jogável para medir, com instrumento desde a primeira cena. Número medido
   entra na tabela de parâmetros, em Fibonacci; limite que restrinja conteúdo sobe ao líder. Valem
   desde já: um atlas por cena, IA só no turno do ator e detecção por passo de célula. Pedido de
   desempenho ao GlintFx só quando uma medição esbarrar.
10. **Ferramentas de depuração fora do release.** O dump de estado é a serialização binária lida
    pela ferramenta de inspeção. A trapaça de desenvolvimento é uma lista de comandos aplicada pela
    transição normal, num alvo de build separado que o release não liga. Console e sobreposições só
    nascem com `present/`. Não há portão novo, e nada disso embarca.

## Opções consideradas

Os pontos 1 a 10 vieram com as opções já pesadas pelo CTO, em `docs/decisoes-do-lider.md`. Este ADR
registra a escolha, sem reabrir a análise. Dois exemplos:

1. **Saída para a tela por eventos devolvidos como valor (escolhida).** Prós: o domínio segue puro
   e o replay enxerga exatamente o que a tela recebeu. Contras: o texto que planejou publicação num
   barramento de `core/events/` precisa de retrabalho (Consequências).
2. **Barramento genérico único (descartada).** Prós: um só ponto de publicação. Contras: a GW-17
   proíbe barramento genérico, e ele deixaria o domínio dependente de um canal de framework.

## Consequências

**Positivas:**

- As fatias de código leem uma regra única para estado, eventos, catálogo, save e falha.
- O replay byte a byte e o teste de salvar, carregar e salvar de novo viram critérios
  automatizados, não convenções.
- O domínio fica sem dependência de framework nem de barramento genérico.

**Negativas / aceitas como custo:**

- O estado por valor copia o estado a cada transição; o custo só é aceito com a regra
  "sem cópia na escrita" tratada no contrato, e o desempenho é medido só quando houver cena (ponto 9).
- O texto que planejou publicação num barramento de `core/events/`
  (`docs/design/mecanicas/battle-screen.md`, plano da BattleScreen) precisa de retrabalho nas fatias
  que o seguirem.
- Id nunca reaproveitado acumula conteúdo aposentado no catálogo.
- Com os dados de apoio do ponto 5, o save fica maior, e o teste de fronteira fica mais frágil,
  porque os dados de apoio também têm de sair iguais.

**Riscos / pontos de atenção:**

- O aceite dos pontos depende de medição em cena jogável (ponto 9), então o limite de desempenho
  fica sem número até lá.

## Reversibilidade

One-way door nos pontos 1, 3, 4, 5, 7 e 8, porque o formato do save e do catálogo e a forma de
devolver estado viram contrato de todas as camadas de cima. Two-way door nos pontos 2, 9 e 10: a
ferramenta de simulação, o orçamento e a ferramenta de depuração trocam sem mudar o contrato.

## Emenda de 01/01/2027 (CTO, a ratificar pelo líder)

Esta emenda trata a luta no Hardcore, que é gravada a cada turno (decisão do líder de 01/01/2027, 16:41, verbatim: "Volta para a mesma luta (Recomendado)"). A forma técnica é do CTO e fica a ratificar. O texto original dos pontos 5 e 8 fica acima, sem apagar; o que segue o substitui onde diz o mesmo.

- **Ponto 5, exceção do Hardcore.** A luta em andamento não entra no save, e são transitórios o estado inteiro do combate, a prévia de intenção e tudo de `present/`. Exceção única, o Hardcore: a seção dele guarda um bloco da luta com o estado de quando ela começou, a semente, a versão das regras e a lista dos comandos já dados, e a carga refaz a luta por essa lista. O estado do combate em si não é escrito nem ali. Cada comando vai ao disco antes de o resultado aparecer na tela. Se a versão das regras mudou desde a gravação, a luta reabre do começo dela, com a mesma semente e os mesmos inimigos.
- **Ponto 8.** Onde se lê "A luta, que nunca entra no save, se compara", leia-se "A luta, cujo estado não entra no save, se compara". O resto do ponto vale.

## Cross-refs

- `ADR-017` (relógio de ação, emendado pelo alinhamento de 22/12/2026 com `combat.md` §3 e §4).
- `ADR-025` (harness de teste próprio, base da lista fixa de sementes).
- `ADR-026` (guard de TDD em contêiner).
- `ADR-027` (tipos básicos do `core/`: `strong_id`, `error`, `result`).
- `docs/design/mecanicas/combat.md`, §16 (saída das regras pelo ponto 1).
- `docs/decisoes-do-lider.md`, linhas 79 a 86 e 89 a 90, e as entradas de 23/12/2026 das 11:00 às
  11:04 e das 11:29 (ratificação).
- `TODO.md`, item `D78`.

**Última revisão:** 01/01/2027: emenda do Hardcore (bloco da luta no ponto 5, ponto 8), a ratificar pelo líder. **Revisão anterior:** 23/12/2026: os dados de apoio do ponto 5 e a comparação da luta do ponto 8, pelas decisões do líder na revisão técnica do CTO (pontos 12 e 5).
