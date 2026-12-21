# Bateria de personalidade dos personagens: IPIP-NEO-120

> **Status:** proposta para o piloto. Versão 1 (2026-12-21).
>
> **Uso:** perfil de personalidade de cada personagem do jogo em cinco domínios e 30 facetas, respondido por um agente que assume o personagem. O instrumento, a escala, a pontuação e o formato de saída são os mesmos para todos, para que os perfis sejam comparáveis entre si.
>
> **Cross-ref:** ressalva de método do roster de análogos em `docs/design/roster-analogos/OBRA-DE-FICCAO-E-METODOLOGIA.md` (seção Metodologia, etapa 2); inventário de personagens em `CHARS.md`.

---

## Aviso: ferramenta de escrita, não instrumento clínico

Esta bateria é uma **ferramenta de escrita criativa e de design de personagem fictício**. Ela serve para esboçar o temperamento de um personagem inventado antes de escrever as falas e as cenas dele, do mesmo modo que um romancista rascunha o perfil de alguém que ainda vai pôr no papel. Quem responde é um agente de IA que interpreta o personagem a partir do canon do projeto.

- **Não** é avaliação clínica nem psicológica, **não** é aplicada nem interpretada por profissional licenciado e **não** produz diagnóstico.
- **Não** descreve, nem pretende descrever, nenhuma pessoa real, viva ou falecida.
- **Não** deve ser aplicada a pessoas reais (equipe, jogadores, crianças ou adultos). A tradução feita aqui não passou por validação psicométrica, e os escores servem só para comparar os personagens entre si dentro do projeto.

---

## O instrumento

- **Nome:** IPIP-NEO-120 (Johnson, 2014), inventário de 120 itens do International Personality Item Pool (IPIP).
- **Estrutura:** 5 domínios (Neuroticismo, Extroversão, Abertura à experiência, Amabilidade, Conscienciosidade), 30 facetas, 4 itens por faceta e 24 itens por domínio.
- **Itens:** em domínio público, como todos os itens do IPIP. A tradução para o português do Brasil é deste projeto; o texto original de cada item fica ao lado da tradução, para conferência.
- **Ordem dos itens:** a do original. Os itens giram pelas 30 facetas em ciclos de 30. O item `n` pertence ao domínio da posição `(n menos 1) mod 5` na sequência N, E, O, A, C (contando a partir de zero) e à faceta de número `((n menos 1) mod 30) div 5 + 1` desse domínio. Exemplos: o item 81 é N5; o item 58 é O6.
- **O que não é:** o instrumento não é a Bateria Fatorial de Personalidade (BFP) brasileira e não usa nenhum item dela.

---

## Como o agente responde

1. **Um agente por personagem.** O agente lê só os arquivos de canon que o despacho indicar, assume o personagem e responde em primeira pessoa, como o próprio personagem.
2. **Momento de referência.** O personagem responde como é na primeira aparição dele no jogo. Quem nunca aparece em cena responde como está no último momento que o canon descreve. O despacho pode fixar outro momento, e todos os personagens de um mesmo lote seguem a mesma regra.
3. **Sinceridade.** Para cada frase, o personagem diz o quanto ela o descreve como ele é em geral naquele momento, e não como gostaria de ser, como se respondesse a sós e ninguém fosse ler. Ele se compara com as pessoas de idade parecida que conhece; quem não tem idade comparável se compara com quem convive.
4. **Ponto cego.** A resposta segue a visão sincera que o personagem tem de si. Quando o canon mostra um comportamento que ele não reconhece em si, a resposta fica com a visão dele, e a justificativa da faceta registra a diferença.
5. **Premissa que não se aplica.** Alguns itens falam de coisas do mundo real ou da vida adulta (votar, festa, museu de arte, quarto, trabalho, pessoas em situação de rua, crime). O personagem responde pelo equivalente mais próximo no mundo dele ou, se não houver equivalente, pela inclinação que teria se vivesse a situação. Nenhum item fica em branco.
6. **Ordem e independência.** O agente responde na ordem de 1 a 120, um item por vez, sem agrupar por faceta: a chave de facetas serve só para a contagem, depois. Ele não consulta as respostas de outros personagens nem ajusta respostas para chegar a um perfil desejado.

---

## Escala de resposta

Cada item recebe um número inteiro de 1 a 5. "Preciso", aqui, quer dizer exato, fiel: o quanto a frase acerta ao descrever o personagem.

| Valor | Rótulo | Leitura |
|---|---|---|
| 1 | Muito impreciso | a frase não me descreve |
| 2 | Moderadamente impreciso | a frase me descreve pouco |
| 3 | Nem preciso nem impreciso | a frase nem descreve nem deixa de descrever |
| 4 | Moderadamente preciso | a frase me descreve em boa parte |
| 5 | Muito preciso | a frase me descreve muito bem |

---

## Os 120 itens

Legenda. **Domínio:** N Neuroticismo, E Extroversão, O Abertura à experiência, A Amabilidade, C Conscienciosidade. **Chave:** `direto` entra na soma como foi respondido; `reverso` entra como 6 menos a resposta (ver Pontuação).

| Nº | Item original (IPIP) | Tradução | Domínio | Faceta | Chave |
|---|---|---|---|---|---|
| 1 | Worry about things. | Eu me preocupo com as coisas. | N | N1 Ansiedade | direto |
| 2 | Make friends easily. | Faço amizades com facilidade. | E | E1 Cordialidade | direto |
| 3 | Have a vivid imagination. | Tenho uma imaginação vívida. | O | O1 Imaginação | direto |
| 4 | Trust others. | Confio nos outros. | A | A1 Confiança | direto |
| 5 | Complete tasks successfully. | Concluo as tarefas com sucesso. | C | C1 Autoeficácia | direto |
| 6 | Get angry easily. | Fico com raiva facilmente. | N | N2 Raiva | direto |
| 7 | Love large parties. | Adoro festas grandes. | E | E2 Gregarismo | direto |
| 8 | Believe in the importance of art. | Acredito na importância da arte. | O | O2 Interesses artísticos | direto |
| 9 | Use others for my own ends. | Uso os outros para os meus próprios fins. | A | A2 Moralidade | reverso |
| 10 | Like to tidy up. | Gosto de arrumar as coisas. | C | C2 Organização | direto |
| 11 | Often feel blue. | Muitas vezes me sinto para baixo. | N | N3 Depressão | direto |
| 12 | Take charge. | Assumo o comando. | E | E3 Assertividade | direto |
| 13 | Experience my emotions intensely. | Vivo minhas emoções com intensidade. | O | O3 Emotividade | direto |
| 14 | Love to help others. | Adoro ajudar os outros. | A | A3 Altruísmo | direto |
| 15 | Keep my promises. | Cumpro minhas promessas. | C | C3 Senso de dever | direto |
| 16 | Find it difficult to approach others. | Acho difícil me aproximar dos outros. | N | N4 Embaraço | direto |
| 17 | Am always busy. | Estou sempre em atividade. | E | E4 Nível de atividade | direto |
| 18 | Prefer variety to routine. | Prefiro a variedade à rotina. | O | O4 Gosto pela variedade | direto |
| 19 | Love a good fight. | Adoro uma boa briga. | A | A4 Cooperação | reverso |
| 20 | Work hard. | Trabalho duro. | C | C4 Esforço por realização | direto |
| 21 | Go on binges. | Tenho acessos de exagero, como comer ou gastar demais de uma só vez. | N | N5 Imoderação | direto |
| 22 | Love excitement. | Adoro emoções fortes. | E | E5 Busca de sensações | direto |
| 23 | Love to read challenging material. | Adoro ler textos desafiadores. | O | O5 Intelecto | direto |
| 24 | Believe that I am better than others. | Acredito que sou melhor do que os outros. | A | A5 Modéstia | reverso |
| 25 | Am always prepared. | Estou sempre com tudo pronto. | C | C5 Autodisciplina | direto |
| 26 | Panic easily. | Entro em pânico com facilidade. | N | N6 Vulnerabilidade | direto |
| 27 | Radiate joy. | Irradio alegria. | E | E6 Alegria | direto |
| 28 | Tend to vote for liberal political candidates. | Costumo votar em candidatos políticos progressistas. | O | O6 Liberalismo | direto |
| 29 | Sympathize with the homeless. | Tenho compaixão pelas pessoas em situação de rua. | A | A6 Compaixão | direto |
| 30 | Jump into things without thinking. | Eu me jogo nas coisas sem pensar. | C | C6 Cautela | reverso |
| 31 | Fear for the worst. | Temo o pior. | N | N1 Ansiedade | direto |
| 32 | Feel comfortable around people. | Eu me sinto à vontade perto das pessoas. | E | E1 Cordialidade | direto |
| 33 | Enjoy wild flights of fantasy. | Gosto de deixar a fantasia correr solta. | O | O1 Imaginação | direto |
| 34 | Believe that others have good intentions. | Acredito que os outros têm boas intenções. | A | A1 Confiança | direto |
| 35 | Excel in what I do. | Eu me destaco no que faço. | C | C1 Autoeficácia | direto |
| 36 | Get irritated easily. | Eu me irrito com facilidade. | N | N2 Raiva | direto |
| 37 | Talk to a lot of different people at parties. | Em festas, converso com muitas pessoas diferentes. | E | E2 Gregarismo | direto |
| 38 | See beauty in things that others might not notice. | Vejo beleza em coisas que os outros talvez nem notem. | O | O2 Interesses artísticos | direto |
| 39 | Cheat to get ahead. | Trapaceio para sair na frente. | A | A2 Moralidade | reverso |
| 40 | Often forget to put things back in their proper place. | Muitas vezes me esqueço de pôr as coisas de volta no lugar. | C | C2 Organização | reverso |
| 41 | Dislike myself. | Não gosto de mim. | N | N3 Depressão | direto |
| 42 | Try to lead others. | Procuro liderar os outros. | E | E3 Assertividade | direto |
| 43 | Feel others' emotions. | Sinto as emoções dos outros. | O | O3 Emotividade | direto |
| 44 | Am concerned about others. | Eu me importo com os outros. | A | A3 Altruísmo | direto |
| 45 | Tell the truth. | Digo a verdade. | C | C3 Senso de dever | direto |
| 46 | Am afraid to draw attention to myself. | Tenho medo de chamar atenção para mim. | N | N4 Embaraço | direto |
| 47 | Am always on the go. | Estou sempre em movimento. | E | E4 Nível de atividade | direto |
| 48 | Prefer to stick with things that I know. | Prefiro ficar com o que já conheço. | O | O4 Gosto pela variedade | reverso |
| 49 | Yell at people. | Grito com as pessoas. | A | A4 Cooperação | reverso |
| 50 | Do more than what's expected of me. | Faço mais do que esperam de mim. | C | C4 Esforço por realização | direto |
| 51 | Rarely overindulge. | Raramente cometo excessos. | N | N5 Imoderação | reverso |
| 52 | Seek adventure. | Busco aventuras. | E | E5 Busca de sensações | direto |
| 53 | Avoid philosophical discussions. | Evito discussões filosóficas. | O | O5 Intelecto | reverso |
| 54 | Think highly of myself. | Eu me tenho em alta conta. | A | A5 Modéstia | reverso |
| 55 | Carry out my plans. | Ponho meus planos em prática. | C | C5 Autodisciplina | direto |
| 56 | Become overwhelmed by events. | Os acontecimentos me sobrecarregam. | N | N6 Vulnerabilidade | direto |
| 57 | Have a lot of fun. | Eu me divirto muito. | E | E6 Alegria | direto |
| 58 | Believe that there is no absolute right or wrong. | Acredito que não existe certo ou errado absoluto. | O | O6 Liberalismo | direto |
| 59 | Feel sympathy for those who are worse off than myself. | Sinto compaixão por quem está em situação pior do que a minha. | A | A6 Compaixão | direto |
| 60 | Make rash decisions. | Tomo decisões precipitadas. | C | C6 Cautela | reverso |
| 61 | Am afraid of many things. | Tenho medo de muitas coisas. | N | N1 Ansiedade | direto |
| 62 | Avoid contacts with others. | Evito contato com os outros. | E | E1 Cordialidade | reverso |
| 63 | Love to daydream. | Adoro sonhar de olhos abertos. | O | O1 Imaginação | direto |
| 64 | Trust what people say. | Confio no que as pessoas dizem. | A | A1 Confiança | direto |
| 65 | Handle tasks smoothly. | Dou conta das tarefas sem complicação. | C | C1 Autoeficácia | direto |
| 66 | Lose my temper. | Perco a paciência. | N | N2 Raiva | direto |
| 67 | Prefer to be alone. | Prefiro estar só. | E | E2 Gregarismo | reverso |
| 68 | Do not like poetry. | Não gosto de poesia. | O | O2 Interesses artísticos | reverso |
| 69 | Take advantage of others. | Tiro proveito dos outros. | A | A2 Moralidade | reverso |
| 70 | Leave a mess in my room. | Deixo meu quarto bagunçado. | C | C2 Organização | reverso |
| 71 | Am often down in the dumps. | Muitas vezes fico na fossa. | N | N3 Depressão | direto |
| 72 | Take control of things. | Assumo o controle das coisas. | E | E3 Assertividade | direto |
| 73 | Rarely notice my emotional reactions. | Raramente percebo minhas reações emocionais. | O | O3 Emotividade | reverso |
| 74 | Am indifferent to the feelings of others. | Sou indiferente aos sentimentos dos outros. | A | A3 Altruísmo | reverso |
| 75 | Break rules. | Quebro regras. | C | C3 Senso de dever | reverso |
| 76 | Only feel comfortable with friends. | Só me sinto à vontade com amigos. | N | N4 Embaraço | direto |
| 77 | Do a lot in my spare time. | Faço muita coisa no meu tempo livre. | E | E4 Nível de atividade | direto |
| 78 | Dislike changes. | Não gosto de mudanças. | O | O4 Gosto pela variedade | reverso |
| 79 | Insult people. | Insulto as pessoas. | A | A4 Cooperação | reverso |
| 80 | Do just enough work to get by. | Faço só o trabalho necessário para ir levando. | C | C4 Esforço por realização | reverso |
| 81 | Easily resist temptations. | Resisto às tentações com facilidade. | N | N5 Imoderação | reverso |
| 82 | Enjoy being reckless. | Gosto de ser imprudente. | E | E5 Busca de sensações | direto |
| 83 | Have difficulty understanding abstract ideas. | Tenho dificuldade de entender ideias abstratas. | O | O5 Intelecto | reverso |
| 84 | Have a high opinion of myself. | Tenho uma opinião muito boa sobre mim. | A | A5 Modéstia | reverso |
| 85 | Waste my time. | Desperdiço meu tempo. | C | C5 Autodisciplina | reverso |
| 86 | Feel that I'm unable to deal with things. | Sinto que não consigo lidar com as coisas. | N | N6 Vulnerabilidade | direto |
| 87 | Love life. | Amo a vida. | E | E6 Alegria | direto |
| 88 | Tend to vote for conservative political candidates. | Costumo votar em candidatos políticos conservadores. | O | O6 Liberalismo | reverso |
| 89 | Am not interested in other people's problems. | Não tenho interesse pelos problemas dos outros. | A | A6 Compaixão | reverso |
| 90 | Rush into things. | Eu me precipito nas coisas. | C | C6 Cautela | reverso |
| 91 | Get stressed out easily. | Eu me estresso com facilidade. | N | N1 Ansiedade | direto |
| 92 | Keep others at a distance. | Mantenho os outros à distância. | E | E1 Cordialidade | reverso |
| 93 | Like to get lost in thought. | Gosto de me perder em pensamentos. | O | O1 Imaginação | direto |
| 94 | Distrust people. | Desconfio das pessoas. | A | A1 Confiança | reverso |
| 95 | Know how to get things done. | Sei como fazer as coisas acontecerem. | C | C1 Autoeficácia | direto |
| 96 | Am not easily annoyed. | Não me aborreço com facilidade. | N | N2 Raiva | reverso |
| 97 | Avoid crowds. | Evito multidões. | E | E2 Gregarismo | reverso |
| 98 | Do not enjoy going to art museums. | Não gosto de ir a museus de arte. | O | O2 Interesses artísticos | reverso |
| 99 | Obstruct others' plans. | Atrapalho os planos dos outros. | A | A2 Moralidade | reverso |
| 100 | Leave my belongings around. | Deixo minhas coisas espalhadas por aí. | C | C2 Organização | reverso |
| 101 | Feel comfortable with myself. | Eu me sinto bem comigo. | N | N3 Depressão | reverso |
| 102 | Wait for others to lead the way. | Espero que os outros tomem a frente. | E | E3 Assertividade | reverso |
| 103 | Don't understand people who get emotional. | Não entendo as pessoas que se emocionam. | O | O3 Emotividade | reverso |
| 104 | Take no time for others. | Não reservo tempo para os outros. | A | A3 Altruísmo | reverso |
| 105 | Break my promises. | Quebro minhas promessas. | C | C3 Senso de dever | reverso |
| 106 | Am not bothered by difficult social situations. | Situações sociais difíceis não me incomodam. | N | N4 Embaraço | reverso |
| 107 | Like to take it easy. | Gosto de levar a vida com calma. | E | E4 Nível de atividade | reverso |
| 108 | Am attached to conventional ways. | Tenho apego aos modos convencionais. | O | O4 Gosto pela variedade | reverso |
| 109 | Get back at others. | Dou o troco nos outros. | A | A4 Cooperação | reverso |
| 110 | Put little time and effort into my work. | Dedico pouco tempo e esforço ao meu trabalho. | C | C4 Esforço por realização | reverso |
| 111 | Am able to control my cravings. | Consigo controlar minhas vontades. | N | N5 Imoderação | reverso |
| 112 | Act wild and crazy. | Faço loucuras. | E | E5 Busca de sensações | direto |
| 113 | Am not interested in theoretical discussions. | Não tenho interesse por discussões teóricas. | O | O5 Intelecto | reverso |
| 114 | Boast about my virtues. | Eu me gabo das minhas virtudes. | A | A5 Modéstia | reverso |
| 115 | Have difficulty starting tasks. | Tenho dificuldade para começar as tarefas. | C | C5 Autodisciplina | reverso |
| 116 | Remain calm under pressure. | Mantenho a calma sob pressão. | N | N6 Vulnerabilidade | reverso |
| 117 | Look at the bright side of life. | Vejo o lado bom da vida. | E | E6 Alegria | direto |
| 118 | Believe that we should be tough on crime. | Acredito que o crime deve ser combatido com rigor. | O | O6 Liberalismo | reverso |
| 119 | Try not to think about the needy. | Procuro não pensar nas pessoas necessitadas. | A | A6 Compaixão | reverso |
| 120 | Act without thinking. | Ajo sem pensar. | C | C6 Cautela | reverso |

---

## Chave de facetas

O polo alto descreve o que uma soma alta indica, em palavras deste projeto.

| Código | Faceta | Nome original | Polo alto | Itens diretos | Itens reversos |
|---|---|---|---|---|---|
| N1 | Ansiedade | Anxiety | preocupação, medo e tensão frequentes | 1, 31, 61, 91 | nenhum |
| N2 | Raiva | Anger | irritação fácil e perda de paciência | 6, 36, 66 | 96 |
| N3 | Depressão | Depression | tristeza, desânimo e pouca estima por si | 11, 41, 71 | 101 |
| N4 | Embaraço | Self-Consciousness | desconforto e inibição diante dos outros | 16, 46, 76 | 106 |
| N5 | Imoderação | Immoderation | dificuldade de conter vontades e excessos | 21 | 51, 81, 111 |
| N6 | Vulnerabilidade | Vulnerability | sensação de não dar conta sob pressão | 26, 56, 86 | 116 |
| E1 | Cordialidade | Friendliness | facilidade de fazer amizade e de se aproximar | 2, 32 | 62, 92 |
| E2 | Gregarismo | Gregariousness | gosto por grupos grandes e por muita gente | 7, 37 | 67, 97 |
| E3 | Assertividade | Assertiveness | tomar a frente e conduzir os outros | 12, 42, 72 | 102 |
| E4 | Nível de atividade | Activity Level | ritmo intenso e tempo sempre ocupado | 17, 47, 77 | 107 |
| E5 | Busca de sensações | Excitement-Seeking | procura de emoção, aventura e risco | 22, 52, 82, 112 | nenhum |
| E6 | Alegria | Cheerfulness | bom humor, entusiasmo e prazer de viver | 27, 57, 87, 117 | nenhum |
| O1 | Imaginação | Imagination | vida imaginativa rica e gosto por fantasiar | 3, 33, 63, 93 | nenhum |
| O2 | Interesses artísticos | Artistic Interests | valor dado à arte e à beleza | 8, 38 | 68, 98 |
| O3 | Emotividade | Emotionality | atenção às próprias emoções e às dos outros | 13, 43 | 73, 103 |
| O4 | Gosto pela variedade | Adventurousness | preferência pelo novo e pela mudança | 18 | 48, 78, 108 |
| O5 | Intelecto | Intellect | gosto por ideias, teorias e leitura difícil | 23 | 53, 83, 113 |
| O6 | Liberalismo | Liberalism | disposição a questionar convenção, autoridade e tradição | 28, 58 | 88, 118 |
| A1 | Confiança | Trust | crença na boa intenção e na palavra dos outros | 4, 34, 64 | 94 |
| A2 | Moralidade | Morality | recusa de explorar, enganar ou atrapalhar os outros | nenhum | 9, 39, 69, 99 |
| A3 | Altruísmo | Altruism | cuidado ativo com os outros | 14, 44 | 74, 104 |
| A4 | Cooperação | Cooperation | recusa de briga, grito, insulto e vingança | nenhum | 19, 49, 79, 109 |
| A5 | Modéstia | Modesty | não se pôr acima dos outros nem se gabar | nenhum | 24, 54, 84, 114 |
| A6 | Compaixão | Sympathy | sensibilidade a quem está em situação pior | 29, 59 | 89, 119 |
| C1 | Autoeficácia | Self-Efficacy | sensação de ser capaz de concluir o que faz | 5, 35, 65, 95 | nenhum |
| C2 | Organização | Orderliness | coisas arrumadas e no lugar | 10 | 40, 70, 100 |
| C3 | Senso de dever | Dutifulness | cumprir promessas e regras e dizer a verdade | 15, 45 | 75, 105 |
| C4 | Esforço por realização | Achievement-Striving | trabalho duro e ir além do esperado | 20, 50 | 80, 110 |
| C5 | Autodisciplina | Self-Discipline | começar e levar adiante o planejado, sem desperdiçar tempo | 25, 55 | 85, 115 |
| C6 | Cautela | Cautiousness | pensar antes de agir e evitar a precipitação | nenhum | 30, 60, 90, 120 |

| Código | Domínio | Facetas | Itens | Reversos | Faixa da soma |
|---|---|---|---|---|---|
| N | Neuroticismo | N1 a N6 | 24 | 7 | 24 a 120 |
| E | Extroversão | E1 a E6 | 24 | 6 | 24 a 120 |
| O | Abertura à experiência | O1 a O6 | 24 | 12 | 24 a 120 |
| A | Amabilidade | A1 a A6 | 24 | 17 | 24 a 120 |
| C | Conscienciosidade | C1 a C6 | 24 | 13 | 24 a 120 |

Total: 120 itens, 55 reversos e 65 diretos.

---

## Pontuação

Regra única para todos os personagens: **soma**, sem média.

1. **Inverter o reverso.** Em item `reverso`, o valor que entra na conta é 6 menos a resposta: 1 vira 5, 2 vira 4, 3 fica 3, 4 vira 2 e 5 vira 1. Item `direto` entra como foi respondido.
2. **Faceta.** Soma dos 4 itens da faceta, depois da inversão. Faixa de 4 a 20.
3. **Domínio.** Soma das 6 facetas do domínio, que é o mesmo que a soma dos 24 itens dele. Faixa de 24 a 120.
4. **Por que soma.** O resultado é sempre um número inteiro, sem arredondamento, e cada número pode ser conferido a partir das respostas brutas.
5. **Ponto neutro.** Respostas todas iguais a 3 dão 12 em cada faceta e 72 em cada domínio.
6. **Sentido.** Em todo domínio e em toda faceta, soma alta quer dizer mais do traço que dá nome à escala: Neuroticismo alto é mais instabilidade emocional; Modéstia alta é mais modéstia.
7. **Sem normas.** A bateria não converte somas em percentil nem compara com população nenhuma. A leitura é relativa: um personagem contra os outros, e as facetas de um mesmo personagem entre si.
8. **Coerência.** Nas facetas que misturam itens diretos e reversos, se o personagem der 5 a um item direto e 5 a um reverso da mesma faceta (ou 1 e 1), o agente revê as duas respostas, porque o personagem concordou com força com frases opostas. A resposta só fica assim se o canon sustentar a contradição, e a justificativa da faceta diz isso.
9. **Quem calcula.** O agente respondente calcula as somas; quem revisa recalcula a partir das 120 respostas. Se os números divergirem, valem as respostas, e as somas são corrigidas.

---

## Formato de saída

O agente devolve exatamente o bloco abaixo, em texto simples: as 120 respostas na ordem, as 30 facetas na ordem da chave (N1 a N6, E1 a E6, O1 a O6, A1 a A6, C1 a C6) e os 5 domínios. Cada faceta leva uma frase de justificativa ancorada no canon: o que o personagem faz ou diz e em que arquivo isso está. Uma linha por item, de 1 a 120, sem pular nenhum, só números inteiros e nenhuma linha em branco dentro das seções.

```
PERSONAGEM: <nome>
MOMENTO DE REFERÊNCIA: <primeira aparição no jogo, último momento descrito no canon ou o fixado no despacho>
FONTES LIDAS: <caminhos dos arquivos de canon lidos>

RESPOSTAS
1: <1 a 5>
2: <1 a 5>
...
120: <1 a 5>

FACETAS
N1 | <soma de 4 a 20> | <uma frase de justificativa>
N2 | <soma de 4 a 20> | <uma frase de justificativa>
...
C6 | <soma de 4 a 20> | <uma frase de justificativa>

DOMÍNIOS
N | <soma de 24 a 120>
E | <soma de 24 a 120>
O | <soma de 24 a 120>
A | <soma de 24 a 120>
C | <soma de 24 a 120>
```

---

## Notas de tradução

- **Gênero.** A mesma frase serve para qualquer personagem, então a tradução evita adjetivo flexionado na primeira pessoa e usa verbo ou substantivo no lugar: "Estou sempre em atividade" (17, *busy*), "Estou sempre com tudo pronto" (25, *prepared*), "Adoro sonhar de olhos abertos" (63, *daydream*), "Prefiro estar só" (67, *alone*), "Eu me sinto bem comigo" (101, *comfortable with myself*) e "Tenho apego aos modos convencionais" (108, *attached*).
- **Política, itens 28 e 88.** No inglês dos Estados Unidos, *liberal political candidates* tem o sentido de candidatos progressistas. No português do Brasil, "liberal" costuma indicar liberalismo econômico, o que inverteria o item; por isso a tradução usa "progressistas" e, no item 88, "conservadores". Pelo mesmo motivo, a faceta O6 (Liberalismo) tem aqui o sentido psicológico de disposição a questionar convenção, autoridade e tradição, e não o sentido econômico.
- **Item 118.** *Tough on crime* virou "o crime deve ser combatido com rigor", sem adjetivo flexionado.
- **Item 21.** *Go on binges* virou "acessos de exagero, como comer ou gastar demais de uma só vez", sem referência a bebida.
- **Itens 29 e 119.** *The homeless* virou "pessoas em situação de rua"; *the needy*, "pessoas necessitadas".
- **Expressões idiomáticas.** "Deixar a fantasia correr solta" (33, *wild flights of fantasy*), "ficar na fossa" (71, *down in the dumps*), "ir levando" (80, *get by*) e "dar o troco" (109, *get back at others*).
- **Item 58.** Segue a redação *right or wrong* do questionário de conferência e de ipip.ori.org.
- **Nomes de facetas.** N4 *Self-Consciousness* é "Embaraço" (desconforto diante dos outros), e não "autoconsciência", que em português sugere conhecer a si. A6 *Sympathy* é "Compaixão", e não "simpatia", que em português quer dizer ser agradável. E1 *Friendliness* é "Cordialidade", para não colidir com o domínio Amabilidade. O4 *Adventurousness* é "Gosto pela variedade", para não se confundir com a faceta E5, que tem o item "Busco aventuras".

---

## Fontes

- **Instrumento.** Johnson, J. A. (2014). Measuring thirty facets of the Five Factor Model with a 120-item public domain inventory: Development of the IPIP-NEO-120. *Journal of Research in Personality*, 51, p. 78 a 89. DOI: [10.1016/j.jrp.2014.05.003](https://doi.org/10.1016/j.jrp.2014.05.003).
- **Itens.** International Personality Item Pool, [ipip.ori.org](https://ipip.ori.org/). Os itens do IPIP são de domínio público.
- **Conferência.** O repositório [github.com/chfhhd/ipip-neo-120-paper-pencil](https://github.com/chfhhd/ipip-neo-120-paper-pencil), de Christoph Hahn, com arquivos sob a licença CC-BY-SA 4.0, serviu só para conferir o texto dos itens. Nada do layout, das instruções ou das planilhas dele foi copiado para cá, e as normas americanas da planilha de análise dele não foram usadas.
- **Chave.** A chave de facetas e de itens reversos segue o conjunto aberto de itens [b5-johnson-120-ipip-neo-pi-r](https://github.com/alheimsins/b5-johnson-120-ipip-neo-pi-r) e foi conferida com a lista de itens por faceta de [ipip.ori.org](https://ipip.ori.org/30FacetNEO-PI-RItems.htm).
- **Tradução.** Própria deste projeto, fiel ao sentido de cada item.
