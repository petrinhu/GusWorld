<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# `impacto_cinetico`

**Tipo Diátaxis:** Explanation. **Audiência:** design/engenharia deste projeto. **Last-reviewed:** 23/12/2026. **Owner:** `technical-writer`, extração do projeto anterior (GW-01).

Dado completo em [`resources/cards/impacto_cinetico.gw.card`](../../../../resources/cards/impacto_cinetico.gw.card).

## Ficha rápida

Família **Cinético** · tipo-base **Pulso** · comum · mana 2 · poder 5 · alvo único.

## Como funciona

Dano direto com aplicação de `Knockback` (magnitude 1, 1 turno, `Replace`): reposiciona o alvo, mexendo na fila de iniciativa. É uma das trinta comuns de `cartas-comuns-statlines.md`, na vaga de Golpe+status do Cinético, a mesma da Ondha-Empurrão, com força 5 (decisão do líder de 23/12/2026).

## Por que é assim

O comentário-fonte do projeto anterior classifica a carta como dano direto com Knockback, que reposiciona o alvo. Por que Knockback magnitude 1 não tem justificativa escrita.

**Ajuste de custo, decisão do líder em 02/09/2026:** o mana subiu de 1 para 2. **Força, decisão do líder de 23/12/2026:** 5, a da curva das trinta comuns (custo 2, força 5).

## Pontas soltas

- **Nenhum número original desta carta tem justificativa numérica escrita no legado.** O mana 2 e a força 5 são decisões do líder, não herança do legado.
- A chave `CARD_IMPACTO_CINETICO_NAME` **não tem** entrada em `resources/translations/pt_br.md` hoje (mesma situação de `eco_sonico`/`fenda_criptica`).
