<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Black-Mirror (`dee`)

**Tipo Diátaxis:** Explanation. **Audiência:** design/engenharia deste projeto. **Last-reviewed:** 30/12/2026. **Owner:** `technical-writer`, extração do projeto anterior (GW-01).

Dado completo em [`resources/cards/dee.gw.card`](../../../../resources/cards/dee.gw.card).

## Ficha rápida

Família **Universal** · categoria **Híbrida** · especial · face ativa **Cifra Arcana** (custo alto, número a balancear) · face passiva **Espelho Negro**, com dois gastos de mana/bateria (standby + disparo, números pendentes; decisão do líder, 03/09/2026, ver `cartas-hardware-pirataria-energia.md` §5).

## Como funciona

Decisão do líder de 29/08/2026, confirmada em 26/12/2026, 14:06 e 14:20 (`docs/design/roster-analogos/_EFEITOS-ESCOLHIDOS.md`, linha 15; `docs/design/roster-analogos/15-john-dee.md`): a carta tem passiva e ativa, e o Scrying sai da carta.

1. **Cifra Arcana (ativa, decidida, NÃO implementada):** decifra temporariamente um Conjuro ou carta ainda selada, bloqueada por nível ou gate, do próprio Codex, e libera o uso uma única vez fora de sequência, a troco de custo alto. O custo e o número de usos ficam para o balanceamento.
2. **Espelho Negro (passiva de exploração, decidida, NÃO implementada):** na varredura dos óculos táticos, revela só portas, objetos e passagens ocultas dentro do raio de exploração (decisão do líder de 26/12/2026, 14:20). Depende do sistema de ocultos, que ainda não existe em nenhum projeto.

A carta não muda o que o exame de um inimigo mostra (decisão do líder de 30/12/2026, verbatim: "Sai (Recomendado)").

**Divergência de código, não tratada aqui:** a implementação atual ainda aplica o buff `Scrying` (3 turnos), revela a intenção dos inimigos e melhora o Scan com a carta equipada (`docs/design/mecanicas/cartas-technomagik.md` §2.3, ENTREGUE). A decisão de 26/12/2026 põe a Cifra Arcana no lugar do `Scrying`, e a de 30/12/2026 tira o Scan aprimorado; o dado (`resources/cards/dee.gw.card`) fica para a rodada de dados (`TODO.md`, item `D146`), e o motor, para o desenvolvimento.

## Por que é assim

A Cifra Arcana faz de Dee o personagem da decifração: uma grade, uma chave, um padrão sistemático revela o oculto, não sorte nem força (`docs/design/roster-analogos/15-john-dee.md`, ângulo de ensino). A frase de aula, aprovada pelo líder em 26/12/2026, 14:20, é esta: "John Dee não adivinhava: decifrava. Uma grade, uma chave, e o que estava oculto aparece a quem segue o padrão." (`docs/design/roster-analogos/_EFEITOS-ESCOLHIDOS.md`, frases pedagógicas).

## Pontas soltas

- O Espelho Negro está sem sistema para se apoiar: não é corte de escopo, é dependência de um sistema (ocultos no overworld) que ainda não existe em lugar nenhum.
- O custo da Cifra Arcana (número e unidade) não está fixado pelo registro de 29/08; fica para o balanceamento, e o risco de furar a progressão está registrado em `docs/design/roster-analogos/15-john-dee.md`.
- A chave `CARD_EXEC_DEE_NAME` resolve para **"Black-Mirror"**.
