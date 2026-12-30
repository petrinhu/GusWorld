# Áreas secretas dentro das dungeons: índice

> **Status:** PROPOSTA de design (nível conceito, não layout fino). Item `D34` da `TODO.md`.
>
> **Escopo desta pasta, e o que ela NÃO faz:** `docs/design/mundo-topologia.md` §4.1 fixou a
> QUANTIDADE (34 áreas secretas, escalada por tipo de dungeon) e disse explicitamente que
> "posição, conteúdo e recompensa de cada área secreta ficam para a fase de PRODUÇÃO, junto do
> layout fino de cada dungeon, com o `level-designer` e a engine de mapa" (§10, item 1). O `D34`
> da `TODO.md` repete a mesma reserva: "este item só fixa a quantidade". Esta pasta portanto
> **não fecha posição em grade, coordenada de sala nem item exato de recompensa**; isso segue
> deferido, porque a engine de mapa não existe. O que ela entrega é o mesmo nível de detalhe que
> `mundo-topologia.md` §4 já usa para as 13 dungeons principais, das 21 ("só conceito": tema + gimmick +
> forma); aqui, aplicado a cada área secreta: a **pista** que a torna encontrável (cifrada, com o título, quando já entrega a resposta), o **verbo**
> que abre ela (área cifrada: `docs/_secret/dungeons/areas-secretas-*-solucao.md`), a **categoria** de recompensa (não o item exato) e o **beat** de storytelling
> ambiental que ela carrega. Quando a engine de mapa e o `level-designer` de produção chegarem à
> fase de layout fino, este documento é o ponto de partida, não o substituto dele.
>
> **Cross-refs:** `docs/design/mundo-topologia.md` §4 (as 21 dungeons e o conceito das 13 principais), §4.1 (a
> aritmética que gera os 34), §10 (o que fica para produção); `docs/design/mecanicas/save-por-local.md`
> (regra de save por dungeon, relevante para o risco de cada desvio); `CHARS.md`, `PLACES.md`
> (personagens e sub-locais citados); TODO.md item `D34`.

## Aritmética conferida contra o `mundo-topologia.md` (30/12/2026)

A tabela de tipos (`mundo-topologia.md` §4, "Tipos de dungeon") diz: tutorial 1, com o fim em puzzle
puro · puzzle puro 3 · só batalhas 2 · labirinto 3 · mista 4, nas 13 dungeons principais; as sete
dungeons extras ficam sem tipo até o líder decidir (`mundo-topologia.md` §10, item 5). Com a opcional do Ato 3, de detalhe na área cifrada,
são 21 na primeira partida, e a do Novo Jogo+ vem por cima (decisão do líder de 30/12/2026). A dungeon 14, o labirinto dos Ferrovelhos, não
tem área secreta, e as sete extras também não (decisões do líder de 25/12/2026; `mundo-topologia.md`
§4.1); a opcional e a do Novo Jogo+ ficam fora da conta. Por isso as 34 áreas secretas ficam todas nos 13 arquivos
desta pasta, um por dungeon ou câmara: a primeira dungeon tem dois, o do tutorial (arquivo 1) e o da
câmara do Faraday, que fecha essa dungeon (arquivo 13; decisões do líder de
26/12/2026, 14:04 e 14:20). A dungeon do Núcleo Metropolitano (subsolo do Edifício
Vance, `D27`) é do tipo mista e segue o padrão dela, 2 (decisão do líder de
30/12/2026); nesta pasta ela aparece no arquivo 2, pelo lado da entrada dos Dutos
Infernais (laboratório FIR):

| Tipo | Dungeons | Áreas secretas cada | Subtotal |
|---|---|---|---|
| labirinto | 2 | 5 | 10 |
| labirinto (dungeon 14, Ferrovelhos, ímãs e guindastes) | 1 | 0 (decisão do líder de 25/12/2026) | 0 |
| puzzle puro | 3 | 3 | 9 |
| mista | 4 | 2 | 8 |
| só batalhas | 2 | 1 | 2 |
| tutorial, com a câmara do Faraday, puzzle puro, no fim | 1 | 5: a do tutorial, as 3 da câmara e a quinta (decisões do líder de 26/12/2026, 15:11, e de 30/12/2026) | 5 |
| sem tipo (as sete extras) | 7 | 0 (decisão do líder de 25/12/2026) | 0 |
| opcional do Ato 3, na Selve Profunda (decisão do líder de 30/12/2026) | 1 | fora da conta | 0 |
| **Total da primeira partida** | **21** | | **34** |

## A régua aplicada (por que cada área é área secreta, não sala extra)

Cada uma das 34 áreas previstas, nos 13 arquivos abaixo (33 já escritas; a que falta está
isolada no arquivo 2, ver "Estado de aprovação"), responde a mesma pergunta antes de existir: **que
pista o espaço dá antes de a área existir para o jogador?** Nenhuma pede "encoste em toda
parede"; cada uma nomeia um sinal (visual, sonoro, tátil ou de padrão) que já está ali antes de
o jogador saber que há algo a achar. O sinal sonoro tem sempre par na tela, e nenhuma peça de
enigma se distingue só pela cor (decisões do líder de 23/12/2026; `docs/design/pillars.md`, Pilar 4, seção
"Acessibilidade"). E o número por tipo tem uma razão que cada arquivo honra:
labirinto ganha 5 porque o verbo dele é orientação espacial, e as áreas secretas de um labirinto
pedem leitura de padrão/repetição; dungeon só de batalha ganha 1, e essa única área nunca pede
orientação espacial: ela é gate de maestria de combate ou risco extra, nunca puzzle de
exploração.

## Os 13 arquivos, um por dungeon ou câmara

| # | Arquivo | Dungeon | Tipo | Áreas | Status |
|---|---|---|---|---|---|
| 1 | `01-dutos-aparato-abertura.md` | Dutos Infernais: aparato (abertura) | tutorial | 2 (a do tutorial e a quinta da primeira dungeon) | fechado |
| 2 | `02-dutos-laboratorio-fir.md` | Núcleo Metropolitano: subsolo do Edifício Vance (`D27`), entrada dos Dutos Infernais/laboratório FIR | mista (`D27`) | 2 (1 escrita, 1 pendente) | 🔧 pendente |
| 3 | `03-mirage-festival.md` | Setor Mirage: o Festival | puzzle puro | 3 | fechado |
| 4 | `04-periferia-vielas.md` | Periferia (residencial): vielas | labirinto | 5 | fechado |
| 5 | `05-ferrovelhos-reduto-dante.md` | Ferrovelhos: reduto do Dante | só batalhas | 1 | fechado |
| 6 | `06-zona-silencio-acustico.md` | Zona do Silêncio #1: puzzle acústico | puzzle puro | 3 | fechado |
| 7 | `07-zona-silencio-mista.md` | Zona do Silêncio #2: mista | mista | 2 | fechado |
| 8 | `08-orla-recursiva.md` | Orla Recursiva: labirinto fractal | labirinto | 5 | fechado |
| 9 | `09-selve-sombria.md` | Selve Sombria: mista | mista | 2 | fechado |
| 10 | `10-catedrais-liturgico.md` | Catedrais #1: puzzle litúrgico | puzzle puro | 3 | fechado |
| 11 | `11-catedrais-batalhas.md` | Catedrais #2: só batalhas | só batalhas | 1 | fechado |
| 12 | `12-selve-profunda-kola.md` | Selve Profunda: Kola-SG3-12262 (final) | mista (clímax) | 2 | fechado |
| 13 | `13-area-faraday.md` | Câmara do Faraday, no fim da primeira dungeon (a do arquivo 1); a entrada fica na Área faraday | puzzle puro (EM) | 3 | fechado |
| | | | **Total** | **34 (33 escritas)** | |

## Estado de aprovação (05/09/2026, decisão do líder por `AskUserQuestion`; item 2 corrigido em
12/09/2026; item 12 aprovado em 12/09/2026)

**12 arquivos fechados, 1 pendente.** Os arquivos 1, 3 a 12 e 13 (12 arquivos) tiveram a
granularidade de design confirmada pelo líder e seguem como estão.

**O arquivo 2 (`02-dutos-laboratorio-fir.md`) está PENDENTE.** A dungeon que ele descreve é o
subsolo do Edifício Vance (`D27`, tipo mista), visto pela entrada dos Dutos Infernais; ela tem direito
a 2 áreas secretas, e só 1 (a "Área secreta A: A cela armada") está escrita. A outra não foi inventada
aqui: fica para o líder decidir, junto do `level-designer`, quando este arquivo voltar a ser
trabalhado.

**Última revisão:** 30/12/2026: a opcional do Ato 3 na conta de 21 da primeira partida, e a do Novo Jogo+ por cima, pela quinta leva de decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026: a quinta área secreta da primeira dungeon aprovada, o subsolo do Edifício Vance com 2, o total de 34 com 33 escritas, e parte das pistas e dos títulos na área cifrada (decisões do líder de 30/12/2026).
