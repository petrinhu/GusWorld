<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Force-Law (`newton`)

**Tipo Diátaxis:** Explanation. **Audiência:** design/engenharia deste projeto. **Last-reviewed:** 30/12/2026. **Owner:** `technical-writer`, extração do projeto anterior (GW-01).

Dado completo em [`resources/cards/newton.gw.card`](../../../../resources/cards/newton.gw.card).

## Ficha rápida

Família **Universal** · categoria **Híbrida** · especial · mana 5 (decisão do líder de 23/12/2026) · alvo **Grupo** · 1×/batalha (face ativa) · face passiva com dois gastos de mana/bateria (standby + disparo, números pendentes; decisão do líder, 03/09/2026, ver `cartas-hardware-pirataria-energia.md` §5).

## Como funciona

A carta tem **duas leis reais do Newton**, cada uma virando uma face mecânica distinta, roteada pelo lado do alvo:

- **Contra um inimigo** ("Poço Gravitacional"): aumenta a gravidade e deixa lentos (`Slow`, 3 turnos, a testar) **todos** os inimigos vivos do grupo adversário. O Poço não prende ninguém e não causa dano: a carta não carrega força própria (`power = 0`), e a força da carta multiplica o ataque do conjurador (`combat.md` §11). Decisão do líder de 30/12/2026. O `Slow` tira 3 de velocidade (a testar; decisão do líder de 30/12/2026) e alonga a espera do inimigo até a próxima vez: um inimigo comum vai da SPD 8 à 5, e a espera dele fica 1,6 vez maior. A SPD tem piso 1, a confirmar com o CTO (`combat.md` §4 e §9).
- **A favor de um aliado** ("Ação e Reação", modo-benefício): não ataca ninguém, concede `Reflect` (30%, 3 turnos) ao aliado alvo.
- **Passiva própria, sempre ligada** (`OnDamageReceived → Reflect`): o dono da carta reflete uma fração do dano que recebe, independente das duas faces acima. Se o dono também estiver com o status `Reflect` da segunda face (por exemplo, um auto-cast), **as duas fontes somam** — não há dedup, cada uma dispara no seu próprio ponto do motor.

Mirar o lado errado em qualquer uma das duas primeiras faces faz a carta **dissipar** (não lança, não erra, simplesmente não acontece — com registro do porquê).

## Por que é assim

Este é o exemplo mais completo, no catálogo, do princípio "toda carta com duas faces roteia por filtro de lado, e dissipa no lado errado sem exceção e sem crash" — o comentário-fonte é explícito: "Duas faces, roteadas por `side_filter` (ambas dissipam-no-lado-errado, sem erro e sem exceção)". A forma AoE da face ofensiva vem de decisão do líder em 2026-07-15 (`_EFEITOS-ESCOLHIDOS.md`, AMB-04, N-1 a N-4) — mais fiel à física real (um poço gravitacional não escolhe 1 vítima).

**Achado colateral que veio junto, e vale registrar porque não é exclusivo desta carta:** ao implementar o Newton, a auditoria descobriu que `resolve_use_card` somava o ataque do conjurador ao dano-base **mesmo quando o alvo era do próprio time** — um bug pré-existente que já quebrava silenciosamente os modos-benefício de outras cartas (Zweistein, Faraday). A correção virou regra geral do motor ("fogo amigo desligado": nenhuma carta causa dano-base num alvo do próprio time), não um remendo local do Newton.

## Pontas soltas

- O arquivo de dado `newton.gw.card` ainda traz o inimigo preso por 1 turno e o custo 6. Ele muda junto com o código.
- A fração exata do Reflect (30%) e a duração (3 turnos) estão marcadas `//PLAYTEST` — não é número fechado pelo líder, é o valor que o código usava.
- A chave `CARD_EXEC_NEWTON_NAME` resolve para **"Force-Law"**.
- Detalhe completo da decisão N-1..N-4 e do achado do fogo amigo: `docs/design/roster-analogos/_EFEITOS-ESCOLHIDOS.md`, AMB-04 (não duplicado aqui).
