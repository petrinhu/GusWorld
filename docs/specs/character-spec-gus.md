# Especificação de Personagem: Gus "Dragon" Vector Tavus Vance (Sprite de Jogo)

**Visual vigente: 2D pixel-art via PixelLab** (pivô 3D→2D, ver CLAUDE.md).

> **Status:** canônico. Documento mestre. Os TRAÇOS DE IDENTIDADE abaixo (nome, idade, cor-marca, acessórios-assinatura, silhueta) seguem valendo para qualquer mídia de renderização — mudou o "como", não o "quem".
> **Cross-ref:** projeto `Projects/gusworld/` — style guide aplica esta spec para todos os assets.
>
> **Nome canônico completo:** Gus "Dragon" Vector Tavus Vance. **Codinome de combate:** "Dragon" (peer de "Volt"/"Lumen"/"Requiem"/"Siren"/"Grid"/"Proxy"). Formas operacionais: curta `Gus`, curta+codinome `Gus "Dragon" Vance`, completa `Gus "Dragon" Vector Tavus Vance`.

## Traços de identidade (vigentes, agnósticos de dimensão)

- **Idade:** 11 anos canônicos (Pillar 4 — prodígio analítico, não power-fantasy adulta).
- **Cabelo:** laranja-neon vibrante (`#FF6B1A`, único laranja saturado no jogo — ver `docs/art/style-guide.md` §4.3), corte assimétrico pós-punk, mechas angulares/pontiagudas dominando o **quadrante superior DIREITO** da cabeça.
- **Pele:** alva, palidez urbana (privação de luz solar).
- **Aparelho ortodôntico (Matriz Ortodôntica):** braquetes metálicos visíveis em fala/sorriso — hardware canônico do Pillar 3 (antena UHF/VHF amplificadora), não é só estética.
- **Óculos táticos:** lentes cyan (`#22D3EE`, mesmo cyan da cidade — link visual ao "modo scan"), exibem linhas de varredura de dados.
- **Indumentária:** sobretudo gótico cinza-escuro carbonizado, botas de cano alto.
- **Tavus-Drive:** módulo saliente no **antebraço ESQUERDO**, glow violeta (`#A78BFA`) — link visual à magia/Selve, terceiro vértice do Pillar 3.
- **Silhueta-assinatura:** triângulo invertido (cabelo dominando quadrante superior direito + ombros do sobretudo + base estreita das pernas finas). Reconhecível mesmo em silhueta lateral (aparelho = "linha" extra na mandíbula).
- **Regra-ouro cross-bioma:** Gus é o único personagem da cena com laranja vibrante + dois neons simultâneos (cyan óculos + violeta drive) ao mesmo tempo.

## Pendências — spec 2D detalhada (decisão do líder)

- Resolução/tamanho do sprite: DECIDIDO em 30/08/2026 — canônico **180×180** (ver `docs/art/style-guide.md` §8); o arquivo em disco continua em 256×256 e **não é regerado**, o ajuste é em tempo de execução pelo motor gráfico do GlintFx.
- Profundidade de paleta: DECIDIDO em 23/12/2026 — uma técnica só para todo o elenco, o Gus incluído, cor chapada com contorno, com o teto de cores de `docs/art/style-guide.md` §9; o destaque do Gus vem da cor (o laranja do cabelo e os dois brilhos, `docs/art/style-guide.md` §4.3), e não da técnica.
- Nº de desenhos e direções de sprite: o número de desenhos por papel segue a escada enxuta de `docs/design/mecanicas/animation-plan.md` (decisão do líder de 23/12/2026); as direções são as quatro cardeais, cada uma desenhada, sem espelhar (GW-26).
- Prompt PixelLab para o Gus: não definido.
- Como o aparelho dental (detalhe minúsculo) permanece legível em baixa resolução de sprite: pendente.

