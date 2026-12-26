# Tamanhos dos mapas e velocidade do Gus

**Status:** decidido pelo líder em 26/12/2026, das 14:45 às 14:55 (`docs/decisoes-do-lider.md`). As contas de telas e de tempo da seção 5 são da equipe, não decisão, e servem para conferir o teto da volta. Este documento não é mapa: cada mapa sai do editor de mapas (GW-05).

**Para que serve:** dar ao editor de mapas e ao level design o tamanho de cada mapa e a velocidade do Gus antes do primeiro desenho.

**Cross-refs:** `docs/design/mundo-topologia.md` (§2 a §4: as 13 áreas, as dungeons e as dungeons extras, com as áreas urbanas); `docs/design/orcamento-de-conteudo.md` (o que cabe em cada área e em cada dungeon); as folhas de área e o blockout em `docs/design/levels/`; `docs/design/mecanicas/locomotion.md` §4 e §5 (troca de pose por distância); `docs/design/mecanicas/proposta-tabela-de-ligacoes.md` (o teto da volta).

## 1. Unidade e tela

- **Casa:** a célula do editor de mapas. No blockout dos Distritos Inferiores, ela vale 2 m (cabeçalho de `resources/maps/source/distritos_inferiores.csv`).
- **Tela:** o mesmo cabeçalho dá cerca de 22 x 12,5 casas por tela, perto de 275 casas. O tamanho da casa em pixels espera a amostra de 16, 32 e 48 px (decisão do líder de 24/12/2026, 08:03), e com ele a conta de telas da seção 5 muda.
- **Teto do formato:** 8192 x 8192 casas por mapa (GlintFx, 24/12/2026; `../gusworld_mapeditor/docs/plano/PLANO.md`, D58). Todos os tamanhos abaixo cabem nele com folga.

## 2. Forma

Decisão do líder de 26/12/2026, 14:45, verbatim: "Gus: médio. Eu (lider supremo): Cenários externos quadrados, dungeons retangulares, interior de construcoes quadrados. Raciocine assim."

- Área externa: quadrada.
- Sala de dungeon: retangular.
- Interior de construção: quadrado.

## 3. Tamanhos

| Mapa | Tamanho, em casas | Decisão do líder de 26/12/2026 |
|---|---|---|
| Núcleo Metropolitano, Selve Profunda, Catedrais Neo-Sylvania, Ferrovelhos e Selve Sombria | 144 x 144, cada | 14:55 |
| Distritos Inferiores, Dutos Infernais, Setor Mirage, Periferia, Zona do Silêncio, Orla Recursiva e Montadora Confluência | 89 x 89, cada | 14:55 |
| Cada um dos 12 vilarejos que não têm lugar no mapa | 55 x 55 | 14:45 e 14:55 |
| Pelicano Branco | 89 x 89 | 14:55 |
| Cada sala de dungeon | 89 x 55 | 14:49 |
| Casa ou loja, por dentro | 13 x 13 | 14:55 |
| Prédio grande, cada andar | 21 x 21 | 14:55 |

- **Vilarejos:** cada um dos 12 que não têm lugar no mapa é um mapa próprio, ligado à área que o `PLACES.md` já aponta para ele (14:45). O `PLACES.md` tem 13 vilarejos vivos, nos §4, §4b e §5b, e o Pelicano Branco fica na Selve Profunda.
- **Salas de dungeon:** cada sala tem atalhos que abrem por dentro (14:49). Uma dungeon tem várias salas: o orçamento conta de 2 a 8 câmaras por dungeon (`orcamento-de-conteudo.md` §3).
- **Hospital:** um por área (14:55). É onde o Gus acorda depois da morte no Médio (`docs/design/mecanicas/modos-morte.md`). O `PLACES.md` não tem entrada de hospital.
- **A Área faraday:** é a entrada da primeira dungeon e não tem superfície (`mundo-topologia.md` §2 e §8.1). O tamanho do mapa dela não está entre os de cima (seção 6).

## 4. Velocidade do Gus

Decisão do líder de 26/12/2026, 14:48: **o Gus anda a 4 e corre a 7,5 casas por segundo.**

Antes do número, o líder pediu, verbatim: "diga a velocidade de outros jogos do estilo". A comparação que ele viu, com a casa igual ao tile de 16 px de cada jogo e a cerca de 60 quadros por segundo:

| Jogo | Andando | Correndo |
|---|---|---|
| Pokémon Emerald (Game Boy Advance) | 3,73 casas/s | 7,47 casas/s |
| The Legend of Zelda: Link's Awakening DX (Game Boy) | cerca de 3,75 casas/s, 1 px por quadro | sem corrida |
| The Legend of Zelda: A Link to the Past (Super Nintendo) | cerca de 5,6 casas/s, 1,5 px por quadro | na investida, 4 px por quadro |

Fontes:

- Pokémon Emerald, 3,73 e 7,47 casas/s, por leitura do código e não por medição em aparelho: https://blakecrosley.com/blog/pixel-art-motion-on-iphone
- Link's Awakening DX, 16 subpixels por quadro ao andar: https://www.zeldaspeedruns.com/ladx/general/movement-speeds (o 1 px por quadro é conta da equipe).
- A Link to the Past, 1,5 px por quadro ao andar e 4 na investida: https://gamertagmythras.com/blog/zelda-a-link-to-the-past/alttp-movement-speed-guide (é um blog).

## 5. Contas da equipe

Nada nesta seção é decisão. As telas supõem cerca de 275 casas por tela (seção 1), e os tempos são em linha reta.

### 5.1 Telas

| Mapa | Casas | Telas |
|---|---|---|
| 144 x 144 | 20.736 | 75,4 |
| 89 x 89 | 7.921 | 28,8 |
| 55 x 55 | 3.025 | 11 |
| 89 x 55, uma sala de dungeon | 4.895 | 17,8 |
| 21 x 21 | 441 | 1,6 |
| 13 x 13 | 169 | 0,6 |

- A superfície, com cinco áreas de 144 x 144 e sete de 89 x 89, soma 159.127 casas, cerca de 579 telas. Os Dutos contam aqui como um mapa só (seção 6, item 2).
- Os vilarejos, com 12 de 55 x 55 e o Pelicano Branco de 89 x 89, somam 44.221 casas, cerca de 161 telas.

### 5.2 Tempo de travessia

| Distância | Andando, a 4 casas/s | Correndo, a 7,5 casas/s |
|---|---|---|
| 22 casas, a largura de uma tela | 5,5 s | 2,9 s |
| 55 casas, o lado de um vilarejo | 13,8 s | 7,3 s |
| 89 casas | 22,3 s | 11,9 s |
| 144 casas | 36 s | 19,2 s |
| 204 casas, a diagonal de uma área de 144 x 144 | 51 s | 27,2 s |

### 5.3 O teto da volta

- O teto da volta depois de um erro é de 89 s no Fácil e 144 s no Médio, sem teto no Difícil e no Hardcore (decisão do líder de 23/12/2026; `mundo-topologia.md` §4). Nas velocidades decididas, 89 s dão 356 casas andando e cerca de 668 correndo; 144 s dão 576 casas andando e 1.080 correndo.
- **Na superfície:** com um hospital por área, o ponto mais longe de uma área de 144 x 144 fica a no máximo cerca de 204 casas do hospital, em linha reta: 51 s andando, dentro dos dois tetos. Caminho com voltas passa disso. Se o teto vale para a volta do hospital: em aberto (`folha-dutos-infernais.md`, "A decidir", item 5).
- **Na dungeon:** numa dungeon de 5 salas, com caminho de 1,5 vez o lado maior em cada sala, o fim fica a cerca de 668 casas da porta: 167 s andando e 89 s correndo. Andando, passa dos dois tetos; correndo, fica no do Fácil, no limite. Na D27, com 8 salas, são cerca de 1.068 casas: 267 s andando e 142 s correndo. É o que os atalhos que abrem por dentro resolvem.

### 5.4 Passada e troca de pose

- O `locomotion.md` §4 liga a troca de pose à distância: cerca de 8 px ao andar e de 10 a 12 px ao correr, numa casa de 16 px, e diz que a corrida "NUNCA troca de frame mais rápido que o walk". O §5 faz desses números valores de configuração, escaláveis com o tile.
- Andando a 4 casas/s, a pose troca 8 vezes por segundo. Correndo a 7,5 casas/s, a passada de 10 a 12 px troca de 10 a 12 vezes por segundo, mais depressa que o andar. Para ficar em 8 trocas por segundo, a passada da corrida tem de ser de 15 px, perto de uma casa inteira.

## 6. Em aberto, aguarda o líder

1. O tamanho do mapa da Área faraday.
2. Se os 89 x 89 dos Dutos valem para cada nível ou para a soma dos níveis.
3. Se o Pelicano Branco fica num mapa próprio, como os outros 12 vilarejos, ou dentro do mapa da Selve Profunda.
4. Quais prédios são grandes, com 21 x 21 por andar.
5. Onde fica o hospital de cada área.
6. A passada da corrida (5.4): o `locomotion.md` se marca canônico e fechado, e a conciliação é do líder, com o `game-animator`.
7. O tamanho da casa em pixels, que já está com o líder (seção 1).

**Última revisão:** 26/12/2026, 14:55: primeira versão, com a forma dos mapas, os tamanhos de área, de vilarejo, de sala de dungeon e de interior, a velocidade do Gus e um hospital por área (decisões do líder de 26/12/2026, 14:45, 14:48, 14:49 e 14:55).
