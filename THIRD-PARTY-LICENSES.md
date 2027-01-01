# Licenças de terceiros

Este arquivo lista as dependências de terceiros do GusWorld e suas licenças.

| Dependência | Licença | Titular | Repositório |
|---|---|---|---|
| GlintFx | AGPL-3.0-or-later | petrinhu | https://github.com/petrinhu/GlintFx |
| Pixel Operator Mono (fonte) | CC0 1.0 (domínio público) | Jayvee Enaguas (HarvettFox96) | https://creativecommons.org/licenses/zero/1.0/ |
| 8values (fork/port em `docs/design/roster-analogos/8values-engine/`) | MIT | 8values | https://github.com/8values/8values.github.io |
| Dialogue Manager (4 imagens em `resources/images/legado/`, sem uso) | MIT | Nathan Hoad e contribuidores do Dialogue Manager | https://github.com/nathanhoad/godot_dialogue_manager |
| Kenney "Sci-Fi Sounds", "Digital Audio" e "Interface Sounds" (3 SFX em `assets/sfx/`: `hit_digital_provisorio.wav`, `hit_digital_alt_provisorio.wav`, `ui_confirm_provisorio.wav`) | CC0 1.0 (domínio público) | Kenney Vleugels (kenney.nl) | https://kenney.nl/assets/sci-fi-sounds |
| "Pondering the Cosmos" (`assets/music/cidade_tema_provisorio.mp3`) | CC0 1.0 (domínio público) | Ruskerdax (OpenGameArt.org) | https://opengameart.org/content/pondering-the-cosmos |
| Noto Color Emoji (fonte de emojis; prevista para uso, ainda não está no repositório) | SIL Open Font License 1.1 | a confirmar no arquivo `fonts/LICENSE` do projeto Noto Emoji (não obtido por WebFetch) | https://github.com/googlefonts/noto-emoji |

Gravações históricas de terceiros (detalhe na área cifrada) entram no jogo sob a licença de uso não comercial de cada titular, com crédito no fim do jogo; é a única exceção à regra de direitos reservados da GW-08 (`GODS_LAWS.md`, emenda de 01/01/2027), e ficam fora do pacote lacrado.

O GusWorld assenta sobre o framework GlintFx (ver `GODS_LAWS.md`, Lei Zero). O executável final do GusWorld, ao linkar com o GlintFx, é obra combinada sob os termos da AGPL-3.0 (ver `GODS_LAWS.md` GW-08 e `ASSETS-LICENSE.md`).

## Nota sobre a fonte

`resources/fonts/PixelOperatorMono.ttf` e `PixelOperatorMono-Bold.ttf` foram recuperados do projeto anterior em 25/08/2026. A licença **não foi presumida**: foi lida da tabela `name` do próprio arquivo da fonte, que declara, verbatim, *"Released by Jayvee Enaguas (HarvettFox96), licensed under a Creative Commons Zero (CC0) 1.0"*.

**CC0 é dedicação ao domínio público**, então a fonte pode ser distribuída junto com o jogo sem conflito com a AGPL-3.0-or-later do código nem com o regime de asset reservado. **A atribuição não é exigida pela CC0** — está aqui porque creditar quem fez é o certo, não porque a licença obrigue.

Ela **já era canon deste projeto antes de existir no repositório**: `docs/design/mecanicas/terminal-estetica.md` decide quais glifos usar com base no que a `PixelOperatorMono` tem, e descarta a substituição por outra face porque *"o glifo viria com o desenho de OUTRA fonte, e para box-drawing isso quebra a grade pixel"*.

## Nota sobre a fonte de emojis prevista

A Noto Color Emoji ainda não está no repositório; o uso dela é previsto. A página do projeto `googlefonts/noto-emoji` declara a licença das fontes de emoji como SIL Open Font License, versão 1.1, e a das imagens de apoio como Apache License, versão 2.0. A linha da tabela acima cobre a **fonte**. Quando ela entrar no repositório, entram junto o arquivo de licença da fonte e a linha de copyright conferida nele.

## Nota sobre o 8values

`docs/design/roster-analogos/8values-engine/` guarda um **fork/port** do quiz **8values** (espectro político de 8 valores / 4 eixos, projeto original em https://github.com/8values/8values.github.io, copyright *"Copyright (c) 2020 8values. http://8values.github.io."*, MIT License), usado como **ferramenta de produção/design** para classificar o espectro político das figuras históricas do roster em `docs/design/roster-analogos/`.

**Esta ferramenta NÃO é dependência de produto.** Ela nunca roda em runtime e nunca é linkada ao binário do jogo, então cai do lado permitido da régua da LEI ZERO/`GODS_LAWS.md` GW-05: *"se o arquivo sumisse da máquina do JOGADOR, o jogo deixaria de rodar? Sim → é dependência, e está proibida. Não → é ferramenta, e é permitida."* Ela entra nesta tabela por completude de atribuição, não porque compõe a obra combinada do executável.

A atribuição completa (autor e projeto original, o que foi transcrito verbatim do 8values, o que o GusWorld acrescentou, e a licença de cada arquivo da pasta) vive em `docs/design/roster-analogos/8values-engine/ATTRIBUTION.md`; o texto integral da MIT License original está em `docs/design/roster-analogos/8values-engine/LICENSE_8VALUES_ORIGINAL.txt`. Este arquivo aponta para lá em vez de duplicar.

## Nota sobre as imagens do Dialogue Manager

`resources/images/legado/banner.png`, `icon.svg`, `responses_menu.svg` e `update.svg` são arte do addon **Dialogue Manager**, de Nathan Hoad, extensão de diálogo do motor do projeto anterior: os quatro arquivos vêm da pasta `addons/dialogue_manager/assets/` da linha 3.x do addon (presentes na tag `v3.10.5`). A licença é a **MIT**, com o aviso *"Copyright (c) 2022-present Nathan Hoad and Dialogue Manager contributors."*; o texto da licença está em `LICENSES/MIT.txt`, e a declaração por arquivo, em `REUSE.toml`.

Não são dependência nem asset do jogo: nenhuma tem uso, e as quatro ficam no repositório como arquivo do projeto anterior, por decisão do líder de 23/12/2026. Se alguma for reaproveitada, leva junto o aviso de copyright e o texto da licença MIT. O `banner.png` mostra o nome e a arte de um jogo do mesmo autor; a licença MIT trata de direito autoral e não concede direito sobre esse nome nem sobre outra marca.
