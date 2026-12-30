<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

> **RESGATADO em 25/08/2026 do `gusworld_legacy`, no regime de hoje.** Os assets do GusWorld estão sob **todos os direitos reservados**, pela decisão do líder de 21/08/2026 (`GODS_LAWS.md` GW-08; ver [`ASSETS-LICENSE.md`](../../ASSETS-LICENSE.md)). O que sobrevive intacto é o motivo de fundo do documento: para reservar todos os direitos sobre um asset, o líder também precisa ser o titular do copyright dele, e essa cadeia de titularidade (ferramenta de IA, data, tier de conta, base contratual no ToS) é exatamente o que a tabela abaixo registra. Onde o texto disser "base legal p/ CC-BY-SA", leia "base legal p/ titularidade do líder" — o fato registrado não muda, só a licença aplicada por cima. **Os caminhos e contagens abaixo são um retrato de 2026-07-12**; `resources/sprites/` já passou de 47 para 893 arquivos PNG nesta árvore (25/08/2026) e merece nova contagem antes de qualquer auditoria formal.

---

# Proveniência de assets gerados por IA

> **Owner:** petrinhu. **Last-reviewed:** 2026-12-30 (entrou o lote das 14 ilustrações dos contos; os outros lotes seguem como em 2026-07-12). **Tipo Diátaxis:** reference.

Os assets próprios do GusWorld (arte, música, texto in-game) estão sob todos os direitos reservados (ver [ASSETS-LICENSE.md](../../ASSETS-LICENSE.md)). Para o criador poder reservar os direitos sobre um asset, ele precisa primeiro ter o direito de fazê-lo, isto é, ser o titular do copyright daquele asset. Quando o asset nasce de uma ferramenta de IA generativa de terceiro, esse direito depende dos Termos de Serviço daquela ferramenta (planos gratuitos costumam reter direitos de uso comercial ou de titularidade; planos pagos costumam ceder a titularidade ao usuário). Este documento rastreia, por asset ou lote, qual ferramenta gerou o conteúdo, quando, sob qual tier/plano, e qual é a base legal que sustenta o CC-BY-SA sobre aquele asset.

A tabela deste doc cobre apenas conteúdo **gerado por IA de terceiro**; a ficha de origem, na seção logo depois da tabela, vale para todo arquivo que vai ao jogo. Assets curados de bancos de terceiros já livres de direitos (ex.: kit de áudio CC0 do Kenney/OpenGameArt em `assets/AUDIO_KIT_PROVISORIO.md`) não são gerados por IA e não entram aqui; a proveniência deles vive no próprio doc de origem e, quando aplicável, em [THIRD-PARTY-LICENSES.md](../../THIRD-PARTY-LICENSES.md).

---

## Tabela de proveniência

| Asset / lote | Ferramenta | Data geração | Tier confirmado | Base legal p/ reserva de direitos |
|---|---|---|---|---|
| `resources/sprites/*.png` (47 versionados no repo; ~692 no total em disco, pipeline PixelLab desde M2) | PixelLab | desde ~2026-06-23 | **PRO Tier 1, confirmado pelo criador em 2026-07-12** | PixelLab ToS: no plano pago o usuário é o titular do copyright do conteúdo gerado, uso comercial incluso. |
| `resources/glb/*.glb` (`gus.glb`, `heliaco_vyr.glb`; saída do bake-to-sprite image-to-3D; NÃO versionados no repo hoje, só localmente) | Tripo3D | não registrada | **plano pago, confirmado pelo criador em 2026-07-12** | Tripo3D ToS: licença comercial acompanha o asset gerado sob conta com créditos Pro. |
| `resources/sprites/personagens_inspirados/gus/gus_vector.png`, `resources/images/vance_dragon_glyph.png` (imagens de arte conceitual/referência, versionadas no repo) | Gemini (nano banana) / Grok | não registrada | **plano pago, confirmado pelo criador em 2026-07-12** | ToS do provedor (Google Gemini / xAI Grok): uso comercial do conteúdo gerado incluso no plano pago da conta do criador. |
| `resources/images/architecture/catedral_mae.png` (establishing shot da Catedral-Mãe, 2816x1536, ~6,6 MB; prompt em [`resources/prompts_images/feitos/CATEDRAL_MAE_IMAGEPROMPT.md`](../../resources/prompts_images/feitos/CATEDRAL_MAE_IMAGEPROMPT.md), que abre com "image prompt (nano banana)") | **Gemini 2.5 Flash Image ("nano banana")** — identificado por **C2PA assinado pelo Google embutido no PNG** (`Claim Generator Info Name: Google C2PA Core Generator Library`; `Actions Description: "Created by Google Generative AI. Applied imperceptible SynthID watermark."`), com **watermark SynthID** e um ingredient `parentOf` (fluxo gerar→editar do próprio Gemini). Sem qualquer marcador de xAI/Grok. | 2026-05-25 (mtime do arquivo) | **plano pago, confirmado pelo criador em 2026-07-12** (mesma ferramenta/conta da linha do Gemini acima; herda aquela confirmação, não é declaração nova) | ToS do provedor (Google Gemini): uso comercial do conteúdo gerado incluso no plano pago da conta do criador. Mesma base legal da linha `gus_vector.png`/`vance_dragon_glyph.png`. |
| `resources/images/card-reference/clean-eletromag.png` e `resources/images/card-reference/faraday-cage-t.png` (restaurados de `resources/images/card-frame-tests/cards/` em 27/12/2026 por ordem do líder; a pasta `card-frame-tests/` foi removida, e os outros arquivos dela seguem removidos: `pixellab-frame-clean-v1.png`, `cards/CARTA-gaiola-faraday-amostra.png`; moldura base + figura interior da carta, `docs/design/card-frame-spec.md`) | PixelLab (`create_ui_asset` / geração de figura) | 2026-07-09 | **PRO Tier 1, confirmado pelo criador em 2026-07-12** | Mesma base do lote de sprites acima (PixelLab ToS, titularidade do usuário no plano pago). |
| `assets/music/Arena_GusWorld.mp3` (tema de batalha/arena, único trecho musical gerado por IA no kit de áudio atual) | Suno | 2026-07-03 | **plano pago (Pro/Premier), confirmado pelo criador em 2026-07-12** | Suno ToS: no plano pago há atribuição (assignment) da titularidade do áudio gerado ao usuário. |
| `docs/_secret/images/book_illustrations/tales/original/*.jpg` (14 ilustrações dos contos antigos que só abrem no modo aberto, com prompt nosso; ficam na área cifrada porque o repositório é público, decisão do líder de 30/12/2026; os contos estão em [`biblioteca-cintilante.md`](../narrative/biblioteca-cintilante.md) §9.4) | Grok (xAI), geradas pelo líder | 2026-12-30 | **a confirmar com o líder:** o plano da conta no dia da geração | ToS do provedor (xAI Grok): uso comercial do conteúdo gerado incluso no plano pago. Vale se o plano daquele dia for confirmado. Falta a ficha de origem de cada arquivo (seção seguinte). |

## Modelo da ficha de origem (uma por arquivo que vai ao jogo)

Decisão do líder de 23/12/2026: todo arquivo que vai ao jogo, seja feito à mão, gerado por ferramenta ou de terceiro, ganha uma ficha de origem própria, e a música gerada por ferramenta só entra com o comprovante do plano pago. A tabela acima dá a visão por lote; a ficha registra cada arquivo.

```text
Arquivo:               <caminho no repositório>
SHA-256:               <hash do arquivo na versão que vai ao jogo>
Tipo:                  <sprite, textura, música, efeito sonoro, texto ou outro>
Origem:                <feito à mão, gerado por ferramenta ou de terceiro>
Autor ou ferramenta:   <quem fez, ou a ferramenta e o modelo usados>
Plano e data:          <plano da conta no dia (gratuito ou o nome do plano pago) e data da criação ou da geração>
Termos de uso:         <endereço dos termos, data da versão, data da leitura e o trecho curto que dá o direito de uso, copiado entre aspas>
Comprovante:           <onde está guardado o comprovante do plano pago e do download, fora do repositório; ou "não se aplica">
Referência usada:      <imagem em domínio público, com endereço e o motivo do domínio público; ou "descrição escrita"; ou "nenhuma">
Trabalho humano:       <o que foi feito à mão depois, por quem e quando>
Material de terceiro:  <autor, licença e endereço; ou "nenhum">
Licença (REUSE):       <identificador SPDX do arquivo, como LicenseRef-GusWorld-Assets-Reserved>
Preenchida por:        <nome ou apelido público de quem preencheu, e a data>
```

- O comprovante de pagamento nunca entra no repositório, porque traz dado pessoal e de cobrança; a ficha diz só onde ele está guardado.
- Música gerada por ferramenta só vai ao jogo com o comprovante do plano pago no dia da geração e do download.
- Imagem de referência só serve de modelo se estiver em domínio público; sem ela, o arquivo nasce de descrição escrita.
- Arquivo alterado pede ficha nova, porque o hash muda.

---

## Nota técnica: preservar o C2PA da `catedral_mae.png` (2026-07-17)

O PNG da catedral carrega **manifesto C2PA assinado pelo Google** + **watermark SynthID**. Dois fatos verificados (apuração da sessão do site, `AUD-LICENCA`):

- **Converter o arquivo (ex.: PNG para JPG) ARRANCA o manifesto C2PA** — confirmado numa cópia já convertida: zero campos C2PA. O **SynthID vive nos pixels** e provavelmente sobrevive à reencodagem, mas **o manifesto não**.
- Portanto: se algum dia exportarmos/otimizarmos a catedral (ou qualquer imagem com C2PA), **preservar o metadado**. Decisão do líder em 2026-07-17: a versão publicada no site **preserva o C2PA**, por coerência com o [`AI-DISCLOSURE.md`](../../AI-DISCLOSURE.md) — não escondemos que usamos IA, e uma versão publicada **sem** o marcador pode *parecer* que alguém o raspou de propósito.

Vale como regra geral do repo pra qualquer asset de IA que venha com proveniência embutida: **o pipeline de export não pode ser o que apaga a prova de origem.**

## Nota honesta sobre o resto do kit de áudio

O restante do kit de áudio ativo (`assets/music/cidade_tema_provisorio.mp3` + os 3 SFX documentados de `assets/sfx/`: `hit_digital_provisorio.wav`, `hit_digital_alt_provisorio.wav`, `ui_confirm_provisorio.wav`) **não é gerado por IA**: é curadoria de bancos CC0 de terceiro (Kenney, OpenGameArt), com proveniência já documentada faixa a faixa em [`assets/AUDIO_KIT_PROVISORIO.md`](../../assets/AUDIO_KIT_PROVISORIO.md). Esses arquivos ficam fora da tabela acima porque a base legal deles é a licença CC0 da fonte original, não um ToS de ferramenta de IA.

Os 3 arquivos SFX de menu (`menu_hover_provisorio.wav`, `menu_click_provisorio.wav`, `menu_blocked_provisorio.wav`, todos em `assets/sfx/`) foram criados pelo líder, que confirmou a autoria em 26/12/2026; a ficha deles fica em [`assets/AUDIO_KIT_PROVISORIO.md`](../../assets/AUDIO_KIT_PROVISORIO.md).

---

## Nota de fecho

A proveniência acima (ferramenta, tier, plano pago) foi **confirmada verbalmente pelo criador em 2026-07-12**, não por documento de billing anexado. A linha das 14 ilustrações dos contos, de 2026-12-30, ainda espera a confirmação do plano. O detalhamento de cobrança/plano por asset individual fica no histórico de conta de cada serviço (PixelLab, Tripo3D, Suno, Gemini, Grok), fora deste repositório.

*Recomendação técnica de rastreabilidade; validação jurídica formal cabe ao titular.*
