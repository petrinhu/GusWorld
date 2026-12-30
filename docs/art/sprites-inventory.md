# Inventário de sprites dos personagens

Mapa de onde vivem os sprites de cada personagem, o que cada pasta já tem, e como
gerar o que falta. **Fonte da verdade sobre a árvore `resources/sprites/`.**

> Reformado 31/08/2026 (decisão do líder de 30/08/2026, por `AskUserQuestion`): o
> documento separa PARTE MEDIDA de PARTE DE JULGAMENTO.

## Como ler este documento

Duas partes, deliberadamente separadas:

- **PARTE MEDIDA** — fatos verificáveis no disco e no git, num instante datado. Cada
  afirmação vem acompanhada do comando que a produz, para que qualquer pessoa
  reconfira num comando só. Ela descreve o disco em **31/08/2026, 21:11
  (America/Recife)** — divergência entre esta parte e o disco é erro DESTE
  documento, nunca do disco. **Rode o comando; não cite o número daqui de cabeça**
  depois que o disco tiver mudado. Contagem de pastas e de arquivos fica só no
  inventário automático, que `python3 tools/art/sprites_inventory_gen.py` regenera
  do disco; o texto escrito à mão aponta para ele.
- **PARTE DE JULGAMENTO** — o que não se mede: qual pasta é a ativa e por quê, o que
  foi decidido pelo líder e quando, o que aguarda decisão, papel de cada
  personagem. Escrita à mão, como antes.

---

## PARTE MEDIDA (disco em 31/08/2026, 21:11 — America/Recife)

### Versionamento — o mecanismo real

Os PNGs de `resources/sprites/` **não são ignorados pelo git**. São rastreados de
forma **incondicional** via Git LFS, pela regra do `.gitattributes` (linhas 14-23):

```
resources/**/*.png filter=lfs diff=lfs merge=lfs -text
```

(mesma regra para `.jpg`, `.jpeg`, `.gif`, `.wav`, `.mp3`, `.ogg`, `.flac`, `.zip`.)

Verificação:

- `/usr/bin/grep -i sprite .gitignore` → **zero linhas**. Não existe regra
  `resources/sprites/*` no `.gitignore`.
- `find resources/sprites -type f | wc -l` e `git ls-files resources/sprites | wc -l`
  dão o mesmo número.
- `comm -3` entre as duas listas ordenadas → **0 linhas de diferença**: os
  arquivos do disco são exatamente os rastreados, sem arquivo fora do git nem
  entrada fantasma no git.

Não existe hoje nenhuma "exceção seletiva por arquivo" (nem `vanda_do_cafe/south.png`
isolado, nem tratamento especial de `caua_volt/walk/`) — o mecanismo é LFS
incondicional sobre todo PNG de `resources/`, sem lista de exceções.

### Estrutura de topo

- `find resources/sprites -mindepth 1 -maxdepth 1 -type d | wc -l` conta as pastas
  de nível 1; o resultado está na linha "Varredura" do inventário automático abaixo.
- Pastas que **não** são personagem 1:1: `icons-m5`, `personagens_inspirados`,
  `world`, `models_frente`.
- **Personagens = pastas de nível 1 menos as que não são personagem 1:1.**
- A coluna `walk/` do inventário automático mostra quem tem `walk/` (a mesma busca
  de `find "resources/sprites/<slug>" -maxdepth 1 -type d -name walk`):
  `caua_volt`, `iara_lumen`, `bento_requiem`, `linda_siren`, `dante_grid`,
  `jaci_proxy`. Os demais personagens são **estáticos sem walk**.
- Entre os estáticos, a coluna "arquivos no topo" do inventário automático mostra
  quem tem exatamente os 4 arquivos de direção (`south/north/east/west.png`) e quem
  diverge: os que têm só `_concept_front.png` (aguardando geração, ver parte de
  julgamento), `otelo_pancha` (`_concept_front.png` + as 4 direções) e `patch_zero`
  (4 direções cardeais + 4 diagonais).

### `models_frente/`

`find resources/sprites/models_frente -type f` → os arquivos abaixo, todos
rastreados (`git ls-files resources/sprites/models_frente` dá a mesma lista; a
contagem está no inventário automático):
`androide_inimigo.png`, `bento.png`, `bertoldo_caim.png`, `caua.png`, `dante.png`,
`iara.png`, `jaci.png`, `linda.png`, `sterling.png`.

### `personagens_inspirados/`

`find resources/sprites/personagens_inspirados -type f | wc -l` dá o total, que o
inventário automático abaixo mostra na coluna "total recursivo". As subpastas são
`gus`, `pyotor_vance`, `yakov` e `brunus_vetorial`; a contagem de cada uma sai de
`find resources/sprites/personagens_inspirados/<subpasta> -type f | wc -l`.

### Gus — `anims/breathing_idle/`

`find .../gus/anims/breathing_idle -type f` → o mesmo número de quadros em cada uma
das 4 subpastas (`south`, `north`, `east`, `west`). `md5sum` de todos os quadros:
**hashes todos distintos**, nenhuma repetição. Datas (`find -printf '%T+'`): `south/` em
23/06/2026; `north/`, `east/` e `west/` em 23/07/2026 (lote posterior).

A convenção `_breathing_idle_dirs_STAGING_2026-07-23/` **não existe**:
`find resources -iname '*STAGING*'` (buscado no projeto inteiro) → **0
resultados**. As 3 direções extras já estão na pasta final
`breathing_idle/<dir>/`, não em nenhuma pasta de staging.

Arquivo solto fora do padrão de 4 subpastas:
`personagens_inspirados/gus/walk/_south_strip.png`.

**Técnica de geração por direção, medida em 31/08/2026** por `identify -format
'%wx%h %[type] %k colors\n'` no quadro `f0` de cada uma das 4 subpastas: as
quatro estão em **256×256**, mas **não** na mesma técnica —

| direção | tipo | cores | data |
|---|---|---|---|
| `south` | TrueColorAlpha | 12.056 | 23/06/2026 |
| `north` | PaletteAlpha | 52 | 23/07/2026 |
| `east` | PaletteAlpha | 62 | 23/07/2026 |
| `west` | PaletteAlpha | 57 | 23/07/2026 |

`south` é cor plena; `north`/`east`/`west` caem na faixa de paleta enxuta do
resto do elenco (os personagens estáticos de 4 direções ficam em 34 a 58 cores,
ver seção "Cauã Volt" na PARTE DE JULGAMENTO para um exemplo medido). As três
foram geradas numa técnica diferente da do `south`, apesar de estarem, desde
23/07/2026, na mesma pasta final que ele (ver julgamento do líder logo abaixo).

### `bento_requiem/` — pasta mista de tamanho

- Direções (`south/north/east/west.png`, no topo da pasta): `identify`
  → **256×256** cada.
- `anims/` (com subpastas; `find resources/sprites/bento_requiem/anims -type f |
  wc -l` dá a contagem, que o inventário automático mostra na coluna `anims/`):
  todos **256×256** (amostrado por `identify`).
- `walk/` (`find resources/sprites/bento_requiem/walk -type f | wc -l` dá a
  contagem, que o inventário automático mostra na coluna `walk/`): todos
  **180×180** (`walk_<dir>_<n>.png`, plano, sem subpasta por direção).

### Anims dos companheiros (party)

A coluna `anims/` do inventário automático abaixo dá, para cada um dos que têm
`walk/`, o que `find resources/sprites/<slug>/anims -type f | wc -l` conta. Só
`bento_requiem` tem `anims/` preenchido.

### `aleatorio.png`

Não existe. `find . -iname 'aleatorio.png'` (projeto inteiro) → **0 resultados** no
disco. `git log --all --diff-filter=A --name-only | grep -i aleatorio` só acha
`docs/design/mecanicas/encontros-aleatorios.md` — falso-positivo do substring
"aleatorio" num nome de arquivo de design, nunca uma imagem. Na raiz de
`resources/images/` (`find resources/images -maxdepth 1 -type f`) também não há
`aleatorio.png`.

### `icons-m5/`

`find resources/sprites/icons-m5 -type f` (recursivo, com subpastas
`familias/intent/modificador/retratos/status/`) → PNGs (`-iname '*.png'`) mais o
`REVISAO.html`; a contagem está no inventário automático abaixo.

### `prospero_vance/`

Se a pasta existe e quantos arquivos tem, diz o inventário automático abaixo (pasta
ausente não aparece na tabela). O personagem é **canônico**:
`CHARS.md` o registra como "Comerciante-Itinerante Próspero Vance"
("Próspero"), **ancestral direto da família Vance** (Belinor → ... → Pyotor, e
... → Gargi; os dois → Gus), histórico da Era 1 (💀) — morto há muito tempo, não é NPC que anda
pelo mundo, o que por si só explica a ausência de sprite de caminhada. O nome
aparece em vários arquivos do corpus rastreado, com muitas menções em
`docs/narrative/deep/eras/era-1-pre-codigo/capitulo-07-bancos-sementes-reliquia-ordem-recursiva-embrionaria.md` §7.7
(conte com `git ls-files -z | xargs -0 /usr/bin/grep -c "Pr[óo]spero"`), e `CHARS.md`
descreve ainda a linhagem institucional inteira derivada dele (11 títulos da
Casa Comercial Vance, transmitidos ao longo de ~720 anos, cada portador com
numeral romano e cognome).

O prompt de imagem dele já existe
(`resources/prompts_images/feitos/PROSPERO_VANCE_IMAGEPROMPT.md`), e ele é um dos
**prompts de `resources/prompts_images/feitos/` sem sprite de personagem gerado** — não é caso
isolado.

### `seu_bertoldo_caim/`

`find resources/sprites/seu_bertoldo_caim -type f` →
`east.png`, `north.png`, `south.png`, `west.png` (as 4 direções estáticas,
sem `walk/`).

<!-- INICIO BLOCO GERADO por tools/art/sprites_inventory_gen.py -- NAO EDITAR A MAO ENTRE ESTAS MARCAS -->

### Inventário automático por pasta (gerado por ferramenta, não editar à mão)

Gerado por `python3 tools/art/sprites_inventory_gen.py` em **05/09/2026, 21:48** (America/Recife), lendo `resources/sprites` no disco. Cobre só quatro fatos mecânicos por pasta de nível 1: contagem de arquivos no topo, presença e tamanho de `walk/` e de `anims/` (busca só no nível 1 de cada pasta, como o resto deste documento), e as dimensões distintas de imagem encontradas recursivamente. O que cada pasta *significa* (quem é personagem, quem é pasta especial, o que está pendente de geração) não é fato mecânico e continua na PARTE DE JULGAMENTO, escrito à mão.

Varredura: pastas de nivel 1: 86 encontrados, 86 analisados, 0 falharam. imagens: 888 encontrados, 888 analisados, 0 falharam.

| pasta | arquivos no topo | `walk/` | `anims/` | total recursivo | dimensões distintas (recursivo) |
|---|---|---|---|---|---|
| `anaximandro_vyrcatrix` | 1 | não | não | 1 | 2048x2048 (x1) |
| `anhuera_vanderbist` | 1 | não | não | 1 | 2048x2048 (x1) |
| `anselmo_boroshova_vance` | 1 | não | não | 1 | 319x548 (x1) |
| `antoneta_argendia_chevalier` | 4 | não | não | 4 | 180x180 (x4) |
| `antoneto_chevalier` | 4 | não | não | 4 | 180x180 (x4) |
| `atelaia_chevalier` | 4 | não | não | 4 | 180x180 (x4) |
| `atelaiana_sevra_chevalier` | 4 | não | não | 4 | 180x180 (x4) |
| `bento_requiem` | 4 | sim (24) | sim (181) | 209 | 256x256 (x185), 180x180 (x24) |
| `berenice_quaresma` | 4 | não | não | 4 | 180x180 (x4) |
| `casimiro_chevalier` | 4 | não | não | 4 | 180x180 (x4) |
| `cassandra_ferraz` | 4 | não | não | 4 | 180x180 (x4) |
| `cassiano_vorto` | 1 | não | não | 1 | 2816x1536 (x1) |
| `cassiel_ferraz` | 4 | não | não | 4 | 180x180 (x4) |
| `caua_volt` | 4 | sim (24) | não | 28 | 180x180 (x28) |
| `dante_grid` | 4 | sim (24) | não | 28 | 180x180 (x28) |
| `dmitri_chevalier` | 4 | não | não | 4 | 180x180 (x4) |
| `eufrasia_vanderbist` | 4 | não | não | 4 | 180x180 (x4) |
| `felicia_tarsila` | 4 | não | não | 4 | 180x180 (x4) |
| `florin_estopa` | 4 | não | não | 4 | 180x180 (x4) |
| `gustaf_i_tavus_vance` | 4 | não | não | 4 | 180x180 (x4) |
| `heitor_cravo` | 4 | não | não | 4 | 180x180 (x4) |
| `heliaco_vyr` | 1 | não | não | 1 | 1408x768 (x1) |
| `hilario_murch_senior` | 4 | não | não | 4 | 180x180 (x4) |
| `hilario_vanderbist` | 4 | não | não | 4 | 180x180 (x4) |
| `hipolito_ferraz_boroshova` | 4 | não | não | 4 | 180x180 (x4) |
| `hosvaldo_pinhao` | 4 | não | não | 4 | 180x180 (x4) |
| `hugo_tirol` | 4 | não | não | 4 | 180x180 (x4) |
| `hyperion_vyrcatrix` | 4 | não | não | 4 | 180x180 (x4) |
| `iara_lumen` | 4 | sim (24) | não | 28 | 180x180 (x28) |
| `icons-m5` | 3 | não | não | 50 | 128x128 (x48), 75x97 (x1) |
| `inacia_berenger` | 4 | não | não | 4 | 180x180 (x4) |
| `ines_marcal` | 4 | não | não | 4 | 180x180 (x4) |
| `jaci_proxy` | 4 | sim (24) | não | 28 | 180x180 (x28) |
| `joaquim_bartolomeu` | 4 | não | não | 4 | 180x180 (x4) |
| `lavinia_sevra` | 4 | não | não | 4 | 180x180 (x4) |
| `lazar_tovrov` | 4 | não | não | 4 | 180x180 (x4) |
| `lin_torun` | 4 | não | não | 4 | 180x180 (x4) |
| `linda_siren` | 4 | sim (24) | não | 28 | 180x180 (x28) |
| `lucio_ostraconis` | 4 | não | não | 4 | 180x180 (x4) |
| `madalena_argendia_vanderbist` | 4 | não | não | 4 | 180x180 (x4) |
| `mara_bento` | 4 | não | não | 4 | 180x180 (x4) |
| `marcela_sivo` | 4 | não | não | 4 | 180x180 (x4) |
| `mariana_vanderbist` | 1 | não | não | 1 | 2048x2048 (x1) |
| `marlena_aurora` | 4 | não | não | 4 | 180x180 (x4) |
| `mateus_penkin` | 4 | não | não | 4 | 180x180 (x4) |
| `models_frente` | 9 | não | não | 9 | 2048x2048 (x8), 2816x1536 (x1) |
| `octavia_penedo` | 4 | não | não | 4 | 180x180 (x4) |
| `olafsson_argendia` | 4 | não | não | 4 | 180x180 (x4) |
| `olimpia_cardoso` | 4 | não | não | 4 | 180x180 (x4) |
| `otelo_pancha` | 5 | não | não | 5 | 180x180 (x4), 2048x2048 (x1) |
| `otilia_pamonha` | 4 | não | não | 4 | 180x180 (x4) |
| `otilia_vermelha` | 4 | não | não | 4 | 180x180 (x4) |
| `otmar_neumann` | 4 | não | não | 4 | 180x180 (x4) |
| `otoniel_rens` | 4 | não | não | 4 | 180x180 (x4) |
| `padrinho_tiago` | 4 | não | não | 4 | 180x180 (x4) |
| `patch_zero` | 8 | não | não | 8 | 180x180 (x8) |
| `patricio_velo` | 4 | não | não | 4 | 180x180 (x4) |
| `penha_cintra` | 4 | não | não | 4 | 180x180 (x4) |
| `penha_lirio` | 4 | não | não | 4 | 180x180 (x4) |
| `personagens_inspirados` | 0 | não | não | 183 | 256x256 (x165), 1032x576 (x2), 2048x2048 (x2), 321x325 (x2), 344x192 (x2), 128x128 (x1), 1792x256 (x1), 1844x2304 (x1), 226x192 (x1), 294x543 (x1), 680x576 (x1) |
| `praxidice_boroshova_vance` | 4 | não | não | 4 | 180x180 (x4) |
| `regulo_penkin` | 4 | não | não | 4 | 180x180 (x4) |
| `rosaria_galp` | 4 | não | não | 4 | 180x180 (x4) |
| `salomao_tessar_vyrcatrix` | 4 | não | não | 4 | 180x180 (x4) |
| `sergio_brimber` | 4 | não | não | 4 | 180x180 (x4) |
| `seu_bertoldo_caim` | 4 | não | não | 4 | 180x180 (x4) |
| `solane` | 4 | não | não | 4 | 180x180 (x4) |
| `solange_vix` | 4 | não | não | 4 | 180x180 (x4) |
| `sonja_murmurio` | 4 | não | não | 4 | 180x180 (x4) |
| `soraia_vanderbist` | 4 | não | não | 4 | 180x180 (x4) |
| `talita_boroshova` | 4 | não | não | 4 | 180x180 (x4) |
| `tamela_brida` | 4 | não | não | 4 | 180x180 (x4) |
| `tao_berisi` | 4 | não | não | 4 | 180x180 (x4) |
| `tarsila_atelaia_veronica` | 4 | não | não | 4 | 180x180 (x4) |
| `tatauin_branca` | 4 | não | não | 4 | 180x180 (x4) |
| `telemaco_ostraconis` | 4 | não | não | 4 | 180x180 (x4) |
| `tercio_almagre` | 4 | não | não | 4 | 180x180 (x4) |
| `theodoro_calveri` | 4 | não | não | 4 | 180x180 (x4) |
| `vanda_do_cafe` | 4 | não | não | 4 | 180x180 (x4) |
| `velhusto` | 4 | não | não | 4 | 180x180 (x4) |
| `veronica_atelaia` | 4 | não | não | 4 | 180x180 (x4) |
| `vespa_calderon` | 4 | não | não | 4 | 180x180 (x4) |
| `vitoria_marques` | 4 | não | não | 4 | 180x180 (x4) |
| `world` | 0 | não | não | 14 | 500x500 (x4), 433x577 (x2), 519x480 (x2), 112x80 (x1), 32x40 (x1), 32x48 (x1), 32x80 (x1), 48x48 (x1), 64x48 (x1) |
| `yara_ducourt` | 1 | não | não | 1 | 2816x1536 (x1) |
| `yvanova_argendia` | 4 | não | não | 4 | 180x180 (x4) |

<!-- FIM BLOCO GERADO -->

---

## PARTE DE JULGAMENTO

### Tamanho canônico vs. tamanho no disco (decisão do líder, 30/08/2026)

**O tamanho CANÔNICO e lógico do sprite de personagem é 180×180 para TODO o elenco**,
decisão do líder por `AskUserQuestion` em 30/08/2026 (conteúdo completo em
`docs/art/style-guide.md` §8). Isto **não é** o mesmo que o tamanho do arquivo no
disco hoje: a maior parte do elenco já nasceu em 180×180, mas há personagens
em **256×256** — o **Gus** (protagonista, ver bloco ⭐ abaixo) e o
**`bento_requiem`** (a parte medida acima confirma: direções + `anims/` em
256×256, só `walk/` já em 180×180). **Esses arquivos NÃO são regerados** para
bater com o canônico; o ajuste de 256 para 180 é feito **em tempo de execução,
pelo motor gráfico do GlintFx**, na camada de apresentação — que ainda não existe
(GW-06, GW-27). Isto abre uma exigência nova ao framework, registrada no `TODO.md`
como item `P4`; o pedido só vai ao bus quando `present/` esbarrar de fato na falta
(GW-07).

**Ao ler a coluna `dim` da tabela abaixo:** ela descreve o **arquivo real no
disco**, não o canônico. Onde os dois coincidem (180×180), nenhuma nota é
necessária. Onde divergem (o `bento_requiem`, e só na parte 256×256 dele), a
tabela sinaliza.

### Técnica, conferência e quem gera (decisões do líder, 23/12/2026)

- Uma técnica só para todo o elenco: cor chapada com contorno, com teto de
  cores (`docs/art/style-guide.md` §9).
- Toda imagem nova é conferida pela ficha de 8 conferências
  (`docs/art/style-guide.md` §14).
- Toda imagem é aprovada pelo líder; os agentes fazem tudo em volta: lista de
  pedidos por lote, texto do pedido, conferência pela ficha, medição e nomes de
  arquivo (`docs/art/style-guide.md` §15, onde também está o conflito aberto
  sobre quem dispara a etapa do PixelLab).
- A ferramenta `tools/art/sprites_inventory_gen.py` será estendida para medir o
  que a ficha tem de mensurável (fundo, tamanho, cores, pés) e listar o que
  foge, só para medir e avisar, sem bloquear nada.

### Onde ficam

Todos em **`resources/sprites/<slug>/`**, um diretório por personagem. Os PNGs são
rastreados incondicionalmente via Git LFS (ver PARTE MEDIDA acima) — vivem no
git **e** no disco local, não só no disco.

### Convenção de arquivos por personagem

```
resources/sprites/<slug>/
├── south.png            # frente (vira o jogador). É a REFERÊNCIA canônica do char.
├── north.png             # costas
├── east.png              # direita
├── west.png               # esquerda   (sem flip de east — Pillar 3, ver locomotion)
└── walk/
    ├── south/{0,1,2,3,...}.png   # ciclo de caminhada por direção
    ├── north/...
    ├── east/...
    └── west/...
```

Retratos/bustos de combate ficam à parte em `resources/sprites/icons-m5/retratos/`.
O jogo é **4-direcional sem flip** por design (Pillar 3); ver a memória
`project_locomotion_animacao`.

## Estado atual (pastas de personagem)

**`seu_bertoldo_caim` É PERSONAGEM** (decisão do líder, 30/08/2026): sai da lista de
pastas especiais e conta no total de personagens (aritmética na PARTE MEDIDA, seção
"Estrutura de topo").

### `personagens_inspirados/` = os HOMENAGEADOS (inspirados em pessoas reais)

Pasta canônica dos personagens **inspirados em pessoas reais** (homenagens):
- `gus` — o protagonista
- `pyotor_vance` — o pai · `yakov` — o tio
- `brunus_vetorial` — ← amigo real Bruno Vettore (só estes 4 são pessoas reais)

NÃO confundir com os NPCs comuns em `sprites/<slug>/`. A doc do tributo dos
homenageados-mestres (Faraday, Turing, Gödel, von Neumann...) vive em
`docs/design/roster-analogos/` (21 figuras).

### Gus PROTAGONISTA — `resources/sprites/personagens_inspirados/gus/` ⭐

**ATENÇÃO: o Gus NÃO fica em `sprites/gus/`.** A pasta canônica é
`sprites/personagens_inspirados/gus/`, apontada pela constante `kGusSpritesDir =
"sprites/personagens_inspirados/gus"` (header `asset_paths.hpp`). (O
`gustaf_i_tavus_vance/` é o **ancestral Gustaf I**, não o protagonista — não
confundir.) Tudo 256×256 **no arquivo em disco**. ⚠️ **O tamanho canônico e lógico
é 180×180** (decisão do líder, 30/08/2026, ver seção "Tamanho canônico vs. tamanho
no disco" acima) — este arquivo **não é regerado** para bater com ele; o ajuste é
feito em tempo de execução pelo motor gráfico do GlintFx.

```
personagens_inspirados/gus/
├── rotations/            # direções estáticas: 0_south 1_south-west 2_west
│                         #   3_north-west 4_north 5_north-east 6_east 7_south-east
├── walk/{south,north,east,west}/   # frames por direção (locomoção 4-dir), mais
│                                    #   _south_strip.png solto no topo de walk/
├── anims/                # estados de combate + idle, uma pasta por estado:
│   ├── breathing_idle/{south,north,east,west}/
│   │        ← a "RESPIRAÇÃO"/cansado. Sul gerado 23/06/2026; Norte/Leste/Oeste
│   │          gerados 23/07/2026 via API HTTP direta (/animate-with-text-v3,
│   │          first_frame = a rotação real de cada dir, animação
│   │          "winded/ofegante", antena preservada por construção). Já estão
│   │          na pasta FINAL (não há mais staging — ver parte medida), mas
│   │          `north`/`east`/`west` foram geradas em técnica de paleta enxuta
│   │          (52 a 62 cores), diferente da cor plena do `south` (12.056
│   │          cores) — ver tabela da PARTE MEDIDA acima. ⚠️ **DECISÃO DO
│   │          LÍDER, 23/12/2026, por `AskUserQuestion`:** uma técnica só
│   │          para todo o elenco, o Gus incluído: cor chapada com contorno,
│   │          com o teto de cores de `docs/art/style-guide.md` §9. O
│   │          destaque do Gus vem da cor (o laranja do cabelo e os dois
│   │          brilhos), e não da técnica. Toda imagem é aprovada pelo
│   │          líder (`docs/art/style-guide.md` §15).
│   ├── battle_idle/  cast/  attack_melee/  attack_melee_east/
│   ├── defend/  hurt_magic/  hurt_physical/  ko/  revive/
│   ├── run/  run_east/  run_west/  victory/  dragon_victory/
│   └── attack_melee_east_OLD_leftfacing/  ← LEGADO, não usar
└── (raiz) gus_conceito.png (HD 1844×2304, NÃO-sprite) · gus_front_pixel.png ·
          gus_front_pixel_quant.png · retrato_gus_3q.png
```

**ANTENA DE UM LADO SÓ = ZERO FLIP (Pillar 3).** O aparato do Gus é assimétrico
(antena de um lado). NUNCA espelhar east↔west nem derivar uma direção por flip —
cada direção tem arte própria com a antena no lado certo. Vale pra todo o elenco,
mas é crítico no Gus.

### Party jogável — locomoção COMPLETA (4 dir + walk)

Estes 6 têm ciclo de caminhada pronto no top-level de `resources/sprites/`
(o Gus, à parte, também tem — ver bloco ⭐ acima):

| slug | dim (arquivo no disco) | nota |
|---|---|---|
| `caua_volt` | 180×180 | **ATIVA — o Cauã do jogo**, desde a reversão do líder em 08/08/2026 — leia a nota abaixo |
| `iara_lumen` | 180×180 | Infiltradora |
| `bento_requiem` | **256×256 nas direções e em `anims/`; 180×180 em `walk/`** | Tanque. ⚠️ **Pasta mista** (ver PARTE MEDIDA) — o `walk/` já está no canônico, o resto não. Não regerar: o ajuste do resto é do motor gráfico do GlintFx em tempo de execução. |
| `linda_siren` | 180×180 | Crowd Control |
| `dante_grid` | 180×180 | TRAIDOR |
| `jaci_proxy` | 180×180 | Healer |

Nenhum dos 6 tem `anims/` preenchido hoje, exceto `bento_requiem`; a contagem de
quadros de `walk/` e de `anims/` de cada um está no inventário automático da PARTE
MEDIDA.

### Cauã Volt — reversão de 08/08/2026 (decisão do líder)

Em 2026-08-06, um agente moveu por engano arquivos de personagens **diferentes com o
MESMO nome** (`east.png`/`north.png`/`west.png`) para um destino plano, e a movida
sobrescreveu em silêncio os 3 arquivos de idle congelado (68×68) da pasta antiga
`caua_volt/`. Nunca estiveram no git (a política era "sprite = disco local", texto
já corrigido acima), então não havia como recuperá-los ali. Como contorno
temporário, o projeto anterior passou a apontar `kCauaSpritesDir` para uma pasta
nova, `caua_volt_cyan_v2/` (180×180).

**Em 2026-08-08 o líder recuperou os 3 arquivos perdidos e o `walk/` completo (24
quadros) de uma cópia própria, e decidiu reverter `kCauaSpritesDir` + `caua_layout()`
de volta para `caua_volt/`** (commit `840479e` do projeto anterior,
`gusworld_legacy`, verbatim: *"O Caua Volt volta a usar a arte recuperada em
caua_volt/ [...] Os 24 quadros de walk/ de caua_volt_cyan_v2/ saem do git por
decisao dele"*). A pasta `caua_volt_cyan_v2/` foi descartada por essa decisão e
**não existe neste projeto** — nunca esteve no disco nem no histórico deste
repositório.

- **`kCauaSpritesDir`** (`core/asset_paths.hpp`) aponta para `sprites/caua_volt` —
  **essa** é a pasta que o Cauã do jogo usa.
- **`caua_layout()`** (`player_sprites_loader.cpp`) tem o mesmo comportamento
  gracioso do Gus: sem `anims/breathing_idle/` no disco, o idle cai no **walk f0**
  congelado de cada direção. `walk/` de `caua_volt/` é **plano**
  (`walk_<dir>_<f>.png`, sem subpasta por direção — export direto do gerador),
  suportado pelo campo de dado `SpriteLayout::walk_dir_subfolder` (não um `if` por
  personagem — lei do átomo, ADR-020).
- **`caua_volt/` é a pasta ATIVA**: os arquivos no disco (as 4 direções soltas e os
  quadros de `walk/`, contados no inventário automático da PARTE MEDIDA) são os
  recuperados pelo líder em 08/08/2026, medidos por
  `identify` em 180×180, `PaletteAlpha`, 34 a 53 cores conforme o quadro — já
  satisfazem o tamanho canônico de 180×180 (decisão do líder, 30/08/2026) **sem
  nenhuma regeração**.

### Geração 2026-07-23 (party completa + Gus breathing)

Os 6 companheiros **deveriam** ganhar o conjunto de anims do Gus via API HTTP
direta (`animate-with-text-v3`, `no_background`, referência = o sprite direcional
real de cada um) — mas **a parte medida confirma que só o `bento_requiem` recebeu
o lote**; `caua_volt`, `iara_lumen`, `linda_siren`, `dante_grid` e
`jaci_proxy` têm `anims/` vazio. **Não existe** a pasta de staging
`_<anim>_STAGING_2026-07-23/` — nem para o Bento, nem para nenhum outro. O Gus
recebeu, no mesmo período, o
`breathing_idle` de Norte/Leste/Oeste (ver bloco ⭐ acima), já na pasta final.

O **Gus protagonista** tem a árvore mais completa de todas (ver bloco ⭐ acima:
rotações + walk 4-dir + estados de anim, incluindo agora `breathing_idle` nas
4 direções). O que falta nele hoje é o resto do elenco: os 6 companheiros ainda não
receberam o pacote de `anims/` que essa geração pretendia entregar, exceto o
Bento.

### `models_frente/`

Existe, com arquivos rastreados (ver PARTE MEDIDA). **O papel dela não está
decidido aqui** — só o conteúdo é descrito.

### Personagens com 4 direções estáticas, SEM walk

A maioria do elenco de mundo/NPCs: 180×180, `south/north/east/west.png`, zero
walk. A maior parte deles tem exatamente esses 4 arquivos; os que divergem estão
na PARTE MEDIDA, "Estrutura de topo": os que aguardam geração (só
`_concept_front.png`), `otelo_pancha` (conceito + 4 direções) e `patch_zero` (com
diagonais). Ex.:
`seu_bertoldo_caim` (o NPC do M7), a família Chevalier, os Ferraz, `patch_zero`,
`sterling`/antagonistas, etc. Lista completa: `ls -d resources/sprites/*/`.

### Pastas especiais (não são um personagem 1:1)

- `icons-m5/`: retratos de combate + ícones (PNGs, inclui
  `retratos/retrato_gus_*`, mais `REVISAO.html`).
- `personagens_inspirados/` — arte-conceito HD de referência (ex.
  `gus/gus_conceito.png` 1844×2304 — HD, NÃO é sprite de jogo).
- `world/` — cenário dos Distritos Inferiores.
- `models_frente/` — papel ainda não documentado (ver acima).
- `prospero_vance/`: não há pasta em `resources/sprites/` (medido em 23/12/2026). Personagem canônico (`CHARS.md`,
  ancestral direto da família Vance, histórico da Era 1 — ver `### prospero_vance/`
  acima). Um dos prompts de `resources/prompts_images/feitos/` ainda
  sem sprite gerado.

## Como gerar o que falta (PixelLab, pipeline canônica)

**RITUAL OBRIGATÓRIO de 5 passos (líder 2026-07-23, memória
`feedback_ritual_geracao_sprite`):**
1. **Buscar NESTE mapa** (nunca sair procurando no disco). 2. **Buscar referência**
aprovada do personagem (é o insumo; trava identidade+antena, ZERO flip).
3. **Gerar** via PixelLab, pasta nova para variante/regen. 4. **Baixar** os PNGs
pra `resources/sprites/<slug>/` (sem isso ficam invisíveis pro jogo).
5. **Atualizar ESTE mapa** com o que foi gerado. O mapa alimenta a geração
(passo 1) e a geração alimenta o mapa (passo 5) — nunca envelhece.

Detalhe da ferramenta em `reference_pixellab_mcp` (memória). Resumo:

1. **Referência → 8 direções:** `create_character` **mode="v3"** +
   `reference_image_base64` = o `south.png` aprovado (≤256px, ~6KB de base64, cabe
   na tool call). Rotaciona AQUELE sprite exato, travando identidade + estilo (o
   ciano do Cauã, o aparato do Gus). v3 sempre entrega 8 direções; o jogo usa só as
   4 cardeais (GW-26), e as 4 diagonais extras não entram no jogo sem decisão do líder.
2. **Walk:** `animate_character` (template `walk`/`walking-*`, 1 ger/dir, ou v3
   custom) sobre o char criado.
3. **Baixar SEMPRE os PNGs** pro `resources/sprites/<slug>/` (regra
   `feedback_pixellab_sempre_baixar_pngs`); conferir no disco antes de dar "feito".
4. **Nunca sobrescrever** arte aprovada — gerar em pasta nova (`<slug>_v3/`) e
   comparar antes de adotar.

Saldo/limites: Tier 1, 2000 gerações/ciclo, máx 8 jobs concorrentes; `get_balance`
e `list_*` não gastam.

## Props e lore → outro mapa

Props, cartas, símbolos e arte de lore vivem em `resources/images/` e têm mapa
próprio: [`props-inventory.md`](props-inventory.md). Aqui é só personagem-sprite.

## Conceitos de personagem aguardando geração

**Personagens** com pasta criada e só o conceito HD dentro, como
`sprites/<slug>/_concept_front.png` (a referência de geração), confirmado pela
varredura da PARTE MEDIDA (as pastas com exatamente 1 arquivo, esse arquivo).
Falta GERAR os sprites de jogo a partir dele (`generate-8-rotations-v3` +
`no_background` → 4 direções; anims depois conforme o papel). Fila atrás da
geração da party (limite de taxa):

`anaximandro_vyrcatrix`, `anhuera_vanderbist`, `cassiano_vorto`, `yara_ducourt`,
`anselmo_boroshova_vance`, `mariana_vanderbist`, `heliaco_vyr` — cada um com
`_concept_front.png`, zero sprite ainda.

**Conteúdo cifrado (GW-25 e GW-42):** a lista de arte dele fica na área cifrada, e
aqui vai só o caminho: `docs/narrative/deep/stinger/post-credits-deep.md`, §8.
