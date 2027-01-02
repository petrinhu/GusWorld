# Caminho do jogador: índice do percurso

> **Leitor principal:** uma sessão de IA que precisa saber depressa o que acontece na história, em que ordem, onde os caminhos se separam e voltam, e onde está a referência completa.
> **O que é:** índice denso do percurso do jogador, sem canon novo. Não substitui `docs/narrative/timeline.md` (cronologia do mundo) nem `docs/narrative/arco-principal.md` (espinha da história) e não repete a prosa deles.
> **Precedência:** `docs/decisoes-do-lider.md` vence tudo; o documento de referência citado em cada nó vence este índice. Onde fontes divergem, o caso fica em §7, sem resolução.
> **Quando atualizar:** a cada entrada nova de `docs/decisoes-do-lider.md` ou edição de documento de referência que mude ordem, condição de entrada, ramo ou final; ao fechar um item de §6 ou de §7, retire-o daqui e aponte a decisão. Os IDs são estáveis: não renumere; nó novo entre dois existentes ganha sufixo de letra.
> **Estado:** atualizado em 01/01/2027 nos itens CJX.08, CJX.09, CJX.13, CJ1.05a, CJ2.00a, CJ2.HUB, CJ2.CAU, CJ2.BEN, CJ2.99, CJ3.06, CJ3.12, CJ-AB24, CJ-AB26, CJ-AB32 e nas cenas de soldas (CJ2.DAN e CJ3.03), em CJ3.01a, CJ-AB33, CJ-AB34 e CJ-AB36, e nos ponteiros para os roteiros das cenas antigas; as cenas curtas de 01/01/2027 estão em `docs/narrative/roteiros-das-cenas-curtas.md` (as abertas) e na área cifrada (as demais);
> **Uso:** fonte da página HTML da linha do tempo que o líder guarda fora do repositório (`docs/decisoes-do-lider.md`, entrada de 25/12/2026 01:15).
> **Fontes conferidas:** `docs/narrative/arco-principal.md`, `docs/narrative/timeline.md`, `docs/narrative/diary/knowledge-gates.md`, `docs/design/gus-abertura.md`, as fichas de `docs/narrative/characters/` (Cauã, Iara, Bento, Linda, Dante, Jaci, Patch-Zero, Sterling, Brunus, Bertoldo), `docs/narrative/deep/characters/dante-grid.md`, `docs/narrative/deep/dragon-victory-deep.md`, `docs/narrative/environments/` (06, 07, 08 e o índice), `docs/narrative/factions.md`, `sinopse.md`, `docs/narrative/foreshadowing.md`, `docs/design/mecanicas/modos-morte.md`, `docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md`, `docs/design/dungeons/subsolo-vance-disco-de-ouro.md`, `docs/design/mundo-topologia.md`, `docs/design/mecanicas/radio-padre-landell.md`, `docs/design/mecanicas/cronovisor.md`, `docs/design/roster-analogos/21-helion-tusk.md`.
> **Leis que governam este texto:** GW-13 (contradição se registra, não se resolve), GW-24, GW-29, GW-37 (nenhuma fala nova do Gus), GW-38, L-32, L-76.

---

## 1. Como ler

- **IDs:** `CJ1.xx` Ato 1; `CJ2.xx` Ato 2; `CJX.xx` transversais, que disparam por condição e não por posição; `CJ3.xx` Ato 3; `CJF.xx` finais; `CJP.x` pós-créditos; `V-NOME` variável de ramo; `CJ-AB#` item em aberto; `CJ-CO#` contradição.
- **Campos de cada nó, nesta ordem:** Entrada; Posição (só quando a ordem não está decidida); Acontece; Variáveis (só quando o nó lê ou grava uma); Próximos; Ref.
- **Ponteiro:** caminho a partir da raiz do repositório, `§` e o título exato da seção entre aspas. Título com travessão, crase ou negrito é citado pelo número. Decisão do líder é citada como "entrada de DD/MM/AAAA HH:MM" de `docs/decisoes-do-lider.md`.
- **Sem fala:** diálogo, bilhete e frases internas ficam só nos documentos de referência.
- **Tronco, em ordem:** CJ1.01 a CJ1.09; CJ2.00; CJ2.00a; CJ2.HUB com os seis slots; CJ2.99; CJ3.01; um entre CJ3.02a, CJ3.02b e CJ3.02c; CJ3.03; CJ3.01a, na manhã seguinte à noite do Gus (CJ-AB34); CJ3.04 e CJ3.05 só com V-ALMAGRE = contar; CJ3.06; CJ3.07; CJ3.08 e CJ3.09 só na redenção com sucesso; CJ3.10 a CJ3.15; CJ3.16 só na captura e na redenção com falha; um entre CJF.BR, CJF.PR e CJF.OU; CJF.00 em todos; o epílogo bônus só no Ouro (CJF.OU); CJP.0 a CJP.3 (entradas de 25/12/2026 01:01 e 05:56).
- **Fins de capítulo:** são 13, em CJ1.09, CJ2.00a, nos seis slots do Ato 2, em CJ2.99, CJ3.03, CJ3.06, CJ3.07 e CJ3.10; a pergunta que cada um fecha e a que abre estão em `docs/design/gdd.md` § "7.2 Os 13 fins de capítulo (decisões do líder de 30/12/2026)".
- **Lugar que muda de sentido:** cada área tem um, e a lista está em `docs/design/mundo-topologia.md` § "13.2 O lugar que muda de sentido".
- **Modo protegido e modo aberto:** 19 cenas e textos têm versão suave, conforme a trava dos pais. Muda só o jeito de contar: a ordem, os ramos e os finais deste índice são os mesmos nos dois modos (decisões do líder de 30/12/2026). A lista está em `docs/design/mecanicas/trava-dos-pais.md` § 5.

---

## 2. Variáveis que criam ramos

| ID | Escolha ou estado | Onde | Valores | O que muda | Junta de novo em | Ref |
|---|---|---|---|---|---|---|
| V-ORDEM | ordem dos seis slots do Ato 2 (ponto #1) | CJ2.HUB | qualquer ordem dos seis; o Cauã já é o Companion #1 | qual arco tem o 1º e o 2º encontro do canal 3 (Bento ou Jaci); quando dispara CJX.02; se o jogador reconhece a voz do Sterling no arco Bento (só quem já fez CJ2.IAR) | CJ2.99 | `docs/narrative/arco-principal.md` § "Branching foldback: 5 pontos" |
| V-TUNEL | ir atrás da turma radical ou tirar os menores do túnel, quando só dá tempo de uma das duas | CJ2.CAU, quando a turma radical parte para o ataque | avisar a turma; tirar os menores | o fim do arco é o mesmo, e o Calixto morre do mesmo jeito; muda só um detalhe depois: quem foi avisado se despede do Cauã antes de ir embora, ou os menores deixam um desenho no mapa da parede do quartel; não há escolha certa (decisão do líder de 30/12/2026) | fim do arco do Cauã | `docs/narrative/characters/caua-volt.md` § "Mini-quest posterior (crise + reflexão)" |
| V-IARA | confrontar o holograma do Sterling ou sair em silêncio (ponto #2) | CJ2.IAR, Ten | confrontar; sair em silêncio | 1 ou 2 falas no arco seguinte e uma flag no Diário; depois, um eco pequeno, sem ramo novo, com falas aprovadas em 01/01/2027, 20:50, em `docs/narrative/falas-dos-conjuntos.md`, conjunto 1 (CJ-AB23; entrada de 25/12/2026 15:50) | Ketsu do arco Iara | `docs/narrative/arco-principal.md` § "Branching foldback: 5 pontos" |
| V-ASMO | aceitar o Asmódico como linguagem secundária do Gus (ponto #3) | CJ2.BEN, Sho | aceitar (3 tokens novos); rejeitar (bônus de mestria) | diferença mecânica permanente | logo em seguida | `docs/narrative/arco-principal.md` § "Branching foldback: 5 pontos" |
| V-PZ1 | resposta à trégua falsa do Patch-Zero | CJ2.BEN, Ketsu | aceitar; recusar; negociar | aceitar: a catedral fica mais suja e o Gus perde um token temporário; recusar: luta local mais difícil e um token novo; negociar: 2 ou 3 trocas, com resposta metade mentira; depois, um eco pequeno, sem ramo novo, com falas aprovadas em 01/01/2027, 20:50, em `docs/narrative/falas-dos-conjuntos.md`, conjunto 1 (CJ-AB23; entrada de 25/12/2026 15:50) | Ketsu do arco Bento | `docs/narrative/characters/patch-zero.md` § "Proposta 1: Trégua falsa (arco Bento; 1º ou 2º encontro, conforme a ordem dos arcos)" |
| V-PZ2 | resposta à provocação do Patch-Zero ao Gus | arco Jaci, num segundo momento do próprio arco (entrada de 25/12/2026 15:52) | aceitar; recusar; silenciar | aceitar: custa metade da bateria do Tavus-Drive, na hora, e recarrega no descanso (CJ-AB22; resposta de 01/01/2027, 22:03); a Knowledge nunca cai (entrada de 25/12/2026 15:36); recusar: luta e bônus no diálogo final com o Sterling (CJ3.12); silenciar: entrada sussurrante no Diário depois | arco Jaci | `docs/narrative/characters/patch-zero.md` § "Proposta 2: Provocação filosófica (arco Jaci; 1º ou 2º encontro, conforme a ordem dos arcos; a fala ao Gus vem num segundo momento do próprio arco)" |
| V-ALERTA | alertar as Cidades-Gêmeas ou manter sigilo (ponto #4) | CJ2.LIN, Ten | alertar; sigilo | texto da crise da Linda; aliança do Underground com o Gus e as Cidades-Gêmeas ou só com o Gus; alertar destrava o DD-011 (Knowledge); velocidade das Cidades-Gêmeas no Bronze e na Prata; quando abre a sub-quest da Otília | crise e defesa da Zona, nos dois ramos | `docs/narrative/characters/linda-siren.md` § "Mini-quest pós-recrutamento (crise + reflexão)"; `docs/narrative/factions.md` § "Cidades-Gêmeas Underground (contato remoto)" |
| V-VINIL | a Mara Bento entrega ao Gus um dos três pedaços do vinil | Zona do Silêncio; momento sem dado | entregou (com Knowledge alta e tom respeitoso); não entregou | no Ouro, na cena 5 do epílogo, o Gus devolve o pedaço | não ramifica a história | `docs/narrative/environments/07-zona-do-silencio.md` § "Mara Bento (28), operadora de rádio analógica, sub-célula norte" |
| V-HILARIO | levar ao Hilário uma prova contra o Dante | Periferia, sub-quest opcional | feita; não feita | testemunho útil na redenção forçada (V-DANTE) | CJ3.01 | `docs/narrative/environments/06-periferia.md` § "Mestre Hilário Murch, 64, técnico C-Arcane veterano cético" |
| V-BUNKER | ir com o Dante ao bunker da FIR | CJ2.DAN, depois do recrutamento | vai; não vai | só soma Knowledge; não muda ramo, final nem cena (entrada de 25/12/2026 01:01) | fim da mini-quest | `docs/narrative/characters/dante-grid.md` § "Mini-quest pós-recrutamento (crise + reflexão)" |
| V-DANTE | destino do Dante (ponto #5) | CJ3.01, depois do mini-boss | capturar; redenção com sucesso (rara, pede Knowledge alta); redenção com falha | sucesso: aliado até a Caverna, que vem antes da luta 1 (CJ3.08), e única porta do Dragon Victory; captura e falha: Caverna só depois do clímax (CJ3.16); captura: dado como morto em custódia e ritual do Bento sem o corpo | tronco do Ato 3; o sucesso volta ao tronco em CJ3.10 | `docs/narrative/characters/dante-grid.md` § "Branching point #5: destino do Dante" |
| V-ALMAGRE | contar ou calar ao Almagre a notícia, que é a traição | quando o Gus volta à casa do Almagre, depois de CJ3.03 | contar; calar | contar: cena na casa do Almagre (CJ3.04), os três dias na Oficina Alencar, com o diário do Dante (CJ3.05), e, depois deles, uma semana de sumiço pelo resto do Ato 3, com a volta no Retorno (CJF.00); calar: nem cena, nem três dias, nem diário lido pelo Almagre, nem semana; o Almagre não fica sabendo da traição por outro caminho e segue na oficina dos fundos da própria casa, sem afastamento; na redenção com sucesso e na que falha, a Edilma reabre a Oficina Alencar sozinha, com a placa e o nome da cooperativa de volta, e a placa repintada em parte, a mesma repintura do caminho em que o Gus conta; no Ouro, o Almagre aparece no epílogo normalmente, sem a ideia de retorno, e o aceno dele (F128) é só um cumprimento | CJ3.06 | `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; entradas de 25/12/2026 00:20, 01:01, 05:56, 07:04, 08:01, 12:20 e 14:26 |
| V-PERDAO | perdoar ou rejeitar o Dante | CJ3.09, na boca da Caverna, logo depois dela, só na redenção com sucesso | perdoar; rejeitar; uma vez, sem volta | perdoar: Dragon Victory na luta 1 e, no Ouro com V-ALMAGRE = contar, a Oficina Alencar reaberta com o Almagre; rejeitar: o dragão olha e não vem, e, no Ouro com V-ALMAGRE = contar, o Almagre aparece no F128 sem voltar à oficina | CJ3.10 | `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; `docs/narrative/deep/dragon-victory-deep.md` § "§1. Codinome e linhagem"; entradas de 25/12/2026 08:01 e 14:26 |
| V-JANELA | resposta à negociação do Patch-Zero (F099) | CJ3.12, fim da Rede Distribuída | aceitar; recusar; negociar (terceira resposta, só com Knowledge alta) | aceitar: o Sterling cai mais rápido, a janela fica aberta e fica a dúvida sobre a restauração; recusar: luta mais difícil e a janela fecha; negociar: destrava o quebra-cabeça de compilação reversa do Locke Core; depois, um eco pequeno, sem ramo novo, com falas aprovadas em 01/01/2027, 20:50, em `docs/narrative/falas-dos-conjuntos.md`, conjunto 1 (CJ-AB23; entrada de 25/12/2026 15:50) | dentro da luta 1 | `docs/narrative/characters/patch-zero.md` § "Proposta 3: Negociação aparente (3º encontro, luta do Sterling na Cúpula, fim da Rede Distribuída)" |
| V-DIF | dificuldade | criação do save; depois só pode baixar; no Hardcore não muda | Fácil; Médio (padrão); Difícil; Hardcore (destravado ao terminar no Difícil) | o que a retomada de CJ3.13 restaura: tudo no Fácil, só a vida no Médio, nada no Difícil e no Hardcore; a oferta do Fácil não vale nas duas lutas finais (C-06) | não ramifica a história | `docs/design/mecanicas/modos-morte.md` § "§1. Os 4 modos (recap do canon fechado)"; `docs/narrative/arco-principal.md` § "Etapa 6: A revelação e a arena que vira floresta" |
| V-GRUPO | os quatro companheiros da última luta | CJ3.14 | quatro companheiros da party | quem fica fora das quatro vagas fica na porta, ao lado dos adultos, como na luta 1, sem jogar (entrada de 25/12/2026 01:01; CJ-CO14, respondido em 02/01/2027, 04:26) | CJ3.15 | `docs/narrative/arco-principal.md` § "Etapa 7: Cúpula, luta 2, Patch-Zero (chão de floresta)" |
| V-KNOW | Knowledge total, só em porcentagem; 100% é tudo que existe para descobrir | acumula o jogo inteiro e nunca cai (entrada de 25/12/2026 15:36); lida em CJ3.15 | abaixo de 50%; 50% ou mais; 75% ou mais | abre as saídas: leste sempre, norte com 50%, oeste com 75% e V-PADRAO; sem trava por categoria | CJ3.15 | `docs/narrative/diary/knowledge-gates.md` § "4. Gates dos 3 endings"; entradas de 24/12/2026 22:30 e 25/12/2026 00:05 |
| V-PADRAO | o padrão da saída oeste | CJ3.15, na borda da saída oeste | resolvido pelo jogador; não resolvido | a saída oeste só abre com 75% e o padrão (o que ele é, na área cifrada, `docs/_secret/decisoes-de-enigma.md`, seção 7); a resposta se desenha à parte, e o jogo nunca aponta para ela (GW-38; entrada de 25/12/2026 01:01) | CJ3.15 | `docs/narrative/environments/08-selve-profunda.md` § "7. Ganchos mecânicos" |
| V-SAIDA | saída escolhida, andando | CJ3.15 | leste (Bronze); norte (Prata); oeste (Ouro), entre as abertas | decide o final, e a selagem do Patch-Zero acompanha a saída | CJF.00 e CJP.1, em todos os finais | `docs/narrative/arco-principal.md` § "Endings: três variações knowledge-gated"; `docs/narrative/characters/patch-zero.md` § "Resultado por saída" |

Todos os ramos reconvergem (foldback). Ficam visíveis até os finais: V-DANTE, V-PERDAO, V-ALERTA, V-VINIL, V-KNOW, V-PADRAO e V-SAIDA (§5).

---

## 3. Nós do percurso

### Ato 1 (CJ1)

#### CJ1.01 Quarto do Gus: tutorial doméstico

- **Entrada:** início do jogo.
- **Acontece:** no apartamento Vance, o Gus refina o software do Tavus-Drive na mesa pequena do quarto e aprende os verbos scan e compilação nos próprios objetos, sem combate. O cenário planta um objeto antigo do Brunus.
- **Próximos:** CJ1.02.
- **Ref:** `docs/narrative/arco-principal.md` § "Setup"; `docs/design/gus-abertura.md` § "2. Beat 1: Tutorial (dia comum)"; entrada de 25/12/2026 01:00 (as duas bancadas).

#### CJ1.02 Sumiço do Brunus

- **Entrada:** CJ1.01.
- **Acontece:** o Gus vai à botica-laboratório do Brunus e a acha vazia, com sinais de partida apressada e sem violência (catalyst).
- **Próximos:** CJ1.03.
- **Ref:** `docs/narrative/arco-principal.md` § "Setup"; `docs/design/gus-abertura.md` § "3. Beat 2: A interrupção (sumiço)".

#### CJ1.03 Investigação na botica

- **Entrada:** CJ1.02.
- **Acontece:** o Gus investiga por lógica, com o scan, e acha um recado pessoal endereçado a ele.
- **Próximos:** CJ1.04.
- **Ref:** `docs/design/gus-abertura.md` § "4. Beat 3: A investigação".

#### CJ1.04 Gancho velado

- **Entrada:** CJ1.03.
- **Acontece:** o recado planta, sem nomear, a força antiga que persegue quem sabe demais.
- **Próximos:** CJ1.05.
- **Ref:** `docs/design/gus-abertura.md` § "5. Beat 4: O gancho velado".

- **Recado do Brunus (versão A, aprovada em 02/01/2027, 03:57):** o texto está em `docs/design/gus-abertura.md` §4, com a margem, o vaso e o gesto do Gus depois de ler (sem fala).

```text
Gus,
seu reagente tá no vidro. Deixe parado até amanhã, e só abra com a sua mãe do lado.
Vou passar um tempo longe. Explicar ia pedir três folhas, e eu só tenho esta.
Se alguém falar da força antiga perto de você, não pergunte nada. Escute, e depois vá pra casa.
A planta da janela bebe dia sim, dia não. Hoje eu já dei.
Brunus
```

- **Se examinar a margem:** "Na margem tem uma conta, feita com a folha virada. Ele fez três vezes. Deu diferente nas três."
- **Se examinar o vaso:** "A terra ainda está molhada."
- **Depois de ler:** (O Gus lê, vira a folha e lê de novo. Encosta o dedo na terra do vaso. Dobra o papel e põe no bolso.)

#### CJ1.05 Fecho da abertura

- **Entrada:** CJ1.04.
- **Acontece:** o Gus decide sair para investigar, sem trava de acesso. Há um beat curto e opcional com a Gargi, que pede que ele não vá, por cuidado com o Brunus.
- **Próximos:** CJ1.06.
- **Ref:** `docs/design/gus-abertura.md` § "6. Beat 5: O fecho (enxuto)"; `docs/narrative/arco-principal.md` § "Setup".

#### CJ1.05a Visita ao tio Yakov

- **Entrada:** Ato 1; a condição está respondida em 01/01/2027 (detalhe na área cifrada).
- **Posição:** respondida em 01/01/2027 (detalhe na área cifrada). O número do nó não fixa a ordem.
- **Acontece:** o Gus visita o tio Yakov e recebe dele uma carta do pai (decisão do líder de 30/12/2026). O detalhe é área cifrada, `docs/_secret/misterios.md`. Respondido em 01/01/2027 (detalhe na área cifrada).
- **Próximos:** não muda o tronco.
- **Ref:** `docs/narrative/misterios.md`, MI-04.

#### CJ1.06 Distritos Inferiores: os aparatos

- **Entrada:** CJ1.05; o Gus desce pela escada do Edifício Vance, com a volta sempre aberta.
- **Acontece:** os aparatos dos vizinhos agem como possuídos; aonde o scan e a triangulação levam é área cifrada, `docs/_secret/investigacao-da-abertura-solucao.md`. No caminho da primeira dungeon, um morador conta na rua a lenda do rádio que pega voz de fantasma, de que o Gus se lembra depois da fala do Faraday (decisão do líder de 30/12/2026). Ele se chama Zaqueu Candeia e lembra do que o Gus faz com a lenda dele (decisão do líder de 30/12/2026; `docs/design/mecanicas/pessoas-que-lembram.md` §5); a fala dele está aprovada em 01/01/2027 (roteiro 8).
- **Roteiro:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 8.
- **Próximos:** CJ1.07.
- **Ref:** `docs/design/gus-abertura.md` § "13.3. Espinha da missão (8 passos)" (passos 1 a 5) e §13.4; `docs/narrative/dialogos/chiado-e-fala-do-faraday.md` §1.

#### CJ1.06a A escola (Ato 1)

- **Entrada:** depois de CJ1.05, em dia de aula, até CJ2.00.
- **Acontece:** aula curta. Na saída, o jogador escolhe uma das três tardes: a oficina do Dante (CJ1.06b), o xadrez na praça ou a missão do bairro.
- **Próximos:** a tarde escolhida, e depois CJ2.00.
- **Ref:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiros 17 e 18; CJ-AB30.

#### CJ1.06b A tarde na oficina (Ato 1)

- **Entrada:** a tarde escolhida em CJ1.06a.
- **Acontece:** o Dante arruma um rádio, e o Gus passa as peças na ordem certa, que o jogador descobre sozinho. Quase sem fala. O Gus vai com o Dante na saída da escola, e a cena começa e termina na oficina. O enigma está na área cifrada.
- **Próximos:** volta ao nó em curso.
- **Ref:** roteiro 17 de `docs/narrative/roteiros-das-cenas-curtas.md`; exceção de enigmas da Periferia, com 4 (`docs/design/orcamento-de-conteudo.md`, §9, item 20).

#### CJ1.06c A Provinha (Ato 1)

- **Entrada:** depois da primeira tarde.
- **Acontece:** a prova do Ato 1. O enunciado e a resposta estão na área cifrada. Errar não tranca nada: a prova gêmea vem noutro dia.
- **Próximos:** volta ao nó em curso.
- **Ref:** roteiro 18 de `docs/narrative/roteiros-das-cenas-curtas.md`.

#### CJ1.07 Dutos Infernais: a fonte

- **Entrada:** CJ1.06; descida pela boca dos Dutos no Pátio de Sucata.
- **Acontece:** nos níveis de cima, um aparato da Era 1 ainda ligado num pilar menor; dentro dele, um ruído sem nome, primeiro sinal do Patch-Zero.
- **Próximos:** CJ1.08.
- **Ref:** `docs/design/gus-abertura.md` § "13.3. Espinha da missão (8 passos)" (passo 6).

#### CJ1.08 Cauã hostil e o puzzle a dois

- **Entrada:** CJ1.07.
- **Acontece:** o Cauã acha que o Gus causou o defeito, e os dois se atritam; depois desligam o aparato juntos, num puzzle de três sub-circuitos em que o Gus lê e o Cauã é a corrente.
- **Próximos:** CJ1.09.
- **Ref:** `docs/narrative/characters/caua-volt.md` § "Fase 1: recrutamento na abertura (Distritos Inferiores → Dutos Infernais)"; `docs/design/gus-abertura.md` § "13.5. O puzzle-clímax: roteamento de energia (Gus + Cauã)" e § "13.6. Introdução do Cauã (rivais → amigos)".

#### CJ1.09 Primeiro combate e entrada do Cauã

- **Entrada:** CJ1.08.
- **Acontece:** na saída, um autômato corrompido bloqueia um corredor, e o primeiro combate do jogo é cooperativo, Gus e Cauã. O Cauã entra na party como Companion #1 e reage mal à Subestação 7, sem explicar; o Ato 1 fecha.
- **Próximos:** CJ2.00.
- **Ref:** `docs/design/gus-abertura.md` § "13.3. Espinha da missão (8 passos)" (passo 8); `docs/narrative/characters/caua-volt.md` § "Fase 1: recrutamento na abertura (Distritos Inferiores → Dutos Infernais)"; `docs/narrative/arco-principal.md` § "Setup".

### Ato 2 (CJ2)

#### CJ2.00 O bilhete na cerca

- **Entrada:** CJ1.09 e a lista do Ato 1 completa: os encontros com o Faraday e o Volta feitos, com o artefato do Faraday pela metade e o do Volta mudo (CJX.13; trava de história, entradas de 25/12/2026 17:53 e 26/12/2026 08:35); ao sair pela boca dos Dutos. O Faraday fala sem o rádio do padre Landell, pelo chiado do app de rádio do Tavus-Drive, num sentido só, e o artefato dele solta a carta sozinho (entradas de 26/12/2026 15:09 e 30/12/2026; CJ-CO15).
- **Acontece:** preso na cerca do Pátio de Sucata, um envelope com o nome do Gus e só o selo da Sterling Corp: o vilão declara o Gus alvo pessoal, e o Cauã reage calado. O texto do bilhete é verbatim do líder e fica só no documento de referência.
- **Próximos:** CJ2.00a.
- **Ref:** `docs/narrative/arco-principal.md` § "Estrutura de três atos (visão alto nível)"; `docs/design/mundo-topologia.md` § "6.1 Encontros obrigatórios por ato: as travas de história (decisões do líder de 25/12/2026, entradas das 17:53 e 17:58)"; entradas de 24/12/2026 21:06 e 25/12/2026 17:53.

#### CJ2.00a O rádio do padre Landell

- **Entrada:** CJ2.00.
- **Acontece:** o rádio abre o Ato 2: o Gus acha o blueprint e as cinco peças e monta o rádio sobre o Tavus-Drive. Uma das cinco, a bobina, está no fim da primeira dungeon da Zona do Silêncio, como prêmio, e por isso a primeira visita à Zona fica mais fácil: as patrulhas mais fortes só chegam no arco da Linda (CJ2.LIN), e os enigmas ficam iguais (decisões do líder de 30/12/2026). Quando o rádio liga, fala primeiro o artefato a cujo lugar o jogador voltar primeiro (entrada de 25/12/2026 19:27). O Faraday, que já entregou a carta no Ato 1, no reencontro a confere na mão do jogador, como quem revisa um aparelho que voltou à oficina (decisão do líder de 30/12/2026); a cena não está escrita. Sem o rádio, nenhuma carta especial existe.
- **Cena curta, aberta:** a câmara do Faraday tem a cena do convite (`docs/narrative/roteiros-das-cenas-curtas.md`, cena 3). O envelope está na mesa desde o Ato 1; o nome só se lê numa visita depois do encontro com o Maxwell (CJX.13). O texto do convite está por aprovar.
- **Roteiro (Pythia):** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 6.
- **Roteiro (reencontro com o Faraday):** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 12.
- **Próximos:** CJ2.HUB.
- **Ref:** `docs/design/mecanicas/radio-padre-landell.md` § "3. Gate: obrigatório, abre o Ato 2" e § "7. O primeiro contato"; entradas de 25/12/2026 17:53 e 19:27.

#### CJ2.00b A escola fechada (Ato 2)

- **Entrada:** depois de CJ2.00a.
- **Acontece:** o prédio vazio e escuro, só visita. Sem fala e sem enigma. Detalhe na área cifrada.
- **Papel no portão da escola (texto, não é fala):** "AVISO. Por falta de energia no bairro, as aulas estão suspensas. A data da volta será avisada neste portão. A Direção." *EN:* "NOTICE. Because of power cuts in the neighborhood, classes are suspended. The return date will be posted on this gate. The Front Office."
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/_secret/roteiros-das-cenas-curtas.md`, seção f.

#### CJ2.HUB Ordem livre dos seis slots

- **Entrada:** CJ2.00a.
- **Acontece:** o jogador faz, na ordem que quiser, o retorno do Cauã e os cinco recrutamentos (Iara, Bento, Linda, Dante, Jaci); cada slot segue Ki, Sho, Ten e Ketsu e deixa uma perda sem volta. Os transversais CJX.01 a CJX.06 disparam por condição durante o hub, e as cenas por data CJX.10 a CJX.12, pelo calendário do jogo.
- **Variáveis:** V-ORDEM.
- **Cena curta, aberta:** a primeira costura da Inácia, da bolsa de 55 cartas (`docs/narrative/roteiros-das-cenas-curtas.md`, cena 4).
- **Próximos:** CJ2.CAU, CJ2.IAR, CJ2.BEN, CJ2.LIN, CJ2.DAN e CJ2.JAC, em qualquer ordem; no fim do Ato 2, CJ2.99.
- **Ref:** `docs/narrative/arco-principal.md` § "Estrutura de cada slot companion (Kishōtenketsu interno)" e § "Branching foldback: 5 pontos".

#### CJ2.CAU Retorno do Cauã aos Dutos

- **Entrada:** CJ2.HUB; não é recrutamento e não conta para o alarme do Dante (CJX.02).
- **Acontece:** disputa dos runners, a turma paciente do Cauã contra a radical, e laboratório da FIR que estuda a Matriz Ortodôntica do Gus; nos destroços da Subestação 7 o Cauã conta do irmão, e no clímax do arco recusa a liderança que o agitador anônimo da Sterling oferece. No caminho, todo jogador atravessa uma passarela curta sobre o vapor, e o Gus percebe que o cabo que o Cauã vai puxar é o errado: ouvir ou ignorar o aviso muda a luta (decisão do líder de 30/12/2026; `docs/design/mecanicas/aviso-do-gus.md` §2). Quando a turma radical parte para o ataque, só dá tempo de ir avisá-la ou de tirar os menores do túnel (decisão do líder de 30/12/2026); a cena não está escrita. Perda, nos dois casos: o Calixto morre no ataque da turma radical, e quem sobrou vai embora dos túneis.
- **Variáveis:** V-TUNEL.
- **Cena curta, aberta:** a segunda costura da Inácia, da bolsa de 89 cartas, que abre depois deste retorno (`docs/narrative/roteiros-das-cenas-curtas.md`, cena 4).
- **Próximos:** CJ2.HUB.
- **Ref:** `docs/narrative/arco-principal.md` § "Retorno de aprofundamento do Cauã (Dutos Infernais)"; `docs/narrative/characters/caua-volt.md` § "Mini-quest posterior (crise + reflexão)"; entrada de 25/12/2026 01:40.

#### CJ2.IAR Arco Iara (Setor Mirage)

- **Entrada:** CJ2.HUB.
- **Acontece:** a Iara sabota o festival do Cult Mirage patrocinado pela Sterling; no Ten, nas Catacumbas, o Sterling aparece por holograma, a primeira vez que o jogador vê o rosto dele. Depois do recrutamento, na segunda noite do festival, a Adila chama o Gus ao palco e pergunta pelo aparelho dele, enquanto a Iara trabalha nos bastidores (decisão do líder de 30/12/2026; `docs/design/mecanicas/cena-do-palco-do-festival.md`); a ala artista é libertada, a Adila desce do palco silenciada e há um encontro opcional do canal 3 com a Iara, que recusa (F127); perda: o Sérgio volta da reorientação mudado.
- **Variáveis:** V-IARA.
- **Próximos:** CJ2.HUB.
- **Ref:** `docs/narrative/arco-principal.md` § "Arco Iara (Setor Mirage)"; `docs/narrative/characters/iara-lumen.md` § "Mini-quest pós-recrutamento (crise + reflexão)"; `docs/narrative/characters/patch-zero.md` § "Proposta 4: Cooptação técnica de Iara (arco Iara, mini-quest pós-recrutamento, opcional, F127)".

#### CJ2.BEN Arco Bento (Catedrais de Neo-Sylvania)

- **Entrada:** CJ2.HUB.
- **Acontece:** a Ordem Recursiva racha sobre a parceria com a Sterling; no Ten vêm o eco dos mestres mortos na Catedral Menor de Atelaiá e a voz do Sterling por terminal, e no Ketsu o encontro do canal 3, que é o 1º ou o 2º conforme a ordem entre Bento e Jaci. Depois do recrutamento, a corrida à catedral perdida contra a expedição da Sterling; perda: a catedral é lacrada.
- **Variáveis:** V-ASMO (Sho); V-PZ1 (Ketsu).
- **Cena curta (detalhe na área cifrada).**
- **Próximos:** CJ2.HUB.
- **Ref:** `docs/narrative/arco-principal.md` § "Arco Bento (Catedrais de Neo-Sylvania)"; `docs/narrative/characters/bento-requiem.md` § "Mini-quest pós-recrutamento (crise + reflexão)"; `docs/narrative/characters/patch-zero.md` § "Proposta 1: Trégua falsa (arco Bento; 1º ou 2º encontro, conforme a ordem dos arcos)".

#### CJ2.LIN Arco Linda (Zona do Silêncio)

- **Entrada:** CJ2.HUB.
- **Acontece:** a mensagem cifrada das Cidades-Gêmeas revela que o protocolo de reabsorção da Sterling espalharia o surto, e no Ten vem o ponto #4. Para ler a mensagem, o rádio precisa de mais força do que a sala tem. No pátio das casas dos engenheiros há máquinas antigas que as oito famílias do bairro fizeram para repartir a luz das baterias entre as casas sem ninguém precisar falar, e a luz delas dá força ao rádio; quem não resolve busca as baterias a pé, de casa em casa, o que leva mais tempo e não tranca a história (decisão do líder de 30/12/2026). As máquinas só aparecem depois que o jogador já atravessou uma rua sem som. A regra e a solução são área cifrada, `docs/_secret/dungeons/zona-silencio-maquinas-solucao.md`. Nos dois ramos seguem a crise da Linda, a defesa da Zona e o treino com o Cauã que destrava o Eco do Cânion; perda: a fita da cidade caída se apaga.
- **Variáveis:** V-ALERTA (Ten); V-VINIL (na Zona, com a Mara Bento; momento sem dado).
- **Próximos:** CJ2.HUB; a antena do protocolo é a Tetra-Torre (CJ2.99).
- **Ref:** `docs/narrative/arco-principal.md` § "Arco Linda (Zona do Silêncio)"; `docs/narrative/characters/linda-siren.md` § "Mini-quest pós-recrutamento (crise + reflexão)".

#### CJ2.DAN Arco Dante (Periferia Industrial)

- **Entrada:** CJ2.HUB.
- **Acontece:** na emboscada da FIR que o Vorto encena, uma peça do aparelho do Gus se quebra de propósito e o Dante a conserta de graça; essa manutenção começa a instalar o rootkit, e a telemetria do Gus começa a ser espelhada para a Sterling sem o jogador saber. Depois do recrutamento, o Dante vai ao bunker da FIR, e o Gus pode ir junto; perda: a peça do aparelho que a Edilma, mãe do Dante, soldou. Ao abrir a peça na emboscada, o Dante vê a solda da mãe dele (decisão do líder de 01/01/2027, 16:53: "Dante vê a da mãe, Gus a da mãe (Recomendado)").
- **Fala do Dante na emboscada (CJ-CO13, respondido em 02/01/2027, 04:26):** Dante (põe duas peças do aparelho no pano e empurra uma para o lado): "Essa aqui já era. A outra dá pra consertar." *EN:* "This one's done for. The other one I can fix."
- **Variáveis:** V-BUNKER; V-HILARIO (sub-quest da Periferia, lida em CJ3.01).
- **Próximos:** CJ2.HUB; a entrada do Dante abre a contagem de CJX.02.
- **Ref:** `docs/narrative/arco-principal.md` § "Arco Dante (Periferia Industrial): arco do traidor"; `docs/narrative/characters/dante-grid.md` § "Hero's Journey mini (subvertida)" e § "Mini-quest pós-recrutamento (crise + reflexão)"; entrada de 25/12/2026 02:35.

#### CJ2.JAC Arco Jaci (vilarejo do Pelicano Branco)

- **Entrada:** CJ2.HUB.
- **Acontece:** a Jaci precisa de antídoto para um surto que a Sterling causou e escondeu; no Ten, no encontro do canal 3 (o 1º ou o 2º), o Patch-Zero propõe à Jaci parar o surto em troca de passar pelo vilarejo, e ela recusa; num segundo momento do arco, ele provoca o Gus (V-PZ2; entrada de 25/12/2026 15:52). Aceitar a provocação custa metade da bateria do Tavus-Drive, na hora, e recarrega no descanso (resposta de 01/01/2027, 22:03). Perda: o antídoto chega tarde para um ancião; depois do recrutamento, parte das sementes roubadas é recuperada numa base abandonada da Sterling, numa sub-quest opcional que não muda a contagem (quantas ficam depende só do final), e no arco dela a Jaci descobre que o médico que salvou o olho dela é o pai do Gus. Depois do arco, na Selve Profunda, o Gus nota que o barulho da floresta some, e o jogador escolhe entre a volta e o atalho (decisão do líder de 30/12/2026; `docs/design/mecanicas/aviso-do-gus.md` §3).
- **Variáveis:** V-PZ2.
- **Próximos:** CJ2.HUB.
- **Ref:** `docs/narrative/arco-principal.md` § "Arco Jaci (fronteira-Selve / vilarejo do Pelicano Branco)"; `docs/narrative/characters/jaci-proxy.md` § "Mini-quest pós-recrutamento (crise + reflexão)"; `docs/narrative/characters/patch-zero.md` § "Proposta 2: Provocação filosófica (arco Jaci; 1º ou 2º encontro, conforme a ordem dos arcos; a fala ao Gus vem num segundo momento do próprio arco)"; entrada de 25/12/2026 01:00 (a arena da Jaci é a Selve Sombria).

#### CJ2.99 Invasão da Tetra-Torre Janelarum

- **Entrada:** fim do Ato 2, qualquer que seja a ordem dos slots, com a lista do Ato 2 completa: os 13 Mestres do ato, o Cronovisor com o aparelho na mão e a parte 1 da busca da última carta (CJX.13, CJX.14 e CJX.09; trava de história, entrada de 25/12/2026 17:53).
- **Acontece:** o grupo entra nos andares escondidos da Tetra-Torre, a antena do protocolo de reabsorção, e sobe. No saguão, o Gus estranha a guarita vazia, e o jogador escolhe entre a escada e o elevador (decisão do líder de 30/12/2026; `docs/design/mecanicas/aviso-do-gus.md` §4).
- **Cena curta (detalhe na área cifrada).**
- **Próximos:** CJ3.01.
- **Ref:** `docs/narrative/arco-principal.md` § "Arco Linda (Zona do Silêncio)" e § "Estrutura de três atos (visão alto nível)".

### Transversais (CJX)

#### CJX.01 Primeira entrada do Patch-Zero no Diário (F051)

- **Entrada:** cedo no Ato 2, em qualquer ordem de slots.
- **Acontece:** uma entrada aparece no Diário do Gus sem que ninguém a escreva (canal 1).
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "Fios que atravessam o Ato 2"; `docs/narrative/characters/patch-zero.md` § "Canal 1: Texto no Diário do Gus".

#### CJX.02 Alarme do Dante

- **Entrada:** três recrutamentos depois da entrada do Dante ou o fim do último arco do Ato 2, o que vier primeiro; o retorno do Cauã não conta (entrada de 25/12/2026 01:01).
- **Posição:** depende de V-ORDEM.
- **Acontece:** a Cena 4 ("Force Push") dispara sozinha; a telemetria chega a 100%, os stats do Gus passam a flutuar no Diário, em "Diagnóstico de Hardware", e o Gus culpa o Patch-Zero. No Diário, essa culpa é palpite dele e aparece escrita como palpite, porque o Diário não mente (decisão do líder de 30/12/2026; `docs/design/pillars.md`, Pilar 1, "Quem pode mentir"). Os sinais de ambiente do Dante (atraso nas manutenções, terminal espelhado) começam aqui.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "Foreshadow Dante: timing detalhado" e § "Mecânica de foreshadow"; `docs/narrative/characters/dante-grid.md` § "Mini-quest pós-recrutamento (crise + reflexão)"; `sinopse.md` § "§12. Arco principal (síntese)".

#### CJX.03 Sinais tardios do Ato 2

- **Entrada:** perto do fim do Ato 2.
- **Acontece:** o Dante escreve com as manias do Gus, e o Bento nota que a letra não é a dele; entre as entradas do Diário que ninguém escreveu, uma é do Dante, reconhecível só relendo depois da Caverna, por um sinal que está nela desde o primeiro dia (decisão do líder de 30/12/2026). Uma entrada tardia do Patch-Zero fala de alguém perto do Gus (o arco marca "Após 75%").
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "Mecânica de foreshadow" e § "Fios que atravessam o Ato 2".

#### CJX.04 Visita à casa dos Vance

- **Entrada:** uma noite no Ato 2; momento decidido em 02/01/2027, 03:57 (detalhe na área cifrada).
- **Acontece:** a casa recebe uma visita sem dano. Detalhe na área cifrada.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "Fios que atravessam o Ato 2".

#### CJX.05 Fios contínuos do Ato 2

- **Entrada:** todo o Ato 2.
- **Acontece:** rastros do Brunus em cada região, até a masmorra final; "deprecar" lido como jargão de escritório; pichações de Polis-Vermelha no caminho normal; o Sérgio de volta da reorientação; a investigação em três peças da morte do pai do Dante, com a terceira só no nível Ouro de Knowledge.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "Fios que atravessam o Ato 2".

#### CJX.06 Seu Bertoldo: semente e revelação

- **Entrada:** a semente vem desde os primeiros minutos; a revelação, quando a party já conhece por qualquer fonte a figura da camada gnóstica e volta ao banco da Praça da Compilação (entrada de 25/12/2026 01:01).
- **Posição:** a revelação não tem ato fixo; o gatilho é de conhecimento.
- **Acontece:** o Seu Bertoldo planta o fio único da camada gnóstica e, na revelação, diz de quem descende, com prova pelo aparelho só se ele estiver montado. Nenhuma flag de progressão depende disso; a cena tem duas versões, com e sem o aparelho.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "Fios que atravessam o Ato 2"; `docs/narrative/characters/bertoldo-platao.md` § "3. A revelação no final" e § "8. As duas versões da cena".

#### CJX.07 Trecho sem humor

- **Entrada:** logo depois da traição (CJ3.01), em todos os ramos.
- **Posição:** o fim do trecho: sem dado.
- **Acontece:** por um trecho inteiro o jogo fica sem humor, e a primeira piada que volta vem de um companheiro, não do Gus.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 1: Catedrais de Silício, mini-boss Dante".

#### CJX.08 Revelações do Ato 3 fora das lutas

- **Entrada:** Ato 3; momento sem dado.
- **Acontece:** um documento do caminho normal faz o jogador reler "deprecar", e o nível Ouro de Knowledge ganha a lista completa; o catálogo de crianças da empresa mostra a capa e a página do Dante no caminho normal e todas as páginas no nível Ouro de Knowledge. Chega a resposta sobre a visita à casa dos Vance (CJX.04; detalhe na área cifrada). No nível Ouro de Knowledge, e com a permissão da Jaci, o jogador lê a página 156 do diário da Lia, a última que ela escreveu, e sabe por que ela resistiu mais tempo no surto (decisão do líder de 30/12/2026); a página e a cena da permissão não estão escritas (CJ-AB36).
- **Cena curta (detalhe na área cifrada).**
- **Roteiro:** detalhe na área cifrada.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/arco-principal.md` § "O que o Ato 3 revela fora das lutas"; entrada de 25/12/2026 01:00 (o catálogo); `docs/narrative/misterios.md`, MI-37 (a Lia).

#### CJX.09 Orador da praça (Vitório Cardoso)

- **Entrada:** na busca da última carta, a missão do Helion Tusk, quando a party ouve o Vitório Cardoso discursar na Praça da Compilação, no Dia do Tomo; o discurso se repete até ser ouvido (entrada de 25/12/2026 19:27).
- **Acontece:** o Vitório Cardoso é antagonista só desta busca, fora do arco principal e dos seis slots (entrada de 25/12/2026 15:50). A busca é obrigatória, em duas partes: a parte 1, do discurso até achar o Tusk dormindo na Montadora, conta para a lista do Ato 2; a parte 2, o encaixe dos vinte nós e a carta 21, para a do Ato 3 (entrada de 25/12/2026 17:53). Quem recusa volta ao caminho comum e pode retomar (entrada de 25/12/2026 17:58), e o bloqueio do Cardoso nunca tira acesso ao que um ato exige (entrada de 25/12/2026 19:41). No fim da parte 1, na linha dos robôs "Mãos", que o orador acusa de tirar o trabalho das pessoas, o jogador vê um robô salvar quem trabalha ali (decisão do líder de 30/12/2026); a cena não está escrita. O destino dele: "Vai embora para outra cidade" (decisão do líder de 01/01/2027, 16:30); um morador conta que ele partiu com o mesmo discurso, e a fala pede roteiro (falta o roteiro, GW-43).
- **Cena curta, aberta:** a partida do Cardoso, contada pela Vanda do Café, no fim da busca (`docs/narrative/roteiros-das-cenas-curtas.md`, cena 2).
- **Roteiro:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 10.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/design/roster-analogos/21-helion-tusk.md` § "O antagonista Vitório Cardoso: exilado de Polis-Vermelha, espelho invertido do Tusk" e § "Fluxo da missão (beat a beat)"; `CHARS.md` § "3. Antagonistas".

#### CJX.10 Dia do Tomo (13 de março)

- **Entrada:** quando o calendário do jogo chega a 13 de março (entradas de 25/12/2026 07:05 e 15:52).
- **Acontece:** cena por data, na versão curta ou completa conforme o companheiro já tenha entrado; quem decide a versão é a Linda (resposta do líder de 01/01/2027, 18:24). O roteiro e as falas das duas versões estão aprovados em 01/01/2027 (roteiro 13). A atividade jogável do dia fica: o Gus pode levar um problema técnico à praça e, conforme o problema e a resposta da Pilha, ganha um token raro (entrada de 25/12/2026 06:39).
- **Roteiro:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 13.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/tradicoes-cultura.md` § "2. Dia do Tomo (13 março)"; `docs/narrative/timeline.md` § "Calendário in-world".

#### CJX.11 Vigília Neo-Sylvania (21 de março)

- **Entrada:** quando o calendário do jogo chega a 21 de março, o equinócio de outono (entrada de 25/12/2026 15:52).
- **Acontece:** cena por data, completa se o Bento já entrou na party e curta se ainda não; o roteiro e as falas das duas versões estão aprovados em 01/01/2027 (roteiro 14).
- **Roteiro:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 14.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/tradicoes-cultura.md` § "3. Vigília Neo-Sylvania (21 março, equinócio outono)"; `docs/narrative/timeline.md` § "Calendário in-world".

#### CJX.12 Dia das Sementes (22 de junho)

- **Entrada:** quando o calendário do jogo chega a 22 de junho, o solstício de inverno (entrada de 25/12/2026 15:52).
- **Acontece:** cena por data, completa se a Jaci já entrou na party e curta se ainda não; o roteiro e as falas das duas versões estão aprovados em 01/01/2027 (roteiro 15).
- **Roteiro:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 15.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/tradicoes-cultura.md` § "4. Dia das Sementes (22 junho, solstício inverno)"; `docs/narrative/timeline.md` § "Calendário in-world".

#### CJX.13 Os Mestres do Codex e a lista do ato

- **Entrada:** o interior do Mestre achado e a prova resolvida; com o rádio presente, a partir de CJ2.00a.
- **Acontece:** o Ato 1 termina com o artefato do Faraday pela metade e o do Volta mudo (entradas de 25/12/2026 17:53 e 26/12/2026 08:35); o Faraday fala sem o rádio do padre Landell, pelo chiado do app de rádio do Tavus-Drive, num sentido só, e o artefato se abre sozinho e solta a carta, sem ninguém aparecer (entradas de 26/12/2026 15:09 e 30/12/2026; CJ-CO15). É a única exceção: com os outros Mestres, é com o rádio que o eco entrega a carta. Cada Mestre conta para a lista do ato dele: 2 no Ato 1, 13 no Ato 2 e 5 no Ato 3 (entrada de 25/12/2026 17:53). O Diário lista os nomes já ouvidos, sem lugar nem dica; nenhuma porta fecha. O jogador acha cada Mestre por pistas no mundo e pode pedir ajuda em três degraus aos moradores (entradas de 25/12/2026 18:27, 21:24, 21:28 e 22:32).
- **Cena curta, aberta:** o morador que rasgou o mural da praça dos Ferrovelhos (`docs/narrative/roteiros-das-cenas-curtas.md`, cena 1). Também no Ato 2: a leitura do convite do Faraday, depois do encontro com o Maxwell (cena 3).
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/design/mundo-topologia.md` § "6.1 Encontros obrigatórios por ato: as travas de história (decisões do líder de 25/12/2026, entradas das 17:53 e 17:58)" e § "6.2 Como o jogador acha os Mestres (decisões do líder de 25/12/2026, entradas das 18:27, 21:24, 21:28 e 22:32)"; `docs/design/technomagik.md` § "Tavus-Eco (canon aprovado 2026-07-12)".

#### CJX.14 O Cronovisor

- **Entrada:** Ato 2, depois do rádio (CJ2.00a).
- **Acontece:** o Joaquim troca a placa Lemon-Gama por três peças de rádio antigo, achadas nas vielas da Periferia, e a entrega no apartamento do Gus; a tela é o tubo de uma TV velha dos Ferrovelhos, que o Gus adapta (decisões do líder de 30/12/2026). Ter o aparelho na mão conta para a lista do Ato 2, e ver as cenas segue opcional; a narrativa não conta com o que o Cronovisor mostra (entrada de 25/12/2026 17:53).
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/design/mecanicas/cronovisor.md` § "1. O que ele é, e por que existe" e § "5. A cadeia da encomenda, em seis beats"; entrada de 25/12/2026 17:53.

#### CJX.15 A Biblioteca Cintilante

- **Entrada:** um andar por ato (entrada de 25/12/2026 19:54). O primeiro já está reaberto no Ato 1, e um boato leva até lá (entrada de 25/12/2026 21:28); o segundo abre no Ato 2, com a primeira parte do arquivo da Ordem que o rádio traz, depois de CJ2.00a, em qualquer ordem de arcos (30/12/2026, 22:11; entrada de 25/12/2026 21:24); o terceiro abre no Ato 3, na última preparação, antes da subida (CJ3.10; entrada de 25/12/2026 21:32).
- **Posição (respondido em 30/12/2026, 22:11, CJ-AB35):** primeiro andar, no Ato 1, depois do boato da Vanda do Café, na Praça da Compilação; segundo andar, no Ato 2, depois de CJ2.00a, com a primeira parte do arquivo que o rádio traz; terceiro andar, na última preparação do Ato 3 (CJ3.10).
- **Acontece:** na Selve Profunda, debaixo da terra, o jogador lê os livros das estantes, que vão do que todos conhecem ao que poucos puderam ler: 21 no primeiro andar, 8 no segundo e 5 no terceiro (decisões do líder de 30/12/2026). Eles trazem mistérios, mapas, receitas, famílias e contos antigos; os contos abrem na versão leve ou na original forte, conforme a trava dos pais. Nenhum livro traz resposta de enigma (GW-38). Os detalhes dos 21 livros do primeiro andar estão decididos, e os textos dos livros não estão escritos.
- **Próximos:** volta ao nó em curso.
- **Ref:** `docs/narrative/biblioteca-cintilante.md` § "2. Os três andares"; `docs/design/mundo-topologia.md` § 4.2; `docs/narrative/misterios.md`, MI-31, MI-51 a MI-53, MI-89 e MI-96.

### Ato 3 (CJ3)

#### CJ3.01 Reveal do Dante e mini-boss

- **Entrada:** CJ2.99.
- **Acontece:** na entrada das Catedrais de Silício o Dante se oferece para o hack, e a mão modular dele opera em padrão Sterling; o Patch-Zero confirma no Diário, em tempo real. No mini-boss, o Gus desinstala o rootkit em três turnos enquanto a party cobre, e ao fim vem o ponto #5. Depois da revelação, dois lugares já vistos mudam de sentido, sem ninguém comentar: a antena do quintal dos Penkin era a escuta que vigiava o Gus, e o trecho da Área faraday em que todo aparelho se apaga era o único lugar em que ninguém o escutava (decisões do líder de 30/12/2026).
- **Variáveis:** V-DANTE (insumos: Knowledge alta; V-HILARIO).
- **Estado (02/01/2027, 04:24):** cena e lugar decididos; detalhe na área cifrada.
- **Próximos:** CJ3.02a, CJ3.02b ou CJ3.02c; em todos, CJX.07 e, depois, CJ3.03.
- **Ref:** `docs/narrative/arco-principal.md` § "Cena de reveal" e § "Etapa 1: Catedrais de Silício, mini-boss Dante"; `docs/narrative/characters/dante-grid.md` § "Branching point #5: destino do Dante".

#### CJ3.01a O reduto do Dante depois da traição

- **Entrada:** depois de CJ3.03 (a noite do Gus), na manhã seguinte, em todos os ramos.
- **Posição:** depois da noite do Gus, na manhã seguinte, e antes da cena do Almagre (CJ3.04). Decidido pelo líder em 01/01/2027, 18:04 (CJ-AB34).
- **Acontece:** o grupo volta ao reduto do Dante, nos Ferrovelhos, que o jogador conheceu como casa de amigo, e acha as provas do que ele fazia (decisão do líder de 26/12/2026, entrada das 13:54). Entre elas há um papel da empresa que mostra que o doutor do aparelho do Gus foi afastado para o Gus precisar do Dante; o papel não diz onde o doutor está (decisão do líder de 30/12/2026). O porquê do Dante não entra aqui: a ameaça à mãe só se revela na Caverna (CJ3.08 ou CJ3.16). A cena e o texto do papel não estão escritos.
- **Próximos:** CJ3.04, com V-ALMAGRE = contar; CJ3.06, com V-ALMAGRE = calar.
- **Roteiro:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 7.
- **Ref:** `docs/design/mundo-topologia.md` §4, item 5, e § "13.2 O lugar que muda de sentido"; `docs/narrative/misterios.md`, MI-59.

#### CJ3.02a Captura

- **Entrada:** V-DANTE = capturar.
- **Acontece:** o Dante fica incapacitado e é dado como morto, sem corpo; o Sterling o sabota à distância, a FIR o dá como morto em custódia, e quando chega a notícia o Bento faz o ritual sem o corpo. A Edilma, levada à Caverna, só sai depois do clímax (CJ3.16).
- **Próximos:** CJ3.03.
- **Ref:** `docs/narrative/characters/dante-grid.md` § "Branching point #5: destino do Dante"; `docs/narrative/arco-principal.md` § "Etapa 1: Catedrais de Silício, mini-boss Dante".

#### CJ3.02b Redenção com sucesso

- **Entrada:** V-DANTE = redenção, com o mini-puzzle de re-hacking resolvido.
- **Acontece:** o Dante volta como aliado até a Caverna (CJ3.08) e ajuda em pelo menos três combates.
- **Próximos:** CJ3.03; depois do ritual (CJ3.07), CJ3.08.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 1: Catedrais de Silício, mini-boss Dante"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico".

#### CJ3.02c Redenção com falha

- **Entrada:** V-DANTE = redenção, com o mini-puzzle de re-hacking falhado.
- **Acontece:** o Dante morre tentando. A Edilma só sai da Caverna depois do clímax, com a chave que ele deixou na bancada da Oficina Alencar antes do reveal (CJ3.16).
- **Próximos:** CJ3.03.
- **Ref:** `docs/narrative/characters/dante-grid.md` § "Branching point #5: destino do Dante"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico".

#### CJ3.03 A noite do Gus

- **Entrada:** logo depois de CJ3.01 e do ramo de V-DANTE, em todos os ramos, antes da masmorra final (entrada de 25/12/2026 01:01).
- **Acontece:** cena solo do Gus, à noite, no apartamento da família Vance, sem combate, sem o cordão e sem a escolha de perdão; sem fala, o Gus desmonta a peça do aparelho na mesa do quarto e acha a solda que não é do Dante, a da Gargi, a mãe dele, intacta sob o conserto do Dante (entrada de 25/12/2026 15:41; decisão do líder de 01/01/2027, 16:53: "Dante vê a da mãe, Gus a da mãe (Recomendado)").
- **Próximos:** CJ3.01a, na manhã seguinte, em todos os ramos; depois, CJ3.04, com V-ALMAGRE = contar; CJ3.06, com V-ALMAGRE = calar.
- **Ref:** `docs/narrative/arco-principal.md` § "Caverna dos Perdidos (sem número: na redenção bem-sucedida, antes da luta do Sterling; nos outros caminhos, depois do clímax)"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; entradas de 24/12/2026 22:30 e 23:24 e de 25/12/2026 06:39 e 15:41.

#### CJ3.04 Cena do Almagre

- **Entrada:** V-ALMAGRE = contar, quando o Gus volta à casa do Almagre depois de CJ3.01a. Com V-ALMAGRE = calar, a cena não existe.
- **Acontece:** na casa do Almagre, o Gus conta a traição; o Almagre se cala, agradece e fecha a porta da oficina dos fundos.
- **Variáveis:** V-ALMAGRE.
- **Próximos:** CJ3.05.
- **Ref:** `docs/narrative/environments/06-periferia.md` § "Padim Tércio Almagre, 58, religioso confiante em Dante (a tragédia silenciosa)"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; entradas de 25/12/2026 00:20 e 01:01.

#### CJ3.05 Os três dias do Almagre

- **Entrada:** V-ALMAGRE = contar, depois de CJ3.04. Com V-ALMAGRE = calar, a cena não existe, e o Almagre não lê o diário do Dante.
- **Acontece:** na Oficina Alencar, o Almagre lê o diário privado do Dante, que o Mateus Penkin trouxe da Periferia, e o diário confirma o aliciamento do Dante pelo Vorto (payoff do F022); ali ele se isola por três dias, numa cena de avanço rápido que não se pula, e os três dias correm enquanto o grupo segue. Depois dos três dias ele some por uma semana, pelo resto do Ato 3, e a volta aparece em CJF.00.
- **Variáveis:** V-ALMAGRE.
- **Próximos:** CJ3.06.
- **Ref:** `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; entradas de 25/12/2026 01:01 e 05:56.

#### CJ3.05a A volta às aulas (Ato 3)

- **Entrada:** depois de CJ3.01a, ou de CJ3.05 se o Gus contou ao Almagre; antes de CJ3.06.
- **Acontece:** as aulas voltam. A prova e a cena da volta estão na área cifrada.
- **Papel no portão, colado por cima do outro:** "A LUZ VOLTOU. AULA AMANHÃ. Tragam caneta." *EN:* "THE POWER'S BACK. CLASS TOMORROW. Bring a pen."
- **Vizinho dos Distritos, antes da aula:** Vizinho (com a porta da geladeira aberta, olhando a luzinha): "Voltou ontem à noite, de uma vez. A geladeira deu um tranco que eu achei que era ladrão, meu." *EN:* (with the fridge door open, looking at the little light): "Came back last night, all at once. Fridge gave such a wicked jolt I thought we had a burglar."
- **Próximos:** CJ3.06.
- **Ref:** `docs/_secret/roteiros-das-cenas-curtas.md`, seção f.

#### CJ3.06 Masmorra final

- **Entrada:** CJ3.05, com os três dias do Almagre ainda correndo, quando V-ALMAGRE = contar; CJ3.01a, quando V-ALMAGRE = calar; a cadeia de missões é a única trava de acesso do jogo (C-02), e as listas por ato são travas de história (CJX.13).
- **Acontece:** cadeia de missões no coração da Selve Profunda, fim da viagem; uma parada é a masmorra de oito níveis sob o Subsolo do Edifício Vance, pelo alçapão sob o tapete da bancada pesada, no próprio subsolo, e outra é a Biblioteca Cintilante, aonde o grupo leva o disco de ouro (CJX.15). O motivo da fuga do Brunus se revela aqui, e o Brunus reaparece no Ato 3 em todos os caminhos; o desfecho da cadeia fica fora deste índice.
- **Cena curta (detalhe na área cifrada).**
- **Roteiro:** detalhe na área cifrada.
- **Próximos:** CJ3.07.
- **Ordem da Kola (decisão do líder, 30/12/2026: "O Brunus reaparece antes, e o Tusk vem atrás dele (Recomendado)"):** o Brunus reaparece antes do passo 2 do traje (`docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md` §3), e o Tusk vem atrás dele. A cadeia de missões segue na mesma ordem.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 2: Masmorra final, no coração da Selve Profunda"; `docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md` § "3. Cadeia de missão (beat sheet estrutural)"; `docs/design/dungeons/subsolo-vance-disco-de-ouro.md` § "2. Conceito".

#### CJ3.07 Ritual do Núcleo Kernbrot

- **Entrada:** CJ3.06.
- **Acontece:** evento, não masmorra, no Núcleo Kernbrot Interno: clímax do arco Jaci, que cura a Selve e não decide o final. Estão no ritual a Jaci, a Mariana, o Gus e a Linda, cada um com o papel que os textos já dão, e o resto do grupo, sem papel no ritual (entrada de 25/12/2026 01:01). Cada uma das três trilhas da floresta começa numa pedra com um desenho antigo, que depois brota na saída correspondente da arena (CJ3.15).
- **Próximos:** CJ3.08 na redenção com sucesso; CJ3.10 nos outros ramos.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 3: O ritual do Núcleo Kernbrot"; `docs/narrative/environments/08-selve-profunda.md` § "2.5 Núcleo Kernbrot Interno".

#### CJ3.08 Caverna dos Perdidos (redenção com sucesso)

- **Entrada:** V-DANTE = redenção com sucesso; logo depois de CJ3.07 e antes da última preparação, CJ3.10 (entrada de 25/12/2026 01:01).
- **Acontece:** na Caverna, na Selve Sombria, o Dante entrega ao Gus a chave da cela; o tiro do Vorto era para o Gus, e o Dante se põe na frente. Morte em cena e sem discurso: no chão, ele diz as cinco falas, frases curtas com silêncios longos, e o cordão de 89 nós passa ao Gus uma vez só, junto da última, e a caverna desaba com o corpo. A Edilma sai com o Gus, e o jogador descobre a terceira camada do Dante, a ameaça à mãe. O trecho de raízes grossas a nordeste do pântano, por onde o jogador já passou, era o teto da cela (decisão do líder de 30/12/2026).
- **Estado (02/01/2027, 04:24):** cena decidida; detalhe na área cifrada.
- **Próximos:** CJ3.09.
- **Ref:** `docs/narrative/arco-principal.md` § "Caverna dos Perdidos (sem número: na redenção bem-sucedida, antes da luta do Sterling; nos outros caminhos, depois do clímax)"; `docs/narrative/characters/dante-grid.md` § "Terceira camada (só na Caverna)"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; entradas de 25/12/2026 07:05 e 08:01.

#### CJ3.09 Perdoar ou rejeitar

- **Entrada:** CJ3.08; só a redenção com sucesso tem a escolha, porque ela vem com o cordão que o Dante entrega ao morrer (entrada de 25/12/2026 01:01).
- **Acontece:** na boca da Caverna, com a Edilma já livre e o cordão no pulso, o Gus escolhe perdoar ou rejeitar o Dante, uma vez e sem volta; o perdão é pré-condição do Dragon Victory.
- **Variáveis:** V-PERDAO.
- **Próximos:** CJ3.10.
- **Ref:** `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; `docs/narrative/arco-principal.md` § "Caverna dos Perdidos (sem número: na redenção bem-sucedida, antes da luta do Sterling; nos outros caminhos, depois do clímax)".

#### CJ3.10 Última preparação

- **Entrada:** CJ3.07, ou CJ3.09 na redenção com sucesso.
- **Acontece:** a última preparação fica no coração da floresta, antes da subida. O Núcleo segue aberto no Ato 3 até a subida sem volta, e o jogo avisa antes dela (entrada de 25/12/2026 17:58); o aviso, como texto de tela (resposta de 01/01/2027, 22:03, "Esse texto (Recomendado)"), é este. PT: "Depois daqui, não dá pra voltar até acabar. Se ainda falta alguma coisa na cidade, a hora é agora." [Subir] [Ainda não]. EN: "Past this point, you can't go back till it's over. If there's anything left to do in the city, now's the time." [Go up] [Not yet]. Aqui toca a última das 21 conversas do grupo, com todos os que estão nele (decisão do líder de 30/12/2026; `docs/narrative/vozes-party.md`, "As 21 conversas do grupo"); as falas não estão escritas.
- **Próximos:** CJ3.11.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 4: Subida pelas drenagens".

#### CJ3.11 Subida pelas drenagens

- **Entrada:** CJ3.10, com a lista do Ato 3 completa: os cinco Mestres do Núcleo e a parte 2 da busca da última carta (CJX.13 e CJX.09; trava de história, entrada de 25/12/2026 17:53).
- **Acontece:** o grupo sobe pelas drenagens e sai debaixo da Cúpula, pelo caminho que o Patch-Zero fez na fuga, ao contrário. Não há volta até a luta acabar; depois o trecho vira atalho permanente.
- **Próximos:** CJ3.12.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 4: Subida pelas drenagens".

#### CJ3.12 Luta 1: Sterling (chão de cidade)

- **Entrada:** CJ3.11.
- **Acontece:** a Rede Distribuída cai primeiro; no fim dela vem o 3º encontro do canal 3 (F099), depois o apagão e a restauração, e o Locke Core exposto pede decodificação, não dano bruto. Com V-PERDAO = perdoar, o fogo do Dragon Victory sai quando o Gus termina de decifrar a fechadura, e nos outros caminhos o dragão olha e não vem; o Sterling cai sem fala dramática e parece morrer, e o texto do narrador que deixa a morte ambígua é a própria palavra "deprecado" na tela (CJ3.13), sem frase nova (entrada de 25/12/2026 01:01). A queda é a mesma em todos os caminhos: a luta decide a luta, e a saída decide o mundo (entrada de 25/12/2026 15:36). Os adultos chegam por cima, pela cidade, e ficam na borda segurando a porta, sem tocar nos vilões (entrada de 25/12/2026 15:41); fora do Dragon Victory, são os das famílias do grupo que o jogador já conheceu, sem o Pyotor (decisão do líder de 30/12/2026), e os nomes não estão escolhidos (CJ-AB26). O Pyotor não segura a porta com eles: aparece à parte, em visita discreta que só o grupo vê, e a cena mostra por que ele está separado (entrada de 25/12/2026 06:39 e decisão do líder de 30/12/2026); a cena não está escrita. Os proxies da Rede Distribuída que ninguém desliga drenam a bateria dos aparelhos do grupo, e a Knowledge nunca cai (decisão do líder de 30/12/2026; entrada de 25/12/2026 15:36).
- **Variáveis:** V-JANELA (com eco pequeno depois, com falas aprovadas em 01/01/2027, 20:50, CJ-AB23); V-PERDAO; V-PZ2 (bônus no diálogo final com o Sterling, se recusou).
- **Cena curta (detalhe na área cifrada).**
- **Adultos da porta:** o Yakov, a Gargi e a Inácia (CJ-AB26, respondido em 01/01/2027, 17:27).
- **Porta, fora e dentro do dragão (CJ-AB26; fechado em 01/01/2027, 17:27, e em 02/01/2027, 04:26):** fora do Dragon Victory, seguram a porta a Gargi, a Inácia e o Yakov, e o Pyotor aparece à parte. Quando o dragão aparece, o Pyotor e o Brunus também chegam à porta. Texto: "O Pyotor e o Brunus chegaram à porta. Com a Gargi, a Inácia e o Yakov, são cinco. Estão todos de costas para cá." *EN:* "Pyotor and Brunus made it to the door. With Gargi, Inácia, and Yakov, that makes five. They've all got their backs to us."
- **Roteiro:** `docs/narrative/roteiros-das-cenas-curtas.md`, roteiro 5.
- **Roteiro:** detalhe na área cifrada.
- **Próximos:** CJ3.13.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 5: Cúpula, luta 1, Sterling (chão de cidade)"; `docs/narrative/characters/sterling-locke.md` § "A luta do Sterling: a primeira das duas lutas seguidas da Cúpula"; `docs/narrative/characters/brunus-vetorial.md` § "Arco no clímax (Dragon Victory), exclusivo do branch do perdão a Dante"; `docs/narrative/deep/dragon-victory-deep.md` § "§1. Codinome e linhagem".

#### CJ3.13 Revelação e arena que vira floresta

- **Entrada:** CJ3.12.
- **Acontece:** o jogador descobre que o Patch-Zero restaurou o Sterling, pelo comportamento e pela palavra "deprecado" na tela; há ponto de retomada, e a arena vira floresta. O que a retomada restaura depende de V-DIF.
- **Variáveis:** V-DIF.
- **Próximos:** CJ3.14.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 6: A revelação e a arena que vira floresta".

#### CJ3.14 Luta 2: Patch-Zero (chão de floresta)

- **Entrada:** CJ3.13.
- **Acontece:** última luta do jogo, do Gus e de quatro companheiros escolhidos, de 13 a 21 rodadas; quem fica fora das quatro vagas fica na porta, ao lado dos adultos, sem jogar, e os adultos seguram a porta, sem tocar nos vilões (entrada de 25/12/2026 15:41; CJ-CO14); quem perde volta ao começo desta luta, e o Patch-Zero bloqueia a carta de prever. Fecha com a selagem em três etapas: o Patch-Zero fica selado, não destruído.
- **Variáveis:** V-GRUPO.
- **Próximos:** CJ3.15.
- **Ref:** `docs/narrative/arco-principal.md` § "Etapa 7: Cúpula, luta 2, Patch-Zero (chão de floresta)"; `docs/narrative/characters/patch-zero.md` § "A última luta e a selagem".

#### CJ3.15 Saídas da arena

- **Entrada:** CJ3.14.
- **Acontece:** na arena que virou floresta aparecem três saídas, cada uma com a cara de uma rota e com o desenho da pedra da trilha dela, e ficam fechadas as que a Knowledge não abriu; uma saída fechada é porta de final, não área. O jogador sai andando por uma, e a saída manda no final e na selagem.
- **Variáveis:** V-KNOW; V-PADRAO; V-SAIDA.
- **Próximos:** CJ3.16 na captura e na redenção com falha; na redenção com sucesso, direto a CJF.BR, CJF.PR ou CJF.OU, conforme V-SAIDA.
- **Ref:** `docs/narrative/arco-principal.md` § "Endings: três variações knowledge-gated"; `docs/narrative/diary/knowledge-gates.md` § "4. Gates dos 3 endings"; `docs/narrative/environments/08-selve-profunda.md` § "7. Ganchos mecânicos".

#### CJ3.16 Caverna depois do clímax (captura e falha)

- **Entrada:** V-DANTE = capturar ou redenção com falha; logo depois de CJ3.15 e antes da cena do final (entrada de 25/12/2026 01:01).
- **Acontece:** o grupo vai à Caverna e solta a Edilma com a chave que o Dante deixou na bancada da Oficina Alencar, prova de que ele planejava soltá-la; o Gus conta a ela o que houve com o filho. As raízes grossas a nordeste do pântano, já atravessadas antes, eram o teto da cela (decisão do líder de 30/12/2026).
- **Próximos:** CJF.BR, CJF.PR ou CJF.OU, conforme V-SAIDA.
- **Ref:** `docs/narrative/characters/dante-grid.md` § "Branching point #5: destino do Dante"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico".

### Finais e pós-créditos (CJF, CJP)

#### CJF.00 Retorno pós-clímax

- **Entrada:** depois da cena do final (CJF.BR, CJF.PR ou CJF.OU), em todos os finais (entrada de 25/12/2026 01:01).
- **Acontece:** o Gus acompanha a Jaci ao vilarejo do Pelicano Branco, a Mariana ata o cordão de 89 nós no pulso da Jaci, e uma foto antiga mostra que a conta era carinho; depois o Gus volta para casa, e a página MG-038 do Diário entra aqui, na bancada da Gargi (decisão do líder de 30/12/2026). A volta do Pyotor às claras, em outubro, é mostrada só aqui (entrada de 25/12/2026 06:39). Com V-ALMAGRE = contar, a volta do Almagre aparece aqui.
- **Variáveis:** V-ALMAGRE.
- **Próximos:** no Ouro, o epílogo bônus de CJF.OU; em todos os finais, CJP.0.
- **Ref:** `docs/narrative/arco-principal.md` § "Endings: três variações knowledge-gated"; `docs/narrative/diary/entries-manuscrito-glossario.md` § "Ato 3: Climax e Endings" (MG-038).

#### CJF.BR Bronze (saída leste)

- **Entrada:** V-SAIDA = leste, que abre sempre.
- **Acontece:** vitória amarga: selagem parcial, o Patch-Zero quase escapa, e o vilarejo perde as sementes-relíquia, inclusive as recuperadas no Ato 2. Cena final do Gus no quarto, programando, com a mãe (entrada de 25/12/2026 15:52), e o Diário anota o boato de que o Sterling fugiu (entrada de 24/12/2026 20:36).
- **Próximos:** CJF.00.
- **Ref:** `docs/narrative/arco-principal.md` § "Bronze (saída leste, que todos enxergam)"; `docs/narrative/diary/knowledge-gates.md` § "4.1 Bronze (rota de fuga, low-knowledge)".

#### CJF.PR Prata (saída norte)

- **Entrada:** V-SAIDA = norte, que abre com 50% de Knowledge total.
- **Acontece:** vitória limpa e melancólica: o Patch-Zero fica selado e adormecido em laboratório controlado, e cerca de 60% das sementes voltam. Cena final do Gus no quarto, programando, com a mãe (entrada de 25/12/2026 15:52), sem epílogo bônus.
- **Próximos:** CJF.00.
- **Ref:** `docs/narrative/arco-principal.md` § "Prata (saída norte, que abre com 50%)"; `docs/narrative/diary/knowledge-gates.md` § "4.2 Prata (rota de confronto direto, médio-knowledge)".

#### CJF.OU Ouro (saída oeste)

- **Entrada:** V-SAIDA = oeste, que abre com 75% e V-PADRAO = resolvido.
- **Acontece:** vitória plena: selagem reforçada, cidades-irmãs libertas em cascata e todas as sementes de volta. Depois do Retorno (CJF.00) vem o epílogo bônus em cinco cenas: a Jaci passa a tradição do cordão à criança mais nova; o Bento ensina em outra catedral, com o Mestre-Hierofante Velhusto ao fundo (decisão do líder de 30/12/2026), e a lacrada continua fechada; o Cauã e a Linda abrem uma oficina mista nos Dutos; a Beatriz Pólvora abre a escola de Asmódico na Praça do Compilador, com o aceno do Almagre (F128); a última é a Mara Bento ouvindo o vinil Última Frequência reconstituído, com o pedaço que o Gus devolve, se ela lhe deu (eco F088). A ordem das cenas é leitura da equipe.
- **Variáveis:** V-PERDAO (perdoar, com V-ALMAGRE = contar: o epílogo ganha a Oficina Alencar reaberta com o Almagre); V-VINIL (na cena 5, o Gus devolve o pedaço do vinil à Mara); V-ALMAGRE (calar: na redenção com sucesso e na que falha, a Edilma reabre a Oficina Alencar sozinha, com a placa e o nome da cooperativa de volta, e a placa repintada em parte, a mesma repintura do caminho em que o Gus conta; o Almagre aparece no epílogo normalmente, sem a ideia de retorno, e o aceno dele na cena 4 é só um cumprimento).
- **Próximos:** CJF.00, depois o epílogo bônus e CJP.0.
- **Ref:** `docs/narrative/arco-principal.md` § "Ouro (saída oeste, que abre com 75% e o padrão resolvido pelo jogador)"; `docs/narrative/diary/knowledge-gates.md` § "4.3 Ouro (rota de compilação reversa, high-knowledge)"; entradas de 25/12/2026 00:05, 07:04, 08:01, 12:20 e 14:26.

#### CJP.0 Conteúdo cifrado

- **Entrada:** depois dos créditos.
- **Acontece:** conteúdo cifrado (GW-25 e GW-42); aqui fica só o caminho.
- **Próximos:** CJP.1.
- **Ref:** `docs/narrative/deep/stinger/post-credits-deep.md`.

#### CJP.1 Hook 1: stinger visual

- **Entrada:** CJP.0, em todos os finais.
- **Acontece:** stinger visual de 10 segundos; a intensidade do sinal varia por final (§5.1).
- **Próximos:** CJP.2.
- **Ref:** `docs/narrative/arco-principal.md` § "Hook 1: Stinger visual (10 segundos)"; `docs/narrative/characters/patch-zero.md` § "Resultado por saída".

#### CJP.2 Hook 2: entrada final do Diário (F104)

- **Entrada:** CJP.1.
- **Acontece:** a última entrada do Diário aparece na tela escura, como se fosse digitada.
- **Próximos:** CJP.3.
- **Ref:** `docs/narrative/arco-principal.md` § "Hook 2: Diário do Gus entry final".

#### CJP.3 Hook 3: texto sem dono (F105)

- **Entrada:** CJP.2.
- **Acontece:** na tela escura, com passos e respiração contida, as três linhas aparecem como texto, sem dono declarado, em todos os ramos (entrada de 25/12/2026 15:36); depois, os créditos finais.
- **Próximos:** fim.
- **Ref:** `docs/narrative/arco-principal.md` § "Hook 3: texto sem dono na tela escura".

---

## 4. Diagrama (tronco e ramos)

```mermaid
flowchart TD
  CJ1["CJ1.01 a CJ1.09 Ato 1"] --> CJ2_00["CJ2.00 Bilhete"]
  CJ2_00 --> CJ2_00a["CJ2.00a Rádio"]
  CJ2_00a --> CJ2_HUB{"CJ2.HUB ordem livre"}
  CJ2_HUB --> SLOTS["Seis slots: CAU, IAR, BEN, LIN, DAN, JAC"]
  SLOTS --> CJ2_HUB
  CJ2_HUB --> CJ2_99["CJ2.99 Tetra-Torre"]
  CJ2_99 --> CJ3_01{"CJ3.01 Reveal e mini-boss"}
  CJ3_01 -->|capturar| CJ3_02a["CJ3.02a Captura"]
  CJ3_01 -->|redenção com sucesso| CJ3_02b["CJ3.02b Sucesso"]
  CJ3_01 -->|redenção com falha| CJ3_02c["CJ3.02c Falha"]
  CJ3_02a --> CJ3_03["CJ3.03 Noite do Gus"]
  CJ3_02b --> CJ3_03
  CJ3_02c --> CJ3_03
  CJ3_03 -->|contar| CJ3_04["CJ3.04 Casa do Almagre"]
  CJ3_03 -->|calar| CJ3_06["CJ3.06 Masmorra final"]
  CJ3_04 --> CJ3_05["CJ3.05 Três dias do Almagre"]
  CJ3_05 --> CJ3_06
  CJ3_06 --> CJ3_07["CJ3.07 Ritual"]
  CJ3_07 -->|só sucesso| CJ3_08["CJ3.08 Caverna"]
  CJ3_08 --> CJ3_09{"CJ3.09 Perdoar ou rejeitar"}
  CJ3_09 --> CJ3_10["CJ3.10 Última preparação"]
  CJ3_07 -->|captura ou falha| CJ3_10
  CJ3_10 --> CJ3_11["CJ3.11 Drenagens"]
  CJ3_11 --> CJ3_12["CJ3.12 Luta 1 Sterling"]
  CJ3_12 --> CJ3_13["CJ3.13 Revelação e retomada"]
  CJ3_13 --> CJ3_14["CJ3.14 Luta 2 Patch-Zero"]
  CJ3_14 --> CJ3_15{"CJ3.15 Saídas"}
  CJ3_15 -->|captura ou falha| CJ3_16["CJ3.16 Caverna depois do clímax"]
  CJ3_15 -->|sucesso, leste| CJF_BR["CJF.BR Bronze"]
  CJ3_15 -->|sucesso, norte| CJF_PR["CJF.PR Prata"]
  CJ3_15 -->|sucesso, oeste| CJF_OU["CJF.OU Ouro"]
  CJ3_16 -->|leste| CJF_BR
  CJ3_16 -->|norte| CJF_PR
  CJ3_16 -->|oeste| CJF_OU
  CJF_BR --> CJF_00["CJF.00 Retorno"]
  CJF_PR --> CJF_00
  CJF_OU --> CJF_00
  CJF_00 -->|só no Ouro| EPI["Epílogo bônus do Ouro"]
  CJF_00 --> CJP["CJP.0 a CJP.3 Pós-créditos"]
  EPI --> CJP
```

Fora do diagrama: os transversais CJX e a visita ao tio Yakov (CJ1.05a), que esperam posição; a volta ao reduto do Dante (CJ3.01a) já tem posição, depois de CJ3.03, e fica fora do diagrama. As sete dungeons extras, a masmorra opcional do Ato 3, na Selve Profunda, e a do Novo Jogo+ não têm nó, porque a história não passa por elas; a conta está em `docs/design/mundo-topologia.md` § 4, e o detalhe da opcional, na área cifrada (decisão do líder de 30/12/2026).

---

## 5. Matriz finais por ramo

### 5.1 Estado por final

| Aspecto | Bronze (leste) | Prata (norte) | Ouro (oeste) |
|---|---|---|---|
| Abre com | sempre | Knowledge total de 50% ou mais | 75% ou mais e o padrão resolvido pelo jogador |
| Selagem do Patch-Zero | parcial; ele quase escapa | completa da instância local; adormece em laboratório controlado | reforçada; cidades-irmãs cooperam na contenção |
| Sterling depois da queda | a queda é a mesma em todos os finais (CJ3.12); o Diário anota o boato de que ele fugiu, sem confirmação | a queda é a mesma em todos os finais (CJ3.12) | a queda é a mesma em todos os finais (CJ3.12) |
| Sementes-relíquia | nenhuma; as recuperadas no Ato 2 se perdem no desfecho | cerca de 60% | todas, inclusive os 40% dados por perdidos |
| Polis-Vermelha | sem recuperação | recuperação lenta | recuperação acelerada |
| Cidades-irmãs | Cidades-Gêmeas demoram a estabilizar | Cidades-Gêmeas estabilizadas | Cidades-Gêmeas e Heliópolis-Nova se libertam da Sterling Corp em cascata |
| Companheiros | não mudam com a saída: a luta é a mesma para todos | igual ao Bronze | igual ao Bronze |
| Cena do final | cerca de 30 s; Gus no quarto, programando, a mãe entra com chá, neon ainda fraco, sem pássaro mecânico | cerca de 60 s; Gus no quarto, programando, a mãe entra, neon de volta ao tom otimista, pássaro mecânico distante | cerca de 120 s; epílogo bônus de cinco cenas (CJF.OU) |
| Oficina Alencar | depende do ramo do Dante (§5.2) | depende do ramo do Dante (§5.2) | depende do ramo do Dante e, nas duas redenções, de V-ALMAGRE; na redenção com sucesso, também de V-PERDAO (§5.2) |
| Sinal pós-créditos | intenso | moderado | leve |
| Retorno (CJF.00) e triple hook (CJP) | sim | sim | sim |

Ref: `docs/narrative/arco-principal.md` § "Endings: três variações knowledge-gated"; `docs/narrative/diary/knowledge-gates.md` § "4.1 Bronze (rota de fuga, low-knowledge)", § "4.2 Prata (rota de confronto direto, médio-knowledge)" e § "4.3 Ouro (rota de compilação reversa, high-knowledge)"; `docs/narrative/characters/patch-zero.md` § "Resultado por saída"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; entradas de 24/12/2026 20:36 (o boato) e de 25/12/2026 15:36 (a queda e os companheiros) e 15:52 (a cena do final).

### 5.2 Ramos por final

| Ramo | Bronze (leste) | Prata (norte) | Ouro (oeste) |
|---|---|---|---|
| V-DANTE = capturar | dado como morto em custódia, sem corpo; ritual do Bento sem o corpo; a oficina é abandonada de novo, e o Mateus Penkin recolhe o ferro de solda | igual ao Bronze | igual ao Bronze; o Ouro não depende do ramo do Dante |
| V-DANTE = redenção com sucesso | morre na Caverna salvando o Gus; com V-ALMAGRE = contar, o Almagre fica afastado, e a Edilma reabre a oficina sozinha, em escala reduzida; com V-ALMAGRE = calar, a Edilma reabre a oficina sozinha, com a placa e o nome da cooperativa de volta, e a placa repintada em parte, a mesma repintura do caminho em que o Gus conta; o Almagre segue na oficina dos fundos da própria casa | igual ao Bronze | morre na Caverna salvando o Gus; com V-ALMAGRE = contar, a oficina depende de V-PERDAO; com V-ALMAGRE = calar, a Edilma reabre a oficina sozinha, com a placa e o nome da cooperativa de volta, e a placa repintada em parte, a mesma repintura do caminho em que o Gus conta |
| V-DANTE = redenção com falha | morre na tentativa; a Edilma reabre a oficina sozinha, em escala reduzida; com V-ALMAGRE = calar, a placa e o nome da cooperativa também voltam, com a placa repintada em parte, a mesma repintura do caminho em que o Gus conta | igual ao Bronze | igual ao Bronze |
| V-PERDAO = perdoar (só com sucesso) | Dragon Victory na luta 1; o final não tem dado próprio | igual ao Bronze | Dragon Victory na luta 1; com V-ALMAGRE = contar, a Edilma reabre a Oficina Alencar com o Almagre; com V-ALMAGRE = calar, a Edilma a reabre sozinha, com a placa e o nome da cooperativa de volta, e a placa repintada em parte, a mesma repintura do caminho em que o Gus conta |
| V-PERDAO = rejeitar (só com sucesso) | o dragão olha e não vem; o final não tem dado próprio | igual ao Bronze | com V-ALMAGRE = contar, o Almagre aparece no F128 e não volta à oficina, e a Edilma reabre sozinha e acha a caixa de ferramentas amarrada com o nó dele; com V-ALMAGRE = calar, vale a linha V-ALMAGRE = calar |
| V-ALMAGRE = contar | a volta do Almagre aparece no Retorno (CJF.00) | igual ao Bronze | igual ao Bronze |
| V-ALMAGRE = calar | o Almagre não fica sabendo da traição, segue na oficina dos fundos da própria casa e não se afasta; na redenção com sucesso e na que falha, a Edilma reabre a Oficina Alencar sozinha, com a placa e o nome da cooperativa de volta, e a placa repintada em parte, a mesma repintura do caminho em que o Gus conta | igual ao Bronze | igual ao Bronze, também com o perdão e com a rejeição; o Almagre aparece no epílogo normalmente, sem a ideia de retorno, e o aceno dele no F128 é só um cumprimento |
| V-ALERTA = alertar | Cidades-Gêmeas demoram a estabilizar | Cidades-Gêmeas estabilizadas | sem dado |
| V-ALERTA = sigilo | demoram ainda mais | demoram um pouco mais, sem perda total | sem dado |
| V-VINIL = a Mara deu o pedaço | sem dado | sem dado | na cena 5 do epílogo, o Gus devolve o pedaço |
| V-BUNKER | só soma Knowledge; não muda o final | igual ao Bronze | igual ao Bronze |
| V-IARA, V-PZ1, V-JANELA | cada uma ganha um eco pequeno, sem ramo novo, com falas aprovadas em 01/01/2027, 20:50 (`docs/narrative/falas-dos-conjuntos.md`, conjunto 1; CJ-AB23) | igual ao Bronze | igual ao Bronze |
| V-TUNEL | muda só o detalhe no fim do arco do Cauã; não muda o final | igual ao Bronze | igual ao Bronze |
| V-ASMO, V-PZ2, V-HILARIO, V-GRUPO, V-DIF | sem dado | sem dado | sem dado |

Ref: `docs/narrative/characters/dante-grid.md` § "Branching point #5: destino do Dante"; `docs/narrative/deep/characters/dante-grid.md` § "6. Arco narrativo crítico"; `docs/narrative/diary/knowledge-gates.md` § "4.1 Bronze (rota de fuga, low-knowledge)", § "4.2 Prata (rota de confronto direto, médio-knowledge)" e § "4.3 Ouro (rota de compilação reversa, high-knowledge)"; entradas de 25/12/2026 01:01, 07:04, 08:01, 12:20, 14:26 e 15:50.

---

## 6. Em aberto

Nada aqui é decisão; cada item espera o líder ou o documento de referência.

- **CJ-AB4.** O documento próprio da Cúpula, com o texto de ambiente e a cara das três saídas (`docs/narrative/arco-principal.md` § "O que está em aberto", item 1).
- **CJ-AB22 (respondido em 01/01/2027, 22:03).** Aceitar a provocação do Patch-Zero (V-PZ2) custa metade da bateria do Tavus-Drive, na hora, e recarrega no descanso. A Knowledge nunca cai (entrada de 25/12/2026 15:36).
- **CJ-AB23.** O texto do eco pequeno, sem ramo novo, de V-IARA, V-PZ1 e V-JANELA (entrada de 25/12/2026 15:50): onde cada eco aparece e o que diz (mesma lista, item 4). As falas dos três ecos estão aprovadas em 01/01/2027, 20:50: `docs/narrative/falas-dos-conjuntos.md`, conjunto 1 (falas 1 a 5).
- **CJ-AB24 (fechado em 01/01/2027, 17:35).** O destino do Vitório Cardoso: foi embora para outra cidade, sem nome na cena (resposta de 16:30). O momento em que um morador conta a partida é a cena 2 de `docs/narrative/roteiros-das-cenas-curtas.md`, aprovada em 17:35; as falas foram aprovadas em 01/01/2027, 18:26 (partida do Cardoso, com a troca da fala 6.1 e os pombos).
- **CJ-AB25 (respondido em 01/01/2027).** Os roteiros 13 a 15 e as falas das versões curta e completa estão aprovados; a Linda decide a versão completa do Dia do Tomo (resposta do líder de 01/01/2027, 18:24).
- **CJ-AB26 (fechado em 01/01/2027, 17:27, e em 02/01/2027, 04:26, para a porta com o dragão).** Os adultos que seguram a porta, além do Yakov, são a Gargi e a Inácia (resposta de 17:27, à pergunta feita para todos os caminhos). Sem o Pyotor, como decidido em 30/12/2026. Fechado: o arco diz "fora do Dragon Victory" (`docs/narrative/arco-principal.md`, Etapa 5); a resposta de 01/01/2027 vale fora do Dragon Victory. Em 02/01/2027, 04:26, com o dragão, o Pyotor e o Brunus também chegam à porta, e são cinco (texto na CJ3.12).
- **CJ-AB27 (respondido em 26/12/2026, 08:55).** A regra de quando o dia do calendário avança: o dia avança com a história, e a duração do ato é o limite (decisão do líder de 26/12/2026, 08:55); o calendário espera a trava de cada ato (entrada de 25/12/2026 17:53). As cenas por data (CJX.10 a CJX.12) seguem essa regra.
- **CJ-AB28 (respondido em 01/01/2027, 22:03).** O texto do aviso antes da subida sem volta (CJ3.10; entrada de 25/12/2026 17:58) está no próprio CJ3.10.
- **CJ-AB29 (respondido em 01/01/2027, 16:30 e 16:56, e em 02/01/2027, 04:29; detalhe na área cifrada).** O lugar, o método e o caminho até a carta 21 estão respondidos na área cifrada. Referência: (`docs/design/roster-analogos/21-helion-tusk.md` § "O clímax: a chegada até a Carta 21").
- **CJ-AB30 (fechado em 01/01/2027, 22:21 a 22:26).** A escola da sala 213: o Dante ainda estuda, com escola de manhã e oficina à tarde, e a escola é lugar do jogo, com rotina própria (entradas de 25/12/2026 18:08 e 19:15). Ela fica nos Distritos Inferiores, entre a casa do Gus e a do Dante. No Ato 1 há aula, e nas tardes o jogador escolhe uma entre três: a oficina com o Dante, o xadrez na praça ou a missão do bairro. No Ato 2 ela fecha por falta de energia no bairro, em férias fora de hora, e o prédio vazio e escuro se visita. No Ato 3 as aulas voltam. Duas provas viram enigma, uma no Ato 1 e outra na volta às aulas do Ato 3 (decisões do líder de 30/12/2026); o jogo não aponta a resposta delas (GW-38). Os nós estão escritos: CJ1.06a, CJ1.06b, CJ1.06c, CJ2.00b e CJ3.05a. Os dois enigmas das provas estão na área cifrada. No Ato 1 o Dante aparece como colega de escola do Gus, sem arco (decisão do líder de 26/12/2026, entrada das 09:06). A tarde na oficina dele é visita de colega, com distância e sem amizade anterior; a parceria nasce no arco dele, no Ato 2 (CJ2.DAN). **Decisão da tarde na oficina (respondida em 01/01/2027, 22:03, "Um conserto calado (Recomendado)"):** o Dante arruma um rádio, e o Gus passa as peças na ordem certa, que o jogador descobre sozinho. Quase sem fala. O jogo pede um quebra-cabeça. O quebra-cabeça e as falas da oficina estão aprovados (01/01/2027, 22:21 e 22:24): as falas estão no roteiro 17 de `docs/narrative/roteiros-das-cenas-curtas.md`, e o enigma e a solução estão na área cifrada.
- **CJ-AB31.** O momento da fala em que o jogador ouve o nome da força antiga, Orvela, e que é cortada antes do motivo (decisão do líder de 30/12/2026; `docs/narrative/misterios.md`, MI-06): momento e falas decididos, detalhe na área cifrada.
- **CJ-AB32 (respondido em 01/01/2027; detalhe na área cifrada).** O ponto do Ato 1 em que cai a visita ao tio Yakov, e se ela é obrigatória (CJ1.05a).
- **CJ-AB33 (respondido em 01/01/2027, 18:03).** A cena em que o Gus instala o adaptador Pythia, um programa do Tavus-Drive, num momento com o Cauã (decisão do líder de 30/12/2026). O ato é o começo do Ato 2, e a cena está no roteiro 6 de `docs/narrative/roteiros-das-cenas-curtas.md`, com ponteiro em CJ2.00a.
- **CJ-AB34 (respondido em 01/01/2027, 18:04).** O ponto da volta ao reduto do Dante (CJ3.01a): depois da noite do Gus (CJ3.03), na manhã seguinte, e antes da cena do Almagre (CJ3.04). A cena está no roteiro 7 de `docs/narrative/roteiros-das-cenas-curtas.md`.
- **CJ-AB35 (respondido em 30/12/2026, 22:11).** A Biblioteca Cintilante (CJX.15): o boato do Ato 1 é da Vanda do Café, na Praça da Compilação; o segundo andar abre no Ato 2, depois de CJ2.00a, com a primeira parte do arquivo que o rádio traz. Quem reabriu a Biblioteca aparece no livro 31 (`docs/narrative/misterios.md`, MI-89). Segue em aberto só o detalhe dos livros 22 a 34 e o texto de todos (`docs/narrative/biblioteca-cintilante.md` § "10. Em aberto, com o líder").
- **CJ-AB36 (respondido em 01/01/2027).** Detalhe na área cifrada.

---

## 7. Contradições encontradas

Registradas sem resolução (GW-13). Onde uma das fontes é decisão do líder, ela vence o texto até o líder dizer o contrário.

- **CJ-CO13.** A peça do aparelho: a perda sem volta do arco do Dante é a peça soldada pela Edilma (CJ2.DAN; entrada de 24/12/2026 09:21), e na noite de CJ3.03, no Ato 3, o Gus desmonta a peça na mesa do quarto (entrada de 25/12/2026 15:41); pela entrada de 25/12/2026 01:00, a mesa do quarto é de software, e o hardware fica na bancada pesada do subsolo. Respondido em 25/12/2026 15:41 e 15:52: a noite de CJ3.03 e a cena final do Bronze e da Prata são na mesa do quarto (a cena final de casa é "no quarto, programando"). A regra de 01:00 continua valendo: desmontar a peça à noite, na mesa do quarto, é uma exceção decidida depois, só para essa cena; a cena final é de programação e já cabe na regra. Resposta do líder de 01/01/2027, 16:53, sobre as soldas: "Dante vê a da mãe, Gus a da mãe (Recomendado)". Fechada em 01/01/2027, 17:42 (verbatim: "São duas peças (Recomendado)"): a peça que a Edilma soldou se perde na emboscada, e a que o Dante consertou no lugar tem a solda da Gargi por baixo, que o Gus acha à noite. Consequência que segue em aberto: a cena precisa dizer que o aparelho tem mais de uma peça, e essa frase ainda não está escrita. Respondido em 02/01/2027, 04:26: a fala do Dante na emboscada (texto na CJ2.DAN) diz que uma peça já era e a outra dá para consertar; o aparelho tem mais de uma peça.
- **CJ-CO14.** Na borda da arena, quem fica fora das quatro vagas segura a linha com os adultos (CJ3.14; entrada de 25/12/2026 01:01), e os adultos seguram a porta (entrada de 25/12/2026 15:41); o texto não diz se a linha e a porta são a mesma coisa. Respondido em 02/01/2027, 04:26: é o mesmo lugar, na porta, ao lado dos adultos (V-GRUPO).
- **CJ-CO15.** O Faraday no Ato 1: o Ato 1 termina com dois artefatos que ainda não funcionam, porque o rádio abre o Ato 2 (CJ2.00 e CJ2.00a; entrada de 25/12/2026 17:53), e pela entrada de 25/12/2026 21:53 o Faraday entrega a carta Gaiola de Faraday no fim da primeira dungeon. O líder pediu explicação do ponto (entrada de 26/12/2026 01:39; `docs/narrative/misterios.md`, MI-11). A fala aprovada pelo líder sai do chiado do app de rádio do Tavus-Drive, sem o rádio do padre Landell, num sentido só: o Faraday não ouve o Gus (caixa 9; entrada de 26/12/2026 15:09; `docs/narrative/dialogos/chiado-e-fala-do-faraday.md`). Fechada em 30/12/2026: o artefato do Faraday se abre sozinho e solta a carta, ninguém aparece, e essa é a única exceção à regra do rádio (`docs/decisoes-do-lider.md`, entrada de 30/12/2026).
- **CJ-CO16.** O Pyotor na Cúpula: ele aparece em visita discreta, que só o grupo vê (CJ3.12; entrada de 25/12/2026 06:39), e a decisão do líder de 30/12/2026 sobre os adultos da arena diz que ele fica fora. Fechada em 30/12/2026: valem as duas. Ele não segura a porta com os outros adultos; aparece à parte, só o grupo o vê, e a cena mostra por que ele está separado (`docs/decisoes-do-lider.md`, entrada de 30/12/2026). Em 02/01/2027, 04:26, a porta do dragão põe o Pyotor e o Brunus junto dos adultos (CJ-AB26). Fechado: fora do Dragon Victory, ele segue à parte; no Dragon Victory, com o dragão, ele chega à porta com o Brunus.
- **CJ-CO17.** O acesso à Biblioteca Cintilante (CJX.15): `docs/narrative/deep/eras/era-1-pre-codigo/capitulo-06-acustica-luz-reativa-pedras-que-cantam.md` §6.5 diz que a estrutura subterrânea segue inacessível desde a selagem de cerca de -750; `PLACES.md`, linha da Biblioteca, diz que ela foi reaberta e está em uso, e as entradas de 25/12/2026 21:24, 21:28 e 21:32 abrem um andar por ato. A linha da Biblioteca também a põe como anexo da Catedral-Mãe, e a da Catedral-Mãe diz que o lugar dela é desconhecido hoje. Respondido em 02/01/2027, 04:26: a passagem entre a Biblioteca e a Catedral-Mãe desabou, e quem usa a Biblioteca não sabe o que há do outro lado.
