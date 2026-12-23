<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Null-Proof (`godel`)

**Tipo Diátaxis:** Explanation. **Audiência:** design/engenharia deste projeto. **Last-reviewed:** 22/12/2026. **Owner:** `technical-writer`, extração do projeto anterior (GW-01).

Dado completo em [`resources/cards/godel.gw.card`](../../../../resources/cards/godel.gw.card).

## Ficha rápida

Família **Universal** · categoria **Ativa** · especial · mana **0** · 1×/batalha.

## Como funciona

Duas vias fura-defesa **independentes**, que não se tocam:

1. **A flag `ignores_weakness_wheel`**, sempre ligada enquanto a carta está no catálogo do portador: qualquer carta marcada com esta flag sempre resolve como se o alvo fosse neutro à roda de fraqueza (mult 1.0), sem depender de nenhum status.
2. **O status `NullProof`**, concedido ao ser jogada (ao portador da carta ou a um aliado). Ele guarda uma carga única, que fura a defesa de um só alvo contra uma carta do portador do status, em qualquer um dos dois portões:
   - **Portão de dano:** contra um alvo Resistente **ou** Imune à roda (multiplicador de fraqueza abaixo de 1.0), o motor força o multiplicador a 1.0.
   - **Portão de aplicação de status:** contra um alvo que bloqueia a aplicação do status que a carta traz (a `BlindagemEM` ativa nele, ou a imunidade de status que o registro do inimigo traz no catálogo), o status entra mesmo assim. Sem a carga, o bloqueio vale: o status dissipa, nenhum `Applied` sai e fica só uma linha de log com o motivo. O portão não consome sorteio (RNG).
   - **Consumo:** a carga cobre os dois portões do mesmo alvo no mesmo golpe e é **consumida** (removida) no fim da resolução desse alvo, não no primeiro portão que fura. Com o modificador Stream no "Eco de Encerramento", a carga fura só o primeiro alvo da ordem de resolução em que um dos dois portões bloqueia; os alvos anteriores, que não bloqueiam nada, não a gastam.
   - **Sem nada a furar:** se nenhum dos dois portões barra a carta naquele alvo (Neutro ou Fraco no dano, sem bloqueio do status), a carga **não é gasta**: só se consome quando há algo de fato a furar.
   - **Flag da via 1:** age só no dano, não no portão de aplicação de status.

## Por que é assim

O nome e a mecânica vêm direto do teorema da incompletude: "Gödel mostrou que toda lógica tem verdades que ela mesma não alcança. A defesa do inimigo é uma lógica, e sua jogada está fora dela" (`_EFEITOS-ESCOLHIDOS.md`). A carta nasceu como um trunfo pessoal do mestre — a flag `ignores_weakness_wheel` já existia no registro antes de ter qualquer forma jogável (`_EFEITOS-ESCOLHIDOS.md` AMB-05: "a flag nunca tinha WIRING real no resolvedor... decisão adiada"). A segunda via (o status castável) resolveu quatro perguntas em aberto de uma vez (decisões G-1 a G-3 do líder, 2026-07-15): se Gödel vira carta jogável de verdade (sim, mana 0), se o benefício é permanente ou um recurso limitado (limitado — um "tiro guardado"), contra o quê ele fura no portão de dano (os dois tiers abaixo de neutro, Resistente **e** Imune, sem distinção — "o código não precisa checar qual tier: basta mult < 1.0"), e se consome sempre ou só quando há algo a furar (só quando há algo a furar). Pela decisão do líder de 22/12/2026, o mesmo tiro fura também o portão de aplicação de status, sob a mesma regra de só se gastar quando há algo a furar: é a leitura da descrição escolhida para a carta, que ignora o próximo efeito de imunidade, resistência ou bloqueio do inimigo (`_EFEITOS-ESCOLHIDOS.md`).

A duração alta (99) não é um número de balance — é uma sentinela deliberada: a saída real do status é por **consumo**, no fim da resolução do alvo que ele fura, não por expiração de turnos, então uma duração "normal" (3, 5 turnos) seria enganosa.

## Pontas soltas

- O tier "Imune" (mult 0.0) não é alcançável hoje por nenhuma combinação real de família de carta no legado — um limite de cobertura honesto registrado em `_EFEITOS-ESCOLHIDOS.md` AMB-05, não uma lacuna desta extração.
- A chave `CARD_EXEC_GODEL_NAME` resolve para **"Null-Proof"**.
