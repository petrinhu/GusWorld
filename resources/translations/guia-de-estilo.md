# Guia de estilo e glossário dos textos do jogo

> **Status:** aprovado pelo líder em 23/12/2026, como está, com o glossário e a tabela de nomes da primeira missão (`docs/decisoes-do-lider.md`, "Dor auditiva, letra, glossário e frase do Cauã"), como pedia a decisão do mesmo dia: *"Glossário e guia de estilo curtos por idioma, aprovados pelo líder"*.
>
> **Vale para** todo texto que o jogador lê: os catálogos desta pasta (`pt_br.md`, `en_intl.md`) e o texto que ainda mora em `docs/` e vai virar chave. Este arquivo não é catálogo: nenhuma linha dele vira texto do jogo.
>
> **Ao lado deste guia:** chave, plural, fallback, nome interno, limite de caixa e caracteres em `docs/tech/contrato-i18n.md`; a voz de cada personagem em `docs/narrative/vozes-party.md`; o jeito informal das falas nos dois idiomas em `GODS_LAWS.md` GW-45 e `docs/narrative/guia-dialogos.md` §13.8; trocadilho em `docs/narrative/guia-dialogos.md` §11; fala entre aspas e sem travessão em `docs/narrative/guia-dialogos.md` §8.

---

## 1. Regras dos dois idiomas

**Decididas pelo líder em 23/12/2026:**

- **Texto por área.** O inglês vem logo depois do português de cada cena, e a área só fecha com os dois.
- **Fala do Gus em inglês.** Quem escreve propõe, e o líder aprova em lotes por cena, com as falas de assinatura uma a uma. Sem aprovação, a chave inglesa fica vazia e o jogo mostra o português (`contrato-i18n.md` §3.2). O inglês dos textos do Gus nas páginas de combo é aprovado um a um.
- **Primeira fatia.** Quem escreve propõe também as falas novas do Gus, e o líder aprova.
- **Revisão do inglês antes da venda:** é da sessão do Claude (verbatim do líder: *"voce revisa"*). Não há falante nativo contratado.
- **Trocadilho:** duas regras, pelo tipo de fala (`guia-dialogos.md` §11).
- **Nenhuma palavra legível é pintada na arte.** Placa e cartaz mostram a escrita inventada ou símbolos, e o sentido aparece quando o jogador lê com os óculos, vindo do arquivo de textos. Rótulo de mapa e anotação de esboço são escritos pelo GlintFx por cima do desenho.
- **Inscrição cifrada guarda só nome próprio, número ou palavra da língua inventada.** Resposta de enigma que seja palavra comum é conferida por idioma, pelo arquivo de textos.
- **Caracteres:** só os que a fonte da caixa desenha. Os que faltam são acrescentados (ª, º, as setas, π e o mínimo de sinais de conta, numa lista fechada depois de varrer os textos), e uma conferência automática reprova texto com caractere fora da fonte (`contrato-i18n.md` §8.5).
- **Idiomas futuros:** só espanhol, francês, italiano e alemão, os latinos que a fonte desenha. Nenhum texto promete outro.
- **Caixa com limite de letras e de linhas, conferido por máquina**, também num idioma falso 40% mais longo (`contrato-i18n.md` §8).

**Aprovadas com o guia (23/12/2026):**

- **O texto é guardado como aparece na tela.** Se a tela pede maiúsculas, o catálogo guarda maiúsculas, e o código nunca troca a caixa das letras: a troca funciona em português e em inglês e erra no alemão, em que o ß vira SS quando sobe.
- **Tecla nunca vai escrita dentro da frase.** O nome da tecla entra como parte variável (`{confirm_key}`), porque toda tecla pode ser trocada.
- **Efeito sobre o texto** (palavra borrada ou rasurada no Diário) é calculado na hora, por idioma, e nunca pintado.
- **Fala sorteada em pedaços** (código de trapaça) tem cada pedaço como frase completa, que fica de pé sozinha nos dois idiomas.
- **Gênero.** Frase que fala de um nome ("derrotado", "incapacitado") é escrita de forma neutra ("{name} caiu", "Fora de combate: {name}") ou usa `select` com o gênero que o nome traz do dado, nunca o masculino fixo.
- **Número, data e hora vêm do idioma ativo**, nunca escritos dentro do texto: o valor entra como parte variável, e o formato é o de cada idioma abaixo (GW-39).
- **Pontuação comum aos dois idiomas:** reticências com três pontos (`...`); separador de dica `·`, com espaço dos dois lados; tecla sem atribuição mostrada como `—` nos dois.
- **Língua inventada:** vogal longa com acento agudo, que a fonte desenha. O traço em cima (ā), que `docs/narrative/lingua/01-fonologia.md` admite ao lado do agudo, não está na fonte.

---

## 2. Português do Brasil (`pt_br`)

**Do texto da opção que o líder escolheu em 23/12/2026:**

- Tratamento: **você**.
- **"pra" só em fala de personagem; "para" em menu e em texto de sistema.**
- **Palavra do tema, que o jogo ensina, fica:** compilar, scan, mana. **Palavra de sistema vai para o português:** espaço, jogo salvo, salvamento automático (glossário, §4).

**Aprovadas com o guia (23/12/2026):**

- Pergunta direta, sem "Deseja": "Salvar no espaço 3?".
- Maiúscula só no começo da frase e em nome próprio, também em botão e título ("Novo jogo"). Caixa alta só no nome de comando do registro de luta (`COMPILAR`, `GAMBITO`) e, raramente, para ênfase.
- Botão com verbo no infinitivo: "Salvar", "Carregar".
- Plural sempre pela forma aprovada em 01/09/2026 (`contrato-i18n.md` §6.2), nunca com "(s)". No português, o CLDR conta o zero junto com o um ("0 minuto"), então frase que pode receber zero escreve o caso `=0`: `{count, plural, =0 {nenhum minuto} one {# minuto} other {# minutos}}`.
- Formatos, medidos no CLDR 48 em 23/12/2026 (a data com o mês escrito, decidida para o inglês, vale também para o português):

| O quê | Forma |
|---|---|
| Número | 1.234,5 |
| Porcentagem | 40% |
| Data | 23 de dez. de 2026 (curta) e 23 de dezembro de 2026 (longa), sempre com o mês escrito |
| Hora | 19:12 |
| Tempo de jogo | 12 h 5 min |
| Lista | Gus, Cauã e Jaci |
| Ordem alfabética | pelo idioma, com acento: Abelha, água, Água, Ônibus, Ovo, Zebra; nunca "Água" depois do "Z" |

---

## 3. Inglês (`en_intl`, americano informal)

**Lei (GW-45, emenda do líder de 01/01/2027; texto aprovado e exemplos em `docs/narrative/guia-dialogos.md` §13.8):**

- **Todo texto em inglês é americano informal, do jeito que se fala:** contrações (don't, gonna, it's), "you guys", palavra do dia a dia e grafia americana. Nunca britânico nem formal.
- **A tradução recria o jeito da fala**, e não copia palavra por palavra.
- **Ficam sérios, mas americanos:** os Mestres, a liturgia do Bento, os livros, as cartas antigas e os papéis da empresa. Os textos muito antigos podem soar solenes.
- **Os menus ficam simples e claros.**
- **O sotaque americano de cada lugar continua valendo** (`docs/narrative/guia-dialogos.md` §13.5).

Trocas que aparecem muito na revisão:

| Evite | Use |
|---|---|
| cannot, will not | can't, won't |
| Save failed. | Couldn't save. |
| Take a proper look. (britânico) | Take a good look. |
| Keep straight on. (britânico) | Keep going straight. |
| Put it on charge. (britânico) | Put it on the charger. |
| And if I write it wrong? (cópia do português) | What if I write it wrong? |

**Decidido pelo líder em 23/12/2026:**

- **Grafia americana em todo texto:** color, gray, center, realize.
- **Sotaque é traço de personagem**, anotado na ficha ou no guia de voz dele, como o `thee/thy/thou` do Bento nos momentos solenes (`vozes-party.md`), ou vem do lugar onde o morador vive. Fora da fala de personagem, nenhum sotaque.
- **Data sempre com o mês escrito**, nunca só números: Dec 23, 2026. Exceção registrada na área cifrada.

**Aprovadas com o guia (23/12/2026):**

- Formatos, medidos no CLDR 48 em 23/12/2026: número 1,234.5; porcentagem 40%; hora 7:12 PM; tempo de jogo 12 hr 5 min; lista com vírgula antes do "and" (Gus, Cauã, and Jaci).
- Contração em fala: "I'm", "don't", nunca "I am" solto, como `vozes-party.md` §5 já fixa para o Cauã. Pela GW-45, vale também para a narração e para a frase de tela; nos textos sérios, a forma inteira pode ficar.
- Maiúscula só no começo e em nome próprio, também em botão e título ("Start game"), como o catálogo já faz.
- Tratamento com ponto, como no inglês americano: Mr., Ms.
- Possessivo do Gus: Gus's.

---

## 4. Glossário

| pt-BR | en | Nota |
|---|---|---|
| compilar | compile | palavra do tema, fica (decidido) |
| scan | scan | palavra do tema, fica (decidido) |
| mana | mana | palavra do tema, fica (decidido) |
| espaço | slot | o lugar de um jogo salvo na lista; nunca "slot" no português (decidido) |
| jogo salvo | save | o substantivo; nunca "save" no português (decidido); o verbo é "salvar" |
| salvamento automático | autosave | nunca "autosave" no português (decidido) |
| perfil | profile | perfil de jogador |
| Diário | diary | o ebook do Gus, aberto numa tela LCD como um livro desenhado |
| legendas dos sons | captions | "descrição de áudio" (*audio description*) é outra coisa, a narração para quem não vê |
| tremor da tela | screen shake | |
| rastro de movimento | motion blur | |
| fundo em camadas | parallax | |
| controle | controller | sem "gamepad" |
| efeitos sonoros | sound effects | sem "SFX" |
| reboot, offline | reboot, offline | ficam na fala do mundo (grito de luta, registro de luta), porque ali são palavra do tema, e não menu |
| XP, AP | XP, AP | siglas do gênero, iguais nos dois idiomas |
| força antiga | the old force | nome da força do enredo; fixado em 02/01/2027, 04:27 ("the old force" no jogo todo) |
| Matriz Ortodôntica | Orthodontic Matrix | nome próprio da Matriz; fixado em 02/01/2027, 04:47 |
| Hardcore | Hardcore | nome do modo, igual nos dois idiomas |
| Don't deploy on Friday! | Don't deploy on Friday! | nome de conquista, sem tradução nos dois idiomas (decidido em 23/12/2026) |

---

## 5. Nomes

### 5.1 Regra por classe (decidida pelo líder em 23/12/2026)

- **Nome de pessoa não muda:** Gus, Cauã, Doralice.
- **Tratamento se traduz:** Seu Bertoldo vira Mr. Bertoldo (aprovado em 23/12/2026).
- **Lugar com palavra comum traduz a palavra comum:** Praça da Compilação vira Compilation Square (aprovado em 23/12/2026). O nome próprio dentro dele fica.
- **Palavra da língua inventada e marca ficam iguais:** Pythia, C-Arcane, Tavus-Drive, Neo-Sylvania.
- **Bicho com jogo de palavras ganha nome inglês próprio**, que recria o jogo (`guia-dialogos.md` §11, regra 2).
- **Carta de mestre:** o título, no idioma do jogador, vai na faixa; o apelido em inglês, que nunca se traduz, vai em letra menor na linha de tipo (decisão de 23/12/2026; as camadas de nome em `docs/design/mecanicas/cartas-technomagik.md` §8.1.1).
- **A tabela cresce por área**, a partir da primeira fatia, e os inventários (`CHARS.md`, `PLACES.md`) ganham a coluna do inglês.
- **Coisa nomeada com palavra comum** (objeto, autômato) segue a regra do lugar, como o Sentinela Bit, que vira Sentinel Bit (aprovado em 23/12/2026).

### 5.2 Tabela da primeira missão (aprovada pelo líder em 23/12/2026)

Vale para a missão de abertura de `docs/design/primeira-fatia-jogavel.md`, do quarto do Gus à saída dos Dutos, com a boca dos Dutos no Pátio de Sucata, na metade norte, e só os níveis de cima dos Dutos (decisões do líder de 23/12/2026). O estado é o da forma inglesa: o líder aprovou a tabela como está em 23/12/2026; "igual nos dois" segue a regra da classe; as cartas sem nome esperam o nome, que é do líder.

| Classe | pt-BR | en | Estado | Nota |
|---|---|---|---|---|
| Pessoa | Gus | Gus | igual nos dois (regra da pessoa) | `ACTOR_GUS` |
| Pessoa | Cauã | Cauã | igual nos dois (regra da pessoa) | `ACTOR_CAUA`; o til fica, e a fonte desenha o ã |
| Apelido | Volt | Volt | igual nos dois | já é palavra inglesa |
| Pessoa | Doralice | Doralice | aprovado em 23/12/2026 | |
| Autômato | Sentinela Bit | Sentinel Bit | aprovado em 23/12/2026 (`ACTOR_SENTINELA_BIT`) | |
| Lugar | quarto do Gus | Gus's room | aprovado em 23/12/2026 | |
| Lugar | Edifício Vance | Vance Building | aprovado em 23/12/2026 | a forma inglesa já aparece num roteiro de imagem |
| Lugar | Distritos Inferiores | Lower Districts | aprovado em 23/12/2026 | |
| Lugar | Pátio de Sucata | Scrap Yard | aprovado em 23/12/2026 | ver a colisão abaixo |
| Lugar | Ferrovelhos | Junkyards | aprovado em 23/12/2026 | entra se o texto da missão disser de onde a Doralice é |
| Lugar | Dutos Infernais | Infernal Ducts | aprovado em 23/12/2026 | a forma já está em duas falas da Cena 15 em `en_intl.md` |
| Lugar | Subestação 7 | Substation 7 | aprovado em 23/12/2026 | entra se os destroços ficarem nos níveis de cima |
| Lugar | Hospital | Hospital | aprovado em 23/12/2026 | o lugar ainda não tem entrada no `PLACES.md` |
| Objeto | óculos táticos | tactical glasses | aprovado em 23/12/2026 | o Gus usa óculos (`CHARS.md`); "Tactical Goggles" foi marcado como invenção em `docs/design/propostas/copy-stubs-combate.md` §8; o nome aparece numa fala do Gus, cujo inglês é do líder |
| Marca | Tavus-Drive | Tavus-Drive | igual nos dois | |
| Linguagem do mundo | Pythia, C-Arcane | Pythia, C-Arcane | igual nos dois | |
| Carta comum | Pulso Elétrico | Electric Pulse | aprovado no lote D19a (23/12/2026) | |
| Carta comum | Raiz Curativa | Healing Root | aprovado no lote D19a (23/12/2026) | |
| Carta comum | `eco_sonico`, `fenda_criptica`, `impacto_cinetico` | | sem nome nos dois idiomas | o arquivo de cada carta cita uma chave que não existe no catálogo; nome de carta é do líder |

**Fora da tabela:** o Pilar Era 1, se for o pilar grande que a decisão do líder de 23/12/2026 deixa para depois da primeira missão.

**Colisão:** Ferrovelhos, Pátio de Sucata e Mercado da Sucata Honesta viram, em inglês, três nomes de ferro-velho (Junkyards, Scrap Yard, Honest Scrap Market). O português tem a mesma proximidade, com "sucata" duas vezes, e os três ficam como estão (aprovado em 23/12/2026).

---

## 6. Limite de caixa

Na tela-base de 1920x1080, o tamanho base da letra é o dobro do tamanho natural da fonte (decisão do líder de 23/12/2026). Os limites de letras e de linhas por tipo de caixa, o que já está fixo e o que espera as telas estão em `docs/tech/contrato-i18n.md` §8, e a conta de letras por linha nesse tamanho, no §8.3. Para quem escreve: escreva dentro do limite do idioma mais longo, nunca só do português, porque a conferência reprova o estouro em qualquer idioma.

---

**Última revisão:** 2027-01-01: o inglês do jogo é americano informal (§3), pela emenda da GW-45 confirmada pelo líder em 01/01/2027. Revisão anterior: 2026-12-26: a nota do Diário no glossário, o ebook do Gus aberto numa tela LCD como um livro desenhado (§4), pela decisão do líder de 26/12/2026 sobre o Diário. Revisão anterior: 2026-12-23: guia, glossário e tabela de nomes da primeira missão aprovados pelo líder como estão, e tamanho base da letra no dobro do natural na tela-base de 1920x1080 (§6), pelas decisões do líder de 23/12/2026.
