# Style Guide — GusWorld

**Visual vigente: 2D pixel-art via PixelLab** (pivô 3D→2D, ver CLAUDE.md).

> As diretrizes de ARTE deste doc que são **agnósticas de dimensão** (paleta, HSL, shape language, color script, semiótica de silhueta) continuam canônicas. Peças da spec 2D detalhada já decididas pelo líder: o **tamanho canônico do sprite** (§8, 30/08/2026), a **tela-base de 1920x1080** (§8, 23/12/2026), **uma técnica só para todo o elenco** (§9, 23/12/2026), o **número de desenhos por papel** (a escada enxuta de `docs/design/mecanicas/animation-plan.md`, 23/12/2026) e as **quatro direções** (GW-26). O orçamento de créditos PixelLab segue **decisão pendente do criador supremo**.

Solo G1 indie, engine própria C++23 sobre GlintFx, **2D pixel-art estilizado via pipeline PixelLab** (não mais 3D). Documento vivo. Toda decisão visual valida contra `docs/design/pillars.md`.

**Interface:** este guia governa a arte de MUNDO; a interface da bancada e do mercado (UI Kit do Claude Design) está descrita em [`ui-kit-claude-design.md`](ui-kit-claude-design.md).

**Spec mestre de personagem:** `docs/specs/character-spec-gus.md` (canônica — traços de identidade vigentes; a spec de mesh 3D antiga foi removida do arquivo). Sheet de produção: `docs/art/characters/gus.md`.

---

## 1. Vision statement

GusWorld é **pixel-art estilizado** (pipeline PixelLab): silhuetas legíveis em poucos pixels, paleta restrita deliberada, cor saturada como foco de leitura. Duas paletas opostas (cidade neon ciano/magenta × floresta biolúmen verde/violeta) que nunca se misturam por preguiça — essa regra continua valendo em pixel art tanto quanto valia em 3D. O laranja vivo do cabelo do Gus é só dele: nenhum cenário nem outro personagem usa essa faixa, e o cenário quente usa ferrugem escura e âmbar apagado (§4.3).

## 2. Referências canônicas

Três âncoras de pixel art, por decisão do líder de 23/12/2026, por `AskUserQuestion`, verbatim *"Trocar (Recomendado)"*:

| Ref | Por que importa |
|---|---|
| **CrossCode** (Radical Fish Games, 2018) | Grade quadrada vista de cima, ficção científica, muita coisa na tela e tudo legível |
| **Eastward** (Pixpil, 2021) | Cidade decadente, com luz e cor fortes sobre desenho de pontos |
| **Sea of Stars** (Sabotage Studio, 2023) | Cor e luz mudando por área |

**Hyper Light Drifter** (Heart Machine, 2016) fica só como referência de paleta com neon.

Anti-ref: Genshin (PBR + anime AAA, fora de orçamento); Octopath Traveler (HD-2D — sprites 2D compostos sobre ambiente 3D, com câmera de profundidade variável e desfoque tipo diorama/tilt-shift pra dar sensação de espaço). GusWorld não tem ambiente 3D em runtime, e a câmera é 3/4 fixa, sem giro nem órbita, sobre grade quadrada sem eixo de altura — não há profundidade nem plano de foco variável para esse efeito operar. (Decisão do líder, 06/09/2026.)

## 3. Pillars visuais

1. **Cor chapada + contorno.** Uma técnica só para todo o elenco, o Gus incluído: cor chapada com contorno e teto de cores por personagem (§9), sem segundo desenho por imagem para a luz (§5) (decisões do líder de 23/12/2026). Segue pendente o estilo de dithering.
2. **Proporção SD 1:1:1 com extremidades ectomorfas.** — **Pendência de spec 2D.** O conceito de proporção "chibi/SD, cabeça grande, extremidades esguias, NÃO chibi inflado" é agnóstico de dimensão e continua valendo como diretriz de silhueta — mas a formulação exata em pixels (altura do sprite, proporção cabeça/corpo em pixel-grid) é decisão pendente.
3. **Silhueta primeiro.** Cada personagem/inimigo passa silhouette test antes de detalhe. (Método de teste em 2D — quantos ângulos/direções — ver §7, também pendente na parte de execução.)
4. **Duas paletas, zero ambiguidade.** Cidade e Selve são personagens opostos. Transição é set-piece. Vigente, agnóstico.
5. **Protagonista é foco saturado.** Gus carrega o único laranja vivo (`#FF6B1A`), numa faixa reservada a ele (§4.3); o cenário quente usa ferrugem escura e âmbar apagado. Vigente, agnóstico.
6. **UI rúnica diegética.** HUD/menus são projeções dos óculos táticos — não overlay 2D abstrato. Vigente (a UI é co-own com `ux-ui-designer` via glintfx).

## 4. Paletas

Vigente para a paleta de City (§4.1), a de Selve (§4.2) e a do Gus (§4.3): hex/HSL são agnósticos de dimensão e continuam a paleta canônica pro pixel art.

Esta seção se reescreve pela decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 29, "Regra do mapa vence"): **uma paleta por área**, agrupadas nas **oito famílias de cenário** de `docs/design/pillars.md` (Pillar 5), e **oito ambientes sonoros** com variação por área. A regra de mistura entre cidade e floresta é a de `docs/design/mundo-topologia.md` §7, resumida em §4.4. As famílias e os ambientes sonoros são contados em 8 (Fibonacci).

### 4.1 GusWorld City (megacidade ciber-gótica)

Noite perpétua. Concreto-azulado, neon ciano/magenta, sombras profundas. Saturação **alta nos lights, baixíssima nos midtones**.

| Slot | Hex | HSL | Uso |
|---|---|---|---|
| BG deep | `#0A0E1A` | 224° 43% 7% | Céu, sombra profunda |
| BG mid | `#1B2238` | 224° 35% 17% | Concreto, fachadas |
| BG light | `#3A4566` | 224° 27% 32% | Midtone, plano médio |
| Neutral warm | `#6B6F7A` | 218° 6% 45% | Pedra, asfalto seco |
| Accent cyan | `#22D3EE` | 187° 85% 53% | Neon principal, holograma |
| Accent magenta | `#E11D74` | 330° 78% 50% | Neon perigo, corporativo hostil |
| Accent violet | `#7C3AED` | 263° 83% 58% | Acento secundário, mistério |
| Hot signal | `#FACC15` | 49° 95% 53% | UI crítica, alerta |

**Contraste medido (WCAG 2.1, 23/12/2026):** BG deep × Accent cyan = 10,6:1 (AAA). Gus laranja `#FF6B1A` contra BG mid = 5,5:1 (AA). Daltonismo: cyan/magenta funcionam em protanopia/deuteranopia; testar com filtro Coblis.

### 4.2 Selve Sombria (floresta tecnorgânica)

Biolúmen vegetal, fractais visíveis, gótico-matemático. **Verde-azulado dominante + violeta de bioluminescência**. Saturação média, value baixo.

| Slot | Hex | HSL | Uso |
|---|---|---|---|
| BG deep | `#0D1410` | 138° 22% 6% | Sombra de copa, abismo |
| BG mid | `#1A2E26` | 161° 28% 14% | Folhagem média, tronco |
| BG light | `#2E5447` | 158° 29% 25% | Folhagem iluminada, musgo |
| Neutral cold | `#4A5D58` | 165° 11% 33% | Pedra, casca seca |
| Biolumen green | `#34D399` | 158° 64% 52% | Fungo, seiva, sinal vivo |
| Biolumen violet | `#A78BFA` | 254° 92% 76% | Esporo, fauna noctívaga |
| Anomaly red | `#F43F5E` | 350° 89% 60% | Vírus, bug, corrupção: o vermelho do erro (§4.6) |
| Fractal cyan | `#67E8F9` | 187° 92% 69% | Padrão matemático revelado |

**Contraste medido (WCAG 2.1, 23/12/2026):** Anomaly red × BG mid = 3,9:1, que serve só a texto grande e ícone; texto comum em Anomaly red vai sobre o BG deep da Selve (5,1:1). Biolumen green é o "neon ciano da Selve" — equivalente funcional, paleta oposta.

### 4.3 Gus (constante cross-bioma)

| Slot | Hex | Uso |
|---|---|---|
| Cabelo ruivo | `#FF6B1A` | Laranja vivo reservado ao Gus: nenhum cenário nem outro personagem usa a faixa dele. Sempre destaque. |
| Pele alva | `#F5E6D8` | Quase off-white quente |
| Aparelho dental | `#C0D8E8` | Grafeno-tântalo, levemente azulado |
| Óculos lentes | `#22D3EE` | Lentes ativas (mesmo cyan da cidade — link visual ao "modo scan") |
| Roupa principal | `#2B3A55` | Azul-escuro pra contraste com cabelo |
| Tavus-Drive glow | `#A78BFA` | Violeta — link visual à magia/Selve |

**Regra-ouro:** Gus é o único objeto da cena com **laranja vivo** na faixa do cabelo + **dois neons simultâneos** (cyan óculos + violeta drive). Inimigos podem ter UM neon. O cenário não usa a faixa do laranja do Gus, e o cenário quente usa ferrugem escura e âmbar apagado (decisão do líder de 23/12/2026). **Pendência:** os limites da faixa reservada ainda não foram fixados.

### 4.4 Regra de mistura entre famílias (reescreve a regra de não misturar)

A regra antiga, "cidade e Selve nunca se misturam até o ato 3", sai desta seção. Vale a regra do mapa (decisão de 07/12/2026, linha 29), que está em `docs/design/mundo-topologia.md` §7:

- **Fronteira (Orla Recursiva):** mostra a mistura de cidade e floresta sempre. Ela muda com a profundidade: começa construída e vai ficando natural conforme o jogador desce (`mundo-topologia.md` §4). É a única área de transição.
- **Fusão plena de paletas:** só no clímax final, na Selve Profunda (decisão do líder de 23/12/2026).
- **Demais áreas:** uma paleta limpa, sem híbrido espalhado. Mistura visual de cidade com Selve fora da fronteira e do clímax é reprovada.
- **Exceção permitida (Catedrais de Silício):** as Catedrais de Silício podem misturar cidade e Selve, como mais uma exceção permitida (decisão do líder de 24/12/2026).
- **Gus:** a paleta de §4.3 vale em todas as áreas, sem mudança por família.

### 4.5 Famílias de cenário, ambientes sonoros e pendências

| # | Família (setting de Pillar 5) | Áreas do mundo (`mundo-topologia.md` §2 e §7) | Paleta | Ambiente sonoro |
|---|---|---|---|---|
| 1 | GusWorld City | Distritos Inferiores, Núcleo Metropolitano (fora a Cúpula Sterling e as torres em volta, da família 8) | §4.1 (vigente para a família; variação por área: decisão pendente do líder) | Relógio da Praça |
| 2 | Catedrais de Neo-Sylvania | Catedrais Neo-Sylvania | amostra do diretor de arte, a aprovar pelo líder | Nave dos Cronômetros |
| 3 | Dutos Infernais | Dutos Infernais | amostra do diretor de arte, a aprovar pelo líder | Respiração do Duto |
| 4 | Periferia Industrial | Periferia, Ferrovelhos, Montadora Confluência | amostra do diretor de arte, a aprovar pelo líder | Solda e Gerador |
| 5 | Setor Mirage | Setor Mirage | amostra do diretor de arte, a aprovar pelo líder | Vitrine |
| 6 | Zona do Silêncio | Zona do Silêncio, Área faraday | amostra do diretor de arte, a aprovar pelo líder | Três Metros |
| 7 | Selve Sombria | Selve Sombria; Selve Profunda | §4.2 (vigente para a família) | Chuva que Conta (na Selve Profunda, a variação funda) |
| 8 | Catedrais de Silício + Cúpula Sterling | Núcleo Metropolitano: a Cúpula Sterling e as torres em volta, segunda paleta do Núcleo | amostra do diretor de arte, a aprovar pelo líder | Ar Limpo |

**Decisões do líder de 23/12/2026:** a Orla Recursiva não tem família própria e é a mistura das famílias 1 e 7 (§4.4); a Montadora Confluência entra na família 4, a Área faraday na 6, a Selve Profunda na 7 e a família 8 no Núcleo Metropolitano. As paletas das famílias 2 a 6 e 8 saem de amostras do diretor de arte, uma imagem por família com a variação de cada área, e o líder aprova uma por uma.

**Ambientes sonoros:** um por família, com variação por área, conforme a decisão de 07/12/2026. Os oito, com nome e desenho, foram aprovados pelo líder em 23/12/2026, e o desenho de cada um (o que soa sempre, o que soa de vez em quando e o silêncio dele) está em `docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §4. Na Orla Recursiva, o som mistura o 1 e o 7, como a paleta (§4.4).

### 4.6 Os dois vermelhos

Decisão do líder de 23/12/2026: o jogo tem dois vermelhos, cada um com nome e papel, e nunca um no papel do outro.

| Vermelho | Tom | Papel |
|---|---|---|
| Vermelho do dragão | `#D13C24`, quente, cor de brasa, vizinho do laranja do Gus | a marca do dragão e o dragão dentro do jogo |
| Vermelho do erro | frio e rosado: o Anomaly red `#F43F5E` (§4.2) | erro, anomalia, vírus e corrupção, e o laser do vilão |

A marca muda pouco de tom. **Hex escolhido pelo líder em 24/12/2026:** o vermelho do dragão é `#D13C24`, do mock B ("Brasa"), entre os três mocks mostrados no Firefox.

**Exceção registrada (decisão do líder de 26/12/2026, 12:51):** o desenho do Diário usa um terceiro tom de vermelho, permitido como exceção à regra dos dois vermelhos. A exceção vale para esse desenho; nos demais desenhos do jogo, os dois vermelhos da tabela seguem como regra.

## 5. Lighting bible

**Quem ilumina é o GlintFx (decisão do líder de 23/12/2026).** A luz sai do motor, em tempo de execução, sobre a imagem comum: nenhuma imagem leva segundo desenho para a luz, como mapa de relevo (normal map), e a arte não depende de desenho novo para a luz funcionar. A sombra no chão e a luz com volume sobre o sprite estão na §13.

**Pendência de spec 2D:** como o jogo comunica "mood" por cena com essa luz — paleta por hora do dia? tom de cor do GlintFx sobre a cena? Decisão do líder, não assumida aqui. O **mapa emocional por ato** (§6, abaixo) continua vigente independente da resposta técnica.

## 6. Color script (3 atos)

Vigente, agnóstico de dimensão.

| Ato | Setting dominante | Paleta dominante | Accent emocional | Arco |
|---|---|---|---|---|
| **Ato 1 — Distritos Inferiores** | Cidade (90%) | City BG mid + neon cyan | Magenta cresce no fim do ato | Isolamento → descoberta. Saturação cresce devagar. |
| **Ato 2 — Selve Sombria** | Selve (80%) + flashbacks cidade (20%) | Selve BG + biolumen green | Violeta dominante, anomaly red pontual | Curiosidade → vertigem matemática. Maior contraste de value do jogo. |
| **Ato 3 — Catedrais de Silício** | Convergência (50/50) | Mix deliberado: city + selve em mesma cena (corrupção) | Anomaly red + hot signal yellow | Crise → resolução. A fusão plena das duas paletas, o ponto temático do jogo, fica no clímax final, na Selve Profunda (§4.4). |

**Regra dura:** a mistura de paletas segue a §4.4: sempre na fronteira (Orla Recursiva), plena só no clímax final, e nenhuma nas demais áreas.

## 7. Silhouette rules

- **Silhouette test obrigatório:** screenshot da cena em preto puro contra BG branco. Protagonista, inimigo e objetivo identificáveis em 3s. Vigente.
- **Character read multi-direcional:** **Direções: decididas pela GW-26 (12/09/2026).** Quatro direções cardeais desenhadas à mão, sem espelhar uma na outra; no deslocamento diagonal, o jogo mostra a cardeal mais próxima do vetor.
- **Gus:** triângulo invertido (cabelo asimétrico dominando **quadrante superior DIREITO** + ombros do sobretudo + base estreita das pernas finas). Aparelho ortodôntico visível mesmo em silhueta lateral (mandíbula com "linha" extra). Tavus-Drive saliente no antebraço ESQUERDO. Traços de identidade — vigentes, agnósticos de dimensão. Sheet completo: `docs/art/characters/gus.md`.
- **Inimigos cidade:** ângulos agudos, simetria quebrada (corporativo = uncanny). Triangular shape language. Vigente.
- **Inimigos Selve:** fractal/orgânico, ramificação em razão recorrente visível. Curvas com pontas (cipó + espinho). Vigente.
- **NPCs amigáveis:** silhueta arredondada, simetria estável. Quadrado/círculo dominante. Vigente.
- **Figure/ground:** char sempre 2+ steps de value acima ou abaixo do BG imediato. Sem char ocupando o midtone do bioma. Vigente.
- **Regra de chão (decisão do líder de 23/12/2026):** onde se anda, o chão usa o tom médio ou claro da área; o escuro profundo fica para parede, vão e fundo. Somada à sombra do motor nos pés, separa o corpo do personagem sem mexer em personagem. **Pendência:** quais tons de cada área contam como médio ou claro sai de amostras por área, validadas pelo `accessibility-specialist`.

## 8. Target poly budget

**Resolução do sprite: DECIDIDO em 30/08/2026, pelo líder, por `AskUserQuestion`.** Tamanho canônico **180×180 para todo o elenco**, sem diferenciação por tier (hero/NPC/inimigo/boss/prop compartilham a mesma resolução lógica). Verbatim dele: *"todos 180, mas deixa para mudar o tamanho no glintfx, com o motor grafico, nao precisa regenerar"*. Os assets que hoje estão em 256×256 no disco (o Gus e parte do elenco, ver `docs/art/sprites-inventory.md`) **não são regerados**: o ajuste de tamanho é responsabilidade da camada de apresentação, em tempo de execução, pelo motor gráfico do GlintFx — não do pipeline de geração PixelLab. Isto abre uma exigência nova ao GlintFx, registrada no `TODO.md` (item `P4`); o pedido só vai ao bus quando `present/` esbarrar de fato na falta (GW-07).

**Tela-base: DECIDIDO em 23/12/2026, pelo líder, por `AskUserQuestion`, verbatim *"1920x1080"*.** A tela-base do jogo é **1920x1080**, e o sprite segue em 180×180. Em monitor do tamanho da tela-base ou maior, o jogo usa o maior múltiplo inteiro que cabe, centrado, com moldura desenhada no tema, e oferece a opção de esticar para preencher (regra das telas em `docs/design/mecanicas/battle-screen.md`, D1). O tamanho da letra nessa tela está em `docs/design/pillars.md` (Pilar 4, seção "Acessibilidade").

**Número de desenhos por papel:** a escada enxuta de `docs/design/mecanicas/animation-plan.md` (decisão do líder de 23/12/2026).

**Pendência de spec 2D, ainda em aberto:** tamanho de atlas/spritesheet; orçamento de créditos PixelLab por asset. Decisão do líder, não assumida aqui.

## 9. Texture strategy

**Uma técnica só para todo o elenco: DECIDIDO em 23/12/2026, pelo líder, por `AskUserQuestion`, verbatim *"Uma só (Recomendado)"*.** Todos os personagens, o Gus incluído, em cor chapada com contorno, com teto de 34 cores por personagem e de 55 para o Gus. O destaque do Gus vem da cor, e não da técnica: o laranja do cabelo (§4.3) e os dois brilhos, o cyan dos óculos e o violeta do Tavus-Drive, continuam só dele. Nenhuma imagem leva segundo desenho para a luz (§5).

**Pendência de spec 2D, ainda em aberto:** estilo de dithering. Decisão do líder.

## 10. Shader strategy

**Pendência de spec 2D:** quais efeitos da lista antiga ainda são necessários e como viram efeitos 2D (ex.: glitch/anomalia e holograma provavelmente seguem como shader screen-space no glintfx sobre o sprite; outline pode já vir do próprio PixelLab). Escopo a decidir pelo líder — nada assumido aqui.

## 11. VFX language

A linguagem de cor/forma/movimento por família é **agnóstica de dimensão** e continua vigente. A implementação (partículas 3D vs. spritesheet de frames 2D) é **pendente** e não foi decidida aqui.

**Efeito à parte (decisão do líder de 23/12/2026):** o personagem é desenhado limpo, parado, andando e lutando; raio, onda, magia e todo efeito são peças à parte, postas por cima pelo motor. Um mesmo efeito serve a vários personagens e obedece à opção de reduzir clarões (`docs/design/pillars.md`, Pilar 4, seção "Acessibilidade").

### 11.1 Rúnico / Holográfico (combat, UI)
- Cor: cyan `#22D3EE` + violeta `#A78BFA`.
- Forma: glyphs geométricos (hexágono, octógono, linhas retas), scanline horizontal, fresnel borda.
- Tipografia VFX: monospace fictícia (estilo `C-Arcane`), caracteres glitching.
- Movimento: snap a grid (steps discretos), nunca interpolado suave.
- Uso: cartas, alvos do Vetor do Gambito, projeções dos óculos, menus.

### 11.2 Biolúmen (Selve, magia natural)
- Cor: verde `#34D399` + violeta `#A78BFA`.
- Forma: partículas orgânicas, trilhas curvas, fractal recorrente.
- Movimento: senoidal, lento, breathing.
- Uso: plantas reagindo a Gus, fauna passiva, magia "natural" (cartas de Raiz, Esporo).

### 11.3 Neon urbano (cidade, ambient)
- Cor: cyan + magenta + ocasional yellow `#FACC15`.
- Forma: barras retas, letreiros, faíscas elétricas.
- Movimento: flicker (oscilação rápida randomizada), buzz constante.
- Uso: ambiente da cidade, NPC corporativo, equipamento hostil.

### 11.4 Anomalia (vírus, bug)
- Cor: red `#F43F5E` + hot yellow `#FACC15`.
- Forma: glitch quadriculado, RGB split, scanline corrompida.
- Movimento: erratico, pulse irregular.
- Uso: inimigos especiais (vírus), zonas de debug-puzzle, momentos narrativos de crise.

## 12. Anti-objetivos (o que GusWorld NÃO é)

- **Não é PBR.** Zero metallic/roughness workflow. Quem propor texture realista é redirecionado. Vigente.
- **Não é cel-shaded anime 3D.** **Vigente:** paleta restrita, não anime AAA — não Genshin, não BoTW.
- **Não é fotorrealista cyberpunk.** A cidade é estilizada gótica neon, não Cyberpunk 2077. Vigente.
- **É chibi-SD canônico, NÃO realista, com tom analítico/gótico, não fofo/kawaii.** O princípio de proporção/tom é vigente; a formulação exata em pixel-grid é pendência de spec 2D (ver §3.2).
- **Não é gore.** Sangue segue `docs/design/pillars.md` (pouco em batalha, gota leve e não jato; nenhum no modo protegido). Vísceras e desmembramento seguem proibidos. Inimigos derrotados "compilam erro" + dissolvem em partículas. Vigente.
- **Não é zona-híbrida-genérica.** Cidade e Selve só se misturam na fronteira e no clímax final (§4.4). Vigente.
- **Não é HD-2D (Octopath).** Esse visual combina sprites 2D com ambiente 3D, câmera de profundidade variável e desfoque tipo diorama/tilt-shift pra dar sensação de espaço. GusWorld não tem ambiente 3D em runtime, e a câmera é 3/4 fixa, sem giro nem órbita, sobre grade quadrada sem eixo de altura — não há profundidade nem plano de foco variável para esse efeito operar. Vigente. (Decisão do líder, 06/09/2026.)
- **Não é open-world.** Áreas curadas, navegação limitada por região. Vigente.
- **Não é marketing visualmente diferente do jogo.** Key art final renderiza no engine + retoque mínimo. Sem bait. Vigente. A marca tem duas camadas (decisão do líder de 23/12/2026): fora do jogo (ícone, loja, vídeo), a marca do dragão pode ser lisa; dentro do jogo, ela aparece em versão de pontos, animada pelo motor. Imagem de loja e de capa mostra o jogo real, com a marca por cima. Pintura serve de ilustração de história, nunca de promessa de como o jogo é.

## 13. Don'ts visuais (checklist de rejeição em review)

- Asset com 4+ cores fora da paleta declarada → reprovado. Vigente.
- Char com silhueta indistinguível em preto → reprovado. Vigente.
- Char SEM proporção SD 1:1:1 (exceto NPCs adultos em 1:1:1.2) → **pendência de spec 2D** (ver §3.2).
- Char com cabeça redonda inflada + bracinhos curtos gordos (chibi tradicional) → reprovado. SD ectomorfo é a regra. Vigente (semiótica de forma, agnóstica).
- Texture com lighting baked (sombra desenhada) → reprovado. Vigente. **Decisão do líder, 01/09/2026: a proibição se mantém.** Sombra e luz sobre os sprites vêm do motor, em tempo de execução, nunca do desenho, e nenhuma imagem leva segundo desenho para a luz (§5). A sombra no chão já existe no GlintFx v0.12.0.2 (resposta de 22/12/2026 no barramento, thread `gusworld-sombra-de-sprite`; pedido original de 01/09/2026, `inbox/glintfx/20260901-1650-gusworld-sombra-de-sprite.md`, repositório `petrinhu/gusworld_ia_autocomm`), então o trabalho de arte que depende de sombra no chão já pode seguir. A luz com volume sobre o sprite (lado iluminado e escuro) continua esperando o GlintFx, sem data. Ressalvas: a sombra que gira pode cintilar (risco já aceito pelo líder do GlintFx), e a linha de base do recorte da folha tem de ficar na linha dos pés, porque linhas transparentes abaixo dos pés afastam a sombra.
- Mistura cidade+Selve fora da fronteira (Orla Recursiva) e do clímax final → reprovado (§4.4). Vigente.
- Outline em todos os assets (deve ser só chars + props hero) → **pendência**: o princípio ("outline seletivo, não universal") é agnóstico, mas se o PixelLab já aplica outline por padrão em todo asset, a regra pode precisar de reformulação técnica — pendente.
- VFX usando família errada (ex: rúnico cyan dentro da Selve sem motivo) → reprovado. Vigente.
- Efeito pintado dentro do personagem (raio, onda, magia), parado, andando ou lutando → reprovado: o efeito é peça à parte (§11). Vigente.
- Gus com cabelo em qualquer hex ≠ `#FF6B1A` → reprovado. Vigente.
- Gus com Tavus-Drive em antebraço direito → reprovado (canônico: antebraço ESQUERDO). Vigente.
- Gus com mechas dominando lado esquerdo → reprovado (canônico: quadrante superior DIREITO). Vigente.

## 14. Arte final: a ficha de 8 conferências

Decisão do líder de 23/12/2026: arte final é a que passa nas oito conferências abaixo, e toda imagem nova é conferida por elas (§15).

- Tamanho canônico (§8).
- Fundo transparente.
- Teto de cores (§9).
- Pés na linha de baixo do recorte, onde fica a sombra do motor (§13).
- Lado certo no nome do arquivo.
- Mesmo rosto, roupa e acessório em todos os quadros.
- Silhueta que se lê em preto (§7).
- Leitura sobre o chão da área (§7, regra de chão).

## 15. Produção de imagem

Decisões do líder de 23/12/2026:

- Toda imagem é aprovada pelo líder. Os agentes fazem tudo em volta: a lista de pedidos por lote, o texto do pedido já com o tamanho (§8) e o modelo, a conferência pela ficha de 8 conferências (§14), a medição e os nomes de arquivo.
- Na primeira fatia mede-se o tempo por imagem aprovada, e esse número vai para a revisão de plano e escopo.
- A ferramenta que já conta os arquivos de personagem, `tools/art/sprites_inventory_gen.py`, será estendida para medir o que a ficha tem de mensurável (fundo, tamanho, cores, pés) e listar o que foge, só para medir e avisar, sem bloquear nada.
- A lista de arte da primeira fatia e a ordem de produção dela estão em `docs/design/primeira-fatia-jogavel.md` §5.5.

**Conflito aberto (não resolvido aqui):** a decisão do líder de 23/12/2026 às 17:51 diz que só ele gera imagem, e a das 18:33 do mesmo dia põe o agente a mandar ao PixelLab as imagens que o líder salva. Quem dispara a etapa do PixelLab é decisão pendente do líder.

## 16. Bancada de arte

Decisão do líder de 23/12/2026: a bancada de arte (`ART-4`) tem duas etapas, com escopo fechado.

- **Primeira etapa:** uma prancha fixa, montada a partir de uma lista de arquivos, que responde cinco perguntas: o personagem no tamanho real da tela e ampliado por 2, 3 e 4; o personagem sobre o chão de cada área; a fila de altura do elenco ao lado de uma porta; o ciclo de andar em repetição, com a sombra do motor nos pés; e a imagem de 256 encolhida pelo motor ao lado da desenhada no tamanho certo.
- **Segunda etapa, quando o GlintFx tiver texto na tela:** trocar de quadro, de direção e de fundo, e ver em cinza e em preto. Teclado e mouse já existem no GlintFx desde a versão 0.14.0.0 (aviso do GlintFx de 23/12/2026).
- Quem abre a janela da bancada é o líder, e a bancada nunca é mostrada como progresso do jogo.

## 17. Abertura do monitor antigo

Decisão do líder de 23/12/2026: a abertura do monitor antigo mantém a ideia do Gus Dragon, o monitor como fundo do menu inicial (`F7`), e troca a técnica: uma imagem só da moldura do monitor, e o texto escrito pelo motor, letra por letra, com a fonte do jogo e vindo do catálogo de textos, o que o deixa traduzível. Espera o texto na tela do GlintFx, sem contorno (LEI ZERO).

---

## Pendências consolidadas — spec 2D detalhada (decisão do líder)

Pontos da spec 2D detalhada; os que já têm decisão do líder dizem onde ela está:

1. Formulação em pixel-grid da proporção "chibi/SD": a altura do canvas do sprite está fixada em 180px (DECIDIDO em 30/08/2026, ver §8); a razão cabeça/corpo dentro desse canvas segue pendente.
2. Shading/outline: a técnica está DECIDIDA (cor chapada com contorno para todo o elenco, ver §9, 23/12/2026); segue pendente o que o PixelLab já resolve automaticamente vs. o que precisa de regra própria (nº de tons, estilo de dithering).
3. Nº de direções de sprite por personagem: DECIDIDO pela GW-26 (12/09/2026), quatro cardeais desenhadas à mão, sem espelhamento.
4. Abordagem de "lighting"/mood por cena em 2D: quem ilumina é o GlintFx, sobre a imagem comum, sem segundo desenho por imagem (DECIDIDO, ver §5, 23/12/2026); segue pendente como o mood por cena usa essa luz (paleta por hora-do-dia? tom de cor do glintfx sobre a cena?).
5. Orçamento de sprite: a **resolução** está DECIDIDA (180×180, canônico para todo o elenco, sem diferenciação por tier — ver §8, 30/08/2026), e o nº de desenhos por papel também (escada enxuta, `docs/design/mecanicas/animation-plan.md`, 23/12/2026); seguem pendentes tamanho de spritesheet e orçamento de créditos PixelLab por asset.
6. Profundidade de paleta por personagem: DECIDIDA (uma técnica só para todo o elenco, com teto de cores — ver §9, 23/12/2026); mapa de relevo ou outro segundo desenho por imagem não há (§5).
7. Escopo de shaders 2D remanescentes (glitch/anomalia, holograma) — quais migram pro glintfx como screen-space/sprite shader.
8. Implementação de VFX: o efeito é peça à parte, posta por cima pelo motor (DECIDIDO, ver §11, 23/12/2026); segue pendente spritesheet de frames vs. sistema de partículas 2D.

**Revisão prevista:** após a primeira fatia jogável (`docs/design/primeira-fatia-jogavel.md`): a missão de abertura, dos Distritos Inferiores aos Dutos, com o primeiro combate em dupla e sem a floresta. Atualizar paletas/budgets com dados reais de perf das áreas que a fatia mostra.

---

**Última revisão:** 2026-12-26: o terceiro vermelho do desenho do Diário entra como exceção registrada em §4.6 (decisão do líder de 26/12/2026, 12:51). Revisão anterior: 2026-12-23: os oito ambientes sonoros aprovados pelo líder entram na coluna de som da §4.5; decisões de arte do líder de 23/12/2026: as três âncoras de referência (§2), a faixa do laranja do Gus (§1, §3, §4.3), os dois vermelhos (§4.6), a luz do GlintFx sem segundo desenho (§5), a regra de chão (§7), a tela-base de 1920x1080 (§8), uma técnica só para o elenco (§9), o efeito à parte (§11, §13), a marca em duas camadas (§12), a ficha de 8 conferências (§14), a produção de imagem (§15), a bancada de arte (§16) e a abertura do monitor antigo (§17).

