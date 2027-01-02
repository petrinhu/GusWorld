# Proposta: tabela de ligações entre as 13 áreas

**Status:** proposta do level designer de 23/12/2026. A tabela é aprovada pelo líder antes de qualquer mapa (decisão do líder de 23/12/2026), e nenhuma linha vale antes dessa aprovação. A coluna "Base" diz de onde cada linha vem: **decisão** do líder, com a data; **canon**, texto já aprovado, citado; ou **proposta** deste documento.

**Para que serve:** cada mapa precisa dizer para qual outro mapa cada porta leva. No editor de mapas, cada linha aprovada vira o destino de uma porta, e cada ponto de save vira um marcador nomeado (`docs/tech/contrato-mapa-glintfx.md` §2.3 e §7.4). A tabela não traz posição, casa nem identificador de mapa: tudo isso sai do editor de mapas (GW-05).

**Regras que a tabela segue:**

- Toda área se alcança desde o início (corte C-02 do GW-29). Nenhuma ligação entre áreas tem trava dura; o que se tranca é atalho, que encurta entre dois pontos já alcançáveis (`docs/design/mundo-topologia.md` §1 e §9).
- A única trava de acesso do jogo é a cadeia da última masmorra; as listas de encontros obrigatórios de cada ato são travas de história e não fecham ligação nenhuma (decisão do líder de 25/12/2026, entrada das 17:53; `docs/design/mundo-topologia.md` §1 e §6.1). Cada fechadura é mostrada antes da chave, e cada perna concluída ganha um atalho permanente (decisão do líder de 23/12/2026; seção 3).
- Cada saída de área é sinalizada no próprio cenário, sempre do mesmo jeito (decisão do líder de 23/12/2026).
- Em toda dungeon, nenhum castigo de um erro faz o jogador andar mais de 89 s no Fácil e 144 s no Médio para tentar de novo, e o Difícil e o Hardcore ficam sem teto (decisão do líder de 23/12/2026). Os pontos de save e os atalhos que abrem por dentro respeitam esse teto.

## 1. Ligações entre áreas

Toda ligação tem volta, salvo quando a coluna diz outra coisa.

| # | De | Para | Porta | Aberta desde o início, ou o que abre | Volta | Base |
|---|---|---|---|---|---|---|
| 1 | Distritos Inferiores | Núcleo Metropolitano (Edifício Vance) | a porta da rua e a escada do prédio, em uma tela | aberta | sempre aberta | decisão de 23/12/2026 |
| 2 | Distritos Inferiores | Núcleo Metropolitano | a escadaria da Praça da Compilação, que é do Núcleo, acima do bairro baixo | aberta | sim | proposta sobre a decisão de 23/12/2026 |
| 3 | Distritos Inferiores | Dutos Infernais | a boca do Pátio de Sucata, na metade norte do bairro | aberta | sim | decisão de 23/12/2026 |
| 4 | Distritos Inferiores | Periferia | o portão sul, pela metade sul do bairro (arena e corredor do Gambito) | aberta | sim | canon (`PLACES.md`; rascunho dos Distritos, referência de intenção); direto, sem passar pelo Mercado, que é a outra rota (linha 5; decisão do líder de 30/12/2026) |
| 5 | Núcleo Metropolitano | Periferia | o Mercado da Sucata Honesta, a charneira | aberta | sim | canon (`PLACES.md`; `01-cidade-cyber-gotica.md` §9) |
| 6 | Núcleo Metropolitano | Dutos Infernais | o Posto FIR, na entrada do nível 1 | credencial, painel hackeado (sub-quest de Knowledge Bronze) ou a Brecha do Setor 4-Norte, que o Cauã ensina e que vira atalho permanente depois do arco dele | sim | canon (`04-dutos-infernais.md` §2.2, §2.4, §7) |
| 7 | Dutos Infernais | Núcleo Metropolitano (masmorra sob o Edifício Vance) | a porta soterrada; lugar proposto: os destroços da Subestação 7, onde o laboratório FIR ficou sob os escombros | visível do lado dos Dutos desde o início, soterrada; abre quando o Cauã termina o arco dele. Tranca só este atalho: a masmorra se entra pelo alçapão sob o tapete do Gus, no subsolo do Edifício Vance | depois de aberta, dos dois lados para sempre; do lado do Vance, invisível até abrir | decisões de 06/09/2026 e de 23/12/2026; lugar: proposta |
| 8 | Núcleo Metropolitano | Zona do Silêncio | a Avenida Ressoante, com postes cromados do lado da cidade e de ferro escuro do lado do distrito | aberta | sim | canon (`07-zona-do-silencio.md` §9) |
| 9 | Núcleo Metropolitano | Setor Mirage | a decidir: as duas áreas são vizinhas, e a luz e o som do Mirage vazam no Núcleo | aberta | sim | canon da vizinhança (`01-cidade-cyber-gotica.md` §9); porta: proposta |
| 10 | Núcleo Metropolitano | Orla Recursiva | o arco do Anel Verde, na fronteira leste; o Anel Verde não é nenhuma das 13 áreas e fica como passagem | aberta; o pedágio dos drones FIR sempre se paga, e o jogo dá um jeito de juntar o valor (decisão do líder de 25/12/2026, entrada das 17:58); que jeito é esse: em aberto, aguarda o líder | sim | canon (`01-cidade-cyber-gotica.md` §2 e §9; `02-selve-sombria.md` §9) |
| 11 | Periferia | Ferrovelhos | contíguas, divididas em dois mapas | aberta | sim | canon (`mundo-topologia.md` §2) |
| 12 | Periferia | Zona do Silêncio | a borda do quintal da família Neumann | aberta | sim | proposta (`06-periferia.md` §9 dá a Zona como vizinha) |
| 13 | Dutos Infernais | Setor Mirage | o Duto Periférico Norte, até a rachadura sob o nível -3 das Catacumbas, dentro da masmorra do Festival | só o Cauã conhece; usada na sub-quest da Iara com o Cauã | sim | canon (`04-dutos-infernais.md` §9; `05-setor-mirage.md` §9) |
| 14 | Dutos Infernais | Zona do Silêncio | a boca de inspeção esquecida, até a Estação Espelho Acústico | só o Cauã conhece | sim | canon (`04-dutos-infernais.md` §9; `07-zona-do-silencio.md` §9) |
| 15 | Dutos Infernais | Ferrovelhos | a rota dos caminhões FIR e as rotas de telhado entre as oficinas Era 2 e os dutos | aberta; a patrulha FIR é risco, não tranca | sim | proposta sobre `04-dutos-infernais.md` §9 e `06-periferia.md` §9, que descrevem as rotas sem a porta; se a ponta é nos Ferrovelhos ou na Periferia, a decidir |
| 16 | Ferrovelhos | Montadora Confluência | a linha de sucata que abastece a Montadora | abre ao concluir a perna do traje (seção 3) | sim | proposta (`21-helion-tusk.md`: a Montadora usa sucata da FIR e dos Ferrovelhos) |
| 17 | Orla Recursiva | Selve Sombria | a Trilha dos Pioneiros | aberta | sim | canon (`02-selve-sombria.md` §9) |
| 18 | Orla Recursiva | Catedrais Neo-Sylvania | a Catedral Menor de Atelaiá, na borda norte da Orla | aberta | sim | canon (`02-selve-sombria.md` §9) |
| 19 | Selve Sombria | Catedrais Neo-Sylvania | a Catedral Submersa, no Pântano de Markov | aberta | sim | canon (`02-selve-sombria.md` §9) |
| 20 | Selve Sombria | Selve Profunda | a travessia do Pântano de Markov | aberta | sim | canon (`02-selve-sombria.md` §9; `08-selve-profunda.md` §9) |
| 21 | Selve Profunda | Montadora Confluência | a borda da Selve Profunda | aberta | sim | canon (`21-helion-tusk.md`) |
| 22 | Selve Profunda (coração da floresta) | Núcleo Metropolitano (debaixo da Cúpula Sterling) | as drenagens por onde o Patch-Zero fugiu da Cúpula | abre no fim da viagem, no coração da floresta | sem volta até a última luta acabar; depois, atalho permanente dos dois lados | decisão de 23/12/2026; drenagens: canon (`08-selve-profunda.md` §5) |
| 23 | Zona do Silêncio | Dutos Infernais | a Área faraday, entre as duas | livre até a Área faraday, sem carta (decisão do líder de 26/12/2026, 15:11); da área até a Zona do Silêncio, a decidir | sim, como atalho | proposta; a área é a entrada da primeira dungeon, ligada aos Dutos (decisão do líder de 26/12/2026, 14:20), e a carta da gaiola abre só o lugar secreto dela, numa volta depois (decisão do líder de 26/12/2026, 15:11); a ligação com a Zona do Silêncio segue proposta |

Nenhuma ligação nova liga as Catedrais aos Dutos nem a Selve Profunda aos Dutos, ao Mirage ou à Periferia: os textos de ambiente dizem que não há passagem entre eles.

## 2. Tipo de lugar para salvar

Os três tipos são decisão do líder de 23/12/2026, com a regra em `docs/design/mecanicas/save-por-local.md` §1: **lugar seguro**, salva onde quiser; **área aberta perigosa**, salva só nos pontos fixos que o level design põe antes de cada trecho tenso; **masmorra**, com a regra da masmorra. A escolha por área e por interior é proposta.

| Área | Tipo | Por quê |
|---|---|---|
| Distritos Inferiores | lugar seguro | bairro de gente, sem luta na primeira missão |
| Núcleo Metropolitano | lugar seguro | o centro, com a casa do Gus; a Cúpula tem regra própria, abaixo |
| Setor Mirage | lugar seguro | distrito habitado, com a praça que serve de centro menor |
| Periferia | lugar seguro | bairro habitado; a patrulha FIR da rua é luta que se evita |
| Ferrovelhos | lugar seguro | oficinas e mercado; a luta fica no reduto, que é masmorra |
| Montadora Confluência | lugar seguro | lugar de encontro e de bancada, sem masmorra; a decidir, por estar na borda da floresta |
| Dutos Infernais | área aberta perigosa | patrulhas e níveis escuros; o QG dos Runners é lugar seguro |
| Zona do Silêncio | área aberta perigosa | distrito morto, cheio de ruína |
| Orla Recursiva | área aberta perigosa | a borda onde a floresta começa |
| Selve Sombria | área aberta perigosa | floresta com fauna hostil |
| Catedrais Neo-Sylvania | área aberta perigosa | as trilhas da mata entre as catedrais; as catedrais em uso são lugar seguro |
| Selve Profunda | área aberta perigosa | o fim da viagem; o vilarejo do Pelicano Branco é lugar seguro |
| Área faraday | tipo sem decisão: a área é própria (decisão do líder de 26/12/2026, 14:20, em `docs/decisoes-do-lider.md`) | é a entrada da primeira dungeon, ligada aos Dutos (decisão do líder de 26/12/2026, 14:20) |

| Interior ou lugar | Tipo |
|---|---|
| Todas as masmorras | masmorra: todas com interferência, sem save nem mini-mapa lá dentro, a não ser com a carta Gaiola de Faraday equipada ou com a fonte destruída (`save-por-local.md` §1.2 e §2) |
| A casa do Gus, no Edifício Vance | lugar seguro |
| Os 20 interiores dos mestres | lugar seguro |
| O QG dos Runners, o vilarejo do Pelicano Branco e as catedrais em uso | lugar seguro |
| Os três andares da Biblioteca Cintilante (`docs/narrative/biblioteca-cintilante.md`) | lugar seguro (proposta de 30/12/2026) |
| Lugar secreto de superfície | o tipo da área onde fica |
| Área secreta dentro de masmorra | a regra da masmorra que a contém |
| Cena de clímax de área (`mundo-topologia.md` §4.2) | sem save durante a cena, com ponto fixo antes dela |
| A Cúpula Sterling, na última luta | ponto fixo antes da arena, e o ponto de retomada entre as duas lutas (decisão do líder de 23/12/2026) |

## 3. Atalho por perna da cadeia da última masmorra

A cadeia está em `docs/design/dungeons/kola-sg3-12262-espelho-obsidiana.md` §3. Que cada perna concluída ganhe um atalho permanente é decisão do líder de 23/12/2026; qual atalho, e onde, é proposta. O lugar de cada um sai do editor de mapas, e o número de atalhos do mundo segue para a produção (`mundo-topologia.md` §9).

| Perna | Fechadura, vista antes da chave | Atalho permanente ao concluir |
|---|---|---|
| Primeira descida | o calor do fundo, antes do traje | uma passagem da linha do calor de volta à entrada da masmorra, que só abre por dentro |
| O traje | | a linha de sucata entre os Ferrovelhos e a Montadora (linha 16), que encurta a viagem da cidade à borda da floresta |
| Segunda descida | a porta em forma de disco, antes do disco de ouro | usa o atalho da primeira descida |
| A masmorra sob o Edifício Vance | | uma saída do fundo dela de volta ao subsolo do Vance, que só abre por dentro; a porta soterrada já a liga aos Dutos (linha 7) |
| A Biblioteca Cintilante | | um caminho da Biblioteca à entrada da masmorra, que abre do lado da Biblioteca |

## 4. O que fica para o líder

1. Aprovar ou mudar cada linha marcada "proposta", e o tipo de lugar de cada área e interior.
2. As portas a decidir: Núcleo e Mirage; a ponta da rota dos caminhões; a porta entre a Área faraday e os Dutos, que o líder ligou em 26/12/2026, 14:20, e que abre sem carta (decisão do líder de 26/12/2026, 15:11).
3. O jeito de juntar o valor do pedágio do Anel Verde, que sempre se paga (decisão do líder de 25/12/2026, entrada das 17:58).
4. Fechado em 30/12/2026: o Mercado fica entre o Núcleo e a Periferia, como no `PLACES.md`, e o portão sul dos Distritos Inferiores leva direto à Periferia (decisão do líder de 30/12/2026). São duas rotas para a Periferia (linhas 4 e 5).
5. O lugar da porta soterrada e da Subestação 7, que dois textos põem em lugares diferentes (`04-dutos-infernais.md` §9; `PLACES.md`).
6. Se o jogador pode achar o alçapão sob o tapete do Gus, que o próprio Gus nunca notou, antes de a missão da Kola-SG3-12262 apontar para ele, no Ato 3 (`subsolo-vance-disco-de-ouro.md` §1 e §4). A porta soterrada tranca só o atalho da linha 7, e a cadeia da última masmorra é a única trava de acesso (decisão do líder de 23/12/2026).
7. Se a ligação por baixo entre a face de cada catedral menor na cidade e a raiz dela na floresta (decisão do líder de 23/12/2026; `sinopse.md`, Catedrais Neo-Sylvania) é uma passagem que o jogador anda, entre quais áreas, e se entra nesta tabela como ligação ou como atalho.

**Última revisão:** 30/12/2026: as duas rotas para a Periferia (linha 4 e seção 4, item 4), pela decisão do líder de 30/12/2026. Revisão anterior: 30/12/2026: a regra das masmorras sem número, porque a conta mudou, e o tipo de lugar proposto para a Biblioteca Cintilante (seção 2), pela quinta leva de decisões do líder de 30/12/2026. Revisão anterior: 26/12/2026, 15:11: a entrada da Área faraday livre, sem carta, e a carta da gaiola só para o lugar secreto dela, numa volta depois (linha 23 e seção 4, item 2), pela decisão do líder de 26/12/2026, 15:11.
