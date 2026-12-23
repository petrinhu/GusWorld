# Kit de áudio provisório

**Kit provisório de som: oito arquivos, duas músicas e seis efeitos.** As duas músicas tocam só na primeira fatia jogável (`docs/design/primeira-fatia-jogavel.md`), por decisão do líder de 23/12/2026, e não seguem além dela: a música final sai do gerador de música, e o desenho do som do jogo está na bíblia musical (`docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §4 e §7). Nada aqui é a assinatura sonora do combate, o leitmotiv de Gus nem o canal 4 de Patch-Zero. Cada arquivo tem a origem declarada abaixo; os três efeitos de menu não têm origem escrita, ficam no repositório até o líder dizer de onde vieram e saem se a origem não se confirmar.

As fontes de terceiros abaixo são **CC0, domínio público**, sem atribuição a gerir; a música da arena é conteúdo gerado, declarado.

---

## SFX

### `assets/sfx/hit_digital_provisorio.wav` — SFX principal de hit de combate

- **Fonte:** Kenney "Sci-Fi Sounds" pack — https://kenney.nl/assets/sci-fi-sounds (arquivo original `Audio/laserSmall_000.ogg`, convertido para WAV PCM 16-bit sem alteração de conteúdo)
- **Autor:** Kenney Vleugels (kenney.nl)
- **Licença:** CC0 (Creative Commons Zero) — declarada em `License.txt` dentro do pack: *"License: (Creative Commons Zero, CC0) http://creativecommons.org/publicdomain/zero/1.0/ — This content is free to use in personal, educational and commercial projects."*
- **Duração:** 0.239s (dentro da faixa alvo 100-400ms, punch imediato sem intro longa)
- **Formato:** WAV PCM 16-bit, 44.1kHz, estéreo
- **Por que passou no filtro canônico:** zap sintético curto e seco — soa como pulso digital/processado, não como thwack orgânico de espada/soco. Coerente com Gus executando um "cartão de software" (Pillar "magia = software"), não um golpe de guerreiro de fantasia genérica.

### `assets/sfx/hit_digital_alt_provisorio.wav` — SFX de hit alternativo (opção A/B)

- **Fonte:** Kenney "Digital Audio" pack — https://kenney.nl/assets/digital-audio (arquivo original `Audio/phaserDown2.ogg`, convertido para WAV PCM 16-bit)
- **Autor:** Kenney Vleugels (kenney.nl)
- **Licença:** CC0 — mesma declaração do `License.txt` do pack (ver acima, texto idêntico).
- **Duração:** 0.313s (dentro da faixa alvo 100-400ms)
- **Formato:** WAV PCM 16-bit, 44.1kHz, estéreo
- **Por que passou no filtro canônico:** phaser descendente sintético, timbre distinto do hit principal (dá opção de A/B pro criador escolher qual "sente" melhor no playtest) mas mantém a mesma linguagem digital/processada — nenhum som orgânico/percussivo real.

### `assets/sfx/ui_confirm_provisorio.wav` — SFX de confirmação de UI

- **Fonte:** Kenney "Interface Sounds" pack — https://kenney.nl/assets/interface-sounds (arquivo original `Audio/confirmation_001.ogg`, convertido para WAV PCM 16-bit)
- **Autor:** Kenney Vleugels (kenney.nl)
- **Licença:** CC0 — mesma declaração do `License.txt` do pack (ver acima).
- **Duração:** 0.290s (curto, não fadigante em uso repetido)
- **Formato:** WAV PCM 16-bit, 44.1kHz, mono
- **Por que passou no filtro canônico:** chime digital limpo e curto, mesma linguagem sintética/processada do resto do kit; serve de UI 2D (nunca 3D-spatial, por princípio de mix).

### `assets/sfx/menu_click_provisorio.wav`, `menu_hover_provisorio.wav` e `menu_blocked_provisorio.wav`: sons de menu

- **Fonte:** não escrita em nenhum documento. Vieram do projeto anterior, com as demais mídias.
- **Formato medido:** WAV PCM 16-bit, 44.1kHz, estéreo; 0.089s (`menu_click`), 0.055s (`menu_hover`) e 0.28s (`menu_blocked`).
- **Estado:** ficam até o líder dizer de onde vieram; sem origem confirmada, saem do repositório (decisão do líder de 23/12/2026).

---

## Música

### `assets/music/cidade_tema_provisorio.mp3` — tema provisório de GusWorld City (loop)

- **Fonte:** OpenGameArt.org — "Pondering the Cosmos" — https://opengameart.org/content/pondering-the-cosmos
- **Autor:** Ruskerdax
- **Licença:** CC0 — declarada na página do item: *"This music is released to the public domain, which means you are free to use, modify, and distribute it in any form."*
- **Duração:** 5:07 (307.7s)
- **Formato:** MP3, 44.1kHz, estéreo, 128kbps, recomprimido a partir do original CC0 de 320kbps (12.3MB), que passava do orçamento do repositório. Cada nova compressão com perda tira qualidade; para converter ao formato do jogo, o ponto de partida melhor é o original de 320kbps, na página da fonte. Arquivo final: 4.9MB.
- **Por que passou no filtro canônico:** descrição da própria fonte já usa quase literalmente o vocabulário da bíblia de leitmotivs (`docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §4, ambiente 1, GusWorld City: Lá menor harmônico, 4/4, 55 BPM, sintetizador analógico, estrutura aberta): "dark sci-fi composition employing **vintage synthesizer sounds**... contemplative, cinematic atmosphere... **slow, ambient quality designed for looping playback**" (refs citadas pelo autor: Mass Effect, Deus Ex, FTL, todas trilhas synth analógico atmosféricas). Metrópole noturna respirando devagar, melancólico-contemplativo, NÃO música de ação: bate com o pedido.
- **Checagem técnica de loop (medição automática de volume, sem ouvido humano):** volume médio dos primeiros 3s = **-22.7 dB**, dos últimos 3s = **-23.1 dB** (praticamente idêntico), sinal de que início e fim têm energia sonora parecida, favorável a um loop sem salto abrupto perceptível de volume. **Não há fade-out no final** (ao contrário do candidato alternativo abaixo): a faixa mantém presença sonora constante até o corte, então não sofre do problema "silêncio morto antes do loop reiniciar". Volume parecido não prova emenda limpa: a emenda sem salto se confere de ouvido, com a faixa repetindo no jogo.
- **Limitação honesta:** BPM exato (~55) e a tonalidade (Lá menor harmônico) **não foram verificados por análise de áudio nem por ouvido humano**: a curadoria foi feita pela descrição textual da fonte e pela inspeção técnica de volume, não por audição. O líder valida o efeito real de ouvido no teste da primeira fatia.

### `assets/music/Arena_GusWorld.mp3` — tema provisório de ARENA/batalha (loop)

- **Fonte:** gerada pelo gerador de música **Suno** pelo criador (petrus) em **2026-07-03**, a partir de um prompt do time ancorado na bíblia de leitmotivs (`docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md`). Diferente da faixa da cidade, de banco CC0, esta é geração original por IA, não uma peça pré-existente de terceiro.
- **Autor e licença:** conteúdo gerado pelo Suno na conta do criador, em plano pago, declarado como gerado. A ficha de origem fica em `docs/tech/ai-assets-provenance.md`, e o comprovante do plano pago fica guardado (decisão do líder de 23/12/2026).
- **Duração:** 4:40.9 (280.9s)
- **Formato:** MP3, MPEG-1 Layer III, 48kHz, estéreo, 64kbps CBR (ID3v2.4.0). Arquivo final: 6.4MB. Para o jogo, a música vai no formato comprimido do jogo (bíblia §7); como esta já é MP3 de 64kbps, converter perde mais, e o ponto de partida melhor é um original de qualidade maior, baixado da conta do gerador.
- **Uso previsto:** tema da arena na primeira fatia, com troca suave da faixa da cidade para esta na tela preta entre cidade e arena. Os caminhos de código ligados a este uso (`GusEngine/core/include/gus/core/asset_paths.hpp` e `GusEngine/app/src/maestro.cpp`) são do motor do projeto anterior e não existem neste projeto (LEI ZERO, GW-01): ponteiro morto.
- **Estado:** **provisória**: toca só na primeira fatia, e a música final sai do gerador de música (bíblia §7). O líder valida o efeito ao vivo no teste da fatia.

---

## Candidato alternativo de música considerado e descartado (documentado para referência futura)

- **"Corrupt Data Stream"**: OpenGameArt.org, https://opengameart.org/content/corrupt-data-stream, autor Tsorthan Grove, **também CC0** ("CC0 / Public Domain. No Rights Reserved."). MP3, 192kbps, 3:10, 4.5MB (já dentro do orçamento sem precisar re-encode). Descrição: "dark ambient/cyberpunk composition... moody, atmospheric soundscape". Checagem de volume: primeiros 3s = -21.5dB, **últimos 3s = -91.0dB (fade-out gradual até quase silêncio total)**: não é um fade abrupto/cortado, mas gera alguns segundos de silêncio antes do loop reiniciar, o que é menos ideal para loop contínuo do que "Pondering the Cosmos".
- Descartados por licença (CC-BY / CC-BY-SA, fora do critério estrito CC0 desta onda): "digital evening" (bluszcz, CC-BY 3.0), "Endgame: Singularity" (Maxstack, CC-BY-SA 3.0), "Haze" (symphony, CC BY 4.0), "Continuum" (Grossman/Tsorthan Grove/migfus20, CC-BY 4.0).
- **freepd.com** (fonte sugerida no plano original) está **offline permanentemente** ("hosting and maintenance ceased") — não foi possível usar; substituído por OpenGameArt.org CC0 conforme a lista de fontes recomendadas do plano.

---

## Notas técnicas gerais

- Os efeitos Kenney vieram em Ogg Vorbis e foram convertidos para WAV PCM 16-bit, sem compressão, como o jogo pede para efeito curto (bíblia §7); decodificar para PCM não perde nada além do que a compressão original já tinha perdido.
- As duas músicas estão em MP3. O GlintFx ainda não toca som: o som dele entra antes da 1.0, sem data, e lê WAV, Ogg Vorbis, FLAC e MP3 (resposta do GlintFx de 23/12/2026); os formatos do jogo estão na bíblia §7. No Linux, o som exige PipeWire.
- Nenhum arquivo foi ouvido por humano nem por agente na curadoria: toda escolha foi por **descrição textual da fonte + metadata técnica** (duração e perfil de volume medidos pela ferramenta de análise de áudio). **O líder valida de ouvido o que tocar na primeira fatia**; o kit não vira som final.
- Packs Kenney completos ficaram baixados em scratchpad de sessão (não commitados) — só os 3 arquivos WAV selecionados e convertidos foram copiados para `assets/sfx/`.

---

**Última revisão:** 2026-12-23: o kit segue as decisões de som do líder de 23/12/2026: as duas músicas tocam só na primeira fatia; cada arquivo tem origem declarada, e os três efeitos de menu sem origem ficam até o líder dizer de onde vieram e saem se ela não se confirmar; o jogo usa dois formatos, efeito sem compressão e música e ambiente comprimidos.
