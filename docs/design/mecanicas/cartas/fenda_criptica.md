<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# `fenda_criptica`

**Tipo Diátaxis:** Explanation. **Audiência:** design/engenharia deste projeto. **Last-reviewed:** 23/12/2026. **Owner:** `technical-writer`, extração do projeto anterior (GW-01).

Dado completo em [`resources/cards/fenda_criptica.gw.card`](../../../../resources/cards/fenda_criptica.gw.card).

## Ficha rápida

Família **Criptográfico** · tipo-base **Fenda** · comum · mana 2 · poder 5 · alvo único.

## Como funciona

Dano contra um único alvo, com aplicação de `Expose` (magnitude 30, 2 turnos, `Refresh`): um debuff que, em `combat.md` §9 deste projeto, aumenta o dano de carta que o alvo recebe (multiplicador que outras cartas exploram). É uma das trinta comuns de `cartas-comuns-statlines.md`, na vaga de Golpe+status do Criptográfico, a mesma da Rimin-Brecha, com força 5 (decisão do líder de 23/12/2026).

## Por que é assim

O comentário-fonte descreve só a classificação: "Criptográfico - Fenda: dano + Expose (abre o alvo a mais dano)". O nome do tipo-base, **Fenda**, é literal: a carta abre uma brecha (o `Expose`) que outras cartas/aliados exploram depois, a mesma lógica de sinergia que as trinta comuns (`cartas-comuns-statlines.md`) generalizam como `SynergyStatus`.

## Pontas soltas

- **Nome de exibição não documentado**, mesma situação de `eco_sonico`: a chave `CARD_FENDA_CRIPTICA_NAME` não tem entrada em `resources/translations/pt_br.md` hoje.
- Expose magnitude 30/2 turnos: `origem não documentada`. Mana 2 e força 5 são os da curva das trinta comuns (decisão do líder de 23/12/2026).
