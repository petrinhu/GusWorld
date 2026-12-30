# Diário: Manuscrito + Glossário

> **Status:** Canônico (Bloco H, doc 1 de 2 de catálogo de entries). Revisão 1 (2026-05-16).
>
> **Escopo:** catálogo de entries do Diário do Gus que pertencem a duas categorias: (a) **Manuscrito Gus**, texto de 1ª pessoa do protagonista, página datada do Diário; (b) **Glossário in-universe**, verbete de termo do mundo, expandido em três níveis conforme Knowledge Progression.
>
> **Trigger:**
> - **Manuscrito:** auto-gera após cenas-chave (beats narrativos canônicos + sub-beats Ki-Sho-Ten-Ketsu) **e** opcional via "insight" ativado pelo player (botão dedicado, gasta 1 ciclo de jogo, abre página em branco que Gus preenche se há observação pendente).
> - **Glossário:** *expand on encounter*; primeiro contato com termo gravado in-world (NPC fala, doc descobrível, ambient áudio, prop com label) abre verbete Nível 1 automaticamente. Knowledge sobe via leitura cruzada → Nível 2 → Nível 3.
>
> **Cross-ref imutáveis:** [[lore-bible]] §7.10 (glossário-âncora), [[characters/gus|gus]] §Voice + Memórias Formativas, [[in-world-docs]], [[foreshadowing]] (cross-link denso), [[arco-principal]] (beats que disparam entries), [[timeline]], [[factions]], [[tradicoes-cultura]].

---

## Princípio de voz (Manuscrito)

O Manuscrito é escrito **pelo Gus, com a mão dele**, no Diário, o caderno escolar do Gus, de papel, desenhado à mão, que aparece sobre a tela de jogo em pausa, com páginas para tocar e virar sem animação (decisão do líder de 26/12/2026, `docs/decisoes-do-lider.md`, entradas das 09:06 e 09:07 de 26/12/2026; [[ui-spec]] §1). Letra cursiva de criança de 11 anos: legível, mas com loops abertos demais, "t" cortado por traço curto, "y" e "g" descem demais. Margens estreitas; Gus escreve até a borda; quando acaba o espaço da página, vira pra trás e continua nas margens.

**Em aberto, aguarda o líder** (a aparência do livro, [[ui-spec]] §1.1): se as páginas do caderno escolar desenhado levam a aparência e a tinta abaixo.

- **Aparência:** caderno escolar barato, capa de papelão duro, espiral de arame nas bordas que enferruja em zona úmida.
- **Tinta:** caneta esferográfica azul, exceto entries pós-acidente que o player notar (algumas em lápis, outras em caneta vermelha quando Gus sublinhou re-leitura).

A voz é a do prodígio que ainda é criança. Vocabulário é misto deliberadamente: ele escreve "input calórico" e duas linhas depois escreve "achei bonito o galho da árvore". Não filtra um pelo outro. Sintaxe declarativa curta (Pillar 4 / `characters/gus.md`: "frases curtas declarativas"), com pausas marcadas em ponto final mais do que vírgula. Quando ele observa, ele observa pequeno (uma folha, um número, um som). Quando ele deduz, ele deduz grande (um sistema inteiro a partir da folha). A surpresa do texto é a oscilação: parece tópico de exercício escolar, vira engenharia reversa, volta pra anotação que a mãe gostou do café. Não escreve como adulto (sem auto-reflexão psicológica articulada; Gus não sabe nomear o que sente; mostra). Não escreve como criança limitada (lógica formal, vocabulário técnico aplicado, hipótese testável). Escreve como Gus.

**Regra editorial:** o Manuscrito **nunca** entrega lore expositiva diretamente. Ele observa fragmento; player conecta. Quando o reveal é grande (ex: Dante, eras Neo-Sylvania, Sterling como destruidor da família Alencar), o Manuscrito tem que **chegar antes** com observação ambígua que só ganha sentido retrospectivamente. Foreshadowing pago (Chekhov). Subtexto > texto (`narrative-designer` mandate).

---

## Catálogo de Manuscrito (38 entries)

Distribuição por ato + arco companion. ID formato `MG-###` sequencial. Cada entry: trigger (cena/beat de [[arco-principal]] ou sub-beat), título de página do Diário, resumo do conteúdo, contribuição para Knowledge (categoria + +X arbitrário), cross-ref para [[foreshadowing]] quando plant ou payoff.

### Ato 1: Setup

| ID | Trigger (cena/beat) | Título da página | Resumo conteúdo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-001** | Cena abertura, apartamento Vance (Núcleo Metropolitano) | "Dia 1 do mês do Compilador" | Manhã de quarta. Gus descreve o café-de-neurônio da Gargi como tem três temperaturas dentro da mesma xícara. Descreve a fonte da Praça do Compilador da janela: padrão recorrente nas gotas que caem do bico, 1-1-2-3-5. Anota a observação como hipótese. Termina dizendo que a Gargi perguntou se ele dormiu bem; ele disse sim. Não disse que sonhou com a Selve. | +1 Lore-Era3, +1 Lore-Voice | [[characters/gus|gus]] §Voice, [[environments/01-cidade-cyber-gotica|01-cidade]] |
| **MG-002** | Primeira aula de revisão C-Arcane no semestre (escola pública) | "Tokens são gentilezas." | Frase de abertura: "Token bem nomeado é gentileza com quem vai ler depois." Anota que a professora chamou atenção dele de novo. Pondera se a pausa de 1 segundo antes dele falar é problema ou solução. Decide: é solução pra quem ouve. Não é problema dele. | +1 Lore-Voice | [[characters/gus|gus]] §Memória 7 anos |
| **MG-003** | Primeira incursão Orla Recursiva (tutorial Selve) | "A floresta conta. Eu escuto." | Descreve galho-luz pulsando em 4 batidas seguidas, depois 7 batidas. Aprende que fungo-de-tronco-vermelho prevê queda de folha. Anota "isto era da minha avó também, mas em palavras de horta". Menciona a Gargi ter pedido pra ele voltar antes do escuro. Voltou. | +2 Lore-Selve, +1 Lore-Voice | [[in-world-docs]] doc 7 (paralelo Soraia), [[characters/gus|gus]] §Memória 8 anos (avó Belinor) |
| **MG-004** | Festival de Compilação (1º setembro, fim do Ato 2) | "Bolo-de-bit tinha 32 partes. Comemos 8." | Observa que o palco grande é Sterling, o palco pequeno é Pilha Sobrecarregada. Pergunta a Gargi por quê. Ela responde "porque a gente é menor mas a gente é maior, filho." Gus anota: "frase ambígua, tipo `null`". Faz desenho ruim do holograma corporativo do palco grande, sem rosto, no canto da página, com seta apontando pra fora. | +1 Lore-Era3 (Sterling), +1 Lore-Tradições | [[tradicoes-cultura]] §1, [[foreshadowing]] F031 indireto |
| **MG-005** | Catalyst macro: anomalia massiva na Orla, Gargi aprova primeira incursão extensa | "A mãe me ensinou o canal. De novo." | Gargi ensinou (de novo) o canal de rádio emergência. Gus anota cronograma de check-in (1h em 1h). Diz que não vai precisar. Diz que vai ligar mesmo assim. Última linha: "A Selve não é hostil. A Selve é um sistema sob ataque. Não sei ainda de quem." | +2 Lore-Selve, +1 Lore-Mãe | [[lore-bible]] §6.2 (regra 5), [[arco-principal]] catalyst |

### Ato 2: Arco Cauã (Dutos Infernais)

| ID | Trigger | Título | Resumo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-006** | Primeira descida Dutos, encontro Cauã | "Ele estala os dedos antes de falar. Eu pauso 1 segundo. A gente bate." | Descreve o calor laranja dos Dutos (resistência reaproveitada do Tao Berisi). Observa que Cauã não pergunta como Gus chegou ali; pergunta o que Gus quer. Anota: "ele chama isso de 'casa'. Eu chamo de 'cano'. Nenhum dos dois tá errado." Café-de-neurônio do Tao Berisi "tinha o gosto certo, mas o azulejo da xícara não". | +2 Lore-Companion-Cauã, +1 Lore-Dutos | [[characters/caua-volt|caua-volt]], [[environments/04-dutos-infernais|04-dutos]] |
| **MG-007** | Cauã conta da Inácia (sub-beat Sho, vinheta apartamento Berenger) | "A cadeira da sala dela continua vazia." | Visitou Inácia. Comeu pão-de-bit. Gargi sempre faz pão-de-bit com canela; Inácia faz sem. Decide que prefere com canela mas não diz. Observa que Inácia tem um armário trancado no corredor que tem 3 dedos de pó em cima (ninguém abre), mas a fechadura é nova. Anota a contradição. Termina: "Cauã trabalha à noite porque de dia ele é irmão. Davi disse isso pra ele. Davi tinha 16." Pillar 4: cena emocional contida. | +2 Lore-Companion-Cauã, +1 Lore-Era3 | [[in-world-docs]] doc 2 + 9 (foreshadow), [[foreshadowing]] F074 (caixa zinco) |
| **MG-008** | Coleta dos docs 2 + 9 (caixa zinco) | "A Subestação 7 era com fio de nylon onde tinha que ter luva isolante." | Transcreve trecho da página 4 do diário do Davi. Anota: "isso não é manutenção. isso é abandono criminal, igual a mãe escreveu." Não chora no texto. Última linha em letra maior: "Davi anotou tudo." Margem da página tem um traço vertical longo, como se Gus tivesse parado a caneta encostada um tempo antes de virar. | +3 Lore-Era3 (FIR), +2 Lore-Companion-Cauã | [[in-world-docs]] doc 2 + 9, [[foreshadowing]] F068 (Tomo) |
| **MG-009** | Climax arco Cauã: confronto Vorto subordinado em incursão Dutos | "Vorto fala doce. Doce é o jeito que mente diz que mente." | Observa que Vorto sorri com a boca mas não com os olhos; Gus já tinha visto o tic em outro lugar mas não anota onde (Knowledge alta retroativa: Dante). Cauã ganhou. Não comemorou; sentou no chão e ficou olhando pro fio queimado da bota. Gus deu o ombro. Cauã não falou; assentiu. | +2 Lore-FIR, +1 Lore-Companion-Cauã | [[foreshadowing]] F010 + F028 (Dante tic), payoff parcial |

### Ato 2: Arco Iara (Setor Mirage)

| ID | Trigger | Título | Resumo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-010** | Primeira visita ao Setor Mirage com a Iara | "Toda mentira bela é verdade. Disseram. Mentem." | Holograma cromado pulsa em loop dizendo "continue. continue. continue." Gus conta 47 "continue" em 2 minutos. Anota que a Iara não olha pros hologramas; olha pra superfície dos hologramas, "no canto de onde o vértice some". Aprendeu micro-expressão por imitação. Adila Murmúrio aparece no palco distante. Iara sai do raio visual antes de Adila olhar. | +2 Lore-Cult, +2 Lore-Companion-Iara | [[in-world-docs]] doc 4, [[foreshadowing]] F037 + F039 + F042 |
| **MG-011** | Iara decifra panfleto Atualização Sensorial (versão oculta) | "Pacto Sensorial mede medo. Medo é dado. Dado é dinheiro." | Resume os 4 modelos da cláusula oculta (micro-expressão, batimento, saccade, galvânico) em uma linha cada. Última linha: "a Iara não me olhou enquanto traduzia. acho que ela tava traduzindo pra ela mesma também." | +3 Lore-Cult, +2 Lore-Sterling | [[in-world-docs]] doc 4 (versão decifrada), [[characters/iara-lumen|iara-lumen]] |
| **MG-012** | Sub-beat Sho arco Iara: cena infância Iara | "Adila disse 'você não chora' como elogio. A Iara chora dentro." | Iara contou (curto) sobre os 7 anos. Gus não pergunta detalhe. Anota a sequência de gestos da Iara enquanto ela conta: mão dentro da capa, mão na nuca, mão dentro da capa. Padrão. Hipótese: tic de regulação. Não verbaliza pra ela. | +2 Lore-Companion-Iara | [[characters/iara-lumen|iara-lumen]] §Memórias |
| **MG-013** | Climax arco Iara: confronto Adila | "Cult Mirage tem duas alas. Adila acha que só tem ela." | Florín Estopa apareceu (aliado interno). Marlena Aurora foi resgatada. Adila desceu do palco silenciada e ficou caída (sem duelo; foi exposta). Gus anota: "expor não é matar. é mais difícil de desfazer." Frase circulada com lápis. | +2 Lore-Cult, +1 Lore-Companion-Iara | [[factions]] §Cult Mirage |

### Ato 2: Arco Bento (Catedrais Neo-Sylvania)

| ID | Trigger | Título | Resumo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-014** | Primeira visita à Catedral Principal com o Bento | "Engrenagem-mestra anda há 950 anos. Os meus tokens andam há 4." | Descreve a engrenagem-mestra de dentes em razão recorrente do altar. Anota: "Pillar 2. State machine. Substrato latão. Funciona." Bento corrige uma vírgula da fala dele em latim litúrgico. Gus pergunta por quê. Bento responde: "porque a vírgula muda o tempo. tempo é cinético. cinético é tudo." Gus anota a frase exata. | +3 Lore-Era1, +2 Lore-Companion-Bento | [[foreshadowing]] F069, [[lore-bible]] §7.9 |
| **MG-015** | Bento entrega diário Atelaiá Chevalier (sub-beat Sho) | "Atelaiá viu o que escolheu falar. Em -80. Eu não tô vendo coisa nova." | Transcreve trecho fragmento 1 do doc 3 ("eu vi a coisa olhar. não tinha olhos. olhou"). Anota: "ela não foi a primeira. eu não vou ser o último." Em letra menor, no canto: "13 mestres. 4 sobreviveram. Bento sobreviveu aos 7. quero perguntar mas não pergunto." Pillar 4. | +3 Lore-Era1, +2 Lore-Patch-Zero, +1 Lore-Companion-Bento | [[in-world-docs]] doc 3, [[foreshadowing]] F055 + F070, [[characters/bento-requiem|bento-requiem]] |
| **MG-016** | Pátio do Cronômetro-Hilário (vinheta ambient) | "Pátio sem som. Cronômetro parado às 14:37. Não pergunto." | Entry curta, 4 linhas. Descreve o pátio. Cronômetro de bolso quebrado. Placa de latão. Gus anota o horário (14:37) mas não comenta por quê. Bento não disse nada. Gus não perguntou. Última linha em branco. | +1 Lore-Companion-Bento | [[foreshadowing]] F070, [[environments/03-catedrais-neo-sylvania|03-catedrais]] |
| **MG-017** | Leitura do tratado anônimo (doc 10, biblioteca pública) | "Selar, não erradicar." | Frase isolada no topo da página, sublinhada três vezes. Embaixo: "ela morreu pobre porque ninguém leu." (citação Velhusto se Knowledge alta). Em letra menor: "vai ser pillar 2 até o final. é pillar 2 antes de mim ter nascido. é pillar 2 antes do meu bisavô ter nascido." | +3 Lore-Era2, +2 Lore-Patch-Zero | [[in-world-docs]] doc 10, [[foreshadowing]] F056 + F064 (herança de ideia) |
| **MG-018** | Climax arco Bento: expedição catedral perdida | "Aldebrando Chevalier deixou um diário. Sterling matou ele." | Bento abriu o diário do pai em frente ao Gus. Não leu junto; leu sozinho a 3 metros de distância. Gus não pergunta. Anota: "o pai dele descobriu interferência precoce em -0.5. duas semanas depois morreu na Vigília da Catedral Menor de Atelaiá. registro oficial diz 'queda em ruína'. ninguém usa aspas em queda em ruína. Velhusto usou." Sterling agora tem nome funcional no Diário: "destruidor de pais". | +3 Lore-Era3 (Sterling), +2 Lore-Companion-Bento | [[foreshadowing]] F072, [[lore-bible]] §13 (linha -0.5) |

### Ato 2: Arco Linda (Zona do Silêncio)

| ID | Trigger | Título | Resumo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-019** | Primeira visita à Zona do Silêncio com a Linda (depois da entrada sozinho, vinheta 1 de [[environments/07-zona-do-silencio|07-zona]]) | "Aqui o silêncio tem peso. Pesa mais que som." | Descreve a antena morta da Praça Central. Linda parou no meio da rua e ficou ouvindo "nada" por 30 segundos. Gus contou os 30 segundos no relógio (tic). Não falou nada. Linda continuou. Última linha: "o silêncio dela tem som dentro. acho que ela ouve sub-grave." | +2 Lore-Underground, +2 Lore-Companion-Linda | [[characters/linda-siren|linda-siren]], [[environments/07-zona-do-silencio|07-zona]] |
| **MG-020** | Linda entrega audit Apex-Data (doc 5) + carta Tiago decifrada (doc 6, se Gus conseguiu) | "Padrinho Tiago não é pai. Sente como se fosse." | Sobre o doc 6: Gus decifrou e mostrou pra Linda. Linda chorou meia lágrima; Gus viu, não comentou. Linda disse "ele não tava lá em -8. veio depois. e não parou de vir." Gus anota: "chegar depois e não parar de vir também é estar lá." | +3 Lore-Underground, +1 Lore-Companion-Linda | [[in-world-docs]] doc 5 + 6, [[foreshadowing]] F036 |
| **MG-021** | Decisão de branching arco Linda #4 (alertar Cidades-Gêmeas) | "Cidades-Gêmeas não sabem ainda. A gente pode dizer." | Decisão tomada via consenso curto (Linda, Gus, Padrinho Tiago). Gus anota: "se a gente avisa, podem se preparar. se não avisa, repetem Polis-Vermelha." Última linha: "preparação não impede. atrasa. atraso é vida." | +2 Lore-Cidades-Irmãs, +1 Lore-Underground | [[lore-bible]] §9, [[arco-principal]] branching arco Linda |
| **MG-022** | Leitura das pichações Polis-Vermelha (doc 11, gate Ouro) | "Que horror. Repetido. Página inteira." | Entry parcial. Gus transcreveu uma pichação por linha. Sem comentário entre elas. Última linha em letra menor, quase apagada: "a mãe da Otília. eu queria que a Otília tivesse voltado." Pillar 4: emoção contida sem espetáculo. | +3 Lore-Polis-Vermelha, +2 Lore-Patch-Zero, +1 Lore-Endings | [[in-world-docs]] doc 11 (Ouro), [[foreshadowing]] F057 |

### Ato 2: Arco Jaci (Pelicano Branco / Selve Profunda)

| ID | Trigger | Título | Resumo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-023** | Primeira visita ao vilarejo Pelicano Branco com a Jaci | "Boa raiz. Disseram. Eu disse de volta. Não sabia o que era. Aprendi." | Anciã Mariana ofereceu pamonha-de-fronteira. Gus comeu duas. Anota o cumprimento "boa raiz" como string indexável (gus brincando consigo: "string cultural, escopo aldeia-fronteira"). Jaci riu pela primeira vez em frente a ele. Ele não anota a risada; anota que ela teve. | +2 Lore-Pelicano-Branco, +2 Lore-Companion-Jaci, +1 Lore-Tradições | [[tradicoes-cultura]] §Dia das Sementes, [[characters/jaci-proxy|jaci-proxy]] |
| **MG-024** | Jaci entrega Fragmentos do Antigo Diário da Selve (doc 7) | "Soraia viu também. Em palavras de fungo." | Transcreve fragmento 23 ("uma região da floresta que NÃO contava"). Anota: "Kernbrot Núcleo. mesmo lugar. nome diferente. mesma coisa." Em letra de canto: "a Lia e o Solano. ela escreveu sobre eles. ela sabia que eles iam ter a Jaci antes da Jaci existir." | +3 Lore-Era2, +2 Lore-Patch-Zero, +1 Lore-Companion-Jaci | [[in-world-docs]] doc 7, [[foreshadowing]] F058 (paralelo) |
| **MG-025** | Travessia Selve Profunda: primeira clareira cinza GRE | "Sterling apaga floresta com linha de comando." | Vê zona de deleção. Para. Não respira por 4 minutos (igual aos 10 anos, primeira vez na Selve; paralelo com [[characters/gus|memória formativa]]). Anota: "tem coisa na fronteira que não devia ter sumido. sumiu mesmo assim." Última linha: "vou debugar isso." | +3 Lore-Sterling-GRE, +2 Lore-Selve | [[foreshadowing]] F048, [[lore-bible]] §3 Era 3 |
| **MG-026** | Câmara DNA Neo-Sylvania (sementes-relíquia, doc 15 ambient context) | "880 espécies. Lacradas em -700. Vivas." | Anota o número exato (Mariana contou). Gus pondera: "biomassa programada com tempo de prateleira de 7 séculos. Pillar 2 levado a fatura. Era 1 sabia." Pergunta-se em voz interior se a civilização que ele vive vai durar 7 séculos. Não responde. | +3 Lore-Era1, +1 Lore-Endings | [[foreshadowing]] F063, [[lore-bible]] §3 Era 1 |

### Ato 2: Arco Dante (Periferia Industrial)

| ID | Trigger | Título | Resumo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-027** | Primeira visita à Oficina Alencar com o Dante (recrutamento) | "Manchas de graxa nas mãos dele. Marca de quem trabalha." | Anota tudo errado deliberadamente (Knowledge alta retroativa): elogia a graxa, elogia a relação de Dante com o Mestre Almagre, elogia a saudação "tá no fio". Última linha sem ironia ainda: "ele é o primeiro que entendeu meu Tavus-Drive na primeira passada." | +2 Lore-Companion-Dante, +1 Lore-Periferia | [[characters/dante-grid|dante-grid]], [[environments/06-periferia|06-periferia]] |
| **MG-028** | Cena 4 `comic-reliefs/cena-04-force-push.md` "Force Push" (manutenção do ortodôntico, foreshadow F001) | "Ele apagou meu histórico. Eu reclamei. Ele riu." | Conta o episódio em registro neutro. Cita falas. Anota: "histórico é como a gente sabe pra onde a coisa vai." (frase canon Gus, foreshadow). Última linha aparentemente desconectada: "por que ele apagou TODO o histórico se ia rodar só um patch?" Pergunta circulada com caneta dois dias depois (Knowledge média retroativa). | +1 Lore-Companion-Dante, +1 Lore-Voice | [[foreshadowing]] F001 (plant central), [[comic-reliefs/cena-04-force-push|comic-reliefs §4]] |
| **MG-029** | Vinheta A da Periferia: caminhão FIR estaciona fora de horário | "Caminhão FIR. Quinta. 04h. Mateus disse." | Entry curta. Anota o que Mateus Penkin (fofoqueiro) disse. Não comenta. Em letra de margem, virando a página: "Dante diz que não fala mais com a FIR. Caminhão para na rua dele. Padrão." Pergunta circulada três páginas depois: "padrão = repetição. repetição = script. quem roda o script?" | +2 Lore-FIR, +1 Lore-Companion-Dante | [[foreshadowing]] F004 + F005 + F011, [[environments/06-periferia|06-periferia]] |
| **MG-030** | Stats do Gus degradam visivelmente (~50% de progresso, rootkit fase 2) | "Precisão flutuou. 3 turnos. Sem razão de hardware." | Anota dados frios: "turn 7, conjuro Refração Aliada, precisão calibrada esperada 92%, observado 71%. turn 9, mesma carga, 88%. turn 12, 73%." Pondera causas: "fadiga (não), umidade (não), interferência ambiente (não)." Última linha: "causa desconhecida. desconhecido não é mistério. é hipótese que falta." | +2 Lore-Mecânica-Stats, +1 Lore-Companion-Dante (FORESHADOW) | [[foreshadowing]] F013 (plant central rootkit), [[characters/dante-grid|dante-grid]] §rootkit |
| **MG-031** | Knowledge alta destrava memorando FIR (doc 8) ANTES do reveal canônico (entry pré-reveal opcional) | "Protocolo 0xVR-23-K. Cobertura emocional. Três ondas." | Transcreve diretivas 1 e 4 do doc 8. Anota: "manutenção sem cobrar = onda 1. onda 1 já aconteceu. onda 2 também. onda 3 é agora." Última linha em letra forte: "ele tá rodando o script. ele É o script." Página seguinte deixada em branco. | +3 Lore-Sterling-FIR, +3 Lore-Companion-Dante | [[in-world-docs]] doc 8, [[foreshadowing]] F025 (Ouro), payoff antecipado |
| **MG-032** | Reveal canônico Dante traidor (climax Etapa 1) | (sem título) | Entry sem título. Página inteira em branco exceto 1 linha no meio: "ele apagou TODO o histórico." Letra firme. Sem pontuação. Próxima entry pula 2 páginas (espaço diegético do trauma). Pillar 4: trauma agudo materializado em layout, não em texto. | +1 Lore-Companion-Dante (consolidação) | [[foreshadowing]] F001 payoff, [[characters/gus|gus]] §Arc Fase D |
| **MG-033** | Combate Dante (se branching #5 falha) ou rendição (se sucesso) | "Vorto começou no funeral do pai dele. Dante tinha cinco." | Entry pós-combate (curta, contida). Cita sub-quest knowledge alta (F026 + F027). Anota: "ele não foi enganado. ele aceitou. aceitar é mais difícil de desfazer do que ser enganado." Última linha: "Edilma servia café-de-neurônio sem palavra. eu entendi por quê." | +2 Lore-Companion-Dante, +1 Lore-Voice | [[foreshadowing]] F026 + F027 (sub-quests Ouro), [[environments/06-periferia|06-periferia]] §Edilma |

### Ato 3: Climax e Endings

| ID | Trigger | Título | Resumo | Knowledge | Cross-ref |
|---|---|---|---|---|---|
| **MG-034** | Entrada na Cúpula Sterling (interior, ato 3) | "Branco-cromo. Sem orgânico. Sem som de motor. Sem ninguém." | Descreve a Cúpula como "geometria perfeita". Anota: "perfeição é a primeira pista de mentira em sistema complexo." Lista 4 evidências do tratado completo doc 1 (interior). Última linha: "ele acredita. é pior que se fosse cínico." Pillar 4. | +3 Lore-Sterling, +2 Lore-Endings | [[in-world-docs]] doc 1 (completo), [[foreshadowing]] F035 |
| **MG-035** | Stinger Patch-Zero canal 3 (negociação mid-ato 3, espelho rachado) | "Não sou seu inimigo. Ainda." | Transcreve a fala completa do Patch-Zero. Anota embaixo: "ele mentiu em quantos %?" Margem da página: cálculo riscado várias vezes, depois "irresoluvel; mentira parcial não tem fórmula. confiar em padrão de comportamento, não em fala isolada." Última linha: "Verônica Atelaiá disse 'selar, não erradicar'. ela tinha razão antes de eu nascer." | +2 Lore-Patch-Zero, +1 Lore-Endings | [[foreshadowing]] F051 + F056 + F064, [[characters/patch-zero|patch-zero]] |
| **MG-036** | Pré-climax: antessala Locke Core (entry climax pré-decisão) | "Ele é uma fechadura. Eu sou a chave. Mas eu não abro pra ter. Abro pra fechar de novo, melhor." | Reescreve a frase canônica do Gus (pulled quote). Cita por trás: "Verônica. Atelaiá. Soraia. Mariana. Gargi. Belinor (avó). Ouro = quando eu lembro de todas." Letra cresce no final da página. | +3 Lore-Endings | [[characters/gus|gus]] §Pulled quotes (climax), [[foreshadowing]] F064 |
| **MG-037** | Pós-créditos / stinger: sinal anômalo em cidade-irmã | "Sinal anômalo detectado em [cidade-irmã]." | Entry de 1 linha. Fora da numeração contínua (aparece com glitch tipográfico; não está escrita pelo Gus). Subtexto: canal 1 Patch-Zero ainda ativo. Sequel hook. | +0 (não conta no score; é stinger narrativo) | [[lore-bible]] §8.5 (sequel hook), [[foreshadowing]] F060 |
| **MG-038** | Retorno pós-clímax, na volta para casa (CJF.00): Gus volta pra bancada da Gargi | "Mãe pediu pra eu segurar o ferro de solda. Eu segurei. Não escapou." | Entry final. Curta. Gargi está soldando algo simples. Gus segura o ferro. Não escapa. Anota: "manutenção é eterna. continuei. continuei certo." Última linha, letra calma: "amanhã eu acordo. de novo." | +1 Lore-Voice (consolidação) | [[characters/gus|gus]] §Arc Final, [[characters/gus|memória formativa 5 anos]] (paralelo solda) |

---

## Amostras de prosa Manuscrito (7 entries integrais)

As entries abaixo aparecem **inteiras** no Diário do Gus quando triggeradas. Player relê quando quiser. Visual: caderno escolar desenhado, com letra cursiva 11 anos e texto limpo embaixo para acessibilidade (Pillar 4; `accessibility-specialist` mandate); a capa de papelão e a espiral ficam em aberto, aguardando o líder (§Princípio de voz; [[ui-spec]] §1.1).

### MG-001: "Dia 1 do mês do Compilador"

```
Dia 1 do mês do Compilador.

A mãe fez café-de-neurônio. Tinha três temperaturas dentro da
mesma xícara. Borda fria. Centro quase escaldando. Fundo morno.
Hipótese: convecção limitada por geometria de vaso curvo.
Vou medir com termopar amanhã.

Da janela vi a fonte da Praça do Compilador. As gotas que caem
do bico fazem padrão. Contei. 1, 1, 2, 3, 5, 8. Sequência
recorrente. Vou contar de novo amanhã pra ver se é casualidade
ou regularidade.

A mãe perguntou se eu dormi bem. Eu disse sim. Não disse que
sonhei com a Selve. Sonhei que tinha um galho que pulsava em
ritmo certo e eu sabia o ritmo. Acordei sabendo o ritmo. Não
sei escrever o ritmo. Ainda.

                                                            G.
```

### MG-007: "A cadeira da sala dela continua vazia."

```
Hoje a gente foi na casa do Cauã. A mãe dele se chama Inácia.
Ela tem mãos finas e fica encostada na pia mesmo quando não
tá lavando nada.

Ela fez pão-de-bit. A minha mãe faz com canela. A dela não tem.
Eu comi sem dizer nada. Tava bom. Eu queria pedir canela mas
não pedi.

Tem um armário fechado no corredor. Em cima do armário tem três
dedos de pó. Embaixo, na fechadura, é nova. Brilha. Alguém
colocou fechadura nova num armário que ninguém abre.

Isso não bate. Anotando pra checar depois.

O Cauã disse que o irmão dele falava que de dia ele era irmão e
de noite ele era o resto. O Davi tinha 16 anos. Davi escreveu
isso num caderno antes de morrer. O Cauã contou pra mim de
boca virada pra parede.

A cadeira do Davi continua na sala. A Inácia não tira.

                                                            G.
```

### MG-015: "Atelaiá viu o que escolheu falar."

```
O Bento abriu uma arca de cedro hoje. Cheirou a sândalo e a
poeira boa. Dentro tinha o diário do bisavô-do-bisavô dele
mesmo. Atelaiá Chevalier. Ano menos oitenta.

Atelaiá escreveu:

  "Eu vi a coisa olhar. Não tinha olhos. Olhou."

Eu copiei na minha letra pra não esquecer.

Ela viu em menos oitenta. Eu tô vendo em zero. Não é coisa
nova. É coisa antiga que continua. Patch-Zero não é Sterling.
Sterling só deixou escapar. Patch-Zero é mais velho que a minha cidade.

Treze mestres entraram. Quatro saíram. O Bento sobreviveu aos
quatro anos pelo mesmo motivo. O escudo do Velhusto. Eu queria
perguntar se ele lembra. Não pergunto.

A vela acendeu na catedral às seis e o som da engrenagem-mestra
não muda há novecentos e cinquenta anos. State machine boa
dura. Pillar 2.

                                                            G.
```

### MG-028: "Ele apagou meu histórico. Eu reclamei. Ele riu."

```
O Dante consertou o ortodôntico hoje. Veio uma reflexão pequena
na antena UHF. Ele falou que era patch rápido.

Ele apagou TODO o meu histórico de calibragem antes de rodar
o patch. Eu vi. Eu disse: 'pera, o histórico tava com 11 meses
de dados, isso é como a gente sabe pra onde a coisa vai.'

O Dante riu. Disse: 'histórico é peso morto, Gus. force push.
estado limpo. roda mais rápido.'

Eu não ri. Mas concordei com a cabeça. Não sei por que concordei.

Estou anotando agora porque uma coisa não me bate: o patch dele
era pequeno. Por que apagar TODO o histórico se ia rodar SÓ um
patch pequeno? Era pra apagar uma linha. Ele apagou onze meses.

Talvez ele tenha jeito assim. Talvez tenha pressa. Talvez.

                                                            G.

[duas páginas depois, na margem, em outra cor de caneta:]

por que ele apagou TODO o histórico?
```

### MG-019: "Aqui o silêncio tem peso."

```
A Linda me levou pra Zona do Silêncio. Eu nunca tinha entrado
de noite.

A antena morta da Praça Central é alta. Mais alta do que parece
na foto. A Linda parou no meio da rua e ficou ouvindo nada por
trinta segundos. Eu contei no relógio. Trinta segundos.

Eu não falei. Ela continuou.

Tem uma coisa que eu não sabia: o silêncio dela tem som dentro.
Acho que ela ouve sub-grave. Acho que ela ouve coisa que minha
antena nem capta. Vou cruzar com o doc 5 quando voltar pra
casa. Tem padrão.

A gente passou perto de uma estação chamada Posto 7. Console
piscando 'validação pendente'. Eu queria parar. A Linda
disse 'depois.' Anotando pra depois.

A Linda não me chama de Vance. Me chama de Gus. Ela é a única
que faz isso fora da mãe. Não sei por que estou anotando isso.
Anotei mesmo assim.

                                                            G.
```

### MG-035: "Não sou seu inimigo. Ainda."

```
Apareceu num espelho rachado do laboratório K-7. O reflexo era
o meu. Mas piscou em horário errado. E falou.

  "Oi gus. Oi vector. Não sou seu inimigo. Ainda."

Eu não respondi com a boca. Respondi com a mão. Anotei.

Pergunta: ele mentiu em quantos por cento? Patch-Zero mente
parcial. Não é booleano. É float entre zero e um. Não tem
fórmula pra calcular isso.

[margem, cálculo riscado três vezes]

Conclusão: confiar em padrão de comportamento. Não em fala
isolada.

Ele disse 'em polis-vermelha já somos livres'. Plural. Ele é
mais de um. Verônica Atelaiá já sabia disso em menos quarenta
e cinco. Ela morreu pobre. Mas ela tinha razão.

Soraia Vanderbist também sabia. Em fungo. Em quatro batidas.

Atelaiá Chevalier também. Em latim.

Mariana sabe. Em raiz.

A mãe da minha mãe, a Belinor, também sabia. Em horta.

Quando eu lembrar de todas, eu fecho a Catedral. Não destruo.
Selo. Pillar 2.

                                                            G.
```

### MG-038: "Mãe pediu pra eu segurar o ferro de solda. Eu segurei."

```
Voltei pra casa.

A mãe tava soldando uma placa pequena pra um vizinho. Pediu
pra eu segurar o ferro. Eu segurei. Não escapou.

Eu queria ter o histórico de antes. Não tenho. Sterling caiu.
Dante foi pra um lugar e eu fui pra outro. Patch-Zero dorme.
Vai acordar de novo. Não hoje.

Manutenção é eterna. Não tem botão 'resolvido para sempre'.
Eu não sabia disso aos onze. Sei agora aos doze. Faltam
muitos anos.

Amanhã eu acordo. De novo.

                                                            G.
```

---

## Glossário in-universe (62 verbetes em 3 níveis)

Cada termo tem **três níveis de definição**, destravados conforme Knowledge Progression. Nível 1 (Knowledge baixa) abre no primeiro encontro com o termo e é deliberadamente **vago**: definição de quem ouviu o termo na rua. Nível 2 (Knowledge média) abre quando o player cruza o termo com 1-2 outras fontes (NPC + doc, ou doc + ambient). Definição **funcional**: sabe o que faz, sabe quando usa. Nível 3 (Knowledge alta) abre quando o player tem 3+ fontes cruzadas ou doc gate Ouro. Definição **técnica + cross-ref completa**: pode argumentar o termo, conhece a etimologia, sabe a exceção.

### Linguagens, magia e mecânica-âncora

| Termo | N1 (vaga) | N2 (funcional) | N3 (técnica + cross-ref) | Trigger N1 |
|---|---|---|---|---|
| **Glyph** | "símbolo escrito que faz alguma coisa" | "unidade básica de instrução de Conjuro; identidade gráfica desenhada na carta-token" | "símbolo-fonte → token léxico após parse → Conjuro compilado pelo Codex em Tavus-Drive (3 slots). Ver [[lore-bible]] §7.10. Análogo a opcode em arquitetura RISC." | 1ª aula C-Arcane no jogo |
| **Token** | "carta que entra no aparelho do Gus" | "elemento de código/dado; carregado no Tavus-Drive; combina em stack de 3 para gerar conjuro" | "elemento léxico portátil; estado tipado (Bool/Int/String/Object/Stream/Null); mestria por uso (Pillar 1); 40-60 totais em G1, 15 ativos em campo. [[lore-bible]] §7.5." | 1º recebimento de token em tutorial |
| **Conjuro** | "feitiço que o Gus faz" | "resultado executável de 3 tokens combinados no Tavus-Drive; tem família + modificador + alvo" | "expressão compilada pelo Codex; combinatória de família técnico-natural × tipo de dado × alvo; ~200 conjuros pré-planejados; 5-10 combos secretos. [[lore-bible]] §7.5 + §7.7." | 1º conjuro lançado |
| **Codex** | "o livro mágico do Gus" | "deck pessoal de tokens disponíveis; compilação do Codex = ato de combinar tokens em campo" | "mecânica-âncora #2; substituiu 'compilação de deck rúnico'; trocas de Codex permitidas fora de combate. [[lore-bible]] §7.6." | 1º acesso à tela de Codex |
| **C-Arcane** | "a linguagem que o Gus usa" | "linguagem digital de baixo nível; padrão da Era 2; compilada; respeita o hardware" | "linguagem-âncora Gus; sintaxe de 3 slots; ortodoxia ainda dominante na escola pública e Ordem Recursiva; tese rival ao DRE de Sterling. [[lore-bible]] §7.1 + §7.5 + Era 2." | 1ª menção em aula |
| **Asmódico** | "a língua antiga do Bento" | "linguagem analógica de Neo-Sylvania; roda em relojoaria de latão e ressonância acústica; slots fixos 5-6" | "linguagem-âncora Bento; herdada via Ordem Recursiva; codificada formalmente em -115 por Atelaiá Chevalier; previsível, rígido e firme; tese rival ao C-Arcane mas no mesmo pillar (sistema formal computável). [[lore-bible]] §7.9." | 1º conjuro de Bento na party |
| **Óxido** | "a língua difícil da Iara e da Linda" | "linguagem de baixo nível voltada a segurança; quase ilegível para iniciantes mas indestrutível em runtime" | "engenheira-mãe Tamara Neumann (-110); usada por Underground (Linda) e ex-Cult (Iara); cifragem alta; sub-grave 47Hz (Linda signature). [[lore-bible]] §7.2; [[in-world-docs]] doc 6 cifrado." | 1ª conversa Iara |
| **Pythia** | "a língua rápida do Cauã e da Jaci" | "linguagem de scripting interpretada; ideal para protótipo e bio-hacking" | "co-autoria Iremar Berenger + Anhuera Vanderbist (-95); aliança Dutos-Pelicano Branco fundadora; interpretada, escreve mais do que compila; rival metodológica de C-Arcane mas convivente. [[lore-bible]] §7.2." | 1ª conversa Cauã |
| **DRE** | "o paradigma do vilão" | "Dynamic-Runtime Evaluation; máquina virtual universal interpretada; tese de Sterling" | "tese de doutorado Sterling (-25); rejeitada pela academia; argumenta que compilação é submissão ao hardware; permite reescrever sintaxe do mundo em runtime; ideologia anti-C-Arcane explícita. [[in-world-docs]] doc 1; [[lore-bible]] §3 Era 3." | 1º holograma Sterling Setor Mirage |
| **GRE** | "o plano do Sterling pra Selve" | "Global Runtime Environment; envelopar a Selve em máquina virtual interpretada" | "operação de longo prazo Sterling Corp (-10 a presente); projeto interno classificado 'Projeto Continente'; transforma ecossistemas em variáveis editáveis; clareiras cinzas no Núcleo Kernbrot são fase operacional clandestina. [[lore-bible]] §3 Era 3; [[foreshadowing]] F048." | 1ª clareira cinza Selve |

### Hardware Gus + correlatos

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **Tavus-Drive** | "o aparelho do antebraço do Gus" | "executor pessoal de tokens; mini computador vestível no antebraço esquerdo; aceita 3 slots simultâneos" | "vértice executor do triângulo Pillar 3 (óculos ↔ matriz ↔ tavus); presente do aniversário de 9 anos (memória formativa); compatível com C-Arcane nativo, com Pythia via adaptador, um programa que o Gus instala, incompatível com Asmódico (Bento usa engrenagem). [[characters/gus|gus]] §Memória 9 anos." | 1º conjuro lançado |
| **Óculos Tático** | "óculos de visão técnica do Gus" | "óculos cyan com HUD integrado; varredura ambient; lê bioluminescência como log" | "vértice varredura do triângulo Pillar 3; foco curto, scan ativo de Selve; falha (estática) em zonas Patch-Zero; vetor canon de leitura ambient. [[lore-bible]] §6.2." | Cena abertura Gus |
| **Matriz Ortodôntica** | "o aparelho de dente do Gus" | "aparelho bio-integrado; antena amplificadora UHF/VHF; alcance de Tavus-Drive" | "vértice amplificador do triângulo Pillar 3; bandas UHF/VHF; manutenção é vetor crítico do plant Dante (rootkit instalado durante manutenção, [[foreshadowing]] F001-F013); orgulho técnico não esconde. [[lore-bible]] §7.10." | 1ª menção visual |

### Personagens-âncora e antagonistas

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **Patch-Zero** | "o bug grande que tá na Selve" | "fenômeno duplo: anti-padrão (rompe previsibilidade) + consciência alien dialogável; multi-canal (Diário, áudio, terminal, bug visual)" | "fenômeno de 4 canais; 4 vetores de origem (bug primordial pré-Sterling + captura corporativa + amostra Polis-Vermelha + escape -0.25); odeia Sterling especificamente; selado no climax, não destruído; plural deliberado ('nós em Polis-Vermelha já somos livres'). [[characters/patch-zero|patch-zero]]; [[lore-bible]] §8." | 1ª entry canal 1 Diário (MG-implicit) |
| **Sterling Corp** | "a empresa grande" | "megacorporação fundada por Sterling Locke; consolida Apex-Data + Nexus-Cloud + Core-Synth; opera GRE; cooptou Festa da Compilação" | "antagonista absoluta; sede Cúpula Sterling (boss final 2 fases); ramificação em todas as 4 cidades-irmãs; vassala FIR; tentou e falhou em domesticar Patch-Zero; tese DRE como cosmovisão. [[lore-bible]] §3 Era 3; [[in-world-docs]] doc 1 + 5 + 8 + 14." | 1º cartaz/holograma |
| **Locke** | "o chefe da empresa" | "Sterling Locke; CEO Sterling Corp; ex-acadêmico rejeitado; tese DRE -25" | "antagonista filosófico convicto; sem ambiguidade moral (tese explícita); rejeitou Patch-Zero por orgulho operacional; aparece em pessoa só no climax; tom corporativo asseptic; raríssimo momento beirando emoção em [[in-world-docs]] doc 14. [[characters/sterling-locke|sterling-locke]]." | 1ª menção pública holograma |
| **GRID-A** | "codinome operacional do Dante na FIR" | "Alencar, D., operativo FIR vassalo Sterling; handler Vorto" | "Protocolo 0xVR-23-K; payload em 3 ondas; cobertura emocional explícita; aliciamento começou no funeral Salviano, aos 5 anos e meio, e o pacto veio aos 8. [[in-world-docs]] doc 8; [[foreshadowing]] F025 + F026 + F027." | Knowledge alta destrava em doc 8 |

### Facções

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **FIR** | "a federação dos ferro-velhos" | "Federação Industrial de Reciclagem; fundada -50 como cooperativa de boa-fé; cooptada pela Sterling" | "vassala Sterling, cartel mafioso lavando ativos; Diretor Cassiano Vorto em GusWorld City; handler Dante; opera Distrito V; saudação interna 'Runtime estável' (F006). [[factions]] §FIR; [[lore-bible]] §3 Era 3." | 1ª oficina Periferia |
| **Ordem Recursiva** | "a igreja velha dos relógios" | "guardiã das Catedrais Neo-Sylvania; tradicionalista; Mestre-Hierofante Velhusto líder" | "aliada cautelosa; protocolo Selagem Asmódica (-78); perdeu Catedral Menor de São Vargas (-3); Ardenia Falke + Cândido Rui desaparecidos; expedição Catedral perdida ato 2 com Bento. [[factions]] §Ordem; [[foreshadowing]] F041 + F071." | 1ª visita Catedral Principal |
| **Cult Mirage** | "o culto do Setor Mirage" | "movimento artístico-religioso originalmente genuíno (Sonja Murmúrio co-fundadora -35); facção pró-Sterling Adila Murmúrio domina" | "duas alas: artistas genuínos (Florín Estopa, Marlena Aurora, aliáveis pós-arco Iara) + pró-Sterling (Adila + Cleomir Vasta + Tâmela Brida + Otoniel Rens); Pacto Sensorial = cessão de dados encoberta (doc 4); Atualização Sensorial = festival manipulador. [[factions]] §Cult Mirage; [[in-world-docs]] doc 4." | 1º Atualização Sensorial Setor Mirage |
| **Underground do Silêncio** | "os caras da rádio antiga" | "movimento clandestino; antenas analógicas; Padrinho Tiago coordena célula GusWorld City" | "consolidado depois da batida de -50, com o nome cunhado depois de -40; preserva docs comprometedores (Apex-Data audit doc 5; pichações Polis-Vermelha doc 11); contato com Cidades-Gêmeas; Linda lidera célula jovem; usa token-rádio como moeda. [[factions]] §Underground; [[characters/linda-siren|linda-siren]]." | 1ª visita Zona do Silêncio |
| **Pelicano Branco** | "o vilarejo da Jaci" | "aldeia-fronteira Selve; comunidade matrilinear; Anciã Mariana Vanderbist líder" | "fundada -45 por Anciã Soraia Vanderbist; descendente dos sobreviventes do Êxodo Neo-Sylvania (-720); preserva Antigo Diário da Selve (doc 7); 880 sementes-relíquia em Câmara DNA; tradição Dia das Sementes (22 junho). [[factions]] §Pelicano; [[in-world-docs]] doc 7." | 1ª visita vilarejo |
| **Selve Sombria** | "a floresta perigosa" | "ecossistema sobrevivente Era 1; 3 regiões (Orla Recursiva / Pântano de Markov / Núcleo Kernbrot); matemática rígida" | "auto-organizada em padrões fractais e estocásticos; bug = anomalia diagnóstica; bioluminescência é log; sob ataque (GRE + Patch-Zero); regra Pillar 2 imutável. [[lore-bible]] §6." | 1ª incursão Orla |

### Eras e lore de fundo

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **Era 1** | "antes, há muito tempo" | "Pré-Código (Neo-Sylvania); -1100 a -700; computação analógica; cooperação com Selve" | "construção em pedra/vidro/biomassa programada; sem silício; Catedral-Mãe lacrada por dentro em -750; Anomalia Primeira em -820 (ancestral Patch-Zero); colapso por causa desconhecida; Hiato -700 a -150 = silêncio narrativo deliberado. [[timeline]] Era 1; [[lore-bible]] §3 Era 1." | 1ª menção Neo-Sylvania |
| **Era 2** | "a era da fundação" | "Era do Compilador; -150 a -25; pioneiros decodificaram substrato; C-Arcane / Asmódico / Óxido / Pythia desenvolvidos" | "tom: pragmatismo cooperativo, código aberto, Tomo da Pilha Sobrecarregada; estável; ancestrais diretos dos companions são fundadores de linguagens (Atelaiá Chevalier / Tamara Neumann / Iremar Berenger + Anhuera Vanderbist); FIR fundada -50; Cult -35; Underground depois de -50. [[timeline]] Era 2." | 1ª Festa da Compilação (MG-004) |
| **Era 3** | "a era de agora" | "Era Sterling; -25 a presente; Sterling Corp consolidou monopólio; GRE em operação" | "Sterling Locke publicou DRE em -25; canibalizou Apex-Data (-19/-16) + Nexus-Cloud (-15) + Core-Synth (-12); FIR capturada; Polis-Vermelha caiu -2; Patch-Zero escapou -0.25; clareiras cinzas GRE Selve Profunda. [[timeline]] Era 3." | Cena abertura Núcleo Metropolitano |
| **Neo-Sylvania** | "civilização antiga" | "nome cunhado pelos arqueólogos da Era 2; original perdido; civilização Era 1 que construiu as catedrais e os cripto-glifos" | "cooperação ecológica plena com Selve; mestres-engenheiros tentaram domesticar a anomalia (-800), precedente direto da falha Sterling; queda em -750; 8 catedrais no total: 5 conhecidas (2 controle Ordem; 3 saqueadas Sterling: Atelaiá e São Vargas em -3, São Camilo em -8), a Catedral Submersa e 2 perdidas de localização desconhecida (coordenadas em cripto-glifo doc 15 Ouro). [[lore-bible]] §3 Era 1; [[in-world-docs]] doc 15." | 1ª visita Catedral Principal |
| **Hiato** | "tempo escuro" | "-700 a -150; cinco séculos de regressão tecnológica entre queda Neo-Sylvania e Era 2" | "silêncio narrativo deliberado; aldeias-fronteira sobrevivem; Asmódico passa oralmente; cripto-glifos preservados em catedrais lacradas; cidades caem; ninguém vivo lembra direito por quê. [[timeline]] Hiato." | 1ª aula histórica escola pública |
| **Patch-Zero (lore profunda)** | "o problema antigo" | "Anomalia Primeira documentada em -820 nos cripto-glifos como 'o limite que escolheu falar'" | "linhagem ininterrupta de manifestação ao longo de 820+ anos; cada era falhou em destruir; só Era 1 e Verônica Atelaiá (-45) e Gus (presente) chegaram a 'selar, não erradicar'. [[lore-bible]] §8; [[foreshadowing]] F054 + F056 + F064." | Doc 3 (Atelaiá) |

### Conceitos técnicos e gameplay

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **Knowledge Progression** | "tipo de XP de descobrir coisa" | "score HUD que sobe conforme Gus lê docs, conversa com NPCs específicos, decifra cripto-glifos, faz puzzles lore" | "Pillar 1; gate de endings (Bronze/Prata/Ouro); 8 categorias canônicas (Lore-Era1/Era2/Era3, Lore-Selve, Lore-Underground, Lore-Cult, Lore-Sterling, Lore-Companion-X); invalidada localmente em zonas Patch-Zero (anti-padrão); foldback narrativo trata como crédito acumulado. [[arco-principal]] §endings." | Tela de Knowledge no Diário |
| **Compilação do Codex** | "como o Gus combina cartas" | "mecânica de combinar 3 tokens em stack pra gerar conjuro; ordem importa; combinações híbridas mais poderosas" | "mecânica-âncora #2; famílias diferentes na mesma stack produzem conjuros híbridos (poderosos, mais difíceis de compilar); tokens incompatíveis falham e gastam 1 ciclo. [[lore-bible]] §7.5 + §7.6." | Tutorial combate |
| **Stack 3 slots** | "três espaços do conjuro" | "[FAMÍLIA] + [MODIFICADOR de TIPO] + [ALVO]" | "ordem importa; combinatória ~200 conjuros pré-planejados; 5-10 combos secretos não óbvios (Compilação Reversa, Recursão de Eco, Null x Null). [[lore-bible]] §7.5 + §7.8." | 1ª compilação |
| **Anti-padrão** | "quando o Gus não consegue prever" | "fenômeno em que Knowledge Progression é invalidada localmente; óculos tático mostra estática; previsibilidade da Selve falha" | "marca diagnóstica de presença Patch-Zero canal 4 (bug visual ambient); shader Perlin que rege flora/fauna glitcha visualmente; Pillar 2 'sob ataque' mas não 'falso'. [[lore-bible]] §8.1; [[characters/patch-zero|patch-zero]] §canal 4." | 1ª zona contaminada Selve |
| **Score HUD** | "número que aparece no canto" | "indicador numérico de Knowledge total visível no HUD; entries do Diário NÃO mostram número exato" | "design híbrido (Bloco H): score HUD pra feedback de progresso + Diário narrativo pra contexto; entries do Manuscrito contribuem com +X arbitrário sem expor o número ao texto. [[arco-principal]] §endings gating." | Tela HUD inicial |

### Cultura, comida, cumprimentos, tabus

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **feijão-computacional** | "comida da mãe" | "prato cotidiano do Núcleo Metropolitano; feijão refogado com pimentão e cebola caramelizada; Gargi oferece quando Gus volta pra casa" | "comida-âncora da safe base canônica Gus; aparece em [[environments/01-cidade-cyber-gotica]] como tag emocional; também trocado por crianças por peça de hardware no Mercado da Sucata Honesta. [[tradicoes-cultura]] §Comidas." | 1ª refeição apartamento Vance |
| **café-de-neurônio** | "café forte" | "café com canela e gengibre; coquetel 'anti-burnout'; consumido pela Pilha Sobrecarregada no Dia do Tomo" | "biscoito-de-loop como acompanhamento; aposentados Era 2 jogam dominó com garrafa térmica sempre cheia; Vanda do Café vende ambulante (3 créditos); cena emocional Edilma Alencar serve sem palavra. [[tradicoes-cultura]] §Dia do Tomo." | Cena abertura (Gargi serve) |
| **pão-de-bit** | "pão da mãe" | "pão simples de massa quadriculada; tradicionalmente em duas cores; com canela na receita da Gargi, sem na receita da Inácia" | "marca cultural Era 2; pão cerimonial menor da Festa da Compilação (bolo-de-bit é o grande); MG-007 contrasta receitas. [[tradicoes-cultura]] §1 Festa da Compilação." | Casa Inácia (MG-007) |
| **caldo-de-folha-fractal** | "comida da Selve" | "caldo de folha colhida em ramificação L-system da Orla Recursiva; herborista Pelicano Branco prepara" | "ingrediente Anciã Mariana; Helena Sirinhaém (herborista júnior) ensina receita; aliviante de febre; respeito ao substrato Selve (não colher mais que 1 folha por ramificação). [[tradicoes-cultura]]." | 1ª refeição Pelicano Branco |
| **pamonha-de-fronteira** | "pamonha regional" | "pamonha de milho Pelicano Branco; servida com mel de fungo-de-tronco-vermelho" | "comida de boas-vindas Pelicano Branco; Anciã Mariana oferece quando aceita visitante; gesto cultural de aceitação. [[tradicoes-cultura]]." | 1ª visita vilarejo (MG-023) |
| **cubos-energéticos Sterling** | "comida da empresa" | "ração corporativa Sterling Sustento; consumida em refeitório padronizado por funcionários níveis 1-3" | "satirizada em [[comic-reliefs]]; vidaúde nutricional medida em métricas KPI; níveis 4+ Sterling Corp comem 'fora da rotina' = privilégio classe; contraste explícito com comidas comunitárias Era 2. [[factions]] §Sterling §refeitório." | 1ª cena Cúpula Sterling |
| **Compila bem** | "cumprimento da cidade" | "saudação universal Núcleo Metropolitano; resposta 'Roda firme'" | "marca cultural Era 2 cooptada Era Sterling (Sterling Corp tentou substituir por 'Runtime estável'; fracassou parcialmente; FIR usa internamente). [[lore-bible]] §11.4; [[foreshadowing]] F006." | Cena abertura |
| **A engrenagem te guie** | "cumprimento dos relógios" | "saudação Ordem Recursiva; resposta 'A engrenagem te traga'; usado em catedrais" | "ritual Asmódico; gesto cinético (toque leve no pulso direito do interlocutor); Bento usa naturalmente; tradicionalistas Velhusto preservam. [[tradicoes-cultura]] §Vigília Neo-Sylvania." | 1ª visita Catedral |
| **Boa raiz** | "cumprimento do vilarejo" | "saudação Pelicano Branco; resposta 'Boa muda'; gestual leve de mão na terra ou no chão" | "ritual Pelicano Branco; reforça pertencimento agrícola; usado por Jaci com Gus em MG-023; Anciã Mariana ensina forasteiros. [[tradicoes-cultura]] §Dia das Sementes." | 1ª visita Pelicano (MG-023) |
| **Brilhe bem** | "cumprimento do Mirage" | "saudação Cult Mirage; resposta 'Brilhe junto'; gesto de mão aberta para baixo" | "marca cultural Cult; ala artista genuína usa sinceramente; ala Adila usa instrumentalmente; gesto compatível com leitura micro-expressão (Pacto Sensorial). [[in-world-docs]] doc 4." | 1ª visita Setor Mirage |
| **Festa da Compilação** | "festa de setembro" | "1º setembro; aniversário primeira linha C-Arcane (-150); bolo-de-bit cerimonial em 8 partes" | "cooptada Sterling há 8 anos; palco grande Sterling + palco lateral Pilha Sobrecarregada; equipe fundadora original: Lin Tórun, Rosaria Galp, Henrique Pira, Marcela Sívo; Brígida Neumann hospeda versão antiga em quintal privado. [[tradicoes-cultura]] §1; MG-004." | 1º setembro in-game |
| **Dia do Tomo** | "festa do Tomo" | "13 março; comunidade técnica troca soluções em praça pública; tradição Era 2" | "honra a Pilha Sobrecarregada; café-de-neurônio + biscoito-de-loop servidos; resistência cultural a Sterling, mantida pela comunidade. [[tradicoes-cultura]]; [[comic-reliefs/cena-07-tomo-da-pilha-sobrecarregada|comic-reliefs cena 7]]." | 13 março in-game |
| **Vigília Neo-Sylvania** | "noite das catedrais" | "21 março equinócio outono; Ordem Recursiva abre catedrais ao público uma noite" | "multidões silenciosas observam relojoaria antiga funcionar; canto coral de tradição Neo-Sylvania (raro); Mestre Lavínia Sevra rege. [[tradicoes-cultura]] §Vigília." | 21 março ato 2 |
| **Dia das Sementes** | "festa do plantio" | "22 junho solstício inverno; Pelicano Branco celebra plantio do ciclo seguinte" | "herdada oralmente pré-Era 2; replantio de sementes-relíquia se acervo permitir; pamonha-de-fronteira ritual; Mariana conduz cerimônia. [[tradicoes-cultura]] §Dia das Sementes; [[foreshadowing]] F063." | 22 junho in-game |
| **Noite Calada** | "festa silenciosa" | "8 agosto; Underground do Silêncio celebra resistência analógica em silêncio coletivo" | "fundada -50; sem palavras; gestos rituais; Mara Bento conduz o ritual, com a Linda ao lado depois do arco dela; Padrinho Tiago, coordenador da célula de GusWorld City, guarda o fundo da sala. [[tradicoes-cultura]] §Noite Calada." | 8 agosto ato 2 |
| **Tomo da Pilha Sobrecarregada** | "livro coletivo da comunidade" | "documentação técnica coletiva mantida por séculos; soluções de problema gravadas por usuários sucessivos" | "nasceu -100 Era 2; documentação aberta institucionalizada; canon `comic-reliefs/cena-07-tomo-da-pilha-sobrecarregada.md` referencia; sebo na Praça do Compilador mantém versão atualizada. [[lore-bible]] §3 Era 2; [[foreshadowing]] F068." | 1ª visita Praça do Compilador |
| **Janelarum** | "sistema do computador Sterling" | "sistema operacional comercial Sterling Corp; trava periodicamente; vende serviços de manutenção" | "estratégia clássica Sterling: frágil deliberadamente para criar dependência de serviço; cena 11 `comic-reliefs/cena-11-janelarum-travou-de-novo.md` documenta; Apex-Data caiu de modo similar. [[lore-bible]] §3 Era 3; [[foreshadowing]] F031." | 1º terminal público |
| **Compilador (o Compilador)** | "termo cerimonial" | "mês do calendário com nome simbólico; mês de início do ciclo letivo; refere-se à figura simbólica do compilador C-Arcane original" | "cunho cultural Era 2; nome formal calendário herdado intacto; Festa da Compilação fecha o mês. [[tradicoes-cultura]] §Calendário." | MG-001 |

### Lugares (settings canônicos)

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **GusWorld City** | "a cidade do Gus" | "megacidade ciber-gótica; hub central; 5 distritos urbanos + Dutos Infernais (subterrâneo)" | "estabelecida -140 sobre sítio Neo-Sylvania de superfície (Anel Verde); visualmente evolui conforme Sterling expande controle (Pillar 5). [[lore-bible]] §5." | Cena abertura |
| **Núcleo Metropolitano** | "centro da cidade" | "distrito hub central; circuito impresso 3D; neon ciano; onde Gus mora; grid ortogonal" | "tom otimista degradante; companion-âncora Gus; Praça do Compilador como landmark; Universidade Pública preserva placa cerimonial. [[lore-bible]] §5.1." | Cena abertura |
| **Periferia Industrial** | "bairro dos ferro-velhos" | "Periferia; distrito 2; sucata, hardware descartado, oficinas independentes; lar de Dante; FIR opera abertamente" | "Galpão Cooperativo Alencar (legado familiar); Oficina Alencar atual (Dante operativo); Praça do Compilador onde aposentados Era 2 jogam dominó; cripto-glifos isolados em rachaduras (marcos rurais Neo-Sylvania). [[environments/06-periferia]]; [[foreshadowing]] F019-F029 + F061." | 1ª visita Periferia |
| **Setor Mirage** | "bairro das luzes" | "distrito de entretenimento; holografia densa; publicidade Sterling em todo poste; sede Cult Mirage" | "saturado, vertiginoso; companion-âncora Iara; Hierofante Adila Murmúrio lidera ala pró-Sterling; Atualização Sensorial = festival manipulador; cabo Óxido coaxial termina na subestação industrial 11 Periferia (captura intersetorial). [[foreshadowing]] F044." | 1ª visita |
| **Zona do Silêncio** | "bairro das antenas mortas" | "distrito 4; antigo distrito de transmissão analógica; antenas de rádio mortas; ruído branco residual; Underground se esconde" | "tons frios, vazios; companion-âncora Linda; Estação Espelho Acústico (Posto 7) = projeto Sterling abandonado; câmaras acústicas Neo-Sylvania (Era 1) sob a Zona descobertas em -3 por Joaquim Bartolomeu. [[foreshadowing]] F045 + F065." | 1ª visita |
| **Anel Verde** | "borda da cidade com a floresta" | "distrito 5; última fronteira urbana antes da Selve; estações botânicas; checkpoint federal corrompido; anomalias vazam" | "concreto musgado, biolúmen; trânsito (não companion-âncora); catedrais Neo-Sylvania parcialmente preservadas; ponto de entrada Selve via portal oficial (corrompido) ou pelos Dutos. [[lore-bible]] §5.1." | 1ª saída da cidade |
| **Dutos Infernais** | "túneis embaixo da cidade" | "rede subterrânea; catacumbas tecnológicas; plasma luminescente; arcos voltaicos; conecta os 5 distritos" | "companion-âncora Cauã; grupo runners juvenis (Tao Berisi, Inês, Bel, Pirilampo); fogareiro elétrico improvisado; cheiro 'fio queimado e café-de-neurônio'; quem domina os Dutos navega por baixo de toda a cidade. [[environments/04-dutos-infernais]]." | 1ª descida (MG-006) |
| **Catedrais Neo-Sylvania** | "igrejas antigas" | "estrutura gótica arcaica em ruína Era 1; mecanismos de latão ainda funcionando depois de séculos; Ordem Recursiva guarda" | "8 catedrais no total: 5 conhecidas (2 Ordem ativas; 3 saqueadas Sterling: Atelaiá e São Vargas em -3, São Camilo em -8), a Catedral Submersa e 2 perdidas de localização desconhecida; engrenagem-mestra de dentes em razão recorrente, 950 anos, no altar Principal; Pátio do Cronômetro-Hilário em Catedral menor; biblioteca privada Velhusto. [[environments/03-catedrais-neo-sylvania]]; [[lore-bible]] §6.3." | 1ª visita (MG-014) |
| **Cúpula Sterling** | "sede da empresa" | "santuário euclidiano estéril; geometria perfeita; branco-cromo; onde Sterling vive; boss final 2 fases" | "exterior: Catedrais de Silício corrompidas (fusão fracassada cidade + biomassa Selve, estrutura morta-viva); interior: sem traço orgânico, sem som de motor; tratado completo doc 1 disponível só aqui. [[lore-bible]] §5.2; [[in-world-docs]] doc 1." | Ato 3 entrada |
| **Selve Profunda** | "floresta funda" | "região avançada Selve Sombria; combina Pântano de Markov + Núcleo Kernbrot; padrões matemáticos densos" | "clareiras cinzas GRE (Sterling editando sintaxe em runtime); fauna com sintaxe quebrada (raposídeo sem cor coerente); estação retransmissora drone Sterling camuflada como pedra; Câmara DNA Neo-Sylvania com sementes-relíquia. [[environments/08-selve-profunda]]; [[foreshadowing]] F047-F049 + F063." | Arco Jaci (MG-025) |
| **Polis-Vermelha** | "cidade que caiu" | "cidade-irmã; infectada off-screen há 2 anos; quarentena Sterling; foi de lá que veio a amostra Patch-Zero importada" | "laboratório regional Sterling; cidade-irmã caída como lição visível; pichações coletadas Underground (doc 11 Ouro); avisos cifrados chegam por antena. [[lore-bible]] §9.1; [[in-world-docs]] doc 11." | Knowledge média via terminais públicos |
| **Cidades-Gêmeas** | "as cidades irmãs do norte" | "Norte/Sul; saudáveis aparentemente; Underground forte; aliadas potenciais" | "escritório administrativo Sterling; resistência local infiltrada; contato via rádio analógica Mara Bento; podem ser alertadas em branching arco Linda #4. [[lore-bible]] §9.1; [[arco-principal]] branching Linda." | Knowledge média via Underground |
| **Heliópolis-Nova** | "cidade longe e hostil" | "cidade-irmã; submissa a Sterling há mais tempo; núcleo de mineração de hardware" | "quase colônia Sterling; eufemismo 'transferido pra Heliópolis-Nova' = desaparecido por Sterling; pouca informação confiável. [[lore-bible]] §9.1." | Lore secundário, sidequest opcional |

### Conceitos diversos (lore técnica + cultural)

| Termo | N1 | N2 | N3 | Trigger N1 |
|---|---|---|---|---|
| **cripto-glifo** | "símbolo na pedra" | "inscrição Era 1 em pedra; matemática avançada gravada; decifrável com paciência via Asmódico + C-Arcane combinados" | "12 pilares da Nave Principal das Catedrais; isolados em rachaduras de calçada Periferia (marcos rurais); estática quando scaneada DRE (resiste interpretação Sterling); doc 15 = placa cripto-glífica gate Ouro. [[foreshadowing]] F062 + F064." | 1ª visita Catedral (MG-014) |
| **vetor sonoro** | "modo da Linda atacar" | "onda sub-grave Óxido; 47Hz; arma e sensor simultâneo" | "Linda signature; sub-grave 'atravessa' barreiras Sterling (Estação Espelho Acústico ignorou frequências abaixo 60Hz, F046); detector de mentira parcial via tom de voz inconsistente (F016). [[characters/linda-siren]]." | 1º conjuro Linda |
| **biomassa programada** | "planta com regra" | "ecossistema Era 1 programado em fractal/L-system; bioluminescência como log; auto-organizado" | "respeita Pillar 2 (matemática rígida); sementes-relíquia preservadas em ampolas Era 1 ainda viáveis (880 espécies); cooperação ecológica plena pré-colapso. [[lore-bible]] §6.2; [[foreshadowing]] F063." | Tutorial Selve |
| **semente-relíquia** | "semente antiga" | "DNA preservado em câmaras herméticas Era 1; bancos genéticos em catedrais" | "Jaci usa na farmacopeia; 880 espécies viáveis no acervo Pelicano Branco + Câmara Neo-Sylvania; tabu cultural: não desperdiçar; replantio cerimonial Dia das Sementes. [[tradicoes-cultura]]." | Arco Jaci |
| **Engrenagem-Mestra** | "engrenagem grande do altar" | "engrenagem de dentes em razão recorrente, ~950 anos, no altar da Catedral Principal; state machine analógica Era 1 ainda operacional" | "Pillar 2 ao vivo; substrato latão; centro mecânico Asmódico; nunca parou; canta tração na vigília. [[foreshadowing]] F069; [[environments/03-catedrais-neo-sylvania]]." | 1ª visita Catedral (MG-014) |
| **Selagem Asmódica** | "protocolo do Bento" | "ritual cinético + cerimonial Ordem Recursiva para conter anomalia; combina relojoaria + canto coral" | "decretado -78 em resposta à tragédia Atelaiá Chevalier; ainda válido; Bento treinou desde os 4 anos; aplicado em Patch-Zero canal 4 quando possível (sela visualmente bug). [[lore-bible]] §7.9; [[timeline]]." | Arco Bento |
| **Tic regional Periferia** | "estalar os dedos" | "tic cultural runners juvenis Dutos; saudação informal entre crianças" | "Cauã estala antes de falar; tic regional, não pessoal; Tao Berisi também estala; Bel não (herdou só os tics úteis). [[characters/caua-volt]]; [[environments/04-dutos-infernais]]." | 1º encontro Cauã (MG-006) |
| **Pacto Sensorial** | "contrato do Cult" | "adesão ao Cult Mirage durante Atualização Sensorial; aparentemente simbólica; tem cláusula oculta de cessão de dados" | "captura micro-expressão facial, batimento, saccade ocular, pulso galvânico; dados encaminhados Sterling Corp Departamento de Imagem Pública; revelada por Iara em arco dela (doc 4 versão decifrada). [[in-world-docs]] doc 4; [[foreshadowing]] F037." | Atualização Sensorial Setor Mirage |
| **Octantes de Reabsorção** | "soldados da contenção" | "unidades operacionais Sterling Departamento de Contenção; mobilizadas em emergência Patch-Zero" | "Diretora Octávia Penedo comanda; 3-5 unidades mobilizadas em -0.25 pós-escape; falharam; nome eufemístico ('reabsorção' em vez de 'extermínio'). [[in-world-docs]] doc 14; [[characters/sterling-locke]]." | Knowledge média (doc 14) |
| **token-rádio** | "dinheiro do Underground"; "moeda" (gíria para token-rádio; não existe dinheiro físico) | "moeda paralela livre, anônima, sem lastro e sem controle, aos moldes do bitcoin, criada para contrapor a moeda controlada pelo governo; circula mais que o crédito Sterling rastreável e é tão fácil de usar quanto ele; não existe dinheiro físico" | "compatível com escambo no Mercado da Sucata Honesta; companions trocam quando precisam; Gargi troca token-rádio por crédito e crédito por token-rádio, com taxa: vende 1 token por 5 créditos e compra 1 token por 2, até 13 tokens por dia (a testar). [[lore-bible]] §11.4; [[environments/01-cidade-cyber-gotica]]." | Primeiro encontro com o Seu Bertoldo, que explica o token-rádio no começo; o saldo aparece daí, antes das cartas piratas |
| **Histórico apagado** | "memória do aparelho" | "log de calibragem em hardware (Tavus-Drive, ortodôntico); tradicionalistas consideram tabu apagar" | "Pillar 2: 'histórico é como a gente sabe pra onde a coisa vai' (Gus, foreshadow Dante); apagar histórico durante manutenção é red flag canon (cena 4 `comic-reliefs/cena-04-force-push.md`, F001). [[foreshadowing]] F001 + F028." | Cena 4 `comic-reliefs/cena-04-force-push.md` (MG-028) |
| **Compilação Reversa** | "combo escondido" | "combo secreto: 3 tokens específicos em ordem invertida da padrão; restaura HP de aliado proporcional ao dano sofrido na cena" | "documentado no Diário do Gus quando descoberto; mecânica diegética rara; 1 de 5-10 combos secretos canônicos. [[lore-bible]] §7.8." | Descoberta opcional |
| **Recursão de Eco** | "outro combo" | "combo secreto Sônico que persiste 1 turno extra cada vez que é refletido por superfície dura no setting" | "mecânica diegética: posicionamento conta; Linda + Gus signature; explora geometria do ambiente Asmódico (canto coral catedral preserva eco maior); 1 de 5-10 secretos. [[lore-bible]] §7.8." | Descoberta opcional |
| **Null x Null** | "anular o anular" | "combo secreto: contra-conjuro perfeito; anula totalmente o próximo conjuro inimigo, com custo alto" | "1 de 5-10 secretos canônicos; uso defensivo emergencial em boss; alto custo Tavus-Drive; recompensa player que entende Pillar 2 (sistema formal computável). [[lore-bible]] §7.8." | Descoberta opcional |

---

## Cross-refs

- **Lore-bible:** [[lore-bible]] §3 (eras), §6 (Selve), §7 (linguagens), §8 (Patch-Zero), §10 (facções), §13 (eventos cross-eras)
- **Personagens narrativos:** [[characters/gus|gus]] (voz canônica), [[characters/caua-volt|caua-volt]], [[characters/iara-lumen|iara-lumen]], [[characters/bento-requiem|bento-requiem]], [[characters/linda-siren|linda-siren]], [[characters/jaci-proxy|jaci-proxy]], [[characters/dante-grid|dante-grid]], [[characters/sterling-locke|sterling-locke]], [[characters/patch-zero|patch-zero]]
- **Arco e endings:** [[arco-principal]] (beats canônicos que disparam Manuscrito), [[arco-principal]] §endings (gating)
- **Cross-link Bloco I:** [[foreshadowing]]; entries Manuscrito conectam plants F001 (MG-028 / MG-030 / MG-032), F004-F005-F011 (MG-029), F013 (MG-030), F025 (MG-031, sub-quest knowledge alta), F026-F027 (MG-033), F035 (MG-034), F051 (MG-035), F054-F056-F064 (MG-035 + MG-036), F057 (MG-022), F069-F070 (MG-014 + MG-016), F072 (MG-018), F074 (MG-008)
- **In-world docs:** [[in-world-docs]]; Manuscrito referencia diretamente docs 1, 2, 3, 4, 5, 6, 7, 8 (knowledge alta retroativa), 9, 10, 11 (Ouro), 13 (Ouro), 14, 15 (Ouro)
- **Cultura e tradições:** [[tradicoes-cultura]]; cumprimentos, festas, comidas (MG-004, MG-007, MG-019, MG-023, MG-038)
- **Timeline:** [[timeline]]; Manuscrito ancora cronologicamente em mês de jogo, mas referencia ano-zero da timeline para datar
- **Facções:** [[factions]]; verbetes do glossário direcionam para detalhes operacionais
- **Pillars:** [[pillars]]; todo verbete N3 reforça Pillar 1 (Knowledge Progression) e Pillar 2 (sistema formal); voz Manuscrito reforça Pillar 4 (emoção contida)
- **Conteúdo cifrado (GW-25 e GW-42):** este arquivo não o cobre; só o caminho, `docs/narrative/deep/stinger/post-credits-deep.md` e `docs/_secret/_INDEX.md`

---

**Última revisão:** 2026-12-30: o adaptador Pythia é um programa que o Gus instala, numa cena com o Cauã por escrever (verbete do Tavus-Drive), e a F064 é herança de ideia, pelas decisões do líder de 30/12/2026. Revisão anterior: 2026-12-30: a MG-038 entra no Retorno pós-clímax, na volta para casa, pela decisão do líder de 30/12/2026, sem mudar o texto dela. Revisão anterior: 2026-12-30, 11:00: o câmbio da Gargi no verbete token-rádio, pela decisão do líder de 30/12/2026. Revisão anterior: 2026-12-30: ponteiro para conteúdo cifrado (Cross-refs), sem mudar nenhuma entrada. Revisão anterior: 2026-12-26: o verbete token-rádio ganha a gíria "moeda" e a aquisição do saldo com o Seu Bertoldo no primeiro encontro, pela decisão do líder de 26/12/2026 (12:29, e 11:35). Revisão anterior: 2026-12-26: o Manuscrito escrito no Diário, o caderno escolar do Gus, de papel, que aparece sobre a tela de jogo em pausa como um caderno escolar desenhado de páginas para tocar e virar sem animação (Escopo; Princípio de voz; Catálogo de Manuscrito; MG-018; Amostras de prosa), pela decisão do líder de 26/12/2026, com a aparência e a tinta das páginas em aberto, aguardando o líder (Princípio de voz); o Tavus-Drive como mini computador vestível no antebraço esquerdo (Glossário, Hardware Gus), pela decisão do líder de 26/12/2026 sobre os gadgets. Revisão anterior: 2026-12-25: o verbete Dia do Tomo e o gatilho dele em 13 de março, pela decisão do líder de 25/12/2026 sobre o Dia do Tomo; o gatilho da página MG-004 é o fim do Ato 2, pela aceitação antecipada do líder de 25/12/2026; o conteúdo da página fica como está. Revisão anterior: 2026-05-16. Canônico (Bloco H, doc 1 de 2). Atualizações exigem aprovação do criador supremo.
