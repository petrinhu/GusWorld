# Sinopse de GusWorld

> **Status:** canon. Imutável sem aprovação do criador supremo.
> **Revisão:** 3 (2026-12-23). Decisões de história do líder de 23/12/2026 (clímax em duas lutas na Cúpula, finais na arena, Dante em três camadas, camada gnóstica, calendário). Em 2026-12-25, pela decisão do líder de 25/12/2026 sobre o terceiro gancho: as três linhas do F105 são texto na tela escura, sem dono declarado (§12). Em 2026-12-25, pelas decisões do líder de 25/12/2026 sobre o aparelho e os Distritos Inferiores: o Gus inventou a parte arcana do aparelho e a desenhou, a Gargi a soldou sobre um aparelho comum, e um doutor ajusta o aparelho (§3 e §4); os Distritos Inferiores são a origem da família e da engenharia do Gus, e a casa fica onde está (§4).
> **Escopo:** documento-âncora de superfície. Síntese cerimonial dos eixos canônicos. Para detalhamento, consultar `docs/narrative/lore-bible.md`, `docs/narrative/factions.md`, `docs/narrative/characters/`, `docs/narrative/deep/`, `CHARS.md` e `PLACES.md`.

---

## §1. Mundo

GusWorld é um mundo de **reconstrução tecnológica sobre ruínas litúrgicas**. A civilização presente (Era 3, dita Era Sterling) ergue-se sobre os destroços de duas anteriores: a Era Pré-Código (Neo-Sylvania, civilização arcano-cerimonial que entrou em queda depois da Anomalia Primeira de -820, foi parcialmente lacrada em -750 e colapsou em -700) e a Era do Compilador (-150 a -25, período de codificação técnica que produziu as quatro linguagens diegéticas e ergueu as quatro cidades canônicas).

Antes das duas, uma pré-história sem eventos hoje documentados: a **Era Lendária** (nome público, canon 29/08/2026), cujo colapso fecha a era e abre o intervalo que leva à Era Pré-Código. Data exata do colapso, deslocamento entre as duas contagens de calendário e o que a dungeon final da Selve Profunda revela sobre essa era ficam em área cifrada; o esqueleto histórico público está em `docs/narrative/timeline.md`.

A cosmovisão é **pós-apocalíptica sem meta-simulação**. Não há universo dentro do universo. Há, sim, uma estratificação geológica de civilizações: Neo-Sylvania sob a Era do Compilador, e a Era do Compilador sob a Era Sterling. O presente é o último estrato visível; os anteriores afloram por descoberta, escavação, ou ruína exposta (Catedrais Neo-Sylvania ainda de pé, pilares Era 1 esculpidos nos Dutos Infernais, placas de latão Era 2 ao longo das trilhas da Selve).

O calendário da cidade é uma contagem regressiva real até "o silêncio", e o jogo se passa quando a conta acaba: é o grande mistério de fundo (o manual de menos 1 fica como pista). O jogo vai de 21 de fevereiro ao equinócio de setembro, nas estações do sul; até outubro o pai do Gus faz só visitas discretas, escondidas da cidade, e a primeira volta dele às claras, em outubro, aparece só no Retorno pós-clímax.

O mapa canônico se organiza em torno de duas âncoras opostas (Pillar 5 reformulado: **setting multipolar com duas âncoras**):

1. **Megacidade ciber-gótica** (GusWorld City, Núcleo Metropolitano). Verticalidade tumoral, neon perpétuo, atmosfera pós-punk, arranha-céus que emulam Catedrais de Silício sob noite contínua. Sintaxe arquitetural angular, monolítica nos perímetros corporativos; orgânica e improvisada nos perímetros pobres.
2. **Selve Sombria.** Floresta tecnorgânica de fauna e flora biocibernéticas. **A natureza ali não é caos, e sim matemática rígida:** sequências numéricas recorrentes nos espirais de caracóis e nas pinhas, conjuntos de Mandelbrot nas margens dos rios da Orla Recursiva, ruído Perlin determinístico subjacente ao que parece aleatório. Anomalias do ecossistema, lidas pelos óculos táticos do protagonista, são bugs ou vírus de execução, não acidentes.

Entre as duas âncoras orbitam seis settings menores (Catedrais Neo-Sylvania, Dutos Infernais, Setor Mirage, Periferia, Zona do Silêncio, Selve Profunda). Os cinco primeiros são arenas mecânicas de companheiros de party, e a Selve Profunda é o fim da jornada, sem dono; a arena da Jaci é a Selve Sombria. O contraste entre cidade e Selve é mantido deliberado durante atos 1 e 2; só o ato 3 mistura paletas, como recompensa narrativa.

Além de GusWorld City, três cidades-irmãs povoam o canon e aparecem por correspondência, sussurro de rádio, ou referência documental:

- **Polis-Vermelha** (fundada em -130 sob modelo coletivista central planejado), que sustentou 128 anos de deriva institucional progressiva e caiu em -2, dois anos antes do presente do jogo. Sua queda funciona como lição visível: o coletivismo central, levado a termo, produz pobreza e colapso.
- **Cidades-Gêmeas Norte+Sul** (fundadas em -120 sob modelo federativo descentralizado de duas câmaras autônomas). Continuam de pé, mantém transmissão analógica esporádica captada na Zona do Silêncio.
- **Heliópolis-Nova** (fundada em -120, capturada por Sterling na Era 3). Eufemismo recorrente nos manuais corporativos quando um cidadão é "transferido".

## §2. Magia canon

Pillar 2 (reformulado em 2026-05-15): **magia é sistema formal computável, e natureza é matemática rígida.** A formulação anterior foi descartada por estreita demais. A versão canônica acomoda três substratos de implementação diferentes (silício, analógico, biológico) sem perder coerência sintática.

**Quatro linguagens diegéticas canônicas:**

| Diegético | Equivalente real | Substrato | Operadores canônicos |
|---|---|---|---|
| **C-Arcane** | C | Silício, alto desempenho | Gus, Dante (late game) |
| **Asmódico** | Assembly | Analógico mecânico (exceção declarada do Pillar 2) | Bento, Dante (origem) |
| **Óxido** | Rust | Silício, segurança de tipos | Iara, Linda |
| **Pythia** | Python | Bio-hacking, scripts curtos | Cauã, Jaci |

A sintaxe operacional segue um esquema de stack de três slots (tipo + modificador + alvo). Cinco famílias técnico-naturais (elétrico, bioquímico, sônico, cinético, criptográfico) cruzam-se com seis tipos de dado (Bool, Int, String, Object, Stream, Null), gerando aproximadamente duzentas combinações pré-planejadas mais cinco a dez combos secretos.

Glyph é o elemento visual da carta; Token é o elemento de código (um dos três slots); Conjuro é o resultado executável (três tokens compilados em um efeito). O Codex de Conjuros (deck de 40 a 60 cartas, 15 em campo) é a estrutura de portabilidade do operador.

**Asmódico é exceção declarada do Pillar 2:** Bento opera por engrenagens, came, mola e mecanismo de relojoaria, sem cartas. Sua interface é uma máquina de estados mecânica de cinco a seis habilidades em rotação. A justificativa canônica é histórica: o Asmódico moderno foi codificado por volta de -115 por Atelaiá Chevalier (codificadora-mãe, arquétipo Hari Seldon canon) e Eusébio Argéndia-Chevalier (codificador prático, arquétipo Dors Seldon canon), antes da consolidação do silício como substrato dominante.

A natureza da Selve obedece a leis de probabilidade visíveis pelos óculos táticos: ruído Perlin e Simplex determinísticos por trás do que parece aleatório, sequências numéricas em populações de fauna, fractais nas costas dos rios. Apenas a fronteira final, próxima ao Núcleo Kernbrot Interno da Selve Profunda, exibe caos genuíno irredutível, e ali manifesta-se Patch-Zero.

## §3. Protagonista

**Gus Vector Tavus Vance.** Formalmente **Gustaf VII Tavus Vance**, sétima geração desde Gustaf I Tavus Vance, fundador do Setor Tavus em -150 (mesmo ano da primeira linha de C-Arcane compilada, dez anos antes da fundação formal de GusWorld City sobre o sítio Neo-Sylvania de superfície em -140). O apelido infantil "Gus" estabilizou-se aos cinco anos e foi mantido por sete gerações como tradição doméstica da casa. Onze anos canônicos no presente do jogo.

Morfologia: ectomorfo, pele alva, ruivo de coloração laranja vibrante em corte assimétrico. Vestuário: sobretudo gótico cinza, suéter ácido, calça cargo, coturno baixo.

**Triângulo de hardware (Pillar 3):** toda habilidade de Gus passa por três vértices acoplados.

1. **Óculos táticos de interface** (rosto): varredura óptica, projeção de grids holográficos, leitura do ruído Perlin subjacente, sobreposição do Vetor do Gambito sobre o campo de batalha. Lente cyan canon.
2. **Matriz Ortodôntica Ressonante** (boca): aparelho dentário composto por liga de grafeno e tântalo biointegrada, com microfilamentos de fibra óptica soldados aos braquetes. Funciona como arranjo de antenas dipolo de ultra-alto ganho (UHF/VHF). Amplifica recepção e transmissão de frequências arcanas através da mandíbula e da base do crânio, estendendo o alcance dos óculos e acelerando o processamento de scripts locais. Engenharia caseira de Gus, derivada de necessidade médica banal: ele inventou a parte arcana e a desenhou, e a mãe a soldou sobre um aparelho comum (§4).
3. **Tavus-Drive** (antebraço esquerdo): executor portátil. Lê cartões físicos do Codex e projeta o conjuro compilado.

Domínios cognitivos: programação arcana em baixo nível, lógica estocástica (treinada em jogos de cartas matrizadas), cálculo vetorial de trajetórias (treinado no xadrez), ecologia algorítmica da Selve. Resolução por análise, não por força. Pillar 4 contém integralmente: criança analítica de onze anos, não power-fantasy adulta.

**Linguagem profana zero.** "Que horror" é o palavrão máximo do registro de Gus.

**Codinome de clímax: "Dragon".** Canon Dragon Victory (2026-05-19). Linhagem completa (Pyotor I Draco Vance, Vyrdragon, Castelo Vance Era 1) e a cutscene: ver `docs/narrative/deep/dragon-victory-deep.md`. No começo do jogo o Gus não sabe do antepassado nem do dragão: o apelido nasceu da carta vermelha que ele sempre escolhe no jogo de cartas, e só depois ele descobre que o nome já era dele. O sangue dragon, adormecido por gerações sob a tecnologia, reacorda na primeira das duas lutas da Cúpula, a do Sterling Locke, condicionado a três pré-requisitos:

1. **Gus perdoou Dante** (pré-condição; escolha binária canônica em cena pós-Caverna dos Perdidos). Consequência da rejeição e detalhe completo: ver `docs/narrative/deep/dragon-victory-deep.md`.
2. **Sterling no Locke Core** (a Rede Distribuída cai antes; no apagão, algo que ninguém explica restaura o vilão).
3. **Gatilho:** o fogo sai quando o Gus decifra a fechadura do Locke Core.

O grupo fica em cena, e a expressão do Gus é de decisão. Nos outros caminhos o dragão olha e não vem.

Foreshadow plant: Gus tem desde os sete anos sonho recorrente com dragão vermelho sobre castelo medieval e fogo nas próprias mãos sem queimar. Nunca articula em voz alta. Pyotor, seu pai, teve a mesma série de sonhos juvenis e nunca mencionou ao filho (last dragon-keeper silencioso).

## §4. Família Vance

Quatro figuras canon, estrutura familiar descentralizada funcional: casas separadas, com a porta da cozinha aberta (axiologia canônica: **boa evolução libertário-empresarial**). Os Vance são fundadores caídos: a cidade leva o nome deles e ninguém repara; a empresa repara. Os Distritos Inferiores são a origem da família e da engenharia do Gus; a casa do Gus fica no Edifício Vance, no Núcleo.

- **Pyotor Vance** (46 anos, pai de Gus). Médico-cyber itinerante, formação combinada de medicina, bioengenharia, bioeletrônica, engenharia robótica e implantes. Rotação contínua de fronteira-Selve atendendo vilarejos descendentes do Êxodo de -720 (Pelicano Branco, Garça-Preta-Nova, Caracará-Cinza, Sabiá-de-Bronze): conhecido nas aldeias, escondido da cidade. Hobby: programação. Foi quem apresentou Gus à linguagem; Gus ultrapassou o pai cedo e hoje Pyotor pede ajuda técnica ao filho (inversão pedagógica wholesome canônica). Cartas raras, três ou quatro por ano. Separado amigavelmente de Gargi desde Gus aos seis anos (ano -5 da timeline), neutro-cordial.
- **Gargi Vance** (43 anos, mãe de Gus). Técnica de bancada eletrônica, conserta placa-mãe à noite na sala do apartamento Vance (Edifício Vance, 6º andar, lado leste do Núcleo). Foi ela quem soldou sobre um aparelho comum a parte arcana que o Gus inventou e desenhou; quem ajusta o aparelho é um doutor. Safe base canônica do protagonista. Separada amigavelmente de Pyotor, presença cotidiana primária do filho.
- **Yakov Vance** (42 anos, tio paterno de Gus, irmão mais novo de Pyotor por quatro anos). Engenheiro de software e geólogo, combina ambas as formações na maior mineradora do reino. Cria softwares para robôs, implantes cyber, veículos. Inovação canon: maior sistema de segurança contra acidentes em minas com veículos, com mortalidade reduzida em 89%. Stack de prospecção solo não-invasiva em cinco camadas (radar GPR, escuta sísmica de explosões controladas, tomografia muônica passiva, magnetotelúrica de fluxo iônico, espectrometria microbiana bioluminescente). Pragmático-libertário pequeno-empresário-corporativo. Tio acessível de Gus: apresentou o xadrez (complementar à programação do pai; o Gus joga desde os 5 e, na praça, desde os 7), passa hardware velho da mineradora. Um aparelho dele ajudou a empresa a achar o Patch-Zero, sem que ele saiba.
- **Belinor Vance** (avó morta, mãe biológica de Pyotor e Yakov). Frases canônicas herdadas: "toda lógica começa numa horta", "errei muito, ainda planto". Encarna empreendedorismo familiar resiliente.

O Gus tem dois avôs fora das quatro figuras: um sem nome, morto antes de ele nascer, e o materno, que guardou a antena. O sem nome é o nome que a família esconde: ela conta sete gerações de propósito, e a lista tem oito nomes.

## §5. Companions de party

Seis canônicos, peers de Gus entre 11 e 14 anos. O Cauã entra na missão de abertura; os outros cinco, em ordem livre (Pillar 4: nenhum adulto na party). Cada companion é arena mecânica de um setting, e cada arco deixa uma perda sem volta. O Gus e o Bento são primos distantes, e nenhum dos dois sabe: isso só aparece no caminho de ouro.

| Codinome | Nome | Idade | Função | Linguagem | Setting | Wound canônica |
|---|---|---|---|---|---|---|
| **"Volt"** | Cauã Berenger | 13 | Striker (EMP cinético) | Pythia | Dutos Infernais | Irmão Davi morto aos 16 na Subestação 7 (-5, alvo Sterling); Cauã tinha 8 |
| **"Lumen"** | Iara Koslov | 12 | Infiltradora (clones holo) | Óxido | Setor Mirage | Ex-Cult Mirage, manipulada por Hierofante Adila Murmúrio, desertou em -1 |
| **"Requiem"** | Bento Chevalier | 14 | Tanque gravitacional | Asmódico (exceção Pillar 2, magia analógica mecânica) | Catedrais Neo-Sylvania | Irmão-aprendiz (sem nome canon) morto antes de -7; Hilário Tepenkov morto em -7 no surto Patch-Zero da Catedral Atelaiá; Bento sobreviveu aos 7 |
| **"Siren"** | Linda Neumann | 12 | Crowd Control sônico | Óxido | Zona do Silêncio | Toca-discos histórico da família apreendido na batida Sterling Corp + FIR à casa Neumann em -8; Linda tinha 4 |
| **"Grid"** | Dante Alencar | 13 | Suporte/fortificação (Asmódico migrando para C-Arcane late game) | Asmódico → C-Arcane | Periferia | Pai Salviano Alencar morto, cooperativa Alencar destruída por engenharia financeira Sterling em -8; Dante recrutado por Diretor Cassiano Vorto (FIR) aos 8 anos. **Traidor canon da party** |
| **"Proxy"** | Jaci Vanderbist | 11 | Healer biológica | Pythia (bio-hacking) | Selve Sombria (vilarejo Pelicano Branco, à entrada da Selve Profunda) | Pais Lia e Solano mortos no surto silencioso de -8; criada pela avó Anciã Mariana Vanderbist |

A traição de Dante segue arquitetura canon. Abordado por Vorto aos cinco anos e meio, no funeral do pai Salviano, em -7,5, e recrutado formalmente aos oito, em -5, opera como mole interno da party sob a ameaça à mãe, Edilma Alencar, presente e isolada na Periferia; no Ato 3 a Sterling Corp a leva à **Caverna dos Perdidos** (subterrânea profunda Selve Sombria, nordeste do Pântano Markov, abaixo de raízes ancestrais, passagem secreta conhecida só por Sterling brass). O jogador o vê em três camadas: primeiro parece vítima; na traição, cínico ("eu escolhi"); só na Caverna se descobre a ameaça à mãe, que ele escondia. Ele acha que escolheu, mas o caminho foi montado. O acesso ao aparelho do Gus vem de uma coincidência fabricada: o doutor que ajusta o aparelho some, obra da empresa, e na emboscada encenada uma peça se quebra de propósito, e o conserto pede os dedos do Dante. Com o tempo ele passa a copiar o Gus, com as manias dele, e o Bento nota que a letra não é a do Dante. O reveal ocorre no Ten, no início do Ato 3, na entrada das Catedrais de Silício; a degradação visível do hardware do Gus começa antes, três recrutamentos depois da entrada do Dante ou no fim do último arco do Ato 2, o que vier primeiro. No ramo da redenção com sucesso, o Dante morre em cena, sem discurso: entra na frente do tiro de Vorto destinado a Gus; no instante do tiro a imagem vai para o rosto da mãe atrás da grade e, quando volta, ele está no chão, sem ferida à mostra, e, junto da última das cinco falas, entrega a Gus o **cordão de 89 nós**, que Gus carrega no pulso esquerdo dali em diante. A caverna desaba e o corpo se perde. A escolha binária subsequente (perdoar ou rejeitar) condiciona o Dragon Victory.

## §6. Antagonistas

**Dois canônicos, naturezas opostas.**

### Sterling Locke (antagonista adulto único)

Acadêmico dissidente que se tornou predador corporativo. Em -25, sua tese sobre DRE (Dynamic Runtime Evaluation, paradigma de envelopamento computacional da Selve) foi rejeitada por consenso institucional; em -22, assumiu CTO da Apex-Data; em -19, articulou o Chapter 11 da Apex e saiu dela já com o plano das duas tomadas seguintes, a da Nexus-Cloud, em -18, e a da Core-Synth Bio-Tech, em -14, que executou como se fossem acaso; em -12, fundou formalmente a Sterling Corp. Objetivo atual: **GRE (Global Runtime Environment)**, envelopar a Selve Sombria inteira em VM interpretada sob controle proprietário.

Sterling NÃO é capitalismo livre. É **capitalismo de compadrio** (canon axiológico): mau não por ser empresarial, mas por distorcer o livre mercado via captura regulatória (FIR como vassalo institucional), engenharia financeira coercitiva (destruição de cooperativa Alencar em -8, mais doze operações similares documentadas), e aparato legal predatório. Hardware proprietário canônico: **Locke Core** (implante neural cortical) mais **Rede Distribuída** (drones e proxies), quarto vértice que Gus não possui e contra o qual precisa engenhar resposta.

Estética: geometria angular monolítica, vidro escuro, branco corporativo estéril, ausência de textura orgânica. A luta dele é a primeira das duas lutas seguidas na arena da Cúpula, em chão de cidade: primeiro a Rede Distribuída; no apagão, algo que ninguém explica o restaura, e vem o Locke Core, duelo de cifra que o Gus vence quando quebra a fechadura. Os chefes variam dentro da fase: mesmas fases e golpes, em ordem sorteada, e a carta de prever continua valendo. Quando ele cai, descobre-se que quem o restaurou foi o Patch-Zero: o vilão perseguido o jogo inteiro era a porta, não o fim. Derrota canon ambígua: escape por sequel hooks.

### Patch-Zero (antagonista-sistema não-humano)

Não-pessoa. Anti-padrão estrutural mais consciência alien emergente. Anti-Pillar 2: onde a magia canon é sistema formal computável, Patch-Zero é o resíduo irredutível, o caos genuíno que não compila. **Contível, não destrutível.**

Origem canônica multi-causal:

- **-820:** primeiro registro, três linhas em cripto-glifo na margem de um manuscrito da catedral perdida, achável na expedição do arco de Bento. A origem fica hipótese, e a mais citada é um bug primordial deixado pela queda parcial de Neo-Sylvania.
- **-8:** surto silencioso no Pelicano Branco (mortes Vanderbist), que o Underground atribui ao Patch-Zero. A causa real, que aparece no arco de Jaci, no nível Ouro de Knowledge, são testes clandestinos de bio-script DRE que cutucaram um fragmento dormente, uma das pistas de que a Sterling o procurava muito antes da data oficial.
- **-7:** surto na Catedral Atelaiá (morte Hilário Tepenkov, sobrevivência Bento aos 7), a primeira manifestação registrada oficialmente.
- **-3:** a data oficial do achado. É mentira: o Sterling persegue o Patch-Zero desde menino, e o jogador monta a data verdadeira juntando os documentos. O Cauã desconfia, sem prova.
- **-0.25:** Patch-Zero escapa por acidente da contenção Sterling, no laboratório da Cúpula, onde uma equipe herdada da Core-Synth tentava domá-lo desde o achado oficial.

Manifestação multi-canal canônica em quatro vetores:

1. Texto glitchado em terminais e in-world docs.
2. Sussurro de áudio em frequências subliminares (gravado pela Matriz Ortodôntica de Gus desde o Dia 1, sem que ele perceba; a Linda é a primeira a ouvi-lo).
3. Persona dialogável que aparenta interlocução (atrai e confunde).
4. Bug de Perlin noise em zonas específicas da Selve Profunda (ruído determinístico vira ruído genuíno).

A função narrativa de Patch-Zero é ontológica: confronta o pressuposto canônico de que tudo é computável. O nome "Patch-Zero" é do Gus; a empresa usa só um código. É a última luta do jogo: quando o Sterling cai, a arena da Cúpula vira floresta, e o grupo enfrenta o Patch-Zero com os cinco. O ending principal sela Patch-Zero (não o destrói); a variação Ouro entrega contenção mais limpa, a Bronze deixa fissura aberta para sequel.

### A camada gnóstica (um fio só)

O Yaldabaoth, os arcontes, o Pleroma e a Barbelo ficam no jogo, amarrados à história principal por um fio só: o Seu Bertoldo, o velho da praça, é a pista plantada desde os primeiros minutos, e é ele quem diz que os arcontes são ladrões de nomes, que carregam nomes que não são deles. O jogo deixa claro que a criança enfrenta o usurpador, não o dono do nome. O Seu Bertoldo conhece o Gus e finge que não em público: observava o menino do xadrez e nunca se mostrou, e o motivo é mistério. Detalhe em `docs/narrative/deep/antagonists/` (demiurgo, arcontes, pleroma-setiano, barbelo) e `docs/narrative/characters/bertoldo-platao.md`.

## §7. Cidades, settings, Catedrais

### Quatro cidades canônicas

1. **GusWorld City** (-150 fundação Setor Tavus por Gustaf I Tavus Vance; -140 fundação formal sobre sítio Neo-Sylvania de superfície). Cidade-âncora. Hub navegável evolutivo do jogo.
2. **Polis-Vermelha** (-130 fundação coletivista central planejada; 128 anos de deriva institucional progressiva; queda em -2). Off-screen; aparece por sussurro de rádio na Zona do Silêncio (foreshadow F104) e por refugiada Otília Vermelha (busca filha em GusWorld City).
3. **Cidades-Gêmeas Norte+Sul** (-120 fundação federativa descentralizada). Transmissão analógica esporádica via rádio Underground (Lazar Tovrov norte, Penha Cintra sul).
4. **Heliópolis-Nova** (-120 fundação; capturada por Sterling na Era 3). Eufemismo corporativo recorrente: "transferido para Heliópolis-Nova" significa, no Manual Octantes Reabsorção (DD-021), desaparecimento opaco.

### Oito settings de jogo (Pillar 5 multipolar)

1. **GusWorld City (Núcleo Metropolitano)** + Gus. Hub central. Sub-locais canon: Praça da Compilação, Tetra-Torre Janelarum, Mercado da Sucata Honesta, Edifício Vance, Setor Tavus, Anel Verde, Cúpula Sterling.
2. **Catedrais Neo-Sylvania** + Bento. Estrutura litúrgica Era 1 preservada.
3. **Dutos Infernais** + Cauã. Subterrâneo industrial-arcano com pilares Era 1 visíveis. Subestação 7 (destruída -5) e mentora Vespa Calderón.
4. **Setor Mirage** + Iara. Distrito de ofuscamento holo-publicitário, Cult Mirage opera ali.
5. **Periferia** + Dante. Cooperativismo familiar destruído pela Sterling; sub-locais canon: Subestação 11, Oficina Alencar (abandonada funcional, usada pelo Dante como disfarce).
6. **Zona do Silêncio** + Linda. Distrito acusticamente morto (Operação Espelho Acústico Sterling). Estação Espelho Acústico (Posto 7), Câmara do Equinócio Acústico (descoberta por Joaquim Bartolomeu em -3).
7. **Selve Sombria** + Jaci. Floresta tecnorgânica. Sub-locais: Trilha dos Pioneiros (50 placas de latão Era 2), Caverna dos Perdidos (cela da Edilma no Ato 3; morte do Dante no ramo da redenção com sucesso).
8. **Selve Profunda** (fim da viagem no Ato 3: a última masmorra fica no coração dela). Núcleo Kernbrot Interno. À entrada, o Vilarejo Pelicano Branco: os registros da fundação o põem na borda da Selve Sombria, e ninguém no vilarejo lembra de ter se mudado. A volta é pelas drenagens, que depois viram atalho, até debaixo da Cúpula, onde é a última luta.

A **Orla Recursiva** (Rio Verdor, Rio Vesperal, Rio Lentíssimo, todos com coastline fractal Mandelbrot) é área própria do mapa.

### Catedrais Neo-Sylvania (canon §2 deep-lore)

Estrutura Era 1 (origem -950) com oito catedrais canônicas: as cinco conhecidas abaixo, a Catedral Submersa e duas perdidas; a Catedral-Mãe, origem delas, fica fora das oito. Cada catedral menor tem uma face na cidade e uma raiz na floresta, ligadas por baixo:

- **São Camilo** (subroutine acústica): saqueada por operação Sterling em -8; a sede primaz da Ordem Recursiva vive escondida num anexo no Núcleo.
- **Quarta** (subroutine archive lítico, nome próprio perdido em inscrição parcial): sede informal Ordem.
- **Quinta** (subroutine calendário, nome próprio perdido em inscrição parcial): sede informal Ordem.
- **Atelaiá** (subroutine irrigação): saqueada por operação Sterling em -3.
- **São Vargas** (subroutine sementeira): saqueada por operação Sterling em -3.
- **Catedral-Mãe** (mainframe litúrgico, lacrada por dentro em -750; havia gente vivendo dentro dela, e os Vance são os que saíram): fora das oito, é a origem delas, submersa em lugar desconhecido; lendária (adjetivo comum, distinto do nome próprio **Era Lendária** — ver §1 e `docs/narrative/timeline.md`), possivelmente afundada. Cristal piezo pareado Boca-da-Funda preservado em câmara central (calibrado originalmente pelo Helíaco Vyr, Primeiro Cantor-de-Pedras Era 1).

## §8. Famílias-Pilastra (axiologia binária)

Oito linhagens canônicas que atravessam as três eras como rede de aliados externos das instituições centrais. Mapeamento axiológico binário (canon 2026-05-17): cinco linhagens de boa evolução (libertário-empresarial-familiar) e três de evolução ambígua (com ramos capturados por estruturas más).

**Boa evolução (cinco):**

1. **Tavus Vance.** Linhagem do protagonista. Fundador Era 2 Gustaf I (-150). Sangue dragon Era 1 (Pyotor I Draco Vance, Vyrdragon). Transmissão geracional de saber técnico-empresarial e propriedade pequena.
2. **Berenger.** Mercado da Sucata Honesta (Inácia Berenger preserva peças Apex-Data Era 2 como propriedade comercial pequena, não absorvida pela Sterling). Cauã herdeiro; irmão Davi morto pela Sterling em -5.
3. **Chevalier.** Linhagem litúrgico-técnica Era 1 e Era 2 (Atelaiá Chevalier codificadora-mãe do Asmódico moderno em -115; Eusébio Argéndia-Chevalier codificador prático). Bento herdeiro presente.
4. **Argéndia.** Calíope Argéndia §6.6 Era 1, rede de aliados externos da Ordem Recursiva embrionária com transmissão geracional preservada por três gerações sucessivas testadas. Continuidade via vilarejos-fronteira pós-Êxodo (Vilarejo do Acaceiro Antigo).
5. **Ferraz.** Vilarejo do Vale Ferraz (variedade canônica de milho ferraz). Descendência direta da Família-Pilastra Ferraz Era 1.

**Ambíguas (três):**

6. **Neumann (ramo Heliópolis):** ramo capturado pela Sterling em Heliópolis-Nova. Ramo livre (Otmar e Linda Neumann em GusWorld City, descendentes de Tamara Neumann engenheira-mãe Era 2 criadora canônica do Óxido; Brígida, mãe da Linda, é Neumann por casamento) preserva linha técnica analógica.
7. **Vanderbist (ramo industrial):** ramo industrial capturado por contratos Sterling. Ramo livre Pelicano Branco (Anciã Mariana, Jaci, descendentes de Anhuera Vanderbist catalogadora da Orla Recursiva -95) sustenta vilarejo-fronteira por propriedade familiar dos cultivos.
8. **Cardoso (ramo Polis-Vermelha):** ramo absorvido pela administração coletivista de Polis-Vermelha em -130 e em deriva por 128 anos até a queda de -2. Ramo livre dispersou-se em refugiados (rede esparsa, Otília Vermelha entre eles).

## §9. Ordem Recursiva e o Selo dos Quatro Instrumentos

A **Ordem Recursiva** é facção canon de cooperação espontânea austríaca. Não confundir com a Ordem consolidada Era 1 (que centralizou progressivamente sob Hyperion Vyrcátrix até colapsar no Êxodo de -720): a Ordem Recursiva presente é refundação descentralizada, baseada em mestre-aprendiz por contrato voluntário, propriedade do ofício como capital humano transmissível, rede de catedrais menores sem hierarquia coerciva única.

Liderança presente: **Mestre-Hierofante Velhusto** (sobrenome próprio não-canonizado in-world por tradição cerimonial; mestres altos abandonam o sobrenome ao alcançar o título, conservando apenas o nome cerimonial). Mentor distante de Bento. Mantém biblioteca canônica.

Aprendiz canon de relevo: **Beatriz Pólvora** (aprendiz do Bento, no segundo ano de aprendizado).

### Selo dos Quatro Instrumentos (canon Pillar 3, motivo visual apenas)

O selo da Ordem Recursiva é composto por quatro instrumentos canônicos dispostos em arranjo:

1. **Esquadro** (medida do ângulo reto)
2. **Compasso** (medida do círculo)
3. **Cinzel** (corte da pedra bruta)
4. **Martelo** (impulso do cinzel)

O selo aparece visualmente em paramentos litúrgicos, em pavimentação de pátios, em estampas de cartões, em estandartes. **NÃO se explica o selo literalmente no jogo**; aparece como elemento de mundo. Leitor familiar reconhece a iconografia; leigo registra apenas como signo litúrgico de uma ordem fictícia.

O Gus acha um selo mais velho, com um quinto instrumento, o prumo; nada é dito em palavras.

## §10. Camadas pervasivas (densidade canônica ~10 a 15%)

Duas camadas operam em sobreposição contínua a todo o canon, sem nunca serem narradas diretamente.

**Camada 1 (matemática rígida da natureza):**

Uma sequência numérica recorrente (1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144) impregna a malha do mundo. Espirais de caracóis e nautilus na Selve, pétalas de girassol, números em datações canônicas (mortalidade reduzida 89% na inovação Yakov; 89 anos canon da Anciã Mariana Vanderbist; cordão de 89 nós que o Gus herda do Dante no ramo da redenção com sucesso; 144 organismos catalogados por Anhuera Vanderbist na Orla Recursiva). Compassos sonoros 5/8 e 13/16 em trilhas específicas. Proporções arquitetônicas (21 quadras iniciais do Setor Tavus em razão acaceiro). HP, dano, loot, XP eventualmente em valores da sequência. Motivo discreto, nunca verbalizado diretamente; leitor atento percebe, leigo registra como números naturais.

**Camada 2 (cerimonial fundadora):**

Iconografia litúrgica derivada do Selo dos Quatro Instrumentos manifesta-se em superfícies visuais e numéricas. Pavimentação tesselada de pátios cerimoniais (xadrez quadrado preto e branco), ashlar bruto e ashlar polido lado a lado em paredes de catedrais (pedra rude e pedra trabalhada como símbolo de progressão de ofício), degraus em séries de 3-5-7 em entradas de templos, referências à 47ª proposição de Euclides em diagramas de Codex, cordão de 89 nós como objeto litúrgico (no ramo da redenção com sucesso, o Gus o carrega no pulso esquerdo desde a morte do Dante; Vespa Calderón guarda o de Calixto Rivaz; Mara Bento, Helga Riza, Lazar Tovrov, Joaquim Bartolomeu ostentam variações), acaceiro de tronco vermelho como árvore-âncora em vilarejos descendentes do Êxodo, coluna quebrada em representações da Catedral-Mãe submersa, Colunas Boróstoma e Janor como par fundador em pórticos cerimoniais. O Helíaco Vyr (Primeiro Cantor-de-Pedras Era 1, calibrador do par Boca-da-Funda) ecoa o arquétipo lendário fundador como personagem-pivô da camada.

Esses sinais, espalhados por todas as facções, são o que sobrou de uma irmandade mais velha que todas elas: é o segundo grande mistério do jogo. O Gus, que usa a grade de nove casas e a bússola sem saber, é quem pode lê-los. Os sinais entram na lista de pistas (`docs/narrative/foreshadowing.md`, F138 e F139), e onde cada um se paga ainda não foi escolhido.

## §11. Era Sterling (timeline -25 a 0)

Cronologia compacta do antagonismo central. Datas em ano relativo ao presente do jogo.

| Ano | Evento canônico |
|---|---|
| **-25** | Tese de Sterling Locke sobre DRE rejeitada por consenso institucional. |
| **-22** | Sterling assume CTO da Apex-Data. |
| **-19** | Apex-Data declara Chapter 11; Sterling articula aquisição predatória. |
| **-12** | Sterling Corp formalmente fundada (sobre cadáveres de Apex, Nexus-Cloud, Core-Synth Bio-Tech). |
| **-8** | Cooperativa Alencar destruída por engenharia financeira (Diretor Theodoro Calveri assina). Batida Sterling Corp + FIR à casa Neumann no mesmo ano: toca-discos histórico apreendido (Linda tem 4 anos). Surto silencioso no Pelicano Branco, que o Underground atribui ao Patch-Zero (mortes Lia e Solano Vanderbist, Jaci órfã aos 3). Saque Sterling à Catedral São Camilo; a sede da Ordem Recursiva passa a viver escondida num anexo no Núcleo. |
| **-7.5** | Salviano Alencar morre, seis meses depois da destruição da cooperativa. Vorto aborda Dante (5) no funeral. |
| **-7** | Surto Patch-Zero na Catedral Atelaiá. Hilário Tepenkov morto. Bento sobrevive aos 7 (wound canônica adicional, antecedida pela morte do irmão-aprendiz sem nome). |
| **-5** | Davi Berenger (16) morto na Subestação 7 dos Dutos Infernais, alvo Sterling. Cauã (8) perde irmão. Dante (8) recrutado formalmente por Diretor Cassiano Vorto (FIR), que o abordara no funeral do pai. Pyotor e Gargi Vance separam-se amigavelmente (Gus tem 6). |
| **-3** | Saques coordenados Sterling à Catedral Atelaiá e à Catedral São Vargas. Joaquim Bartolomeu decifra a Câmara do Equinócio Acústico (Zona do Silêncio). |
| **-2** | Polis-Vermelha cai após 128 anos de deriva institucional coletivista. Refugiados em diáspora esparsa. |
| **-1** | Iara Koslov (11) deserta do Cult Mirage. Anciã Mariana Vanderbist levanta sementes-relíquia em Pelicano Branco. |
| **-0.5** | Aldebrando Chevalier (pai de Bento) morre. Felippe (figura paralela canon) morre. |
| **-0.25** | Patch-Zero escapa por acidente da contenção Sterling na Cúpula, operada por equipe herdada da Core-Synth. |
| **0** | Presente do jogo. Gus tem 11 anos. |

## §12. Arco principal (síntese)

Estrutura canon de três atos sobre oito beats Kishōtenketsu, com o Cauã recrutado na abertura e os outros companions em ordem livre em B.6.

**Ato 1 (setup).** Gus opera scripts locais a partir do apartamento Vance, do Setor Tavus, do Mercado da Sucata Honesta. O sumiço do Brunus, mentor de poucas semanas, abre o jogo; o pai sabe mais do que diz. Na missão de abertura, nos Dutos, o Gus conhece o Cauã, o primeiro companion. Descobre o silêncio sistemático nas Catedrais saqueadas (Atelaiá, São Vargas, São Camilo) e o eco off-screen da queda de Polis-Vermelha como sinal de algo maior; padrão de operação Sterling começa a se desenhar pela soma dos casos individuais (Davi Berenger, batida Neumann, Cooperativa Alencar).

**Ato 2 (confronto).** Os outros cinco companions recrutados em rota livre. Cada arco de companion abre um setting (Catedrais via Bento, Dutos via Cauã, Setor Mirage via Iara, Zona via Linda, Periferia via Dante, Selve via Jaci) e deixa uma perda sem volta. O Brunus está sempre um passo à frente: deixa rastros em cada região. Sterling Corp emerge como antagonista articulado, FIR como vassalo regulatório, Cult Mirage como culto manipulador, Underground do Silêncio como rede aliada descentralizada. Patch-Zero manifesta em quatro canais (texto, áudio, persona, bug Perlin) sem ser nomeado pela maioria da população. A telemetria do Gus degrada três recrutamentos depois da entrada do Dante ou no fim do último arco do Ato 2, o que vier primeiro, e o Gus culpa o Patch-Zero.

**Ato 3 (resolução).** Nas Catedrais de Silício, o reveal do Dante traidor e o mini-boss. A viagem termina na Selve Profunda, na masmorra final, onde se revela o motivo do Brunus, que reaparece no Ato 3 em todos os caminhos. Na Caverna dos Perdidos, a ameaça à mãe que o Dante escondia: no ramo da redenção com sucesso, a cena vem depois do ritual do Núcleo Kernbrot e antes da subida para as lutas, com a morte do Dante e o cordão de 89 nós entregue ao Gus, seguidos da escolha perdoar ou rejeitar; nos outros caminhos, o grupo só chega à Caverna depois do clímax. A volta é pelas drenagens até debaixo da Cúpula Sterling, e na arena vêm duas lutas seguidas, com ponto de retomada entre elas: a do Sterling, em chão de cidade, resolvida por **Dragon Victory** quando as pré-condições batem (ver `docs/narrative/deep/dragon-victory-deep.md`); e, quando ele cai e se descobre que o Patch-Zero o restaurou, a arena vira floresta e vem a última luta, contra o Patch-Zero, com os cinco. Patch-Zero **selado** (não destruído). Os finais se escolhem depois da luta, na própria arena: as três saídas aparecem ali, cada uma com a cara de uma rota, e ficam fechadas as que o jogador não abriu. O conhecimento abre as saídas, o jogador escolhe, e o Ouro exige resolver o padrão. Variação Ouro entrega contenção mais limpa, variação Bronze deixa fissura aberta.

**Triple hook pós-créditos canon:** stinger Patch-Zero ativo em rede paralela, entrada de diário sugerindo cidade-irmã ainda viva, e três linhas de texto na tela escura, sem dono declarado (F105, ambíguo deliberado).

---

**Cross-refs canônicas:**

- `docs/design/pillars.md` (5 pillars detalhados v1)
- `docs/narrative/lore-bible.md` (deep-lore Era 1 / Era 2 / Era 3)
- `docs/narrative/factions.md` (7 facções com NPCs, tradições, histórico)
- `docs/narrative/timeline.md` (50+ eventos canônicos das 3 eras)
- `docs/narrative/characters/` (8 fichas canônicas detalhadas)
- `docs/narrative/arco-principal.md` (8 beats Kishōtenketsu + 3 endings)
- `docs/narrative/environments/` (8 settings detalhados)
- `CHARS.md` (inventário canônico de personagens)
- `PLACES.md` (inventário canônico de lugares)
- `Resources/gusworld/_INDEX.md` (8 character specs canônicas)
