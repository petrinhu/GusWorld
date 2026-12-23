<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Pulso Elétrico (`pulso_eletrico`)

**Tipo Diátaxis:** Explanation. **Audiência:** design/engenharia deste projeto, ao retomar a carta comum de Elétrico. **Last-reviewed:** 23/12/2026. **Owner:** `technical-writer`, extração do projeto anterior (GW-01).

Dado completo em [`resources/cards/pulso_eletrico.gw.card`](../../../../resources/cards/pulso_eletrico.gw.card).

## Ficha rápida

Família **Elétrico** · tipo-base **Pulso** · comum · mana 2 · poder 5 · alvo único.

## Como funciona

Dano direto contra um único alvo, com uma aplicação curta de `Stun` (magnitude 2, 1 turno). É uma das trinta comuns de `cartas-comuns-statlines.md`, na vaga de Golpe+status do Elétrico, a mesma da Tavusa-Choque, com força 5 (decisão do líder de 23/12/2026).

## Por que é assim

O código-fonte do projeto anterior não trazia comentário de design para os números desta carta, só a classificação estrutural ("dano direto + Stun (controle curto)", com referência às seções 6 e 9 de `combat.md`, que neste projeto correspondem a "Famílias de carta e roda de fraqueza" e "Status framework"). O padrão geral, Elétrico combinando dano com uma trava curta de Stun, é a intenção editorial que este projeto registra sobre o Elétrico nas trinta comuns de `cartas-comuns-statlines.md`.

**Ajuste de custo, decisão do líder em 02/09/2026:** o mana subiu de 1 para 2. **Força, decisão do líder de 23/12/2026:** 5, a da curva das trinta comuns (custo 2, força 5).

## Pontas soltas

- **Nenhum número original desta carta tem justificativa escrita no legado.** Stun magnitude 2/1 turno: marcados `origem não documentada` no `.gw.card` irmão. O mana 2 e a força 5 são decisões do líder, não herança do legado.
- A chave de tradução `CARD_PULSO_ELETRICO_NAME` existe em `resources/translations/pt_br.md` deste projeto e resolve para **"Pulso Elétrico"**.
