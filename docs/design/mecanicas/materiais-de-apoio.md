# Materiais de apoio (catálogo próprio)

**Status:** proposta do `economy-designer`, decidida pelo líder em 22/12/2026 apenas quanto à existência do catálogo próprio (`docs/decisoes-do-lider.md`, linhas 457 e 460). Todo o resto deste documento é proposta, a ratificar pelo líder item a item; nada aqui é canon antes disso.

**Decidido pelo líder em 30/12/2026, 21:00 (`docs/decisoes-do-lider.md`, sétima leva):** um papel por compra; até 20 papéis empilham no mesmo espaço da mochila; a bateria que vaza é a que o jogador fabrica; e o papel sujo vai para o descarte certo, junto das baterias usadas. O que segue em aberto está em §2.1, §2.2 e §5.

**Escopo:** material que serve de apoio a outro sistema (compra, bateria) e que não é ingrediente de comida, nem de poção ou implante, nem material da bateria. Essa definição é do agente, não do líder (L-07). Cross-ref: `economia.md` §0.1 e §7.8; `cartas-hardware-pirataria-energia.md` §5; `comidas-ingredientes-craft.md` §5.5.2; `docs/narrative/comic-reliefs/homenagens-diegeticas.md` (EE-4).

---

## 1. Regra de contagem

- Este catálogo tem **1 entrada** por ora; 1 pertence à sequência de Fibonacci, o idioma numérico do projeto.
- A contagem é própria e independente das outras três, que não mudam (decisão do líder de 22/12/2026): os oito ingredientes de comida (`comidas-ingredientes-craft.md` §5.5.2), os dezoito ingredientes do sistema de Poções e Implantes (`economia.md` §7.8, linha 391) e os materiais da bateria caseira (`cartas-hardware-pirataria-energia.md`, seção "Bateria de baixa qualidade (craftada...)", linhas 582 e 600).
- Uma segunda entrada exige decisão própria do líder; nenhuma nasce por analogia com a primeira.

## 2. Papel de embrulho

**Função, verbatim do líder (22/12/2026):** *"Ele serve para embrulhar coisas compradas já que não há sacolas plásticas. E ainda evita que os vazamentos de bateria escorram, absorvendo as substâncias tóxicas"*.

**Par faucet e sink (proposta do agente):** a compra embrulhada é a fonte do papel; o vazamento contido é o sumidouro. Enquanto o vazamento não for decidido (§2.2), o papel tem fonte e não tem sumidouro.

### 2.1 Embrulhar o que se compra

- Efeito mínimo proposto, sem sistema novo: a compra sai da loja já embrulhada e entra no inventário pronta para uso, sem passo de desembrulhar; o papel fica com o jogador.
- **Decidido pelo líder em 30/12/2026, 21:00:** um papel por compra (verbatim: "opcao 1. Mas pode empilhar até 20 papeis no mesmo espaço da mochila"). Ou seja, até 20 papéis empilham no mesmo espaço da mochila. Se essa pilha vale só para o papel ou para todo consumível não está dito; `cartas-technomagik.md` §4 não fala de pilha. Os números do efeito seguem `//PLAYTEST`.
- **Decisão em aberto, o gancho da loja:** quais lojas embrulham (cartas, Hospital, Sucata Honesta, lojas de ingredientes, mercado negro). A conta já é por compra, decidido em 30/12/2026.

### 2.2 Conter o vazamento da bateria

- **Decidido pelo líder em 30/12/2026, 21:00:** a bateria que vaza é a que o jogador fabrica ("A que o jogador fabrica (Recomendado)"), ou seja, a caseira.
- **Registrado em `cartas-hardware-pirataria-energia.md`** (seção da bateria caseira, decisão de 30/12/2026). Antes, era lacuna: `cartas-hardware-pirataria-energia.md` ainda não tem vazamento de bateria, nem como estado, nem como evento, nem como consequência; a busca em `docs/design/`, `docs/tech/` e `docs/narrative/`, fora das áreas cifradas, não achou ocorrência. A "vazão" da linha 248 é a taxa máxima de descarga por turno, não vazamento.
- O que já existe no mesmo documento e esta entrada não altera: a bateria descarregada é lixo tóxico que não se joga fora (linha 516) e vai para o compartimento de baterias usadas (linha 517); a pirata tem três riscos (linha 527), que a caseira herda (linha 676); a caseira leva dois insumos líquidos e três materiais sólidos (linhas 573, 582 e 600).
- Decidido (30/12/2026): a bateria caseira vaza quando fica velha, sem sorteio, e aparece inchada antes, como aviso ("Quando fica velha, com aviso (Recomendado)"). Com papel na mochila, o papel absorve o vazamento, como já decidido. Sem papel, o vazamento "Estraga um item que estava perto, e o jogo mostra qual (Recomendado)". Nunca estraga carta nem item da história. Depois, o papel sujo vai para o descarte certo, junto das baterias usadas (decidido em 30/12/2026, 21:00: "Vai para o descarte certo, junto das baterias usadas (Recomendado)"). Em aberto: se absorver exige ação do jogador (`//PLAYTEST`, proposta do agente). O papel não muda capacidade, vazão, saúde nem os riscos da bateria.

### 2.3 Fonte e custo

- Fonte proposta: a compra embrulhada (§2.1).
- O papel alumínio que sobra do Cogumelo-Recuperador (`homenagens-diegeticas.md`, linhas 35 e 40) não é fonte: é outro papel (§5).
- Preço avulso: em aberto. Valor de venda: em aberto; a proposta é não vender o papel por crédito, para não abrir um laço de arbitragem entre compra, venda e papel (`//PLAYTEST`).
- Proposta do agente, por analogia: todo número desta entrada espera medição em combate jogável, pelo mesmo critério que o líder fixou em 05/09/2026 para os números da bateria caseira (`TODO.md`, item D43; lista do que não está decidido nas linhas 696 a 702 do documento de energia).

## 3. O que o papel de embrulho não é

- Não é ingrediente de comida e não entra nos oito de `comidas-ingredientes-craft.md` §5.5.2.
- Não é ingrediente de poção ou implante e não entra nos dezoito de `economia.md` §7.8.
- Não é material da bateria: não entra na receita (linhas 582 e 600 do documento de energia) e não muda o resultado do craft.
- Não fabrica nada por ora: as duas funções ditas pelo líder não são receita. O papel alumínio do EE-4 é outro papel e segue insumo de craft pela decisão de 30/08/2026 (`homenagens-diegeticas.md`, linha 40), com a receita em aberto (linha 52).
- Não amplia o inventário nem serve de recipiente de carga (proposta do agente), e não é carta.
- No código, nasce como item próprio, com POCO próprio (GW-04), nunca como campo da bateria ou da loja.

## 4. Nota de contagem da bateria

O item do INBOX do `TODO.md` de 05/09/2026 contava "quatro materiais da bateria". A fonte hoje diz três sólidos, zinco, cobre e grafite (linhas 582 e 600), mais dois insumos líquidos (linhas 573 e 600), e é ela que vale; o registro está em `docs/decisoes-do-lider.md`, linha 460.

## 5. Lacunas e pendências

- **Identidade do papel (decisão do C-level de 23/12/2026, a ratificar):** o papel de embrulho é um papel comum e absorvente, separado do papel alumínio colorido do Cogumelo-Recuperador (`homenagens-diegeticas.md`, linhas 35, 40 e 52). As duas funções ditas pelo líder pedem um papel que vem em toda compra de rotina e que absorve líquido; o alumínio sai de um drop único e não absorve. O alumínio fica como candidato a uma segunda entrada, com decisão própria (§1).
- **Vazamento:** decidido que é a bateria caseira, com insumos líquidos (linha 573), em 30/12/2026. Respondido em 30/12/2026, 22:03: ela vaza quando fica velha, com aviso, e aparece inchada antes; sem papel na mochila, estraga um item que estava perto, e o jogo mostra qual. Tempo, item escolhido e bateria inchada ficam para o `lead-game-designer` (`//PLAYTEST`). A pirata (linha 527) e a descarregada (linhas 516 e 517) não entram nesta decisão.
- **Papel usado:** decidido em 30/12/2026, 21:00: vai para o descarte certo, junto das baterias usadas. O slot de baterias usadas de `cartas-hardware-pirataria-energia.md` (linha 518) já é esse destino; nada em aberto aqui.
- **Quantidade carregada:** quantos papéis o jogador leva e em que espaço do inventário.
- **Régua do comedimento** (`economia.md` §0.1, linha 25): a fonte por compra dá mais papel, e mais proteção, a quem compra mais; a verificação fica para quando o vazamento existir.
- Pendente: ajustar `docs/design/mecanicas/economia.md` (§7.8, ponteiro para este catálogo) pela sua própria ratificação.
- Pendente: ajustar `docs/design/mecanicas/cartas-hardware-pirataria-energia.md` (§5, vazamento e papel) pela sua própria ratificação.
- Pendente: ajustar `docs/narrative/comic-reliefs/homenagens-diegeticas.md` (linha 52) pela sua própria ratificação, só se o líder decidir que o papel de embrulho é o papel alumínio do EE-4.

---

**Última revisão:** 30/12/2026, 21:00 (hora aproximada): papel por compra, pilha de até 20, vazamento na bateria caseira e descarte, pela sétima leva do líder. Revisão anterior: 23/12/2026 (criação; decisão do líder do mesmo dia sobre a existência do catálogo, `docs/decisoes-do-lider.md`, linha 457).
