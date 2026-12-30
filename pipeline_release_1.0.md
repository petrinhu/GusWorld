# Pipeline: Da Ideia ao Release 1.0 do GusWorld

> Fases do pipeline aplicáveis a um **jogo FOSS single-player offline** (LEI ZERO do `GODS_LAWS.md`: liga só em GlintFx e no sistema operacional). Sem backend, sem API e sem mobile; o jogo não tem conta própria. O jogo é grátis sempre, em todo lugar, sem conteúdo adicional à venda (decisão do líder de 23/12/2026, `docs/decisoes-do-lider.md`; GW-29, `C-14`). Quem lidera cada fase está na tabela única do `ORG.md`, seção 4. Hub: `Standards.md`.

---

## Visão geral do pipeline

```mermaid
flowchart TD
    F0["0. Ideação"] --> F1["1. Discovery"] --> F2["2. Definição"] --> F3["3. Design"] --> F4["4. Arquitetura"] --> F5["5. Setup Eng"]
    F5 --> F6["6. Desenvolvimento\n(camadas da GW-17)"]
    F6 --> F7["7. QA"]
    F6 --> F8["8. Proteção de dado e licença"]
    F7 --> F9["9. Beta"]
    F8 --> F9
    F9 --> F10["10. Comunidade"] --> F11["11. Release 1.0"] --> F12["12. Pós"]
    F12 -. aprendizado .-> F1
```

Cada fase tem loop interno (uma descoberta volta ao Discovery, um bug volta ao Dev). O pipeline é iterativo dentro de cada fase, sequencial entre macro-fases.

---

## Fase 0: Ideação

Já concluída. A ideia, a hipótese de valor e o escopo do MVP estão no `inicial.md` (documento fundador, 28 itens) e nas leis do `GODS_LAWS.md`. Não se reabre sem o líder.

---

## Fase 1: Discovery

Para um jogo FOSS de autor, discovery não é pesquisa de mercado: é o **canon já escrito**. O corpus em `docs/narrative/`, `docs/design/`, `sinopse.md`, `CHARS.md` e `PLACES.md` é o insumo (GW-01: vale para lore e design, não para código). Onde o canon contradiz uma lei vigente, o trabalho que depende dele **para** até o líder atualizar o canon (GW-13).

**Entregável:** lista de contradições de canon abertas (ver GW-13), atualizada conforme aparecem.

---

## Fase 2: Definição

O equivalente de PRD é a soma de `inicial.md` + `GODS_LAWS.md` + os documentos de design em `docs/design/`. Escopo do "MVP": núcleo de regra de jogo jogável por replay determinístico (GW-17), antes mesmo de existir tela (GW-06).

**Métricas de sucesso não são de aquisição/retenção** (não há usuário externo nem telemetria, GW-08): são de **qualidade técnica**, os cinco portões da GW-19, e de fidelidade ao canon.

---

## Fase 3: Design (jogo, não UI)

Design de sistema de jogo (combate, deck, mapa, progressão) deriva da prosa do canon (GW-01) e das mecânicas em `docs/design/mecanicas/`. **Design de interface não é escrito ainda**: nenhuma marcação, folha de estilo ou tela piloto nasce antes de o GlintFx traduzir marcação (GW-27). Perspectiva fixada: 3/4 top-down, quatro direções cardeais, câmera que não gira (GW-26).

---

## Fase 4: Arquitetura Técnica

**Stack:** C++23 (GW-03), zero dependência além do GlintFx e do sistema operacional (LEI ZERO).

**Padrão arquitetural:** espinha de cinco camadas com dependência só para baixo e gate de CI (`core/ → content/ → domain/ → app/ → present/`), núcleo determinístico por comando e evento (GW-17). Nada de monólito (GW-04), nada de dublê de plataforma (GW-05).

**Modelagem de dado:** POCOs de domínio, serializados em envelope binário próprio, nunca texto (GW-18, GW-25).

**Segurança by design:** a proteção de save/config/mapa/catálogo nasce junto com a arquitetura (GW-25); primitivas criptográficas vêm só do GlintFx.

**ADRs:** decisão de arquitetura registrada como lei no `GODS_LAWS.md` quando vem do líder; documento técnico de suporte fica em `docs/design/`.

---

## Fase 5: Setup de Engenharia

**Repositório:** `git`, Conventional Commits, mensagem em inglês (GW-22). `.gitignore`/`.gitattributes` escritos antes do primeiro commit (GW-15): `resources/livros/` e `resources/glb/` fora do git, Git LFS para o resto do binário pesado.

**CI:** matriz de cinco plataformas desde o primeiro commit (GW-09, GW-20): Fedora 44 pinado (primário), Ubuntu, Arch, CachyOS, Windows. Fundação de build nasce legitimamente sem TDD; a partir do primeiro módulo de comportamento, não há mais essa saída (GW-19, GW-20).

**Observabilidade:** não aplicável (sem serviço em produção, sem telemetria).

---

## Fase 6: Desenvolvimento

Sem trilhas frontend/backend/mobile: **uma trilha só**, organizada pelas cinco camadas da GW-17. Núcleo de regra (`core/`, `content/`, `domain/`) nasce primeiro, em TDD estrito (GW-06, GW-19); `app/` e `present/` só quando o GlintFx tiver janela, contexto gráfico, entrada e texto.

**Consequência assumida (GW-06):** enquanto isso, o jogo não roda, não tem tela, não tem demo. O que existe é suíte de teste verde e núcleo provado. Relatar progresso visual inexistente é falta grave.

---

## Fase 7: QA e Testes

TDD estrito a partir do primeiro módulo com comportamento (GW-19): vermelho, verde, refatorar, sem pular etapa. Suíte de replay determinístico (semente + comandos reproduz o mesmo estado, GW-17) como teste permanente. Detalhe completo em `TESTES.md`.

**Sem meta numérica de cobertura** (GW-19): cobertura é consequência do TDD, não alvo.

---

## Fase 8: Proteção de Dado e Licença

Substitui "Segurança e Compliance" genérico: o jogo é offline e não recolhe dado de usuário (GW-08). O que existe:

- **Proteção de crianças e adolescentes** (ECA Digital, Lei 15.211/2025; decisões do líder de 30/12/2026): modo protegido no começo, senha dos pais, limite de tempo por dia, lembrete de pausa, a data de nascimento pedida na criação do jogo e a página para os pais no site. A regra mora em `docs/design/mecanicas/trava-dos-pais.md`; as tarefas, em `TODO.md`, itens D165 a D167. A data de nascimento é dado pessoal: feita a conta, o jogo guarda só a faixa de idade e apaga a data.
- **Classificação indicativa** (decisão do líder de 30/12/2026): 16 anos, com a nota dada por nós, pelo guia oficial do Ministério da Justiça, na demonstração e na versão completa. O risco apontado pelo parecer está em `docs/design/mecanicas/trava-dos-pais.md` §10.
- **Proteção de save/config/mapa/catálogo** (GW-18, GW-25): envelope binário, cifra autenticada, validador semântico, sem prometer "impossível editar".
- **Licenciamento** (GW-08): código AGPL-3.0-or-later com ressalva de uso offline; assets e lore com todos os direitos reservados; marcação REUSE/SPDX desde o primeiro commit.

---

## Fase 9: Beta

O teste em família substitui o beta fechado de usuários externos: três testadores da família jogam a missão de abertura em qualidade final, cada um sozinho e sem ajuda (decisão do líder de 07/12/2026, `docs/design/primeira-fatia-jogavel.md`). Feedback do Gus Dragon chega pelo bus (GW-07), nunca por canal de suporte comercial. Depois do teste em família e dos consertos, a missão de abertura vira a demonstração pública e grátis descrita na Fase 10 (decisão do líder de 23/12/2026).

**Documentação para o jogador:** `README` com a ressalva de uso offline (GW-08), changelog público por release (GW-23).

---

## Fase 10: Comunidade

Substitui o GTM comercial: sem preço, sem funil pago e sem ASO. O jogo é grátis sempre, em todo lugar, e o alcance vem da comunidade, da imprensa e do site, não da vitrine da loja. Continuam as release notes por versão (GW-23), a resposta a issue e o pipe de ideia do Gus Dragon (GW-07: absorver, ack automático, discutir viabilidade com o líder, postar resultado honesto, arquivar). Valem as decisões do líder de 23/12/2026, nas entradas "Dinheiro e lançamento", "Regras da casa e idade 14" e "Jurídico" de `docs/decisoes-do-lider.md`:

- **Duas portas, e só duas.** A Steam, para o jogador comum, e o download direto na página de versões do projeto, com o botão no site, para quem não quer loja nem conta. As duas saem no mesmo dia, com o mesmo jogo; a versão direta só não fala com a loja. A versão da Steam fala com a loja por uma ponte separada, um programa fora do jogo e do GlintFx que só existe no pacote da loja. Outra porta só entra depois da primeira versão completa, uma de cada vez.
- **Marca antes da página.** O pedido de registro da marca sai antes de a página da loja ir ao ar, com busca de nomes parecidos antes do pedido.
- **Página da loja.** Abre só depois que a missão de abertura for aceita pelos três testadores, no dia da demonstração, como página "em breve" e com capturas reais do jogo. Nela não entram: nome de jogo ou de personagem alheio, que também fica fora das conquistas e da divulgação; número de horas de campanha antes de haver cena jogável que o meça (GW-29, `C-15`); promessa de que o save é impossível de editar (GW-25). A loja proíbe endereço de fora e código para a câmera do celular no texto e nas imagens da página: o endereço do site e o de rede social vão só nos campos próprios da página, e o botão de doação nunca entra nela.
- **Demonstração.** Depois do teste em família e dos consertos, a missão de abertura sai como demonstração grátis, em português e em inglês, na página da loja e no download direto, sem partes cruéis ou inadequadas (decisão do líder de 30/12/2026). No dia dela, a página abre, o site ganha o botão de baixar e a imprensa é procurada pela primeira vez. Cada publicação pede o aval do líder (`DEPLOY_CHECKLIST.md`).
- **Público.** Dois públicos nomeados, nesta ordem: adolescentes e adultos que gostam de luta por turnos com cartas e de enigma de lógica, em especial quem programa; e pais e filhos de 14 anos ou mais que jogam juntos. A página nunca diz "para crianças". A mensagem central é uma só: aqui pensar vence força, e magia é código. O público não é a classificação: a do jogo é de 16 anos (decisão do líder de 30/12/2026), e quem tem menos joga no modo protegido até o responsável liberar o resto com uma senha (`docs/design/mecanicas/trava-dos-pais.md`).
- **O filho do líder.** Na divulgação ele aparece só nos créditos, pelo apelido (GW-16). Nenhuma peça usa a história de pai e filho como chamada: nada de foto, voz, idade, entrevista ou vídeo dele, na loja, no site, em rede social ou com jornalista. Uma frase do líder fica pronta para quando perguntarem.
- **Inteligência artificial.** O projeto diz primeiro e com clareza, num parágrafo curto e igual na loja, no site e no `README.md`: o que foi gerado, o que foi feito à mão por cima, que nada é gerado enquanto se joga e que o jogo é grátis e de código aberto. As imagens da página saem de capturas do jogo, não de ilustração gerada à parte.
- **Doação.** As regras do botão de doação e o destino do dinheiro estão na folha de custos (`docs/folha-de-custos.md`).
- **Divulgação.** Três canais até a versão completa, e só três: o site, que é a casa; a página da loja e as notícias dela; e uma publicação por marco em dois lugares, uma comunidade brasileira de quem faz jogos e uma comunidade internacional de jogos em Linux e de código aberto. A imprensa é procurada duas vezes, na demonstração e na versão completa, com uma página de material pronta: marca, cinco capturas, um parágrafo e fatos. A aposta a testar é que o primeiro público vem do mundo Linux e de código aberto. A medida é o tamanho da lista de interesse (quem marcou o jogo na loja para ser avisado) e o número de downloads da demonstração, lidos no painel da loja uma vez por mês; a meta numérica só é fixada depois do primeiro mês.
- **Conquistas na Steam.** O que a loja mostra das conquistas, como a porcentagem dos jogadores que tem cada uma, é da loja; o jogo em si nunca compara ninguém e não tem placar nem ranking entre jogadores (GW-29, `C-08`). Conquista falsificada na loja é aceita como em qualquer jogo sem servidor, e ninguém constrói defesa para isso. Como o envio começa em cada idade está em `docs/design/mecanicas/trava-dos-pais.md` §2.
- **Console portátil da loja.** O projeto não pede avaliação, não promete nada na página e não muda o jogo por causa disso nesta fase (GW-29, `C-10`). Se a loja avaliar por conta própria, o resultado fica como vier.

---

## Fase 11: Release 1.0

**Versionamento:** `vA.B.C.D`, mesma convenção do GlintFx (GW-23). Tag e release exigem aval explícito do líder no contexto, sempre (GW-23).

**Ordem dos portões do lançamento** (decisão do líder de 23/12/2026, entrada "Dinheiro e lançamento, itens 10 a 13"). Nenhum portão tem data, e cada um só abre quando o anterior fecha. Cada portão vira item da tabela de pendências (`TODO.md`), que é onde se acompanha o andamento.

1. As respostas do líder às revisões de 23/12/2026 e os itens jurídicos que ficaram abertos.
2. A folha de idade e o pedido de marca.
3. A missão de abertura aceita pelos três testadores.
4. O cadastro na loja e a taxa.
5. No mesmo dia: a página "em breve", a demonstração, o site no ar e o botão de doação.
6. O conteúdo completo nos dois idiomas (GW-29, `C-09`).
7. A versão completa, com o aval do líder.

Detalhe completo do checklist de release irreversível em `DEPLOY_CHECKLIST.md`; o custo de cada portão está em `docs/folha-de-custos.md`.

---

## Fase 12: Pós-Lançamento

Estabilização por bug reportado (via bus com Gus Dragon ou issue pública), sem hypercare de produção porque não há serviço rodando. Planejamento do próximo `A.B` com o líder. Auditoria periódica conforme `AUDITORIAS.md`.

---

## Anti-padrões que este pipeline recusa

1. Escrever camada `present/` antes do GlintFx existir (GW-06, GW-27).
2. Dublê de plataforma: mock, stub ou `#ifdef` fingindo o GlintFx (GW-05).
3. Meta numérica de cobertura de teste (GW-19).
4. Prometer "impossível editar" em comunicação pública (GW-25).
5. Aplicar pipeline comercial (GTM pago, mobile store) a um jogo FOSS single-player sem esses domínios. A proteção de crianças e de dado pessoal não é um deles: está na Fase 8.
6. Tirar um C-level de assunto que é dele por presunção de agente: o porte é o máximo, com a constelação inteira disponível; entra o C-level cujo assunto aparece e, na dúvida, entra (GW-10; `ORG.md`, seções 2 e 4).
