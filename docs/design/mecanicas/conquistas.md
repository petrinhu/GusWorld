<!--
SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Conquistas (GusWorld): especificação `.gw.achv`

> **Origem:** item `D18` do `TODO.md` (as sete conquistas do corpus, §1 e §2) e as decisões do líder de 23/12/2026 sobre o catálogo inteiro (`docs/decisoes-do-lider.md`, entradas de 23/12/2026 das 12:59, 13:02, 13:07, 14:14, 14:42, 14:50, 15:05, 15:11, 18:24 e 18:51), aplicadas na §5 (regras do catálogo) e na §6 (catálogo aprovado), e as decisões do líder de 24/12/2026 sobre a oferta do Fácil, a dificuldade que baixa, a dificuldade mínima das conquistas de vencer luta, onde fica a conquista ganha e as 31 conquistas recomendadas que fecham as 144 (entradas "Respostas ao acordar: conquistas, catedrais, final e save", "Dificuldade: baixar, Hardcore e luta final", "Baixar quantas vezes quiser, e aviso do GlintFx sobre o mapa", "Medalhas de luta pedem nível mínimo" e "Dificuldade mínima das conquistas de luta e textos de aviso"), aplicadas na §0, na §5.4, na §5.8, na §5.9, na §5.11, na §5.12, nas linhas do catálogo da §6.5, da §6.6 e da §6.10 e nas §6.13 a §6.16, e a decisão do líder de 25/12/2026 sobre a dificuldade mínima da nº 101 e da nº 136 (entrada "Natal: Almagre e duas conquistas"), aplicada na §5.12 e nas linhas delas na §6.13 e na §6.16.
>
> **Ponteiros (GW-30):** `docs/narrative/comic-reliefs/homenagens-diegeticas.md` (catálogo EE-N) e `docs/narrative/comic-reliefs.md` (tabela "Distribuição expandida pelos atos") · `docs/tech/convencao-formatos-gw.md` (definição de `.gw.achv`, seção "Conquista tem duas naturezas, e elas não moram juntas") · `docs/narrative/comic-reliefs/idcodes_ee.md` e `codigos-classicos_ee.md` (os códigos que dão os selos do §6.1). Não há item do `TODO.md` para o catálogo inteiro.
>
> **Fora de escopo aqui, por lei:** a apresentação do banner de conquista (texto na tela, animação, som) é `present/`, bloqueada pelo GlintFx e ainda inexistente (GW-06, GW-27). Este documento especifica o **gatilho de domínio**, a condição verificável na camada de regra, e o **estado mínimo** a registrar. O nome e a dica finais, a tela do álbum, o formato do álbum da máquina e a ponte da Steam são etapas de outros agentes.

---

## 0. Regras estruturais válidas para toda conquista

1. **Duas naturezas que não moram juntas.** O que a conquista É (nome, dica, condição de destravar, escondida ou não) vive no catálogo `.gw.achv`, igual para todo jogo salvo. O que aconteceu com ela (ganhou ou não) é estado do jogador e fica guardado, por decisão do líder, no **álbum da máquina** e no **jogo salvo** e, quando o jogo é jogado pela Steam, também na **Steam** (§5.4 e §5.5). O jogo salvo guarda o conjunto de `id` dentro do envelope binário selado (GW-25; `convencao-formatos-gw.md`). O formato e a proteção do álbum ficam com o CTO (GW-18, GW-25).

2. **Registro por CONJUNTO de `id`, não por contador de destravamentos.** Um conjunto não distingue "ganhei uma vez" de "ganhei três vezes": o `id` está dentro ou fora dele. **Logo, nenhuma conquista se ganha mais de uma vez**, não por escolha de cada uma, mas porque a estrutura que as guarda não tem onde registrar uma segunda vez. O **contador que alimenta a condição** (bestiário documentado, quedas na mesma cena, sequência de erros) continua vivo e mudando depois do destravamento; só a conquista em si não retrava nem re-destrava.

3. **Reocorrência do gatilho depois de ganha = no-op idempotente.** Se a condição volta a ser satisfeita depois que o `id` já está no conjunto (o jogador documenta mais uma espécie, ou cai na mesma cena além do limiar da §2.12), nada acontece: inserir um `id` já presente num conjunto não muda o conjunto. É a mesma garantia que o `D17` exige para o baú (abrir duas vezes não gera duas cartas), aplicada ao mesmo formato de dado.

Essas três regras respondem, de uma vez, à pergunta "e se o gatilho ocorrer com a conquista já ganha?". Onde uma conquista tem um estado inválido **próprio**, ele está na seção dela.

**Nomenclatura (GW-22):** identificador em inglês, `snake_case`, prefixo `achv_`. Nome de exibição e dica são prosa/asset (direitos reservados, GW-08), nos dois idiomas (`C-09`) e por chave de tradução (GW-39); o `id` e a condição de destravar são regra (código, AGPL). Os nomes deste documento são **nomes de trabalho**: o texto final de nome e de dica fica com o redator e passa pela aprovação do líder. Os nomes das sete do corpus vêm de `homenagens-diegeticas.md`, citados. Uma conquista já tem nome final, do líder: **"Don't deploy on Friday!"**, sem tradução, igual em português e em inglês (§6.4, nº 30).

---

## 1. Tabela-resumo das sete do corpus

| `id` | Origem | Nome | Nível | Escondida | Seção |
|---|---|---|---|---|---|
| `achv_byte_collector` | EE-9 | Coletor de Bytes | ouro | sim | §2.9 |
| `achv_persistent_geometry` | EE-12 | Persistência Geométrica | prata | sim | §2.12 |
| `achv_emergency_meeting` | EE-20 | Reunião de Emergência | bronze | sim | §2.20 |
| `achv_recovery_mushroom` | EE-4 | O Cogumelo (nome de trabalho: Outra Vida no Bolso) | bronze | sim | §2.4 |
| `achv_hospital_plaque` | EE-10 | A Placa do Hospital (nome de trabalho: Letra Miúda) | bronze | sim | §2.10 |
| `achv_blue_shell` | EE-16 | Casca Azul | bronze | sim | §2.16 |
| `achv_encourager` | EE-18 | O Encorajador (nome de trabalho: Aceitou Ajuda) | bronze | sim | §2.18 |

As sete entram no catálogo com o nível, o gatilho e a marca de escondida desta tabela, por decisão do líder de 23/12/2026 (§6.1 e §6.2).

---

## 2. Especificação por conquista

### 2.4 `achv_recovery_mushroom` (EE-4, "O Cogumelo-Recuperador")

**O item** (`homenagens-diegeticas.md`, EE-4): cai de um inimigo-mestre nomeado do bioma misto (final do Ato 2), que não renasce depois de abatido, com taxa de queda escalada por dificuldade (89% no Fácil a 0% no Hardcore). Usar dá +1 vida extra ao Gus: revive automático se o HP chegar a 0 na próxima batalha. A especificação do item mora no catálogo de itens, não aqui.

**Gatilho de domínio:** a primeira vez que o cogumelo levanta o Gus numa luta, isto é, quando o revive automático do item acontece.

**Estado mínimo:** nada além do conjunto de `id`: o gatilho lê o evento de revive que o item já gera.

**Hardcore:** o cogumelo não cai, então ali a conquista não acontece; a ganha em outro jogo salvo fica no álbum da máquina (§5.4).

---

### 2.9 `achv_byte_collector` (EE-9, "Pegue Todos os Bytes")

**Nome (asset, citado do corpus):** "Coletor de Bytes".
**Dica (asset, citada do corpus):** *"Você documentou 144 inimigos. Os Anciões da Pilha Sobrecarregada te reverenciam."*
**Nível:** ouro. **Escondida:** sim.

**Gatilho de domínio:** um contador cumulativo de documentação do Bestiário atinge **144**. Cada vez que uma entrada do Bestiário do Diário alcança um estágio de documentação, o sistema de bestiário emite um evento de domínio (`BestiaryEntryDocumented(foe_id, stage)`); um avaliador de conquistas ouve esse evento e incrementa o contador.

**Estado mínimo a contar:** um único inteiro cumulativo (não um conjunto de quais inimigos, não posicional: só a contagem). Diferente do `.gw.box` do `D17`, aqui não há duplicação a prevenir por item, só a soma de eventos.

**Destravável mais de uma vez:** não (regra 2 do §0).

**Estado inválido próprio:** se o jogo salvo for carregado com o contador **maior ou igual** a 144 e o `id` **ainda fora** do conjunto (por exemplo, jogo salvo de uma versão anterior a esta conquista), a avaliação relê o contador armazenado e destrava no primeiro carregamento seguinte, sem recontar os eventos.

**O limiar e o catálogo** (decisões do líder de 30/08/2026 e de 06/09/2026; razão completa em `docs/narrative/diary/entries-fichas-bestiary.md` §5): o limiar é **144**, o termo de Fibonacci seguinte a 89, e o catálogo do Bestiário cresce até **144 espécies distintas**, do inimigo mais simples ao chefe final. Cada espécie tem cinco estágios de documentação: avistamento, primeiro combate, análise completa, fraqueza descoberta e item de drop identificado. O catálogo medido em `entries-fichas-bestiary.md` §5 (20 espécies) rende no máximo 84 eventos; esse é o teto do catálogo escrito, não do jogo terminado. Se o contador soma um evento por estágio ou um por espécie é a pergunta 3 da §3, com as duas opções concretas em `entries-fichas-bestiary.md` §5.

---

### 2.10 `achv_hospital_plaque` (EE-10, "A Placa do Hospital")

**A placa** (`homenagens-diegeticas.md`, EE-10): texto de ambiente na entrada do hospital, com uma letra miúda de piada sobre doação acelerar a cura.

**Gatilho de domínio:** ler a placa até a última linha, a da letra pequena.

**Estado mínimo:** uma marca de "já leu até o fim".

**Por que combina:** o jogo ensina a ler os termos antes de aceitar, como os termos da cura a crédito, mostrados antes de aceitar (`economia.md` §3.3.2).

---

### 2.12 `achv_persistent_geometry` (EE-12, "Persistência Geométrica")

**Nome (asset, citado do corpus):** "Persistência Geométrica".
**Dica (asset, citada do corpus):** *"Você morreu na mesma cena mais vezes do que a sua dificuldade tem paciência para contar. Nós respeitamos isso."*
**Nível:** prata. **Escondida:** sim.

**Gatilho de domínio:** o contador de derrotas do Gus dentro de uma mesma identidade de cena atinge o limiar da dificuldade do jogo salvo. Em vocabulário de evento de `combat.md` §16: `CombatEnded(outcome=Defeat, payload)` seguido de `ActorDefeated(gus)`; o avaliador de conquistas incrementa, por identidade de cena, um contador de derrotas.

| Dificuldade | Limiar de derrotas na mesma cena |
|---|---|
| Fácil | 34 |
| Médio | 55 |
| Difícil | 89 |
| Hardcore | 144 |

Segue **sem efeito mecânico**, só o banner de piada, sem economia a desequilibrar.

**Estado mínimo a contar:** um mapa `id_cena → contagem de derrotas`, não um único inteiro global: a condição é "N vezes **na mesma** cena", então derrotas em cenas diferentes não se somam.

**Destravável mais de uma vez:** não (regra 2 do §0). Quando QUALQUER cena atinge o limiar, a conquista destrava; outra cena atingir o limiar depois é no-op (regra 3 do §0).

**Estado inválido próprio:** se o mesmo evento de derrota for processado duas vezes por um replay ou rollback do jogo salvo (GW-25, verificação por re-execução), o incremento se amarra à identidade do evento de domínio, não à leitura do jogo salvo, senão o contador infla sem derrota real. É a mesma exigência de determinismo que o `D13` põe para todo o estado (mesma semente mais mesma lista de comandos reproduz o estado final byte a byte).

**Dependências e furos abertos:** o que é "mesma cena" (§3, pergunta 1) e o alcance no Hardcore e no Fácil (§3, pergunta 2).

---

### 2.16 `achv_blue_shell` (EE-16, "Casca Azul")

**A cena** (`homenagens-diegeticas.md`, EE-16): diálogo casual entre Cauã e Linda durante descanso, sobre uma corrida perdida no minijogo do EE-15 por causa de uma casca azul.

**Gatilho de domínio:** na corrida do Mirage (o minijogo do EE-15), estar em primeiro lugar perto da chegada, levar a casca azul e terminar fora do primeiro lugar.

**Estado mínimo:** a posição do Gus no instante do golpe e a posição final da corrida.

**Dependência:** a corrida ainda não tem especificação própria de estados; o que conta como "perto da chegada" se define junto com ela.

---

### 2.18 `achv_encourager` (EE-18, "O Encorajador")

**O sistema** (`homenagens-diegeticas.md`, EE-18): sistema oculto. Um personagem aparece no ponto de save da cena, antes do primeiro combate dela, com uma fala de encorajamento, oferece o **Token-de-Coragem** e grava uma entrada de Diário. Há também uma mensagem opcional de carregamento.

**Gatilho da conquista:** aceitar pela primeira vez a ajuda desse personagem.

**Hardcore:** ali a ajuda não é dada (sem Token), então a conquista não acontece; a ganha em outro jogo salvo fica no álbum da máquina (§5.4).

**Gatilho do sistema:** a **dificuldade escolhida no jogo salvo** (GW-25, lida do envelope selado). O corte `C-06` (GW-29) proíbe gatilho por desempenho do jogador, então a concessão nunca depende de quantas vezes o Gus foi derrotado na cena. **Instante da concessão (decisão C-level de produto, 22/12/2026):** a chegada do Gus ao ponto de save de uma identidade de cena ainda não servida, onde o personagem aparece; o `Regen` entra no primeiro `TurnStarted` do Gus (`combat.md` §16) do próximo combate dessa cena.

**Magnitude e escopo** (`G12` do `TODO.md`, Opção A do Eixo 3 de `docs/_secret/proposta-balanceamento-easter-eggs.md`, decisão do líder por `AskUserQuestion`): o Token é concedido **uma vez por identidade de cena**, não uma vez por campanha, com cura por dificuldade (Fácil 3%, Médio 5%, Difícil 8% do HP-máximo, `Regen` no primeiro turno seguinte); Hardcore sem Token.

**Estado mínimo:** para a conquista, só o conjunto de `id`. Para o sistema, a dificuldade do jogo salvo e o conjunto de identidades de cena que já receberam o Token (reentrar numa cena já servida não entrega um segundo).

**Dependência de catálogo:** o Token-de-Coragem ainda não existe em nenhum `.gw.item` ou `.gw.card`; a entrega depende de o item ser especificado antes.

**Dependência de infraestrutura:** a mesma identidade de cena da §2.12 (§3, pergunta 1).

---

### 2.20 `achv_emergency_meeting` (EE-20, "Reunião de Emergência")

**Nome (asset, citado do corpus):** "Reunião de Emergência".
**Dica (asset, citada do corpus):** *"Você chamou todo mundo pra sala e não resolveu nada. De novo. Aqui, confiança é opcional."*
**Nível:** bronze. **Escondida:** sim.

**Gatilho de domínio:** dentro do minijogo do EE-19 ("O Time de Tarefas"), o Gus aperta o botão vermelho e **erra** a adivinhação de qual grade a figura sumida usou **três vezes seguidas**, sem nenhum acerto no meio.

**Estado mínimo a contar:** um único contador de **sequência** de tentativas erradas consecutivas no minijogo. Duas transições: incrementa a cada erro; **volta a zero a cada acerto**. "Seguidas" é estrito: um acerto no meio invalida a sequência anterior inteira.

**Destravável mais de uma vez:** não (regra 2 do §0).

**Estado inválido próprio:** se a verificação for feita em lote e não por evento, o resultado tem de ser o mesmo de verificar erro a erro: destravar no instante do terceiro erro seguido.

**Dependência de infraestrutura:** o minijogo do EE-19 ainda não tem especificação própria de estados (o que conta como apertar o botão, como se resolve acerto e erro, se há limite de tentativas). Esta seção descreve só a fatia que toca a conquista.

**Grades por rodada** (decisão do líder de 30/08/2026, `G12` do `TODO.md`, Eixo 4 de `docs/_secret/proposta-balanceamento-easter-eggs.md`; valor do Hardcore pelo `D49`), para quem especificar o EE-19:

| Dificuldade | Grades/opções por rodada |
|---|---|
| Fácil | 3 |
| Médio | 5 |
| Difícil | 8 |
| Hardcore | 13 |

O limiar de três erros seguidos **não muda**. Mais grades tornam a conquista **mais acessível**, não mais rara: o piso protege a chance de ganhá-la jogando, sem repetição deliberada.

---

## 3. Perguntas ao líder (abertas)

Nenhuma foi decidida por agente (GW-14). As perguntas 4 a 9 nasceram da aplicação das decisões de 23/12/2026, e as 5, 7, 8 e 9 registram contradições entre textos (GW-13).

1. **"Mesma cena" é lugar fixo ou tentativa?** (§2.12, §2.18) O `combat.md` emite `CombatStarted(encounter)`, mas nenhum documento diz se esse identificador é **da tentativa** (um novo a cada vez, o que torna a contagem impossível) ou **do lugar** que gera a luta (o mesmo toda vez que o jogador entra ali, o que as duas conquistas precisam). Sem um identificador de cena que sobreviva às novas tentativas, nem o limiar da §2.12 nem a concessão única por cena da §2.18 se implementam como descritos.
2. **Persistência Geométrica: dois furos de alcance** (§2.12). No Hardcore o limiar de 144 nunca chega, porque ali o Gus cai no máximo duas vezes por jogo salvo: a última chance e a morte de vez (`modos-morte.md` §2.3a). No Fácil, perder devolve ao último jogo salvo, e a contagem voltaria junto; falta dizer como ela sobrevive. Falta também dizer qual limiar vale depois de a dificuldade baixar (§5.8).
3. **Coletor de Bytes: contar estágio ou espécie** (§2.9). As duas opções estão em `entries-fichas-bestiary.md` §5.
4. **Álbum da máquina e perfis de jogador.** O líder decidiu cinco perfis de jogador, cada um com os próprios jogos salvos, e o álbum da máquina (§5.4). Falta dizer se o álbum é um só para a máquina, somando os perfis, ou um por perfil.
5. **A regra contra premiar gasto, dívida ou derrota** (§5.7) e oito conquistas aprovadas: nº 2 (Persistência Geométrica), nº 3 (Reunião de Emergência) e nº 9 (Casca Azul) se ganham perdendo ou errando; nº 7 (O Cogumelo), nº 50 (Cabeça Fria) e nº 85 (Ninguém Fica para Trás) só acontecem depois que alguém cai (o Gus no 7 e no 50, um companheiro no 85, cuja volta custa 21 cr no hospital, `economia.md` §3.1); nº 21 (Ele Avisou) e nº 80 (À Vista) pedem gastar crédito. Falta confirmar se são exceções aceitas (piada sem efeito, no primeiro grupo; queda que o jogador não escolhe, no segundo; prudência, no terceiro) ou se o gatilho muda.
6. **A platina.** A §5.1 aplica a leitura de que "Tudo Compilado" pede todas as outras, menos as de diamante (nº 57, aprovado) e menos as presas a data (decisão de 18:24). Falta confirmar que é isso que "a de quem ganhou todas as outras" quer dizer. Três fatos dessa leitura, para a decisão:
   - A nº 50 (Cabeça Fria) é ouro e entra na conta. Então a platina pede entrar no Hardcore, cair lá uma vez e resolver o quebra-cabeça de última chance. A folha com que o líder decidiu já avisava do risco de acenar com prêmio dentro do Hardcore, e as lutas e os enigmas são calibrados para quem tem 14 anos (a classificação é outra coisa, 16: `trava-dos-pais.md` §1).
   - Com um cogumelo só por jogo salvo (§2.4), a nº 7 (o cogumelo levanta o Gus) e a nº 27 (terminar com o cogumelo embrulhado) não acontecem no mesmo jogo salvo, e o cogumelo não cai no Hardcore. A platina pede, além do Hardcore, dois jogos salvos fora dele, juntados pelo álbum da máquina (§5.4).
   - Nos dois, o cogumelo depende de um sorteio de queda que não se repete naquele jogo salvo (no máximo 89%, no Fácil, §2.4). A platina passa a depender de sorte que o jogador não tenta de novo.
7. **Os metais também nomeiam os finais.** Os finais por Knowledge usam Bronze, Prata e Ouro (`docs/narrative/diary/knowledge-gates.md` §4). A decisão de 23/12/2026 renomeou só os selos do Bestiário; "ouro" segue com dois sentidos no jogo.
8. **Conquista que vai à loja e o corte `C-08`.** O corte deixa de fora "internal achievements". A conquista agora vai também à Steam, que mostra o percentual público de quem ganhou cada uma (aceito pelo líder, §5.5). O texto do corte é lei, e mudar a redação passa pela LEI DAS LEIS.
9. **Contagens do Diário e totais escondidos.** O líder decidiu contagens em todas as abas do Diário (23/12/2026, 15:28). Se alguma contagem mostrar quantos lugares secretos, áreas secretas ou dungeons existem, ela entrega o total que a §5.6 esconde.

---

## 4. Cross-refs

- `docs/narrative/comic-reliefs/homenagens-diegeticas.md`: fonte das sete cenas e itens do corpus · `docs/narrative/comic-reliefs.md`: tabela de distribuição.
- `docs/tech/convencao-formatos-gw.md`: definição do `.gw.achv`, as duas naturezas da conquista, o que o jogo salvo guarda.
- `docs/narrative/diary/entries-fichas-bestiary.md` §5: Bestiário, estágios e limiar de 144 (§2.9).
- `docs/design/mecanicas/combat.md` §16 (vocabulário de evento: `CombatBus`, `CombatStarted(encounter)`, `ActorDefeated`, `CombatEnded`), §19 (selos de domínio Visto, Conhecido e Dominado; oferta do Fácil) e §10 (pilha de três posições e combos).
- `docs/design/mecanicas/modos-morte.md`: dificuldades, Hardcore, última chance e destruição do jogo salvo.
- `docs/design/mecanicas/economia.md` §3: hospital, dívida e safe mode · `docs/design/mecanicas/proposta-economia-comedimento.md`: reputação e zonas prudentes.
- `docs/narrative/comic-reliefs/idcodes_ee.md` e `codigos-classicos_ee.md`: códigos, Dança e página "Códigos que não funcionam".
- `docs/design/mecanicas/faro-de-inacia.md` §8 e `sidequest-procure-por-pauli.md`: nº 4, 31 e 70 da §6.
- `docs/design/mecanicas/missoes-cronometradas.md`: missões com relógio e modo sem pressa (nº 47).
- `docs/design/mundo-topologia.md`: totais escondidos do mundo, frases-segredo e atalhos (§5.6).
- `docs/design/mecanicas/mini-mapa.md`, `deck-mao-sistema.md`, `cartas-hardware-pirataria-energia.md`, `arvores-de-habilidade.md`, `save-por-local.md`, `radio-padre-landell.md`: sistemas que as conquistas da §6 leem.
- `GODS_LAWS.md` GW-04, GW-13, GW-14, GW-17, GW-18, GW-22, GW-25, GW-29, GW-33, GW-38 e GW-39.

---

## 5. Regras do catálogo (decisões do líder de 23/12/2026 e de 24/12/2026)

### 5.1 Níveis

- Cinco níveis, com os nomes dos metais: **bronze, prata, ouro, platina e diamante** (12:59).
- **A platina é uma só:** "Tudo Compilado" (nº 57), de quem ganhou todas as outras, menos as de diamante e as presas a data (§5.9; 12:59, 14:14 e 18:24; leitura a confirmar na §3, pergunta 6).
- **O diamante** fica acima da platina, para os feitos extremos (12:59).
- Os níveis aprovados seguem a escala da folha com que o líder decidiu: o bronze acontece jogando normalmente (boas-vindas, marco ou piada leve); a prata pede um desvio ou uma escolha (curiosidade, segredo simples, bom hábito repetido); o ouro pede dominar um sistema, fechar um conjunto ou vencer um desafio longo; o diamante é quase impossível.
- Os selos de domínio do Bestiário se chamam **Visto, Conhecido e Dominado** (12:59), para que "ouro" não queira dizer duas coisas na tela de resultado da luta (`combat.md` §19, `economia.md` §3.4).

### 5.2 Total

O catálogo fecha em **144** conquistas (12:59). As da §6 são as aprovadas; uma conquista nova só entra no catálogo depois da decisão do líder.

### 5.3 Sem prêmio

A conquista dá **só o selo**: nenhum crédito, item ou força (12:59). Assim nenhuma mexe na economia nem vira motivo para repetir luta. Quando o feito já tem um prêmio próprio, o prêmio vem do feito, não da conquista: completar a RunaDex entrega a carta única pela regra da RunaDex (`cartas-hardware-pirataria-energia.md`), e a conquista nº 74 só registra o feito.

### 5.4 Onde a conquista mora

- A conquista ganha fica no **álbum da máquina** e no **jogo salvo** (12:59) e, quando o jogo é jogado pela Steam, também na **Steam** (24/12, entrada "Medalhas de luta pedem nível mínimo").
- O álbum guarda o que a máquina já ganhou. Por isso a conquista ganha continua no álbum mesmo quando o jogo salvo deixa de existir, como na morte de vez do Hardcore (`modos-morte.md` §2.3), ou quando a dificuldade dele baixa depois (§5.8), e uma conquista pode juntar jogos salvos diferentes, como a platina.
- Como a ponte da Steam vai só no pacote da loja (14:42), no lançamento por download direto (15:05) a conquista fica no álbum e no jogo salvo.
- O formato e a proteção do álbum ficam com o CTO (GW-18, GW-25). Se o álbum é um só ou um por perfil de jogador é a pergunta 4 da §3.

### 5.5 Steam

- A Steam entra no jogo (13:02). Quem fala com ela é uma **ponte separada**: um programa fora do jogo e fora do GlintFx, que vai só no pacote da loja (14:42). O jogo fala só com a ponte, por um canal local que será do GlintFx, sem data (14:50).
- Uma **chave nas opções** desliga o envio à loja (14:42). A posição em que ela começa depende da idade (decisões do líder de 30/12/2026; `trava-dos-pais.md` §2): para quem tem menos de 16 anos, o jogo pergunta na primeira vez, depois da senha dos pais; para quem tem 16 ou 17, começa desligada, até a própria pessoa mudar; para adulto, começa ligada.
- A trava dos pais não muda conquista nenhuma: os dois modos dão as mesmas, e o que só existe no modo aberto, como os contos antigos fortes da Biblioteca, não conta para nenhuma (proposta; `trava-dos-pais.md` §5).
- O líder aceitou que a Steam mostre o percentual público de quem ganhou cada conquista e que a conquista na Steam possa ser falsificada (15:11).
- Custo de arte: a Steam pede uma imagem por conquista. O formato se confere na documentação da loja quando a ponte for desenhada, e a imagem segue a regra das homenagens (§5.10).

### 5.6 Totais escondidos

A conquista de "achar todos" diz **"todos"** ou **"todas"**, sem número e sem contador (12:59). O desenho do mundo esconde de propósito quantas dungeons, lugares secretos e áreas secretas existem (`mundo-topologia.md`), e um contador do tipo "8 de 13" entregaria esse número.

### 5.7 Regras gerais aprovadas (13:02)

- Nenhuma conquista premia gastar crédito, contrair dívida ou perder de propósito (tensão com cinco conquistas aprovadas: §3, pergunta 5).
- Nenhuma fica impossível com o modo sem pressa ligado.
- Toda conquista de história fica escondida até acontecer, e o nome não conta o que vem depois.
- Toda conquista de enigma fica escondida, e nem o nome nem a dica apontam a resposta (GW-38): qualquer solução em que o jogo aponte a resposta contradiz esta decisão.
- Nenhuma se perde para sempre por uma única escolha de diálogo.

### 5.8 Conquista de dificuldade (18:24 e 24/12)

Vale a **dificuldade mais baixa usada no jogo salvo**. O jogador pode baixar a dificuldade quantas vezes quiser e nunca subi-la, e no save Hardcore ela não baixa (24/12, entradas "Dificuldade: baixar, Hardcore e luta final" e "Baixar quantas vezes quiser, e aviso do GlintFx sobre o mapa"; corte `C-06`). A cada vez que baixa, o jogo avisa que as conquistas das dificuldades mais altas se perdem naquele jogo salvo, que deixa de poder ganhá-las, e pede confirmação; a conquista já ganha continua no álbum (§5.4). A regra vale para as conquistas que pedem uma dificuldade: nº 48, 49, 51, 52 e 121 da §6. Ao sair do Difícil, o jogo salvo também deixa de destravar o Hardcore, que só abre depois de terminar o jogo no Difícil, e o aviso de baixar diz isso (`modos-morte.md` §2.2 e §2.3b; 24/12, entrada "Dificuldade mínima das conquistas de luta e textos de aviso"). A dificuldade mínima das conquistas de vencer luta está na §5.12.

### 5.9 Conquistas presas a data (18:24)

Ficam **fora da conta da platina**. No catálogo aprovado, são a nº 30 ("Don't deploy on Friday!") e a nº 100 ("Dia 256"). As regras do jogo não leem o relógio do computador, para a repetição de uma partida dar sempre o mesmo resultado (a exigência de determinismo do `D13`, §2.12). O jogo lê a data e a hora do computador fora das regras, no instante do save, e entrega a elas esse dado pronto, que elas só comparam com a condição da conquista.

### 5.10 Homenagens (18:51)

Nenhum nome de jogo ou de personagem de outro dono entra em nome ou descrição de conquista, nem na página da loja, em vídeo ou em imagem de divulgação. A imagem da conquista lembra a homenagem sem copiar. Os nomes dos jogos antigos aparecem só dentro do jogo, no Diário, como simples menção. A regra alcança os 13 selos dos códigos (nº 5), a nº 6, a nº 29, a nº 69 e as conquistas que nascem de homenagem, como as sete do corpus.

### 5.11 Oferta do Fácil (24/12)

Aceitar a oferta do Fácil conta como **luta pulada**, não como luta vencida (24/12, entradas "Respostas ao acordar: conquistas, catedrais, final e save" e "Dificuldade: baixar, Hardcore e luta final"). As conquistas que pedem vencer a luta, como as nº 37, 38, 41, 42, 43, 46 e 53, não acontecem por ela; as que leem só marca de história acontecem, porque a história segue. A oferta só existe no Fácil, depois de três derrotas na mesma luta, e fica fora das duas lutas finais (`modos-morte.md` §1).

### 5.12 Conquistas de vencer luta (24/12 e 25/12)

A conquista de vencer luta pede uma **dificuldade mínima** do jogo salvo, salvo a nº 12, que não pede nenhuma (24/12, entradas "Medalhas de luta pedem nível mínimo", "Dificuldade mínima das conquistas de luta e textos de aviso" e "Primeiro aviso, aviso no Fácil e conquistas sem lista"; 25/12, entrada "Natal: Almagre e duas conquistas"). Conta a dificuldade do jogo salvo no instante da vitória, que, como ela nunca sobe, é a mais baixa usada até ali (§5.8): o jogo salvo abaixo do mínimo não a ganha, tenha começado nessa dificuldade ou baixado até ela. As conquistas de história e as de coleta continuam valendo depois de baixar. A conquista ganha antes de baixar continua no álbum da máquina e, jogando pela Steam, na Steam (§5.4).

- **Médio**, para as de vencer luta grande: nº 37, 38, 41, 42, 43, 46, 53 e 137. Também para a nº 45 (vencer um inimigo de elite com vitória rápida) e a nº 58 (atravessar uma masmorra só de batalhas): nesta, a dificuldade vale para todas as lutas da masmorra.
- **Nenhuma**, para a nº 12 (vencer a primeira luta), que é marco da história e não pede dificuldade mínima.
- **Fácil**, para a de aprender a trocar as cartas da mão, a de variar o grupo e as duas de vencer uma luta qualquer: nº 44, 87, 101 e 136. Como o Fácil é a dificuldade mais baixa, as quatro acontecem em qualquer dificuldade, e a luta pulada pela oferta do Fácil não conta para elas (§5.11).

### 5.13 A conta dos 100% do jogo, o extra acima dela e o que vem depois do fim (30/12)

Completar 100% do jogo abre o "Core Dump", o panteão dos chefes (26/12, `docs/decisoes-do-lider.md`), e com ele a revanche contra os chefes. A conta dos 100% reúne o que existe no jogo para descobrir, com estas regras do líder:

- **O que fica de fora dos 100%:** as façanhas de habilidade e os dias marcados no calendário real ("Códigos, façanhas e datas (Recomendado)", decisão original). Os códigos clássicos saíram desta lista em 30/12 e entram no extra, como abaixo.
- **A escolha que fecha uma parte do jogo:** o que ela fechou sai da conta daquele jogo salvo ("Não, sai da conta (Recomendado)"). Dois jogos salvos com 100% podem ser diferentes.
- **O que passou porque a história andou,** como uma festa: há sempre outro jeito, mais tarde, de aprender o mesmo ("Há outro jeito depois (Recomendado)"). Cada caso pede esse segundo caminho, por escrever.
- **A luta pulada pela oferta do Fácil (§5.11):** o chefe fica no lugar dele à espera de uma revanche, e vencê-lo completa a ficha ("O chefe espera revanche (Recomendado)"). A razão, na história, de ele continuar ali se escreve caso a caso.

**Passar de 100% (30/12, 21:06).** O total passa a ser **113%**. Os 13 pontos acima dos 100% vêm de quatro partes, todas com o sim do líder ("Recomendado"):

- **Vencer todos os chefes na revanche** (5 pontos) contra os chefes do "Core Dump".
- **O conteúdo só do Novo Jogo+.** (3 pontos)
- **Os códigos clássicos.** (2 pontos)
- **Conteúdo escondido** (detalhe na área cifrada), que fica fora dos 100% e entra no extra (3 pontos).

Passar de 100% nunca é exigido para abrir a revanche contra os chefes. Os 13 pontos acima dos 100% se dividem em 5 (revanche), 3 (conteúdo escondido), 3 (Novo Jogo+) e 2 (códigos clássicos): decisão do líder, 30/12/2026, "5, 3, 3 e 2 (Recomendado)".

**Depois do fim (30/12, 21:00 e 21:03).** Depois do fim, o jogador anda pelo mundo inteiro naquele jogo salvo ("opcao um, mas nao recebe mais os badges"), mas as conquistas param de ser ganhas nele: "Trava naquele jogo salvo, com aviso antes da última luta (Recomendado)". O jogo avisa antes da última luta. Quem perdeu alguma conquista ganha em outro jogo salvo ou no Novo Jogo+. Os 100% continuam contando e abrem a revanche contra os chefes.

**Decisões do líder sobre o que vem depois do fim (30/12/2026):**

- As conquistas que só existem no fim ou depois dele (nº 19, terminar a campanha; nº 105, os créditos; as da revanche contra os chefes) são a exceção à trava: ganham-se também depois do fim ("Essas poucas são a exceção (Recomendado)").
- A nº 57, "Tudo Compilado", junta conquistas de todos os jogos salvos ("Sim, junta todos os jogos salvos (Recomendado)").
- A vitória na revanche conta para o extra daquele jogo salvo. Leitura da equipe: decorre de ela valer 5 pontos e só existir depois dos 100%.
- O aviso antes da última luta, aprovado palavra por palavra ("Vale (Recomendado)"), com dois botões. Aparece a cada tentativa de entrar na luta:

> Esta é a última luta. Depois dela, você ainda pode andar pelo mundo inteiro, mas este jogo salvo não ganha mais conquistas. As de terminar a história e as da revanche continuam valendo.
>
> [Lutar agora] [Voltar e terminar o que falta]

---

## 6. Catálogo aprovado

Decisões do líder de 23/12/2026: os lotes 1 a 4 entram como sugerido (13:07), e os lotes 5 a 12 entram com os itens marcados (14:14). Os itens sugeridos como platina descem para ouro, e a única platina é a nº 57. Decisão do líder de 24/12/2026 (entrada "Respostas ao acordar: conquistas, catedrais, final e save"): dos lotes 13 a 16 entram as 31 conquistas recomendadas (§6.13 a §6.16), em 28 linhas, porque a nº 117 tem três degraus e a nº 127 tem dois; com elas, as 144 ficam em 70 bronze, 34 prata, 34 ouro, 1 platina e 5 diamante. O "nº" é a numeração da folha com que o líder decidiu, mantida para as conversas com ele; as nº 96 a 137 vêm da segunda folha, a das candidatas que faltavam, e os números dela que não aparecem aqui ficaram de folga, fora do catálogo. Os nomes são de trabalho (§0). As colunas "Nível" e "Escondida" são as decididas; "Observação" traz dependência, risco ou ponteiro.

### 6.1 Já existiam no corpus

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 1 | Coletor de Bytes | ouro | sim | somar 144 etapas de documentação no Bestiário | §2.9; contar estágio ou espécie (§3, pergunta 3) |
| 2 | Persistência Geométrica | prata | sim | o Gus cair na mesma cena 34 vezes no Fácil, 55 no Médio, 89 no Difícil ou 144 no Hardcore; sem efeito de jogo | §2.12; §3, perguntas 1 e 2 |
| 3 | Reunião de Emergência | bronze | sim | no minijogo do botão vermelho, errar três vezes seguidas quem sumiu pela grade | §2.20; depende de o minijogo existir |
| 4 | O Faro da Inácia (sem nome final) | ouro | sim | apontar o vendedor fraudador do mercado usando só o padrão dos números declarados, sem outro sinal de fama já revelado | `faro-de-inacia.md` §8; nome e gatilho provisórios; a margem do que conta como suspeito pede medição |
| 5 | Primeiro código de cada jogo (13 selos) | bronze, cada | sim | digitar pela primeira vez um código clássico de cada jogo homenageado | um selo por jogo: Doom; Duke Nukem 3D; Quake; Heretic; Hexen; Blood; Sonic (os dois jogos num selo só); Prince of Persia; Mortal Kombat 1 (o menu e as finalizações num selo só); Mortal Kombat II; Metroid; Punch-Out; Tartarugas Ninja. A Dança tem selo próprio (nº 29). Nome e dica sem o nome do jogo (§5.10) |
| 6 | Todos os códigos | ouro | sim | achar todos os códigos (cerca de 80) | diz "todos", sem número (§5.6); usa o registro que alimenta a página "Códigos que não funcionam" do Diário |

### 6.2 Citadas no corpus

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 7 | O Cogumelo (Outra Vida no Bolso) | bronze | sim | a primeira vez que o cogumelo de chocolate levanta o Gus numa luta | §2.4; não acontece no Hardcore |
| 8 | A Placa do Hospital (Letra Miúda) | bronze | sim | ler a placa da entrada até a última linha, a da letra pequena | §2.10 |
| 9 | Casca Azul | bronze | sim | na corrida do Mirage, estar em primeiro perto da chegada, levar a casca azul e terminar fora do primeiro lugar | §2.16; depende de a corrida existir |
| 10 | O Encorajador (Aceitou Ajuda) | bronze | sim | aceitar pela primeira vez a ajuda do personagem que aparece no ponto de save | §2.18; não acontece no Hardcore; o Token ainda não está no catálogo de itens |

### 6.3 Marcos da história

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 11 | Olá, Mundo | bronze | não | a primeira dedução que funciona, ainda no quarto | marca no primeiro passo da abertura |
| 12 | Primeira Compilação | bronze | não | vencer a primeira luta | não pede dificuldade mínima (§5.12) |
| 13 | Dupla | bronze | sim | o primeiro companheiro entra no grupo | |
| 14 | Sintonia Fina | bronze | sim | juntar as cinco peças do rádio e ligá-lo | `radio-padre-landell.md` |
| 15 | Primeira Voz | bronze | sim | receber a primeira carta especial de um mestre | |
| 16 | Grupo Completo | prata | sim | recrutar todos os companheiros | diz "todos" (§5.6) |
| 17 | Fim do primeiro ato (nome a escrever) | bronze | sim | fechar o primeiro ato | |
| 18 | Fim do segundo ato (nome a escrever) | prata | sim | fechar o segundo ato | |
| 19 | Fim do jogo (nome a escrever, sem contar o final) | ouro | sim | terminar a campanha em qualquer dificuldade | |

### 6.4 Engraçadas

Todas escondidas: a graça está na surpresa. Nenhuma zomba do jogador por jogar mal.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 20 | Laço Infinito | bronze | sim | ouvir o Guia dar a volta completa na mesma explicação três vezes | contador de voltas do diálogo |
| 21 | Ele Avisou | bronze | sim | recusar o mapa do cartógrafo dos Dutos e depois voltar para comprar | duas marcas (recusou, voltou); §3, pergunta 5 |
| 22 | Erro por Um | bronze | sim | deixar um inimigo com exatamente 1 de vida | lê a vida do inimigo depois de cada golpe |
| 23 | Cache Vazio | bronze | sim | mexer três vezes num repositório que você mesmo já esvaziou | contador por repositório |
| 24 | Essa Não Sai | bronze | sim | tentar mandar uma carta especial para o descarte e ser recusado | lê a recusa que a regra do descarte já gera (`deck-mao-sistema.md`) |
| 25 | Devolvido pela Parede | bronze | sim | ficar sem carga no meio de uma parede com a carta de atravessar e ser devolvido | no Hardcore esse erro reinicia a dungeon inteira |
| 26 | Solda Quente | bronze | sim | a cena da solda na fábrica de chips, em que o Gus perde 1 de vida | marca na cena |
| 27 | Guardou para Depois | ouro | sim | terminar o jogo com o cogumelo de chocolate ainda embrulhado | lê a mochila no fim do jogo; no Hardcore o cogumelo não cai |
| 28 | Turista Adiantado | prata | sim | pisar na área mais distante do mundo antes de recrutar o segundo companheiro | o mundo deixa tentar qualquer área desde o começo; qual é a área mais distante se define no grafo de `mundo-topologia.md` |
| 29 | Passista Relutante | bronze | sim | fazer a sequência da Dança | selo próprio, fora dos 13 da nº 5 |
| 30 | Don't deploy on Friday! | bronze | sim | salvar o jogo numa sexta-feira entre as cinco e as seis da tarde, pelo relógio do computador | nome final, igual nos dois idiomas; presa a data, fora da conta da platina (§5.9) |
| 31 | Pauli Não Mora Aqui | bronze | sim | perguntar pelo Pauli a cinco moradores diferentes antes de resolver a busca | conteúdo novo: cinco respostas curtas, nos dois idiomas (`sidequest-procure-por-pauli.md`) |
| 32 | Depuração com Pato | bronze | sim | examinar o pato de borracha do quarto três vezes | conteúdo novo: o objeto no quarto e um texto curto de exame, nos dois idiomas |

### 6.5 Técnicas

Premiam o que o jogo quer ensinar: ler, planejar, combinar.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 34 | Pilha Cheia | bronze | não | encher as três posições da pilha de cartas num turno e resolver o combo | `combat.md` §10 |
| 35 | Primeiro Segredo | prata | sim | descobrir o primeiro combo secreto | lê a marca que abre a página do Diário |
| 36 | Receituário Secreto | ouro | sim | descobrir todos os combos secretos | diz "todos" (§5.6); o número de combos secretos está como "de 5 a 10" (`combat.md` §10) |
| 37 | Sem Arranhão | prata | não | vencer um inimigo de elite ou um mini-chefe sem ninguém do grupo perder vida | se alguém consegue, só a simulação diz; dificuldade mínima: Médio (§5.12) |
| 38 | Sem Avisos | ouro | não | vencer um chefe sem ninguém do grupo cair | a dificuldade real pede simulação; dificuldade mínima: Médio (§5.12) |
| 39 | Xeque | prata | não | usar o Gambito para anular um golpe que tiraria alguém da luta | compara o dano previsto com a vida do alvo no instante do Gambito |
| 40 | Roda Completa | prata | não | acertar a fraqueza das cinco famílias de carta, ao menos uma vez cada, no mesmo jogo salvo | cinco marcas |
| 41 | Especialista | prata | não | vencer um chefe com as cinco cartas comuns da mão da mesma família | se é viável contra todo chefe, só a simulação diz; dificuldade mínima: Médio (§5.12) |
| 42 | Generalista | prata | não | vencer um chefe com cinco cartas comuns de cinco famílias diferentes | lê a mão no começo da luta; dificuldade mínima: Médio (§5.12) |
| 43 | Só o Básico | ouro | não | vencer um mini-chefe sem carta especial equipada | a dificuldade real pede simulação; dificuldade mínima: Médio (§5.12) |
| 44 | Troca de Plano | bronze | não | trocar a mão no meio de uma luta e vencer | dificuldade mínima: Fácil (§5.12) |
| 45 | Compilação Limpa | prata | não | ganhar o rótulo de vitória rápida contra um inimigo de elite | o corte do que é rápido vem do balanceamento e conta turnos, não relógio (`battle-screen.md` §3.1); dificuldade mínima: Médio (§5.12) |
| 46 | Passiva no Bolso | prata | não | vencer um chefe com uma especial passiva no espaço de especial | pode influenciar a medição, no teste com jogadores, de quem equipa passiva por vontade própria; dificuldade mínima: Médio (§5.12) |
| 47 | Rota Pensada | prata | não | cumprir no prazo uma missão com relógio passando por um atalho que você mesmo abriu | continua possível com o modo sem pressa: fora da luta o relógio corre e o prazo de cada dificuldade não muda (`missoes-cronometradas.md`) |

### 6.6 Quase impossíveis

Nenhuma pede repetir luta.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 48 | Compilação Estrita | ouro | não | terminar o jogo no Difícil | conquista de dificuldade (§5.8) |
| 49 | Sem Rede | diamante | não | terminar o jogo no Hardcore | conquista de dificuldade (§5.8) |
| 50 | Cabeça Fria | ouro | sim | resolver o quebra-cabeça de última chance do Hardcore | enigma (§5.7); fica no álbum mesmo se o jogo salvo for destruído depois (§5.4) |
| 51 | Nenhum Pânico | diamante | sim | terminar o Hardcore sem nunca precisar da última chance | lê a marca de última chance usada, que o Hardcore já guarda (`modos-morte.md` §2.3a); conquista de dificuldade (§5.8) |
| 52 | Poupador até o Fim | ouro | não | terminar o jogo, no Médio ou acima, sem nunca contrair dívida no hospital | no Fácil, perder só devolve ao último jogo salvo, e a dívida nem aparece; lê o histórico que a reputação já usa, em que acordar de graça por falta de crédito conta igual a dívida (`economia.md` §3.3.1); conquista de dificuldade (§5.8); o furo de fechar o jogo no meio da luta, que volta ao último jogo salvo sem registrar a queda, foi aceito pelo líder, como na nº 121 (24/12, entrada "Respostas ao acordar: conquistas, catedrais, final e save") |
| 53 | Intocado | ouro | não | vencer um chefe sem o grupo sofrer dano nenhum | pode ser impossível contra algum chefe; a simulação precisa dizer; dificuldade mínima: Médio (§5.12) |
| 54 | Enciclopédia Viva | diamante | não | completar o Bestiário inteiro, todas as espécies até a última etapa que cada uma permite | o catálogo vai a 144 espécies (§2.9) |
| 55 | Todas as Portas | ouro | sim | achar todos os lugares secretos do mundo e todas as áreas secretas das dungeons | diz "todos" e "todas", sem número nem contador (§5.6) |
| 56 | Mente Quieta | ouro | sim | resolver todos os enigmas do jogo | enigma (§5.7); diz "todos" (§5.6) |
| 57 | Tudo Compilado | platina | não | ter todas as outras conquistas, menos as de diamante e as presas a data | a única platina (§5.1); §3, pergunta 6 |
| 58 | Jejum de Remédio | ouro | não | atravessar uma dungeon só de batalhas sem usar item de cura | contador de uso de cura por dungeon; a dificuldade real pede simulação; dificuldade mínima: Médio, para todas as lutas da dungeon (§5.12) |

### 6.7 Exploração e segredos

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 59 | Pé na Estrada | prata | não | pisar em todas as áreas do mundo | diz "todas" (§5.6) |
| 60 | Primeira Descida | bronze | sim | concluir a primeira dungeon | |
| 61 | Todas as Descidas | ouro | não | concluir todas as dungeons | diz "todas" (§5.6) |
| 62 | Achado | bronze | sim | entrar no primeiro lugar secreto | |
| 63 | Fuçador | prata | sim | achar 8 segredos, somando lugares secretos e áreas secretas | contador |
| 64 | Porta de Dois Lados | prata | sim | abrir, pelo lado certo, a porta que liga dois subterrâneos e que do outro lado é invisível | lê o estado da porta |
| 65 | Mapa Montado | prata | não | juntar as três peças do mini-mapa: o implante, os marcadores e o chip de memória | `mini-mapa.md` §0; a decisão do líder de 23/12/2026 de um mapa em duas camadas ainda não está em `mini-mapa.md`, e falta conferir se as três peças continuam |
| 66 | Primeiro Atalho | bronze | não | abrir o primeiro atalho do mundo | |
| 67 | Frase Certa, Pessoa Certa | prata | sim | ouvir a primeira frase-segredo, que só toca com o companheiro certo na fila | |
| 68 | Todas as Frases | ouro | sim | ouvir todas as frases-segredo, uma por área | se algum companheiro deixa de estar disponível, uma frase pode ficar perdida; conferir quando as frases forem escritas |
| 69 | Caçador de Homenagens | bronze, prata e ouro | sim | achar 5, depois 13, depois 21 das homenagens a outros jogos espalhadas pelo mundo | existem 22, uma de folga; nome e dica sem nome de jogo alheio (§5.10) |
| 70 | Busca Encerrada | prata | sim | concluir a busca pelo Pauli | `sidequest-procure-por-pauli.md` |

### 6.8 Coleção e conhecimento

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 71 | Primeira Ficha Completa | bronze | não | levar uma espécie do Bestiário até a última etapa | |
| 72 | Naturalista | prata e ouro | não | completar 21 espécies, depois 55 | se os tetos de vitória por tipo de inimigo deixam chegar lá, a simulação precisa dizer (`economia.md` §2.2) |
| 73 | Codex Completo | ouro | sim | reunir todas as cartas especiais dos mestres | diz "todas" (§5.6) |
| 74 | Álbum Fechado | ouro | não | completar a RunaDex | a carta única vem da RunaDex, não da conquista (§5.3); o nome de trabalho cruza com o álbum da máquina (§5.4), e o redator decide |
| 75 | Caderneta Cheia | prata | não | cozinhar todas as receitas da caderneta | |
| 76 | Bancada Abastecida | bronze | não | ter achado os 8 ingredientes de fabricação | 8 marcas |
| 77 | Árvore Completa | prata e ouro | não | fechar os 8 pontos da árvore de habilidade de um personagem; depois, de todos | a árvore passou a ter escolha de verdade, com bifurcações (decisão do líder de 23/12/2026), e o jogador pode trocar de lado pagando, na Recompilação e fora da luta (decisão do líder de 30/12/2026). "Fechar" é gastar os 8 pontos, sem precisar abrir os dois lados de uma divisão (decisão do líder de 30/12/2026); se os pontos bastam para todos, a simulação precisa dizer (`arvores-de-habilidade.md`) |
| 78 | Triângulo Fechado | prata | não | instalar ao menos uma melhoria em cada um dos três aparelhos do Gus: óculos, matriz e drive | três marcas |

### 6.9 Comedimento

Premiam a constância de quem poupa. Nenhuma olha o saldo de um instante, porque isso se burla juntando crédito na véspera.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 79 | Dinheiro se Faz | bronze | não | vender o primeiro objeto achado numa exploração | |
| 80 | À Vista | prata | não | depois de uma derrota do grupo, pagar a cura completa com crédito guardado, sem dívida | lê a escolha feita no hospital; §3, pergunta 5 |
| 81 | Zonas Limpas | bronze, prata e ouro | não | atravessar 3, depois 8, depois 21 zonas sem contrair dívida | usa o contador de zonas prudentes de `proposta-economia-comedimento.md` §6.1, documento ainda com status de proposta; acordar de graça por falta de crédito conta igual a dívida (`economia.md` §3.3.1); o número de zonas do jogo ainda não existe, e o 21 pode ficar alto |
| 82 | Gente de Palavra | ouro | não | chegar ao patamar prudente de reputação | quantos chegam, só a simulação diz |
| 83 | Bom Demais para Ser Verdade | prata | sim | sair da banca de um vendedor golpista sem comprar nada, já tendo ouvido dos moradores a fama dele | três marcas: ouviu, visitou, saiu sem comprar |
| 84 | Lixo no Lugar Certo | bronze | não | levar a primeira bateria gasta ao ferro-velho, o único descarte correto | |

### 6.10 Companheiros e gentileza

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 85 | Ninguém Fica para Trás | bronze | sim | levar ao hospital, pela primeira vez, um companheiro que caiu | |
| 86 | Assunto Pessoal | bronze e ouro | sim | concluir a missão pessoal de um companheiro; depois, de todos os que têm uma | alguma missão pessoal pode fechar para sempre conforme a história anda; conferir quando forem escritas (§5.7) |
| 87 | Todo Mundo Joga | prata | não | vencer chefes tendo levado ao grupo, somando as lutas, cinco companheiros diferentes | cinco, e não todos, porque a história pode tirar um companheiro do grupo; dificuldade mínima: Fácil (§5.12) |
| 88 | A Intenção Vale | bronze | sim | oferecer conserto ao barco do velho marujo, mesmo com a recusa dele | marca na conversa |
| 89 | Horta da Avó | bronze | sim | plantar no terreno do vilarejo e colher na manhã seguinte | |
| 90 | Boas Risadas | bronze | sim | assistir a 8 das cenas de humor do grupo | há 19 cenas escritas, no máximo uma por capítulo, e depois da traição o humor some até voltar por um companheiro (decisão do líder de 23/12/2026); conferir se 8 cabem num jogo só |

### 6.11 Enigmas

Valem a regra de enigma da §5.7 e a GW-38: escondidas, sem nome nem dica que aponte a resposta, sem contador de peças. Qualquer solução em que o jogo aponte a resposta contradiz esta decisão.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 91 | De Primeira | prata | sim | resolver um enigma na primeira tentativa | contador de tentativas por enigma |
| 92 | Olho Nu | ouro | sim | resolver um enigma sem usar o scan dos óculos naquela sala | contador de uso do scan por sala |
| 93 | Sala Resolvida | prata | sim | resolver todos os enigmas de uma mesma dungeon | |

### 6.12 Bons hábitos

Ajudam o jogador a parar, em vez de prender.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 94 | Hora de Parar | bronze | sim | salvar e fechar o jogo logo depois de fechar um capítulo; aparece na próxima vez que o jogo abrir, uma vez só | registra que o jogo foi fechado logo depois de um save de fim de capítulo |
| 95 | Cópias em Dia | bronze | não | salvar em 5 pontos de save diferentes | `save-por-local.md` |

### 6.13 Engraçadas (lote 13)

Todas escondidas, como as da §6.4. Nenhuma zomba de quem joga mal.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 98 | Ctrl+S, Ctrl+S, Ctrl+S | bronze | sim | salvar o jogo três vezes seguidas no mesmo lugar, sem dar um passo | contador de saves seguidos sem andar; "Ctrl+S" é atalho de teclado, não nome de jogo (§5.10); nome pensado para ficar igual nos dois idiomas |
| 99 | Olá, World | bronze | sim | trocar o idioma do jogo pela primeira vez | uma marca na troca de idioma; faz par com a nº 11; como o idioma é da máquina, a conquista pode nascer fora de um jogo salvo, e aí fica no álbum da máquina (§5.4); nome pensado para ficar igual nos dois idiomas |
| 100 | Dia 256 | bronze | sim | salvar o jogo no Dia do Programador, o dia de número 256 do ano (13 de setembro; 12 de setembro em ano bissexto), pelo relógio do computador | o jogo lê a data do computador fora das regras e entrega a elas esse dado pronto; presa a data, fora da conta da platina (§5.9) |
| 101 | Virou a Noite | bronze | sim | vencer uma luta que estava em andamento quando a noite começou e que só acabou depois da aurora | duas marcas por luta (viu a noite começar, viu a aurora chegar); a noite é a da luta, não a do relógio; acontece sem esforço em luta de chefe, que é longa; se o nome soar como convite a ficar acordado, o redator troca; dificuldade mínima: Fácil (§5.12) |
| 105 | Leu Todos os Nomes | bronze | sim | assistir aos créditos finais até a última linha, sem pular | a tela de créditos avisa quando chegou ao fim sem ser pulada; a conquista fica no álbum da máquina (§5.4) |
| 107 | Porta Não É Parede | bronze | sim | tentar atravessar uma porta trancada com a carta de atravessar parede e ser recusado | lê a recusa, que a regra da carta já prevê: parede rachada sim, porta trancada não (`cartas-hardware-pirataria-energia.md`) |

### 6.14 Técnicas de luta (lote 14)

Premiam ler o campo, combinar e planejar. Todas aparecem na lista, para o jogador saber que o sistema existe.

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 108 | Ponteiro Nulo | bronze | não | cancelar um efeito de um inimigo com o modificador de anular, depois de examiná-lo | lê um fato que a luta já registra |
| 109 | Travou, Executou | bronze | não | acertar uma carta finalizadora num alvo que já está com o estado que ela pede (por exemplo, atordoado) e ganhar o bônus de sinergia | lê o aviso de sinergia, que a luta já escreve |
| 110 | Leu o Chão | bronze | não | examinar o campo de luta e revelar pela primeira vez um terreno de efeito oculto | lê a revelação, que a regra dos terrenos já gera |
| 111 | Mexeu no Cenário | bronze | não | mudar o terreno ou limpar o clima da luta com uma carta sua (secar a lama, derreter o gelo, queimar as vinhas ou dissipar a neblina) | lê a troca de ambiente, que a tabela de transformações já define |
| 117 | Biblioteca Própria | bronze, prata e ouro | não | compilar 13, depois 55, depois 144 combos diferentes | conta só combo diferente, nunca repetição; lê a lista de combos já feitos; o 144 depende de a tabela de combos chegar perto da meta de cerca de 200 |
| 137 | Cinco Especialidades | ouro | não | vencer cinco chefes, cada um com a mão toda de cartas comuns de uma família só, passando pelas cinco famílias | par maior da nº 41; cinco marcas; lê a mão no começo de cada luta de chefe; como na nº 41, se é viável contra todo chefe, só a simulação diz; o nome ainda não foi conferido contra conquistas de outros jogos; dificuldade mínima: Médio (§5.12) |

### 6.15 Quase impossíveis e longas (lote 15)

Nenhuma pede repetir luta, e nenhuma é só do Hardcore. As de diamante ficam fora da conta da platina (§5.1).

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 118 | Nenhuma Luta Pulada | ouro | não | terminar o jogo sem usar nenhuma vez o "Resolver sem encarar" | uma marca de "já usou"; não contam as lutas que o jogo resolve sozinho (inimigo dominado e inimigo que já passou do teto de vitórias); aceitar a oferta do Fácil também conta como luta pulada e quebra a conquista (§5.11) |
| 119 | Uma Entrada Só | ouro | não | concluir uma dungeon de save só na porta numa única entrada: sem sair para salvar, sem salvar lá dentro e sem o grupo ser derrotado | uma marca por dungeon, ligada na entrada e desligada na saída ou na derrota; não vale na dungeon de abertura, que deixa salvar dentro |
| 120 | Todas de Uma Vez | diamante | não | fazer o mesmo da nº 119 em todas as dungeons que valem | lê as marcas da nº 119; diz "todas", sem número (§5.6); quem sai de uma dungeon no meio perde a chance naquele jogo salvo, e por isso é diamante |
| 121 | De Pé até o Fim | diamante | não | terminar o jogo, no Médio ou acima, sem ninguém do grupo cair nenhuma vez | não vale no Fácil, onde perder devolve ao último jogo salvo e a queda some junto; uma marca de "alguém já caiu"; conquista de dificuldade (§5.8); furo aceito pelo líder: fechar o jogo no meio da luta volta ao último jogo salvo sem registrar a queda, como na nº 52 (24/12, entrada "Respostas ao acordar: conquistas, catedrais, final e save") |
| 123 | Pilha de Estimação | ouro | não | terminar o jogo com a primeira bateria que você teve ainda funcionando, sem tê-la vendido nem trocado | guarda qual foi a primeira bateria e lê o estado dela no fim; depende da curva de desgaste da bateria, que ainda não tem número, e se dá, só a simulação diz (`cartas-hardware-pirataria-energia.md`) |
| 124 | No Prazo, Sempre | ouro | não | cumprir dentro do prazo todas as missões com relógio do jogo | lê o resultado de cada missão com relógio; quantas missões com relógio existem ainda não está decidido, e com poucas ela desceria para prata, e a divisão dos níveis teria de ser refeita; no Fácil, no Médio e com o modo sem pressa, estourar um prazo completa a missão sem o bônus, e a conquista se perde naquele jogo salvo; no Difícil e no Hardcore a missão se tenta de novo; continua possível em todos os modos (`missoes-cronometradas.md`) |
| 125 | Todos os Atalhos | ouro | não | abrir todos os atalhos do mundo | lê as marcas dos atalhos; diz "todos", sem número e sem contador (§5.6); par da nº 66 |

### 6.16 Exploração, cuidado e outras (lote 16)

| nº | Nome | Nível | Escondida | Como se ganha | Observação |
|---|---|---|---|---|---|
| 126 | Desvio Padrão | prata | não | cumprir no prazo uma missão com relógio sem entrar em nenhuma luta no caminho | um contador de lutas durante a missão; o inimigo é visível no mapa (decisão do líder de 23/12/2026), então desviar é planejar a rota (`missoes-cronometradas.md`) |
| 127 | Caminho Mais Curto | prata e ouro | sim | atravessar uma sala de patrulhas pelo menor número de passos possível, sem ser visto; depois, fazer isso em todas as salas de patrulha | enigma (§5.7, GW-38): o jogo só confirma depois de feito e nunca mostra qual é o caminho; guarda o menor número de passos de cada sala e conta os passos do jogador; a sala pode ser tentada de novo, então nada se perde |
| 128 | Pista Seguida | bronze | sim | ir até um ponto de interrogação do mapa, daqueles que uma carta ou um morador avisou, e achar o que havia lá | lê a marca que já apaga o ponto de interrogação |
| 129 | Bug de Propósito | bronze | não | atravessar uma parede com a carta de atravessar pela primeira vez | lê um fato que a carta já gera (`cartas-hardware-pirataria-energia.md`) |
| 131 | Voltou com a Resposta | prata | sim | sair de um enigma sem resolver, voltar mais tarde e resolver na primeira tentativa da volta | enigma (§5.7, GW-38): nem o nome nem a dica apontam a resposta; duas marcas por enigma (saiu sem resolver, tentativas na volta) |
| 132 | Confie, mas Meça | bronze | não | medir uma bateria com o multímetro pela primeira vez | lê o primeiro uso do multímetro; o multímetro também se ganha numa missão, então a conquista não exige compra (`cartas-hardware-pirataria-energia.md`) |
| 134 | Não Existe Carta Grátis | bronze | sim | recusar uma carta de brinde depois de ler o aviso de que ela vem com propaganda | lê a recusa, que a oferta já prevê; não se perde: quem aceitou uma vez pode recusar na próxima oferta (`cartas-hardware-pirataria-energia.md`) |
| 135 | Código Reaproveitado | bronze | não | mandar a primeira carta sem uso para a reciclagem e ler a mensagem de doação | lê o primeiro envio; a "doação" é a mensagem de dentro do jogo (o código vai para o repositório comum e outros programadores o reusam), sem relação com o botão de doação (`deck-mao-sistema.md`) |
| 136 | Colchão de Um Golpe | bronze | sim | vencer uma luta em que a proteção do Gus segurou um golpe que o derrubaria | lê dois fatos da mesma luta (a proteção disparou, o grupo venceu); premia a vitória apertada, não a queda; dificuldade mínima: Fácil (§5.12) |

---

**Última revisão:** 30/12/2026, 21:00 a 21:06 (horas aproximadas): §5.13, com o extra acima dos 100% (113%), o que vem depois do fim e as dúvidas em aberto. Revisão anterior: 30/12/2026, hora não medida: o envio à Steam começa conforme a idade, e a trava dos pais não muda conquista nenhuma (§5.5); o público de referência de 14 anos separado da classificação 16 (§3, pergunta 6), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026, hora não medida: a conta dos 100% do jogo (§5.13), pelas decisões do líder de 30/12/2026. Revisão anterior: 30/12/2026, 09:40: a nº 77 se fecha gastando os 8 pontos da árvore (§6), pela decisão do líder de 30/12/2026. Revisão anterior: 30/12/2026: a troca paga de lado na árvore de habilidade entra na nota da nº 77 (§6), pela decisão do líder de 30/12/2026 (07:58). Revisão anterior: 25/12/2026: o catálogo medido do Bestiário passa a 20 espécies e a 84 eventos no máximo (§2.9), com a volta da luta contra o eco dos mestres no arco do Bento, pela decisão do líder de 25/12/2026; a dificuldade mínima Fácil para a nº 101 e a nº 136 (§5.12 e as linhas delas na §6), pela decisão do líder de 25/12/2026; e o jogo salvo que sai do Difícil deixando de destravar o Hardcore, com o aviso de baixar que diz isso (§5.8), pelas decisões do líder de 24/12/2026.

**Revisão anterior:** 24/12/2026: a oferta do Fácil aceita contando como luta pulada (§5.11); a dificuldade que o jogador baixa quantas vezes quiser, nunca sobe e não baixa no save Hardcore (§5.8); a dificuldade mínima das conquistas de vencer luta, Médio para as de luta grande e Fácil para a nº 44 e a nº 87, com a nº 45 e a nº 58 no Médio, a nº 58 valendo para todas as lutas da masmorra, e a nº 12 sem mínimo (§5.12 e as linhas delas na §6); a conquista ganha no álbum da máquina e no jogo salvo e, jogando pela Steam, também na Steam (§0, §5.4); e as 31 conquistas recomendadas, que fecham as 144 em 70 bronze, 34 prata, 34 ouro, 1 platina e 5 diamante (§6 e §6.13 a §6.16), com a nº 100 entre as presas a data (§5.9), a nº 121 entre as de dificuldade (§5.8), a nº 137 no Médio e a nº 101 e a nº 136 com o mínimo a definir (§5.12) e o furo aceito de fechar o jogo no meio da luta (nº 52 e nº 121), pelas decisões do líder de 24/12/2026; as perguntas abertas da §3 numeradas de 1 a 9.

**Revisão anterior:** 23/12/2026: regras do catálogo (§5) e catálogo aprovado (§6); as sete do corpus com nível, gatilho e marca de escondida (§1, §2); perguntas abertas (§3), pelas decisões do líder de 23/12/2026 sobre conquistas.
