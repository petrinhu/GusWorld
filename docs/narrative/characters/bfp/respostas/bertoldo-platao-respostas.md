# Bertoldo "Platão" Caím: respostas à bateria IPIP-NEO-120

> **Personagem:** Bertoldo "Platão" Caím, 62 anos, técnico aposentado da Era 2, NPC ambiental do Núcleo Metropolitano e guia do Vertical Slice, não companion (CHARS.md:119; ficha:13; árvore:17). O inventário o registra com o apelido "Platão" e o rótulo "Seu Bertoldo", como NPC ambiental com ficha (CHARS.md:121), e o aponta como "Bertoldo Platão" na lista de NPCs com ficha da seção 10, com a ficha e este perfil; o nome e o status foram os conflitos 1 e 5, decididos pelo líder em 22/12/2026.
>
> **Momento de referência:** a primeira aparição no jogo, que é o primeiro encontro do Vertical Slice: o banco da Praça da Compilação, de manhã, no horário dele (7h a 9h), na visita de estreia da árvore de diálogo, do nó n0_greet ao n3_reconverge, com o Gus sozinho e na janela de 0:45 a 1:30 do onboarding (árvore §1, §2, §6 e §8; onboarding-vs:81; grafo; falas:544 a :569). **Entram:** o hábito anterior descrito no inventário e no ambiente (o mesmo banco toda manhã, o jornal de papel, a erudição cansada sobre os engenheiros da Era 2 e o papel de aliado passivo: CHARS.md:119; env01:82); o gancho de Knowledge baixa do bestiário (bestiário:395); o tom que a árvore fixa para ele (árvore:15 e :49); as seis falas dele no grafo, inclusive as dos três ramos, cada uma dita só se o jogador escolher o ramo; o apelido de deboche que o bairro já usa antes do jogo (ficha:26; decisões:155); e o hábito de guardar coisa antiga no armário (antologia da Gargi:58; ficha:48), só como hábito, porque a data em que a Vanda leva a placa à Gargi não está fixada em relação ao Vertical Slice. **Fica de fora:** as revisitas n7 e n8a a n8c (stubs fora de escopo, grafo:22 a :26); os ganchos de Knowledge média e alta (bestiário:395); a volta à cidade e a revelação, nas versões A e B (ficha §3 e §8); o aparelho e a confirmação de referência (ficha §7); e todo o saber sobre o Timeu e o Demiurgo, que ele não tem no primeiro encontro e só ganha depois (conflito 2, decidido pelo líder em 22/12/2026). O texto do mockup 05, que a própria página marca como placeholder, também não entra.
>
> **Duas rodadas:** a rodada 1 (autoimagem) responde como o Bertoldo se vê a sós, de boa-fé, naquele momento: o velho técnico do banco que lembra a Era 2, que se tem por contido ("não sou de conversa fiada") e que sabe que o bairro o chama de Platão por deboche. A rodada 2 (comportamento) responde pelo que o canon mostra que ele faz, como registraria um observador atento que conhece o hábito dele no bairro e o vê na conversa com o Gus. Ele se compara com os aposentados da idade dele no Núcleo, não com o Gus (regra 3). A bateria é `docs/narrative/characters/bfp/bateria-bfp.md`: escala de 1 a 5, reverso como 6 menos a resposta, soma por faceta (4 a 20) e por domínio (24 a 120).
>
> **Canon fino:** no momento de referência, o canon do Bertoldo cabe em seis falas curtas, uma linha de inventário, uma de ambiente, uma de bestiário, o tom da árvore e o apelido da ficha. Por isso 81 dos 120 itens ficam em 3 nas duas rodadas, como lacuna, e as diferenças entre as rodadas são pequenas. O perfil é raso por falta de canon, não por neutralidade do personagem: ele fica utilizável quando a ficha ganhar as cenas que faltam.
>
> **Conta:** as somas foram calculadas pelo script `conta.py`, da pasta de trabalho do agente (`/var/tmp/builds/claude-1000/-home-petrus-IDrive-Documentos-projetos-claudebrain-Projects-GusWorld/66fec387-d549-4d64-adc3-1607854b0dcb/scratchpad/bertoldo_persona/`), que relê a chave da tabela da bateria (confere 120 itens, 55 reversos e a fórmula de faceta) e relê as 120 respostas de cada rodada deste próprio arquivo. Cada domínio é conferido duas vezes, pela soma dos 24 itens e pela soma das 6 facetas. A regra 8 foi verificada por código: nenhuma faceta tem 5 e 5, nem 1 e 1, entre item direto e item reverso. O mesmo script conferiu que os números escritos aqui batem com o recálculo.
>
> **Itens sem base no canon:** recebem 3 e vão por número para a seção "Lacunas e conflitos do canon". A lista é a mesma nas duas rodadas. Os itens em 3 que têm base (mista ou de conflito) estão separados lá.
>
> **Premissa que não se aplica (regra 5):** festa grande é a Festa da Compilação (timeline.md:111); arte e museu são a placa cerimonial e o átrio da Universidade Pública (PLACES.md:120); pessoas em situação de rua e necessitadas são a gente que a praça viu sair e não voltar do jeito que foi (falas:569), usada só no item 59. Voto, crime, quarto e trabalho não têm equivalente no canon dele: ficam em 3, como lacuna.
>
> **Faixas:** as do despacho. Domínios: muito baixo de 24 a 39, baixo de 40 a 55, médio de 56 a 88, alto de 89 a 104, muito alto de 105 a 120. Facetas: muito baixo de 4 a 6, baixo de 7 a 9, médio de 10 a 14, alto de 15 a 17, muito alto de 18 a 20. Soma exatamente num corte vai à faixa do centro.
>
> **Abreviações nas justificativas:** ficha = `docs/narrative/characters/bertoldo-platao.md`; árvore = `docs/design/narrativa/dialogue-tree-npc-intro.md`; falas = `resources/translations/pt_br.md` (chaves DIALOGUE_NPC_INTRO_*, o texto de cada fala na linha citada); grafo = `resources/dialogues/npc_intro_bertoldo.gw.text`; env01 = `docs/narrative/environments/01-cidade-cyber-gotica.md`; bestiário = `docs/narrative/diary/entries-fichas-bestiary.md`; antologia da Gargi = `docs/narrative/deep/antologia/11-gargi-vance-mae.md`; decisões = `docs/decisoes-do-lider.md`; blockout = `docs/design/levels/blockout-distritos-inferiores.md`; onboarding-vs = `docs/design/mecanicas/onboarding-vs.md`; os demais caminhos são relativos a `docs/narrative/`, salvo `CHARS.md` e `PLACES.md`, na raiz. O Bertoldo não tem deep nem antologia próprios.
>
> **Ferramenta de escrita, não instrumento clínico:** vale o aviso da bateria. O perfil descreve um personagem fictício e serve só para comparar personagens entre si.

---

## Resumo

| Domínio | Rodada 1, autoimagem | Rodada 2, comportamento |
|---|---|---|
| N Neuroticismo | 66 (médio) | 70 (médio) |
| E Extroversão | 68 (médio) | 69 (médio) |
| O Abertura à experiência | 78 (médio) | 78 (médio) |
| A Amabilidade | 78 (médio) | 77 (médio) |
| C Conscienciosidade | 74 (médio) | 73 (médio) |

| Faceta | Rodada 1, autoimagem | Rodada 2, comportamento |
|---|---|---|
| N1 Ansiedade | 11 (médio) | 12 (médio) |
| N2 Raiva | 11 (médio) | 11 (médio) |
| N3 Depressão | 11 (médio) | 12 (médio) |
| N4 Embaraço | 11 (médio) | 11 (médio) |
| N5 Imoderação | 11 (médio) | 13 (médio) |
| N6 Vulnerabilidade | 11 (médio) | 11 (médio) |
| E1 Cordialidade | 14 (médio) | 14 (médio) |
| E2 Gregarismo | 12 (médio) | 12 (médio) |
| E3 Assertividade | 9 (baixo) | 9 (baixo) |
| E4 Nível de atividade | 10 (médio) | 10 (médio) |
| E5 Busca de sensações | 12 (médio) | 12 (médio) |
| E6 Alegria | 11 (médio) | 12 (médio) |
| O1 Imaginação | 12 (médio) | 12 (médio) |
| O2 Interesses artísticos | 15 (alto) | 15 (alto) |
| O3 Emotividade | 14 (médio) | 13 (médio) |
| O4 Gosto pela variedade | 9 (baixo) | 8 (baixo) |
| O5 Intelecto | 16 (alto) | 18 (muito alto) |
| O6 Liberalismo | 12 (médio) | 12 (médio) |
| A1 Confiança | 12 (médio) | 12 (médio) |
| A2 Moralidade | 13 (médio) | 13 (médio) |
| A3 Altruísmo | 15 (alto) | 14 (médio) |
| A4 Cooperação | 12 (médio) | 12 (médio) |
| A5 Modéstia | 13 (médio) | 13 (médio) |
| A6 Compaixão | 13 (médio) | 13 (médio) |
| C1 Autoeficácia | 12 (médio) | 12 (médio) |
| C2 Organização | 12 (médio) | 12 (médio) |
| C3 Senso de dever | 13 (médio) | 12 (médio) |
| C4 Esforço por realização | 12 (médio) | 12 (médio) |
| C5 Autodisciplina | 12 (médio) | 12 (médio) |
| C6 Cautela | 13 (médio) | 13 (médio) |

O que o perfil diz, dentro do pouco canon que há: um velho que fala pouco por iniciativa própria (E3 baixo), preso à rotina e ao que é antigo (O4 baixo), que vê valor no que ninguém mais olha (O2 alto) e que vive de ideias (O5 alto, muito alto no comportamento). O resto fica no meio por falta de base.

---

## Rodada 1: autoimagem

```
PERSONAGEM: Bertoldo "Platão" Caím
MOMENTO DE REFERÊNCIA: primeira aparição no jogo: 62 anos, primeiro encontro do Vertical Slice no banco da Praça da Compilação, de manhã, visita de estreia da árvore de diálogo (n0_greet a n3_reconverge), com o Gus sozinho, antes do primeiro Scan pela árvore (árvore §1, §2, §6 e §8; grafo; falas:544 a :569)
FONTES LIDAS: CHARS.md (linhas 64, 86, 119, 238, 324 a 333, seção Substitutos rejeitados e seção 10); docs/narrative/characters/bertoldo-platao.md (inteira); docs/decisoes-do-lider.md (linhas 155 e 221); docs/design/narrativa/dialogue-tree-npc-intro.md (inteira); resources/dialogues/npc_intro_bertoldo.gw.text (inteiro); resources/translations/pt_br.md (linhas 540 a 569 e 904 a 905); resources/translations/en_intl.md (linhas 368 e 683); docs/narrative/environments/01-cidade-cyber-gotica.md (§5 e §6, linhas 70 a 89); docs/narrative/diary/entries-fichas-bestiary.md (§3, linhas 389 a 396); docs/narrative/deep/antologia/11-gargi-vance-mae.md (§IV e §V); docs/narrative/timeline.md (Eras 2 e 3, linhas 99 a 150); docs/narrative/in-world-docs.md (Documento 18 e tabela da linha 1035; nenhuma citação do Bertoldo); docs/narrative/characters/party.md e docs/narrative/comic-reliefs.md (busca por Bertoldo: sem cena com ele; comic-reliefs.md:111 só cita o formato do diálogo dele); docs/design/gus-abertura.md (§2 e §13); docs/design/mecanicas/onboarding-vs.md (linhas 80 e 81); docs/design/levels/blockout-distritos-inferiores.md (linhas 61, 127, 139 e 238); docs/design/mockups/05-dialogo-bertoldo-retrato-real.html (texto); PLACES.md (linha 120); docs/art/sprites-inventory.md e resources/prompts_images/feitos/SEU_BERTOLDO_CAIM_IMAGEPROMPT.md (só para o conflito 16); docs/tech/spec-gw-text.md e docs/_processo/candidatos-revogacao.md (trechos sobre o arquivo de diálogo dele)

RESPOSTAS
1: 3
2: 3
3: 3
4: 3
5: 3
6: 3
7: 3
8: 4
9: 3
10: 3
11: 2
12: 2
13: 4
14: 4
15: 3
16: 3
17: 3
18: 2
19: 3
20: 3
21: 3
22: 3
23: 4
24: 2
25: 3
26: 2
27: 2
28: 3
29: 3
30: 2
31: 3
32: 4
33: 3
34: 3
35: 3
36: 3
37: 3
38: 5
39: 3
40: 3
41: 3
42: 2
43: 4
44: 4
45: 4
46: 3
47: 2
48: 4
49: 3
50: 3
51: 3
52: 3
53: 2
54: 3
55: 3
56: 3
57: 3
58: 3
59: 4
60: 3
61: 2
62: 2
63: 3
64: 3
65: 3
66: 2
67: 3
68: 3
69: 2
70: 3
71: 3
72: 3
73: 3
74: 2
75: 3
76: 2
77: 3
78: 3
79: 3
80: 3
81: 3
82: 3
83: 2
84: 3
85: 3
86: 3
87: 3
88: 3
89: 3
90: 3
91: 3
92: 3
93: 3
94: 3
95: 3
96: 3
97: 3
98: 3
99: 3
100: 3
101: 3
102: 4
103: 3
104: 3
105: 3
106: 3
107: 4
108: 4
109: 3
110: 3
111: 4
112: 3
113: 2
114: 3
115: 3
116: 3
117: 3
118: 3
119: 3
120: 3

FACETAS
N1 | 11 | Ele diz ao menino que "Perigo tem em toda esquina" e manda seguir reto (falas:563), o que para ele é constatação e não medo (item 61); a despedida sobre a gente que não voltou (falas:569) ele chama de experiência, não de temor (item 31 em 3); itens 1 e 91 sem base.
N2 | 11 | Fecha a conversa seca com um "Vai." sem impaciência, e a árvore lê o ramo como respeito ao silêncio (falas:566; árvore:49), item 66; itens 6, 36 e 96 sem base.
N3 | 11 | Não se vê triste: a reticência de "Essa cidade... nunca soube dormir direito" (falas:545) é, para ele, comentário sobre a cidade e não sobre si (item 11); itens 41, 71 e 101 sem base.
N4 | 11 | Puxa conversa com um menino desconhecido logo cedo (falas:545), item 76; itens 16, 46 e 106 sem base, porque o canon não diz como ele recebe o deboche do bairro (ficha:26).
N5 | 11 | A sós, ele se tem por contido: "Também não sou de conversa fiada" (falas:566), item 111 (o item fala de vontades, e aqui a vontade em jogo é a de falar); para ele, o que fala no banco não é conversa fiada; itens 21, 51 e 81 sem base.
N6 | 11 | Fala de perigo em toda esquina sem alarme nenhum (falas:563), item 26; itens 56, 86 e 116 sem base.
E1 | 14 | Cumprimenta o menino com naturalidade (falas:545), item 32, e passa as manhãs no banco da praça que o blockout chama de coração social do bairro (env01:82; blockout:61), item 62; o tom seco e o subtexto (árvore:15) deixam o item 92 no meio; item 2 sem base, porque o "tio" da Vanda não está decidido (ficha:21).
E2 | 12 | Lê o jornal sozinho, mas no meio da praça (env01:82), o que deixa o item 67 no meio; o item 37 fica em 3 pelo conflito 3 (fala demais ou fala pouco), que o líder decidiu depois da medição (B3: fala demais com o bairro), e por isso fica para o líder; itens 7 e 97 sem base.
E3 | 9 | Vê-se como quem não se mete: é o aliado passivo que só fala se o Gus parar (env01:82), itens 12 e 102, e aponta a direção sem conduzir ("Segue reto que o resto se mostra", falas:563), item 42; item 72 sem base.
E4 | 10 | Passa duas horas sentado no mesmo banco toda manhã (env01:82; CHARS.md:119), itens 47 e 107; itens 17 e 77 sem base.
E5 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569): o canon não o mostra diante de risco nem de aventura.
E6 | 11 | Vê-se como o velho de erudição cansada (env01:82; ficha:15), item 27; o jogo de deixar o menino descobrir (falas:560) ele não conta como diversão própria, item 57 em 3; item 117 em 3 por base mista (vê o bom no menino, falas:548, e a perda na praça, falas:569); item 87 sem base.
O1 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569): a imaginação dele não aparece no primeiro encontro, e a camada do Timeu fica fora da janela (conflito 2).
O2 | 15 | Aponta "Aquilo ali, ninguém mais para pra olhar" (falas:548), item 38, e fala da assinatura da placa da Era 2 como coisa cujo valor os mais novos não alcançam (env01:82), item 8, que fica para o líder porque o gancho da placa passou para uma revisita (conflito 6); itens 68 e 98 sem base.
O3 | 14 | Diz, no gancho da Lin Tórun, "Nostalgia é isso, moço" (env01:82; bestiário:395), isto é, se tem por quem sente fundo, item 13, que fica para o líder porque esse gancho passou para uma revisita (conflito 6); lê o menino pelo gesto de parar ("Você parou. Isso já diz alguma coisa sobre você", falas:548), item 43; itens 73 e 103 sem base.
O4 | 9 | Mesmo banco e mesma hora toda manhã (env01:82), item 18; jornal de papel numa cidade de neon (env01:82), item 108; guarda coisa antiga no armário (antologia da Gargi:58; ficha:48), item 48; item 78 sem base.
O5 | 16 | Comenta os engenheiros da Era 2 com erudição (env01:82), item 23, e é o "velho erudito" do banco (ficha:15), item 83; sabe que o bairro o chama de Platão porque ele filosofa (ficha:26), mas não se vê como teórico, itens 53 e 113 em 2; a herança do texto não entra (conflito 2).
O6 | 12 | Sem base na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569): o canon não registra opinião dele sobre autoridade, voto ou crime, e as ideias de Platão na voz são da camada posterior (ficha:91; conflito 2), item 58.
A1 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569): o canon não mostra se ele confia ou desconfia de alguém.
A2 | 13 | Dá informação de graça a quem para para conversar (env01:82), item 69; itens 9, 39 e 99 sem base.
A3 | 15 | Oferece o que sabe a quem para (env01:82), item 14, com o afeto seco que a árvore descreve (árvore:15), item 44, e respeita o silêncio de quem só acena (árvore:49), item 74; item 104 sem base.
A4 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569): nenhuma briga, grito, insulto ou revanche no canon.
A5 | 13 | Trata o Gus como adulto pequeno, sem infantilizar (árvore:15), item 24; itens 54, 84 e 114 sem base.
A6 | 13 | Lamenta a gente que a praça viu sair e não voltar do jeito que foi (falas:569), item 59; itens 29, 89 e 119 sem base.
C1 | 12 | Sem base na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569): o canon não diz como ele trabalhava nem como dá conta do que faz hoje.
C2 | 12 | Sem base na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569); o armário da placa (antologia da Gargi:58) diz que ele guarda, não que arruma.
C3 | 13 | Vê-se como quem não mente, só cala o que estragaria a graça ("Se eu contasse, estragava a graça", falas:560), item 45; itens 15, 75 e 105 sem base.
C4 | 12 | Sem base na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569): aposentado, sem trabalho descrito no canon.
C5 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
C6 | 13 | Manda o menino olhar direito antes de concluir ("Olha direito, moço", falas:560), item 30; itens 60, 90 e 120 sem base.

DOMÍNIOS
N | 66
E | 68
O | 78
A | 78
C | 74
```

---

## Rodada 2: comportamento

```
PERSONAGEM: Bertoldo "Platão" Caím
MOMENTO DE REFERÊNCIA: o mesmo da rodada 1, visto por um observador atento que conhece o hábito dele no bairro
FONTES LIDAS: as mesmas da rodada 1

RESPOSTAS
1: 3
2: 3
3: 3
4: 3
5: 3
6: 3
7: 3
8: 4
9: 3
10: 3
11: 3
12: 2
13: 3
14: 3
15: 3
16: 3
17: 3
18: 1
19: 3
20: 3
21: 3
22: 3
23: 4
24: 2
25: 3
26: 2
27: 2
28: 3
29: 3
30: 2
31: 4
32: 4
33: 3
34: 3
35: 3
36: 3
37: 3
38: 5
39: 3
40: 3
41: 3
42: 2
43: 4
44: 4
45: 3
46: 3
47: 2
48: 4
49: 3
50: 3
51: 3
52: 3
53: 1
54: 3
55: 3
56: 3
57: 4
58: 3
59: 4
60: 3
61: 2
62: 2
63: 3
64: 3
65: 3
66: 2
67: 3
68: 3
69: 2
70: 3
71: 3
72: 3
73: 3
74: 2
75: 3
76: 2
77: 3
78: 3
79: 3
80: 3
81: 3
82: 3
83: 2
84: 3
85: 3
86: 3
87: 3
88: 3
89: 3
90: 3
91: 3
92: 3
93: 3
94: 3
95: 3
96: 3
97: 3
98: 3
99: 3
100: 3
101: 3
102: 4
103: 3
104: 3
105: 3
106: 3
107: 4
108: 4
109: 3
110: 3
111: 2
112: 3
113: 1
114: 3
115: 3
116: 3
117: 3
118: 3
119: 3
120: 3

FACETAS
N1 | 12 | O observador ouve na despedida a espera do pior ("Essa praça já viu gente demais sair, e não voltar do jeito que foi", falas:569), item 31 em 4; o perigo em toda esquina vem sem alarme (falas:563), item 61; itens 1 e 91 sem base.
N2 | 11 | Como na rodada 1: o "Vai." é curto e a árvore o lê como respeito ao silêncio (falas:566; árvore:49), item 66; itens 6, 36 e 96 sem base.
N3 | 12 | A reticência de "Essa cidade... nunca soube dormir direito" (falas:545) e a erudição cansada (env01:82) mostram um peso que ele não põe em si, item 11 em 3; itens 41, 71 e 101 sem base.
N4 | 11 | Puxa conversa com o desconhecido (falas:545), item 76; itens 16, 46 e 106 sem base.
N5 | 13 | O bairro o apelidou porque ele fala demais e filosofa, e cansa quem escuta (ficha:26; decisões:155): ele não segura a vontade de falar, item 111 em 2 (o item fala de vontades, e aqui a vontade em jogo é a de falar), ao contrário do que diz de si (falas:566); itens 21, 51 e 81 sem base.
N6 | 11 | Como na rodada 1 (falas:563), item 26; itens 56, 86 e 116 sem base.
E1 | 14 | Como na rodada 1 (falas:545; env01:82; blockout:61; árvore:15), itens 32, 62 e 92; item 2 sem base.
E2 | 12 | Como na rodada 1: item 67 no meio (env01:82), item 37 em 3 pelo conflito 3; itens 7 e 97 sem base.
E3 | 9 | Como na rodada 1: espera que o Gus pare para falar (env01:82; bestiário:395), item 102 em 4 e item 12 em 2, sem nota extrema, porque "aliado passivo" é rótulo de função no jogo (árvore:13) e ele aponta o nó de lore e a direção ao menino (falas:548 e :563); aponta sem conduzir (falas:563), item 42; item 72 sem base.
E4 | 10 | Como na rodada 1 (env01:82; CHARS.md:119), itens 47 e 107; itens 17 e 77 sem base.
E5 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
E6 | 12 | O observador vê prazer no jogo de não contar ("estragava a graça", falas:560), item 57 em 4, ao lado do cansaço (env01:82), item 27; item 117 em 3 por base mista (falas:548 e :569); item 87 sem base.
O1 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569) (conflito 2).
O2 | 15 | Como na rodada 1 (falas:548; env01:82), itens 38 e 8; itens 68 e 98 sem base.
O3 | 13 | Ele diz sentir a nostalgia com força (env01:82), mas o que se vê é a frase seca, em meia-frase, com o sentimento por baixo (árvore:15), item 13 em 3; lê o menino (falas:548), item 43; itens 73 e 103 sem base.
O4 | 8 | Repete o mesmo banco no mesmo horário todo dia, sem exceção registrada (env01:82; CHARS.md:119), item 18 em 1; jornal de papel (env01:82), item 108; guarda o antigo (antologia da Gargi:58), item 48; item 78 sem base.
O5 | 18 | Filosofa a ponto de o bairro o apelidar de Platão por deboche (ficha:26; decisões:155), itens 53 e 113 em 1; erudição sobre a Era 2 (env01:82; ficha:15), itens 23 e 83.
O6 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569) (conflito 2 para o item 58).
A1 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
A2 | 13 | Como na rodada 1 (env01:82), item 69; itens 9, 39 e 99 sem base.
A3 | 14 | A ajuda depende de o menino parar (env01:82, "Aliado passivo"), item 14 em 3; afeto seco (árvore:15), item 44; respeito ao silêncio (árvore:49), item 74; item 104 sem base.
A4 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
A5 | 13 | Como na rodada 1 (árvore:15), item 24; itens 54, 84 e 114 sem base.
A6 | 13 | Como na rodada 1 (falas:569), item 59; itens 29, 89 e 119 sem base.
C1 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
C2 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
C3 | 12 | Sabe mais do que diz (árvore:15) e cala de propósito (falas:560): não mente, mas retém, item 45 em 3; itens 15, 75 e 105 sem base.
C4 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
C5 | 12 | Sem base nos quatro itens na janela (nada em CHARS.md:119, env01:82, bestiário:395, árvore §1 a §8 nem falas:544 a :569).
C6 | 13 | Como na rodada 1 (falas:560), item 30; itens 60, 90 e 120 sem base.

DOMÍNIOS
N | 70
E | 69
O | 78
A | 77
C | 73
```

---

## Diferenças entre autoimagem e comportamento

As cinco maiores diferenças por faceta, pela diferença absoluta de soma, com desempate pela ordem da chave (N1 a C6). O primeiro e o segundo lugares empatam em 2 e seguem a ordem da chave; do terceiro ao quinto, o empate é em 1, e a ordem da chave deixa de fora, também com diferença de 1, O3 Emotividade, O4 Gosto pela variedade, A3 Altruísmo e C3 Senso de dever. Dez itens mudam entre as rodadas (11, 13, 14, 18, 31, 45, 53, 57, 111 e 113); os outros 110 são iguais, porque a maior parte do canon dele é descrição de hábito, que vale igual para ele e para o observador.

| Posição | Faceta | Autoimagem | Comportamento | Diferença (comportamento menos autoimagem) |
|---|---|---|---|---|
| 1 | N5 Imoderação | 11 | 13 | +2 |
| 2 | O5 Intelecto | 16 | 18 | +2 |
| 3 | N1 Ansiedade | 11 | 12 | +1 |
| 4 | N3 Depressão | 11 | 12 | +1 |
| 5 | E6 Alegria | 11 | 12 | +1 |

- **N5 Imoderação (+2):** é o ponto cego do personagem, e a regra 4 manda registrá-lo. Ele diz "Também não sou de conversa fiada" (falas:566) e acredita nisso, porque o que ele fala no banco é, para ele, pensamento e não fiado. O bairro vê o contrário: o apelido nasceu porque ele fala demais e filosofa, e cansa quem escuta (ficha:26; decisões:155). A diferença cai num só item, o 111, lido aqui como vontade de falar e não como excesso de comida ou de gasto, e se apoia no conflito 3, que o líder decidiu nesse sentido (B3).
- **O5 Intelecto (+2):** ele sabe do apelido, mas se tem por técnico aposentado, não por filósofo. O observador vê quem filosofa sem parar a ponto de virar piada do bairro. Também cai em dois itens, o 53 e o 113, e não usa a herança do Timeu (conflito 2).
- **N1 Ansiedade (+1):** a despedida, "Essa praça já viu gente demais sair, e não voltar do jeito que foi" (falas:569), é para ele memória; para o observador, é a espera do pior dita a um menino que vai entrar no bairro.
- **N3 Depressão (+1):** a reticência de "Essa cidade... nunca soube dormir direito" (falas:545) e a erudição cansada (env01:82) mostram um peso que ele põe na cidade e não em si.
- **E6 Alegria (+1):** ele se vê como o velho cansado do banco (env01:82; ficha:15) e não conta como diversão o jogo de deixar o menino descobrir; o observador ouve o gosto desse jogo em "Se eu contasse, estragava a graça" (falas:560).

---

## Lacunas e conflitos do canon

### Itens sem base no canon

Os 81 itens abaixo ficam em 3 nas duas rodadas por falta de base no canon do momento de referência. A lista é a mesma nas duas rodadas.

- **N1 Ansiedade:** 1, 91. **N2 Raiva:** 6, 36, 96. **N3 Depressão:** 41, 71, 101. **N4 Embaraço:** 16, 46, 106. **N5 Imoderação:** 21, 51, 81. **N6 Vulnerabilidade:** 56, 86, 116.
- **E1 Cordialidade:** 2. **E2 Gregarismo:** 7, 97. **E3 Assertividade:** 72. **E4 Nível de atividade:** 17, 77. **E5 Busca de sensações:** 22, 52, 82, 112. **E6 Alegria:** 87.
- **O1 Imaginação:** 3, 33, 63, 93. **O2 Interesses artísticos:** 68, 98. **O3 Emotividade:** 73, 103. **O4 Gosto pela variedade:** 78. **O5 Intelecto:** nenhum. **O6 Liberalismo:** 28, 58, 88, 118.
- **A1 Confiança:** 4, 34, 64, 94. **A2 Moralidade:** 9, 39, 99. **A3 Altruísmo:** 104. **A4 Cooperação:** 19, 49, 79, 109. **A5 Modéstia:** 54, 84, 114. **A6 Compaixão:** 29, 89, 119.
- **C1 Autoeficácia:** 5, 35, 65, 95. **C2 Organização:** 10, 40, 70, 100. **C3 Senso de dever:** 15, 75, 105. **C4 Esforço por realização:** 20, 50, 80, 110. **C5 Autodisciplina:** 25, 55, 85, 115. **C6 Cautela:** 60, 90, 120.

Itens em 3 que **têm** base e não são lacuna: o 37 (rodadas 1 e 2), em 3 pelo conflito 3; o 67, o 92 e o 117 (rodadas 1 e 2), por base mista; na rodada 1, o 31 e o 57; na rodada 2, o 11, o 13, o 14 e o 45. A justificativa de cada um está na faceta dele.

Lacunas que mais pesam e que a ficha resolveria com uma cena: como ele recebe o deboche do bairro (N2, N4, A4 e A5); se confia em alguém (A1); como foi a vida de técnico e o que faz fora do banco (C1, C4, C5 e E4); e o que ele pensa de autoridade, da Sterling e da Era 3 (O6).

### Conflitos entre fontes

Ordem de autoridade usada: CHARS.md, ficha, deep e antologia (ele não tem deep nem antologia próprios), depois cenas, documentos de design e demais documentos. O registro de decisões do líder (decisões) entra como prova de que uma decisão foi tomada. Os 16 foram decididos pelo líder em 22/12/2026 (B1 a B16); cada um diz o que foi usado no teste, se a escolha sustentou alguma resposta ou só delimitou a janela, e a resolução, com o aviso de quando ela diverge do que o teste usou. As notas não foram refeitas. Seguem em ordem de importância para o enredo e para o leitor.

1. **Status da ficha e do personagem no inventário.** ficha:3: "PROPOSTA N4 (documento de design). Não é canon até o líder decidir as pontas da seção 9." Contra: decisões:155 registra a decisão do líder de 11/10/2026 como tomada ("O `Seu Bertoldo Caím` passa a `Bertoldo \"Platão\" Caím`"), e CHARS.md:333 aponta a ficha como arquivo do personagem. Ao mesmo tempo, CHARS.md:119 não foi atualizado: "Seu Bertoldo Caím", apelido "Seu Bertoldo", "⚪ ambient", primeira aparição em `environments/01-cidade-cyber-gotica.md`. **Usei:** CHARS.md:119 para os dados do momento (idade, ofício, banco, horário) e a ficha só para o que vem antes do momento (o apelido de deboche, ficha:26) e para delimitar o que fica de fora. **Sustentou:** sim, pelos itens que usam a ficha:26 (53, 111 e 113). **Resolução:** decidido pelo líder em 22/12/2026 (B1): a ficha é canon pela decisão de 11/10/2026, com as pontas da seção 9 ainda abertas, e o CHARS.md:121 registra o apelido "Platão" e o status de NPC ambiental com ficha. Confirma o que o teste usou.
2. **O que ele sabe do Timeu e do Demiurgo no primeiro encontro.** ficha:15: "Na volta à cidade, depois de a party ter avançado, ele passa a ter uma camada nova: sabe da história do Demiurgo e dos setianos". Contra: ficha:47: "Ele conhece o original, porque leu o original. Por isso sabe o que o Demiurgo era antes de virar a figura das Catedrais." E, na mesma seção, ficha:48: a mesma forma "serve ao texto do Timeu, herdado e guardado sem se saber o que é". A árvore:15 diz "Subtexto > texto: ele sabe mais do que diz", sem dizer o quê. **Usei:** nada; pela regra do despacho, o saber ficou fora da medição, e os itens que ele moveria (58, as ideias platônicas da O6; a O5 sem a herança; o 45 da C3) ficaram em 3 ou sem esse apoio. **Sustentou:** não; só delimitou a janela. **Resolução:** decidido pelo líder em 25/12/2026, entrada das 18:08: a ignorância é fingida, e ele sabe o que guarda. Diverge do recorte do teste, que deixou esse saber fora: os itens 58 e 45 e a O5 foram mantidos, e se mudam com isso: em aberto, aguarda o líder.
3. **Fala muito ou fala pouco.** ficha:26: "Ele fala demais e filosofa, e o bairro cansa de ouvir." decisões:155: o apelido é deboche "porque ele filosofa e cansa quem escuta". ficha:15: na primeira conversa "ele continua sendo o velho erudito cansado do banco". Contra: ficha:91: "O Bertoldo do VS fala em frases curtas e comenta nomes de engenheiros. A troca de registro é o que marca a revelação."; árvore:15: "fala em meia-frase"; árvore:101 a :106 (orçamento de 5 a 6 linhas curtas, sem bloco de lore na boca dele); falas:566: "Também não sou de conversa fiada." **Usei:** as duas fontes em rodadas diferentes, sem resolver o conflito: a fala da falas:566 na autoimagem (item 111 em 4) e a reputação da ficha:26 no comportamento (item 111 em 2; itens 53 e 113 em 1); o item 37 ficou em 3. **Sustentou:** sim (itens 53, 111 e 113) e delimitou o 37. As duas maiores diferenças do perfil dependem deste conflito. **Resolução:** decidido pelo líder em 22/12/2026 (B3): com o bairro ele fala demais e filosofa até cansar quem escuta; com o Gus, frase curta, e sabe mais do que diz. Confirma a divisão entre as rodadas; o item 37, que ficou em 3 por este conflito, agora tem base e fica para o líder.
4. **O ancestral: autor ou copista do texto.** decisões:155: "o Bertoldo é descendente de Platão"; ficha:38: "é descendente de quem escreveu o texto"; ficha:66: "O ancestral do Platão descreveu um artesão bom e limitado." Contra: ficha:46: "O ancestral do Platão de Neo-Sylvania é quem o copiou e guardou. Esse ancestral não aparece como personagem: é só o nome da cópia." A ponta P-D (ficha:49) propõe não nomear o ancestral, quando a decisão do líder já o nomeia. **Usei:** nada; fora da janela. **Sustentou:** não. **Resolução:** decidido pelo líder em 22/12/2026 (B4): ele descende do autor do texto, e a ponta P-D passa a ser a pergunta sobre os elos intermediários da família.
5. **Nome e tratamento.** decisões:155 e ficha:15: ele é "chamado só pelo apelido"; "Como o bairro o chama, é só Platão". Contra: pt_br.md:905 (ACTOR_BERTOLDO, o rótulo que o jogador lê na caixa de diálogo): "Seu Bertoldo"; grafo:3: "Seu Bertoldo Caim"; árvore:17 e :114: "Seu Bertoldo Caím"; CHARS.md:119: apelido "Seu Bertoldo"; CHARS.md:333: "Bertoldo Platão", sem o Caím e sem aspas; ficha:1: `Bertoldo "Platão" Caím`. E gus-abertura.md:305 descreve a Doralice como "single-name como o Bertoldo", contra o sobrenome Caím. **Usei:** nada. **Sustentou:** não. **Resolução:** decidido pelo líder em 22/12/2026 (B5): a caixa de diálogo diz "Seu Bertoldo" no primeiro encontro, e "Platão" aparece quando quem o chama é o bairro. O nome completo na lista da seção 10 do CHARS.md, com "Seu Bertoldo" e "Platão", fica (decisão do líder de 25/12/2026, entrada das 18:10). Segue aberto (segunda rodada, B-d): o mockup 05 ainda diz "Seu Bertoldo Caim".
6. **O gancho da Lin Tórun pede uma testemunha improvável.** env01:82 e bestiário:395: "vocês não viram a Lin Tórun assinar a placa, vocês não sabem o que é nostalgia." A frase sugere que ele viu. A data da placa não está fixada: a timeline.md:111 data a Primeira Compilação (-150) e diz só que os nomes estão "preservados em placa cerimonial". Mas a Lin Tórun tinha cerca de 73 anos em -98 (in-world-docs.md:752 e :753), e nasceu por volta de -171; com 62 anos (CHARS.md:119), ele nasceu por volta de -62, quando ela teria mais de cem anos. Pela cronologia, o testemunho é improvável. O "vocês" está no plural, mas no primeiro encontro o Gus está sozinho (árvore:17; o Cauã só entra depois, gus-abertura.md §13.3). **Usei:** só o sentimento do gancho (a nostalgia e o valor da placa), nos itens 8 e 13, não o testemunho. **Sustentou:** sim (itens 8 e 13). **Resolução:** decidido pelo líder em 22/12/2026 (B6): o gancho virou o que o bairro conta, "O bairro conta que a Lin Tórun assinou a placa. Ninguém aqui viu, nem eu. Nostalgia é isso, moço.", e vai numa revisita, nunca no primeiro encontro (env01:82; bestiário:399). Diverge do que o teste usou: o gancho saiu da janela, e os itens 8 e 13 perderam essa base; as notas foram mantidas e ficam para o líder.
7. **Ele já conhece o Gus e a família?** antologia da Gargi:58: a Vanda chama a placa de "do tio Bertoldo"; antologia da Gargi:78: o Bertoldo "viveu sessenta e dois anos a três quadras daqui"; e a Vanda conhece a rotina da Gargi (env01:83). Contra: árvore:45 (n0_greet "nota o garoto", como estreia), falas:545 ("Cedo pra rua, moço", tratamento de quem não conhece) e o placeholder do mockup 05 ("Você é novo por aqui, garoto"). Junta-se a ponta P-A (ficha:21 e :136): "tio" de sangue ou de vizinhança. **Usei:** nada além do cumprimento fácil (itens 32 e 76); o item 2 ficou em 3. **Sustentou:** não; só delimitou o item 2. **Resolução:** decidido pelo líder em 22/12/2026 (B7): o "tio" é tratamento de vizinhança, sem parentesco, e ele não conhece o Gus. Confirma o que o teste usou. Segue aberto (segunda rodada, B-c): o Gus joga na Praça desde os sete anos, onde ele senta toda manhã.
8. **Ele lê cripto-glifo?** bestiário:395: "Alta: leitura placa cripto-glífica sob asfalto, 7 nomes que ninguém lê." Contra: env01:70: os cripto-glifos são "Decifráveis apenas com Knowledge alta + Asmódico em colaboração ([[bento-requiem]] arco) ou cruzamento C-Arcane+Pythia em isolado (Gus, dificuldade alta)"; árvore:106: "A lore mora no nó de lore (decifrável), não na boca do NPC." **Usei:** nada; Knowledge alta fica fora da janela. **Sustentou:** não. **Resolução:** decidido pelo líder em 22/12/2026 (B8): ele não lê cripto-glifo; no nível alto, aponta a placa cripto-glífica da Era 1 sob o asfalto, com sete nomes que ninguém lê, e ela não é a placa dos quatro engenheiros (bestiário:399).
9. **Sobreposição com o Brunus (ponta P-B).** CHARS.md:86 dá ao Brunus o papel de guardião da memória do ancestral do arco Dragon; a ficha:22 dá ao Platão a guarda da memória do ancestral dele mesmo. **Usei:** nada. **Sustentou:** não. **Resolução:** decidido pelo líder em 22/12/2026 (B9): as guardas se separam pelo objeto; o Brunus guarda a memória do ancestral do arco Dragon, e o Platão guarda o texto do Timeu.
10. **Onde fica a placa cerimonial.** PLACES.md:120 e env01:72: no átrio da Universidade Pública. Contra: CHARS.md:238: "placa cerimonial dos 4 engenheiros (Praça da Compilação)"; timeline.md:111: "placa cerimonial no Núcleo Metropolitano"; blockout:61: "placa Era 2" na Praça. O gancho dele fala da placa como se ela estivesse à vista do banco. **Usei:** nada além do valor que ele dá à placa (item 8). **Sustentou:** não; a posição da placa não mexe em nota. **Resolução:** decidido pelo líder em 22/12/2026 (B10): vale o PLACES.md, com a placa cerimonial no átrio da Universidade Pública; a placa da Praça é uma réplica.
11. **Antes ou depois do primeiro Scan.** árvore:83: "o diálogo acontece ANTES do 1o Scan, na janela 0:45-1:30"; onboarding-vs:81. Contra: gus-abertura.md:48 a :50 (proposta) ensina o Scan em casa, no Beat 1, e gus-abertura.md:278 põe a descida aos Distritos Inferiores depois do Beat 5. **Usei:** a Praça como momento de referência; a ordem não mexe em nota. **Sustentou:** não; só delimitou a janela. **Resolução:** decidido pelo líder em 22/12/2026 (B11): a árvore §6 e o onboarding-vs se corrigem quando a abertura for ratificada; a Praça segue como momento de referência, e a ordem não mexe em nota.
12. **As falas são texto final ou placeholder.** pt_br.md:541: "Prosa final de voz (narrative-writer, polimento pos-playtest ao vivo do lider)". Contra: grafo:43 a :47: "Polimento final de voz (narrative-writer) fica para onda de redacao dedicada", "(placeholder)"; e o mockup 05 traz outra fala n0, marcada como placeholder. **Usei:** as falas da pt_br.md como canon do momento. **Sustentou:** sim, a maior parte das respostas com base (itens 11, 26, 30, 31, 32, 38, 42, 43, 45, 57, 59, 61, 66, 76, 111 e 117). **Resolução:** decidido pelo líder em 22/12/2026 (B12): as seis falas são provisórias até o polimento, e o cabeçalho do grafo diz isso. Diverge do que o teste usou, que as leu como canon do momento: as notas foram mantidas, e os itens 11, 26, 30, 31, 32, 38, 42, 43, 45, 57, 59, 61, 66, 76, 111 e 117 ficam para o líder; quando as falas forem polidas, este perfil precisa ser refeito.
13. **A erudição sobre os engenheiros não aparece na fala.** env01:82: "Comenta nome dos engenheiros Era 2 com erudição cansada"; ficha:91: "comenta nomes de engenheiros". Contra: as seis falas da estreia (falas:545 a :569) não citam engenheiro nenhum, e o gancho da estreia (falas:548) não é o gancho do ambiente (env01:82). **Usei:** a erudição como hábito anterior (itens 23 e 27). **Sustentou:** sim (itens 23 e 27). **Resolução:** decidido pelo líder em 22/12/2026 (B13): no primeiro encontro ele não cita engenheiro nenhum, e o primeiro nome que o Gus ouve dele vem numa revisita, a Lin Tórun, pelo que o bairro conta (ficha §6). Confirma o que o teste usou, a erudição como hábito anterior ao jogo.
14. **Técnico da Era 2 que não sabe se a placa funciona.** antologia da Gargi:58: "ele guardava no armário e nem sabia se funcionava". Contra: CHARS.md:119 (técnico aposentado Era 2) e antologia da Gargi:60: "O circuito é simples: um relógio, dois temporizadores, uma fileira de relays." Um técnico do ofício saberia testar. **Usei:** só o hábito de guardar (item 48), não a ignorância. **Sustentou:** sim (item 48). **Resolução:** decidido pelo líder em 22/12/2026 (B14): a frase da Vanda passa a "ele guardava no armário e nunca me disse se funcionava" (antologia da Gargi:58); some a ignorância, fica o hábito de guardar. Confirma o que o teste usou.
15. **O inventário o põe na lista errada e aponta um perfil sem arquivo.** CHARS.md:326: "Fichas por personagem (party e antagonistas):", com o Bertoldo na linha 333; mas ficha:13 diz "Não é companion", e ele não é antagonista. A mesma linha apontava o perfil `docs/narrative/characters/bfp/bertoldo-platao.md`. **Usei:** nada. **Sustentou:** não. **Resolução:** decidido pelo líder em 22/12/2026 (B15): o CHARS.md §10 ganhou a lista "NPCs com ficha", com o Bertoldo, a ficha `docs/narrative/characters/bertoldo-platao.md` e o perfil `docs/narrative/characters/bfp/bertoldo-platao.md`, e os dois arquivos existem.
16. **O rosto contente contra a erudição cansada.** resources/prompts_images/feitos/SEU_BERTOLDO_CAIM_IMAGEPROMPT.md: "a kindly, wrinkled, content face". Contra: env01:82 ("erudição cansada") e ficha:15 ("velho erudito cansado"). **Usei:** nada; o prompt de imagem não sustenta nota. **Sustentou:** não. **Resolução:** decidido pelo líder em 22/12/2026 (B16): o próximo retrato se alinha ao cansaço do texto.
