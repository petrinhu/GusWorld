# Diário do Gus: UI/UX Spec

> **Status:** Canônico (Bloco H, Diário UI/UX). Revisão inicial 2026-05-16.
>
> **Escopo:** spec de interface, interação, wireframes textuais. **Não** trata conteúdo das entries (ver `entries-*.md`).
>
> **Visual canônico:** híbrido caderno escolar desenhado (layer 1: frame) + texto limpo legível (layer 2: conteúdo).
>
> **Knowledge:** score numérico **visível em HUD principal** (separado do Diário). Diário é manifestação narrativa do mesmo dado.
>
> **Cross-refs:** [[_INDEX]] · [[pillars]] §Pillar 4 (tom 11 anos) · [[in-world-docs]] · [[foreshadow-links]] · `art/style-guide.md`.

---

## 1. Conceito visual: caderno escolar desenhado (layer 1)

O Diário é um **caderno escolar** do Gus, 11 anos, de papel, escrito à mão. No jogo, ele aparece sobre a **tela de jogo**, que fica em pausa: um **caderno escolar desenhado, detalhado e bonito**, com páginas para tocar e virar para a frente ou para trás, sem animação (decisão do líder de 26/12/2026, `docs/decisoes-do-lider.md`, entradas das 09:06 e 09:07: o Diário volta a ser de papel, caderno escolar, com capa, etiqueta, mancha de café do Pyotor, adesivos e fita). Toda a interface se apresenta como folhear esse caderno: o player não abre "menu de wiki".

- **Arte:** o caderno é gerado pelo líder, a partir de prompt da equipe, se possível um prompt único para tudo (mesma decisão).
- **Paleta layer 1:** papel envelhecido `#E8DDC4` (base), tinta azul-marinho `#1B2238` (cursiva, mesmo BG mid da cidade, link visual sutil), acentos vermelho-correção `#C03030` (rabiscos de revisão), laranja Gus `#FF6B1A` em sticky notes-âncora (laranja é cor canônica exclusiva do Gus, ver `style-guide.md` §4.3).

### 1.1 Capa

**Em aberto, aguarda o líder:** se o caderno escolar desenhado tem capa e se ela leva a aparência e a decoração abaixo, que envolvem o Gus e o pai Pyotor.

- **Aparência:** papelão escolar barato, marrom-mostarda, manchado.
- **Decoração:**
  - Etiqueta escolar Educacional Padrão (formato retangular branco, canto superior esquerdo). Campo "Nome:" preenchido com letra cursiva de Gus: "**Gus V. T. Vance**". Campo "Turma:" riscado três vezes (Gus passou de série e nunca atualizou).
  - Adesivo pequeno de **Pilha Sobrecarregada** (referência [[tradicoes-cultura]] §Dia do Tomo: pequeno logo estilizado de livro aberto com símbolo de pilha, ~3cm canto inferior direito).
  - Adesivo de **fractal recorrente** desenhado a caneta (não impresso; Gus copiou de fragmento Selve aos 10, ver `characters/gus.md` §Memórias formativas, primeira incursão).
  - **Dobra de canto** superior direito, vincada de uso.
  - **Mancha** circular escura inferior-centro: café-de-neurônio derramado pelo pai Pyotor (canônico, `lore-bible` §11.4 + `characters/gus.md` §pai itinerante). Mancha funciona como **leitmotiv visual**: o pai está presente mesmo ausente.
  - **Fita adesiva amarelada** consertando lombada (caderno foi rasgado uma vez; Gus consertou ele mesmo, com cuidado técnico).
- **Tipografia da etiqueta:** cursiva infantil 11 anos. Letras irregulares mas legíveis. "i" às vezes sem pingo. Tamanho consistente (Gus é organizado).

### 1.2 Abertura e virada de página

- **Abertura:** o caderno aparece sobre a tela de jogo, que fica em pausa (§8), com blur leve do mundo de fundo, e o Diário reabre na última aba e na última entry abertas (`current_tab` e `last_entry_open`, §9.2). A única abertura diferente é a da volta ao jogo pelo menu inicial (§1.4).
- **Virada de página:** o caderno tem as páginas para tocar e virar para a frente ou para trás, sem animação (decisão do líder de 26/12/2026).
- **Em aberto, aguarda o líder:**
  - como o toque na página chega pelo teclado, pelo controle e pelo mouse, já que o toque na tela não é suportado (§4.1, §10), e que comando vira a página (§4.2);
  - se o caderno tem transição ao aparecer e ao sair e, se tiver, qual;
  - o som ao abrir o Diário e ao virar a página.

### 1.3 Elementos persistentes ao redor do caderno

Quando aberto, o caderno ocupa ~80% da tela. Os 20% periféricos mostram:

- **Borda esquerda:** abas verticais (4 abas), cores diferentes, posições fixas, dobras visíveis indicando uso.
- **Borda direita:** lombada, sticky notes coloridos pendurados (saem pra fora do livro).
- **Topo:** tira de papel com o título "**DIÁRIO DO GUS**" escrito a mão por Gus, levemente torto.
- **Rodapé:** rodapé funcional com hint de input (texto cursivo curto) + número de página relativo à aba.

### 1.4 O Diário que abre sozinho na volta

Decisão do líder de 30/12/2026 (`docs/decisoes-do-lider.md`, "Valem as duas (Recomendado)"): ao abrir um jogo salvo pelo menu inicial, o Diário abre sozinho, depois de carregar o jogo.

1. Só acontece ao carregar pelo menu inicial. Nunca depois de uma derrota.
2. Ordem na tela: as três últimas anotações da aba 1 (a testar), da mais nova para a mais velha, e depois as perguntas em aberto (§2.1.2).
3. Espera o jogador, sem relógio. Uma tecla fecha.
4. Com menos de três anotações, mostra as que existem. Sem nada escrito, não abre.
5. Se o quebra-cabeça do Hardcore ficou no meio, ele abre primeiro, e o Diário não aparece (`docs/design/mecanicas/modos-morte.md` §2.3a).
6. Não muda a página em que o Diário reabre com a tecla dele (§1.2).
7. Anotação do Patch-Zero aparece com o sinal dela.

**Como medir:** depois de uma semana longe, o jogador diz o que estava fazendo em até 34 segundos (a testar).

---

## 2. Layout macro: 4 abas

O caderno tem **4 abas** correspondendo aos 4 tipos canônicos de entry. Cada aba tem cor própria (compatível com daltonismo: além de cor, posição vertical fixa e ícone-glyph desenhado a mão).

| Aba | Cor base | Ícone (desenho cursiva) | Tipo | Posição vertical |
|---|---|---|---|---|
| 1 | Azul-marinho `#1B2238` | Lápis riscando linha | Manuscrito + Glossário | Topo |
| 2 | Marrom-pergaminho `#7A5A3A` | Pergaminho enrolado | Docs Descobríveis | Alto-meio |
| 3 | Verde-folha `#2E5447` | Silhueta meia-cara | Fichas + Bestiary | Baixo-meio |
| 4 | Amarelo-mapa `#D4A847` | Bússola estilizada | Mapas + Timeline | Base |

**Sticky notes** (post-it artesanais) saem por fora da borda direita:

- **Laranja `#FF6B1A`** = atalho para entry foreshadow chave (sistema [[foreshadow-links]] destrava conforme Knowledge sobe).
- **Verde `#34D399`** = entry com nova atualização desde última leitura.
- **Vermelho `#C03030`** = entry crítica para arco/ending (Patch-Zero, Sterling, reveal Dante).
- **Cyan `#22D3EE`** = cross-ref entre entries (visualiza linha de costura).

Indicador de "novo conteúdo não-lido": **círculo laranja vibrante** no canto da aba + número (ex: "[3 NEW]"). Pillar 4 + acessibilidade: cor + número + forma (round badge), não só cor.

### 2.1 Aba 1: Manuscrito + Glossário

Wireframe ASCII (paisagem, 16:9):

```
+-- DIÁRIO DO GUS ----------------------------------- pag 14/47 --+
| (=) [Manuscrito*3] [Docs 1] [Fichas]  [Mapas]                  |
+-----------------+----------------------------------------------+
| MANUSCRITO      | "Dia 14 de setembro.                         |
| ---             |                                              |
| > Cena Beat Ki  |  Hoje vi a fonte da Praça Central girar      |
|   [NEW]         |  exato no padrão recorrente. 1, 1, 2, 3, 5   |
|   (laranja)     |  oito borrifos por ciclo. Aí parou. Voltou.  |
|                 |                                              |
| > Cena Beat Sho |  Eu fiquei dois minutos olhando. A mãe       |
|   (lido)        |  perguntou se eu tinha ido no banheiro       |
|                 |  porque eu tava com cara de quem viu coisa.  |
| > Cena Clímax   |                                              |
|   (lido)        |  Eu vi coisa. Não da que ela acha."          |
|                 |                                              |
| ---             |  [esboço cursiva: fonte com setas marcando   |
| GLOSSÁRIO       |   a sequência. Números 1,1,2,3,5 escritos.   |
| > C-Arcane      |   Pergunta no canto: "natureza compila?"]    |
| > Asmódico      |                                              |
| > Óxido         |   ___________________________________________|
| > Pythia        |   [Sticky-note laranja anexa]                 |
| > Tavus-Drive   |   "lembrar disso. Bento talvez saiba."        |
| > Matriz Ort.   |                                              |
+-----------------+----------------------------------------------+
| Knowledge desta categoria: 7/20      [foreshadow: 2 ativos]    |
+----------------------------------------------------------------+
| [J] fechar    [Tab] mudar aba    [↑↓] navegar    [Enter] abrir |
+----------------------------------------------------------------+
```

Layer 1 visual: a página interna tem linhas-horizontais sutis de caderno pautado (~12% opacidade). A cursiva flutua sobre as linhas. Esboço (frame da fonte) ocupa quadrante. Sticky note anexa por fita.

### 2.1.1 Página de combo

Decisão do líder de 07/12/2026 (`docs/decisoes-do-lider.md`, linha 31): a coleção e a mestria das cartas vivem na tela de montar o baralho, a bancada (`docs/design/mecanicas/deck-mao-sistema.md` §5); o Diário mantém as quatro abas do §2 e só ganha uma página escrita pelo Gus, na aba de anotações, quando ele descobre um combo novo. Esta subseção fixa só a estrutura da página: o texto é do líder (GW-37).

- **Onde aparece:** na aba 1, como página de Manuscrito, na lista da coluna esquerda. Não nasce aba nova nem tipo de entry novo, e o popup do §5 vale como para qualquer página de Manuscrito (borda azul-marinho `#1B2238`). A aba 1 é a aba em que o Gus escreve na primeira pessoa (`entries-manuscrito-glossario.md`, Escopo) e a mesma em que a decisão de 11/12/2026 pôs a página "Códigos que não funcionam" (`docs/decisoes-do-lider.md`, linha 66; `docs/narrative/comic-reliefs/idcodes_ee.md`, linha 32). A aba 1, Manuscrito, é decisão do líder de 23/12/2026.
- **O que dispara:** a primeira vez, no save, em que um combo casa: no canon atual, uma receita da tabela de receitas (`ComboId`), no momento do `COMPILADO: <NomeDoCombo>` (`docs/design/mecanicas/combat.md` §10). Repetir um combo já registrado não gera registro novo. O registro nasce do evento, sem texto do jogador (`_INDEX.md`, decisão macro 6, zero anotações livres). Contam só os combos secretos, as receitas de `Discoverable` verdadeiro (5 a 10, `docs/design/pillars.md`, Pillar 2), feitos por qualquer membro do grupo, inclusive os de grupo e entre atores (`docs/design/mecanicas/cartas-technomagik.md`, linha 388; `entries-fichas-bestiary.md`, linhas 633 e 634) (decisões do líder de 23/12/2026).
- **Forma:** uma página nova por combo descoberto (decisão do líder de 23/12/2026); nesta subseção, registro é a página inteira. Cada página pede um texto do Gus a escrever pelo líder, com versão em português e em inglês no lançamento (corte `C-09`).
- **Estrutura** (camadas do §3):
  - por página: título na lista da coluna esquerda e cabeçalho em cursiva (camada 1), a escrever pelo líder;
  - por registro: o nome do combo, pela chave de nome que o combo já tem no catálogo (`DisplayName`, `combat.md` §10; chaves `COMBO_<comboId>_NAME` em `resources/translations/pt_br.md` §8), e o texto do Gus sobre a descoberta, em fonte limpa (camada 2), a escrever pelo líder;
  - esboço em cursiva das cartas, na ordem em que o combo casou, tirado da assinatura da receita (`Signature`, `combat.md` §10), sem margem (decisão do líder de 23/12/2026).
- **O que a página não mostra:** coleção (quais cartas o Gus tem), mestria, contagem de combos descobertos ou restantes e combo ainda não descoberto. Coleção e mestria são da bancada; contagem e combo não descoberto ficam fora pela guarda do enigma, abaixo. A página também não mostra número de efeito nem de dano (`multCombo` e afins), que mora no combate (decisão do líder de 23/12/2026).
- **Guarda do enigma (GW-38):** combo secreto se descobre por experimentação (`docs/design/pillars.md`, Pillar 2), então a página nunca aponta o que falta: sem lacuna "??" nem cadeado (o padrão do gate Ouro da aba 2, §2.2, não vale aqui), sem contador "X de N", sem dica de assinatura no texto, na margem ou em sticky note. A página registra só combo que já casou nesta partida. Qualquer solução em que o jogo aponte a resposta contradiz esta decisão.
- **Relação com a bancada:** a bancada (`deck-mao-sistema.md` §5; mockup `docs/design/mockups/deck-mao-bancada.html`) é o único lugar da coleção e da mestria. A página de combo não lê nem mostra esses dados, não equipa carta nem monta mão, e a bancada funciona sem ela. A bancada de montar o baralho não é a bancada do mercado negro, onde se copia carta (`docs/design/mecanicas/cartas-hardware-pirataria-energia.md` §15). Atalho entre a página e a bancada, em qualquer sentido: nenhum (decisão do líder de 23/12/2026).
- **Convivência com o Glossário:** os verbetes de combo secreto do Glossário, na mesma aba (Compilação Reversa, Recursão de Eco e Null x Null, `entries-manuscrito-glossario.md`, linhas 431 a 433), também abrem na descoberta. O verbete e a página ficam os dois, ligados por sticky note cyan de referência cruzada (§2) (decisão do líder de 23/12/2026).
- **Estado vazio:** antes do primeiro combo que conta, a página não existe: nada na lista do Manuscrito, nenhum espaço reservado, nenhum título. O Diário fica igual ao de um jogador sem nenhum combo descoberto.
- **Estado cheio:** cada combo que conta tem a sua página, na ordem da descoberta, como as outras páginas do Manuscrito, e a lista ganha um item por combo. O Diário não anuncia que os combos acabaram, pela mesma guarda do enigma: o fim da lista diria quantos combos secretos existem.
- **Limite de páginas:** nenhum além do número de combos que contam (decisão do líder de 23/12/2026).
- **Texto e idioma:** todo texto da página sai do catálogo do idioma ativo por chave estável, com plural, gênero e ordem dos argumentos resolvidos no catálogo; se o texto do Gus citar o nome do combo, a junção é feita no catálogo, nunca por concatenação no código (GW-39). O texto do Gus é prosa e vai como asset no pacote binário selado; a assinatura da receita é regra e fica no código (GW-25). Esse texto é a escrever pelo líder (GW-37) e sai em português e em inglês no lançamento (corte `C-09`); a versão em inglês é proposta pelo redator de interface e aprovada pelo líder, uma a uma (decisão do líder de 23/12/2026). O nome das chaves novas é decisão técnica do CTO.
- **Save:** quais combos já viraram registro é estado de save, no envelope do §9.2. O campo não é definido aqui: é decisão técnica do CTO, e a re-derivação técnica do schema de save do Diário está aberta com o líder (GW-13, `knowledge-gates.md`).

Wireframe (só estrutura, com marcador no lugar de todo texto):

```
+-- DIÁRIO DO GUS ------------------------------------ pag N/M --+
| (=) [Manuscrito*1] [Docs] [Fichas] [Mapas]                     |
+-----------------+----------------------------------------------+
| MANUSCRITO      | [cabeçalho do Gus: a escrever pelo líder]    |
| ---             |                                              |
| > <título>      | <DisplayName do combo>                       |
|   [NEW]         | [texto do Gus: a escrever pelo líder]        |
| > (outras       |                                              |
|   páginas)      | [esboço das cartas, na ordem do combo]       |
| ---             |                                              |
| GLOSSÁRIO       |                                              |
| > (verbetes)    |                                              |
+-----------------+----------------------------------------------+
| [J] fechar    [Tab] mudar aba    [↑↓] navegar    [Enter] abrir |
+----------------------------------------------------------------+
```

### 2.1.2 Página de perguntas em aberto

Decisões do líder de 30/12/2026 (`docs/decisoes-do-lider.md`): a página mostra a pergunta e o que o jogador já viu, sem lugar, sem dica e sem contagem, e só traz pergunta que este jogo responde. Esta subseção fixa a estrutura. A frase de cada pergunta, na voz do Gus, é do líder (GW-37) e ainda não está escrita.

- **Onde aparece:** na aba 1, no molde da página de combo (§2.1.1).
- **Entra** quando o jogador vê a pergunta nascer. **Sai** quando a resposta chega; o que aconteceu continua nas anotações comuns.
- **O que a página não mostra:** lacuna com "??", contador ou aviso de fim. Sem pergunta em aberto, a página não existe.
- **Fim de capítulo:** segue a regra de fechar uma pergunta e abrir outra (`docs/design/gdd.md` §7.2).
- **Guarda do enigma (GW-38):** qualquer solução em que o jogo aponte a resposta contradiz esta decisão.

**Prontas (6), entram já.** Os códigos CJ são os nós de `docs/narrative/caminho-do-jogador.md`, e os códigos MI, as linhas de `docs/narrative/misterios.md`.

| # | Assunto | O que o jogador já viu | Entra | Sai | Mistério |
|---|---|---|---|---|---|
| 1 | o Cauã e a Subestação 7 | ele reage mal aos destroços | CJ1.09 | CJ2.CAU | MI-10 |
| 2 | os dois aparelhos antigos que não conversam | um fala e não ouve, o outro fica mudo | fim do Ato 1 | CJ2.00a, quando o rádio liga | MI-11 |
| 3 | a cadeira vazia na sala do Faraday | a luz mostra a mesa, sem ninguém | Ato 1 | Ato 2 | MI-75 |
| 4 | os números que mudam sozinhos nos aparelhos | a oscilação no Diagnóstico de Hardware; a página nunca sugere que alguém causa isso | CJX.02 | CJ3.01 | MI-18 |
| 5 | a última página do caderno do Kernbrot | área cifrada, `docs/_secret/misterios.md` | Ato 2 | CJ3.07 | MI-82 |
| 6 | a visita à casa dos Vance | nada quebrado e três suspeitos | CJX.04 | CJX.08 | MI-19; momento da visita decidido em 02/01/2027, 03:57 (detalhe na área cifrada); falta marcar quando a revelação acontece, no Ato 3 |

**À espera de um pedaço (7).** Cada uma entra quando o que falta for escrito.

| # | Assunto | O que falta | Mistério |
|---|---|---|---|
| 7 | o sumiço do Brunus | o motivo. É a primeira a resolver, porque é a pergunta que abre o jogo | MI-05 |
| 8 | o vilarejo que não lembra de ter se mudado | a cena em que a pergunta nasce e a resposta escrita | MI-43 |
| 9 | o médico que operou o olho da Jaci | a cena em que a pergunta nasce | MI-41 |
| 10 | o ruído que escreve no Diário | a cena em que o Patch-Zero ganha nome | MI-09 e MI-15 |
| 11 | as placas arrancadas da trilha | o lugar onde o jogador as reencontra | MI-90 |
| 12 | as três pessoas que sumiram | o texto do livro da Biblioteca | MI-31 |
| 13 | o que o Davi escondeu | hoje a pergunta e a resposta chegam no mesmo papel; só entra se a Inácia falar disso antes | MI-48 |

### 2.2 Aba 2: Docs Descobríveis

```
+-- DIÁRIO DO GUS ----------------------------------- pag 22/47 --+
| (=) [Manuscrito] [Docs*1] [Fichas] [Mapas]                     |
+-----------------+----------------------------------------------+
| DOCS COLETADOS  | Doc 05: Auditoria Apex-Data                  |
| 8 de 15         |                                              |
|                 |  [imagem do documento físico]                |
| > 01 Tratado    |  papel A4 manchado, timbre Apex-Data,        |
|   Supremacia    |  carimbo "Restrito" rasgado pela metade      |
|   (Sterling)    |                                              |
|                 |  Linda me deu. Disse "presente do Padrinho   |
| > 02 Carta In.  |  Tiago, ele guardava há 16 anos".            |
|   (Berenger)    |                                              |
|                 |  Eu li tres vezes pra entender. Sterling     |
| > 03 Atelaiá    |  comprou a Apex pra DESTRUIR. Não pra        |
|   (Catedrais)   |  ter. Pra FECHAR e levar o miolo embora.     |
|                 |                                              |
| > 04 Mirage     |  [esboço: três caixas conectadas por seta:   |
|   (Adila)       |   "Apex" → "fechada" → "Sterling"]           |
|                 |                                              |
| > 05 Apex-Data  |  Eu não sabia que dava pra fazer isso com    |
|   [NEW]         |  uma empresa. Eu achava que empresa fechava  |
|                 |  por culpa dela. Não por culpa de fora."     |
| > 06 Padrinho T.|                                              |
| > 07 Selve      |  [Sticky-note vermelho]                      |
| > 14 Penedo-L.  |  "Mãe trabalhou Apex. Eu não sabia disso     |
|                 |   antes."                                    |
| > 11 ?? GATE OU |                                              |
| > 13 ?? GATE OU |                                              |
| > 15 ?? GATE OU |                                              |
+-----------------+----------------------------------------------+
| Docs coletados: 8/15  ·  3 com gate Ouro pendentes             |
+----------------------------------------------------------------+
| [J] fechar    [Tab] mudar aba    [↑↓] navegar    [V] ver doc   |
+----------------------------------------------------------------+
```

Entries com gate Ouro **aparecem na lista mas com "??"** e cadeado (sticky-note cinza). Player sabe que existem; não sabe o conteúdo. Pillar 1: scarcity de informação alimenta motivação de farming Knowledge.

### 2.3 Aba 3: Fichas + Bestiary

```
+-- DIÁRIO DO GUS ----------------------------------- pag 33/47 --+
| (=) [Manuscrito] [Docs] [Fichas*2] [Mapas]                     |
+-----------------+----------------------------------------------+
| PARTY           | Cauã Berenger, "Volt"                        |
| > Gus (auto)    |                                              |
| > Cauã [NEW]    |  [retrato esboço cursiva: cabeça meia-perfil |
| > Iara          |   com cicatriz fina sobre sobrancelha;       |
| > Bento         |   campo "olhos" preenchido: castanho-Pythia] |
| > Linda         |                                              |
| > Dante         |  Idade: 13                                   |
| > Jaci          |  Setting: Dutos Infernais                    |
|                 |  Linguagem: Pythia                           |
| ANTAGONISTAS    |  Família: 5 (família dele) [esboço esboço]  |
| > Sterling      |                                              |
|   (parcial)     |  "Cauã não fala do irmão. Eu sei do irmão.  |
| > Patch-Zero    |   Ele não sabe que eu sei. Eu não vou       |
|   ??? glitch    |   contar até ele querer contar."             |
| > Adila Murm.   |                                              |
| > Cassiano V.   |  [Sticky-note verde: atualizado]             |
|                 |  "Cauã me chamou de 'mano' hoje. Primeira   |
| BESTIARY        |   vez. Eu anotei aqui pra não esquecer."     |
| > Drone Sterli  |                                              |
|   (pag 4/4 ★)   |                                              |
| > Verme-Vírus   |  [linha foreshadow: ler doc 02 + doc 13]    |
|   (pag 2/4)     |  [linha foreshadow: ler doc 09]              |
| > Esporo Inst.  |                                              |
|   (pag 1/4)     |                                              |
+-----------------+----------------------------------------------+
| Knowledge desta categoria: 14/40    [foreshadow: 4 ativos]     |
+----------------------------------------------------------------+
| [J] fechar    [Tab] mudar aba    [↑↓] navegar    [Enter] abrir |
+----------------------------------------------------------------+
```

Bestiary mostra estrelas preenchidas (`★`) conforme páginas se completam. Inimigo mestre (4 págs) com todas as estrelas = Knowledge 100% para ele = RNG zerado contra ele (Pillar 1, Knowledge Progression).

### 2.4 Aba 4: Mapas + Timeline

```
+-- DIÁRIO DO GUS ----------------------------------- pag 41/47 --+
| (=) [Manuscrito] [Docs] [Fichas] [Mapas*1]                     |
+-----------------+----------------------------------------------+
| MAPAS (8)       | NÚCLEO METROPOLITANO: explorado 67%          |
| > Núcleo Met.   |                                              |
|   67% [NEW]     |  [grid esboço cursiva, ruas em ângulo reto.  |
| > Periferia I.  |   Áreas exploradas em tinta cheia; áreas     |
|   45%           |   não-exploradas em hachura leve. Sticky     |
| > Setor Mirage  |   marrom: "voltar aqui c/ Bento - portão"]   |
|   12%           |                                              |
| > Zona Silênc.  |  Pontos de interesse marcados:               |
|   8%            |   1. Casa Vance (seta com coração rabiscado) |
| > Anel Verde    |   2. Escola pública (gus rabiscou "ufa")     |
|   0%            |   3. Pilha Sobrecarregada (estrela ★)        |
| > Dutos Infer.  |   4. Praça Central (fonte recorrente 🌀)     |
|   31%           |   5. Cúpula Sterling (X vermelho ENORME)     |
| > Catedrais Sy. |                                              |
|   3%            |  [Sticky-note cyan: cross-ref doc 01]        |
| > Selve Sombria |                                              |
|   0%            |                                              |
|                 |                                              |
| TIMELINE        |                                              |
| > Era 1         |                                              |
| > Era 2         |                                              |
| > Era 3 [NEW]   |                                              |
|   12 eventos    |                                              |
+-----------------+----------------------------------------------+
| Mapas: 166/800 tiles  ·  Timeline: 14/50+ eventos              |
+----------------------------------------------------------------+
| [J] fechar  [Tab] mudar aba  [↑↓] navegar  [M] alternar map/tl |
+----------------------------------------------------------------+
```

Timeline expande por era: clicar em "Era 3 [NEW]" abre lista cronológica filtrada (15-20 itens com data, evento, link para entry-manuscrito se Gus testemunhou).

---

## 3. Layer 2 (texto limpo do conteúdo)

Dentro da página visível (área de detalhe direita), o conteúdo da entry **renderiza em fonte clara legível**, não em cursiva pura. Razões:

1. **Imersão visual** preservada (frame ainda é o caderno escolar desenhado).
2. **Acessibilidade de leitura** (cursiva infantil é difícil para dislexia, idiomas localizados, fonte pequena).
3. **Escalabilidade** (cursiva renderizada como SDF para 30+ entries longas é caro em perf).

A cursiva da layer 1 aparece em:

- **Cabeçalho da entry** ("Dia 14 de setembro.")
- **Margens** (anotações curtas, máx 5 palavras: "lembrar disso", "Bento talvez sabe")
- **Sticky notes anexos** (texto curto, todo em cursiva)
- **Esboços** (descrições visuais no estilo de garatuja técnica)

Corpo da entry: **fonte sans-serif clara (ex: Inter)**, no tamanho base (na tela-base de 1920x1080, o dobro do natural da fonte) ou no dobro dele, nunca menor, espaçamento generoso, alinhamento à esquerda (não justificado, pois justificado quebra leitura cursiva). Pillar 4 + acessibilidade.

### 3.1 Tipografia detalhada

| Elemento | Fonte | Tamanho | Cor | Notas |
|---|---|---|---|---|
| Cabeçalho entry (cursiva) | Caligráfica custom 11 anos | base ou dobro | `#1B2238` | SDF, kerning irregular planejado |
| Corpo entry (limpo) | Inter ou similar sans-serif | base ou dobro | `#1B2238` sobre `#E8DDC4` | WCAG AA mínimo |
| Margens (cursiva) | Caligráfica custom 11 anos | base ou dobro | `#1B2238` ou `#C03030` | Itálico curto |
| Sticky notes (cursiva) | Caligráfica custom 11 anos | base ou dobro | `#1B2238` ou `#C03030` | Sobre fundo colorido do post-it |
| Aba (cursiva) | Caligráfica custom 11 anos | base ou dobro | branco/papel | Levemente torto |
| Hint de input | Inter mono | base ou dobro | `#1B2238` 70% | Sempre presente no rodapé |

Tamanho (decisões do líder de 23/12/2026; regra geral em `docs/design/pillars.md`, Pilar 4, seção "Acessibilidade"): na tela-base de 1920x1080, o tamanho base da letra é o dobro do tamanho natural da fonte, e todo texto do Diário fica nesse tamanho base ou no dobro dele, nunca menor; a opção "letra grande" dobra o texto do Diário.

---

## 4. Interação

### 4.1 Abertura/fechamento

- **PC keyboard:** tecla **`J`** (de Diário; mnemonic) abre/fecha.
- **Gamepad:** botão **MENU** (Start) → seleciona "Diário" no menu de pausa OU atalho direto via **D-pad up** (configurável).
- **Touch:** não suportado em G1 (decisão Fase 1).
- **Mouse:** clique no ícone do Diário no canto do HUD principal (sempre visível, discreto).

### 4.2 Navegação

| Input PC | Input gamepad | Ação |
|---|---|---|
| `Tab` | RB / R1 | Próxima aba |
| `Shift+Tab` | LB / L1 | Aba anterior |
| `↑` `↓` | D-pad vertical / stick L | Navegar lista de entries |
| em aberto, aguarda o líder | em aberto, aguarda o líder | Virar a página para a frente ou para trás (§1.2) |
| `Enter` | A / X | Abrir entry selecionada |
| `Backspace` / `Esc` | B / O | Voltar para lista |
| `J` | START / Menu | Fechar o Diário |
| `M` (na aba 4) | Y / Triangle | Alternar entre Mapa e Timeline dentro da aba 4 |
| `V` (na aba 2) | Y / Triangle | Ver doc físico fullscreen |
| `F` (em entry com foreshadow ativo) | Y / Triangle | Saltar para entry conectada (cross-link Bloco I) |

### 4.3 Sticky notes coloridos como atalhos

Sticky notes pendurados na borda direita são **clicáveis/selecionáveis**:

- **Hover/foco:** sticky se destaca + popup curto mostra entry-alvo.
- **Click/A:** salta direto para entry referenciada, sem passar pela lista.
- **Função narrativa:** o jogo (sistema [[foreshadow-links]]) **acrescenta sticky notes automaticamente** quando Knowledge atinge threshold. Player sente que o próprio Gus está "puxando uma página que conecta com outra".
- **Limite visual:** máximo 5 sticky notes visíveis por vez. Excedente vira "leque" expansível.

---

## 5. Triggers de atualização (popup HUD)

Quando nova entry chega no Diário durante gameplay, **popup discreto** aparece no canto superior direito da tela (HUD principal, fora do Diário):

```
+--- HUD popup (canto superior direito) -----+
|  [ícone Diário]   Nova página no Diário    |
|                   "Manuscrito atualizado"  |
+--------------------------------------------+
```

- **Duração:** 4 segundos. Fade-in 0.5s, idle 3s, fade-out 0.5s.
- **Cor da borda:** depende do tipo de entry:
  - Azul-marinho `#1B2238` = Manuscrito
  - Marrom-pergaminho `#7A5A3A` = Doc descobrível
  - Verde-folha `#2E5447` = Ficha/Bestiary
  - Amarelo-mapa `#D4A847` = Mapa/Timeline
- **Som diegético:** virar página de papel curto (~0.6s, foley capturado).
- **Player não-disrupted:** popup é cosmético; gameplay continua. Player pode abrir Diário depois pela tecla J.
- **Acessibilidade:** popup também tem ícone forma + texto, não só cor (compatível daltonismo). O som do popup tem par na tela, sempre ligado: o próprio popup, com ícone e texto (decisão do líder de 23/12/2026; regra geral em `docs/design/pillars.md`, Pilar 4). A vibração leve no controle, se ativada, vem somada ao par, nunca no lugar dele.

### 5.1 Caso especial: invasão Patch-Zero (Canal 1, ver [[lore-bible]] §8.3)

Quando Patch-Zero adiciona entry sozinho:

- **Popup tem cor anômala** vermelha `#F43F5E` + glitch tipográfico ("Nov4 p4gin4...").
- **Som diegético:** página + estática curta de rádio (~1.2s).
- **Letra dentro da entry:** **NÃO é cursiva do Gus**. É tipográfica corrompida (monospace glitching). Player percebe imediatamente que Gus não escreveu aquilo.
- **Cabeçalho ao abrir:** `[ENTRY 0x????]` em vez de "Dia X do mês Y".
- **Frequência:** 1-3 invasões por arco companion (total ~10 entries no jogo). Cada uma é evento, não ambient.

---

## 6. Knowledge HUD (separado do Diário)

Knowledge é dado **técnico** mostrado no HUD principal, **não dentro do Diário**.

```
+-- HUD canto inferior direito ----+
|  Knowledge                       |
|  Total: 47%        ★★★★☆         |
|  Bestiary: 32%                   |
|  Lore: 58%                       |
|  Companions: 71%                 |
|  Mundo: 41%                      |
+----------------------------------+
```

- **Sempre visível** (opção de minimizar para ícone-só).
- **Mostra percentual exato** por categoria + total ponderado.
- **Estrelas** ★ representam tier de gating (Bronze/Prata/Ouro → 0/3/5 estrelas). Ver [[knowledge-gates]].
- **Diário NÃO repete esses números.** Diário mostra **estado narrativo** (entry parcial/completa/cross-linked). Player consulta HUD para "quanto preciso ainda"; consulta Diário para "o quê descobri".

Justificativa de separação: Pillar 1 quer Knowledge Progression como **anti-grind real**, então o número precisa ser legível e perseguível (HUD). Pillar 4 + diegese narrativa querem o Diário como diário de criança, e criança de 11 anos prodígio **não rotula a si própria com porcentagem**. Os dois sistemas coexistem sem se anular.

---

## 7. Estados especiais de entry

### 7.1 Entry parcial (Knowledge baixa)

- **Texto borrado** em ~40% das palavras (efeito visual: censura analógica feita a caneta + manchas de tinta).
- **Esboços incompletos:** silhueta com "?" no centro, pontos de interrogação onde Gus não confirmou ainda.
- **Campos vazios:** ficha de inimigo com "ataques: ???", "fraqueza: ???".
- **Sem cross-links** (sticky notes ausentes).

### 7.2 Entry completa (Knowledge alta)

- **Texto cristalino**, sem borrões.
- **Esboços finalizados:** trace cuidadoso, anotações marginais densas.
- **Campos preenchidos:** todas as estatísticas, fraquezas, padrões, atalhos.
- **Cross-links destravados:** 1-4 sticky notes apontando para entries conectadas.

### 7.3 Entry de foreshadow (cross-link Bloco I ativo)

Quando Knowledge atinge gate específico, entry-setup ganha **sticky note adicional** apontando para entry-payoff:

```
+------------------- página entry-setup -----------+
|  "Dia 4. O Dante quis ver meu Tavus-Drive hoje. |
|   Eu mostrei. Ele perguntou se podia ajustar    |
|   o firmware. Eu disse não."                     |
|                                                  |
|  [esboço: antebraço esquerdo com Tavus em destaque]  |
|                                                  |
|  ___________________________________________     |
|  [Sticky-note laranja, ADICIONADO depois]        |
|  >> doc 08 (memorando Vorto)                     |
|     "olha o que ele tinha que fazer"             |
+--------------------------------------------------+
```

Sticky note aparece **só quando jogador atinge Knowledge suficiente** OU **descobre doc 08** (cross-trigger). Antes disso, entry-setup parece banal. Depois, vira retroativamente sinistra.

Lista completa de plants/payoffs em [[foreshadow-links]] (130 plants canônicos Bloco I).

---

## 8. Acessibilidade

- **Letra grande:** o texto do Diário fica no tamanho base, o dobro do natural da fonte na tela-base de 1920x1080, ou no dobro dele, nunca menor; a opção "letra grande" dobra o texto do Diário, como dobra as falas e o texto de carta. O tamanho da letra é uma das quatro escolhas da tela de proteções da primeira abertura e muda a qualquer hora (decisões do líder de 23/12/2026; regra geral em `docs/design/pillars.md`, Pilar 4, seção "Acessibilidade").
- **Cursiva substituível:** opção "**Bloco-letra para anotações**" em opções → toda layer 1 (cabeçalhos, margens, sticky notes) renderiza em sans-serif limpo. Reduz imersão diegética mas garante leitura para dislexia/baixa visão.
- **Contraste WCAG AA mínimo:** texto sobre papel = 7.1:1 (atende AAA). Sticky notes coloridos têm contraste validado individualmente.
- **Daltonismo:** sticky notes não dependem só de cor. Cada cor tem forma distinta:
  - Laranja: post-it retangular padrão (forma 1)
  - Verde: post-it com canto dobrado (forma 2)
  - Vermelho: post-it com fita adesiva atravessada (forma 3)
  - Cyan: post-it triangular (forma 4)
- **Voice-over por entry:** ideia registrada, **fora da 1.0** (`C-04`, `GODS_LAWS.md` GW-29: o corte é amplo, o jogo não tem voz nenhuma, e a distinção "UI assistiva, não personagem" não abre exceção). Se voltar, é como **add-on pós-lançamento**, preservando a descrição original: opcional, ativado em opções, lê em voz neutra (não dramatizada) o conteúdo da entry; Gus aos 11 não seria dublado, a leitura seria assistiva, nunca personagem. Cobertura de idioma nesse cenário futuro deixa de ser dúvida: pt-br e inglês já nascem juntos na 1.0 (`C-09`), então o add-on herdaria os dois locales prontos.
- **Navegação keyboard-only completa:** zero ação exige mouse. Hint de input sempre visível no rodapé.
- **Indicador de "página nova" multimodal:** cor + número + ícone + (opcional) som de notificação. Pillar 4 já exige multimodalidade (sangue + postura + ícone + barra HP no combate); Diário herda mesmo princípio.
- **Pausa de gameplay ao abrir:** combate turn-based pausa naturalmente fora do turno; em exploração, abrir Diário pausa o mundo (sem inimigos atacando enquanto lê). Reduz ansiedade temporal.

---

## 9. Performance e save

### 9.1 Render

- **Caderno (layer 1):** sprite atlas único de ~2048² contendo o caderno escolar desenhado, abas, sticky notes (todas as cores), bordas, fita adesiva, manchas. Tudo pré-renderizado, exportado uma vez. Custo runtime: 1 draw call para frame. A arte do caderno é gerada pelo líder (§1). Em aberto, aguarda o líder: se a capa entra no atlas (§1.1) e se a arte gerada pelo líder passa por Krita/Aseprite antes de ir para o atlas.
- **Conteúdo (layer 2):** text rendering on-demand via a UI da engine própria (glintfx sobre C++23). Cache de strings recentes. Nunca pre-renderiza todas as entries simultaneamente.
- **Esboços:** sprites pequenos pré-renderizados, atlas separado por aba (4 atlas no total). Carregados sob demanda.
- **Custo total estimado de Diário aberto:** ~5-10 draw calls + 1-2 MB VRAM. Negligível frente ao gameplay.

### 9.2 Save (envelope binário selado, versionado `save_version: 1`)

Salva **apenas state mínimo**, dentro do mesmo envelope binário selado e versionado do projeto (`GODS_LAWS.md` GW-18/GW-25), nunca em formato de texto:

- **IDs de entries destravadas** (`entries_unlocked`) e **lidas** (`entries_read`), como conjuntos.
- **Sticky notes ativas** (`stickynotes_active`): cada entry-gatilho aponta para a lista de conexões acesas por ela (ex.: `m_dante_drive_4` → `d_08`; `m_fonte_recorrente` → `b_bento_lv2`).
- **Aba atual** (`current_tab`) e **última entry aberta** (`last_entry_open`), para retomar o Diário no mesmo lugar.
- **Score de conhecimento por categoria** (`knowledge_score`): bestiary, lore, companions, mundo, total.

- **IDs canônicos** para cada entry (esquema `<tipo>_<slug>[_<lvl>]`): `m_*` manuscrito, `d_*` doc descobrível, `f_*` ficha, `b_*` bestiary, `mp_*` mapa, `t_*` timeline. Definidos individualmente nos `entries-*.md`.
- **Migrators desde D1** (alinhado com decisão Fase 1, CLAUDE.md raiz). Se schema muda, migrator converte.
- **Tamanho de save** estimado: ~3-8 KB para Diário cheio. Texto das entries vive nos `entries-*.md` (data, não save); save só armazena qual ID está destravado/lido.

### 9.3 Loading

- Diário não pré-carrega conteúdo na boot. Lazy load por aba ao abrir pela primeira vez na sessão.
- Cache em memória durante sessão (entries já vistas ficam quentes).
- Reset de cache ao fechar o Diário (recupera ~1-2 MB se RAM apertada).

---

## 10. Plataforma

| Plataforma | Input | Notas |
|---|---|---|
| **PC Linux (AppImage / .tar.gz)** | Keyboard + mouse + gamepad (Xbox/PS4/PS5 nativo via GlintFx) | Decisão Fase 1 canônica. |
| **PC Windows (sem signing G1)** | Idem PC Linux | Decisão Fase 1 canônica. |
| **Touch / mobile** | Não suportado em G1. | Fora de scope. |
| **VR** | Não suportado. | Fora de scope. |

Tecla padrão PC: **`J`**. Remapeable em opções (Pillar acessibilidade; `accessibility-specialist` requirement).

Gamepad padrão: **MENU + D-pad up** para abrir; **B/O** para fechar. Remapeable.

Resolução suportada: 1280×720 mínimo (o caderno renderiza ok em 720p), 1920×1080 alvo, 2560×1440 e superiores escalam via UI anchors. 4:3, 16:9, 21:9 suportados (o caderno mantém aspect 4:3 interno). Em aberto, aguarda o líder: o que preenche as bordas em 21:9, se letterbox preto ou a tela de jogo em pausa por trás do caderno.

---

## 11. Casos edge / regras de exceção

- **Diário durante combate:** abrir Diário **fora do turno do Gus** é instantâneo (combate pausa). **Durante o turno do Gus**: bloqueado (player não fica abrindo wiki para vencer combate; isso vai contra Pillar 1, Knowledge precisa ser farmado antes, não consultado no meio da luta). Tooltip explica: "Você consultará o Diário melhor depois deste turno."
- **Diário durante diálogo:** bloqueado. Diálogo é prioridade narrativa; Diário disponível antes ou depois.
- **Diário durante cutscene:** bloqueado.
- **Diário durante combate boss (turno inimigo)\:** disponível (player ansioso pode ler bestiary do boss no turno do inimigo, com a luta em pausa; permite Knowledge farming reativo).
- **Diário no menu principal (antes de game iniciar):** indisponível (faz parte do save, não meta-jogo).
- **Diário em new game+:** persiste IDs Bronze (sem reset) MAS reseta entries Prata/Ouro (incentiva re-descobrir gates). Decisão preliminar; revalidar pós-vertical-slice.
- **Diário pós-final:** sempre acessível. Player pode revisitar tudo. Knowledge total congelada no valor final atingido.

---

## 12. Cross-refs

- **[[_INDEX]]**: princípio do Diário + decisões macro Bloco H.
- **[[pillars]] §Pillar 1**: Knowledge Progression (anti-grind real, sources/decay).
- **[[pillars]] §Pillar 4**: tom de 11 anos (cursiva, voice, multimodalidade).
- **[[in-world-docs]]**: 15 documentos descobríveis que populam aba 2.
- **[[foreshadow-links]]**: 130 plants Bloco I, sticky-note conectivo.
- **[[entries-manuscrito-glossario]]**: conteúdo aba 1.
- **[[entries-docs-descobriveis]]**: conteúdo aba 2.
- **[[entries-fichas-bestiary]]**: conteúdo aba 3.
- **[[entries-mapas-timeline]]**: conteúdo aba 4.
- **[[knowledge-gates]]**: tiers Bronze/Prata/Ouro + decisão de unlock.
- **`art/style-guide.md`**: paleta canônica (papel envelhecido `#E8DDC4`, tinta `#1B2238`, laranja Gus `#FF6B1A` em sticky notes-âncora).
- **`characters/gus.md`**: voice/cursiva do Gus aos 11 anos.
- **`docs/decisoes-do-lider.md`**, linha 31: lugar das páginas de cartas, base do §2.1.1.
- **`docs/decisoes-do-lider.md`**, entradas das 09:06 e 09:07 de 26/12/2026: o Diário volta a ser de papel, caderno escolar, sobre a tela de jogo em pausa, com páginas para tocar e virar sem animação, base do §1.
- **`docs/design/mecanicas/deck-mao-sistema.md`** §5: a bancada, tela de montar o baralho, onde vivem a coleção e a mestria das cartas.
- **`docs/design/mecanicas/combat.md`** §10: tabela de receitas de combo, que dispara a página de combo do §2.1.1.

---

**Última revisão:** 30/12/2026: o Diário que abre sozinho na volta (§1.2, §1.4) e a página de perguntas em aberto (§2.1.2), pelas decisões do líder de 30/12/2026. Revisão anterior: 26/12/2026: o Diário volta a ser de papel, um caderno escolar desenhado, com capa, etiqueta, mancha de café, adesivos e fita, sobre a tela de jogo em pausa, com páginas para tocar e virar sem animação e a arte do caderno gerada pelo líder (§1, §1.2, §1.3 e §9.1; a linha de virar a página em §4.2; o nome do objeto em §2, §3, §4.1, §4.2, §5, §6, §9.3 e §10; a luta em pausa em §11), pela decisão do líder de 26/12/2026; a capa (§1.1), o comando de virar a página, o som de abrir e de virar a página, a transição do caderno, o acabamento da arte e as bordas em 21:9 ficam em aberto, aguardando o líder. Revisão anterior: 23/12/2026: página de combo (§2.1.1) pelas decisões do líder de 23/12/2026; tamanho de letra, com o tamanho base no dobro do natural na tela-base de 1920x1080 (§3, §3.1 e §8), e par na tela do som do popup (§5) pelas decisões de acessibilidade e de letra do líder de 23/12/2026. Revisão anterior: 2026-05-16. Canônico Bloco H, UI/UX Spec do Diário. Atualizações exigem aprovação do criador supremo.
