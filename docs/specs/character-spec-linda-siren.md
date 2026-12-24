# Especificação de Personagem: Linda "Siren" Neumann (Companheira — Crowd Control)

**Visual vigente: 2D pixel-art via PixelLab** (pivô 3D→2D, ver CLAUDE.md).

> **Status:** canônico. Documento mestre. Os TRAÇOS DE IDENTIDADE abaixo seguem valendo para qualquer mídia de renderização.
> **Cross-ref:** projeto `Projects/gusworld/` — style guide aplica esta spec.

## Traços de identidade (vigentes, agnósticos de dimensão)

- **Idade:** 12 anos, ectomorfa ágil, ascendência Luso-BR+Germânica (Bela / Homem Novo).
- **Postura:** assimétrica, inclinada para trás — atitude pós-punk.
- **Cabelo:** espetado, caótico (*spiky hair*), múltiplos vetores com ângulos agudos.
- **Traje:** jaqueta de couro sintético preto-carbono, detalhes em fúcsia-neon reativo à luz.
- **Acessórios-assinatura:** fones industriais sobredimensionados (headphones) + cones de alto-falante embutidos nas ombreiras, que pulsam conforme o áudio do jogo (efeito diegético).
- **Role mecânico:** Crowd Control — ondas infra-sônicas atordoam alvos biológicos e geram micro-fissuras em hardware/blindagem.
- **Vinculação ao setting:** Zona do Silêncio (mega-antenas de rádio analógicas mortas).
- **Anti-uso:** sem áudio ofensivo gore (ouvido sangrando etc. — Pillar 4). Efeito é "atordoamento" estilizado.

## Pendências — spec 2D detalhada (decisão do líder)

- Resolução de sprite: DECIDIDO em 30/08/2026 — canônico **180×180** (ver `docs/art/style-guide.md` §8), já é o tamanho do arquivo em disco.
- Profundidade de paleta: DECIDIDO em 23/12/2026 — uma técnica só para todo o elenco, cor chapada com contorno, com o teto de cores de `docs/art/style-guide.md` §9.
- Nº de desenhos e direções de sprite: o número de desenhos por papel segue a escada enxuta de `docs/design/mecanicas/animation-plan.md` (decisão do líder de 23/12/2026); as direções são as quatro cardeais, cada uma desenhada, sem espelhar (GW-26).
- Prompt PixelLab: não definido.
- Como o efeito diegético "alto-falantes pulsando com o áudio" (antes mesh deformer 3D) vira animação de sprite 2D: pendente.

