<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# `eco_sonico`

**Tipo Diátaxis:** Explanation. **Audiência:** design/engenharia deste projeto. **Last-reviewed:** 23/12/2026. **Owner:** `technical-writer`, extração do projeto anterior (GW-01).

Dado completo em [`resources/cards/eco_sonico.gw.card`](../../../../resources/cards/eco_sonico.gw.card).

## Ficha rápida

Família **Sônico** · tipo-base **Eco** · comum · mana 2 · poder 5 · alvo único.

## Como funciona

Dano contra um único alvo, com aplicação de `Disrupt` (magnitude 20, 1 turno, `Replace`): um debuff de magnitude, que em `combat.md` §9 (Status framework deste projeto) reduz o poder da próxima ação do alvo. É uma das trinta comuns de `cartas-comuns-statlines.md`, na vaga de Golpe+status do Sônico, a mesma da Lhinin-Ruído, com força 5 (decisão do líder de 23/12/2026).

## Por que é assim

O comentário-fonte do projeto anterior descreve só a classificação: dano com Disrupt, um debuff de magnitude. Não há explicação registrada de por que o tipo-base é **Eco** (ressonância).

**Ajuste de custo, decisão do líder em 02/09/2026:** o mana subiu de 1 para 2. A mesma decisão baixou o poder da Lhinin-Estalo (a Jab do Sônico nas trinta comuns) de 3 para 2, em `cartas-comuns-statlines.md`. **Força, decisão do líder de 23/12/2026:** 5, a da curva das trinta comuns (custo 2, força 5).

## Pontas soltas

- **Nome de exibição não documentado.** `resources/translations/pt_br.md` deste projeto **não tem** entrada para a chave `CARD_ECO_SONICO_NAME` — ao contrário de `pulso_eletrico` e `raiz_cura`, esta carta (e as duas seguintes) não têm texto em português cadastrado hoje. A chave existe (é o valor literal do campo `display_name` no registro de origem), só o texto que ela resolveria está ausente.
- **Nenhum número original desta carta tem justificativa escrita no legado.** Disrupt magnitude 20/1 turno: `origem não documentada`. O mana 2 e a força 5 são decisões do líder, não herança do legado.
