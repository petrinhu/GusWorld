<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Trava dos pais, modo protegido e tempo de jogo

> **O que é:** a regra que decide o que cada idade vê, quem libera, como o responsável limita o tempo de jogo e o que muda quando o jogo está no modo protegido.
>
> **Origem:** decisões do líder de 25/12/2026 (20:27 e 21:10, limite de tempo e pergunta secreta) e de 30/12/2026 (quinta leva), em `docs/decisoes-do-lider.md`. Entre aspas, a palavra dele, letra por letra.
>
> **Os nomes na tela:** "Modo protegido" e "Modo aberto", e a página das configurações se chama "Controle dos pais" (decisões do líder de 30/12/2026). Nas respostas dele citadas aqui, "leve" é o protegido, e "pesado" é o aberto. Os textos aprovados de todas as telas estão na seção 14.
>
> **O que é proposta:** o que estiver marcado como proposta é do `narrative-designer` e espera o líder.
>
> **Fronteira (LEI ZERO, GW-05):** a janela, a contagem de tempo, a data do dia, a digitação e o desenho das telas são da GlintFx. O jogo escreve só a regra e espera o que ainda não existe (seção 11).
>
> **Regra dos enigmas (GW-38):** a trava não muda enigma nenhum, e qualquer solução em que o jogo aponte a resposta contradiz esta decisão.

---

## 1. Duas idades que não se misturam

| O quê | Idade | Para que serve |
|---|---|---|
| **Classificação do jogo** | 16 ("subir para 16") | o que a loja, o site e a trava dizem |
| **Dificuldade das lutas e dos enigmas** | 14 ("Não, continua para 14 (Recomendado)") | o jogador para quem as lutas e os enigmas são calibrados |

Frase que fala de classificação diz 16. Frase que calibra dificuldade diz 14. Mudar uma não muda a outra.

## 2. O que vale para cada idade

| | Menos de 16 | 16 ou 17 | 18 ou mais |
|---|---|---|---|
| **Como o jogo começa** | modo protegido | modo protegido | modo protegido |
| **Quem abre o modo aberto** | o responsável, com a senha dos pais | a própria pessoa, sem senha | a própria pessoa, sem senha |
| **Lembrete de pausa, a cada 55 minutos** | ligado | ligado até a pessoa mudar | desligado |
| **Envio de conquistas para a Steam** | o jogo pergunta na primeira vez, depois da senha dos pais | desligado até a pessoa mudar | ligado, e dá para desligar |

As respostas do líder: "Na leve, para todos (Recomendado)"; "Sim, a trava passa para 16 (Recomendado)"; "ligado default para crianças e desligado para adultos"; "se for criança pergunta na primeira vez depois da senha dos pais"; "Ligado, e dá para desligar (Recomendado)". Para quem tem 16 ou 17 anos, ele escolheu a opção "Protegido, mas sem senha" ("opcao 1").

## 3. Onde a trava aparece

1. **Na criação de um jogo novo.** O jogo pede a data de nascimento e explica a diferença entre os dois modos. Quando a pessoa tem menos de 16 anos, o responsável cria ali a senha dos pais (§14.1 a §14.5). Quem prefere não dizer a data, ou não cria a senha agora, segue no modo protegido. A data não é gravada: feita a conta, o jogo guarda só a faixa de idade e apaga a data (seção 12).
2. **Nas configurações, em "Controle dos pais"** (§14.8). Tudo fica num lugar só, inclusive a faixa de idade de quem faz aniversário. Qualquer mudança ali pede a senha, quando existe uma; voltar para o modo protegido não pede.

**A senha se pede poucas vezes:** "pede, faz a senha para autorizar e nao pede mais para continuar o jogo no memso save. Somente pede a senha de novo para alterar coisas sensiveis do jogo nas configs, numa aba específica de controle parental."

**A linha da lei:** todo menu de verificação traz "Proteção exigida pelo ECA Digital (Lei Felca)". Nos textos aprovados, ela está na tela da data, na de criar a senha, na que pede a senha (§14.6) e em "Controle dos pais". Na resposta de 30/12/2026, o líder confirmou: "Sim, em todas (Recomendado)".

A tela de proteções da primeira abertura (letra, clarões, pressa e sons, `docs/design/pillars.md`, "Acessibilidade") é outra coisa: continua separada e sem senha.

## 4. Os três botões

O responsável não libera tudo de uma vez. São três partes, cada uma com o seu botão ("Três botões"), e os três ficam dentro do modo aberto (§14.2):

| Botão | O que libera |
|---|---|
| **Mortes e sangue** | o que machuca o corpo: as mortes mostradas na cena, a gota de sangue da luta e os choques leves da noite do circuito |
| **Textos e contos** | os textos sem alívio e os contos antigos do modo aberto (`docs/narrative/biblioteca-cintilante.md` §9) |
| **Sustos** | o escuro, os sussurros e as aparições na força toda |

## 5. O que o modo protegido muda: "Só o jeito de contar"

**Regras (as duas primeiras são a decisão do líder; as outras são proposta que decorre dela):**

1. O fato é o mesmo nos dois modos. Quem joga no protegido sabe quem morreu e por quê.
2. Os finais e a história são os mesmos.
3. Itens, pistas, portas, Knowledge, conquistas e a conta dos 100% são iguais.
4. Fala já aprovada e texto que serve de pista não mudam.
5. O tempo para ler e reagir não muda. Para isso existe o modo sem pressa.
6. Nenhum aviso de "cena cortada" aparece no meio do jogo.

**As 19 cenas e textos com versão suave ("As 19 fortes e médias (Recomendado)").** A coluna do botão está decidida pelo líder (30/12/2026: "Vale a divisão (Recomendado)"): mortes e sangue (cenas 1 a 4, 9 e 10), sustos (cenas 11, 12 e 15 a 18) e textos e contos (cenas 5 a 7, 13 e 14). A cena 8 é escolhida pelo Cronovisor, cena a cena. A 19 segue a decisão anterior: "Mortes e sangue (Recomendado)". O texto de cada versão suave ainda não está escrito.

| # | Cena ou texto | Modo aberto | Modo protegido | Botão (decidido) | Onde está (`docs/`) |
|---|---|---|---|---|---|
| **Fortes** | | | | | |
| 1 | Morte do Dante | a imagem vai para o rosto da mãe; ele aparece no chão, com pouco sangue, e diz as cinco frases | "A mesma cena, sem sangue (Recomendado)" | mortes e sangue | `narrative/arco-principal.md`, `narrative/characters/dante-grid.md` |
| 2 | Morte de Abel, cena sem fala | Abel no chão, pouco sangue, silêncio curto | a imagem volta direto para Caim, sozinho, e para a lâmpada apagada do irmão | mortes e sangue | `narrative/deep/antagonists/arcontes.md` |
| 3 | Fogo do Dragon Victory | o fogo cai sobre os cercadores do castelo | o fogo cai no campo em volta, sem ninguém dentro dele | mortes e sangue | `narrative/deep/dragon-victory-deep.md` |
| 4 | Gota de sangue na luta | gota leve em quem se fere | nenhuma gota; postura, ícone e barra já avisam | mortes e sangue | `design/pillars.md` (Pillar 4) |
| 5 | Lembrança do Bento: a queda do Hilário | o texto conta a corrida e a queda | o texto diz que o Hilário salvou o Bento e não voltou | textos e contos | `narrative/characters/bento-requiem.md` |
| 6 | Como o Vorto atraiu o Dante | o enterro, o escritório e as anotações frias | o mesmo trato em poucas linhas, sem as anotações | textos e contos | `narrative/characters/dante-grid.md` |
| 7 | Contos antigos | os originais, com desenho detalhado e não realista | outra versão, mais leve | textos e contos | `narrative/biblioteca-cintilante.md` §9 |
| 8 | Cenas pesadas do Cronovisor, opcionais | uma cena forte por região; a lista ainda não existe | cada cena já nasce com a versão suave | cena a cena | `design/mecanicas/cronovisor.md` |
| **Médias** | | | | | |
| 9 | Morte do Calixto | acontece durante o ataque | a notícia chega depois da luta | mortes e sangue | `narrative/arco-principal.md`, `narrative/characters/caua-volt.md` |
| 10 | Colapso do Brunus | ele cai depois da vitória, com o corpo falhando | a imagem corta para o Pyotor já cuidando dele | mortes e sangue | `narrative/characters/brunus-vetorial.md` |
| 11 | Eco dos mestres mortos | sala escura e som tenso | sala mais clara e som mais baixo; falas iguais | sustos | `narrative/arco-principal.md` |
| 12 | Zumbis do pântano | clima escuro quando eles se levantam | névoa mais clara e som mais leve; luta igual | sustos | `narrative/environments/02-selve-sombria.md` |
| 13 | Papéis do Davi | a carta e o diário inteiros, com a ameaça | os mesmos fatos, com a ameaça em uma linha | textos e contos | `narrative/in-world-docs.md` |
| 14 | Catálogo de crianças da empresa | cada página diz qual é o trabalho da criança | as mesmas páginas, nomes, datas e números, com frases mais curtas | textos e contos | `narrative/arco-principal.md` |
| 15 | Entradas do Diário que ninguém escreveu | a letra treme e falha | letra parada; texto e tempo iguais | sustos | `narrative/characters/patch-zero.md` |
| 16 | Sussurros | ruído baixo que lembra sussurro | som neutro e mais baixo; o par na tela continua | sustos | `narrative/characters/patch-zero.md` |
| 17 | Visita noturna à casa dos Vance | cena escura | cena mais clara, com os mesmos três suspeitos | sustos | `narrative/arco-principal.md` |
| 18 | Fantasmas na filmadora | o susto que a cena pedir | o fantasma surge devagar, nunca de repente | sustos | `design/mecanicas/filmadora-espectral.md` |
| 19 | Choques na noite do circuito | faísca na ferramenta e choques leves no corpo | só a faísca, porque criança imita | mortes e sangue (decidido) | `design/mecanicas/filmadora-espectral.md` §7 |

**As 4 leves ficam iguais nos dois modos:** a morte do ancião do vilarejo, as vidas de seis Mestres, a morte dos pais da Jaci e a doença da Mariana.

Cena nova de tema pesado já nasce com as duas versões. As que moram na área cifrada seguem a mesma regra.

## 6. Quando uma mudança de modo passa a valer

A tela aprovada diz a regra: "A mudança vale a partir da próxima cena. Seu jogo continua de onde está, com os mesmos itens e conquistas." (§14.9). O quadro abaixo a detalha, e é proposta:

| O que muda | Quando vale |
|---|---|
| Cena com fala ou animação | na próxima cena; a que está passando termina como começou |
| Gota de sangue | na próxima luta, ao passar para o modo aberto; na hora, ao voltar para o protegido |
| Livros, papéis e Diário | quando forem abertos de novo |
| Itens, Knowledge, conquistas, finais e enigmas | nunca mudam |

O modo é do perfil: os jogos salvos daquele perfil seguem o modo de agora, e não o do dia em que foram salvos.

## 7. Perfis, senha e esquecimento

- **Perfis:** "cada perfil com uma senha dos pais. Eles escolhem se usam a mesma senha ou não". Assim, irmãos de idades diferentes jogam no mesmo computador, cada um no seu modo.
- **Perfil novo:** qualquer pessoa cria um, e o jogo não sabe se a data digitada é verdadeira. Fica assim, sem trava extra: "Opcao 3. A lei diz que cabe a todos fazer a observacao, inclusive vigilancia dos pais, entao."
- **A senha:** de 5 a 8 números. Depois de "Salvar", um menu de confirmação diz o que acontece se ela e a resposta forem esquecidas (§14.4).
- **Sem senha criada:** quem tem menos de 16 anos passa pela tela de criar a senha antes de abrir o modo aberto (proposta).
- **Senha errada:** são 5 tentativas e, depois delas, 55 segundos de espera (números a testar). A resposta secreta conta nas mesmas 5.
- **Senha esquecida:** "Manter a pergunta secreta". O responsável escolhe uma de dez perguntas prontas (§14.3): "Valem as dez (Recomendado)". A comparação da resposta não liga para maiúscula, acento nem espaço a mais (proposta).
- **Senha e resposta esquecidas:** o perfil fica no modo protegido, mesmo que estivesse no aberto; o limite de tempo não muda mais dentro do jogo; e a trava não recomeça ali. "Não recomeça; o site ensina a apagar o arquivo".
- **Perfil trazido de outro computador:** abre no modo protegido, até alguém o liberar. Liberar pede a senha dos pais, ou nada para quem tem 16 anos ou mais (§14.10).
- **Arquivo da trava apagado:** não conta como mexido. É o caminho do responsável que esqueceu a senha. O jogo abre no modo protegido e deixa criar senha nova. O limite de tempo e o tempo já jogado não somem junto, porque ficam guardados (seção 8). Com o arquivo estragado ou adulterado, vale o mesmo. (Decisão técnica do CTO de 01/01/2027, a ratificar pelo líder.) O jogo lê o arquivo e depois confere o lacre: se o caminho não existe, ele está ausente; se a leitura falha por outro motivo ou o lacre recusa, ele não abre. Nos dois casos o jogo começa no modo protegido, e só grava o arquivo de novo quando alguém cria uma senha nova. (Decisão técnica do CTO de 02/01/2027, a ratificar.)

## 8. O limite de tempo por dia

O responsável escolhe quanto tempo se joga por dia, com a senha dele (decisão de 25/12/2026, 20:27). O limite é de cada perfil, e o tempo de um irmão não gasta o do outro: "Para cada perfil (Recomendado)".

1. **Avisos:** 60, 30, 15 e 5 minutos antes de acabar, no canto da tela. O de 5 minutos aparece no meio da tela, fora das lutas: "Aprovo, com o aviso de 5 minutos maior". No meio de uma luta, ele aparece pequeno no canto, e fica grande quando a luta acaba (decisão do líder de 30/12/2026, verbatim: "Pequeno no canto, e grande quando a luta acaba (Recomendado)").
2. **Quando o tempo acaba fora de uma dungeon:** o jogo salva no espaço automático, bloqueia a tela e mostra o letreiro do tempo diário acabado (§14.7), com dois botões: OK, que volta ao menu inicial, e seguir jogando, que pede a senha dos pais.
3. **Quando o tempo acaba dentro de uma dungeon:** a luta que está acontecendo termina. Se a dungeon já deixa salvar ali, porque a fonte da interferência foi destruída ou a Gaiola de Faraday está equipada e ligada, o jogo salva ali mesmo, sem levar o grupo à porta. Nas outras, o grupo vai para a porta da dungeon, e o jogo salva ali, porque a porta é lugar de save. A regra de que dungeon e luta não salvam continua inteira (`docs/design/mecanicas/save-por-local.md` §1.2, §1.3 e §1.4).
4. **Quando o tempo acaba no meio de uma cena, de uma conversa ou de uma missão com relógio:** a cena ou a conversa termina, e o relógio da missão congela. Nada se perde: a missão continua no dia seguinte com o mesmo tempo que faltava (`docs/design/mecanicas/missoes-cronometradas.md`). "Termina a cena ou a conversa; o relógio da missão congela (Recomendado)".
5. **Depois da senha certa:** mais 15 minutos, mais 1 hora, o dia todo, ou cancelar (decisão de 25/12/2026, 21:10).
6. **O bloqueio sai no dia seguinte**, pela data que a GlintFx informa.
7. **Onde isso fica guardado:** o limite e o tempo já jogado no dia ficam no jogo salvo, e não no arquivo da trava, e entram na conta que protege o jogo salvo contra mexida: "fica no save e entra no calculo do hash". Assim, só apagar o arquivo da trava não devolve tempo. A forma técnica do CTO de 01/01/2027, alinhada à resposta do líder de 21:50, põe o registro no arquivo de saves do perfil, e não no jogo salvo (abaixo e seção 13). Continua possível apagá-lo, criar uma senha nova e mudar o limite com ela, porque esse é o caminho do responsável que esqueceu a senha (seção 7).

**Como fica guardado** (decisão técnica do CTO de 01/01/2027, alinhada à resposta do líder de 01/01/2027, 21:50, "Uma conta por jogador (Recomendado)"; forma em `docs/tech/adr/ADR-029-save-do-perfil-em-secoes-seladas.md`): o registro do dia é do perfil, e não de cada jogo salvo. Carregar um jogo salvo antigo não pode devolver tempo, e trocar de jogo salvo dentro do mesmo perfil não mexe nele, porque o limite é do perfil. Ele guarda a data, o tempo já jogado, o limite e a liberação dada com a senha, e fica na parte comum do arquivo de saves do perfil, dentro do selo. O jogo o regrava a cada minuto e ao fechar, também dentro da dungeon e no meio da luta (`docs/design/mecanicas/save-por-local.md` §1.2, §1.3 e §1.4). Regravar não salva o progresso. Se o relógio do computador voltar para trás, continua valendo o último dia visto. Quem copia de volta só o arquivo de saves não recupera tempo quando a contagem do GlintFx existir (`PLAYTIME-LIMIT`): ela guarda a própria conta fora desse arquivo, e vale a do dia mais novo e, no mesmo dia, a maior. Quem copia de volta a pasta inteira do jogo ainda consegue recuperar tempo, e o jogo não promete o contrário.

## 9. O lembrete de pausa

A cada 55 minutos o jogo sugere uma pausa. Não bloqueia nada e não tira nada de quem continua. A seção 2 diz como ele começa em cada idade.

Quem faz o convite são os companheiros do grupo e o Gus, com dez falas aprovadas pelo líder em 30/12/2026, palavra por palavra. Elas estão em `docs/narrative/dialogos/lembrete-de-pausa.md`. Antes de haver companheiro, só saem as duas do Gus. As outras regras do sorteio estão no mesmo documento. As duas regras que eram leitura, a da fala do Dante quando ele sai do grupo e a do trecho triste depois da traição, viraram decisão do líder em 30/12/2026 ("Valem as duas (Recomendado)").

## 10. Demonstração, loja e site

- **Demonstração:** "Se houver demo, sai sem partes crueis ou inadequadas".
- **Classificação:** 16. Quem dá a nota somos nós, pelo guia oficial do Ministério da Justiça, na demonstração e na versão completa: "Nós mesmos nas duas".
- **O risco apontado pelo parecer:** para a versão completa, a Portaria 1.048/2025 (arts. 44 e 45) manda pedir a análise do Ministério; se ela valer, a nota nossa não conta, e a loja pode cobrar. Se o Ministério der outra nota, o número da trava, o da loja e o do site mudam juntos (proposta).
- **Site:** a frase "verifique a classificação indicativa" entra já, e a página para os pais, junto com a demonstração. Essa página ensina a apagar o arquivo de quem esqueceu a senha e a resposta.
- **Advogado humano antes de publicar:** "Não".
- **As tarefas da lei** estão em `TODO.md`, item D167.
- **A lei da Califórnia (vigor em 01/01/2027) e a da Louisiana (01/07/2027) sobre sinal de idade:** conferir antes de publicar na Steam, pela resposta do líder de 30/12/2026, "Anotar e conferir antes de publicar na Steam (Recomendado)" (`TODO.md`, item D175). Entram na mesma conferência, antes da Steam e de cada venda: a nota exigida para vender na Alemanha, a etiqueta de idade da França e a proposta europeia EU KIDS Act (17/09/2026), que pode mudar a linha da lei em inglês (§14.11).

## 11. O que depende da GlintFx

O jogo não contorna nada disto; o pedido vai pelo bus, e quem envia é o orquestrador.

- contar o tempo jogado e informar a data do dia (já pedido em 25/12/2026);
- conferir uma senha e uma resposta secreta sem que o jogo as guarde às claras;
- dizer ao jogo em que estado está o arquivo da trava: inteiro, estragado ou ausente; a leitura que separa 'ausente' já existe na 0.19.1.0; o lacre está planejado (`CRYPTO-SEALED-ENVELOPE`), e o jogo combina os dois;
- **digitar números**, para a data e a senha, no teclado e no controle;
- **digitar letras**, para a resposta secreta. No teclado do computador, isso pede a entrada de texto e o campo de texto da GlintFx, previstos para antes da versão 1.0 dela (itens `INPUT-TEXT` e `GFML-CONTROLS` do `TODO.md` dela). No controle, pede o teclado na tela, que ela marcou para depois da 1.0 (item `SCREEN-KEYBOARD`). Até lá, quem só tem o controle não consegue escrever a resposta.

## 12. O que o jogo guarda sobre a pessoa

- Nada sai do computador, fora o envio de conquistas à Steam, quando ligado.
- O jogo sugere apelido no nome do perfil, e não o nome completo (proposta).
- **A data de nascimento não fica guardada.** Feita a conta, o jogo escreve só a faixa de idade (menos de 16, 16 ou 17, ou adulto) e apaga a data: "opcao um com aviso de data nao gravada. Se fizer aniversário, mudar na aba dos pais do painel de configs". O jogo não percebe sozinho que a pessoa fez aniversário.

## 13. Em aberto, com o líder

- **Onde fica o registro do dia.** O texto de 30/12/2026 diz que o limite e o tempo do dia "ficam no save" (§8, item 7). A forma técnica do CTO de 01/01/2027 os põe no arquivo de saves do perfil, e não em cada jogo salvo (§8, "Como fica guardado"). Respondido pelo líder em 01/01/2027, 21:50: "Uma conta por jogador (Recomendado)", o que põe o registro no arquivo do perfil.

## 14. Os textos aprovados das telas

O líder aprovou estes textos em 30/12/2026, e eles estão aqui palavra por palavra. Dentro de cada quadro, cada linha é uma linha da tela, e o que está entre colchetes é botão, campo ou caixa de marcar. Falta a versão em inglês (GW-39).

### 14.1 Tela 1, o aviso de abertura

```text
Antes de começar
Este jogo é indicado a partir de 16 anos. Se você tem menos de 16 anos, chame seu responsável para ligar o modo protegido para menores de 16 anos.
Em que dia você nasceu? Dia [ ] Mês [ ] Ano [ ]
A data não é gravada. O jogo faz a conta da idade e apaga. Quando você fizer aniversário, mude a faixa em Configurações, Controle dos pais.
Proteção exigida pelo ECA Digital (Lei Felca)
[Continuar] [Prefiro não dizer]
```

- "Prefiro não dizer" segue no modo protegido.
- A frase fala em ligar o modo protegido, e a regra da seção 2 não muda por isso: o jogo já começa nele, para todos.

### 14.2 Tela 2, a escolha

```text
A história e os finais são os mesmos nos dois modos. Muda o jeito de contar.
MODO PROTEGIDO: mortes sem sangue, textos aliviados, versão leve dos contos antigos, sustos menores.
MODO ABERTO: você escolhe o que liberar.
[ ] Mortes e sangue [ ] Textos e contos [ ] Sustos
Nos dois modos, a história fala de luto, de quebra de confiança e de crianças postas para trabalhar. Não há palavrão nem cena de sexo.
[Continuar]
```

- Sem nenhuma caixa marcada, o perfil segue no modo protegido (30/12/2026).
- Aviso dos contos (01/01/2027, 16:57, verbatim: "Sim, em uma linha (Recomendado)"), texto aprovado: "Inclui contos antigos com desenhos fortes". Posição na tela e versão em inglês: em aberto (GW-39).

### 14.3 Tela 3, a senha e a pergunta secreta

```text
Crie a senha dos pais deste perfil
Use de 5 a 8 números e não conte para a criança. Se tiver mais de um filho, você escolhe se repete a senha.
Senha [ ] Repita [ ]
```

Depois, o responsável escolhe uma das dez perguntas prontas:

1. Qual foi o primeiro show a que você foi?
2. Qual era o sobrenome do seu professor de matemática na 8ª série?
3. Qual era o nome do seu primeiro bicho de pelúcia?
4. Como se chamava a primeira escola de que você se lembra?
5. Para onde foi o passeio de escola que mais marcou você?
6. Qual era o primeiro nome de quem ensinou você a dirigir?
7. Em que curso ou faculdade você tentou entrar e não entrou?
8. Qual foi a primeira empresa em que você trabalhou?
9. Qual era o apelido do seu melhor amigo de infância?
10. Em que rua morava o seu primeiro amor?

Embaixo delas:

```text
Se seu filho souber a resposta, escolha outra.
Resposta [ ]
Proteção exigida pelo ECA Digital (Lei Felca)
[Salvar] [Agora não]
```

- "Salvar" abre o menu de confirmação (§14.4).
- "Agora não" segue no modo protegido.

### 14.4 Menu de confirmação, depois de "Salvar"

```text
Confirme antes de salvar
Guarde bem a senha e a resposta. Se você esquecer as duas, o menor vai continuar no modo protegido, e o limite de tempo não poderá ser mudado dentro do jogo. Para começar de novo, será preciso seguir as instruções do site do jogo.
Pergunta escolhida: [pergunta]
[Voltar e conferir] [Entendi, salvar]
```

- No lugar de "[pergunta]" entra a pergunta que o responsável escolheu.
- O destaque começa em "Voltar e conferir".

### 14.5 A pergunta da Steam

Aparece uma vez, para criança, depois da senha dos pais (seção 2).

```text
Mostrar as conquistas na Steam?
As conquistas ficam sempre guardadas neste computador. Se você ligar, elas também aparecem no perfil da Steam, e outras pessoas podem ver o que a criança joga. Dá para mudar depois em Controle dos pais.
[Não mostrar] [Mostrar]
```

- O destaque começa em "Não mostrar", que é o lado que mais protege.

### 14.6 A senha pedida, errada ou esquecida

Quando o jogo pede a senha:

```text
Senha dos pais [ ]
Proteção exigida pelo ECA Digital (Lei Felca)
[Abrir] [Cancelar] [Esqueci a senha]
```

No erro:

```text
Senha errada. Você pode tentar mais 4 vezes.
```

Depois de 5 erros:

```text
Espere 55 segundos para tentar de novo.
```

Em "Esqueci a senha", aparece a pergunta escolhida e, embaixo dela:

```text
Resposta [ ]
[Abrir] [Cancelar] [Não lembro]
```

Em "Não lembro":

```text
O jogo continua no modo protegido. O site do jogo ensina o responsável a começar de novo.
```

- O número de tentativas desce a cada erro. Quando sobra uma, a palavra é "vez".

### 14.7 O tempo do dia

> **Suporte do framework (GlintFx, 30/12/2026, 21:00):** o limite diário de jogo usa a opção "não conta" para o tempo com o computador suspenso. Ainda não existe no framework; ver `docs/design/mecanicas/missoes-cronometradas.md`.

Nos avisos, com 60, 30, 15 e 5 minutos (a seção 8 diz onde cada um aparece):

```text
Faltam 60 minutos de jogo hoje.
```

No fim:

```text
O tempo de hoje acabou
Seu jogo está salvo. O tempo volta amanhã.
[OK] [Seguir jogando, com a senha dos pais]
```

Depois da senha certa:

```text
[Mais 15 minutos] [Mais 1 hora] [O dia todo] [Cancelar]
```

### 14.8 Controle dos pais, nas configurações

```text
Modo deste perfil: protegido [Mudar]
Faixa de idade: menos de 16 [Mudar]
Liberado: mortes e sangue [ ] textos e contos [ ] sustos [ ]
Tempo de jogo por dia: sem limite [Mudar]
Jogado hoje: 40 minutos
Lembrete de pausa a cada 55 minutos: ligado [Mudar]
Enviar conquistas para a Steam: não [Mudar]
Senha e pergunta secreta [Trocar]
Voltar para o modo protegido não pede senha.
Proteção exigida pelo ECA Digital (Lei Felca)
```

- O que vem depois dos dois-pontos muda com o perfil. O quadro mostra o de uma criança.

### 14.9 Mudança de modo no meio do jogo

```text
Passar para o modo aberto?
A mudança vale a partir da próxima cena. Seu jogo continua de onde está, com os mesmos itens e conquistas.
[Passar] [Cancelar]
```

### 14.10 Perfil trazido de outro computador

```text
Este perfil usa o modo aberto, mas ainda não foi liberado neste computador. Por enquanto ele abre no modo protegido.
[Começar] [Liberar]
```

- "Liberar" pede a senha dos pais, ou nada para quem tem 16 anos ou mais.

### 14.11 A linha da lei, nas duas línguas

Decisão do líder de 30/12/2026, às 20:51: "Protection for minors required by Brazilian law (Digital ECA)" (Recomendado). É a linha de todo menu de verificação, em português e em inglês:

```text
Proteção exigida pelo ECA Digital (Lei Felca)
Protection for minors required by Brazilian law (Digital ECA)
```

- Nenhuma lei americana de hoje obriga um jogo como este a ter trava. Nenhuma lei da União Europeia de hoje obriga um jogo sem internet, sem conta e sem coleta a ter trava. Por isso a linha não cita nenhuma delas: citá-las seria falso.
- A proposta europeia EU KIDS Act (17/09/2026) pode mudar isso em 2027 ou 2028. Se ela virar lei, a linha precisa ser conferida de novo com o líder.

---

**Última revisão:** 01/01/2027, 20:11: o arquivo da trava apagado, estragado ou adulterado (§7 e §11), a forma técnica do CTO para o registro do dia (§8, com a pergunta ao líder em §13), pela decisão técnica do CTO de 01/01/2027, a ratificar pelo líder. **Revisão anterior:** 01/01/2027, por volta das 16:57: a tela de escolha avisa, em uma linha, que os contos antigos com desenhos fortes existem (§13 e §14.2), pela decisão do líder de 01/01/2027. **Revisão anterior:** 30/12/2026, por volta das 20:51: a frase da lei em inglês, decidida pelo líder, ganha a subseção 14.11 (nas duas línguas); a linha sai da §13; a §10 soma à conferência da Steam a nota da Alemanha, a etiqueta da França e o EU KIDS Act (`TODO.md`, item D175). Revisão anterior: 30/12/2026, por volta das 20:48: a frase da lei em todas as telas de verificação, inclusive a que pede a senha (§3 e §14.6, com o item da §13 retirado); as duas regras do sorteio do lembrete de pausa decididas (§9); e, por volta das 20:45, o aviso de 5 minutos no meio da luta (§8, item 1), o tempo do dia numa dungeon que já deixa salvar (§8, item 3), o botão "[Continuar]" da tela 2 e a nota sobre a caixa não marcada (§14.2), com a §13 sem os itens já respondidos, pela sexta leva de 30/12/2026 de `docs/decisoes-do-lider.md`. Revisão anterior: 30/12/2026: a tarefa da lei da Califórnia (§10) e as leis da União Europeia no estudo da linha da lei em inglês (§13, item 2), pela sexta leva de 30/12/2026 de `docs/decisoes-do-lider.md` (`TODO.md`, item D175). Revisão anterior: 30/12/2026: o botão dos choques da noite do circuito (§4 e §5), o tempo do dia que acaba no meio de uma cena, de uma conversa ou de uma missão com relógio (§8), o limite e o tempo jogado guardados no jogo salvo (§7 e §8) e as dez falas aprovadas do lembrete de pausa (§9), pela quinta leva de 30/12/2026 de `docs/decisoes-do-lider.md`. Revisão anterior: 30/12/2026: os textos aprovados das telas (§14) e as regras que eles fixam: "Controle dos pais" como nome da página (§3), a mudança de modo a partir da próxima cena (§6), as dez perguntas prontas, o menu de confirmação e o perfil de outro computador (§7), o aviso de 5 minutos no meio da tela (§8), o lembrete de pausa dito pelos companheiros (§9) e a digitação de letras (§11), pela quinta leva de 30/12/2026 de `docs/decisoes-do-lider.md`. Revisão anterior: 30/12/2026: a data de nascimento não fica guardada (§3 e §12), o limite de tempo é de cada perfil (§8), perfil novo sem trava extra (§7), modo aberto sem senha a partir dos 16 anos (§2), a nota de idade dada por nós (§10) e os nomes dos dois modos na tela, pelas respostas seguintes do líder na quinta leva de 30/12/2026 de `docs/decisoes-do-lider.md`. Revisão anterior: 30/12/2026: documento criado com a trava em 16 anos, os três botões, a senha por perfil, as 19 cenas com versão suave, o limite de tempo por dia e o lembrete de pausa, pela quinta leva de 30/12/2026 de `docs/decisoes-do-lider.md` (`TODO.md`, itens D165, D166 e D167).
