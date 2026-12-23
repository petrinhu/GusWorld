# Style Guide — GusWorld

**Visual vigente: 2D pixel-art via PixelLab** (pivô 3D→2D, ver CLAUDE.md).

> As diretrizes de ARTE deste doc que são **agnósticas de dimensão** (paleta, HSL, shape language, color script, semiótica de silhueta) continuam canônicas. Duas peças da spec 2D detalhada já foram decididas pelo líder em 30/08/2026 — o **tamanho canônico do sprite** (§8) e a **profundidade de paleta por personagem** (§9). O restante da spec 2D (nº de frames/direções, orçamento de créditos PixelLab) segue **decisão pendente do criador supremo** — não foi inventada nesta atualização.

Solo G1 indie, engine própria C++23 sobre GlintFx, **2D pixel-art estilizado via pipeline PixelLab** (não mais 3D). Documento vivo. Toda decisão visual valida contra `docs/design/pillars.md`.

**Interface:** este guia governa a arte de MUNDO; a interface da bancada e do mercado (UI Kit do Claude Design) está descrita em [`ui-kit-claude-design.md`](ui-kit-claude-design.md).

**Spec mestre de personagem:** `docs/specs/character-spec-gus.md` (canônica — traços de identidade vigentes; a spec de mesh 3D antiga foi removida do arquivo). Sheet de produção: `docs/art/characters/gus.md`.

---

## 1. Vision statement

GusWorld é **pixel-art estilizado** (pipeline PixelLab): silhuetas legíveis em poucos pixels, paleta restrita deliberada, cor saturada como foco de leitura. Duas paletas opostas (cidade neon ciano/magenta × floresta biolúmen verde/violeta) que nunca se misturam por preguiça — essa regra continua valendo em pixel art tanto quanto valia em 3D. O protagonista é o único ponto quente em paisagens frias.

## 2. Referências canônicas

| Ref | Por que importa |
|---|---|
| **Sea of Stars** (Sabotage, 2023) | Pipeline solo-ish: 2D pré-renderizado com 3D leve; readability cinematográfica em ângulo fixo-ish |
| **Sable** (Shedworks, 2021) | Toon shader plano + outline ink + paleta limitada; prova que low-poly + flat color = AAA visual com solo team |
| **Death's Door** (Acid Nerve, 2021) | 3/4 view com câmera fixa-rotacional; silhueta forte; mood gótico funcional com low-poly |
| **Hyper Light Drifter** (Heart Machine, 2016) | Paleta restrita + neon accent + ambient fog; combat readability mesmo com cena densa |
| **Tunic** (Andrew Shouldice, 2022) | Isometric-ish low-poly fofo + dungeon sombria; contraste tonal entre overworld e zona perigosa |
| **The Last Night** (mockup) | Ciber-gótico neon noir; referência de city palette, NÃO de execução |

Anti-ref: Genshin (PBR + anime AAA, fora de orçamento); Octopath Traveler (HD-2D — sprites 2D compostos sobre ambiente 3D, com câmera de profundidade variável e desfoque tipo diorama/tilt-shift pra dar sensação de espaço). GusWorld não tem ambiente 3D em runtime, e a câmera é 3/4 fixa, sem giro nem órbita, sobre grade quadrada sem eixo de altura — não há profundidade nem plano de foco variável para esse efeito operar. (Decisão do líder, 06/09/2026.)

## 3. Pillars visuais

1. **Cel-shading + outline.** — **Pendência de spec 2D.** A descrição original é 3D-específica (toon shading em bandas, outline inverted-hull, normal map em indumentária). Aguarda decisão: como shading/outline funcionam em pixel-art (o próprio PixelLab já resolve boa parte disso automaticamente — estilo de dithering, contorno, nº de tons por sprite é o que falta decidir).
2. **Proporção SD 1:1:1 com extremidades ectomorfas.** — **Pendência de spec 2D.** O conceito de proporção "chibi/SD, cabeça grande, extremidades esguias, NÃO chibi inflado" é agnóstico de dimensão e continua valendo como diretriz de silhueta — mas a formulação exata em pixels (altura do sprite, proporção cabeça/corpo em pixel-grid) é decisão pendente.
3. **Silhueta primeiro.** Cada personagem/inimigo passa silhouette test antes de detalhe. (Método de teste em 2D — quantos ângulos/direções — ver §7, também pendente na parte de execução.)
4. **Duas paletas, zero ambiguidade.** Cidade e Selve são personagens opostos. Transição é set-piece. Vigente, agnóstico.
5. **Protagonista é foco saturado.** Gus carrega o único laranja vibrante (`#FF6B1A`); cenário é tudo frio. Vigente, agnóstico.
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
| Anomaly red | `#F43F5E` | 350° 89% 60% | Vírus, bug, corrupção |
| Fractal cyan | `#67E8F9` | 187° 92% 69% | Padrão matemático revelado |

**Contraste medido (WCAG 2.1, 23/12/2026):** Anomaly red × BG mid = 3,9:1, que serve só a texto grande e ícone; texto comum em Anomaly red vai sobre o BG deep da Selve (5,1:1). Biolumen green é o "neon ciano da Selve" — equivalente funcional, paleta oposta.

### 4.3 Gus (constante cross-bioma)

| Slot | Hex | Uso |
|---|---|---|
| Cabelo ruivo | `#FF6B1A` | Único laranja saturado no jogo. Sempre destaque. |
| Pele alva | `#F5E6D8` | Quase off-white quente |
| Aparelho dental | `#C0D8E8` | Grafeno-tântalo, levemente azulado |
| Óculos lentes | `#22D3EE` | Lentes ativas (mesmo cyan da cidade — link visual ao "modo scan") |
| Roupa principal | `#2B3A55` | Azul-escuro pra contraste com cabelo |
| Tavus-Drive glow | `#A78BFA` | Violeta — link visual à magia/Selve |

**Regra-ouro:** Gus é o único objeto da cena com **laranja vibrante** + **dois neons simultâneos** (cyan óculos + violeta drive). Inimigos podem ter UM neon. Cenário tem zero.

### 4.4 Regra de mistura entre famílias (reescreve a regra de não misturar)

A regra antiga, "cidade e Selve nunca se misturam até o ato 3", sai desta seção. Vale a regra do mapa (decisão de 07/12/2026, linha 29), que está em `docs/design/mundo-topologia.md` §7:

- **Fronteira (Orla Recursiva):** mostra a mistura de cidade e floresta sempre. Ela muda com a profundidade: começa construída e vai ficando natural conforme o jogador desce (`mundo-topologia.md` §4). É a única área de transição.
- **Fusão plena de paletas:** só no clímax final. Qual área é o clímax final é conflito aberto entre documentos (ver §4.5).
- **Demais áreas:** uma paleta limpa, sem híbrido espalhado. Mistura visual de cidade com Selve fora da fronteira e do clímax é reprovada.
- **Gus:** a paleta de §4.3 vale em todas as áreas, sem mudança por família.

### 4.5 Famílias de cenário, ambientes sonoros e pendências

| # | Família (setting de Pillar 5) | Áreas do mundo (`mundo-topologia.md` §2 e §7) | Paleta | Ambiente sonoro |
|---|---|---|---|---|
| 1 | GusWorld City | Distritos Inferiores, Núcleo Metropolitano | §4.1 (vigente para a família; variação por área: decisão pendente do líder) | a definir, pelo `audio-designer-composer` |
| 2 | Catedrais de Neo-Sylvania | Catedrais Neo-Sylvania | decisão pendente do líder (hex/HSL) | a definir |
| 3 | Dutos Infernais | Dutos Infernais | decisão pendente do líder (hex/HSL) | a definir |
| 4 | Periferia Industrial | Periferia, Ferrovelhos | decisão pendente do líder (hex/HSL) | a definir |
| 5 | Setor Mirage | Setor Mirage | decisão pendente do líder (hex/HSL) | a definir |
| 6 | Zona do Silêncio | Zona do Silêncio | decisão pendente do líder (hex/HSL) | a definir |
| 7 | Selve Sombria | Selve Sombria; Selve Profunda (a confirmar) | §4.2 (vigente para a família) | a definir |
| 8 | Catedrais de Silício + Cúpula Sterling | sem área correspondente nas 13 de `mundo-topologia.md` (ver conflito) | decisão pendente do líder (hex/HSL) | a definir |

**Sem família definida (decisão pendente do líder):** Orla Recursiva (transição entre 1 e 7, a confirmar), Montadora Confluência e Área faraday.

**Ambientes sonoros:** um por família, com variação por área, conforme a decisão de 07/12/2026. Os nomes e o desenho sonoro saem do `audio-designer-composer`. A âncora de cada família, por ora, é a identidade-síntese de `pillars.md` Pillar 5 (por exemplo, acústica reverberante solene nas Catedrais; silêncio gótico e ruído branco na Zona do Silêncio).

**Conflitos abertos (não resolvidos aqui):**
- Clímax final: `decisoes-do-lider.md` linha 29 fala em "clímax final"; `pillars.md` Pillar 5 põe o ato 3 nas Catedrais de Silício; `mundo-topologia.md` §7 põe a fusão plena na Selve Profunda. Decisão pendente do líder.
- Ato 3 nesta seção (§6) é "Catedrais de Silício", e `mundo-topologia.md` §2 tem as Catedrais Neo-Sylvania como área de Selve, tier 4. São duas famílias diferentes (2 e 8).

## 5. Lighting bible

**Seção apagada sob a GW-24.** A seção original descrevia luz direcional/ambiente/fog em termos de engine 3D (`OmniLight3D`, `SDFGI`, `WorldEnvironment` fog volumétrico) — não se aplica a sprites pixel-art, onde luz/sombra normalmente é pintada/baked no próprio sprite ou aplicada via overlay de color-grading 2D.

**Pendência de spec 2D:** como o jogo comunica "mood" por cena em pixel art — paleta-por-hora-do-dia? overlay de cor no glintfx (screen-space tint)? sprite variants pré-pintados por bioma? Decisão do líder, não assumida aqui. O **mapa emocional por ato** (§6, abaixo) continua vigente independente da resposta técnica.

## 6. Color script (3 atos)

Vigente, agnóstico de dimensão.

| Ato | Setting dominante | Paleta dominante | Accent emocional | Arco |
|---|---|---|---|---|
| **Ato 1 — Distritos Inferiores** | Cidade (90%) | City BG mid + neon cyan | Magenta cresce no fim do ato | Isolamento → descoberta. Saturação cresce devagar. |
| **Ato 2 — Selve Sombria** | Selve (80%) + flashbacks cidade (20%) | Selve BG + biolumen green | Violeta dominante, anomaly red pontual | Curiosidade → vertigem matemática. Maior contraste de value do jogo. |
| **Ato 3 — Catedrais de Silício** | Convergência (50/50) | Mix deliberado: city + selve em mesma cena (corrupção) | Anomaly red + hot signal yellow | Crise → resolução. Única cena de fusão plena das duas paletas (fora dela, a mistura só aparece na fronteira, §4.4) — é o ponto temático do jogo. |

**Regra dura:** a mistura de paletas segue a §4.4: sempre na fronteira (Orla Recursiva), plena só no clímax final, e nenhuma nas demais áreas.

## 7. Silhouette rules

- **Silhouette test obrigatório:** screenshot da cena em preto puro contra BG branco. Protagonista, inimigo e objetivo identificáveis em 3s. Vigente.
- **Character read multi-direcional:** a regra antiga exigia silhueta em 8 ângulos e teste em turntable 3D; foi **apagada sob a GW-24**, por ser regra de pipeline 3D num jogo 2D pixel-art (GW-02). **Direções: decididas pela GW-26 (12/09/2026).** Quatro direções cardeais desenhadas à mão, sem espelhar uma na outra; no deslocamento diagonal, o jogo mostra a cardeal mais próxima do vetor.
- **Gus:** triângulo invertido (cabelo asimétrico dominando **quadrante superior DIREITO** + ombros do sobretudo + base estreita das pernas finas). Aparelho ortodôntico visível mesmo em silhueta lateral (mandíbula com "linha" extra). Tavus-Drive saliente no pulso ESQUERDO. Traços de identidade — vigentes, agnósticos de dimensão. Sheet completo: `docs/art/characters/gus.md`.
- **Inimigos cidade:** ângulos agudos, simetria quebrada (corporativo = uncanny). Triangular shape language. Vigente.
- **Inimigos Selve:** fractal/orgânico, ramificação em razão recorrente visível. Curvas com pontas (cipó + espinho). Vigente.
- **NPCs amigáveis:** silhueta arredondada, simetria estável. Quadrado/círculo dominante. Vigente.
- **Figure/ground:** char sempre 2+ steps de value acima ou abaixo do BG imediato. Sem char ocupando o midtone do bioma. Vigente.

## 8. Target poly budget

**Seção apagada sob a GW-24.** Poly budget (tris/texture/material slots) é conceito 3D puro — não existe em pixel-art.

**Resolução do sprite: DECIDIDO em 30/08/2026, pelo líder, por `AskUserQuestion`.** Tamanho canônico **180×180 para todo o elenco**, sem diferenciação por tier (hero/NPC/inimigo/boss/prop compartilham a mesma resolução lógica). Verbatim dele: *"todos 180, mas deixa para mudar o tamanho no glintfx, com o motor grafico, nao precisa regenerar"*. Os assets que hoje estão em 256×256 no disco (o Gus e parte do elenco, ver `docs/art/sprites-inventory.md`) **não são regerados**: o ajuste de tamanho é responsabilidade da camada de apresentação, em tempo de execução, pelo motor gráfico do GlintFx — não do pipeline de geração PixelLab. Isto abre uma exigência nova ao GlintFx, registrada no `TODO.md` (item `P4`); o pedido só vai ao bus quando `present/` esbarrar de fato na falta (GW-07).

**Pendência de spec 2D, ainda em aberto:** nº de frames por animação e tamanho de atlas/spritesheet; orçamento de créditos PixelLab por asset. Decisão do líder, não assumida aqui.

## 9. Texture strategy

**Seção apagada sob a GW-24.** Gradient atlas + vertex color + UV unwrap é pipeline 3D — não se aplica a pixel-art gerado via PixelLab.

**Profundidade de paleta por personagem: DECIDIDO em 30/08/2026, pelo líder, por `AskUserQuestion`.** Dois regimes, por decisão e não por acidente: o **protagonista (Gus) usa cor plena / paleta rica**; o **restante do elenco usa paleta enxuta**. É hierarquia visual intencional — o protagonista está sempre em tela, e carrega o peso de leitura que os companheiros não precisam carregar. Estado atual medido (via `identify`, 30/08/2026): Gus **12.987 cores únicas**, classificado `TrueColorAlpha`; Bento **58**, Iara **23**, Jaci **29**, Linda **41**, Dante **25**, todos classificados `PaletteAlpha`. A distância de ordem de grandeza entre o Gus e o resto do elenco é o dado que passa a sustentar a decisão, não um acidente de geração a ser corrigido depois.

**Pendência de spec 2D, ainda em aberto:** estilo de dithering; se haverá normal/emission map em pixel art (PixelLab suporta alguns desses recursos) ou se isso é abandonado de vez. Decisão do líder.

## 10. Shader strategy

**Seção apagada sob a GW-24.** A tabela original era shader 3D (`render_mode` custom, inverted hull outline, RIM built-in).

**Pendência de spec 2D:** quais efeitos da lista antiga ainda são necessários e como viram efeitos 2D (ex.: glitch/anomalia e holograma provavelmente seguem como shader screen-space no glintfx sobre o sprite; outline pode já vir do próprio PixelLab). Escopo a decidir pelo líder — nada assumido aqui.

## 11. VFX language

A linguagem de cor/forma/movimento por família é **agnóstica de dimensão** e continua vigente. A implementação (partículas 3D vs. spritesheet de frames 2D) é **pendente** e não foi decidida aqui.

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
- **Não é gore.** Sangue, vísceras, dismemberment proibidos. Inimigos derrotados "compilam erro" + dissolvem em partículas. Vigente.
- **Não é zona-híbrida-genérica.** Cidade e Selve só se misturam na fronteira e no clímax final (§4.4). Vigente.
- **Não é HD-2D (Octopath).** Esse visual combina sprites 2D com ambiente 3D, câmera de profundidade variável e desfoque tipo diorama/tilt-shift pra dar sensação de espaço. GusWorld não tem ambiente 3D em runtime, e a câmera é 3/4 fixa, sem giro nem órbita, sobre grade quadrada sem eixo de altura — não há profundidade nem plano de foco variável para esse efeito operar. Vigente. (Decisão do líder, 06/09/2026.)
- **Não é open-world.** Áreas curadas, navegação limitada por região. Vigente.
- **Não é marketing visualmente diferente do jogo.** Key art final renderiza no engine + retoque mínimo. Sem bait. Vigente.

## 13. Don'ts visuais (checklist de rejeição em review)

- Asset com 4+ cores fora da paleta declarada → reprovado. Vigente.
- Char com silhueta indistinguível em preto → reprovado. Vigente.
- Char SEM proporção SD 1:1:1 (exceto NPCs adultos em 1:1:1.2) → **pendência de spec 2D** (ver §3.2).
- Char com cabeça redonda inflada + bracinhos curtos gordos (chibi tradicional) → reprovado. SD ectomorfo é a regra. Vigente (semiótica de forma, agnóstica).
- Texture com lighting baked (sombra desenhada) → reprovado. Vigente. **Decisão do líder, 01/09/2026: a proibição se mantém.** Sombra e luz sobre os sprites vêm do motor, em tempo de execução, nunca do desenho. A sombra no chão já existe no GlintFx v0.12.0.2 (resposta de 22/12/2026 no barramento, thread `gusworld-sombra-de-sprite`; pedido original de 01/09/2026, `inbox/glintfx/20260901-1650-gusworld-sombra-de-sprite.md`, repositório `petrinhu/gusworld_ia_autocomm`), então o trabalho de arte que depende de sombra no chão já pode seguir. A luz com volume sobre o sprite (lado iluminado e escuro) continua esperando o GlintFx, sem data. Ressalvas: a sombra que gira pode cintilar (risco já aceito pelo líder do GlintFx), e a linha de base do recorte da folha tem de ficar na linha dos pés, porque linhas transparentes abaixo dos pés afastam a sombra.
- Mistura cidade+Selve fora da fronteira (Orla Recursiva) e do clímax final → reprovado (§4.4). Vigente.
- Outline em todos os assets (deve ser só chars + props hero) → **pendência**: o princípio ("outline seletivo, não universal") é agnóstico, mas se o PixelLab já aplica outline por padrão em todo asset, a regra pode precisar de reformulação técnica — pendente.
- VFX usando família errada (ex: rúnico cyan dentro da Selve sem motivo) → reprovado. Vigente.
- Gus com cabelo em qualquer hex ≠ `#FF6B1A` → reprovado. Vigente.
- Gus com Tavus-Drive em pulso direito → reprovado (canônico: pulso ESQUERDO). Vigente.
- Gus com mechas dominando lado esquerdo → reprovado (canônico: quadrante superior DIREITO). Vigente.

---

## Pendências consolidadas — spec 2D detalhada (decisão do líder)

Nenhum destes pontos foi decidido nesta atualização; listados aqui pra virarem item de brainstorm de arte:

1. Formulação em pixel-grid da proporção "chibi/SD": a altura do canvas do sprite está fixada em 180px (DECIDIDO em 30/08/2026, ver §8); a razão cabeça/corpo dentro desse canvas segue pendente.
2. Shading/outline: o que o PixelLab já resolve automaticamente vs. o que precisa de regra própria (nº de tons, estilo de dithering, contorno).
3. Nº de direções de sprite por personagem: DECIDIDO pela GW-26 (12/09/2026), quatro cardeais desenhadas à mão, sem espelhamento.
4. Abordagem de "lighting"/mood por cena em 2D (paleta por hora-do-dia? overlay de cor no glintfx? variantes de sprite pré-pintadas?).
5. Orçamento de sprite: a **resolução** está DECIDIDA (180×180, canônico para todo o elenco, sem diferenciação por tier — ver §8, 30/08/2026); seguem pendentes nº de frames por animação, tamanho de spritesheet e orçamento de créditos PixelLab por asset.
6. Profundidade de paleta indexada por personagem: DECIDIDA (dois regimes — Gus paleta rica, resto do elenco paleta enxuta — ver §9, 30/08/2026); segue pendente se normal/emission map em pixel art (suportado pelo PixelLab) é usado ou abandonado.
7. Escopo de shaders 2D remanescentes (glitch/anomalia, holograma) — quais migram pro glintfx como screen-space/sprite shader.
8. Implementação de VFX (spritesheet de frames vs. sistema de partículas 2D).

**Revisão prevista:** após a primeira fatia jogável (`docs/design/primeira-fatia-jogavel.md`): a missão de abertura, dos Distritos Inferiores aos Dutos, com o primeiro combate em dupla e sem a floresta. Atualizar paletas/budgets com dados reais de perf das áreas que a fatia mostra.

---

