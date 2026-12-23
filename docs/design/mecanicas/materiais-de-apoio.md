# Materiais de apoio (catálogo próprio)

**Status:** proposta do `economy-designer`, decidida pelo líder em 22/12/2026 apenas quanto à existência do catálogo próprio (`docs/decisoes-do-lider.md`, linhas 457 e 460). Todo o resto deste documento é proposta, a ratificar pelo líder item a item; nada aqui é canon antes disso.

**Escopo:** material que serve de apoio a outro sistema (compra, bateria) e que não é ingrediente de comida, nem de poção ou implante, nem material da bateria. Essa definição é do agente, não do líder (L-07). Cross-ref: `economia.md` §0.1 e §7.8; `cartas-hardware-pirataria-energia.md` §5; `comidas-ingredientes-craft.md` §5.5.2; `docs/narrative/comic-reliefs/homenagens-diegeticas.md` (EE-4).

---

## 1. Regra de contagem

- Este catálogo tem **1 entrada** por ora; 1 pertence à sequência de Fibonacci, o idioma numérico do projeto.
- A contagem é própria e independente das outras três, que não mudam (decisão do líder de 22/12/2026): os oito ingredientes de comida (`comidas-ingredientes-craft.md` §5.5.2, canon pessoal sob a GW-16), os dezoito ingredientes do sistema de Poções e Implantes (`economia.md` §7.8, linha 391) e os materiais da bateria caseira (`cartas-hardware-pirataria-energia.md`, seção "Bateria de baixa qualidade (craftada...)", linhas 582 e 600).
- Uma segunda entrada exige decisão própria do líder; nenhuma nasce por analogia com a primeira.

## 2. Papel de embrulho

**Função, verbatim do líder (22/12/2026):** *"Ele serve para embrulhar coisas compradas já que não há sacolas plásticas. E ainda evita que os vazamentos de bateria escorram, absorvendo as substâncias tóxicas"*.

**Par faucet e sink (proposta do agente):** a compra embrulhada é a fonte do papel; o vazamento contido é o sumidouro. Enquanto o vazamento não for decidido (§2.2), o papel tem fonte e não tem sumidouro.

### 2.1 Embrulhar o que se compra

- Efeito mínimo proposto, sem sistema novo: a compra sai da loja já embrulhada e entra no inventário pronta para uso, sem passo de desembrulhar; o papel fica com o jogador, 1 por compra (`//PLAYTEST`, proposta do agente).
- **Decisão em aberto, o gancho da loja:** quais lojas embrulham (cartas, Hospital, Sucata Honesta, lojas de ingredientes, mercado negro) e se a conta é por compra ou por item comprado.

### 2.2 Conter o vazamento da bateria

- **Lacuna:** `cartas-hardware-pirataria-energia.md` não tem vazamento de bateria, nem como estado, nem como evento, nem como consequência; a busca em `docs/design/`, `docs/tech/` e `docs/narrative/`, fora das áreas cifradas, não achou ocorrência. A "vazão" da linha 248 é a taxa máxima de descarga por turno, não vazamento.
- O que já existe no mesmo documento e esta entrada não altera: a bateria descarregada é lixo tóxico que não se joga fora (linha 516) e vai para o compartimento de baterias usadas (linha 517); a pirata tem três riscos (linha 527), que a caseira herda (linha 676); a caseira leva dois insumos líquidos e três materiais sólidos (linhas 573, 582 e 600).
- Proposta, condicionada à lacuna: quando uma bateria vazar com papel no inventário, 1 papel é consumido e absorve o vazamento, sem ação do jogador (`//PLAYTEST`, proposta do agente). O papel não muda capacidade, vazão, saúde nem os riscos da bateria.

### 2.3 Fonte e custo

- Fonte proposta: a compra embrulhada (§2.1).
- Fonte condicionada à identidade do papel (§5): o papel alumínio que sobra do Cogumelo-Recuperador (`homenagens-diegeticas.md`, linhas 35 e 40), que cai de um inimigo-mestre que não renasce e não cai no Hardcore (linha 49).
- Preço avulso: em aberto. Valor de venda: em aberto; a proposta é não vender o papel por crédito, para não abrir um laço de arbitragem entre compra, venda e papel (`//PLAYTEST`).
- Proposta do agente, por analogia: todo número desta entrada espera medição em combate jogável, pelo mesmo critério que o líder fixou em 05/09/2026 para os números da bateria caseira (`TODO.md`, item D43; lista do que não está decidido nas linhas 696 a 702 do documento de energia).

## 3. O que o papel de embrulho não é

- Não é ingrediente de comida e não entra nos oito de `comidas-ingredientes-craft.md` §5.5.2.
- Não é ingrediente de poção ou implante e não entra nos dezoito de `economia.md` §7.8.
- Não é material da bateria: não entra na receita (linhas 582 e 600 do documento de energia) e não muda o resultado do craft.
- Não fabrica nada por ora: as duas funções ditas pelo líder não são receita. Se o líder decidir que ele é o papel alumínio do EE-4, vale a decisão de 30/08/2026 de que aquele papel é insumo de craft (`homenagens-diegeticas.md`, linha 40), com a receita em aberto (linha 52).
- Não amplia o inventário nem serve de recipiente de carga (proposta do agente), e não é carta.
- No código, nasce como item próprio, com POCO próprio (GW-04), nunca como campo da bateria ou da loja.

## 4. Nota de contagem da bateria

O item do INBOX do `TODO.md` de 05/09/2026 contava "quatro materiais da bateria". A fonte hoje diz três sólidos, zinco, cobre e grafite (linhas 582 e 600), mais dois insumos líquidos (linhas 573 e 600), e é ela que vale; o registro está em `docs/decisoes-do-lider.md`, linha 460.

## 5. Lacunas e pendências

- **Identidade do papel:** a origem provável do item do INBOX é o papel alumínio colorido do Cogumelo-Recuperador (`homenagens-diegeticas.md`, linhas 35, 40 e 52). As duas funções ditas pelo líder não casam com ele: papel alumínio não absorve líquido, e a bateria caseira segue a física real (linhas 582 e 603 do documento de energia); e o alumínio sai de um drop único, que não sustenta embrulhar compras de rotina. Falta o líder dizer se o papel de embrulho é esse alumínio ou um papel comum separado. Se forem separados, o alumínio fica como candidato a uma segunda entrada, com decisão própria (§1).
- **Vazamento:** se existe; que bateria vaza, entre as candidatas que o canon já descreve (a caseira, com insumos líquidos, linha 573; a pirata, que pode danificar a carta, linha 527; a descarregada, no compartimento de baterias usadas, linhas 516 e 517); em que momento; e o que acontece quando não há papel.
- **Papel usado:** depois de absorver a substância tóxica, se ele vira resíduo que, como a bateria descarregada (linha 516), não pode ser jogado fora.
- **Quantidade carregada:** quantos papéis o jogador leva e em que espaço do inventário.
- **Régua do comedimento** (`economia.md` §0.1, linha 25): a fonte por compra dá mais papel, e mais proteção, a quem compra mais; a verificação fica para quando o vazamento existir.
- Pendente: ajustar `docs/design/mecanicas/economia.md` (§7.8, ponteiro para este catálogo) pela sua própria ratificação.
- Pendente: ajustar `docs/design/mecanicas/cartas-hardware-pirataria-energia.md` (§5, vazamento e papel) pela sua própria ratificação.
- Pendente: ajustar `docs/narrative/comic-reliefs/homenagens-diegeticas.md` (linha 52) pela sua própria ratificação, só se o líder decidir que o papel de embrulho é o papel alumínio do EE-4.

---

**Última revisão:** 22/12/2026 (criação; decisão do líder do mesmo dia sobre a existência do catálogo, `docs/decisoes-do-lider.md`, linha 457).
