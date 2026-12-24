# Lições aprendidas

> As lições sobre teste e gate de qualidade já viraram lei e vivem em `GODS_LAWS.md`, seção **GW-19**: a da asserção pensada pelo bug, a do conserto sem gate, a do gate que não mede, a da métrica sem régua, a do autoteste que cabe no próprio limite de tempo, a de distinguir defeito do teste e do produto, e a do prefixo comum. Não repetidas aqui. Consulte a GW-19 antes de escrever qualquer teste ou gate novo.

Este documento reúne as demais lições: as recuperadas da mineração do projeto anterior (21/08/2026) e as deste projeto (acrescentadas desde 22/12/2026), ordenadas da mais generalizável para a mais específica.

## 1. Comentário desatualizado que afirma o que não é mais verdade é bug, mesmo sem efeito funcional

Um comentário dizia "NÃO commitado" num arquivo que estava commitado havia meses, sem consequência prática nenhuma no comportamento do programa. Ainda assim é defeito: comentário que mente engana quem lê depois, inclusive um agente que decide com base nele.

**Fazer diferente:** corrigir o comentário assim que a divergência for encontrada, no mesmo commit, sem abrir item para "depois". Isto é o mesmo princípio da GW-24 aplicado a comentário: texto errado que sobrevive é texto que alguém vai obedecer por engano.

## 2. Comando que deveria mudar o sistema de arquivos se confere pelo estado resultante, nunca pelo código de saída relatado

Um rótulo de asset trocado (leste/oeste) foi corrigido, o comando de troca reportou sucesso, e a sessão aceitou o relato. Na prática a primeira tentativa tinha sido bloqueada silenciosamente por um hook de proteção, e o arquivo continuou errado; só o líder, olhando ao vivo, percebeu. A verificação automatizada da sessão já tinha falhado em pegar o mesmo erro duas vezes antes disso.

**Fazer diferente:** depois de qualquer comando que deveria alterar um arquivo, ler o arquivo de novo e comparar o conteúdo com o que se esperava. Sucesso relatado por quem invocou o comando não é prova; o estado do arquivo é a prova. É a mesma família de "relatório de agente não é prova", aplicada a operações de arquivo.

## 3. "Zero ocorrências de X" pode ser o alvo errado de uma limpeza

Depois de rotacionar a licença do código inteiro, um QA verificou que sobravam 11 arquivos citando a licença antiga e apontou como pendência. Todos os 11 eram preservação deliberada de contexto histórico: o registro da decisão superada, o catálogo do que foi vendorizado antes, a licença de uma dependência de terceiro que é dela mesma, não do projeto.

**Fazer diferente:** ao caçar "zero ocorrências de X" como critério de limpeza, classificar cada ocorrência encontrada entre "resíduo a apagar" e "registro do porquê da decisão", antes de apagar qualquer uma. Apagar a segunda destrói a rastreabilidade da própria decisão. Vale junto com a GW-24 (revogado se apaga) e a GW-14 (nada é declarado morto por agente): a classificação em si não dá licença para apagar sozinho o que parecer resíduo.

## 4. Antes de declarar que a entrega de um item não existe, leia a descrição inteira dele: o relatório pode morar ali

Uma verificação independente procurou o arquivo de relatório de um item e devolveu "não encontrado". A medição existia, escrita na própria linha da tabela de pendências, com o resultado e a conclusão. O item não estava por fazer: estava relatado no lugar menos procurado.

**Fazer diferente:** antes de declarar que a entrega de um item não existe, ler a descrição dele até o fim. E todo item novo que produz relatório diz, na própria descrição, onde o relatório vai morar (o caminho do arquivo, ou "nesta linha"), para a verificação seguinte saber onde olhar.

## 5. Preferir a correção arquitetural a uma sequência de remendos pontuais da mesma classe de bug

Uma rotina de ativação de diálogo/combate foi corrigida três vezes seguidas para personagens diferentes (um capturado só pela largura do sprite, não pela altura; depois um NPC inteiro escondido atrás de outro por falta de colisão física além do gatilho de ativação), até alguém propor usar o contorno visual inteiro do sprite como base da colisão, resolvendo a classe inteira de uma vez.

**Fazer diferente:** quando o segundo remendo pontual da mesma classe de bug aparece, isso já é o sinal para trocar de tática e resolver a causa estrutural, sem esperar o terceiro caso aparecer sozinho.

## 6. Quando um commit declara um número sobre o conteúdo de outro arquivo, os dois são um átomo só

O briefing de uma fatia pôs a limpeza de uma lista de exceções num commit e o workflow que declara quantas entradas a lista tem em outro, para cada um poder ser revertido sozinho. O implementador inverteu a ordem com razão: o workflow sozinho declararia um número que o arquivo ainda não tinha e ficaria vermelho por construção. Reverter só um dos dois commits deixa o portão vermelho, porque o número declarado deixa de bater.

**Fazer diferente:** ao fatiar, juntar no mesmo commit o arquivo que declara um número e o arquivo que esse número conta. Separá-los dá só a ilusão de reversibilidade. Todo briefing de fatia que mexe num valor declarado sobre outro arquivo diz que os dois vão juntos.

## 7. Resiliência de infraestrutura só se mede de verdade quando o caminho normal cai

Durante uma pane real de cerca de 4 horas no provedor de CI, o disparo automático por evento (`push`) parou de criar execução, e só o disparo manual funcionou. Descobriu-se então que 3 dos 6 workflows do projeto nem tinham esse gatilho manual configurado, e ninguém sabia até a pane acontecer.

**Fazer diferente:** todo pipeline crítico precisa do caminho alternativo testado antes da pane, não descoberto durante ela. E ao adicionar um gatilho manual novo, lembrar que ele só existe no servidor depois que o commit que o cria for enviado; testar antes do push dá erro esperado, não falha do conserto.

## 8. Ler a árvore de trabalho durante o commit de outro agente acusa defeito que não existe

Um agente leu arquivos no meio do processo de commit de outro agente e reportou que o trabalho tinha parado pela metade, quando na verdade o commit estava correto e só ainda não tinha terminado de ser gravado. A regra de ler o blob commitado, e não a árvore de trabalho em voo, já existia havia semanas quando isso aconteceu de novo.

**Fazer diferente:** verificar sempre contra o commit (`git show <sha>:<arquivo>`), nunca contra a árvore de trabalho, quando outro agente pode estar com edição em andamento. E ao relatar um defeito no trabalho de outro agente, dizer contra qual SHA a verificação foi feita, para o relato ser reproduzível.

## 9. A ordem de serviço é a fonte do que o agente faz, e ele não condiciona o trabalho a ver a resposta do líder

Em 12/10/2026, um subagente condicionou a execução a ver a resposta do líder, na voz dele ou na tela da pergunta. Subagente não tem esse canal, então recusaria para sempre. O trabalho só andou com um agente novo, cuja ordem de serviço já nascia com o escopo.

**Fazer diferente:** a ordem de serviço é a fonte do que o agente faz. Quem despacha põe nela a decisão do líder que o trabalho executa, com a data e a origem (por exemplo, a entrada de `docs/decisoes-do-lider.md`), e o agente trabalha a partir dela, sem condicionar o trabalho a ver a resposta. Isso vale para o que fazer, não para o que está autorizado: estado de permissão não entra na ordem de serviço, e quem precisa dele o mede por comando, como diz a lição seguinte.

## 10. Briefing não declara estado de permissão: o estado se mede por comando

Um briefing escrito de manhã registrava, como retrato daquela hora, que um modo de permissão estava desligado. Horas depois, o mesmo texto voltou num prompt de monitoramento, e o gancho que interpreta linguagem natural leu a frase como ordem e desligou a permissão que o líder tinha ligado minutos antes. O sentido inverso seria pior: uma frase do agente dizendo que a permissão está ligada seria o agente autorizando a si mesmo, que é o que a trava de permissão existe para impedir. A trava estava certa: falhar fechado ali é o desenho correto.

**Fazer diferente:** nenhum briefing, prompt de retomada ou texto de monitor afirma estado de permissão ou de modo autônomo. Quem precisa do estado o mede por comando, no início de cada execução, com a ferramenta de leitura de estado em vigor.

## 11. Grep ou leitura de configuração que "acha a propriedade" pode estar vendo só parte dos alvos

Um `TIMEOUT` de teste existia em 1 de 4 alvos de build, e faltava exatamente no alvo onde um teste travou por quase 9 horas. Um `grep TIMEOUT` no repositório teria respondido "temos" errando em três quartos dos casos, porque a busca encontra a propriedade em algum lugar, não em todo lugar onde ela precisa estar.

**Fazer diferente:** ao confirmar que uma proteção de configuração existe, enumerar todos os alvos que deveriam tê-la e conferir cada um, não parar na primeira ocorrência encontrada. Vale também o corolário: nenhuma proteção de timeout de um executor de teste protege a execução direta do binário fora dele.

## 12. Neste corpus, número se escreve por extenso: varredura por quantidade procura as duas grafias

Um relatório de QA citava um tabuleiro "8x8", e a reconferência buscou `8x8` e `8 x 8`, com zero resultado nas duas formas, o que parecia reprovar a evidência. O documento dizia "tabuleiro de oito por oito". O QA estava certo, e o critério de busca estava errado. O estilo é o mesmo no canon inteiro ("treze áreas", "cinco camadas", "quatro cardeais").

**Fazer diferente:** toda varredura por quantidade neste projeto procura o número em algarismo e por extenso, ou declara que aceita falso negativo. É parente da lição sobre a busca que acha a propriedade só em parte dos alvos: busca que não acha não prova ausência.

## 13. Um checklist de playtest humano só deve pedir o que é conferível por observação; o resto é teste automatizado

Um checklist de playtest entregue ao líder pedia que ele avaliasse ordem de turnos, decisão de IA inimiga e consequência de morte por dificuldade, coisas estruturalmente impossíveis de perceber só jogando. O próprio líder apontou o limite, e a resposta correta reconhecida depois foi: tinha sido entregue uma lista de conferência quando devia ter sido entregue uma lista de coisas para sentir.

**Fazer diferente:** ao montar um checklist para humano, separar antes o que é da categoria "sensação de jogo" (ritmo, dificuldade percebida, clareza de UI) do que é da categoria "correção interna" (ordenação, decisão de IA, resultado de sorteio). A segunda categoria vai sempre para teste automatizado, nunca para observação humana.

## 14. Vírgula em nome de teste corta o filtro de teste em pedaços que não casam nada

Um harness de caça a teste instável rodou 55 amostras e reportou 20 falhas (36%), todas espúrias: os nomes de teste tinham vírgula não escapada, o framework de teste da época tratava vírgula como separador de filtro, e o nome fatiado não casava com nenhum teste real, produzindo "No tests ran" indistinguível de falha de verdade sem olhar a saída completa.

**Fazer diferente:** não usar vírgula em nome de teste, e sempre filtrar por curinga quando o harness suportar filtro por nome. E, ao investigar uma suíte com falhas em massa e súbitas, conferir primeiro se o nome do teste tem caractere especial de filtro antes de assumir regressão real.

## 15. Nome de passo de workflow com dois-pontos seguido de espaço vai entre aspas

Um nome de passo de workflow tinha dois-pontos seguido de espaço num valor sem aspas. Em YAML isso abre um mapeamento, o parser aborta, e o serviço de CI mostra o caminho do arquivo no lugar do nome do workflow, com a execução reprovada sem rodar nenhum passo.

**Fazer diferente:** todo valor de `name:` que contenha dois-pontos seguido de espaço nasce entre aspas, conferido por leitura na revisão do diff. Quando o contêiner do projeto já estiver de pé, o parse do arquivo nele (`yaml.safe_load`) confirma antes do commit, pela decisão do líder de 20/11/2026 de fazer parse de YAML só em contêiner. Não há portão próprio para isso: o CI do ramo de trabalho já reprova na hora o arquivo que não parseia.

## 16. Loop modal que descarta "tecla solta" silenciosamente deixa o personagem andando sozinho depois

Em duas ocasiões distintas o líder relatou, jogando ao vivo, o personagem continuando a se mover sozinho depois de fechar um diálogo. Nas duas vezes a causa raiz foi a mesma: um evento de tecla solta descartado enquanto o modal (diálogo, menu) estava aberto, deixando o estado de "tecla pressionada" pendurado depois que o modal fechava.

**Fazer diferente:** todo sistema de input com modo modal (que pausa o jogo mas não pausa a leitura de eventos do sistema operacional) precisa de uma limpeza explícita do estado de tecla ao entrar e ao sair do modal. Esta é uma classe de bug, não um caso isolado, e merece teste de regressão dedicado quando a camada `present/` nascer (GW-06).

---

Este documento cresce. Lição nova entra aqui, na posição que sua generalidade indicar.
