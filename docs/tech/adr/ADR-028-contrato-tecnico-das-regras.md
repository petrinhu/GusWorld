# ADR-028: Contrato técnico das regras de jogo (estado, eventos, catálogo, save e falhas)

| | |
|---|---|
| **Status** | Proposed (a ratificar pelo líder; decisões técnicas do CTO de 07/12/2026, em `docs/decisoes-do-lider.md`, linhas 79 a 86 e 89 a 90) |
| **Data** | 2026-12-22 |
| **Decisor** | Software-architect (redação), a partir das decisões técnicas do CTO (Caetano) de 07/12/2026; ratificação do líder pendente |
| **Reversibilidade** | One-way door nos pontos de estado por valor, formato de id, enum e save, e saída das regras por eventos. Two-way door nas ferramentas de depuração e no orçamento de desempenho, que trocam sem mudar o contrato. |

## Contexto

O item `D78` do `TODO.md` pede o contrato técnico que as regras de jogo seguem antes de as
fatias de código começarem. Hoje essas regras aparecem espalhadas: o `docs/design/mecanicas/combat.md`
fala em "publicar no barramento" (§16), o `ADR-017` descreve o relógio, e o `ADR-027` fixa só os
tipos básicos do `core/`. Sem um contrato único, cada fatia decide sozinha como a regra devolve
estado, como o save é escrito e como uma falha se comporta, e as decisões divergem entre fatias.

As leis que pesam sobre a decisão:

- **GW-17:** toda regra é transição determinística que recebe estado e comando e devolve estado
  novo e eventos; o estado do gerador de sorteio mora dentro do próprio estado; o replay é a
  semente mais a lista de comandos; existe um teste permanente de replay.
- **GW-18 e GW-25:** o save, o mapa e o catálogo chegam ao jogador em envelope binário selado, com
  serialização versionada e escrita atômica.
- **GW-13:** a saída das regras para a tela contradiz o §16 de `combat.md`; a contradição fica
  registrada aqui e precisa da ratificação do líder antes de a fatia de combate se apoiar nela.

O contrato vira critério de aceite de `D3`, `D5`, `D11`, `E2`, `E6`, `D13` e `D14` no `TODO.md`.

## Decisão

Os treze pontos abaixo são as decisões técnicas do CTO de 07/12/2026, reunidas num lugar só.
Nenhum muda a regra de jogo; todos fixam como o código a implementa.

1. **Saída das regras para a tela por eventos devolvidos como valor.** O domínio devolve os
   eventos tipados como valor de retorno e não publica em barramento. Os barramentos tipados moram
   em `app/`. Existem só o `CombatBus` e o `PlayerBus`; um barramento de mundo só nasce com
   consumidor real. `present/` lê o estado por referência const e escuta os eventos para animar e
   tocar som. Comando é tipo fechado por domínio e é gravável no replay.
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
5. **O que o save guarda.** Persiste só o que não se recalcula do catálogo, mais o estado
   persistido: dificuldade, slot, carimbo, versão, posição, coleção, flags de progresso e de mundo,
   contadores, estado dos geradores persistidos, economia e dívida, e ids de conquista. São
   transitórios o estado inteiro do combate, a prévia de intenção, os caches e tudo de `present/`.
   Teste de fronteira: salvar, carregar e salvar de novo dá os mesmos bytes.
6. **Três classes de falha.** (a) Comando inválido do jogador é situação de jogo: o estado fica
   inalterado e um evento de recusa tipado entra no replay. (b) Dado externo inválido volta como
   resultado com erro e nunca derruba o jogo. (c) Invariante interna violada falha na hora, com
   diagnóstico, em todas as builds; a função de checagem nasce no `core/` na fatia do primeiro
   consumidor. Não há exceção na regra de jogo.
7. **Evolução de enum, id e save.** Todo enum que vai ao save ou ao catálogo tem valor numérico
   explícito e checagem estática da contagem. O migrador é função pura de uma versão para a
   seguinte, um por salto, com fixture binária de cada versão publicada. Id de carta, bateria e item
   nunca se remove nem se reaproveita depois do primeiro save de jogador; conteúdo aposentado fica
   no catálogo como não obtível.
8. **Comparação de estados.** Não há formato de dump próprio. Dois estados são iguais quando os
   bytes da serialização do save são iguais. Texto legível só existe na ferramenta de inspeção, fora
   do executável do jogador.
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
   e o replay enxerga exatamente o que a tela recebeu. Contras: muda o §16 de `combat.md`, que
   descreve publicação no barramento de `core/events/`.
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
- A migração do §16 de `combat.md` e do texto de `core/events/` precisa de retrabalho nas fatias
  que já planejaram publicação em barramento.
- Id nunca reaproveitado acumula conteúdo aposentado no catálogo.

**Riscos / pontos de atenção:**

- O §16 de `combat.md` contradiz o ponto 1 (`docs/design/mecanicas/combat.md`, §16, "Integração
  com event bus"). Até a ratificação, nenhuma fatia pode seguir o §16 e o ponto 1 ao mesmo tempo.
- A versão de regras com que a fase 2 de proteção da GW-25 re-executa o histórico continua aberta; ela muda o desenho
  do migrador do ponto 7.
- O aceite dos pontos depende de medição em cena jogável (ponto 9), então o limite de desempenho
  fica sem número até lá.

## Pendências do líder

1. Ratificar os treze pontos da Decisão, como decisões técnicas do CTO (GW-13).
2. Decidir a mudança no §16 de `combat.md`, que o ponto 1 contradiz.
3. Decidir a versão de regras com que a fase 2 de proteção da GW-25 re-executa o histórico (ponto 7).

## Reversibilidade

One-way door nos pontos 1, 3, 4, 5, 7 e 8, porque o formato do save e do catálogo e a forma de
devolver estado viram contrato de todas as camadas de cima. Two-way door nos pontos 2, 9 e 10: a
ferramenta de simulação, o orçamento e a ferramenta de depuração trocam sem mudar o contrato.

## Cross-refs

- `ADR-017` (relógio de ação, emendado pelo alinhamento de 22/12/2026 com `combat.md` §3 e §4).
- `ADR-025` (harness de teste próprio, base da lista fixa de sementes).
- `ADR-026` (guard de TDD em contêiner).
- `ADR-027` (tipos básicos do `core/`: `strong_id`, `error`, `result`).
- `docs/design/mecanicas/combat.md`, §16 (contradição registrada no ponto 1).
- `docs/decisoes-do-lider.md`, linhas 79 a 86 e 89 a 90.
- `TODO.md`, item `D78`.
