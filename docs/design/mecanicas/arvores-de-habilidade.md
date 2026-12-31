# Árvores de habilidade curtas (proposta, a ratificar pelo líder)

> **Estado: proposta do `lead-game-designer`, a ratificar pelo líder (item `D81`).** Nada aqui é canon nem entra em teste como canon antes da ratificação. Base: a decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 39): o Gus e cada um dos seis companheiros têm uma árvore curta de 8 pontos em dois ramos, pagos com o que se ganha em lutas e marcos; cada ponto mexe só em número que já existe (pontos de ação, tamanho da mão, custo de examinar, duração do efeito da família); o modo automático escolhe pelo perfil e é o padrão. Por cima dela valem a decisão do líder de 23/12/2026 (12:54, item 8: "árvore com escolha de verdade", com bifurcações e nós que mudam o que o personagem faz) e as de 30/12/2026 (07:58: troca de lado paga; 09:40: uma divisão em cada ramo, os sete nós que mudam o jeito de jogar, o preço por divisão e o lado do modo automático; 11:00: a divisão no último ponto de cada ramo, os sete nós do outro ramo, os lados do modo automático e a carta a mais na mão do Gus; 11:50: a carta vem com o oitavo ponto, os lados do Gus no automático e o limite de uma vez por turno dos nós de examinar).
>
> **Decisões do líder (22/12/2026):** as decisões 1 a 10 do §11 foram decididas pelo líder em 22/12/2026, com a opção recomendada (a) em todas, incluindo os quatro nós de partida fora da sequência (4 da mão, 4 da Ferrugem, 4 da Fratura, 6 da elite). As decisões 1 e 9 se leem com as de 23/12/2026 e 30/12/2026: a árvore se divide uma vez em cada ramo, e o jogador pode trocar de lado pagando (§1). Todo valor segue marcado com //PLAYTEST e nada vira número fixo. As pendências de outros documentos, que a ratificação própria do líder ainda cobre (GW-13), estão marcadas como "Pendente" no §11.
>
> **Números:** todo número novo leva ao lado o marcador de playtest e vai à simulação (`D14`). Número sem o marcador já existe e mantém o estado que tem na fonte citada. As somas de facetas da seção 6 são dado dos perfis, não número de jogo, e não vão ao executável.

**Pillars servidos:** Pillar 3 (sete árvores paralelas, cada uma alinhada ao dono, `docs/design/pillars.md`, linha 100), Pillar 1 (a leitura fica mais barata e a força bruta não cresce) e Pillar 4 (nenhum nó mexe em HP; o Gus cresce como leitor).

**Cross-ref:** `combat.md` §2, §4, §5, §9, §12 e §17; `cartas-comuns-statlines.md`; `deck-mao-sistema.md` §3, §4 e §8c; `knowledge-progression.md`; `economia.md` §2; perfis em `docs/narrative/characters/bfp/`.

---

## 1. A leitura da decisão

- **8 nós por personagem, em dois ramos, de 5 //PLAYTEST e de 3 //PLAYTEST nós.** A soma é o 8 do líder, e as duas partes ficam na sequência de Fibonacci.
- Dentro de cada ramo os nós se compram em ordem; cada ponto compra o próximo nó de um dos dois ramos.
- Os 8 pontos são alcançáveis na campanha (seção 7). A escolha, manual ou automática, tem duas partes: a **ordem**, que é qual ramo cresce antes, e o **lado**, nos pontos em que o caminho se divide (decisão do líder de 23/12/2026). **Uma divisão em cada ramo, no último ponto dele**, duas por personagem (decisões do líder de 30/12/2026): um lado deixa o personagem mais forte no que ele já faz, e o outro muda o jeito de jogar. Ninguém abre os dois lados da mesma divisão, e gastar os 8 pontos fecha a árvore (`conquistas.md`, nº 77). **Troca de lado:** o jogador pode trocar de lado, pagando 13 créditos //PLAYTEST por divisão trocada, na Recompilação (`economia.md` §7.1) e fora da luta (decisões do líder de 30/12/2026).
- **Dois tipos de nó.** Há nós que mudam o que o personagem faz (decisão do líder de 23/12/2026), um em cada divisão, dois por personagem, na tabela abaixo. Os do catálogo de hoje (seção 4) são do outro tipo, e deles fala o resto deste item: cada nó move um número que já existe um degrau na sequência de Fibonacci, no sentido que favorece o personagem. A sequência usada começa no zero: 0, 1, 2, 3, 5, 8, 13, 21, 34 (o 1 repetido conta uma vez; a sequência em si não é número de jogo). O degrau leva o número ao vizinho real dele na sequência: partindo de um termo, ao termo seguinte ou ao anterior; partindo de um número que já existe fora da sequência, como o 4 e o 6 da seção 4, ao primeiro termo naquele sentido, e a base fica como está. Nenhum nó toca HP, Atk, Def, SPD, mana, a velocidade das cartas (canon pétreo, `cartas-comuns-statlines.md`, linhas 7 a 15), o custo de espera das cartas ou o espaço único de especial do Gus (`docs/decisoes-do-lider.md`, linha 41).
- **O modo automático é o padrão** (seção 6); o manual se liga por personagem.

**Onde cada árvore se divide, e em quê (decisões do líder de 30/12/2026).** A divisão é o último ponto de cada ramo. O lado da força é o nó que já fecha o ramo no catálogo (seção 5); o outro lado muda o jeito de jogar.

| Personagem | Ramo | Lado da força | Lado que muda o jeito de jogar | No automático |
|---|---|---|---|---|
| Gus | 1, leitura dos tipos | `limiar_elite` | examinar um inimigo vale para todos do mesmo tipo | muda o jogo |
| Gus | 2, campo e ritmo | `limiar_minichefe` | depois de examinar o campo, a próxima carta da família favorecida custa 1 de mana a menos | força |
| Cauã | 1, leitura | `limiar_comum` | o golpe básico também examina | muda o jogo |
| Cauã | 2, rajada | Tavusa-Trava | o choque pula para um segundo inimigo | muda o jogo |
| Jaci | 1, remédio | `ap` | a cura também tira veneno | força |
| Jaci | 2, leitura | `limiar_minichefe` | examinar um inimigo envenenado estica o veneno em 1 turno | força |
| Linda | 1, compasso | `ap` | calar o inimigo também o atrasa | muda o jogo |
| Linda | 2, leitura | `limiar_minichefe` | examinar quem está sob interferência a passa para outro do mesmo tipo | muda o jogo |
| Bento | 1, leitura | `limiar_comum` | examinar dá a ele um escudo de metade da defesa: 6, com a Def 13, arredondado para baixo | força |
| Bento | 2, muralha | `mao` | quem ele provoca e bate nele perde defesa | força |
| Iara | 1, brecha | `ap` | explorar um inimigo exposto gasta só parte da exposição | muda o jogo |
| Iara | 2, leitura | `limiar_minichefe` | examinar deixa o alvo exposto em 13% por 1 turno | muda o jogo |
| Dante | 1, fortificação | `ap` | a explosão da torre não machuca o grupo | força |
| Dante | 2, leitura | `limiar_minichefe` | a torre passa a mirar quem ele examina | força |

Todo número destes nós está a testar, e os que a tabela não traz saem da folha de números. Os nós que fazem o exame render valem uma vez por turno, por personagem (decisão do líder de 30/12/2026).

**Troca de lado:** quem quer o outro lado de uma divisão paga **13 créditos por divisão trocada**, na Recompilação e fora da luta (decisões do líder de 30/12/2026, "Por divisão (Recomendado)"; o preço fica a testar, "Opcao um, testar depois o preço").
**A mão do Gus:** o último ponto da árvore, o oitavo, dá também uma carta a mais na mão (decisão do líder de 30/12/2026). Ele fecha um dos dois ramos, então traz junto o lado escolhido daquela divisão: a carta a mais vem com o ponto, em qualquer ramo e em qualquer lado, e não ocupa um dos oito nós (decisão do líder de 30/12/2026).

**A mão do Bento:** o `mao` é o lado da força do ramo dele. Quem escolhe o outro lado deixa o Bento com a mão de 4.

## 2. As regras já fixadas que prendem os números

| Alavanca | O que já existe | Fonte | O que sobra para a árvore |
|---|---|---|---|
| Pontos de ação | 3 AP por turno e até três ações por vez; as ações de 2 AP (Gambito-Reordenar e `SwapBattery`) ocupam duas das três | `combat.md`, linhas 35, 251 e 255; `docs/decisoes-do-lider.md`, linha 28 | um nó, desde que o teto de três ações vire número próprio, separado do AP (decisão 2) |
| Tamanho da mão | base 5, Bento 4, teto no toolkit menos 1, seis comuns por família | `deck-mao-sistema.md`, linhas 128 a 130; `cartas-comuns-statlines.md`, linha 21 | com seis cartas, o teto do companheiro é 5, que já é a base: só o Bento tem espaço. O Gus começa com a mão do mesmo tamanho que todos (`deck-mao-sistema.md`, linha 114), e a dele cresce de 5 a 7: uma carta com o último ponto da árvore (§1) e uma com o Realocador, peça do Tavus-Drive (`economia.md` §7.3) (decisões do líder de 23/12/2026, 11:09, e de 30/12/2026) |
| Custo de examinar | Scan a 1 AP; Scan passivo depois de 8 vitórias contra o tipo comum, 6 contra a elite e 3 contra o mini-chefe (canon DA-1); Scan do campo a 1 AP | `combat.md`, linha 299 (Scan, na tabela de custos canônica), e §18 (Scan-ambiente); `knowledge-progression.md`, linhas 36 a 38 e 149 | os três limiares e o Scan do campo. O Scan do alvo a 0 AP fica de fora, porque quebra o AP escasso (`combat.md`, linha 845) e a trava por tipo (`knowledge-progression.md`, linha 126). O Scan do campo é outro verbo, com AP próprio (`combat.md` §18, Scan-ambiente): o nó dele não toca a leitura do inimigo nem a trava por tipo, e o que tira é a decisão de gastar AP para revelar o tier Codex (risco 11). O Gambito-Prever também fica de fora, porque a decisão do líder separa examinar de prever (`docs/decisoes-do-lider.md`, linha 24) |
| Duração do efeito da família | `Duration` de cada carta, em turnos; nas torres do Dante, a conta é em tiros (`combat.md` §21); o Knockback é one-shot, consumido ao disparar, e o Decrypt é um reset que tira os buffs de uma vez, sem lockout; nenhum dos dois tem duração | `combat.md` §9, linhas `Duration`, `Knockback` e `Decrypt` da tabela de status; tabelas de `cartas-comuns-statlines.md` | um nó por carta da própria família que tem duração (decisão 4). O Gus fica de fora: é o compilador universal, e um nó dele alcançaria as cinco famílias e tiraria dos companheiros o papel de especialistas (`combat.md`, linha 332) |

## 3. A matriz: quantos nós cada alavanca dá a cada personagem

| Personagem | Pontos de ação | Mão | Examinar | Duração | Nós próprios |
|---|---|---|---|---|---|
| Gus | 1 | 0, e uma carta a mais com o oitavo ponto (§1) | 7 | 0 | a leitura é o ofício dele (Óculos e Matriz, `combat.md`, linha 21) |
| Cauã | 1 | 0 | 7 | 2, Stun (risco 1) | 2 |
| Jaci | 1 | 0 | 7 | 4 na leitura ampla: Regen, duas Poison, Corrode; 3 na estreita, sem o Regen | 4 ou 3 |
| Linda | 1 | 0 | 7 | 4: três Disrupt e um Silence | 4 |
| Bento | 1 | 1 | 7 | 1, Break | 2 |
| Iara | 1 | 0 | 7 | 3, Expose | 3 |
| Dante | 1 | 0 | 7 | 4 na leitura ampla, sobre a proposta `D80`; 0 na estreita | 4 ou 0 |

A matriz conta os nós do catálogo, que são também o lado da força de cada divisão (§1). Os 7 de examinar são dois nós em cada limiar e um no Scan do campo. O Gus usa os 7; o Cauã e o Bento, 5; a Iara, 4; a Jaci, a Linda e o Dante, 3. Nas árvores de reserva da seção 5, a Jaci usa 4 e o Dante, os 7.

**Achado principal:** com só as quatro alavancas, a árvore de 8 de cada companheiro tem de 2 a 4 nós próprios, e o resto vem do ponto de ação e da leitura, comuns a todos. É conflito entre "8 pontos", "só número que já existe" e o Pillar 3, que pede cada árvore alinhada ao dono (decisão 9). Os nós que mudam o que o personagem faz (§1), dois por árvore, dão a cada uma o que é só do dono dela.

## 4. Catálogo dos nós

| Nó (rótulo de trabalho) | Número que move | De | Para |
|---|---|---|---|
| `ap` | pontos de ação por turno, com o teto de três ações mantido | 3 | 5 //PLAYTEST |
| `mao` | mão comum do Bento | 4, fora da sequência | 5 //PLAYTEST, o vizinho real de cima |
| `limiar_comum` (dois nós) | vitórias até o Scan passivo contra o tipo comum | 8 | 5 //PLAYTEST, depois 3 //PLAYTEST |
| `limiar_elite` (dois nós) | o mesmo, contra a elite | 6, fora da sequência | 5 //PLAYTEST, o vizinho real de baixo, depois 3 //PLAYTEST |
| `limiar_minichefe` (dois nós) | o mesmo, contra o mini-chefe | 3 | 2 //PLAYTEST, depois 1 //PLAYTEST |
| `scan_campo` | AP do Scan do campo (o Scan-ambiente de `combat.md` §18) | 1 | 0 //PLAYTEST, o primeiro termo da sequência |
| `dur_<carta>` | duração do efeito de uma carta da própria família | a da carta | o próximo número da sequência; valor por carta na seção 5 |

- **`ap`:** com o ponto, uma ação de 2 AP não tira mais a terceira ação do turno, e cabem duas ações de 2 AP com mais uma; o personagem continua fazendo até três ações. O 5 é o número da sequência depois do 3. O nó pede que o teto de três ações vire parâmetro próprio (`MAX_ACOES_POR_VEZ`, com o valor da decisão do líder), hoje derivado do AP (`combat.md`, linha 255), e a tela passa a mostrar AP e ações separados.
- **Limiares:** cada nó desce o limiar um degrau na sequência, e os dois nós do mesmo tier valem em qualquer ordem. O limiar continua por tipo: cada tipo novo recomeça com o Scan a 1 AP (`knowledge-progression.md`, linha 126). O nó vale para quem o tem: é o Scan daquele personagem que fica passivo mais cedo.
- **`scan_campo`:** o 0 é o primeiro termo da sequência. O nó vale só para o Scan do campo; o Scan do alvo segue a 1 AP até o limiar do tipo. Se um Scan de 0 AP ocupa uma das três ações é a pergunta do conflito 10.
- **Partida fora da sequência:** quatro nós partem de número que já existe fora dela, o 4 da mão do Bento, da Erynin-Ferrugem e da Ondha-Fratura, e o 6 do limiar da elite. O degrau vai ao vizinho real, o 5 nos quatro casos, e anda um só, menos que o degrau entre dois termos. O líder confirma esses quatro (decisão 1).
- **`dur_<carta>`:** o degrau soma por cima da base da carta, que não muda; isso inclui a Erynin-Infecção, que com 3 por turno, a testar, vai de 9 a 15 no total (`cartas-comuns-statlines.md`, linha 45). Pelo acréscimo absoluto, o degrau que parte de 3 é o maior entre os nós de duração: dá dois turnos ou ticks a mais, onde os outros dão um (risco 9). Pela proporção, o maior é o de 1 para 2, que dobra a duração do Stun e do Disrupt (riscos 1 e 2).

## 5. As sete árvores

### Gus (todas as famílias)

| Ramo | Nós, na ordem do ramo |
|---|---|
| 1, leitura dos tipos | `limiar_comum`, `limiar_elite`, `limiar_minichefe`, `limiar_comum`, `limiar_elite` |
| 2, campo e ritmo | `ap`, `scan_campo`, `limiar_minichefe` |

- Sete nós de leitura e um de ritmo: o Gus cresce como o leitor do grupo, pelo vértice dos Óculos e da Matriz (`docs/design/pillars.md`, linha 93), sem tocar no HP, que segue o menor da party (`combat.md`, linha 44).
- O oitavo ponto dá também uma carta a mais na mão (§1; decisão do líder de 30/12/2026).
- Modo automático: não há perfil Big Five do Gus em `docs/narrative/characters/bfp/` nem na ficha dele (`docs/narrative/characters/gus.md`), e esta proposta não inventa traço. Proposta: alternar os ramos começando pelo 1, sem traço nenhum (decisão 7). Ordem: `limiar_comum`, `ap`, `limiar_elite`, `scan_campo`, `limiar_minichefe`, `limiar_minichefe`, `limiar_comum`, `limiar_elite`.

### Cauã (Elétrico)

| Ramo | Nós, na ordem do ramo |
|---|---|
| 1, leitura | `limiar_comum`, `limiar_elite`, `limiar_minichefe`, `scan_campo`, `limiar_comum` |
| 2, rajada | `ap`; Tavusa-Choque, Stun em turnos, 1 → 2 //PLAYTEST; Tavusa-Trava, Stun em turnos, 1 → 2 //PLAYTEST |

- Perfil, pela leitura do comportamento: Assertividade 19 e Nível de atividade 18; Intelecto 9 e Cautela 8. A Cautela é a faceta em que as duas leituras dele mais se afastam (14 contra 8, `caua-volt.md`, linha 128).
- Ordem: `ap`, Tavusa-Choque, Tavusa-Trava, depois o ramo 1 inteiro.

### Jaci (Bioquímico)

| Ramo | Nós, na ordem do ramo |
|---|---|
| 1, remédio | Sylvesse-Religação, Regen em turnos, 3 → 5 //PLAYTEST; Erynin-Ferrugem, Corrode em turnos, 4 → 5 //PLAYTEST (partida fora da sequência); Erynin-Infecção, ticks de Poison, 3 → 5 //PLAYTEST; Erynin-Toxina, ticks de Poison, 3 → 5 //PLAYTEST; `ap` |
| 2, leitura | `limiar_comum`, `limiar_elite`, `limiar_minichefe` |

- O Regen entra pela leitura ampla (decisão 4): o status é utilitário (`combat.md` §9, linha `Regen` da tabela de status), mas a carta é da família dela (`cartas-comuns-statlines.md`, linha 48). Na leitura estreita, a Jaci perde a Religação e fica com 7 nós, e o oitavo vem da reserva de leitura, na **árvore de reserva** (alternativa não adotada: a leitura ampla foi adotada em 22/12/2026, decisão 4): ramo 1, remédio, Ferrugem, Infecção, Toxina, `ap` e um segundo `limiar_comum`, como no fim do ramo de leitura do Cauã e do Bento; ramo 2, leitura, sem mudança. O segundo `limiar_comum` não traz número novo (seção 4) e, ao contrário do `scan_campo`, não amplia o risco 11.
- Perfil: Esforço por realização 20 e Autodisciplina 19; Intelecto 13 e Cautela 18.
- Ordem: Religação, Ferrugem, Infecção, Toxina, `limiar_comum`, `ap`, `limiar_elite`, `limiar_minichefe`. Na árvore de reserva, pela mesma regra da seção 6: Ferrugem, Infecção, Toxina, `limiar_comum`, `ap`, `limiar_elite`, o segundo `limiar_comum`, `limiar_minichefe`.

### Linda (Sônico)

| Ramo | Nós, na ordem do ramo |
|---|---|
| 1, compasso | Lhinin-Ruído, Disrupt em turnos, 1 → 2 //PLAYTEST; Lhinin-Onda, Disrupt em turnos, 1 → 2 //PLAYTEST; Lhinin-Estático, Disrupt em turnos, 2 → 3 //PLAYTEST; Lhinin-Silêncio, Silence em turnos, 2 → 3 //PLAYTEST; `ap` |
| 2, leitura | `limiar_comum`, `limiar_elite`, `limiar_minichefe` |

- Perfil: Esforço por realização 20 e Autodisciplina 19; Assertividade 17 e Nível de atividade 18; Intelecto 15 e Cautela 16.
- Ordem: Ruído, Onda, Estático, Silêncio, `limiar_comum`, `ap`, `limiar_elite`, `limiar_minichefe`.

### Bento (Cinético)

| Ramo | Nós, na ordem do ramo |
|---|---|
| 1, leitura | `limiar_comum`, `limiar_elite`, `limiar_minichefe`, `scan_campo`, `limiar_comum` |
| 2, muralha | Ondha-Fratura, Break em turnos, 4 → 5 //PLAYTEST (partida fora da sequência); `ap`; `mao` |

- O Cinético dá um nó de duração só: o Knockback é one-shot, sem duração (`combat.md` §9, linha `Knockback` da tabela de status), e a Ondhesse-Blindagem não declara a duração do Shield (`cartas-comuns-statlines.md`, linha 70).
- O `mao` apaga a trava de identidade do Bento (`deck-mao-sistema.md`, linha 129) e por isso fica no fim do ramo e da ordem.
- Perfil: Intelecto 20 e Cautela 18; Esforço por realização 20 e Autodisciplina 19; Assertividade 15 e Nível de atividade 14.
- Ordem: Fratura, `limiar_comum`, `limiar_elite`, `limiar_minichefe`, `scan_campo`, `limiar_comum`, `ap`, `mao`.

### Iara (Criptográfico)

| Ramo | Nós, na ordem do ramo |
|---|---|
| 1, brecha | Rimin-Brecha, Expose em turnos, 2 → 3 //PLAYTEST; Rimin-Vulnerabilidade, Expose em turnos, 3 → 5 //PLAYTEST; Rimin-Backdoor, Expose em turnos, 3 → 5 //PLAYTEST; `scan_campo`; `ap` |
| 2, leitura | `limiar_comum`, `limiar_elite`, `limiar_minichefe` |

- O Decrypt é um reset, sem duração (`combat.md` §9, linha `Decrypt` da tabela de status). O `scan_campo` entra no ramo dela porque o Criptográfico é a família que o terreno paga em informação, não em dano (`combat.md` §18).
- Perfil: Intelecto 17 e Cautela 18; Esforço por realização 19 e Autodisciplina 15. A diferença entre examinar e duração é de 1 ponto, abaixo do vão mínimo, e a ordem alterna.
- Ordem: `limiar_comum`, Brecha, `limiar_elite`, Vulnerabilidade, `limiar_minichefe`, Backdoor, `scan_campo`, `ap`.

### Dante (cartas `Universal`)

| Ramo | Nós, na ordem do ramo |
|---|---|
| 1, fortificação | `dante_torre`, tiros, 3 → 5 //PLAYTEST; `dante_cobertura`, turnos do Shield, 2 → 3 //PLAYTEST; `dante_torre_pesada`, tiros, 3 → 5 //PLAYTEST; `dante_firewall`, turnos do protegido, 2 → 3 //PLAYTEST; `ap` |
| 2, leitura | `limiar_comum`, `limiar_elite`, `limiar_minichefe` |

- Vale só na leitura ampla e se o líder ratificar as seis do Dante (`cartas-comuns-statlines.md`, linhas 95 a 197). Na leitura estreita, ou sem o `D80`, o ramo 1 perde os quatro nós de duração, e a tabela acima fica com 4 nós. Para chegar a 8, a **árvore de reserva** (alternativa não adotada: a leitura ampla foi adotada em 22/12/2026, decisão 4) teria, com os sete nós de leitura e o `ap`: ramo 1, leitura (5), `limiar_comum`, `limiar_elite`, `limiar_minichefe`, `scan_campo`, `limiar_comum`; ramo 2 (3), `ap`, `limiar_elite`, `limiar_minichefe`. A ordem sai pela regra da seção 6: examinar e pontos de ação empatam em 29, e a compra alterna a partir do ramo 1.
- A torre tem vida e tiros (`combat.md` §21) e sai no que acabar primeiro; os nós dela só dão tiros, e a tabela da explosão vai até os cinco (`combat.md` §21). Com cinco tiros, a torre dá 15 no total e a pesada, 25, a testar.
- Nenhum texto da árvore do Dante antecipa o arco dele (`CHARS.md`, linha 32).
- Perfil: Esforço por realização 18 e Autodisciplina 19; Intelecto 11 e Cautela 18.
- Ordem: torre, cobertura, torre pesada, firewall, `limiar_comum`, `ap`, `limiar_elite`, `limiar_minichefe`.

## 6. Modo automático

1. **Um par de facetas por alavanca**, o mesmo para todos, pelas definições do IPIP-NEO-120 nos perfis (`caua-volt.md`, linhas 41 a 62): pontos de ação, E3 Assertividade mais E4 Nível de atividade ("tomar a frente", "ritmo intenso"); mão, C2 Organização mais O4 Gosto pela variedade; examinar, O5 Intelecto mais C6 Cautela ("pensar antes de agir"); duração, C4 Esforço por realização mais C5 Autodisciplina ("levar adiante o planejado").
2. **Uma leitura para todos, a do comportamento**, porque o modo escolhe como o personagem cresce na luta, e a luta é o que ele faz.
3. **A afinidade de um nó** é a soma do par da alavanca dele.
4. **A cada ponto**, o modo olha o próximo nó de cada ramo e compra o de afinidade maior quando a diferença chega ao vão mínimo de 5 //PLAYTEST. Abaixo do vão, compra no ramo que não recebeu o ponto anterior; no primeiro ponto, que não tem anterior, compra no ramo de afinidade maior, e no empate no ramo 1. Com um ramo completo, compra o outro. Sem perfil, como no Gus, toda comparação fica abaixo do vão, e a regra alterna a partir do ramo 1. Onde o caminho se divide, quem escolhe o lado é a personalidade do personagem: os três companheiros mais inventivos pegam o lado que muda o jeito de jogar nas duas divisões, e os outros três, o da força (decisões do líder de 30/12/2026; a conta está abaixo). O Gus, que não tem perfil, pega um lado de cada tipo (decisão do líder de 30/12/2026). O lado não muda a ordem dos ramos.
5. **A ordem sai pronta**, calculada fora do jogo, e entra no catálogo selado como uma lista de oito nós por personagem, com o lado de cada divisão (GW-17, GW-25). O texto dos perfis e as somas nunca chegam ao executável.
6. **O modo lê o personagem, nunca o jogador:** não é dificuldade dinâmica (corte C-06, GW-29). O manual se liga por personagem, e o jogador volta ao automático quando quiser (decisão 7).

| Personagem | Pontos de ação (E3 + E4) | Mão (C2 + O4) | Examinar (O5 + C6) | Duração (C4 + C5) | Tendência, com o vão mínimo |
|---|---|---|---|---|---|
| Cauã | 37 | 23 | 17 | 33 | rajada antes da leitura |
| Jaci | 28 | 26 | 31 | 39 | remédio antes da leitura |
| Linda | 35 | 25 | 31 | 39 | compasso antes da leitura |
| Bento | 29 | 25 | 38 | 39 | sem tendência entre duração e examinar; leitura antes de `ap` e `mao` |
| Iara | 30 | 30 | 35 | 34 | sem tendência: alterna |
| Dante | 29 | 27 | 29 | 37 | fortificação antes da leitura |
| Gus | sem perfil | | | | decisão 7 |

**Quem é mais inventivo:** a soma de O1 Imaginação e O4 Gosto pela variedade, na leitura do comportamento (item 2).

| Personagem | O1 | O4 | Soma | Lado no automático |
|---|---|---|---|---|
| Iara | 15 | 14 | 29 | muda o jeito de jogar |
| Cauã | 11 | 9 | 20 | muda o jeito de jogar |
| Linda | 10 | 10 | 20 | muda o jeito de jogar |
| Jaci | 9 | 9 | 18 | força |
| Bento | 13 | 5 | 18 | força |
| Dante | 9 | 9 | 18 | força |

- **Empates:** o Cauã e a Linda empatam em 20, e a Jaci, o Bento e o Dante em 18. Nenhum empate cai no corte, que passa entre 20 e 18, e por isso a regra não precisa de desempate. Se um perfil mudar e o terceiro lugar empatar com o quarto, a escolha volta ao líder.
- **Sensibilidade do lado:** com a autoimagem, a Iara (31), a Linda (23) e a Jaci (21) passam à frente do Cauã (20), do Dante (19) e do Bento (17).
- **O lado do Gus (decisão do líder de 30/12/2026):** no ramo 1, o que muda o jeito de jogar; no ramo 2, o da força. O ramo 1 é o ofício dele, a leitura dos tipos.

- **Sensibilidade à leitura:** com a autoimagem, a Linda e a Jaci passam a alternar desde o primeiro ponto, a Iara e o Bento começam a alternância pelo outro ramo, e o Cauã e o Dante não mudam.
- **O que sustenta os perfis:** a bateria é proposta para o piloto, versão 1 (`bateria-bfp.md`, linha 3); as decisões de conflito do perfil da Iara são provisórias até o líder ratificar (`iara-lumen.md`, linha 228); a revisão das notas da Linda que o combate pode tocar fica com o líder (`linda-siren.md`, linha 183). Se um perfil mudar, a ordem se recalcula fora do jogo, sem mudar a regra.

## 7. Pagamento: lutas e marcos

- **Pontos por XP.** Cada personagem acumula a própria XP pela participação em luta (`docs/design/pillars.md`, linha 103), com a fórmula de zona (`combat.md`, seção "XP pós-batalha (differential por zona)") e o teto por tipo e por dificuldade (`knowledge-progression.md`, linha 61). O ponto n chega quando a XP acumulada alcança o limiar n:

| Ponto | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| XP acumulada, em unidades U | 1 //PLAYTEST | 2 //PLAYTEST | 3 //PLAYTEST | 5 //PLAYTEST | 8 //PLAYTEST | 13 //PLAYTEST | 21 //PLAYTEST | 34 //PLAYTEST |

- **U** sai da folha de orçamento da campanha (`economia.md` §2.3), antes do código da economia, com o alvo de que quem enfrenta cada tipo até o teto feche a árvore ao entrar na última área; o `base_xp` da fórmula segue sem valor no canon. A XP só adianta os pontos da árvore e some da tela quando a árvore fecha (decisões do líder de 23/12/2026).
- **Piso por marco.** Em cada marco designado da história, o piso dos sete sobe 1 //PLAYTEST ponto, inclusive para quem não está na dupla da luta, até chegar aos 8 no último marco designado, antes da luta final. Os pontos de cada personagem são o maior valor entre o piso e os pontos por XP. É o "boost narrativo offscreen" do Pillar 3 ("não defasa"), entregue em pontos e não em XP: a XP só compra a árvore, porque o jogo não tem nível (`combat.md`, linha 838).
- **Garantia:** o piso entrega os 8 pontos em qualquer dificuldade, inclusive no Hardcore, que tem o menor teto por tipo (`economia.md` §2.2). A XP adianta, mas nunca é a única porta.
- **Sem crédito:** o ponto nunca se compra com crédito (renda fixa por luta, `economia.md` §2.2, e a doutrina do comedimento). O que custa crédito é trocar de lado, por divisão trocada (§1).
- Os marcos designados são escolha do `narrative-designer` com o `game-producer`, a ratificar pelo líder; os candidatos naturais são os marcos de capítulo de `economia.md` §2.

## 8. Riscos de degeneração

| # | Risco | Quem | Medida | Remédio sem regra nova |
|---|---|---|---|---|
| 1 | Trava por Stun: os dois nós de Stun deixam o inimigo perder turnos seguidos. O canon não tem regra contra trava de Stun, e o custo do turno perdido depende do `PISO_DE_ESPERA`, ainda sem valor (`combat.md`, linha 126) | Cauã | lutas em que o inimigo perde dois turnos seguidos | tirar o nó |
| 2 | Silêncio longo e Disrupt em área mais duradouro | Linda | fração dos turnos do elite e do mini-chefe sob Silence | tirar o nó do Silêncio |
| 3 | Expose sempre ligado, com os dois nós de Expose forte | Iara | fração dos turnos com Expose no alvo; o Rimin-Exploit consome o Expose e já puxa contra (`cartas-comuns-statlines.md`, linha 82) | voltar um degrau |
| 4 | Companheiro que não cai, com Regen e Poison mais longos; a Jaci já não caiu em nenhum dos 42 cenários do estudo da mira (`cartas-comuns-statlines.md`, linha 244) | Jaci | quedas por companheiro | tirar o nó do Regen |
| 5 | Gus fora da mira por mais tempo, com o nó do Firewall e a torre (risco 2 da proposta `D80`, `cartas-comuns-statlines.md`, linha 141) | Dante | fração dos turnos do Gus coberto | tirar o nó do Firewall |
| 6 | Trava do relógio: com o `ap`, cabem dois Gambito-Reordenar no turno. A trava depende de o empurrão passar da espera que o Reordenar custa (parâmetros ainda sem valor, `combat.md`, linha 127); o nó não cria a trava, só a acelera | todos | turnos seguidos em que o mesmo inimigo é adiado | o fator de espera do Gambito, que já existe |
| 7 | Bento sem a trava de mão | Bento | duração das lutas com e sem o Bento, como já pede `deck-mao-sistema.md`, linha 129 | tirar o `mao` |
| 8 | Leitura sem valor nos companheiros: o Gus está em toda luta e examina, e o limiar do companheiro só pesa quando ele examina no lugar do Gus | os seis | fração dos Scans feitos por companheiros | decisão 9 |
| 9 | Pelo acréscimo absoluto, o degrau que parte de 3 é o maior de duração (dois turnos ou ticks a mais, onde os outros dão um) e cai em efeitos que somam por tick ou disparo (Poison, Regen e torre) e no Expose forte | Jaci, Iara, Dante | esses nós em braço próprio | degrau de um em um, fora da sequência (decisão 4) |
| 10 | Escolha rasa: numa divisão em que um lado ganha sempre, a escolha volta a ser só a ordem | todos | quantos jogadores ligam o manual, quantos escolhem cada lado e quantos pagam a troca, no playtest | refazer o lado que ninguém escolhe |
| 11 | Scan do campo grátis: some a decisão de gastar AP para revelar o tier Codex | Gus, Cauã, Bento, Iara, e o Dante na árvore de reserva | fração das lutas com o tier Codex revelado no primeiro turno | tirar o `scan_campo` |
| 12 | Exame de graça que rende sem fim: quando o exame passa a custar 0 AP (limiar vencido, `scan_campo`), os nós que fazem o exame render mais (escudo do Bento, veneno da Jaci, exposição da Iara, interferência da Linda, desconto do Gus) dariam o efeito quantas vezes o jogador apertar, sem o limite por turno | Gus, Jaci, Linda, Bento, Iara | vezes que o nó dispara por turno | cada nó vale uma vez por turno, por personagem (decisão do líder de 30/12/2026); se ainda render demais, baixar o efeito |

## 9. Medição (`D14`) e o que trava

- O harness de lote do `D14` ainda não existe.
- O bot atual dá ataque básico e no máximo uma carta de alvo único (`cartas-comuns-statlines.md`, linha 248): não examina, não usa Gambito e não sustenta status. Sem um bot que jogue carta, examine e use o Gambito, a simulação mede só parte do `ap`, e o resultado tem de dizer isso.
- **Proposta de pré-registro, a assinar pelo líder antes de rodar** (rodada nova pede pré-registro novo, `cartas-comuns-statlines.md`, linha 239):
  - cenário: o encontro de referência (`combat.md`, seção "Stats de referência do encontro"), com a árvore vazia e com três, cinco e oito pontos, na ordem do modo automático de cada personagem;
  - braços: com e sem os nós de Stun; o `ap` com o teto de três ações e como quarta ação; o degrau de duração pela sequência e de um em um;
  - métricas: o deslocamento de vitória, de quedas do Gus e de duração em relação às faixas herdadas do líder (`cartas-comuns-statlines.md`, linha 241); as medidas dos riscos 1 a 8, do 11 e do 12, com a faixa fixada pelo líder antes de rodar; o tempo até o Scan passivo por tipo e por dificuldade; e a troca do AP de Scan por ofensiva quando o Scan passivo ativa (`knowledge-progression.md`, linha 144);
  - playtest: quantos abrem a árvore, quantos ligam o manual e se alguém sente falta de escolher.

## 10. Fora desta proposta

- Nome e texto de cada nó: do `narrative-writer` e do `ux-writer`, com chave de i18n (GW-39). Esta proposta não escreve texto na voz do Gus, e nenhum nó muda fala, aparte, réplica, cena ou traço do Gus já aprovado pelo líder (GW-37).
- Os nomes de carta deste arquivo são os rótulos das tabelas de `cartas-comuns-statlines.md`, os mesmos da tabela de velocidade (linha 319 em diante). Os nomes aprovados pelo líder, que superam os provisórios, estão na linha 264 do mesmo arquivo, e a relação entre o nome exibido e o slug interno é decisão de implementação (linha 274, na última frase).
- A tela da árvore é decisão de UX; a candidata natural é a bancada, onde a mão se monta (`deck-mao-sistema.md` §5).
- Nós, degraus, limiares de XP, U, o vão mínimo, o preço da troca de lado e as sete ordens do modo automático ficam no catálogo selado, compilado no executável (GW-25), como parâmetros nomeados, sem literal no corpo da regra e sem condição por dificuldade (GW-17).
- A degradação do hardware do Gus pela sabotagem (`docs/design/pillars.md`, linha 266) não toca nos nós nesta proposta.

## 11. Decisões que esta proposta pede ao líder (a recomendada primeiro)

1. **Forma.** (a, recomendada) A leitura da seção 1: 8 nós em dois ramos de 5 e 3, com os 8 pontos alcançáveis; o degrau vai ao vizinho real na sequência, inclusive nos quatro nós que partem de número fora dela (seção 4), e o 0 do `scan_campo` conta como termo. (b) A leitura contrária à da seção 1: mais nós que pontos, com parte dos nós de fora e construções finais diferentes; com as quatro alavancas faltam nós para isso (seção 3). (c) Ramos que se excluem. Em qualquer opção, o líder pode fixar nó a nó uma exceção à sequência nos quatro nós de partida fora dela. Decidida pelo líder em 22/12/2026: opção (a), com os quatro nós de partida fora da sequência (4 da mão, 4 da Ferrugem, 4 da Fratura, 6 da elite) mantidos. Em 23/12/2026 o líder decidiu que a árvore tem bifurcações e nós que mudam o que o personagem faz, e em 30/12/2026, que há uma divisão em cada ramo, no último ponto dele, e que o jogador pode trocar de lado pagando por divisão (§1).
2. **Ponto de ação.** (a, recomendada) O `ap` de 3 para 5, com o teto de três ações como número próprio. (b) O passo de um ponto só, fora da sequência, com o mesmo teto. (c) O ponto de ação como quarta ação, o que muda a decisão de 07/12/2026 sobre ações por vez. (d) Nenhum nó de ponto de ação, e o lugar vira leitura. Decidida pelo líder em 22/12/2026: opção (a), com o teto de três ações como número próprio. Pendente: ajustar `combat.md` (teto de ações, linhas 35, 253 e 255; Tavus-Overclock, linhas 310 e 312) pela sua própria ratificação (GW-13).
3. **Quem examina.** (a, recomendada) Todo membro da party, como no menu da tela de batalha (`battle-screen.md`, linha 152) e como esta proposta lê a decisão, que dá o custo de examinar aos sete. (b) Só o Gus, pelos Óculos e pela Matriz (`combat.md`, linha 21 (`Scanear`)); aí nenhum companheiro chega a 8 nós. Decidida pelo líder em 22/12/2026: opção (a). Pendente: ajustar `combat.md` (quem pode examinar, linha 21 (`Scanear`)) pela sua própria ratificação (GW-13).
4. **Duração do efeito da família.** (a, recomendada) Leitura ampla: a duração de qualquer efeito das cartas da família do personagem, o que põe o Regen da Jaci e, com o `D80`, as quatro do Dante. (b) Leitura estreita: só os status de família de `combat.md` §6 (linhas 326 a 330); o efeito em cada árvore está logo abaixo. Nas duas, o Gus fica sem nó de duração. Subpergunta: (a, recomendada) degrau ao vizinho real, em que o 3 vai a 5; (b) degrau de um em um, fora da sequência. Decidida pelo líder em 22/12/2026: opção (a), e na subpergunta (a). Pendente: ajustar `combat.md` (status de família, §6 e §9) e `cartas-comuns-statlines.md` pela sua própria ratificação (GW-13), e conferir as duas lacunas abaixo antes dela.
   - **Leitura estreita, pelo §6:** o Stun é do Elétrico, e os dois nós de Stun do Cauã ficam; o Poison e o Corrode são do Bioquímico, e ficam a Erynin-Ferrugem e os dois nós de Poison da Jaci; o Disrupt, o Silence, o Break e o Expose também são de família, e as árvores da Linda, do Bento e da Iara não mudam. O Regen não está no §6, e a lista de status do §9 dá a ele a origem "utilitário" (linha `Regen`): a Jaci perde a Religação e fica com 7 nós, e o oitavo vem da reserva de leitura, um segundo `limiar_comum` (árvore de reserva da seção 5); a alternativa, um segundo degrau na Ferrugem ou num dos nós de Poison, pede número novo e cai nos riscos 4 e 9. As cartas do Dante são `Universal`, fora das cinco famílias, e ele vai para a árvore de reserva da seção 5.
   - **Lacunas a conferir antes de ratificar:** `combat.md` não diz se o efeito utilitário de uma carta da família conta como da família: o registro do status guarda a "família que originou" (campo `FamilyOrigin`), e a lista dá ao Regen a origem "utilitário". Também não diz se o Stun mais longo dos nós do Cauã tira mais de um turno: o §9 descreve o Stun como a perda do "próximo turno" (linha `Stun`), no singular, e as cartas declaram o Stun em turnos (`cartas-comuns-statlines.md`, linhas 34 e 36). A segunda lacuna vale nas duas leituras (risco 1).
5. **Nós com risco de trava** (Stun do Cauã, Silêncio da Linda, Firewall do Dante). (a, recomendada) Ficam e passam pela medição, e saem se a trava passar da faixa assinada. (b) Saem já, e o lugar vira leitura; o Cauã fica sem nó próprio. Decidida pelo líder em 22/12/2026: opção (a).
6. **Mão.** (a, recomendada) Só o Bento tem nó de mão, no fim da ordem dele; a mão do Gus segue igual à de todos (`deck-mao-sistema.md`, linha 114), e a árvore vira a única fonte de mão a mais, com as linhas do hardware e do stat mental (`deck-mao-sistema.md`, linhas 30 e 130) alinhadas a ela depois da ratificação. (b) O Bento e também o Gus, que ganha uma carta fora da sequência e deixa de ter a mão igual à de todos. (c) Nenhum nó de mão, e a trava do Bento fica para sempre. Decidida pelo líder em 22/12/2026: opção (a). Para o Gus valem as decisões mais novas, de 23/12/2026 (11:09) e de 30/12/2026: a mão dele cresce uma carta com o último ponto da árvore e uma com uma peça do Tavus-Drive. Entre os companheiros, só o Bento tem nó de mão, e ele é o lado da força da divisão (§1). `deck-mao-sistema.md` (§3 e §8c) já segue as duas.
7. **Modo automático.** (a, recomendada) A regra da seção 6, pela leitura do comportamento, com a troca para o manual por personagem. (b) A mesma regra pela leitura da autoimagem. (c) Uma chave única de automático e manual para o jogo inteiro. **Para o Gus:** (a, recomendada) alternância neutra, sem traço. (b) A linha de papel do Gus (`CHARS.md`, linha 22, "prodígio analítico"; ficha em `docs/narrative/characters/gus.md`, linha 5, "Role mecânico: Utility / Control"), declarada como papel e não como traço, com o ramo 1 inteiro primeiro. (c) Um perfil do Gus escrito pela narrativa, com o líder. Decidida pelo líder em 22/12/2026: opção (a) nas duas partes (alternância neutra para o Gus, sem traço). Pendente: ajustar `docs/design/pillars.md` (linha 101, "conforme arquétipo") pela sua própria ratificação (GW-13).
8. **Pagamento.** (a, recomendada) XP individual por limiares e piso por marco para os sete, sem crédito. (b) Só XP, com XP de marco para os sete; o último ponto pode não chegar no Hardcore. (c) Só marcos; a luta deixa de pagar a árvore, contra a letra da decisão. Decidida pelo líder em 22/12/2026: opção (a). Pendente: conciliar `docs/design/pillars.md` (linha 103) com `economia.md` §2 pela sua própria ratificação (GW-13), conforme o conflito 7 da seção 12.
9. **O conflito de fundo** (seção 3). (a, recomendada) Aceitar as árvores como estão e medir se a leitura dos companheiros muda alguma decisão (risco 8). (b) Abrir mais um número que já existe, a força do status da família (como a redução de Def da Ondha-Fratura), só nas árvores com poucos nós próprios. (c) Árvore menor para quem não tem 8 nós bons, contra o "8 pontos". Decidida pelo líder em 22/12/2026: opção (a), com as árvores como estão e a medição da leitura dos companheiros (risco 8). Os nós que mudam o que o personagem faz, da decisão de 23/12/2026, entram nestas árvores pelas divisões: os quatorze, dois por personagem, foram aprovados em 30/12/2026 (§1).
10. **Pré-registro.** (a, recomendada) Assinar o pré-registro da seção 9 antes de rodar, como manda o protocolo. (b) Assinar e rodar agora só o que o bot atual mede (parte do `ap`), e deixar o resto para o bot que joga carta, examina e usa o Gambito, com pré-registro próprio. (c) Adiar toda a medição da árvore até esse bot existir. Decidida pelo líder em 22/12/2026: opção (a).

## 12. Conflitos achados no canon (registrados, sem edição; GW-13)

1. `combat.md`, linha 255 (as três ações saem dos 3 AP) e linhas 35 e 253 (o AP cresce pela árvore), contra `docs/decisoes-do-lider.md`, linha 28 (até três ações por vez): AP a mais pede o teto de ações como número próprio.
2. `combat.md`, linhas 310 e 312 (a Tavus-Overclock devolve AP no turno), contra as três ações: o AP devolvido fica sem ação onde caber, ou vira quarta ação.
3. `combat.md`, linha 21 (`Scanear`) (o Scan passa pelos Óculos e pela Matriz, o triângulo só do Gus, `cartas-technomagik.md`, linha 312, e há companheiros sem hardware, `docs/design/pillars.md`, linha 97), contra `battle-screen.md`, linha 152 (todo membro tem Scan e Gambito no menu).
4. `deck-mao-sistema.md`, linha 130: com as seis comuns por família (`cartas-comuns-statlines.md`, linha 21),
   o teto da mão, o toolkit menos 1, é 5, igual à base da linha 128: nos companheiros, só o Bento tem espaço para crescer.
5. **Resolvido pela decisão do líder de 30/12/2026:** a mão do Gus cresce uma carta com o último ponto da árvore e uma com o Realocador, peça do Tavus-Drive (§1; `economia.md` §7.3). A da árvore vem junto com o oitavo ponto, seja qual for o lado escolhido.
6. `docs/design/pillars.md`, linha 101 ("conforme arquétipo"), contra `docs/decisoes-do-lider.md`, linha 39 ("pelo perfil").
7. `docs/design/pillars.md`, linha 103 (fora da dupla da luta, XP automático), contra `economia.md` §2 (o marco rende só crédito); a seção 7 concilia pelo piso.
8. `combat.md`, linha 934 (a árvore cresce AP e Scan passivo) é mais estreita que as quatro alavancas da decisão.
9. `docs/decisoes-do-lider.md`, linha 39: a coluna de onde a decisão vive aponta só para `docs/design/pillars.md`.
10. `knowledge-progression.md`, linha 149 (o Scan passivo custa 0 AP), contra as três ações: não está escrito se o Scan de 0 AP ocupa uma delas.
11. `cartas-comuns-statlines.md`, linha 70: a Ondhesse-Blindagem não declara a duração do Shield, que expira por `Duration` (`combat.md` §9, regra de expiração por `Duration`).
12. `combat.md`, linha 310, chama a carta de Tavus-Overclock, e `cartas-comuns-statlines.md`, linha 37, de Tavusa-Overclock, o prefixo das outras cinco elétricas; este arquivo usa a forma do combate.
13. Lacunas, não contradições: nenhuma regra contra trava de Stun em `docs/design`; nenhum perfil Big Five do Gus em `docs/narrative/characters/bfp/`, e a ficha dele (`docs/narrative/characters/gus.md`) não traz um; e as duas lacunas registradas na decisão 4.
