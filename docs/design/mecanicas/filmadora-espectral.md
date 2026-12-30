# Filmadora espectral

> **Status:** rascunho de design com as decisões do líder de 26/12/2026: a ideia das 07:44 (`docs/decisoes-do-lider.md`) e as respostas das 08:35 e das 08:38. Só entra aqui o que foi decidido. O que não foi decidido está na §9, marcado como lacuna. O nome de trabalho "filmadora espectral" não é o nome oficial, que ainda não existe (lacuna).
>
> **Cross-ref:** `docs/design/mecanicas/cronovisor.md` (a outra metade, que vê o passado), `docs/design/mecanicas/radio-padre-landell.md` (o rádio de onde a filmadora sai), `docs/design/mecanicas/cartas-hardware-pirataria-energia.md` §5 (bateria), `docs/narrative/characters/gus.md` (aparelhos do Gus), `docs/narrative/misterios.md` (MI-11).

---

## 1. O que é

A filmadora espectral é um aparelho que o Gus inventa a partir do rádio do padre Landell, na noite em que entende o circuito (§7).

Decidido:

- A base de madeira da bobina de Ruhmkorff, achada na Zona do Silêncio, tem um fundo falso. Dentro dele há notas de Landell de 1907 sobre o efeito que o Gus chama de Kirlian (decisão de 08:38). O detalhe da bobina está em `docs/design/mecanicas/radio-padre-landell.md` §6.
- A filmadora mostra fantasmas e ecos que existem agora (decisão de 08:35).

## 2. O que a filmadora mostra e o que o Cronovisor mostra

| Aparelho | O que mostra | Tempo |
|---|---|---|
| Cronovisor | Imagens históricas de locais e de pessoas que estavam vivas nas cenas do passado | passado |
| Filmadora espectral | Fantasmas e ecos que existem agora | presente |

Decidido (08:35): o Cronovisor mostra o passado e a câmera mostra os ecos de agora. Os dois saem do mesmo rádio, e a diferença é o tempo que cada um enxerga.

## 3. Uso no jogo

- **Interface para falar com os ecos** (decisão de 08:35). A filmadora é a superfície de conversa com os ecos que existem agora.
- **Opção 1, álbum no Diário** (decisão de 08:35). Cada eco filmado entra num álbum no Diário. O álbum é opcional.
- **Conquista opcional** (decisão de 08:35). Há uma conquista por filmar todos os ecos. Ela é opcional, como o álbum.

Lacunas desta seção estão na §9: quais ecos existem agora, em quais áreas, e o número de usos.

## 4. Energia

- **Tudo no jogo usa bateria, inclusive as cartas** (decisão de 08:35). Quem perguntou de onde vem a energia do rádio recebeu essa regra. O detalhe das cartas está em `docs/design/mecanicas/cartas-hardware-pirataria-energia.md` §5.
- **Reposição:** quando a bateria especial acaba, o jogador a repõe por craft ou por compra. Bateria comum serve para um único uso da câmera (decisão do líder de 26/12/2026, 08:55).
- O rádio e a filmadora são de alta tensão, e a filmadora consome muito. Mesmo a última melhoria, que vira módulo do Tavus-Drive, segue com alto consumo (decisão do líder de 26/12/2026, 08:52). Os números de consumo estão na §9.

## 4.1 Aperfeiçoamento com o Yakov e mochila

Decidido (decisão do líder de 26/12/2026, 08:52):

- O Gus deixa a filmadora com o Yakov, que a avalia e a aperfeiçoa.
- O Gus volta a buscá-la quando a antena do lado esquerdo da cabeça percebe a presença de um fantasma ou eco.
- Cada plano do Yakov vem depois de um eco de mestre ouvido com o rádio (decisão do líder de 26/12/2026, 08:54).
- Ao voltar, o Yakov entrega a filmadora melhorada. Cada plano corta de 8% a 13%, sorteado na criação do save, e os cortes se somam um sobre o outro (decisão do líder de 26/12/2026, 08:55).
- A última melhoria transforma a filmadora em módulo 100% eletrônico para o Tavus-Drive. Esse módulo continua com alto consumo, mas já não ocupa espaço na mochila e é de uso permanente. Como módulo, ocupa uma das vagas limitadas do Tavus-Drive, que crescem 2, 3, 5 e 8 (decisão do líder de 26/12/2026, 10:30).
- Mochila: a filmadora ocupa sempre até o quinto (o sentido de "quinto" está na §9).

## 5. Botão do rádio

- **O botão do rádio de Landell é adaptado e funciona como walkie-talkie** (decisão de 08:38): solto escuta, apertado fala.
- **A alta tensão só liga com o dedo no botão** (decisão de 08:38).
- **Walkie-talkie, decisão final** (líder, 26/12/2026, 08:38): apertado fala, solto escuta. A ideia de 07:44, que previa o contrário, fica superada.

## 6. Fundo falso

- **Onde fica:** na base de madeira da bobina de Ruhmkorff (decisão de 08:38, verbatim: "Opcao 1. É uma base de madeira"), que o Gus acha na primeira dungeon da Zona do Silêncio (decisão do líder de 30/12/2026).
- **O que guarda:** notas de Landell de 1907, sobre o efeito que o Gus chama de Kirlian (decisão de 08:38).
- **Nome:** o nome Kirlian é do Gus, para o efeito que as notas descrevem. Landell não usa esse nome nas notas.

## 7. Sustos

- **Na noite em que o Gus entende o circuito:** faísca na ferramenta e mini-choques no corpo, só de susto (decisão de 08:38, verbatim: "1+2"). No modo protegido aparece só a faísca, porque criança imita. No modo aberto, quem libera os choques é o botão "Mortes e sangue" (decisão do líder de 30/12/2026, verbatim: "Mortes e sangue (Recomendado)"; `docs/design/mecanicas/trava-dos-pais.md` §4 e §5).

## 8. Fim do Ato 1: Faraday e Volta

- **Primeira dungeon:** só o Gus ouve o Faraday, pela antena, com o chiado do rádio. O Cauã não ouve (decisão do líder, 26/12/2026). Gus ouve 95% do que o Faraday diz (ideia de 07:44).
- **O artefato do Faraday funciona pela metade, num sentido só:** o Gus ouve e não responde (decisão de 08:35). "Pela metade" vem de funcionar num sentido só; não contradiz os 95% de escuta.
- **O artefato do Volta fica mudo** (decisão de 08:35).
- **Este fim fecha a MI-11** de `docs/narrative/misterios.md`.
- A carta Gaiola de Faraday sai do artefato, que se abre sozinho no fim da primeira dungeon, sem ninguém aparecer (decisão do líder de 30/12/2026). Se a redenção do Dante falhar, ela não volta (entrada das 07:50). Ver §9.

## 9. Lacunas em aberto

Cada item diz o que falta decidir. Nada abaixo é canon.

- **Ajudante.** Na ideia de 07:44, um personagem ainda não escolhido (no texto, "[personagem]") ajuda Gus a reduzir o circuito e a deixá-lo mais leve e eficiente. O mesmo personagem dá a bateria especial de grafeno, não recarregável. O ajudante é o Yakov (decisão do líder, 26/12/2026): ele ajuda a reduzir o circuito, dá a bateria e os planos, e entra no nome oficial.
- **Nomes.** O nome oficial, na proposta de 07:44, seria "Filmadora-Espectral de Landell-Kirlian-Gus-[personagem]". O nome oficial passa a ser "Filmadora-Espectral de Landell-Kirlian-Gus-Yakov" (decisão do líder, 26/12/2026). O nome amigável é "Fantascópio", sugerido pelo colega (decisão do líder). O Cauã acha o nome oficial grande demais e sugere o apelido (decisão do líder). O Gus recusou o nome "Frankstein" na ideia, mas essa recusa não é decisão do líder.
- **Número de usos.** Decidido (08:54): a bateria especial de grafeno, não recarregável, tem 8 usos no fácil, 5 no normal, 3 no difícil e 2 no hardcore.
- **Percentuais.** Decidido: cada plano corta de 8% a 13%, sorteado na criação do save (decisão de 08:52, §4.1). O teto de 5x, da proposta de 07:44, não foi confirmado.
- **Mochila.** Decidido em §4.1: o aparelho ocupa sempre até o quinto, e a última melhoria sai da mochila. Em aberto: o que "até o quinto" significa (espaço ou slot), e se a proposta de 07:44, que desligava os slots de itens, continua válida.
- **Carta.** O campo elétrico em volta da filmadora obriga o Gus a acionar a carta Gaiola de Faraday para proteger o Tavus-Drive da interferência. O jogador a ganha no fim da primeira dungeon (entrada das 21:53), e ela não volta se a redenção do Dante falhar (entrada das 07:50). Decidido (08:54): na filmadora, a Gaiola cobre só a placa; a antena fica de fora e o rádio continua ouvindo. No clímax, a queima da carta Gaiola pelo Dante não muda a filmadora.
- **Custo e craft.** A ideia de 07:44 diz que as filmadoras que funcionam no jogo são caras ou difíceis de craftar, e que o Gus craftou uma na mesma noite com sucata do ferro-velho, acabando com o material. O custo e a receita não foram fixados.
- **Filtro de cor.** A ideia de 07:44 propõe colorizar a imagem com uma rede neural pequena no Tavus-Drive, destilada pelo próprio Gus. Não há resposta do líder.
- **Silhueta em 3D.** A ideia de 07:44 propõe converter a silhueta tridimensional em imagem 3D invertendo a silhueta. Não há resposta do líder.
- **Não comercializar.** A ideia de 07:44 faz o Gus decidir não vender a filmadora e esconder os planos, porque o invento é perigoso e pode levar a acusações de bruxaria, como aconteceu com Landell e Kirlian. Não há resposta do líder.
- **Alternativas teóricas.** A ideia de 07:44 pede uma análise de fontes de pesquisa sobre baterias e alta tensão, com licença poética para o jogo. Essa análise não foi feita neste documento.
- **Quais ecos e onde.** Não está decidido quais ecos existem agora, nem em que áreas a filmadora os encontra.
- **Número e critério do álbum.** O número de ecos para a conquista de filmar todos e a forma do álbum no Diário não estão fechados.

---

**Última revisão:** 2026-12-30: os choques da noite do circuito nos dois modos da trava dos pais (§7), pela decisão do líder de 30/12/2026. Revisão anterior: 2026-12-30: a bobina, com o fundo falso, fica na Zona do Silêncio (§1, §6), pela decisão do líder de 30/12/2026. Revisão anterior: 2026-12-26: primeira versão, com as decisões das 08:35 e 08:38; depois, ajudante (Yakov), nomes (Fantascópio, Cauã), Faraday na primeira dungeon (só o Gus ouve) botão walkie-talkie como decisão final; depois, usos, cortes de 8% a 13%, sorteio na criação do save, aperfeiçoamento com o Yakov e mochila (08:52); usos por dificuldade (8, 5, 3 e 2), a Gaiola que cobre só a placa, o clímax e o eco que rende um plano (08:54); por fim, a reposição da bateria por craft ou compra, com bateria comum para um único uso, e os cortes somados (08:55); por fim, a vaga da filmadora como módulo do Tavus-Drive, que ocupa uma das vagas 2, 3, 5 e 8 (10:30).
