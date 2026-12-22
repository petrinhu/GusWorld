# Primeira fatia jogável: a missão de abertura

**Status:** escopo decidido pelo líder em 07/12/2026, com oito pendências dele na §11. Página escrita pelo item `D69`.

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

A fatia começa na rua dos Distritos Inferiores, logo depois de o Gus sair de casa (fim do passo 1), e termina quando a dupla vence o primeiro combate e sai dos Dutos (fim do passo 8). Se a casa entra, é a pendência 1.

### 5.1 Dentro, por decisão do líder

1. **A descida dos Distritos Inferiores até os Dutos.** O Gus desce da rua aos Dutos Infernais sem salto de cena e sem trava dura (passos 1 e 6). No caminho dos Dutos ficam o Pilar Era 1 e os destroços da Subestação 7; diante dos destroços, o Cauã reage mal ao lugar, e nada se explica (`gus-abertura.md` §13.6). Depois do recrutamento, o Cauã segue o Gus em fila, pelo rastro dos passos dele, sem desviar de obstáculo por conta própria, e fala frases curtas em pontos marcados do mapa (decisão de 07/12, linha 35). Desenho: `gus-abertura.md` §13.1, §13.2 e §13.6; `mundo-topologia.md` §4, onde esta é a primeira aresta do grafo; `PLACES.md`. Itens: `D72`, `D74`.

2. **Investigação pelo scan.** Os aparatos dos vizinhos começam a agir como possuídos. O Gus lê cada um com o scan dos óculos, cada leitura dá um dado (a hora, a direção do sinal, o tipo de corrupção), e o jogador cruza os dados até achar o foco. A trilha leva ao fragmento que a Doralice desenterrou e espalhou vendendo sucata; conter o fragmento não para o defeito, porque a fonte ainda transmite de baixo (passos 2 a 5). As leituras ficam registradas para o jogador consultar, e a forma dessa tela espera a GW-27. Desenho: `gus-abertura.md` §13.3 e §13.4; `core-loop-exploracao.md`; `pillars.md`. Itens: `D74`, `D72`.

3. **O enigma de energia em três circuitos com o Cauã.** Nos Dutos, um aparato da Era 1 ainda ligado é a fonte, com um ruído sutil e sem nome dentro dele. O Cauã aparece hostil, achando que o Gus causou o defeito, e os dois desligam o aparato juntos: o jogador lê o circuito com o scan e decide a ordem dos nós, e o Cauã conduz a corrente nessa ordem. São três sub-circuitos em sequência, cada um com uma regra nova: ordem, evitar o nó corrompido e redirecionar (passos 6 e 7). Desenho: `gus-abertura.md` §13.5, §13.5b e §13.6; `mundo-topologia.md` §4 (Dutos, aparato da abertura). O desenho de cada sub-circuito segue aberto em `gus-abertura.md` §13.7.

4. **O primeiro combate em dupla.** Na saída dos Dutos, um autômato corrompido pelo mesmo sinal bloqueia um corredor estreito, e o Gus e o Cauã lutam juntos (passo 8). Valem as decisões de 07/12 sobre a luta: cada um faz até três ações na sua vez, e a espera até a próxima vez é a soma do custo delas; o inimigo escolhe o alvo por sorteio com pesos, feito quando a intenção aparece e gravado, e o que a tela mostra é o que acontece; de graça, o jogador vê o tipo da próxima ação, o alvo e o dano aproximado, e o detalhe sai da leitura paga dos óculos; o golpe recebido toca só efeito sonoro, nunca voz; o Gus leva cinco comuns e um espaço de especial. Desenho: `combat.md`, `battle-screen.md` e `deck-mao-sistema.md`; `docs/decisoes-do-lider.md`, linhas 26 a 28, 34 e 41. Itens: `D79`, `D80`, `D73`, `D77`. O inimigo e os números dele são a pendência 5.

5. **Um ponto de save.** Leitura recomendada, a confirmar na pendência 4: o único ponto de save é a porta de entrada dos Dutos, a dungeon de abertura, a única de intensidade fraca. Lá dentro não há autosave, o save manual vale em qualquer ponto, e carregar devolve o Gus à entrada. Fechar o jogo no meio da luta não guarda nada dela, e ao reabrir o jogador volta ao último save feito antes da luta. Desenho: `save-por-local.md` §1.2 e §1.3. Itens: `D70`, `D72`, `D11`.

6. **Morte só no modo Médio.** O jogo novo nasce em Médio, a dificuldade padrão, que é a única da fatia; por isso a fatia não tem a tela de escolha de dificuldade. Quando a morte dispara, o Gus acorda no Hospital com a perda do Médio; o gatilho é a pendência 2, e o que esse hospital mínimo tem e onde ele fica é a pendência 3. Fechar o jogo não é morrer. Desenho: `modos-morte.md` §1 e §2.1; `economia.md` §3.3; `pillars.md`, seção "Game over"; `save-por-local.md` §1.3. Itens: `D70`, `D75`.

### 5.2 Fora, por decisão do líder

- A floresta (Selve Sombria), e com ela a mistura de cidade e floresta.
- O hospital completo: fica só o despertar mínimo da pendência 3.
- A loja.
- As outras dificuldades: Fácil, Difícil e Hardcore.
- A música final: o que soa no lugar dela é a pendência 8.

### 5.3 Fora por não estarem na missão nem na decisão

Nada nesta lista foi cortado por esta página: são partes que a missão de abertura não tem (`gus-abertura.md` §13.3) e que a decisão não pôs dentro. Entrar com qualquer uma é decisão do líder.

- A abertura antes da missão: o quarto do Gus, a botica do Brunus, o recado e a partida (`gus-abertura.md` §1 a §6). Ver a pendência 1.
- O puzzle de patrulha do Gambito e qualquer patrulha com cone de visão.
- Encontros aleatórios e qualquer luta além da primeira.
- Os outros companheiros: na fatia, só o Cauã entra na party.
- A tela de montar o baralho, as estações de fabricação e as árvores de habilidade.
- A estamina e a corrida (`stamina.md`).
- O Diário e o registro de pistas além do que a missão escreve neles.
- As outras áreas do grafo e a porta dos Dutos para o subsolo do Edifício Vance (`D27`). Ver a pendência 7.
- O inglês como critério de aceite. O texto que chega ao jogador sai do catálogo por chave desde a primeira linha (GW-39); o conteúdo completo nos dois idiomas é condição de lançamento (corte C-09), não da fatia.

### 5.4 O que vale em toda a fatia

- **Enigma e investigação (GW-38):** *"qualquer solução em que o jogo aponte a resposta contradiz esta decisão"*. O scan mostra só que o objeto é interativo, o estado dele e a silhueta, nunca a regra, a fórmula nem o método (decisão de 07/12, linha 30). O realce de interativo é igual para todo elemento de um enigma, nunca filtrado pelo acerto (decisão técnica do CTO de 07/12, a ratificar). Nem o Cauã, nem a Doralice, nem os vizinhos anunciam o padrão numa fala; nenhuma passagem cede à insistência nem à tentativa exaustiva confortável; o jogo confere só a resposta certa.
- **Câmera e locomoção (GW-26):** câmera fixa, e nada na fatia ensina a girá-la; o Gus anda em oito direções e é desenhado nas cardeais.
- **Texto e voz:** nenhum tutorial em parede de texto e nenhuma abertura cinematográfica com mais de noventa segundos (corte C-16); nenhuma voz (corte C-04).
- **Desempenho:** nenhum número de quadros, entidades ou partículas fixado antes de medir, com instrumento de medida desde a primeira cena, e o número medido alimenta a revisão do guia de arte (decisão técnica do CTO de 07/12, a ratificar).
- **Arte:** qualidade final nas duas áreas e em todo o elenco da missão, com uma paleta por área (decisão de 07/12, linha 29) e a sombra de sprite vinda do motor, em tempo de execução, nunca desenhada (`docs/art/style-guide.md` §13). Gerar e corrigir asset visual é trabalho do líder (`ART-2`).

## 6. Critérios de aceite

Os três passam juntos, ou a fatia não está aceita.

### 6.1 Jogável de ponta a ponta sem travar

- Dado um jogo novo em Médio, quando o jogador vai do começo da fatia até a dupla vencer o primeiro combate e sair dos Dutos, então o jogo não fecha sozinho, não congela e não deixa o Gus num ponto de onde não se avança.
- Dado que o Gus morreu no Médio, quando ele acorda, então o jogador consegue voltar aos Dutos e terminar a missão.
- Dado que o jogador fechou o jogo no meio da luta, quando reabre, então volta ao último save feito antes dela, e o save não traz nada da luta.
- Dado que o jogador salvou dentro dos Dutos, quando carrega esse save, então volta à entrada dos Dutos.

Quem confere: o `qa-engineer`, que não implementou a fatia, em ambiente isolado (GW-35), em cada plataforma em que um testador vai jogar, cada uma conferida por si (GW-09). Depois, a própria sessão com a família.

### 6.2 Repetição determinística provada

- Dados a semente e a lista de comandos de uma partida que atravessa a fatia inteira, inclusive um caminho com morte no Médio, quando a partida é reexecutada sem janela, então o estado final sai igual, byte a byte, nas cinco plataformas do CI (GW-09, GW-17). É o teste permanente do `D13`. Comparar estados pelos bytes da serialização do save é decisão técnica do CTO de 07/12, a ratificar.
- Dado um save, quando o jogador carrega e repete as mesmas escolhas, então o resultado se repete. A única exceção do jogo, o caos do Patch-Zero, não está na fatia.

### 6.3 Três testadores sem ajuda

- Dado cada um dos três testadores, jogando sozinho, quando joga a fatia do começo ao fim, então termina sem nenhuma ajuda. Intervenção verbal do facilitador conta como ajuda (`docs/qa/playtest_plan_vs.md` §5). Pela letra da decisão, o aceite pede os três.

## 7. A fronteira com o GlintFx (LEI ZERO)

A janela, o laço principal, a entrada, o som e o desenho são do GlintFx, e a fatia escreve só a lógica do jogo, sem contorno, sem dublê e sem modo que simule o framework (LEI ZERO, GW-05). Pelas mensagens do GlintFx no bus, faltam:

| A fatia precisa de | Situação no GlintFx | Anotação |
|---|---|---|
| Teclado | fora da biblioteca em 10/12/2026; é o próximo passo da ordem dele, que avisa pelo bus quando entrar no `main` com uma marca | pedido ao GlintFx: falta que ele já conhece |
| Mapa, passo e colisão | fora da biblioteca em 10/12/2026, depois do teclado na ordem dele; o formato e o leitor de mapa são dele | pedido ao GlintFx: falta que ele já conhece |
| Texto na tela | fora da biblioteca em 10/12/2026, sem ordem | pedido ao GlintFx: falta que ele já conhece |
| Som, para os efeitos e o ambiente | fora da biblioteca em 10/12/2026, sem ordem | pedido ao GlintFx: falta que ele já conhece |
| Tradução de marcação de tela, para a tela de luta, o registro de pistas e o menu de save | ainda não existe, e até lá nenhuma interface se escreve (GW-27) | pedido ao GlintFx: vai com o uso real quando a fatia esbarrar |
| Gerador de sorteio, para a mira, a variância e o replay | ainda não existe e vem numa onda futura dele (`docs/decisoes-do-lider.md`, linha 44) | pedido ao GlintFx: respondido |
| Selo do envelope do save | sem data (`E1`) | pedido ao GlintFx: respondido |
| Sombra de sprite em tempo de execução, para a arte final | pedida em 01/09/2026, aceita lá como `R2D-SPRITE-SHADE`, sem data (`P6`) | pedido ao GlintFx: aceito |

Cada pedido com o uso real da fatia vai pelo bus quando o código esbarrar na falta, nunca por antecipação (GW-07), e sem classificar prioridade.

**O que se escreve antes do GlintFx:** as regras puras, em TDD estrito, sem cabeçalho do framework (GW-05, GW-06). A dedução da investigação e o enigma dos três circuitos não precisam de sorteio, de cifra nem de tela. A parte da luta que sorteia espera o gerador (GW-17), o save em disco espera o selo (GW-25), e a fatia jogável espera a tela. A ordem de execução vive no `TODO.md`.

## 8. Trade-offs aceitos

- **Qualidade final numa fatia pequena:** a arte final das duas áreas e de todo o elenco da missão chega antes de qualquer outra área. Ganho: a família testa o jogo como ele vai ser. Custo: a fatia depende do trabalho de arte do líder e da sombra de sprite do GlintFx.
- **Uma luta só:** mede o primeiro contato com o combate, não o ritmo de luta de uma área, e o balanceamento do jogo não sai desta fatia.
- **Uma dificuldade e um ponto de save:** a fatia prova a regra de save da dungeon de abertura e a morte do Médio, e nada dos outros modos.
- **Sem música final:** o teste não mede a trilha.

## 9. Riscos

1. **A fatia depende de três faltas do GlintFx sem data:** a tela, o sorteio e a cifra. Mitigação: escrever já as regras puras da fatia, mandar cada pedido com o uso real quando o código esbarrar e nunca contornar.
2. **Os testadores só jogam uma vez sem conhecer o jogo.** Mitigação: decidir a pendência 1 antes de fechar o plano de playtest.
3. **A contradição sobre o gatilho da morte no Médio e a falta do Hospital no `PLACES.md` travam a regra de morte (GW-13).** Mitigação: levar as pendências 2 e 3 ao líder antes da onda que escreve essa regra.

## 10. Porte por etapa

Descoberta e alinhamento dos documentos: M · Regras puras sem GlintFx (dedução e circuitos): M · Resto da construção (luta, save, morte, telas e arte final): XL, preso às faltas da §7 e ao trabalho de arte · Validação (conferência do QA e sessão com a família): M.

## 11. Decisões pendentes do líder

Cada uma com a opção recomendada primeiro.

**Pendência 1. Onde a fatia começa, e a meta dos cinco minutos.** A decisão põe o começo na descida (linha 32 do índice), e a meta dos cinco minutos, decidida no mesmo dia, conta até a primeira dedução que funciona ainda em casa, com o scan nos objetos do quarto e o teste da carta (linha 48). Com a casa fora, o primeiro teste com a família não mede essa meta, e um teste seguinte já não terá jogadores novatos.

1. **Recomendada:** acrescentar só o beat 1 da abertura (`gus-abertura.md` §2), o quarto do Gus com o scan nos objetos e o teste da carta, ligado à descida por uma passagem curta. Ganho: o primeiro teste mede a meta principal do jogo com jogadores novatos de verdade. Custo: mais um lugar em qualidade final (o apartamento, que `gus-abertura.md` §13.2 dá como já em produção) e o teste da carta.
2. Manter a fatia como está e medir a meta dos cinco minutos numa fatia seguinte. Custo: a meta passa a ser medida com testadores que já conhecem o jogo, ou com testadores novos.
3. Medir nesta fatia, no lugar da meta de 07/12, o tempo até a primeira dedução que funciona nos Distritos Inferiores. Custo: muda a meta que o líder fixou.

**Pendência 2. O gatilho da morte no Médio.** `modos-morte.md` §1 (linha 22) e `pillars.md` (linha 140) disparam a morte quando o Gus chega a 0 de HP; `economia.md` §3.3.1 (linha 128) diz do modo seguro: *"Só ofertado em wipe REAL (party toda incapacitada)"*. Na luta em dupla, as leituras se separam quando o Gus cai e o Cauã fica de pé, e pela GW-13 a regra de morte da fatia não avança antes da decisão.

1. **Recomendada:** a morte dispara quando o Gus chega a 0 de HP, como diz `modos-morte.md`, o documento dos modos de morte, canonizado depois da economia (24/08/2026), e o wipe de `economia.md` §3.3 passa a ler-se como essa derrota. Ganho: o Gus segue como o centro frágil da party, que a Análise Preditiva protege uma vez por luta (`combat.md` §2.1).
2. A morte dispara só quando a dupla inteira cai, e o Gus caído fica incapacitado como um companheiro até a luta acabar. Custo: o Gus sai da luta, e o Cauã termina sozinho.

**Pendência 3. O hospital da fatia.** O Médio acorda o Gus no Hospital, o hospital completo está fora, e o Hospital não tem entrada no `PLACES.md` nem em `mundo-topologia.md`. O lugar é do líder, porque o `PLACES.md` só muda com a aprovação dele. Para o conteúdo mínimo:

1. **Recomendada:** o despertar com o modo seguro grátis, a 13% do HP máximo (`economia.md` §3.3.1), sem crédito nem dívida na fatia, já que sem loja e com uma luta só o crédito não teria uso. Custo: a perda do Médio fica mais leve na fatia do que no jogo, e a dívida não se testa com a família.
2. O despertar com a regra inteira do Médio: cura paga com o crédito que houver, ou a escolha entre o modo seguro e a cura a crédito, com dívida plafonada (`economia.md` §3.3). Custo: crédito, renda por luta e dívida entram na fatia sem loja onde gastar.

**Pendência 4. O ponto de save.**

1. **Recomendada:** só a porta de entrada dos Dutos, com a regra de intensidade fraca (`save-por-local.md` §1.2), e nenhum save na rua dos Distritos Inferiores. Ganho: um só lugar para onde se volta, e o teste da regra que só a dungeon de abertura tem. Custo: quem fecha o jogo antes de chegar aos Dutos recomeça a fatia.
2. A porta dos Dutos mais o save livre da rua (`save-por-local.md` §1.1). Custo: mais um caminho de save a provar, e a fatia passa a ter mais de um ponto de save.

**Pendência 5. O inimigo do primeiro combate.** O passo 8 fala num autômato corrompido, *"reusando o inimigo-autômato"*, sem statline. O único inimigo com HP e ataque medidos é o Sentinela-Bit (`combat.md`, linha 977), medido numa party de três, e a fatia luta em dupla. Pelo procedimento do CPO de 07/12 (linha 87 do índice), o `lead-game-designer` propõe os números como marcadores de playtest, o `data-scientist` mede por simulação e o líder ratifica cada statline.

1. **Recomendada:** o autômato corrompido é o Sentinela-Bit com a ficção da missão, partindo dos números medidos e remedido para a dupla. Ganho: um inimigo só, com número já medido, e o Cauã (Elétrico) como dano natural contra ele (Cinético). Custo: reconciliar o nome e a ficção do Sentinela-Bit com os do autômato.
2. Um inimigo novo, com statline própria proposta, medida e ratificada. Custo: mais um ciclo de medição antes da fatia.

**Pendência 6. O catálogo de ambientes de combate.** `combat.md` §17, item 15 (linha 841), traz decisão do criador para o slice daquela seção: o catálogo completo, *"todos os ~15"* terrenos, mais climas e períodos, como dados. A decisão de 07/12 não fala de ambientes.

1. **Recomendada:** a fatia leva só o ambiente da arena dos Dutos, e o catálogo inteiro vem depois. Ganho: menos sistema que possa travar a fatia. Custo: o catálogo como dado chega mais tarde.
2. Manter o catálogo inteiro como dado na fatia. Custo: construir e testar dados que a única luta da fatia não usa.

**Pendência 7. As bordas da fatia.** A fatia tem só a rota da missão, mas a rua dos Distritos Inferiores leva a outras áreas, e os Dutos têm a porta para o subsolo do Edifício Vance, visível e destrancável do lado dos Dutos desde o início (`mundo-topologia.md` §4). O jogo final não tem trava dura nem aviso que quebre a quarta parede (`gdd.md` §7.1, corte C-02).

1. **Recomendada:** o mapa da fatia tem só a rota da missão, sem saída para área que não existe, e a porta do subsolo não entra; o fim é a saída dos Dutos depois da luta, com um encerramento próprio da fatia. Ganho: nada a fingir. Custo: o bairro fica menor do que o desenhado em `docs/design/levels/blockout-distritos-inferiores.md`.
2. As saídas existem e ficam fechadas por obstáculo com motivo na ficção. Custo: conteúdo provisório que o jogo final apaga.

**Pendência 8. O que soa no lugar da música final.**

1. **Recomendada:** nenhuma música, só o ambiente sonoro das duas áreas e os efeitos. Ganho: nada provisório a jogar fora e nenhuma licença de terceiro a tratar. Custo: o teste não mede a trilha.
2. Uma trilha provisória do próprio projeto, marcada como provisória. Custo: produção que o jogo final substitui.

## 12. Contradições registradas (GW-13)

O alinhamento de cada documento é trabalho do `TODO.md`; esta tabela só registra o que a fatia expõe. Linhas medidas em 22/12/2026.

| Onde | O que diz | Contra |
|---|---|---|
| `docs/design/mecanicas/modos-morte.md:22` (§1), `docs/design/pillars.md:140` | a morte do Médio dispara com o Gus a 0 de HP | `docs/design/mecanicas/economia.md:128`: o modo seguro só em wipe real, com a party toda incapacitada (pendência 2) |
| `PLACES.md` | não tem entrada para o Hospital | `docs/design/mecanicas/modos-morte.md:22` e `docs/design/mecanicas/economia.md` §3.3 acordam o Gus no Hospital (pendência 3) |
| `docs/design/mecanicas/combat.md:841` | o slice leva o catálogo inteiro de ambientes, por decisão do criador | a decisão de 07/12 não traz ambientes (pendência 6) |
| `PLACES.md:79` | a descida sul dos Distritos Inferiores vai ao portão da Periferia | `docs/design/gus-abertura.md:286`: a descida sul vai aos Dutos Infernais; a conferir se é a mesma descida |
| `docs/design/gus-abertura.md` §13.5 (linhas 312 a 324) | descreve o enigma dos três circuitos sem a frase de guarda | a GW-38 manda repetir a frase em todo documento de enigma |
| `docs/design/gus-abertura.md:290` | o título fala em sete passos | a tabela logo abaixo tem oito |
| `docs/design/gus-abertura.md:52`, `docs/design/mecanicas/onboarding-vs.md:25` | ensinam controle de câmera, e o segundo manda orbitá-la | GW-26 e a decisão de 07/12 (linha 48 do índice) |
| `docs/design/gus-abertura.md:171` | "o mundo aberto responde por dificuldade" | corte C-02 |
| `docs/qa/playtest_plan_vs.md:97` | o teste não exige arte final | a decisão pede qualidade final |
| `docs/qa/playtest_plan_vs.md:11`, `:31`, `:34`, `:57` | a métrica para no Sentinela-Bit e na primeira patrulha | a fatia não tem patrulha, e a meta dos cinco minutos de 07/12 conta até a primeira dedução em casa (`D71`; pendência 1) |
| `docs/design/mecanicas/onboarding-vs.md:46`, `:122`; `docs/design/mecanicas/combat.md:962` a `:978` | luta-tutorial só com o Sentinela-Bit, o Daemon-Guard logo depois, e o encontro de referência com party de três | a fatia tem uma luta só, em dupla, contra o autômato corrompido (pendência 5) |
| `docs/design/mecanicas/onboarding-vs.md:46`, `docs/design/mecanicas/knowledge-progression.md:131` | o Sentinela-Bit tem HP 55 | `docs/design/mecanicas/combat.md:977`: HP 33, medido |
| `docs/design/mecanicas/core-loop-exploracao.md:27`, `docs/design/mecanicas/puzzle-gambito.md:38` | a área-cidade do VS tem um nó de cada tipo, com a patrulha do Gambito | a missão põe a luta nos Dutos e não tem patrulha |
| `docs/design/mecanicas/stamina.md:15`, `:67` | a estamina entra no vertical slice | a decisão de 07/12 não traz estamina nem corrida |
| `docs/design/mecanicas/economia.md:4` | economia mínima ativa no VS | a fatia não tem loja, e o crédito depende da pendência 3 |
| `docs/design/gdd.md:109` | nos capítulos 1 e 2 o Gus está só | `docs/design/gus-abertura.md` §13.9: o Cauã é recrutado na abertura, e a primeira luta é em dupla |
| `docs/design/pillars.md:275` | a revisão depois do VS pede cinco playtests externos | a decisão pede três testadores da família |
| `docs/art/style-guide.md:221` | a sombra de sprite ainda aparece como pendente no GlintFx | o GlintFx respondeu em 22/12/2026 que a sombra no chão já existe na v0.12.0.2; só a luz com volume sobre o sprite espera, sem data (`R2D-SPRITE-SHADE`) |

---

**Última revisão:** 22/12/2026. Página criada pelo item `D69`, a partir da decisão do líder de 07/12/2026 sobre a primeira fatia jogável.
