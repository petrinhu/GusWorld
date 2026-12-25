# Environments: Índice (Bloco F)

> **Status:** Canônico (Bloco F, environmental storytelling). Doc-por-setting, padrão fixo cross-settings.
>
> **Escopo:** os 8 settings de [[pillars]] §Pillar 5 ganham doc próprio aqui. Cada doc traduz lore canônica em **espaço jogável**: landmarks, props que contam história sem texto, áudio diegético (ganchos), ruínas cross-era (3 eras visíveis em cada setting), NPCs ambientais (genéricos + 2-3 nomeados), ganchos mecânicos, vinhetas sensoriais, conexões cross-setting.
>
> **Cross-ref imutáveis:** [[lore-bible]], [[timeline]], [[factions]], [[tradicoes-cultura]], [[in-world-docs]], [[pillars]] §Pillar 5.

---

## Princípio Bloco F

Pillar **mostre, não conte**. Lore não é dump expositivo de NPC; é vitral incrustado em prédio, é cripto-glifo coberto por cartaz Sterling, é cronômetro de latão batendo dentro de fonte pública 700 anos depois do último mestre que o programou. O setting **fala antes** do diálogo começar.

Cada doc segue template fixo (10 seções, padrão estável cross-settings). Player sente diferença entre settings por **camadas materiais cruzadas no tempo**, não por skin trocada.

---

## Matriz quick-ref

| # | Setting | Era predominante | Ato | Companion home | Status |
|---|---|---|---|---|---|
| 01 | [[01-cidade-cyber-gotica|GusWorld City (Núcleo Metropolitano + cross-distritos)]] | Era 3 (sobre ruínas Era 1+2) | Ato 1 (hub persistente todos atos) | [[gus]] | **DONE** |
| 02 | [[02-selve-sombria|Selve Sombria (Orla Recursiva + Pântano Markov + Núcleo Kernbrot)]] | Cross-eras (existe nas 3) | Ato 1-3 (cross-act) | [[jaci-proxy]] | **DONE** |
| 03 | [[03-catedrais-neo-sylvania|Catedrais Neo-Sylvania (Nave + Biblioteca + Capela do Sino Asmódico)]] | Era 1 (estrutura) + Era 2 (Ordem) | Ato 2 (arco Bento) | [[bento-requiem]] | **DONE** |
| 04 | [[04-dutos-infernais|Dutos Infernais (Turbinas + Posto FIR + QG Runners + Pilar Era 1)]] | Era 1 + Era 2 (infra) + Era 3 (reconfig Sterling) | Ato 2 (arco Cauã) | [[caua-volt]] | **DONE** |
| 05 | [[05-setor-mirage|Setor Mirage (Praça do Olho + Caleidoscópio + Catacumbas Cult)]] | Era 3 (predominante) sobre vestígios Era 2 | Ato 2 (arco Iara) | [[iara-lumen]] | **DONE** |
| 06 | [[06-periferia|Periferia (Oficinas C-Arcane + Subestação 11 + Quintal Penkin)]] | Era 2 (oficinas) + Era 3 (FIR vassalo) | Ato 2 (arco Dante, foreshadow traidor) | [[dante-grid]] | **DONE** |
| 07 | [[07-zona-do-silencio|Zona do Silêncio]] | Era 2 (antenas) sob abandono Era 3, sobre câmaras Era 1 | Ato 2 (arco Linda) | [[linda-siren]] | **DONE** |
| 08 | [[08-selve-profunda|Selve Profunda (Pelicano Branco + Núcleo Kernbrot)]] | Cross-temporal (3 eras densas) | Ato 2 (arco Jaci) + fim da viagem do Ato 3 (última masmorra) | nenhum (fim da jornada, sem dono) | **DONE** |

**Última luta do ato 3 (Cúpula Sterling e Catedrais de Silício, no Núcleo Metropolitano):** a arena da Cúpula vira floresta, as duas lutas seguidas acontecem nela, a do Sterling em chão de cidade e a do Patch-Zero em chão de floresta, e os finais se escolhem ali, depois da luta; o lugar ganha texto de ambiente (decisão do líder de 23/12/2026). As três rotas dos finais passam a esse texto, como a cara de cada saída da arena (decisão do líder de 23/12/2026); até ele existir, ficam descritas em [[08-selve-profunda]] §7. A forma desse texto, variação operacional do setting 01 ou doc próprio anexo, segue a decidir (mesmas coordenadas urbanas, **2 zonas opostas** [[pillars]] §Pillar 5 tabela).

---

## Notas de design

- **Cross-era profundidade aplicada em todos 8 settings.** Cada doc tem §5 "Ruínas cross-era" obrigatória: vestígio Era 1 (Pré-Código / Neo-Sylvania) + Era 2 (Compilador) + Era 3 (Sterling). Player aprende a "ler camadas" do mundo conforme avança.
- **NPCs ambientais = tipos genéricos + 2-3 nomeados por setting.** Não infla [[factions]] (NPCs lore-importantes já catalogados lá). Os nomeados aqui são **NPCs de cenário** (vendedor, guarda, monge de manutenção, criança da rua) com 1 hook de diálogo cada. Função: textura social, não load narrativo.
- **Áudio = ganchos textuais.** Apenas descrição evocativa do que se ouve. Sem LUFS, sem spec de layers, sem mix técnico: o desenho dos oito ambientes sonoros, um por família de cenário do guia de arte, e a mistura estão em `docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §4 e §7, e cada doc aponta o ambiente da área no começo da §4. Nenhum gancho usa voz humana (corte C-04): o que alguém diz vira texto na tela, com o toque de fala de quem fala ou um som sem voz (chiado de rádio, tom de aparelho, sino), e canto e coro viram instrumento que imita canto.
- **Vinhetas sensoriais** são prosa curta (4-8 linhas), sem diálogo, estilo "câmera entra em X". Servem como referência de mood para `art-director` e `level-designer` em blockout.
- **Ganchos mecânicos** são conceitos de 1 linha. Detalhamento (regras de puzzle, balance de encontro, tabela de loot) cabe a docs de design dedicados em Fase 2.
- **Zero em-dash horizontal (U+2014) em conteúdo narrativo.** Substituição por vírgulas, pontos, parênteses, dois pontos.

---

## Não fazer

- Nunca usar "runa" (terminologia canônica: Glyph / Token / Conjuro / Codex, ver [[lore-bible]] §7.10).
- Nunca "Sindicato dos Ferro-Velhos" (correto: FIR, Federação Industrial de Reciclagem).
- Nunca "Iolanda" nem party antiga (Kira/Dimi/Tao, exceto Tao Berisi, runner canônico); substituídos integralmente.
- Adultos não aparecem como party. NPCs ambientais adultos são contexto, nunca companion ou figura central.
- Lore já em [[lore-bible]] / [[timeline]] / [[factions]] não é repetida; é referenciada via wikilink.
- Não inventar comandos de build / teste / engine.

---

## Cross-refs

- Lore-bible (3 eras): [[lore-bible]]
- Timeline cronológica: [[timeline]]
- Facções (NPCs lore-importantes): [[factions]]
- Tradições culturais (cumprimentos, comidas, festas): [[tradicoes-cultura]]
- Docs in-world descobríveis (Bloco G): [[in-world-docs]]
- Pillars (setting = arena mecânica): [[pillars]] §Pillar 5
- Arco principal (beats que ocorrem nos settings): [[arco-principal]]

---

**Última revisão:** 2026-12-25: o companion home dos settings 02 e 08 (Matriz quick-ref): a arena da Jaci é a Selve Sombria, e a Selve Profunda é o fim da jornada, sem dono, pela decisão do líder de 25/12/2026 sobre a arena da Jaci. Revisão anterior: 2026-12-23: a regra de áudio dos ganchos segue as decisões de som do líder de 23/12/2026: nenhuma voz humana e os oito ambientes sonoros (Notas de design); a linha do setting 08 e a da última luta do ato 3 seguem as decisões do líder de 23/12/2026 sobre o mundo; as três rotas dos finais passam ao texto de ambiente da Cúpula, pela decisão do líder de 23/12/2026. Revisão anterior: 2026-05-15. Canônico (Bloco F). Atualizações exigem aprovação do criador supremo.
