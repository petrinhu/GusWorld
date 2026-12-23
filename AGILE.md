# AGILE.md - Método de trabalho do GusWorld

> Como o GusWorld organiza o trabalho, numa página. A teoria geral de método fica no manual geral do cofre (`AGILE.md` na raiz do cofre) e no do pacote de agentes, para quem quiser ler; o método que este projeto segue é o desta página. Onde esta página divergir de uma lei, do `GODS_LAWS.md` do projeto ou do global, vale a lei. Hub: `Standards.md`.

## 1. Uma tabela só, e a ordem dela é a fila

- Todo trabalho pendente mora numa tabela só, o `TODO.md` (GW-30; L-63 global). Nenhum outro documento guarda fila, lista com estado próprio ou cópia de contagem da tabela.
- A ordem das linhas, de cima para baixo, é a ordem de execução, e a fila de espera é essa mesma ordem. A legenda do `TODO.md` diz como a ordem se monta (a dependência vence o valor; o WSJF ordena só dentro da onda) e guarda a régua de pontuação.
- Trabalho descoberto no caminho entra na INBOX do `TODO.md`, numa linha, e só ganha lugar na fila numa reordenação, que é ato do líder (L-63 global).

## 2. Ondas

- Onda é o nível do item no grafo de pré-requisitos: o item entra na onda seguinte à do seu pré-requisito mais tardio, e nenhuma onda tem item que dependa de outro da mesma onda. A definição completa, com as ondas de decisão do líder e de item bloqueado por terceiro, está na legenda do `TODO.md`.
- Merge no `main` e tag só com a onda fechada e com o aval explícito do líder (GW-32; GW-23).

## 3. Fatias pela missão de abertura

- O plano de código é recortado pela missão de abertura (`docs/design/primeira-fatia-jogavel.md`), em fatias que atravessam as camadas; o recorte e os itens dele estão no cabeçalho do `TODO.md`. Cada sistema cresce só o que a missão pede, e o que passa dela vem depois.
- Quem recorta o trabalho em fatias é o C-level que planeja (L-10 global). Cada fatia segue o ciclo da L-10 global: conversa do orquestrador com o líder, plano do C-level, conferência do plano contra a árvore pelo orquestrador e execução por agente operacional, que não é quem planejou nem quem confere (GW-10).
- A fatia fecha com commit local que cita o ID do item e toca o status dele no mesmo commit. O push vai ao ramo de trabalho a qualquer hora e só conta como aceito com a conferência remota verde (GW-32).

## 4. Limite de frentes

- Poucas frentes de código abertas ao mesmo tempo; o número está na legenda do `TODO.md`, e é lá que ele muda.
- Decisão e documentação sem build não ocupam frente de máquina.

## 5. Um trabalho pesado por vez

- Build, suíte, contêiner e todo teste que executa código entram na fila de trabalho pesado da máquina, pelo `pesado`, um de cada vez (L-11 global, item 2; GW-35).
- Teste que abre janela ou mexe em foco, teclado ou mouse roda isolado, nunca na sessão do líder (GW-35).

## 6. Pronto

- A base é a das leis globais: código feito e revisado; teste só de lógica de produto, escrito antes do código, com o portão verde; documentação mínima em dia; resultado que se mostra a quem decide; nenhuma dívida técnica crítica nova; CI verde e teste de fumaça automático verde (L-71 global); nenhum risco de segurança ou de privacidade (L-43 global).
- Aqui, isso quer dizer: o teste falhou antes do código e passa depois, e os portões da GW-19 passaram; o CI do ramo saiu verde (GW-32); quem conferiu não foi quem implementou (GW-10).
- O teste de fumaça automático é a suíte verde, e o resultado se mostra pelo que existe de fato (suíte verde, núcleo provado), nunca por tela que ainda não existe (GW-06).
- Item de documentação ou de decisão não passa pelos portões de código (GW-19).
- A entrega vai para pendente de verificação e só vira concluída depois da conferência (legenda do `TODO.md`).

## 7. Sem prazo e sem cerimônia

- Ninguém estima nem promete prazo: o tamanho do trabalho se diz em itens, fatias, arquivos e decisões (L-06 global).
- Não há ciclo de tempo fixo, reunião marcada, pontuação de esforço em horas nem métrica de ritmo. A revisão acontece no fecho de cada fatia, e o registro do que foi feito fica no commit e no `TODO.md` (L-71 global).

---

**Última revisão:** 23/12/2026, método do projeto em uma página, por decisão do líder de 23/12/2026 (`docs/decisoes-do-lider.md`).
