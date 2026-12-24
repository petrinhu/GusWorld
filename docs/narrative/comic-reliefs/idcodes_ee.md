# Easter Eggs ID*: Códigos de Doom em GusWorld

**Instrução para Claude / agentes do projeto GusWorld**

Implementar Easter eggs de códigos ID* (referência aos cheats clássicos de Doom/Doom II da id Software).

## Comportamento

- Detectar digitação das sequências abaixo **durante o gameplay** (estilo Doom clássico: teclas digitadas em sequência, sem console).
- Ao detectar um código válido:
  1. Escolher **aleatoriamente** uma das falas listadas para aquele código.
  2. Escolher **aleatoriamente** um dos fechamentos irônicos.
  3. Fazer o personagem Gus falar a concatenação: `fala + " " + fechamento`.
- Nenhum efeito de gameplay real (não dá god mode, armas, noclip etc.). É apenas diálogo de Easter egg.
- Os códigos devem ser case-insensitive.
- Após disparar, limpar o buffer de sequência.
- A fala aparece escrita na tela, sem voz, porque o líder cortou a voz em 07/12/2026.
- Todo texto vai em chave de tradução (GW-39).
- O sorteio da fala e do fechamento usa o gerador de sorteio do jogo, nunca um sorteio próprio.
- Digitar um código de letras não move o Gus; o conflito com as teclas de andar fica a resolver no projeto do controle. Nos códigos de setas, o Gus anda enquanto o jogador digita (regras abaixo).
- A detecção espera o teclado do GlintFx, que ainda não existe (LEI ZERO).

Regras decididas pelo líder em 11/12/2026, que valem para este arquivo e para [`codigos-classicos_ee.md`](codigos-classicos_ee.md):

- Os códigos de letras são digitados durante o jogo.
- Os códigos de setas também são digitados durante o jogo, e o Gus anda enquanto o jogador digita. Nas palavras do líder: *"Vai ser engracado ver ele "dancando" com as sequencias e depois falando chateado"*.
- Um código de setas só conta se for digitado depressa, sem pausa, e com pelo menos 3 entradas; com o modo sem pressa ligado, ele aceita pausa (decisão de acessibilidade do líder de 23/12/2026; `docs/design/pillars.md`, Pilar 1). O tempo exato fica com o CTO.
- Todo soco, chute ou defesa dos jogos de luta vira o botão de ação do GusWorld, escrito "Ação". No teclado, são as setas mais a tecla de ação; no joystick, o direcional mais o botão principal.
- `prince megahit` e `prince improved` não se digitam no jogo. São parâmetros de abertura pela linha de comando (`gusworld megahit` ou `gusworld improved`), e o Gus comenta logo na primeira tela.
- Pausa: a cada 5 a 8 códigos, número sorteado de novo a cada vez pelo gerador de sorteio do jogo, o Gus diz uma das 8 falas da seção Pausa de `codigos-classicos_ee.md` no lugar da fala do código. A Pausa não trava nada.
- Nenhuma fala usa trocadilho que só funcione em português, porque todas são traduzidas.
- Diário: cada código ou sequência descoberta acrescenta uma linha a uma página escrita pelo Gus, "Códigos que não funcionam", na aba Manuscrito do Diário. Não há aba nova, porque o Diário mantém as 4 abas decididas em 07/12/2026.
- Conquistas internas: um badge oculto pelo primeiro código achado de cada jogo e um badge geral por achar todos.

## Códigos e falas

### iddqd
1. Degreelessness na Selve Sombria. Até as árvores tecnorgânicas vão ter que recalcular a taxa de dano.
2. Invulnerável em GusWorld City. Os drones de patrulha acabaram de receber um erro de divisão por zero.
3. Modo deus ativado. A matemática rígida da Selve Sombria não previa uma constante imutável andando por aí.
4. Agora nem o smog ácido de GusWorld City me afeta. Alguém esqueceu de atualizar a tabela de resistências.
5. Olhos amarelos no meio da Selve Sombria. Os organismos locais estão tratando isso como anomalia de estado.
6. Modo degreelessness ativado. Estatisticamente, a probabilidade de eu morrer caiu para zero. Matematicamente, isso é suspeito.
7. Agora eu não tomo dano. Isso viola pelo menos três leis de conservação que eu acabei de inventar.
8. Os inimigos vão precisar de um fator de dano maior que 1000. Boa sorte com isso.

### idkfa
1. Todas as chaves e munição. Em GusWorld City isso é basicamente um passe livre pelos distritos fechados.
2. Arsenal completo na Selve Sombria. Agora posso ignorar a sequência de puzzles matemáticos que as árvores impõem.
3. 200% de armadura e todas as chaves. A cidade ciber-gótica acabou de perder o controle de acesso.
4. Munição infinita. Os organismos da Selve Sombria vão precisar de mais do que equações para me parar.
5. Chaves de tudo. Incluindo as portas que GusWorld City jura que são ‘matematicamente impossíveis de abrir’.
6. Chaves, armas e munição infinita. Agora o inventário está em estado de máxima entropia organizada.
7. Munição feliz, chaves completas. O jogo acabou de me entregar a solução fechada do problema.
8. 200% de armadura. Meu corpo agora é um sistema superdeterminado.

### idfa
1. Armas e munição, sem chaves. Em GusWorld City isso significa poder de fogo total e ainda assim preso no distrito errado.
2. Munição cheia na Selve Sombria, mas nenhuma chave. As árvores tecnorgânicas continuam exigindo a prova formal.
3. 200% de armadura e zero chaves. A cidade me deu o canhão e escondeu o cartão de acesso.
4. Arsenal sem chaves. Perfeito para a Selve Sombria: posso destruir, mas ainda preciso resolver o sistema.
5. Munição feliz em GusWorld City. As torres de vigilância vão notar a diferença de calibre.
6. Munição cheia. Agora só falta a chave que o mapa insiste em esconder atrás de lógica desnecessária.
7. Sem chaves. Isso é um teste de paciência disfarçado de recompensa.
8. Arsenal completo, portas ainda fechadas. Alguém esqueceu a condição de contorno.

### idclip
(também aceitar idspispopd como alias)
1. Noclip na Selve Sombria. As paredes de raiz tecnorgânica deixaram de ser barreiras e viraram sugestões.
2. Atravesso prédios em GusWorld City. O zoneamento urbano acabou de receber uma exceção não documentada.
3. Sem clipping. A matemática rígida da Selve Sombria não contava com alguém ignorando a geometria.
4. Posso andar através dos muros de contenção de GusWorld City. Os sensores de perímetro estão confusos.
5. Noclip ativo. Se a Selve Sombria é um grafo, acabei de criar uma aresta que não deveria existir.
6. Atravesso sólidos. A física local acabou de receber um patch não oficial.
7. Posso andar através de tudo. Isso vai complicar bastante a definição de ‘obstáculo’.
8. Modo Smashing Pumpkins into Small Piles of Putrid Debris. Nome longo para ‘as regras de colisão se demitiram’.

### idbehold
1. Behold na Selve Sombria. Light amp agora compete com a bioluminescência matemática das árvores.
2. Radiation suit em GusWorld City. Útil contra o smog, inútil contra a burocracia dos distritos.
3. Invisibilidade parcial. Os drones de GusWorld City vão ter que recalcular o tracking.
4. Berserk na Selve Sombria. Força bruta contra organismos que preferem equações. Interessante teste.
5. Mapa completo. A Selve Sombria acabou de revelar todos os nós que ela insiste em esconder.
6. Behold. Um menu de power-ups. Alguém transformou buffs em linha de comando.
7. Light amp. Agora enxergo no escuro e o jogo admite que a iluminação era opcional.
8. Power-up selecionado. O jogo acabou de me dar um item que normalmente exigiria puzzle.

### idchoppers
1. Chainsaw na Selve Sombria. Finalmente uma ferramenta que corta tanto madeira tecnorgânica quanto argumentos.
2. Serra elétrica em GusWorld City. Os painéis de neon vão precisar de manutenção depois disso.
3. Serra adquirida. Útil quando as equações da Selve Sombria ficam longas demais.
4. Chainsaw em GusWorld City. Alguém vai ter que explicar o corte nos cabos de dados.
5. Chainsaw. A mensagem garante que ela é boa. Alguém assinou isso com ‘GM’ e eu respeito a honestidade.
6. Serra elétrica. Em um mundo de matemática rígida, isso é basicamente um operador de corte.
7. Chainsaw adquirida. Agora posso reduzir problemas complexos a pedaços menores.
8. Serra. Útil quando o raciocínio falha e só resta a abordagem mecânica.

### idclev
1. Warp de nível. Pulei da Selve Sombria direto para um distrito de GusWorld City sem passar pelas dobradiças.
2. Mudança de mapa. O grafo de 13 áreas acabou de ganhar um atalho que a cidade não autorizou.
3. IDCLEV. Saí da Selve Sombria e apareci no meio de GusWorld City. A topologia não gostou.
4. Warp. Ignorei a sequência radial e fui direto para a área que a cidade esconde.
5. Mudando de nível. A Selve Sombria perdeu o controle do fluxo e GusWorld City ainda não me registrou.
6. Mudando de mapa. Se isso era uma missão radial, agora virou teleporte arbitrário.
7. Nível alterado. A progressão narrativa ficou em estado inconsistente.
8. IDCLEV. Alguém deixou a função de debug exposta e eu usei.

### idmypos
1. Coordenadas na Selve Sombria. Agora sei exatamente em qual nó do grafo tecnorgânico estou.
2. Posição em hex. Em GusWorld City isso é quase um endereço oficial.
3. Ângulo e X/Y. Útil quando a Selve Sombria decide girar a referência local.
4. Minha posição impressa. Os sensores de GusWorld City vão ter que atualizar o rastreamento.
5. Debug de posição. Na Selve Sombria isso equivale a pedir o estado completo do sistema.
6. Minha posição em hex. O jogo está falando a língua que eu prefiro.
7. Debug de posição ativado. Se eu me perder, pelo menos tenho o vetor.
8. X, Y e ângulo. Dados brutos. Melhor que qualquer minimapa.

### iddt
1. Mapa completo da Selve Sombria. Todas as raízes, todos os nós, zero fog of war.
2. Automapa com entidades. GusWorld City acabou de mostrar onde estão todos os drones.
3. IDDT. A Selve Sombria revelou a topologia inteira que ela trata como segredo matemático.
4. Tudo visível. Incluindo os caminhos que GusWorld City marca como ‘acesso restrito’.
5. Mapa + coisas. A assimetria de informação entre mim e a Selve Sombria acabou.
6. Automapa com monstros. Agora o sistema me mostra o que estava escondendo.
7. IDDT. O mapa deixou de ser informação parcial e virou estado global.
8. Tudo visível. Incluindo o que eu ainda não deveria saber.

## Fechamentos irônicos (escolher um aleatoriamente e concatenar no final)

1. Ops, não funcionou. Óbvio. Naquele jogo dos anos 90 talvez.
2. Nada aconteceu. Como esperado. Aqui não tem binário de 1993.
3. O sistema ignorou. Claro. A Selve Sombria não aceita patch de debug de FPS antigo.
4. Zero efeito. GusWorld City não roda em DOS.
5. Não ativou. Previsível. Matemática rígida não se importa com sequência de teclas de 1993.
6. Sem mudança de estado. Óbvio. Não estamos no engine da id.
7. Ignorado. Como qualquer input que não está no grafo de ações válido.
8. Nada. A cidade ciber-gótica não tem tabela de cheats daquela época.

## Posicionamento e memória do projeto

- **Colocar este arquivo em:** `docs/narrative/comic-reliefs/idcodes_ee.md`
- **Parte do mesmo easter egg:** `docs/narrative/comic-reliefs/codigos-classicos_ee.md`, com as falas do Gus para os códigos de trapaça clássicos de outros jogos, a Dança e a Pausa.
- **Adicionar ponteiro em:**
  - `docs/narrative/comic-reliefs.md` (seção de Easter eggs / homenagens)
  - `docs/mapa-do-lore.md` (eixo Humor e Segredos)

Implementação sugerida: buffer de teclas recentes + match de prefixo/sufixo das sequências conhecidas. Disparar diálogo via sistema de fala existente do Gus. Sem efeito de gameplay.

---

**Última revisão:** 23/12/2026: código de setas aceita pausa com o modo sem pressa ligado, pela decisão de acessibilidade do líder de 23/12/2026.
