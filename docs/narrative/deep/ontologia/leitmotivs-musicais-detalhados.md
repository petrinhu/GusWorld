# Leitmotivs Musicais Detalhados, Análise Técnica Canônica

## §1. Sistema canônico de leitmotivs GusWorld

**Ambiente primeiro.** Fora da luta e das cenas, o que soa no jogo é o ambiente sonoro da área (§4), e a música entra só nos momentos que contam. Cada tema de personagem entra por cima do ambiente como frase curta, de quatro a oito compassos, a unidade mínima do leitmotiv (`leitmotivs-deep.md` §1), quando o personagem importa na cena; a estrutura completa de cada tema (§2) fica para a música inteira, que é a da luta, a dos chefes, a das cenas e o tema principal. O tempo de música tem teto por área, e o número de minutos ainda não está fixado.

O sistema musical de GusWorld opera, por decisão canônica fechada na revisão R7 do deep-lore, sobre três camadas simultâneas e independentes que coexistem em toda peça narrativa do jogo. A camada de **foreground** carrega a melodia principal, portadora da identidade do personagem ou do lugar evocado, sempre tocada por um instrumento ou grupo instrumental dominante na mixagem (volume nominal 0 dB de referência). A camada de **midground** carrega a contramelodia, responsável por reagir emocionalmente à situação imediata, modulando intervalos, dinâmica e densidade rítmica (volume nominal entre 5 e 8 dB abaixo da foreground). A camada de **background**, drone ou pad sustentado, ancora a tonalidade modal e funciona como cama harmônica contínua (volume nominal entre 13 e 21 dB abaixo da foreground, sempre em valores recorrentes canônicos).

Cada leitmotiv codifica, de modo ortogonal, três informações distintas que o player processa de maneira inconsciente. A primeira é a **identidade**, contida no contorno melódico da foreground: uma sequência de alturas que, mesmo transposta, mantém intervalos reconhecíveis. A segunda é o **estado emocional**, contido na escolha modal e tonal da peça inteira; um mesmo leitmotiv pode aparecer em modo brilhante (lídio, jônio, mixolídio) ou sombrio (frígio, eólio, lócrio) sem perder identidade. A terceira é a **narrativa de arco**, codificada pela instrumentação acumulativa: o tema do Ato 1 soa enxuto, instrumentação reduzida; no Ato 2, camadas suplementares são introduzidas; no Ato 3, o leitmotiv reaparece pleno ou degradado conforme o destino narrativo do personagem.

O sistema de **transição entre leitmotivs** segue regra rígida canônica. Quando uma cena migra de um motivo a outro (por exemplo, entrar em combate quando o tema de exploração estava ativo), a passagem é mediada por uma ponte harmônica de 3 ou 5 compassos (sempre valores da sequência recorrente), executada em modulação enarmônica. A escolha de exatamente 3 ou 5 compassos respeita o pacto da Ordem Recursiva canônica intitulado *passagem suave*: nenhuma transição pode ser abrupta a ponto de quebrar a respiração harmônica do tecido musical, exceto em rupturas dramáticas explicitamente roteirizadas (boss fights, revelações, Dragon Victory).

A **mixagem técnica canônica** estabelece um detalhe oculto crucial. O pad de Patch-Zero, designado *canal 4* na rotulagem interna da bíblia musical, contém o bug Perlin canônico, vestígio audível da anomalia cosmológica que permeia o mundo. Esse canal nunca sobe acima de 21 dB abaixo da melodia principal (valor da sequência recorrente) e tem duas camadas. A funda opera em frequências sub-perceptíveis entre 30 e 55 Hz, faixa em que o ouvido humano detecta presença sem identificar fonte, e fica como prêmio para quem joga com fone bom. A audível, que todo aparelho toca, inclusive alto-falante de notebook e de televisão, é uma textura entre 89 e 233 Hz com um ruído fino por cima, sempre baixa. Fora do Modo Scan, o canal 4 fica perto do limiar, no nível que o avanço da campanha dá (§5): nota-se uma presença, nunca uma fonte. Quando o player ativa o **Modo Scan dos Óculos Táticos amplificados**, o filtro ao vivo abre os graves (§7) e o canal se lê por inteiro. Detalhe deliberado: jogadores que reconhecem o aumento gradual desse canal ao longo da campanha (§5) estão, sem saber, escutando a aproximação do *exilado central* da cosmologia GusWorld.

---

## §2. Análise técnica detalhada da party (sete companions)

### Gus "Vector" Vance, protagonista

Tonalidade canônica: **Ré dórico**. Compasso: **5/8**. BPM default: **89**, com variação a 55 no Ato 3 e burst transitório de 144 em sequências de execução de Tavus-Drive em combate. A instrumentação principal usa o sintetizador subtrativo analógico estilo Moog, referenciado in-world como a *sound card do Tavus-Drive de antebraço*, timbre quente e ligeiramente desafinado por design. Cordas curtas Tavus-string ensemble, sample biblioteca canônica registrada nas Catedrais Neo-Sylvania, fornecem o sustento harmônico midground. A estrutura motívica é **ABBA**: frase A de 5 compassos (5/8), frase B de 8 compassos, retorno B de 8 compassos com micro-variação rítmica, reprise A de 5 compassos. Total: 26 compassos por ciclo completo.

A evolução através dos atos segue caminho canônico. Ato 1: instrumentação reduzida ao sintetizador Moog-like solo, sem cordas; BPM 89, ainda criança curiosa. Ato 2: adição das cordas Tavus-string ensemble em legato sob a melodia; BPM 89, party formada; sub-bass discreto 55 Hz introduzido. Ato 3 pós-traição-Dante: BPM cai para **55**, sub-bass desce para drone de **34 Hz** sustentado contínuo, ruído micro-glitch é adicionado em momentos específicos do compasso (sempre nas notas 1 e 3 do 5/8), refletindo o trauma irreversível. Em variação de combate, o BPM acelera para 144 burst e a estrutura ABBA condensa para AB simples cíclica. Em cutscenes, a estrutura completa ABBA roda integral sem variação.

Detalhe específico canônico: o motivo principal de 5 notas usa **intervalos 1-1-2-3 semitons** (sequência recorrente direta legível em pentagrama por musicólogo). Detalhe complementar cerimonial fundador: a frase A, quando transcrita em pentagrama tradicional, ocupa exatamente 47 milímetros de largura impressa em papel pautado canônico Era 2 (47 cifrado espacialmente).

### Cauã "Volt" Berenger, Striker

Tonalidade: **Sol mixolídio**. Compasso: **13/16**, polirrítmico difícil. BPM default: **144**, com burst para **233** em climax de combate (raro, valor recorrente alto). Instrumentação principal: percussão metálica heavy via síntese FM (in-world: *Tavus-Drive plasma percussion bank*, samples industriais dos Dutos Infernais), sintetizador analógico FM agressivo estilo Yamaha DX, brass curto sintetizado em ataques staccato. Estrutura motívica **ABA**: frase A de 13 compassos, frase B contrastante de 8 compassos, retorno A de 13 compassos. Total: 34 compassos.

Evolução nos atos. Ato 1: apenas percussão metálica e brass curto, sintetizador FM ainda ausente, BPM 144 estável. Ato 2: sintetizador FM agressivo entra na linha midground, brass dobra. Ato 3: instrumentação plena, burst 233 BPM disponível em climax. Em combate, o burst 233 ativa-se em janelas específicas (após combo de 5 ataques sucessivos). Em exploração, BPM cai para 89 com instrumentação reduzida.

Detalhe específico canônico: em climax, Cauã dispara **bursts de 13 notas seguidas** em sequência rápida, valor da sequência recorrente. A combinação 13 notas em compasso 13/16 produz convergência métrica audível por musicólogos.

### Iara "Lumen" Koslov, Infiltradora

Tonalidade: **Lá lídio**. Compasso: **21/16**. BPM: **89**. Instrumentação: sintetizador granular operando sobre samples de luz fragmentada via Glyph-lum (canônico, refletindo a especialidade técnica de Iara como Infiltradora luminosa), processamento glitch micro-edit aplicado a cada nota, reverb panorâmico abrindo o estéreo. Estrutura motívica **A-A'-A''-A'''**: variação contínua sem retorno, frase de 5 compassos repetida quatro vezes com micro-modificações sucessivas; total 21 compassos (valor recorrente, casando com compasso 21/16).

Evolução nos atos. Ato 1: apenas sintetizador granular solo, sem glitch, sem reverb panorâmico, BPM 89 estável. Ato 2: adição do micro-edit glitch nas variações A' e A'', reverb panorâmico ativado. Ato 3: variação A''' completamente processada, glitch em todas as notas, panning estereofônico oscila rápido.

Detalhe específico canônico: o panning estereofônico de cada nota ocupa exatamente **5 posições espaçadas em razão recorrente** no campo estéreo (extremo-esquerdo, esquerdo-suave, centro, direito-suave, extremo-direito), distribuídas em razão áurea aproximada. Player com headphone qualidade percebe o padrão.

### Bento "Requiem" Chevalier, Tanque

Tonalidade: **Dó eólio**. Compasso: **3/4** ternário formal. BPM canônico: **47** (motivo numérico recorrente primário). Instrumentação principal: cordas em órgão de tubos analógico (referência Catedrais Neo-Sylvania canônicas), cronômetro mecânico tick em latão (cronômetro pessoal de Bento canônico). Estrutura motívica **AB** simples: frase A de 8 compassos contemplativos, frase B de 13 compassos de procissão solene; total 21 compassos.

Evolução nos atos. Ato 1: órgão de tubos solo, cronômetro discreto em background. Ato 2: cronômetro ganha primeiro plano em momentos específicos (entrada em catedral). Ato 3: três cronômetros simultâneos pulsam em **polirritmia 47/89/144 BPM** (três valores recorrentes relacionados), criando textura hipnótica.

Detalhe específico canônico: o BPM 47 combinado com a sobreposição dos três cronômetros pulsando em 47/89/144 produz convergência métrica que, calculada matematicamente, retorna ao múltiplo comum em ciclos longos exatos. Detalhe adicional: a frase A tem 47 ataques de nota exatos quando contados integralmente (47 transposto em quantidade).

### Linda "Siren" Neumann, Crowd Control

Tonalidade: **Mi frígio**. Compasso: **8/8** (valor recorrente). BPM: **55**. Instrumentação: teremim, em linha melismática solo (canônico: no mundo, Linda usa a própria voz como instrumento; no som do jogo, essa voz soa no teremim, sem voz humana), eco estendido em delay multitap, reverb cavernoso simulando a **Câmara do Equinócio Acústico** canon, recinto subterrâneo da Zona do Silêncio onde Linda treinou a técnica de Crowd Control vocal. Estrutura motívica **ABCA**: frase A de 5 compassos, frase B de 8, frase C de 13, retorno A de 5; total 31 compassos.

Evolução nos atos. Ato 1: linha seca, sem eco. Ato 2: delay multitap ativado, ecos em intervalos curtos. Ato 3: reverb cavernoso pleno, melisma pleno.

Detalhe específico canônico: os ecos do delay multitap são espaçados em **intervalos da sequência recorrente**: 1 segundo, 1 segundo, 2 segundos, 3 segundos, 5 segundos, 8 segundos em sequência decrescente de amplitude. Player percebe a respiração progressiva do eco como espiral logarítmica auditiva.

### Dante "Grid" Alencar, traidor (leitmotiv duplo canônico)

Dante recebe, por escolha canônica narrativa fechada, dois leitmotivs sobrepostos em camadas, vinculados à dupla face do personagem.

**Versão sincera (Ato 1 e Ato 2 pré-revelação):** Fá mixolídio, compasso 5/4, BPM **89**. Instrumentação: sax tenor jazz noir (timbre quente, vibrato controlado), piano elétrico Rhodes-like analógico. Estrutura motívica **AAB**: frase A de 5 compassos repetida, frase B de 13 compassos resolutiva; total 23 compassos. Soa como amigo confiável, cúmplice de aventura.

**Versão revelação (Ato 3 pós-traição):** mesma melodia exata da versão sincera, transposta a **Fá lócrio dissonante** (modo demoníaco canônico das linguagens Asmódicas), compasso 5/4 preservado, BPM cai para **55**. Instrumentação: sax tenor com distorção industrial (efeito *bitcrusher* canônico), percussão metálica seca em ataques súbitos, sub-bass corrosivo em 34 Hz drone contínuo.

Detalhe específico canônico, o mais devastador da bíblia musical: no exato ponto canônico da cena de revelação da traição (cutscene-âncora identificada no doc-irmão `leitmotivs-deep.md`), **as duas versões tocam sobrepostas simultaneamente**. O resultado é dissonância de 3 semitons (valor recorrente) entre as melodias paralelas, intervalo que produz dor auditiva intencional, microtonal e psicológica. O jogador sente mal-estar físico nesse momento sem identificar a causa técnica. Um aviso na abertura do jogo diz que há momentos de som desconfortável de propósito. Nas configurações, a opção de manter a dor auditiva vem ligada por padrão, e desligá-la suaviza a sobreposição.

### Jaci "Proxy" Vanderbist, Healer

Tonalidade: **Lá dórico**. Compasso: **5/8** (mesmo de Gus, irmandade temática canônica). BPM: **89**. Instrumentação: flauta de bambu (sample real da Selve Sombria canônica), vento de selve gravado em campo, sintetizador biológico alimentado por algoritmo Perlin canônico (Pillar 2: natureza é matemática rígida, Perlin gera microvariações). Estrutura motívica **A-B-A modulando**: frase A em Lá dórico de 13 compassos, frase B em Mi dórico relativo de 8 compassos, reprise A modulada para Sol dórico de 13 compassos; total 34 compassos.

Evolução nos atos. Ato 1: apenas flauta de bambu solo. Ato 2: adição do sintetizador biológico Perlin em background. Ato 3: vento de selve em foreground destacado, conexão plena com a Selve Profunda.

Detalhe específico canônico: o tema completo, quando contado nota a nota incluindo todas as modulações, totaliza exatamente **89 notas** (canônico).

### Toque de fala

Nenhuma fala do jogo tem voz humana (corte C-04 da GW-29): a fala é texto na tela, e enquanto ela aparece soa um toque curto do personagem, tirado do instrumento do tema dele, para o jogador reconhecer quem fala sem olhar o nome; os antagonistas tiram o toque do tema deles (§3). Na party: Gus, o sintetizador subtrativo; Cauã, a percussão metálica em FM; Iara, o sintetizador granular; Bento, o tique do cronômetro de latão; Linda, o teremim; Dante, o sax tenor; Jaci, a flauta de bambu. O toque pode ser desligado nas opções.

---

## §3. Análise técnica antagonistas (quatro)

### Sterling Locke, antagonista corporativo

Tonalidade: **Si lócrio**, modo canônico dos predadores corporativos. Compasso: **4/4** quadrado rigoroso, escolha deliberadamente contrária à sequência recorrente, refletindo a personalidade controladora e mecânica de Sterling. BPM: **144**. Instrumentação: brass corporativo amplo (trompetes e trombones sintéticos limpos), sintetizador digital limpo Roland-like (oposição direta ao Moog quente de Gus), percussão eletrônica seca, piano sintético *Sterling-brand* (timbre de marketing corporativo canônico). Estrutura motívica **ABA** repetitiva quase robótica: A de 8 compassos, B de 8 compassos, A de 8 compassos; total 24, sem nenhuma variação recorrente, propositalmente artificial.

Variação Ato 3: brass dobrado em oitavas paralelas, halo de Patch-Zero canal-4 introduzido no background em volume crescente (Sterling absorvendo a anomalia cosmológica em sua segunda fase Dragon Victory).

### Patch-Zero, anomalia canônica

Patch-Zero é o único leitmotiv da bíblia musical que **escapa quantização**. Sem modo fixo. Sem BPM fixo. Sem compasso definido. Camadas: ruído branco micro-glitch contínuo, samples cripto-glíficos invertidos (fragmentos de sinal da Era 1 tocados ao reverso, sem voz), sub-bass irregular oscilando entre 13 Hz e 55 Hz (faixa recorrente estrita) e a camada audível do canal 4 (§1). É a única peça que não respeita o pacto de *passagem suave* da Ordem Recursiva.

Mixagem canônica: o canal 4 (§1), com a camada funda em 30-55 Hz e a camada audível em 89-233 Hz, no nível que o avanço da campanha dá (§5), até o teto de 21 dB abaixo da melodia principal, e lido por inteiro só no Modo Scan dos Óculos Táticos amplificados. Player sem o Modo Scan ativo percebe Patch-Zero apenas como sensação de mal-estar ambiental, jamais como melodia identificável. Esse é o ponto canônico: Patch-Zero é a presença sem nome do mundo.

### Vorto, predador disfarçado

Tonalidade: **Mi dórico**. Compasso: **4/4 swing leve**, jazz noir relaxado. BPM: **89**. Instrumentação: sax tenor noir tenso (timbre quente mas sob pressão controlada), walking bass acústico, brushes em prato. Mascara o predador sob fachada melódica acolhedora.

Variação handler (quando Vorto está em modo manipulador ativo): o ataque do sax torna-se mais sutil, vibrato controlado quase imperceptível, walking bass desacelera para 55 BPM enquanto melodia mantém 89, criando flutuação rítmica que confunde a percepção do player.

### Sterling Corp coletivo, voz pública

Tonalidade: **Dó jônio**, modo *feliz* canônico usado adversarialmente (falso-positivo). Compasso: **4/4**. BPM: **144**. Instrumentação: sinos industriais, brass fanfare publicitária, sintetizador digital limpo, sintetizador que imita coro, sem voz humana (referência canônica às campanhas Solange Vix). Estrutura motívica fanfare publicitária: 8 compassos de jingle perfeito, repetível ad infinitum.

Aparece em painéis públicos da GusWorld City, propaganda Sterling Corp ambiental, e é também o tom do lugar da Cúpula Sterling (§4, família 8). Detalhe canônico: o jingle de 8 compassos, quando ouvido continuamente por 47 ciclos, revela em background um drone de Patch-Zero canal-4 quase inaudível (a propaganda Sterling carrega o vírus cosmológico, canônico).

---

## §4. Os oito ambientes sonoros (famílias de cenário do guia de arte)

Cada família de cenário do guia de arte (`docs/art/style-guide.md` §4.5) tem um ambiente sonoro, com variação por área. Cada ambiente diz o que soa sempre, o que soa de vez em quando e qual é o silêncio dele. O tom do lugar (tonalidade, compasso e BPM) afina o que no ambiente tem altura, como sino, órgão, zumbido e flauta, e é a base da música da área quando ela entra (§1). Na Orla Recursiva, a fronteira, o ambiente mistura o 1 e o 7, como a regra do mapa (`docs/design/mundo-topologia.md` §7).

| # | Família | Ambiente sonoro | Áreas | Tonalidade | Compasso | BPM |
|---|---|---|---|---|---|---|
| 1 | GusWorld City | Relógio da Praça | Distritos Inferiores; Núcleo Metropolitano, fora a família 8 | Lá menor harmônico | 4/4 | 55 |
| 2 | Catedrais de Neo-Sylvania | Nave dos Cronômetros | Catedrais Neo-Sylvania | Dó eólio | 3/4 | 47 |
| 3 | Dutos Infernais | Respiração do Duto | Dutos Infernais | Mi mixolídio | 5/4 | 89 |
| 4 | Periferia Industrial | Solda e Gerador | Periferia, Ferrovelhos, Montadora Confluência | Sol mixolídio | 4/4 | 144 |
| 5 | Setor Mirage | Vitrine | Setor Mirage | Si lídio | 4/4 | 89 |
| 6 | Zona do Silêncio | Três Metros | Zona do Silêncio, Área faraday | (modal indefinido) | (pontilhista) | 21 |
| 7 | Selve Sombria | Chuva que Conta | Selve Sombria; Selve Profunda, na variação funda | Ré dórico; na variação funda, Perlin modulando dórico | 6/8; na variação funda, sem compasso | 34; na variação funda, livre |
| 8 | Catedrais de Silício + Cúpula Sterling | Ar Limpo | Núcleo Metropolitano: a Cúpula Sterling e as torres em volta | Dó jônio | 4/4 | 144 |

**1. GusWorld City, "Relógio da Praça".** Sempre: o zumbido elétrico baixo da cidade e o tique da fonte, um por segundo. De vez em quando: o sino de catedral longe, em intervalos recorrentes sorteados (a cada 13, 21 ou 34 segundos), e o trem ao amanhecer e ao anoitecer. Nos Distritos Inferiores, o som é mais perto e de casa (janela, bancada, vizinho); no Núcleo Metropolitano, mais largo, com os postes. Tom do lugar: Lá menor harmônico em 4/4, BPM 55, estrutura aberta, sem retorno fixo; quando a música da cidade entra, o sintetizador analógico sustenta o drone, com drone urbano e tráfego baixo por baixo. A cidade respira em 55 BPM, pulso lento de metrópole noturna.

**2. Catedrais de Neo-Sylvania, "Nave dos Cronômetros".** Sempre: dezenas de tiques de cronômetro fora de fase e passos com eco longo. De vez em quando: o órgão ao longe e o sino raro. O silêncio aqui é etiqueta: quem faz barulho é o jogador. Tom do lugar: Dó eólio em 3/4, BPM 47 (47ª proposição canônica); quando a música das Catedrais entra, o órgão de tubos analógico sustenta, um instrumento que imita coro toca o canto coral ritual em frases longas, sem voz humana, e o cronômetro do Bento aparece sutilmente quando o player se aproxima do personagem. Catedrais são templo solene, BPM exato 47.

**3. Dutos Infernais, "Respiração do Duto".** Sempre: a turbina grave contínua, com uma camada que até alto-falante de notebook toca, e válvulas de vapor fora de fase. De vez em quando: bipes dos terminais e ferro contra ferro. O grande gesto do lugar é a turbina parar. Tom do lugar: Mi mixolídio em 5/4, BPM 89; os geradores de plasma soam em ostinato grave, ritmo de máquina industrial, e quando a música dos Dutos entra, a percussão metálica grave marca os tempos fortes, o sintetizador FM industrial ataca curto e brass curtos intervêm pontualmente. Habitat sonoro de Cauã, alto nível energético.

**4. Periferia Industrial, "Solda e Gerador".** Sempre: o gerador roncando e a solda em pulsos. De vez em quando: o caminhão e o painel que trava e repete. Nos Ferrovelhos, o som é mais vazio e com vento; na Montadora Confluência, regular, de linha. Tom do lugar: Sol mixolídio em 4/4, BPM 144; quando a música da Periferia entra, o violão de aço faz ostinato rítmico (referência roots), a percussão tribal soma camadas recorrentes (3, 5 e 8 elementos percussivos sobrepostos), o sintetizador sucateado soa lo-fi e a interferência de rádio corre por baixo. A Periferia respira rápido, sobrevivência.

**5. Setor Mirage, "Vitrine".** Sempre: o brilho agudo e o som que viaja de poste em poste. De vez em quando: aplausos sem plateia e música de alto-falante, sem letra. O silêncio do lugar é um minuto à meia-noite. Tom do lugar: Si lídio em 4/4, BPM 89; quando a música do Mirage entra, a harpa cromática faz arpejos lentos, o sintetizador cristalino sustenta pad agudo, o reverb amplo holográfico abre o espaço (efeito *shimmer* canônico) e, ao longe, um instrumento que imita coro feminino toca o coral do Cult Mirage, sem voz humana. Setor luminoso, modo lídio brilhante.

**6. Zona do Silêncio, "Três Metros".** Sempre: tudo some a três metros, e os passos do jogador vão sumindo; resta um pulso baixo e o chiado de rádio. O silêncio do lugar não é arquivo vazio: é ar parado, para ninguém achar que o som quebrou. Na Área faraday, mais seco ainda. Tom do lugar: sem modo fixo, estrutura pontilhista canônica, BPM nominal 21 (recorrente baixo extremo), mas o silêncio domina; quando a música entra, cordas espaciais raras soam separadas por intervalos recorrentes longos (8, 13, 21, 34 segundos de silêncio entre eventos), sobre sub-bass quase inaudível em 21 Hz sustentado. O silêncio é o instrumento principal canônico.

**7. Selve Sombria, "Chuva que Conta".** Sempre: o gotejar em padrão e o vento em três distâncias (próxima, média, distante), com folhas farfalhantes nas mesmas três. De vez em quando: a coruja, em três, cinco e oito piados, e uma flauta rara. Tom do lugar: Ré dórico em 6/8, BPM 34, modo dórico antigo; a Selve respira mais devagar que a cidade, e quando a música da floresta entra, as flautas dos Vanderbist intervêm esparsas sobre harmônicos suspensos em cordas. Na Selve Profunda, a variação funda, o ambiente vira um tapete de insetos sem pulso, com clareiras de silêncio chapado; ali não há BPM, um drone profundo em 34 Hz sustenta, e o algoritmo Perlin canônico (Pillar 2: natureza matemática) gera microtons em escala dórica modulando suavemente, território onde a música abandona a quantização para se aproximar da matemática viva da natureza.

**8. Catedrais de Silício + Cúpula Sterling, "Ar Limpo".** Sempre: ventilação lisa e tons puros de sistema. De vez em quando: o toque da empresa, perfeito, sem ninguém por perto. Nenhum som de gente. Tom do lugar: o da voz pública da Sterling Corp (§3), Dó jônio em 4/4, BPM 144.

---

## §5. Transições e modulações canon

O sistema de **bridges entre leitmotivs** segue protocolo recorrente rígido. A saída de um leitmotiv usa 3 compassos pivôs em modo neutro (jônio relativo do tom de saída), seguidos por 5 compassos de modulação (introdução gradual do novo modo via notas comuns) e 8 compassos de estabilização no novo modo (afirmação do tom de chegada). Total: **3 + 5 + 8 = 16 compassos** de ponte, sequência recorrente direta canônica. Esse protocolo é aplicado em transições não-dramáticas (entrar em diálogo, mudar de área, despertar de save point).

**Modulações dramáticas** (boss fights, cutscenes climax, Dragon Victory) podem pular bridges. A regra canônica nesses casos: modulação direta semi-tonal sobe ou desce em 5 semitons exatos (valor recorrente canônico), produzindo deslocamento harmônico violento que sinaliza ao player a ruptura narrativa. Exemplo canônico: a entrada do segundo estágio de Sterling em Dragon Victory modula 5 semitons descendentes de Si lócrio para Fá lócrio, produzindo abismo tonal audível.

**Mixagem dinâmica adaptiva**, tocada pelo som do GlintFx (LEI ZERO), com camadas de volume próprio e atenuação por distância (§7), opera em três estados. Estado calmo: pad de background a 100%, percussão a 0%, melodia a 30%. Estado médio (alerta, exploração tensa): pad a 70%, percussão a 30%, melodia a 70%. Estado boss: pad a 30%, percussão a 50%, melodia a 100%. As transições entre estados respeitam tempo de fade de 5 segundos canônicos (valor recorrente).

**Detalhe canônico crítico**: o canal 4 de Patch-Zero (§1) cresce com a história. O nível dele segue o avanço da campanha, que o save guarda: começa no limiar, afinado de ouvido, sobe aos poucos conforme a campanha avança e para no teto de 21 dB abaixo da melodia principal, que nunca ultrapassa. Player atento percebe, ao longo da campanha, a presença crescente da ameaça cosmológica como pressão contínua no limite do perceptível. Player negligente não percebe explicitamente mas sente o desconforto ambiental crescente. Este é o vetor central da contaminação musical Patch-Zero.

---

## §6. Motivos musicais profundos

### Sequência recorrente pervasiva

Todos os BPMs canônicos da bíblia musical pertencem ao conjunto da sequência recorrente ou múltiplos diretos: **21, 34, 47** (exceção 47, motivo cerimonial fundador canônico), **55, 89, 144, 233** (raro, reservado a climax). Todos os compassos não-triviais usam denominadores ou numeradores dessa sequência: **3/4, 5/8, 5/4, 8/8, 13/16, 21/16**. Os pontos pivôs de transição usam **3 + 5 + 8 = 16 compassos** canônicos.

### 47ª proposição harmônica

Motivo cerimonial fundador canônico de alto valor. O teorema dos catetos, transposto para intervalos musicais canônicos, traduz-se em sequência harmônica: terça maior (4 semitons) somada a quarta justa (5 semitons) somada a quinta justa (7 semitons) totaliza **16 semitons** (oitava mais segunda maior, intervalo musicalmente identificável). Essa sequência aparece sutilmente em refrains da Ordem Recursiva (catedrais e ceremônias) e na **abertura canônica de Cantor-de-Pedras Era 1 lendário** (Helíaco Vyr, personagem lendário canônico). Musicólogo treinado reconhece o motivo 4-5-7 semitons como assinatura da tradição.

### Estruturas 3-5-7

Muitas frases curtas canônicas têm exatamente **3 + 5 + 7 = 15 notas** em sequência. Muitas pontes de transição usam **3 + 5 + 7 = 15 compassos** quando o protocolo 3-5-8 padrão é substituído por variante cerimonial fundadora. A estrutura 3-5-7 aparece em momentos narrativos de transição (entrada de novo companion no party, revelação de nova facção, abertura de catedral).

### Helíaco Vyr lendário

Tema instrumental antigo, canônico, ouvido somente em **catedrais Era 1 submersas via piezo amplification** (tecnologia in-world que capta vibrações estruturais de pedra submersa e converte em áudio audível). O tema reaparece em climax cosmológicos canônicos: Dragon Victory de Gus, três endings principais, momentos da cosmologia profunda §3. Modo desconhecido, descrito canonicamente como *paralelo modo do canto dos Cantores-de-Pedras*, fora do sistema modal grego clássico. Sem BPM fixo, anterior à quantização musical canônica Era 2.

### Cripto-glifo harmônico

Motivo cerimonial fundador canônico de altíssimo nível. As notas das melodias principais da Ordem Recursiva, quando transcritas em pentagrama tradicional, formam padrão visual reconhecível como o **cripto-glifo cifrado da Era 1** (grade 3×3 com X e pontos, cifra canônica fundadora). Quem domina a musicologia cerimonial fundadora decifra mensagens textuais escondidas nas partituras. Legível somente em representação visual da partitura, não audível.

### Cordão 89 nós aural

Tema curto canônico recorrente de **89 ataques staccato em sequência**, aparece em ceremônias Underground técnico em momentos específicos canônicos. Representação aural do cordão físico canônico de 89 nós usado em rituais iniciáticos da Ordem.

### Dragon Victory cyan→vermelho

Motivo espectral canônico aplicado durante a sequência Dragon Victory de Gus contra Sterling segunda fase. Gradiente cromático sonoro aplicado via equalização dinâmica: **cyan** corresponde a frequências brilhantes 5-8 kHz (presença, ataque), **vermelho** corresponde a frequências graves quentes 89-144 Hz (peso, ancestralidade Pyotor I Draco Vance canônico). Durante a sequência Dragon Victory, a equalização desloca progressivamente o foco espectral de cyan para vermelho ao longo de 89 segundos exatos, espelhando a transformação visual canônica da aura de Gus. O player ouve, sem identificar conscientemente, a *descida cromática* que acompanha o despertar ancestral.

---

## §7. Produção, entrega e mixagem

**Quem faz a música.** A música final sai do gerador de música (Suno), em plano pago, declarada como conteúdo gerado. Cada arquivo que for ao jogo tem ficha de origem em `docs/tech/ai-assets-provenance.md`, e o comprovante do plano pago fica guardado. Toda faixa é instrumental, sem letra e sem voz humana (corte C-04). O pedido de cada faixa parte desta bíblia (tom, compasso, BPM, instrumentos e clima), e o líder aprova cada faixa de ouvido. Nenhum som copia o de outra obra: a homenagem, quando houver, usa som original.

**Efeitos ao vivo.** Filtro, eco e reverberação, distorção e distância (volume e posição entre esquerda e direita) são feitos ao vivo pelo som do GlintFx (LEI ZERO), não gravados no arquivo: os Óculos Táticos abrem os graves do canal 4 com o filtro (§1), e o eco e a reverberação de cada lugar seguem o espaço. O jogo conta também com o básico do som do GlintFx: repetir sem emenda, parar com rampa curta, começar várias camadas no mesmo instante, volume e posição por som, altura um pouco diferente a cada toque, som lido da memória, para o pacote selado, e arquivo longo tocado sem carregar inteiro.

**Formatos.** Dois formatos: efeito curto sem compressão, e música e ambiente num formato comprimido de leitor pequeno. O GlintFx, que escreve o leitor, aceitou o pedido lendo WAV e Ogg Vorbis, além de FLAC e MP3. Os originais ficam guardados sem compressão, e trocar de formato depois é só converter.

**Volume.** Quatro controles nas opções: geral, música, ambiente e efeitos, com os sons de interface junto dos efeitos. Volume médio moderado: alvo de -21 LUFS integrado, na escala usada por rádio e televisão, com pico nunca acima de -1 dBTP. As camadas de §1 (0 dB, 5 a 8 dB e 13 a 21 dB abaixo) são o ponto de partida, e a mistura se fecha de ouvido, em notebook, fone e televisão.

**Primeira fatia jogável.** Na fatia tocam só as duas músicas provisórias que já existem, com origem declarada (`assets/AUDIO_KIT_PROVISORIO.md`); elas não seguem além da fatia. Os sons da fatia esperam o visual da luta e o som do GlintFx.

---

**Última revisão:** 2026-12-23: aplicadas as decisões de som do líder de 23/12/2026: ambiente primeiro, com teto de música por área (§1); nenhuma voz humana, com instrumento no lugar de canto e coro, a Linda no teremim e toque de fala por personagem (§2, §3); os oito ambientes sonoros aprovados, alinhados às famílias do guia de arte, com a família 8 no tom da voz pública da Sterling Corp (§3, §4); canal 4 com camada audível em qualquer aparelho e crescimento com a campanha até o teto (§1, §5); dor auditiva da traição mantida, com aviso na abertura do jogo e, nas configurações, a opção de mantê-la, ligada por padrão (§2); ponte de 16 compassos mantida (§5); produção pelo gerador, efeitos ao vivo, dois formatos, quatro controles de volume e primeira fatia (§7). Revisão anterior: 2026-05-20. Canônico deep-lore R7 F1-DL.7. Não modificar sem aprovação criador supremo.
