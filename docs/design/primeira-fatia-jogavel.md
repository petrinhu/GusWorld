# Primeira fatia jogável: a missão de abertura

**Status:** escopo decidido pelo líder em 07/12/2026 e em 23/12/2026, com cinco pendências dele na §11. Página escrita pelo item `D69`.

**O que esta página é:** a página única do recorte da primeira fatia jogável. O plano de playtest, a revisão do guia de arte e as ondas de código jogável apontam para ela. A regra de cada sistema continua no documento dele; aqui ficam o que entra, o que fica fora e como a fatia se aceita.

**Cross-ref:** `docs/decisoes-do-lider.md` (decisões de 07/12/2026, linhas 24 a 48, e as decisões técnicas dos C-levels de 07/12, a ratificar); `docs/design/gus-abertura.md` §13; `docs/qa/playtest_plan_vs.md`; `docs/art/style-guide.md`; `docs/design/mundo-topologia.md` §4; `docs/design/mecanicas/save-por-local.md`; `docs/design/mecanicas/modos-morte.md`; `docs/design/mecanicas/economia.md` §3.3; `docs/design/mecanicas/combat.md`; `GODS_LAWS.md` (LEI ZERO, GW-05, GW-06, GW-07, GW-13, GW-17, GW-26, GW-27, GW-29, GW-38, GW-39).

**Convenção:** pt-br, sem travessão. "Passo" é a linha da espinha da missão em `docs/design/gus-abertura.md` §13.3.

---

## 1. A decisão

Decisão do líder de 07/12/2026, por `AskUserQuestion`, verbatim: *"Missão de abertura (Recomendado)"*. O índice de decisões registra assim a opção escolhida (`docs/decisoes-do-lider.md`, linha 32):

> A primeira fatia completa, em qualidade final, para testar com a família, é a missão de abertura: a descida dos Distritos Inferiores até os Dutos, com investigação pelo scan, o enigma de energia em três circuitos com o Cauã, o primeiro combate em dupla, um ponto de save e morte só no modo Médio. Ficam fora a floresta, o hospital completo, a loja, as outras dificuldades e a música final. Aceite: jogável de ponta a ponta sem travar, repetição determinística provada e três testadores sem ajuda.

## 2. Por que uma página única

As ondas de código jogável precisam de um alvo só, e o primeiro teste com a família precisa de um objeto fechado antes de começar. Sem recorte único, o código constrói sistemas que a fatia não usa, o plano de playtest mede o que a fatia não tem e a revisão do guia de arte espera uma fatia que não vem. O custo é alto por um motivo: os três testadores só jogam uma vez sem conhecer o jogo, e o que o primeiro teste deixar de medir não se mede de novo com jogador novato.

## 3. Hipótese

Acreditamos que a missão de abertura, jogada do começo ao fim em qualidade final, mostra a um jogador novato o ciclo do jogo (ler o mundo com o scan, deduzir, resolver um enigma em dupla e lutar em dupla) sem que ele precise de ajuda. Saberemos que deu certo quando os três critérios de aceite da §6 passarem juntos.

## 4. Quem joga

- **Os três testadores** do plano de playtest (`docs/qa/playtest_plan_vs.md` §2), cada um sozinho e sem ter assistido a outra sessão.
- **O trabalho que o jogador quer fazer:** quando começo o jogo sem saber nada, quero descobrir sozinho o que está errado no bairro e resolver com a minha cabeça, para sentir que penso como o Gus.

## 5. Escopo

A fatia começa no quarto do Gus, ligado à rua dos Distritos Inferiores pela escada do prédio e pela porta da rua, em uma tela, com a volta para casa sempre aberta (decisões do líder de 23/12/2026), e termina quando a dupla vence o primeiro combate e sai dos Dutos (fim do passo 8).

### 5.1 Dentro, por decisão do líder

1. **A descida dos Distritos Inferiores até os Dutos.** O Gus desce da rua aos Dutos Infernais pela boca do Pátio de Sucata, na metade norte do bairro, sem salto de cena e sem trava dura (passos 1 e 6; decisão do líder de 23/12/2026). A missão fica nos níveis de cima dos Dutos, e o pilar grande da Era 1, no quinto nível, fica para depois (decisão do líder de 23/12/2026); no caminho ficam o pilar menor da mesma obra, onde está o aparato, e os destroços da Subestação 7; diante dos destroços, o Cauã reage mal ao lugar, e nada se explica (`gus-abertura.md` §13.6). Depois do recrutamento, o Cauã segue o Gus em fila, pelo rastro dos passos dele, sem desviar de obstáculo por conta própria, e fala frases curtas em pontos marcados do mapa (decisão de 07/12, linha 35). Desenho: `gus-abertura.md` §13.1, §13.2 e §13.6; `mundo-topologia.md` §4, onde esta é a primeira aresta do grafo; `PLACES.md`. Itens: `D72`, `D74`.

2. **Investigação pelo scan.** Os aparatos dos vizinhos começam a agir como possuídos. O Gus lê cada um com o scan dos óculos, cada leitura dá um dado (a hora, a direção do sinal, o tipo de corrupção), a direção aponta para um marco do bairro e nunca para um ponto cardeal (decisão do líder de 23/12/2026), e o jogador cruza os dados até achar o foco. Aonde a trilha leva (passos 2 a 5) é área cifrada, `docs/_secret/investigacao-da-abertura-solucao.md`. As leituras ficam registradas para o jogador consultar, e a forma dessa tela espera a GW-27. Desenho: `gus-abertura.md` §13.3 e §13.4; `core-loop-exploracao.md`; `pillars.md`. Itens: `D74`, `D72`.

3. **O enigma de energia em três circuitos com o Cauã.** Nos Dutos, um aparato da Era 1 ainda ligado é a máquina de passagens, com um ruído sutil e sem nome dentro dele. A fonte da interferência da dungeon e a máquina de passagens são duas máquinas (decisão do líder de 26/12/2026); este aparato é a máquina de passagens (decisão do líder de 01/01/2027, 16:43, verbatim: "A das passagens (Recomendado)"), desligada no Ato 1, e a interferência da dungeon continua lá (`save-por-local.md` §6, item 9). O Cauã aparece hostil, achando que o Gus causou o defeito, e os dois desligam o aparato juntos: o jogador lê o circuito com o scan e decide a ordem dos nós, e o Cauã conduz a corrente nessa ordem. São três sub-circuitos em sequência, cada um com uma regra nova: ordem, evitar o nó corrompido e redirecionar (passos 6 e 7). Desenho: `gus-abertura.md` §13.5, §13.5b e §13.6; `mundo-topologia.md` §4 (Dutos, aparato da abertura). O desenho de cada sub-circuito segue aberto em `gus-abertura.md` §13.7.

4. **O primeiro combate em dupla.** Na saída dos Dutos, um autômato corrompido pelo mesmo sinal bloqueia um corredor estreito, e o Gus e o Cauã lutam juntos (passo 8). Valem as decisões de 07/12 sobre a luta: cada um faz até três ações na sua vez, e a espera até a próxima vez é a soma do custo delas; o inimigo escolhe o alvo por sorteio com pesos, feito quando a intenção aparece e gravado, e o que a tela mostra é o que acontece; de graça, o jogador vê o tipo da próxima ação, o alvo e o dano aproximado, e o detalhe sai da leitura paga dos óculos; o golpe recebido toca só efeito sonoro, nunca voz; o Gus leva cinco comuns e um espaço de especial. Desenho: `combat.md`, `battle-screen.md` e `deck-mao-sistema.md`; `docs/decisoes-do-lider.md`, linhas 26 a 28, 34 e 41. Itens: `D79`, `D80`, `D73`, `D77`. O inimigo é o Sentinela-Bit, com a aparência e a história do autômato da missão, partindo dos números que ele já tem e medido de novo para a dupla, e segue valendo a regra de só um inimigo fraco no tutorial (`onboarding-vs.md`, DA-1) (decisão do líder de 23/12/2026).

5. **Um ponto de save.** Leitura recomendada: o único ponto de save é a porta de entrada dos Dutos, a dungeon de abertura. A regra da porta dentro da dungeon já está decidida (`docs/design/mecanicas/save-por-local.md` §1.3; resposta de 01/01/2027, 20:10, "Na porta da dungeon (Recomendado)", para fechar depois da luta vencida). A pendência 4 está resolvida: o save livre vale em qualquer rua da primeira parte jogável (líder, 01/01/2027, 21:46, verbatim: "Sim, em qualquer rua (Recomendado)"), e dentro de dungeon só na porta. Como em toda dungeon, lá dentro há interferência: não há save, manual nem automático, nem mini-mapa (decisões do líder de 25/12/2026), e carregar devolve o Gus à porta (política de save por local de 08/07/2026, `save-por-local.md` §1.2). Fechar o jogo no meio da luta não guarda nada dela, e ao reabrir o jogador volta ao último save feito antes da luta. No fim da dungeon de abertura, o Faraday entrega a carta Gaiola de Faraday (`save-por-local.md` §2.2); se a entrega entra na fatia: em aberto, aguarda o líder. Desenho: `save-por-local.md` §1.2 e §1.3. Itens: `D70`, `D72`, `D11`.

6. **Morte só no modo Médio.** O jogo novo nasce em Médio, a dificuldade padrão, que é a única da fatia; por isso a fatia não tem a tela de escolha de dificuldade. Quando a morte dispara, o Gus acorda no Hospital com a perda do Médio; o gatilho é o Gus chegar a 0 de HP (pendência 2, fechada), e o que esse hospital mínimo tem e onde ele fica é a pendência 3. Fechar o jogo não é morrer. Desenho: `modos-morte.md` §1 e §2.1; `economia.md` §3.3; `pillars.md`, seção "Game over"; `save-por-local.md` §1.3. Itens: `D70`, `D75`.

7. **O quarto do Gus.** Só o quarto, o beat 1 da abertura, com o scan nos objetos e o teste da carta, ligado à rua pela escada do prédio e pela porta da rua, em uma tela, com a volta sempre aberta (decisões do líder de 23/12/2026). É onde o primeiro teste mede a meta dos cinco minutos. Desenho: `gus-abertura.md` §2; `onboarding-vs.md` §2. Item: `D71`.

### 5.2 Fora, por decisão do líder

- A floresta (Selve Sombria), e com ela a mistura de cidade e floresta.
- O hospital completo: fica só o despertar mínimo da pendência 3.
- A loja.
- As outras dificuldades: Fácil, Difícil e Hardcore.
- A música final: no lugar dela tocam as duas músicas provisórias que já existem, só nesta fatia (`assets/AUDIO_KIT_PROVISORIO.md`).

### 5.3 Fora por não estarem na missão nem na decisão

Nada nesta lista foi cortado por esta página: são partes que a missão de abertura não tem (`gus-abertura.md` §13.3) e que a decisão não pôs dentro. Entrar com qualquer uma é decisão do líder.

- A abertura antes da missão, fora o quarto do Gus (§5.1, item 7): a botica do Brunus, o recado e a partida (`gus-abertura.md` §1 a §6).
- O puzzle de patrulha do Gambito e qualquer patrulha com cone de visão.
- Encontros aleatórios e qualquer luta além da primeira.
- Os outros companheiros: na fatia, só o Cauã entra na party.
- A tela de montar o baralho, as estações de fabricação e as árvores de habilidade.
- A estamina e a corrida (`stamina.md`).
- O Diário e o registro de pistas além do que a missão escreve neles.
- As outras áreas do grafo e a porta dos Dutos para o subsolo do Edifício Vance (`D27`). Ver a pendência 7.
- O inglês como critério de aceite. O texto que chega ao jogador sai do catálogo por chave desde a primeira linha (GW-39); o conteúdo completo nos dois idiomas é condição de lançamento (corte C-09), não da fatia.

### 5.4 O que vale em toda a fatia

- **Enigma e investigação (GW-38):** *"qualquer solução em que o jogo aponte a resposta contradiz esta decisão"*. O scan mostra só que o objeto é interativo, o estado dele e a silhueta, nunca a regra, a fórmula nem o método (decisão de 07/12, linha 30). O realce de interativo é igual para todo elemento de um enigma, nunca filtrado pelo acerto (decisão técnica do CTO de 07/12, ratificada pelo líder em 23/12/2026). Nem o Cauã, nem a Doralice, nem os vizinhos anunciam o padrão numa fala; nenhuma passagem cede à insistência nem à tentativa exaustiva confortável; o jogo confere só a resposta certa.
- **Câmera e locomoção (GW-26):** câmera fixa, e nada na fatia ensina a girá-la; o Gus anda em oito direções e é desenhado nas cardeais.
- **Texto e voz:** nenhum tutorial em parede de texto e nenhuma abertura cinematográfica com mais de noventa segundos (corte C-16); nenhuma voz (corte C-04).
- **Som:** ambiente primeiro (`docs/narrative/deep/ontologia/leitmotivs-musicais-detalhados.md` §1 e §4): no quarto do Gus e na rua dos Distritos Inferiores, o Relógio da Praça, o ambiente da cidade; nos Dutos, a Respiração do Duto. Tocam as duas músicas provisórias, a da cidade e a da arena, com origem declarada. Os sons da fatia esperam o visual da luta e o som do GlintFx (decisão do líder de 23/12/2026).
- **Desempenho:** nenhum número de quadros, entidades ou partículas fixado antes de medir, com instrumento de medida desde a primeira cena, e o número medido alimenta a revisão do guia de arte (decisão técnica do CTO de 07/12, a ratificar).
- **Arte:** qualidade final nas duas áreas, no quarto do Gus e em todo o elenco da missão, com uma paleta por área (decisão de 07/12, linha 29) e a sombra de sprite vinda do motor, em tempo de execução, nunca desenhada (`docs/art/style-guide.md` §13). Qualidade final é a da ficha de 8 conferências (`docs/art/style-guide.md` §14), e a lista de arte e a ordem de produção estão na §5.5 (decisões do líder de 23/12/2026). Toda imagem é aprovada pelo líder; os agentes preparam os pedidos por lote, conferem pela ficha, medem e dão nome aos arquivos, e o tempo por imagem aprovada, medido na fatia, vai para a revisão de plano e escopo (`docs/art/style-guide.md` §15).

### 5.5 A lista de arte

Decisão do líder de 23/12/2026: a lista de arte da fatia fica fechada, e cada peça é final quando passa na ficha de 8 conferências.

- **Personagens, perto de 93 desenhos:** o Gus e o Cauã, com 12 desenhos de mapa e 13 de luta cada; a Doralice, com 4; três vizinhos, com 12 (o número de vizinhos se confirma pelo desenho da missão); o Sentinela-Bit, com 4 de mapa e 5 de luta; e dois inimigos fracos para as lutas livres do fim, com 18.
- **Cenário:** três jogos de chão e parede: o quarto do Gus, a rua dos Distritos Inferiores e os Dutos.
- **Objetos, uns 21:** os aparelhos possuídos em dois estados, o fragmento, o pilar, os destroços, o aparato com os nós em seus estados, a porta do save, os móveis e os postes.
- **Efeitos, 13:** a família elétrica, o golpe básico, as seis cartas do Gus, o acerto, o crítico, a falha, a derrota do inimigo e a linha do scan.
- **Retratos:** 8.
- **Paleta dos Dutos:** amostra do diretor de arte, a aprovar pelo líder (`docs/art/style-guide.md` §4.5).

Ordem de produção: régua (os tamanhos na tela, `docs/art/style-guide.md` §8), folhas de modelo, Gus e Cauã andando, quarto, rua, Dutos e luta.

## 6. Critérios de aceite

Os três passam juntos, ou a fatia não está aceita.

### 6.1 Jogável de ponta a ponta sem travar

- Dado um jogo novo em Médio, quando o jogador vai do começo da fatia até a dupla vencer o primeiro combate e sair dos Dutos, então o jogo não fecha sozinho, não congela e não deixa o Gus num ponto de onde não se avança.
- Dado que o Gus morreu no Médio, quando ele acorda, então o jogador consegue voltar aos Dutos e terminar a missão.
- Dado que o jogador fechou o jogo no meio da luta, quando reabre, então volta ao último save feito antes dela, e o save não traz nada da luta.
- Dado que o jogador salvou na porta dos Dutos, quando carrega esse save, então volta à porta. Dado que salvou na câmara do Faraday, com a Gaiola ligada, então volta ao ponto onde salvou (`docs/design/mecanicas/save-por-local.md` §1.3 e §2.2).

Quem confere: o `qa-engineer`, que não implementou a fatia, em ambiente isolado (GW-35), em cada plataforma em que um testador vai jogar, cada uma conferida por si (GW-09). Depois, a própria sessão com a família.

### 6.2 Repetição determinística provada

- Dados a semente e a lista de comandos de uma partida que atravessa a fatia inteira, inclusive um caminho com morte no Médio, quando a partida é reexecutada sem janela, então o estado final sai igual, byte a byte, nas cinco plataformas do CI (GW-09, GW-17). É o teste permanente do `D13`. Comparar estados pelos bytes da serialização do save é decisão técnica do CTO de 07/12, ratificada pelo líder em 23/12/2026 (`ADR-028`, ponto 8).
- Dadas a semente e os comandos da luta da fatia, quando a luta é reexecutada sem janela, então a lista completa de acontecimentos (quem agiu, em que ordem, quanto de dano, que estado entrou) sai igual à lista esperada, guardada no próprio teste, nas nove combinações de sistema e compilador do CI. A luta não entra no save, por isso se compara pela lista. Esse teste nasce com a primeira regra que sorteia, no `MA3`, e não no fim do plano (decisão do líder de 23/12/2026).
- Dado um save, quando o jogador carrega e repete as mesmas escolhas, então o resultado se repete. As exceções do jogo, o caos do Patch-Zero e a ordem dos golpes dos chefes, sorteada de novo a cada tentativa, não estão na fatia.

### 6.3 Três testadores sem ajuda

- Dado cada um dos três testadores, jogando sozinho, quando joga a fatia do começo ao fim, então termina sem nenhuma ajuda. Intervenção verbal do facilitador conta como ajuda (`docs/qa/playtest_plan_vs.md` §5). Pela letra da decisão, o aceite pede os três.

Como o jogo chega a eles: um arquivo compactado por sistema, sem instalador nem assinatura, com o save na pasta padrão do sistema e um relato gravado quando o jogo fecha por defeito (decisão do líder de 23/12/2026, itens `DIST-1` a `DIST-3` do `TODO.md`).

## 7. A fronteira com o GlintFx (LEI ZERO)

A janela, o laço principal, a entrada, o som e o desenho são do GlintFx, e a fatia escreve só a lógica do jogo, sem contorno, sem dublê e sem modo que simule o framework (LEI ZERO, GW-05). Em 23/12/2026 o líder fixou a ordem que o GlintFx é pedido a seguir: sorteio, teclado, texto, mapa, telas, som e selo, sem gerador provisório no jogo. Pelas mensagens do GlintFx no bus, faltam:

| A fatia precisa de | Situação no GlintFx | Anotação |
|---|---|---|
| Mapa, passo e colisão | fora da biblioteca; vale a onda W11a dele, depois dos controles da janela e da entrada, sem data. O leitor de mapa recebe os bytes já na memória, e o jogo abre o pacote selado. As consultas de passo, visão e caminho ainda não existem, só planejadas como núcleo puro (respostas do GlintFx de 23/12/2026). Os mapas da fatia esperam o editor de mapas completo, com janela (decisão do líder de 23/12/2026) | pedido ao GlintFx: respondido; sem contorno do GlintFx nem do editor de mapas |
| Texto na tela | fora da biblioteca em 10/12/2026, sem ordem | pedido ao GlintFx: falta que ele já conhece |
| Som, para a música, os efeitos e o ambiente | fora da biblioteca: o framework ainda não toca som. O GlintFx aceitou o pedido inteiro, antes da 1.0 e sem data: efeitos ao vivo (filtro, eco e reverberação, distorção, distância), o básico (repetir sem emenda, camadas começando juntas, volume e lado por som, altura por toque, som a partir de bytes na memória, arquivo longo tocado aos poucos) e a leitura de WAV e Ogg Vorbis, além de FLAC e MP3; no Linux, o som exige PipeWire (resposta do GlintFx de 23/12/2026) | pedido ao GlintFx: aceito |
| Tradução de marcação de tela, para a tela de luta, o registro de pistas e o menu de save | ainda não existe, e até lá nenhuma interface se escreve (GW-27) | pedido ao GlintFx: vai com o uso real quando a fatia esbarrar |
| Gerador de sorteio, para a mira, a variância e o replay | ainda não existe, sem cabeçalho nem código; começou em 23/12/2026 como trilha paralela dele (onda W9-D), sem data (resposta do GlintFx de 23/12/2026) | pedido ao GlintFx: respondido; primeiro da ordem |
| Selo do envelope do save | sem data (`E1`) | pedido ao GlintFx: respondido |
| Luz com volume sobre o sprite, para a arte final, sobre a imagem comum e sem mapa de relevo por imagem (decisão do líder de 23/12/2026; a sombra no chão já existe na v0.12.0.2, resposta do GlintFx de 22/12/2026) | pedida em 01/09/2026, aceita lá como `R2D-SPRITE-SHADE`, sem data (`P6`) | pedido ao GlintFx: aceito |

Cada pedido com o uso real da fatia vai pelo bus quando o código esbarrar na falta, nunca por antecipação (GW-07), e sem classificar prioridade.

**O que se escreve antes do GlintFx:** as regras puras, em TDD estrito, sem cabeçalho do framework (GW-05, GW-06). A dedução da investigação e o enigma dos três circuitos não precisam de sorteio, de cifra nem de tela. A parte da luta que sorteia espera o gerador (GW-17), o save em disco espera o selo (GW-25), e a fatia jogável espera a tela. A ordem de execução vive no `TODO.md`, recortada pela missão de abertura nos itens `MA1` a `MA6` (decisão do líder de 23/12/2026).

## 8. Trade-offs aceitos

- **Qualidade final numa fatia pequena:** a arte final das duas áreas e de todo o elenco da missão chega antes de qualquer outra área. Ganho: a família testa o jogo como ele vai ser. Custo: a fatia depende do trabalho de arte do líder e da sombra de sprite do GlintFx.
- **Uma luta só:** mede o primeiro contato com o combate, não o ritmo de luta de uma área, e o balanceamento do jogo não sai desta fatia.
- **Uma dificuldade e um ponto de save:** a fatia prova a regra de save da dungeon de abertura e a morte do Médio, e nada dos outros modos.
- **Música provisória:** a fatia toca as duas músicas provisórias que já existem, e o teste não mede a trilha final.

## 9. Riscos

1. **A fatia depende de quatro faltas do GlintFx sem data:** a tela, o sorteio, a cifra e o som; numa fatia de qualidade final, os sons só nascem depois do visual da luta e do som do GlintFx. Mitigação: escrever já as regras puras da fatia, mandar cada pedido com o uso real quando o código esbarrar e nunca contornar.
2. **A falta do Hospital no `PLACES.md` trava a regra de morte (GW-13).** Mitigação: levar a pendência 3 ao líder antes da onda que escreve essa regra.
3. **Os mapas da fatia dependem de dois projetos sem data, um depois do outro:** o editor de mapas, que ainda não existe como programa, e o leitor de mapa do GlintFx. O líder decidiu em 23/12/2026 que os mapas esperam o editor completo, com janela, e que o repositório do editor de mapas fecha. Mitigação: escrever já a regra de exploração sobre o mapa montado à mão nos testes (`MA4`), sem contornar o GlintFx nem o editor de mapas.

## 10. Porte por etapa

Descoberta e alinhamento dos documentos: M · Regras puras sem GlintFx (dedução e circuitos): M · Resto da construção (luta, save, morte, telas e arte final): XL, preso às faltas da §7 e ao trabalho de arte · Validação (conferência do QA e sessão com a família): M.

## 11. Decisões pendentes do líder

Cada uma com a opção recomendada primeiro.

**Pendência 2. O gatilho da morte no Médio.** Fechada pelo líder em 30/12/2026 com a opção 1: "Quando o Gus chega a zero (Recomendado)" (`docs/decisoes-do-lider.md`, sexta leva; `modos-morte.md` §1). Na luta em dupla, a luta se perde quando o Gus cai, mesmo com o Cauã de pé.

1. **Escolhida:** a morte dispara quando o Gus chega a 0 de HP, como diz `modos-morte.md`, o documento dos modos de morte, canonizado depois da economia (24/08/2026), e o wipe de `economia.md` §3.3 passa a ler-se como essa derrota. Ganho: o Gus segue como o centro frágil da party, que a Análise Preditiva protege uma vez por luta (`combat.md` §2.1).
2. A morte dispara só quando a dupla inteira cai, e o Gus caído fica incapacitado como um companheiro até a luta acabar. Custo: o Gus sai da luta, e o Cauã termina sozinho.

**Pendência 3. O hospital da fatia.** O Médio acorda o Gus no Hospital, o hospital completo está fora, e o Hospital não tem entrada no `PLACES.md` nem em `mundo-topologia.md`. O lugar é do líder, porque o `PLACES.md` só muda com a aprovação dele. Para o conteúdo mínimo:

1. **Recomendada:** o despertar com o modo seguro grátis, a 13% do HP máximo (`economia.md` §3.3.1), sem crédito nem dívida na fatia, já que sem loja e com uma luta só o crédito não teria uso. Custo: a perda do Médio fica mais leve na fatia do que no jogo, e a dívida não se testa com a família.
2. O despertar com a regra inteira do Médio: cura paga com o crédito que houver, ou a escolha entre o modo seguro e a cura a crédito, com dívida plafonada (`economia.md` §3.3). Custo: crédito, renda por luta e dívida entram na fatia sem loja onde gastar.

**Pendência 4. O ponto de save.**

1. **Recomendada:** só a porta de entrada dos Dutos, com a regra das dungeons (`save-por-local.md` §1.2), e nenhum save na rua dos Distritos Inferiores. Ganho: um só lugar para onde se volta, e o teste da regra que vale em todas as dungeons. Custo: quem fecha o jogo antes de chegar aos Dutos recomeça a fatia.
2. A porta dos Dutos mais o save livre da rua (`save-por-local.md` §1.1). Custo: mais um caminho de save a provar, e a fatia passa a ter mais de um ponto de save.

**Resposta do líder (01/01/2027, 21:46):** "Sim, em qualquer rua (Recomendado)", ou seja, a opção 2. Save livre nas ruas da cidade; dentro da dungeon, só na porta.

**Pendência 6. O catálogo de ambientes de combate.** `combat.md` §17, item 15 (linha 968), traz decisão do criador para o slice daquela seção: o catálogo completo, *"todos os ~15"* terrenos, mais climas e períodos, como dados. A decisão de 07/12 não fala de ambientes.

1. **Recomendada:** a fatia leva só o ambiente da arena dos Dutos, e o catálogo inteiro vem depois. Ganho: menos sistema que possa travar a fatia. Custo: o catálogo como dado chega mais tarde.
2. Manter o catálogo inteiro como dado na fatia. Custo: construir e testar dados que a única luta da fatia não usa.

**Pendência 7. As bordas da fatia.** A fatia tem só a rota da missão, mas a rua dos Distritos Inferiores leva a outras áreas, e os Dutos têm a porta para o subsolo do Edifício Vance, visível do lado dos Dutos desde o início e soterrada até o Cauã terminar o arco dele (`mundo-topologia.md` §4; decisão do líder de 23/12/2026). No jogo final, o acesso às áreas não tem trava dura nem aviso que quebre a quarta parede (`gdd.md` §7.1, corte C-02).

1. **Recomendada:** o mapa da fatia tem só a rota da missão, sem saída para área que não existe, e a porta do subsolo não entra; o fim é a saída dos Dutos depois da luta, com um encerramento próprio da fatia. Ganho: nada a fingir. Custo: o bairro fica menor do que o desenhado em `docs/design/levels/blockout-distritos-inferiores.md`.
2. As saídas existem e ficam fechadas por obstáculo com motivo na ficção. Custo: conteúdo provisório que o jogo final apaga.

## 12. Contradições registradas (GW-13)

O alinhamento de cada documento é trabalho do `TODO.md`; esta tabela só registra o que a fatia expõe. Linhas medidas em 23/12/2026.

| Onde | O que diz | Contra |
|---|---|---|
| `PLACES.md` | não tem entrada para o Hospital | `docs/design/mecanicas/modos-morte.md:22` e `docs/design/mecanicas/economia.md` §3.3 acordam o Gus no Hospital (pendência 3) |
| `docs/design/mecanicas/combat.md:968` | o slice leva o catálogo inteiro de ambientes, por decisão do criador | a decisão de 07/12 não traz ambientes (pendência 6) |
| `PLACES.md:79` | os Distritos Inferiores englobam a Praça da Compilação, e a descida sul vai ao portão da Periferia | a decisão do líder de 23/12/2026: a Praça é do Núcleo, e a boca dos Dutos fica no Pátio de Sucata, na metade norte dos Distritos |
| `docs/design/gus-abertura.md` §13.5 (linhas 312 a 324) | descreve o enigma dos três circuitos sem a frase de guarda | a GW-38 manda repetir a frase em todo documento de enigma |
| `docs/design/gus-abertura.md:171` | "o mundo aberto responde por dificuldade" | corte C-02 |
| `docs/qa/playtest_plan_vs.md:97` | o teste não exige arte final | a decisão pede qualidade final |
| `docs/design/mecanicas/combat.md:1101` a `:1131` | o encontro de referência, com party de três | a fatia luta em dupla, e o Sentinela-Bit se mede de novo para a dupla (decisão do líder de 23/12/2026) |
| `docs/design/mecanicas/core-loop-exploracao.md:27`, `docs/design/mecanicas/puzzle-gambito.md:38` | a área-cidade do VS tem um nó de cada tipo, com a patrulha do Gambito | a missão põe a luta nos Dutos e não tem patrulha |
| `docs/design/mecanicas/stamina.md:15`, `:67` | a estamina entra no vertical slice | a decisão de 07/12 não traz estamina nem corrida |
| `docs/design/mecanicas/economia.md:4` | economia mínima ativa no VS | a fatia não tem loja, e o crédito depende da pendência 3 |
| `docs/design/gdd.md:109` | nos capítulos 1 e 2 o Gus está só | `docs/design/gus-abertura.md` §13.9: o Cauã é recrutado na abertura, e a primeira luta é em dupla |
| `docs/art/style-guide.md:221` | a sombra de sprite ainda aparece como pendente no GlintFx | o GlintFx respondeu em 22/12/2026 que a sombra no chão já existe na v0.12.0.2; só a luz com volume sobre o sprite espera, sem data (`R2D-SPRITE-SHADE`) |

---

**Última revisão:** 01/01/2027, 16:43: o aparato dos Dutos é a máquina de passagens, e não a fonte da interferência (§5.1, item 3), pela decisão do líder de 01/01/2027. Revisão anterior: 30/12/2026: a pendência 2, o gatilho da morte, fechada pela decisão do líder de 30/12/2026 (§5, §11, §12). Revisão anterior: 26/12/2026: marcados em aberto, à espera do líder, qual das duas máquinas, a fonte da interferência e a máquina de passagens (decisão do líder de 26/12/2026), é o aparato dos Dutos (§5.1, item 3), se a entrega da carta Gaiola de Faraday entra na fatia (§5.1, item 5) e o critério do save dentro dos Dutos (§6.1); e a volta à porta, da política de save por local de 08/07/2026 (§5.1, item 5). Revisão anterior: 25/12/2026: a dungeon de abertura tem interferência como todas, sem save nem mini-mapa lá dentro (§5, item 5; pendência 4), pelas decisões do líder de 25/12/2026 sobre a interferência nas dungeons; a tabela de contradições segue a espinha de oito passos de `docs/design/gus-abertura.md` §13.3, pela aceitação antecipada do líder de 25/12/2026 (§12). Revisão anterior: 23/12/2026: a arte da fatia segue as decisões de arte do líder de 23/12/2026: a ficha de 8 conferências, quem aprova imagem, a lista de arte e a ordem de produção (§5.4, §5.5), e a luz sem mapa de relevo por imagem (§7); o teclado sai das faltas do GlintFx, que o tem desde a versão 0.14.0.0 (§7); o som da fatia segue as decisões do líder de 23/12/2026: as duas músicas provisórias no lugar da música final, os ambientes da rua e dos Dutos, e os sons à espera do visual da luta e do som do GlintFx (§5.2, §5.4, §7, §8, §9); ponteiro do modo seguro em `economia.md` realinhado; a descida pela boca do Pátio de Sucata, as leituras que apontam para marcos e a porta soterrada seguem as decisões do líder de 23/12/2026 sobre o mundo (§5.1, §11, §12). Página criada pelo item `D69`, a partir da decisão do líder de 07/12/2026 sobre a primeira fatia jogável.
