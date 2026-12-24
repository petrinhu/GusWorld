# Folha de custos do GusWorld

Decisão do líder de 23/12/2026 (`docs/decisoes-do-lider.md`, entrada "Dinheiro e lançamento, itens 6 a 9"): uma folha de custos de uma página, com teto anual do líder, mantida pelo diretor financeiro (Confúcio, CFO), com o destino das doações. Quem edita este arquivo é um agente operacional despachado pela sessão principal (GW-10).

## Regras

- O jogo é grátis sempre, em todo lugar (entrada "Dinheiro e lançamento, itens 1 a 4"), sem conteúdo adicional à venda (GW-29, `C-14`): nenhum custo volta pela venda do jogo.
- Toda despesa nova é conferida contra esta folha.
- Gasto é decisão do líder, no momento de cada pagamento (GW-11). Esta folha registra custo e não autoriza gasto.
- Comprovante, fatura e dado de cartão, de banco ou de imposto não entram nesta folha nem no repositório, porque trazem dado pessoal e de cobrança, como já diz `docs/tech/ai-assets-provenance.md`.
- Cada valor traz a fonte e a data em que foi lido, e é conferido de novo antes de pagar.

## Teto por ano

Quem fixa o teto é o líder, e ele vale para a soma de um ano. O teto e os valores pagos ficam fora do repositório até o dia da demonstração; nesse dia, junto com o botão de doação, publica-se o total por ano de cada categoria (entrada "Valores, doações, marca e advogado").

## O que custa uma vez só

| Custo | Valor | Quando sai | Fonte do valor |
|---|---|---|---|
| Taxa da Steam, por produto | US$ 100, sem reembolso; volta ao autor só quando o produto passar de US$ 1.000 de receita bruta ajustada na loja | No cadastro na loja (entrada "Dinheiro e lançamento, itens 10 a 13") | https://partner.steamgames.com/steamdirect, lido em 23/12/2026 |
| Pedido de registro da marca, por classe | R$ 440 com descrição de lista pronta, ou R$ 860 com descrição escrita à mão, já com o desconto de metade de pessoa física nas condições da fonte; o dobro sem o desconto. Cobre pedido, exame, concessão e os dez primeiros anos | Antes de a página da loja ir ao ar, depois da busca de nomes parecidos (entrada "Jurídico, itens 7 a 10") | `docs/_processo/levantamento-registro-marca.md`, seção 3, tabela vigente em 05/09/2026 |

## O que se repete

| Custo | Para que serve | Fonte |
|---|---|---|
| Plano pago do gerador de música (Suno) | A música final do jogo, com o comprovante do plano pago guardado fora do repositório | Entradas "Som, itens 1 a 4" e "Jurídico, itens 7 a 10"; `docs/tech/ai-assets-provenance.md` |
| Plano pago do gerador de sprites (PixelLab) | Os sprites | `docs/tech/ai-assets-provenance.md` |
| Plano pago do gerador de modelos 3D (Tripo3D) | Os modelos 3D do líder (GW-02), que também servem de base aos sprites | `docs/tech/ai-assets-provenance.md`; entrada "Fala, desenhos de luta e novo caminho dos desenhos de personagem" |
| Planos pagos dos geradores de imagem (Gemini e Grok) | Imagem conceitual 2D | `docs/tech/ai-assets-provenance.md`; `AI-DISCLOSURE.md` |
| Assinatura do assistente de código (Claude Code) | Código, rascunho de texto e a revisão do inglês | `AI-DISCLOSURE.md`; entrada "Idiomas, itens 4 a 7" |
| Hospedagem e endereço do site | O site, o primeiro dos três canais de divulgação | Plano Premium da Hostinger, no projeto do site; entrada "Dinheiro e lançamento, itens 10 a 13" |
| Git LFS do GitHub | Os binários pesados (GW-15) | Grátis até 10 GiB guardados e 10 GiB baixados por mês, contando o repositório público; acima disso, o GitHub bloqueia o LFS ou cobra o excesso, conforme a forma de pagamento e o orçamento da conta (https://docs.github.com/en/billing/concepts/product-billing/git-lfs, lido em 23/12/2026) |

## O que não custa

- CI das cinco plataformas: os executores padrão do GitHub (`ubuntu-latest` e `windows-latest`) não são cobrados em repositório público (https://docs.github.com/en/billing/concepts/product-billing/github-actions, lido em 23/12/2026).
- Revisor nativo de inglês: não há, porque a sessão do Claude revisa (entrada "Idiomas, itens 4 a 7").
- Músico: não há, porque a música final sai do gerador (entrada "Som, itens 1 a 4").
- Anúncio pago: não há até a versão completa, porque a divulgação tem três canais, e só três (entrada "Dinheiro e lançamento, itens 10 a 13").
- Avaliação para o console portátil da loja: não se pede nesta fase (mesma entrada; GW-29, `C-10`).
- Terceira porta de distribuição: não há antes da primeira versão completa (entrada "Dinheiro e lançamento, itens 1 a 4").
- Instalador e assinatura dos pacotes dos testadores: não há (entrada "Revisão técnica, pontos 7 a 9").

## Doações

- Doar é opcional (entrada "Jurídico, itens 11 a 14").
- O botão de doação aparece no dia da demonstração pública, ao mesmo tempo no `README.md` e no site, com uma linha que diz o que o dinheiro paga. Até lá fica fora do `README.md`, e nunca entra na página da loja nem no jogo (entrada "Dinheiro e lançamento, itens 6 a 9").
- As doações vão primeiro para os custos recorrentes (ferramentas de geração e site); a sobra vai para o próximo custo único (entrada "Valores, doações, marca e advogado").

---

**Última revisão:** 23/12/2026: folha criada pela decisão do líder de 23/12/2026 (entrada "Dinheiro e lançamento, itens 6 a 9"); teto, valores pagos e destino das doações pela entrada "Valores, doações, marca e advogado", do mesmo dia.
