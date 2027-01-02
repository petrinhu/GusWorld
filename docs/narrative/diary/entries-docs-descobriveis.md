# Diário: Docs Descobríveis

> **Status:** Canônico (Bloco H, doc 2 de 2 de catálogo de entries). Revisão 2 (2026-05-16, pós-aprovação).
>
> **Escopo:** catálogo de **docs físicos coletáveis pelo Gus durante a campanha**. Cobre integralmente os **23 documentos canônicos em [[in-world-docs]]** (Bloco G: docs 1-15; Bloco H viralizado: docs 16-23). **Aprovação 2026-05-16:** todas as 8 propostas autorais DD-016 a DD-023 foram aprovadas pelo criador supremo e gravadas como canônicas em [[in-world-docs]] §Doc 16-23. PROPOSTA-DD-### renomeado para DD-### canônico.
>
> **Trigger:** **pickup explícito**; player interage com objeto físico no mundo (carta, diário, memorando, transcrição, pichação, placa). Doc inteiro vai pro Diário em subseção "Lore" depois de coletado. Re-leitura permanente. Knowledge sobe por leitura inicial **e** por correlação entre docs (cross-link in-Diário).
>
> **Cross-ref imutáveis:** [[in-world-docs]] (base canônica), [[lore-bible]] §3 + §6 + §8 + §13, [[foreshadowing]] (cross-link denso), [[CHARS]], [[environments/_INDEX]], [[timeline]].

---

## Princípio

Os docs descobríveis são **objetos físicos no mundo**, não pop-ups expositivos. Cada um existe em local específico ([[environments/_INDEX]]), requer interação ativa do player para coletar, e entra integral ou fragmentado no Diário do Gus dependendo da extensão.

Docs curtos (até ~80 palavras): aparecem integrais no momento do pickup. Player relê quando quiser.

Docs longos (>80 palavras): aparecem **fragmentados no pickup** (1-3 trechos representativos) e ganham forma **integral** quando Gus correlaciona com outro doc (Knowledge média) ou completa sub-quest (Knowledge alta). Mecânica: a página do Diário tem placeholder visível "fragmento descoberto, completar via cross-reading"; quando o critério é atingido, o doc aparece integral numa página nova do caderno escolar desenhado, sem animação (decisão do líder de 26/12/2026, `docs/decisoes-do-lider.md`, entradas das 09:06 e 09:07 de 26/12/2026; [[ui-spec]] §1.2). Visual híbrido (caderno escolar desenhado + texto limpo), decidido em Bloco H, com o livro no caderno pela decisão do líder de 26/12/2026.

Docs em outras linguagens (Asmódico, C-Arcane, Óxido, cripto-glifo Era 1): texto **criptado** até Gus aprender a linguagem suficiente. Companions específicos (Bento para Asmódico, Iara para Óxido) podem decifrar parcial ou total quando estão na party. Cripto-glifos Era 1 exigem Bento + Gus combinados; gate Ouro adiciona Anciã Mariana para Era 1 profunda.

Tom autoral por origem:

- **Docs Sterling Corp:** corporativo asseptic propagandístico. Eufemismo é regra. "Cidadão Não-Definido", "comportamentos emergentes inesperados", "reabsorção" em vez de "extermínio". Quem lê Sterling vê o que o autor não quer admitir.
- **Docs Era 1 (Neo-Sylvania):** tom formal arcaico, mas **funcional**, não místico. Engenheiros falando de problemas técnicos com vocabulário do seu tempo. Sem misticismo decorativo. Pillar 2.
- **Docs Era 2:** pragmatismo cooperativo, código aberto, vocabulário técnico moderno acessível. Tomo da Pilha Sobrecarregada é o exemplo-âncora.
- **Docs pessoais (Inácia, Davi, Padrinho Tiago):** voz humana contida. Pillar 4. Emoção sem espetáculo.
- **Docs Underground:** compilação técnica + tom subversivo discreto. Não pregação; preservação.
- **Docs Cult Mirage:** publicidade barroca; metáfora sensorial densa; cláusulas técnicas escondidas em letra miúda.

---

## Catálogo principal: 15 docs canônicos de [[in-world-docs]]

| ID | Título canônico | Era | Onde encontra (setting / landmark) | Trigger | Gate | Knowledge contribuição | Cross-ref F### | Path canônico |
|---|---|---|---|---|---|---|---|---|
| **DD-001** | *Tratado sobre a Supremacia do Script* (fragmento + integral) | Era 3 | Terminal público átrio externo Cúpula Sterling (fragmento, ato 3); Cúpula interior (integral, late ato 3) | Pickup terminal público + cross-reading integral | n/a (frag) / Knowledge média (cross com docs 5, 8, 14 = integral) | +3 Lore-Sterling, +2 Lore-Era3 | F030, F035 | [[in-world-docs]] §Doc 1 (linhas 23-53) |
| **DD-002** | Carta nunca enviada de Inácia Berenger | Era 3 | Caixa de zinco atrás de painel solto, apartamento Berenger, Periferia Industrial | Pickup sidequest arco Cauã (interagir com Inácia + favor: consertar terminal antigo) | n/a | +2 Lore-Companion-Cauã, +2 Lore-Era3 (FIR) | F074 | [[in-world-docs]] §Doc 2 (linhas 56-89) |
| **DD-003** | Diário pessoal de Atelaiá Chevalier (fragmento) | Era 2 | Arca de cedro, biblioteca privada Mestre-Hierofante Velhusto, Catedral Principal Neo-Sylvania | Bento entrega no sub-beat Sho arco Bento | n/a | +3 Lore-Era1 (Patch-Zero pré-histórico), +1 Lore-Companion-Bento | F055, F070 | [[in-world-docs]] §Doc 3 (linhas 92-127) |
| **DD-004** | *Manifesto da Atualização Sensorial* (panfleto + versão decifrada) | Era 3 | Terminais públicos Setor Mirage (panfleto público); versão decifrada via Óxido alta na arco Iara | Pickup terminal + decifragem Iara | Knowledge média (decifragem) | +2 Lore-Cult, +2 Lore-Sterling | F037 | [[in-world-docs]] §Doc 4 (linhas 130-173) |
| **DD-005** | Relatório técnico Apex-Data (audit interno, anônimo) | Era 3 | Servidor analógico, Zona do Silêncio (entrega Underground via Linda) | Linda entrega nos dois ramos do branching arco Linda #4: alertar Cidades-Gêmeas, durante o arco; sigilo, no Retorno do arco (aliança formal) | Knowledge média + branching arco Linda | +3 Lore-Sterling, +2 Lore-Era3 | F036 | [[in-world-docs]] §Doc 5 (linhas 178-225) |
| **DD-006** | Carta cifrada de Padrinho Tiago para Linda | Era 3 | Envelope selado que a Linda leva na jaqueta desde a Noite Calada de -1 (companion intrínseco) | Decifragem via terminal Óxido específico Zona do Silêncio | Knowledge média (decifragem Óxido) | +2 Lore-Companion-Linda, +1 Lore-Underground | (sem F### dedicado; suporte arco Linda) | [[in-world-docs]] §Doc 6 (linhas 228-261) |
| **DD-007** | *Fragmentos do Antigo Diário da Selve* (Soraia Vanderbist) | Era 2 (transcrição) / oral antigo | Baú lacrado, cabana Anciã Mariana, Pelicano Branco | Jaci entrega no sub-beat Sho arco Jaci, Mariana autoriza | n/a | +3 Lore-Era1, +2 Lore-Selve, +1 Lore-Companion-Jaci | F058 (paralelo) | [[in-world-docs]] §Doc 7 (linhas 266-303) |
| **DD-008** | Memorando interno FIR (instruções Vorto → Dante) | Era 3 | Terminal pessoal de Dante, Oficina Alencar Periferia | Branching #5 = redenção forçada Dante OU Knowledge alta sub-quest pós-reveal | Ouro (sub-quest) OU pós-reveal canônico | +3 Lore-Sterling-FIR, +3 Lore-Companion-Dante | F025 (plant central) | [[in-world-docs]] §Doc 8 (linhas 309-353) |
| **DD-009** | Diário pessoal de Davi Berenger (queimado, parcial) | Era 3 | Caixa de zinco, apartamento Berenger (mesma do DD-002) | Pickup com DD-002 | Knowledge baixa (texto fragmentado mas legível) | +2 Lore-Companion-Cauã, +1 Lore-Era3 | F074 (suporte) | [[in-world-docs]] §Doc 9 (linhas 356-388) |
| **DD-010** | *Sobre o Comportamento Emergente dos Padrões Fechados* (Verônica Atelaiá) | Era 2 | Biblioteca pública Núcleo Metropolitano (seção restrita "Lógica Aplicada") | Pickup livre em pausa entre arcos | Knowledge baixa (acesso livre) | +3 Lore-Era2, +2 Lore-Patch-Zero | F056 (plant central) | [[in-world-docs]] §Doc 10 (linhas 392-443) |
| **DD-011** | Pichações de Polis-Vermelha (transcrição Underground) | Era 3 | Sala interna Underground (Linda entrega ao Gus) | Branching #4 = alertar Cidades-Gêmeas + posse DD-005 + DD-007 | **Ouro** | +3 Lore-Polis-Vermelha, +2 Lore-Patch-Zero, +1 Lore-Endings | F057 | [[in-world-docs]] §Doc 11 (linhas 446-485) |
| **DD-012** | Anúncio Sterling Corp Voice (transcrição holográfica) | Era 3 | Qualquer poste Setor Mirage; Gus captura via óculos táticos | Captura automática 1ª passada Setor Mirage | Knowledge baixa | +1 Lore-Sterling, +1 Lore-Cult | F037, F039, F042 | [[in-world-docs]] §Doc 12 (linhas 489-523) |
| **DD-013** | Bilhete final de Davi Berenger | Era 3 | Cofre de armário escolar de Davi, escola técnica popular Periferia | Inácia entrega: Knowledge alta + sidequest "favor pequeno" + decisão de mostrar a Cauã foi positiva | **Ouro** | +3 Lore-Era3 (FIR), +3 Lore-Companion-Cauã, +1 Lore-Endings | (suporte DD-002 + DD-009) | [[in-world-docs]] §Doc 13 (linhas 527-562) |
| **DD-014** | Comunicação interna Penedo-Locke (Departamento de Contenção) | Era 3 | Servidor Cúpula Sterling, recuperado em incursão ato 3 | Pickup ato 3 (incursão) | Knowledge média | +3 Lore-Sterling, +2 Lore-Patch-Zero | F038, F050 | [[in-world-docs]] §Doc 14 (linhas 567-625) |
| **DD-015** | *Coordenadas* (cripto-glifo Neo-Sylvania) | Era 1 | Altar central, Catedral perdida (Selve), embaixo de tampa de latão | Branching arco Bento concluiu expedição conjunta com sucesso + Knowledge total de 75% ou mais | **Ouro** | +3 Lore-Era1, +2 Lore-Endings | F054, F064 | [[in-world-docs]] §Doc 15 (linhas 629-669) |

---

## Catálogo de docs viralizados: 8 docs canônicos novos (DD-016 a DD-023)

**Status (2026-05-16):** todas as 8 propostas autorais aprovadas pelo criador supremo e gravadas como canônicas em [[in-world-docs]]. PROPOSTA-DD-### renomeado para DD-### canônico. Plants gerados marcados GRAVADO em [[foreshadowing]]. Selecionados originalmente com critério explícito (ver "Princípios de seleção" abaixo).

### DD-016: Caderno técnico de Salviano Alencar (parcial)

**STATUS:** APROVADA (2026-05-16): viralizada como DD-016 canônico em [[in-world-docs]] §Documento 16. Plant agora GRAVADO.

- **Tipo:** caderno de campo, papel pardo, ~30 páginas; ~12 sobreviventes (resto perdido na liquidação Sterling-FIR -8).
- **Autor:** **Salviano Alencar** (pai morto de [[characters/dante-grid|Dante]]; cooperativa de mecânica justa).
- **Data:** ano -10 a -8 (últimas anotações).
- **Onde encontra:** prateleira alta no Galpão Cooperativo abandonado, Periferia Industrial. Escondido por trás de pilha de caixas vazias. O Padim Tércio Almagre menciona vagamente em diálogo casual ("o caderno do Salviano tinha mais coisa do que ele dizia"); pista ambient.
- **Trigger:** pickup em sub-quest do arco Dante. Acessível em qualquer momento pós-recrutamento Dante; obrigatório para Knowledge alta linha Periferia.
- **Gate:** Knowledge média (interagir com prateleira alta requer o Tavus-Drive com três lugares abertos; `docs/design/pillars.md`, Pillar 3).
- **Knowledge contribuição:** +3 Lore-Periferia (legado Alencar), +2 Lore-Era3 (FIR predatória), +1 Lore-Companion-Dante.
- **Cross-link Bloco I:** **F019** (placa "ALENCAR & FILHOS"), **F020** (moldura vazia), **F021** (caixa zinco Edilma), **F022** (Padim Tércio Almagre acolheu Dante aos 9).
- **Conteúdo amostral (fragmento ato 2):**
  ```
  [página 7, fragmento]
  ... e o Almagre veio aqui hoje, disse que tava vendo encrenca
  no fluxo de caixa da Federação. Concordei. A oferta deles de
  comprar a cooperativa era 18% abaixo do valor justo. Eu disse
  que não. Recusa registrada por escrito como obriga o estatuto.

  [página 19, fragmento]
  ... Dante terminou o segundo motor sozinho hoje. Tem 7 anos.
  Já solda melhor que metade dos meus aprendizes adultos. A
  Edilma viu e ficou em silêncio um minuto. Depois disse: 'ele
  é do pai. tem que ser do pai mesmo. não deixa pra outro.'

  [página 22, última anotação legível]
  ... Vorto veio. Sorriu pra Edilma. Apertou a mão do Dante
  como se fosse adulto. Ofereceu 'auxílio técnico FIR para
  recuperação da cooperativa'. Recusei na hora. Dante perguntou
  por que. Eu disse: 'porque quem oferece socorro quando você
  ainda não pediu, ele já te deve algum favor que você não
  conhece.' Dante não entendeu. Vai entender depois.
  ```
- **Função:** humaniza Salviano (era pai presente, era técnico competente, viu Vorto chegando antes de morrer); reforça a tese de que Dante **viu** Vorto pelos olhos do pai antes de aceitar; substrato emocional pro reveal F026 (aliciamento começou no funeral). Sub-quest culmina em momento opcional de mostrar trecho relevante a Dante (cena emocional contida, Pillar 4; sem alavancagem de stats, só textura).

### DD-017: Diário de campo de Bartolo Penkin (anotações QA Apex-Data)

**STATUS:** APROVADA (2026-05-16): viralizada como DD-017 canônico em [[in-world-docs]] §Documento 17. Plant agora GRAVADO.

- **Tipo:** caderno técnico padrão Apex-Data Systems (capa rígida, papel pautado em quadrículas Engenharia). ~80 páginas escritas; legível.
- **Autor:** **Bartolo Penkin** (engenheiro QA sênior Apex-Data; vazou audit doc 5 em -16, manteve perfil baixo por 4 anos, desapareceu em -12).
- **Data:** ano -18 a -16.
- **Onde encontra:** porão da casa antiga dos Penkin, Periferia Industrial. Casa atualmente habitada por **Mateus Penkin** (sobrinho, fofoqueiro; NPC canônico em [[environments/06-periferia]]). Mateus permite acesso ao porão se Gus traz item específico (favor: peça de hardware Era 2 raro, recuperável em sub-quest cruzada Underground).
- **Trigger:** sub-quest sequencial pós-coleta de DD-005 (relatório audit). Mateus comenta "o tio escreveu coisa que ele não vazou" se Gus mostra que tem o audit.
- **Gate:** Knowledge média (favor sub-quest); Knowledge alta destrava nota final marginal.
- **Knowledge contribuição:** +3 Lore-Sterling (history pré-monopólio), +2 Lore-Underground (Bartolo era próximo de Padrinho Tiago via comunidade), +1 Lore-Companion-Linda.
- **Cross-link Bloco I:** **F036** (audit Apex-Data, autor identificado), **F074** (caixa zinco - mesmo modelo Penkin/Berenger/Alencar = preservação Era 2 padronizada).
- **Conteúdo amostral (fragmento):**
  ```
  [página 34, fragmento]
  ... Loke desceu pessoalmente do escritório executivo hoje.
  Olhou os terminais QA por 20 minutos sem falar. Foi embora
  sem cumprimentar ninguém. Três horas depois o Coordenador de
  Equipe pediu pra retirarmos da fila os tickets relativos ao
  INTERPRETADOR-A. Disse: 'questão estratégica acima do nível
  técnico'. Marquei a frase no caderno porque essa frase é
  exatamente o oposto de tudo que esse departamento sempre fez.

  [página 78, penúltima entrada]
  ... A engenharia tem um juramento antigo: você não deixa o
  hardware mentir pelo software. Hoje eu vi a empresa toda
  fazer o oposto disso. Vou registrar formalmente o audit ainda
  essa semana. Se nada acontecer no canal oficial em 30 dias,
  vazo pro Tiago. Ele saberá pra onde encaminhar.

  [página 80, última entrada, letra apressada]
  Tiago, se essa página chegou em você de outra mão:
  o audit já tá na sua caixa.
  Cuida do que sobrar de mim na cooperativa.
  E cuida da Linda quando ela tiver idade.
  Você sabe quem ela é.
                                                    Bart.
  ```
- **Função:** atribui retroativamente o doc 5 a Bartolo Penkin (canon, lore-bible §13 já confirma hipótese; esta proposta consolida como certo via doc físico); humaniza Bartolo (não é só nome em rodapé); estabelece **vínculo prévio entre Tiago e Bartolo** (compatível com lore: Padrinho Tiago era conhecido de Bartolo, doc 5 menciona); foreshadow "cuida da Linda" antes do canônico DD-006 ser lido (Knowledge alta retroativa permite player conectar).

### DD-018: Folheto do Tomo da Pilha Sobrecarregada (edição Era 2 -98)

**STATUS:** APROVADA (2026-05-16): viralizada como DD-018 canônico em [[in-world-docs]] §Documento 18. Plant agora GRAVADO.

- **Tipo:** folheto impresso em papel simples, dobrado em 4. Carimbo da Universidade Pública. ~40 linhas.
- **Autor:** **Lin Tórun** (uma dos 4 engenheiros da equipe original da Primeira Compilação, -150; aqui já idoso, ~73 anos).
- **Data:** ano -98 (o folheto comemora "meio século da primeira linha", e a conta não fecha com a placa de -150: o Lin Tórun, que estava lá, conta a partir de outra data e não diz qual; aniversário simbólico da Pilha Sobrecarregada).
- **Onde encontra:** sebo aberto na Praça do Compilador, Periferia Industrial. Encartado dentro de um exemplar antigo do Tomo (edição com capa azul desbotada).
- **Trigger:** pickup livre durante 1ª visita à Praça (ato 1 ou ato 2 médio). Vendedor (NPC ambient) diz: "leva o folheto também, é grátis. ninguém leva mais."
- **Gate:** n/a (livre).
- **Knowledge contribuição:** +2 Lore-Era2, +1 Lore-Tradições, +1 Lore-Periferia.
- **Cross-link Bloco I:** **F067** (placa "À primeira linha que compilou"), **F068** (Tomo aberto no sebo).
- **Conteúdo integral:**
  ```
  AOS QUE COMPILARÃO DEPOIS DE NÓS

  Comemora-se este ano meio século da primeira linha. A Rosaria
  morreu em -107. O Henrique morreu em -103. A Marcela ainda
  trabalha, agora numa oficina perto do Núcleo, embora pouca
  gente saiba.

  Eu escrevo o que aprendi nos cinquenta anos. Três coisas.

  Primeira: ninguém compila sozinho. A primeira linha tinha
  quatro nomes na placa. Tinha trinta nomes que não couberam
  na placa. Tinha trezentos nomes que ninguém escreveu. Quem
  ler isso, escreva o nome de quem ajudou. A pilha continua
  enquanto a gente lembra.

  Segunda: o hardware merece respeito. Quem manda no script
  manda no que vai durar uma execução. Quem manda no hardware
  manda no que vai durar uma geração. Compila com calma.
  Otimiza com humildade. Não engana o ferro.

  Terceira: o conhecimento é o único bem que se multiplica
  quando se reparte. Tudo que aprendi tá no Tomo. Tudo que
  aprenderem, coloquem no Tomo também. Senão a primeira linha
  foi inútil.

  Sigam compilando bem.
                                            Lin Tórun
                                            -98
  ```
- **Função:** fundamenta tom Era 2 (cooperativo, código aberto, comunidade técnica) em voz humana específica; serve como **contraste explícito** ao tom corporativo Sterling Corp (DD-001, DD-012); última frase "compilando bem" reforça cumprimento "Compila bem" canon ([[lore-bible]] §11.4); cria substrato afetivo para o Gus (que lê isso aos 11 e absorve a tese antes de saber argumentar contra DRE). Linha "não engana o ferro" é eco direto do que vai aparecer no doc 1 invertido.

### DD-019: Caderneta de saudações de Gargi Vance (lista de receitas + bilhetes do Pyotor)

> **Fogão, forno e faca: só com um adulto.** Aviso no alto de cada receita da caderneta que usa fogo ou faca (regra de 01/01/2027, 22:27).
> *EN:* Stove, oven, and knives: only with a grown-up.

**STATUS:** APROVADA (2026-05-16): viralizada como DD-019 canônico em [[in-world-docs]] §Documento 19. Plant agora GRAVADO.

- **Tipo:** caderneta de cozinha barata, capa de oleado florido, ~50 páginas; receitas escritas à mão. Entre páginas, 4 bilhetes dobrados do Pyotor (cartas raras canônicas do pai itinerante).
- **Autor:** **Gargi Vance** (mãe do Gus), receitas; **Pyotor Vance** (pai itinerante, médico-cyber em rotação fronteira-Selve), bilhetes.
- **Data:** ano -8 a presente (receitas acumuladas); bilhetes em -7, -4, -2, -0.5.
- **Onde encontra:** gaveta da cozinha do apartamento Vance. Acessível desde o início; Gus precisa ter feito mecânica do save base canônica pelo menos 3 vezes (volta pra casa 3x) para o jogo "destrava" a interação com a caderneta (subtexto: a cumplicidade com a mãe vira hábito, hábito leva à descoberta).
- **Trigger:** mecânica de save base + 3 retornos.
- **Gate:** Knowledge baixa (sem prereq formal; só requer hábito de voltar pra casa).
- **Knowledge contribuição:** +2 Lore-Mãe (safe base canônica), +1 Lore-Voice, +1 Lore-Era2 (receitas herdadas).
- **Cross-link Bloco I:** (sem F### direto; estabelece **substrato emocional ofuscado** característico Gargi, [[lore-bible]] §14.)
- **Conteúdo amostral:**
  ```
  [primeira página]
  Pão-de-bit com canela
    farinha 2 xíc
    fermento 1 colher
    canela na ponta da faca, ele gosta
    cuidado pra não passar, ele percebe

  Café-de-neurônio pra ele estudar
    café 2 colheres
    canela na ponta da faca
    gengibre raspado pouquinho
    SEM açúcar (ele acha que açúcar é debug com 'console.log')

  [página meio do caderno, receita interrompida pela metade,
   bilhete dobrado encartado:]

  Gargi.
  Faço 6 meses na rotação do Caracará-Cinza ainda. O plantão
  da noite tá pesado mas o pessoal aqui é bom.
  O Gus tá com a Matriz nova?
  Tira foto do aparelho dele e me manda pelo correio postal,
  o digital eles abrem aqui.
                                              P.

  [outra página]
  Caldo-de-folha-fractal (pra febre, Mariana ensinou)
    NUNCA mais que uma folha por ramificação. Respeito.
    água fervendo lenta
    folha cortada com a faca de cabo de madeira só
    sal grosso no fim
    serve quente
    SE der febre alta de novo, hospital. ponto.

  [último bilhete, mais recente, encartado nas últimas páginas]
  Gargi, Gus.
  Tô voltando em outubro. Promessa firme dessa vez. Não fala
  pra ele ainda, não quero que ele crie expectativa errada
  caso o turno mude.
  Cheiro a fio queimado e a saudade. Vai passar.
                                              P.
  ```
- **Função:** materializa a **safe base canônica** Gargi (Pillar 4, ofuscada deliberadamente, [[lore-bible]] §14); humaniza Pyotor (presente em ausência via cartas raras); bilhete final ("voltando em outubro"): a primeira volta do Pyotor às claras é em outubro e aparece só no Retorno pós-clímax; receita "caldo-de-folha-fractal" cria ponte entre Gargi (cidade) e Mariana (Pelicano Branco), Gargi **conhece Mariana** ou tem rede oral indireta, lore-fundo.

### DD-020: Relatório de plantio de Solano Vanderbist (cartilha agro Pelicano Branco)

**STATUS:** APROVADA (2026-05-16): viralizada como DD-020 canônico em [[in-world-docs]] §Documento 20. Plant agora GRAVADO.

- **Tipo:** cartilha agrícola feita à mão, papel reciclado, ~25 páginas com esquemas botânicos + cálculos de sequências recorrentes.
- **Autor:** **Solano Vanderbist** (pai morto de Jaci; morto em -8 junto com Lia no surto silencioso).
- **Data:** ano -10 a -8 (últimas semanas).
- **Onde encontra:** quarto preservado de Solano e Lia na cabana da Anciã Mariana, Pelicano Branco. Mariana abre o quarto se Jaci pede (sub-beat Sho arco Jaci ou pós-arco Jaci).
- **Trigger:** sub-quest pós-recrutamento Jaci. Jaci pode ou não querer entrar (escolha narrativa contida). Se Jaci entra com o Gus, há cena curta (3 falas dela, sem espetáculo).
- **Gate:** Knowledge média (sub-quest emocional).
- **Knowledge contribuição:** +3 Lore-Pelicano-Branco, +2 Lore-Companion-Jaci, +2 Lore-Era3 (Sterling como vetor experimental), +1 Lore-Endings.
- **Cross-link Bloco I:** (suporte ao plant **timeline -8 surto Pelicano Branco**; reforço lore-bible §13 linha "vetor experimental Sterling - causa real no nível Ouro de Knowledge".)
- **Conteúdo amostral:**
  ```
  [introdução]
  Pra Jaci, quando souber ler.
  Plantar é matemática que respeita o vento.

  [página 4]
  Eucalipto-fractal: ramifica em padrão numérico recorrente limpo até a 7ª
  iteração. A partir da 8ª começa a ramificar fora do padrão.
  Hipótese da Mãe Soraia (in memoriam): a 8ª é onde a planta
  pergunta. A 9ª é onde a planta decide.

  [página 17]
  Semana passada o ribeirão do leste apareceu meio cinza no
  raso. A Lia perguntou pra Mariana. Mariana disse que ia
  consultar. Não voltou ainda com a resposta.
  Plantei a fileira do feijão com 1 metro de afastamento extra
  do leito, por precaução. Se a Mariana falar pra voltar, eu
  volto.

  [página 22, letra mais firme, penúltima entrada]
  Não é doença velha. É doença nova com cara de velha. Já
  perdi cinco fileiras em três dias. A Lia tá tossindo. Eu
  estou bem. Vou levar a Jaci pra dormir com a Mariana hoje
  no caso.

  [última entrada, lápis, letra trêmula]
  Pra quem ler:
  o experimento não veio da floresta.
  veio de cima.
  contem pra Jaci quando ela puder ouvir.
                                              Sol.
  ```
- **Função:** consolida lore-bible §13 linha -8 (surto Pelicano Branco = vetor experimental Sterling); humaniza Solano e Lia (Solano era pai presente, técnico cuidadoso); última frase "veio de cima" é foreshadow direto da estação retransmissora drone Sterling (F047, [[environments/08-selve-profunda]]); cria substrato emocional pro arco Jaci sem expô-la a monólogo (ela lê com o Gus, não comenta, sai do quarto, retoma trabalho).

### DD-021: Manifesto interno Octantes de Reabsorção (treinamento operacional)

**STATUS:** APROVADA (2026-05-16): viralizada como DD-021 canônico em [[in-world-docs]] §Documento 21. Plant agora GRAVADO.

- **Tipo:** manual de treinamento Sterling Corp, encadernado em capa preta com logo prata Sterling Sigma. ~12 páginas; tom corporativo asseptic militarizado.
- **Autor:** Departamento de Contenção Sterling Corp (sem assinatura individual; aprovação Diretora Octávia Penedo).
- **Data:** ano -1.
- **Onde encontra:** vestiário Octante na incursão ato 3 (Cúpula Sterling). Pickup opcional; jogador atento pega antes de entrar na sala de holograma em que a Diretora Penedo tenta, sem combate, convencer o Gus a voltar; ela nunca aparece em pessoa.
- **Trigger:** ato 3, exploração lateral durante incursão.
- **Gate:** Knowledge média (acesso ao vestiário requer chave Óxido).
- **Knowledge contribuição:** +3 Lore-Sterling (operações militares), +2 Lore-Patch-Zero (contexto contenção).
- **Cross-link Bloco I:** **F038** (Sterling sabia há 3 meses), **F050** (Sterling beirando admissão).
- **Conteúdo amostral:**
  ```
  MANUAL OPERACIONAL: UNIDADES DE REABSORÇÃO
  Classificação: RESTRITO (pessoal autorizado)
  Aprovação: Diretora Octávia Penedo, Departamento de Contenção

  [Capítulo 1: Nomenclatura]
  A unidade não captura. A unidade reabsorve.
  Captura implica entidade a ser preservada.
  Reabsorção implica integração no sistema operacional vigente.

  Quando questionados publicamente, operadores responderão:
  'a Sterling Corp realiza monitoramento contínuo de
  comportamentos emergentes inesperados em sistemas urbanos
  e naturais, sem necessidade de mobilização operacional.'

  Sob nenhuma circunstância confirme a existência de:
    (a) o programa Octante;
    (b) a sub-amostra K-7;
    (c) o evento de -0.25 do calendário corporativo.

  [Capítulo 4: Protocolo de falha]
  Em caso de reabsorção fracassada do alvo:
  1. Operador é retirado de campo em até 12h.
  2. Equipamento é incinerado em até 24h.
  3. Memória residual do operador é submetida a sessão de
     'reorientação narrativa' em até 72h.
  4. Em casos de exposição prolongada (>20 minutos com alvo
     em fase comunicativa), operador é transferido a
     Heliópolis-Nova para 'desenvolvimento de carreira em
     ambiente mais estável'.

  Operadores que apresentem após sessão de reorientação:
   - perda parcial de afeto pelos colegas
   - confusão entre memória pessoal e memória corporativa
   - sensação de 'já ter dito isso antes em outro lugar'
  devem reportar imediatamente ao supervisor de turno.

  [última página]
  Lembre-se: a empresa é o seu lar.
  O lar interpreta sobre você. Você executa.
                                            (sem assinatura)
  ```
- **Função:** confirma operacionalmente o eufemismo "transferido pra Heliópolis-Nova" canônico ([[lore-bible]] §11.5 tabu); cria horror corporativo sutil (reorientação narrativa = lavagem de memória institucionalizada); reforça que **Sterling sabe mais do que admite publicamente** sobre Patch-Zero; subtexto: "perda de afeto pelos colegas" descreve o que aconteceu com o Dante (paralelo retroativo Knowledge alta).

### DD-022: Tábua de ofícios da Catedral Menor de São Vargas (placa de mármore quebrada)

**STATUS:** APROVADA (2026-05-16): viralizada como DD-022 canônico em [[in-world-docs]] §Documento 22. Plant agora GRAVADO.

- **Tipo:** placa de mármore branco quebrada em 3 pedaços; inscrição parcialmente legível. Era 2 final / pré-saque.
- **Autor:** Ordem Recursiva (institucional); mestres listados: **Ardenia Falke** + **Cândido Rui** + outros 7 nomes ilegíveis.
- **Data:** ano -10 (placa de inauguração reformada); pedaços recuperados em -3 após saque Sterling.
- **Onde encontra:** ruínas da Catedral Menor de São Vargas (sub-área visitável do setting Catedrais Neo-Sylvania, ato 2 arco Bento). Pedaços espalhados pelo chão sob entulho.
- **Trigger:** quebra-cabeça de remontagem (puzzle visual; reúne 3 pedaços).
- **Gate:** Knowledge baixa (puzzle simples); Knowledge alta destrava nota lateral.
- **Knowledge contribuição:** +2 Lore-Era3 (Sterling saqueador), +1 Lore-Ordem-Recursiva, +1 Lore-Companion-Bento.
- **Cross-link Bloco I:** **F041** (Catedral São Vargas saqueada -3, Ardenia + Cândido desaparecidos), **F071** (cronômetro Ardenia intacto vitrine Velhusto).
- **Conteúdo (remontado):**
  ```
  CATEDRAL MENOR DE SÃO VARGAS
  Inaugurada novamente no ano [-10]
  após restauração comunitária

  Mestres oficiantes:
    Ardenia Falke (Mestra de Cinética Ressonante)
    Cândido Rui (Mestre de Engrenagem Litúrgica)
    [7 nomes em letras menores, ilegíveis pelo dano]

  Em honra à Selagem Asmódica de -78
  Em honra à Pilha que nos legou esta Catedral
  Em honra ao silêncio que nos guarda

  "A engrenagem te guie."

  [margem lateral, gravação fina, legível só com Knowledge alta:]
  Em -3, Sterling Corp ocupou esta Catedral durante 4 dias.
  Os Mestres Ardenia e Cândido permaneceram dentro.
  A Catedral foi devolvida vazia.
  Os mestres não.

  Bento Chevalier, em -2.
  ```
- **Função:** confirma lore-bible §13 linha -3 (Sterling Corp saqueou Catedral, Ardenia + Cândido desaparecidos); a **gravação marginal feita por Bento aos 12 anos** (2 anos antes do jogo) é micro-ato canônico do Bento de preservar memória institucional, substrato silencioso da maturidade contida; conecta visualmente com F071 (cronômetro Ardenia intacto na vitrine de Velhusto, "ela está adiantada de nós em algum lugar"); convida player a perguntar onde estão os 7 nomes ilegíveis (sem resposta em G1; sequel hook).

### DD-023: Fragmento de placa de pedra ("Águas-de-Espelho"), Era 1 isolada

**STATUS:** APROVADA (2026-05-16): viralizada como DD-023 canônico em [[in-world-docs]] §Documento 23. Plant agora GRAVADO.

- **Tipo:** fragmento de placa de pedra cripto-glífica, ~25 cm. Inscrição parcial.
- **Autor:** anônimo Neo-Sylvania (mesma linhagem da Catedral-Mãe; provavelmente engenheiro topógrafo).
- **Data:** estimativa carbônica ~-750 (período de lacração).
- **Onde encontra:** Selve Profunda, próximo ao rio que **um dia foi chamado Águas-de-Espelho** (referência geográfica em DD-015). Atualmente: leito seco. Fragmento meio enterrado, encontrado por exploração ambiental.
- **Trigger:** pickup ambient, Selve Profunda. Não obrigatório; player atento detecta pelo brilho residual cripto-glífico noturno.
- **Gate:** Knowledge alta (decifragem requer Bento + Gus + Anciã Mariana consultora).
- **Knowledge contribuição:** +2 Lore-Era1, +1 Lore-Selve, +1 Lore-Endings.
- **Cross-link Bloco I:** **F054** (cripto-glifos "limite que escolheu falar"), **F064** (herança de ideia Neo-Sylvania → Verônica → Gus, doc 15 Ouro).
- **Conteúdo (decifrado):**
  ```
  ÁGUAS-DE-ESPELHO PASSA AQUI

  Marco do topógrafo Olméa, ciclo da segunda lua de [ilegível].

  Quem ler isto, saiba: o rio escolhe seu caminho conforme
  a Selve respira. Há setenta ciclos o rio passou pela
  Catedral-Mãe. Há cinquenta ciclos passou por leste. Há
  dezessete ciclos virou ao norte e secou aqui.

  A Selve faz isso com tudo que tenta marcar nela com pedra.
  Mesmo a pedra vai mudar de lugar.

  Que os engenheiros do depois lembrem disto antes de gravar
  qualquer coisa em si mesmos.

                                              Olméa, topógrafo
  ```
- **Função:** doc Era 1 que aparece **sem ser sobre a Catedral diretamente**; reforça que Neo-Sylvania tinha **vida cotidiana técnica** (topógrafo, marcação de rio, ciclos de mudança), não era só "civilização mítica perdida"; última frase "antes de gravar qualquer coisa em si mesmos" é foreshadow Pillar 2 anti-Sterling (Sterling grava DRE em runtime universal: a Selve não permite); seca atual do leito = pista geográfica para Catedral-Mãe canônica em DD-015 (paralelo retroativo).

---

## Tabela mestre (23 entries, sumário cruzado)

| ID | Título curto | Era | Onde | Trigger | Gate | Knowledge +X | Cross-ref F### | Path canônico |
|---|---|---|---|---|---|---|---|---|
| DD-001 | Tratado Supremacia do Script | E3 | Cúpula Sterling | Pickup terminal + cross-reading | n/a + Med | +3 STE +2 E3 | F030 F035 | [[in-world-docs]] §1 |
| DD-002 | Carta Inácia Berenger | E3 | Apartamento Berenger Periferia | Sidequest arco Cauã | n/a | +2 COM-CAU +2 E3 | F074 | [[in-world-docs]] §2 |
| DD-003 | Diário Atelaiá Chevalier | E2 | Biblioteca Velhusto Catedral | Bento Sho | n/a | +3 E1 +1 COM-BEN | F055 F070 | [[in-world-docs]] §3 |
| DD-004 | Manifesto Atualização Sensorial | E3 | Terminais Setor Mirage | Pickup + decifragem Iara | Med | +2 CULT +2 STE | F037 | [[in-world-docs]] §4 |
| DD-005 | Audit Apex-Data | E3 | Zona do Silêncio (Linda) | Branching arco Linda #4 | Med | +3 STE +2 E3 | F036 | [[in-world-docs]] §5 |
| DD-006 | Carta cifrada Tiago | E3 | Jaqueta Linda (desde a Noite Calada de -1) | Decifragem Óxido | Alta | +2 COM-LIN +1 UNG | (arco Linda) | [[in-world-docs]] §6 |
| DD-007 | Fragmentos Antigo Diário Selve | E2/oral | Cabana Mariana Pelicano | Jaci Sho | n/a | +3 E1 +2 SEL +1 COM-JAC | F058 | [[in-world-docs]] §7 |
| DD-008 | Memorando FIR Vorto → Dante | E3 | Terminal Dante Periferia | Branching #5 OU Knowledge alta | **Ouro** | +3 STE-FIR +3 COM-DAN | F025 | [[in-world-docs]] §8 |
| DD-009 | Diário Davi Berenger | E3 | Apartamento Berenger | Pickup com DD-002 | Baixa | +2 COM-CAU +1 E3 | F074 | [[in-world-docs]] §9 |
| DD-010 | Tratado Verônica Atelaiá | E2 | Biblioteca pública Núcleo | Pickup livre | Baixa | +3 E2 +2 PAT | F056 | [[in-world-docs]] §10 |
| DD-011 | Pichações Polis-Vermelha | E3 | Underground (Linda) | Branching #4 + DD-005 + DD-007 | **Ouro** | +3 POL +2 PAT +1 END | F057 | [[in-world-docs]] §11 |
| DD-012 | Anúncio Sterling Voice | E3 | Postes Setor Mirage | Captura auto óculos | Baixa | +1 STE +1 CULT | F037 F039 F042 | [[in-world-docs]] §12 |
| DD-013 | Bilhete final Davi | E3 | Armário escolar Davi | Knowledge alta + favor + decisão | **Ouro** | +3 E3-FIR +3 COM-CAU +1 END | (suporte DD-002 + DD-009) | [[in-world-docs]] §13 |
| DD-014 | Comunicação Penedo-Locke | E3 | Servidor Cúpula | Incursão ato 3 | Med | +3 STE +2 PAT | F038 F050 | [[in-world-docs]] §14 |
| DD-015 | Cripto-glifo Coordenadas | E1 | Catedral perdida Selve | Branching Bento sucesso + Knowledge 75% ou mais | **Ouro** | +3 E1 +2 END | F054 F064 | [[in-world-docs]] §15 |
| **DD-016** | Caderno Salviano Alencar | E3 | Galpão Cooperativo Periferia | Sub-quest arco Dante | Med (Alta destrava integral) | +3 PER +2 E3 +1 COM-DAN | F019 F020 F021 F022 | [[in-world-docs]] §16 |
| **DD-017** | Diário campo Bartolo Penkin | E3 | Porão casa Penkin Periferia | Sub-quest pós-DD-005 | Med (Alta destrava página 80) | +3 STE +2 UNG +1 COM-LIN | F036 F074 | [[in-world-docs]] §17 |
| **DD-018** | Folheto Lin Tórun Pilha -98 | E2 | Sebo Praça Compilador Periferia | Pickup livre 1ª visita | n/a | +2 E2 +1 TRA +1 PER | F067 F068 | [[in-world-docs]] §18 |
| **DD-019** | Caderneta Gargi Vance + Pyotor | E3 | Gaveta cozinha Vance | Save base 3 retornos | Baixa | +2 MÃE +1 VOI +1 E2 | (substrato emocional) | [[in-world-docs]] §19 |
| **DD-020** | Relatório plantio Solano Vanderbist | E3 | Quarto preservado cabana Mariana | Sub-quest pós-Jaci | Med | +3 PEL +2 COM-JAC +2 E3 +1 END | F047 (suporte) | [[in-world-docs]] §20 |
| **DD-021** | Manual Octantes de Reabsorção | E3 | Vestiário Cúpula ato 3 | Exploração lateral | Med | +3 STE +2 PAT | F038 F050 | [[in-world-docs]] §21 |
| **DD-022** | Tábua de ofícios São Vargas | E2 | Ruínas Catedral Menor | Puzzle remontagem | Baixa (Alta destrava margem) | +2 E3 +1 ORD +1 COM-BEN | F041 F071 | [[in-world-docs]] §22 |
| **DD-023** | Fragmento Águas-de-Espelho | E1 | Selve Profunda leito seco | Pickup ambient | **Ouro** (Bento+Gus+Mariana) | +2 E1 +1 SEL +1 END | F054 F064 | [[in-world-docs]] §23 |

---

## Princípios de seleção (justificativa das 8 propostas)

### Cobertura

15 docs canônicos de [[in-world-docs]] cobrem **integralmente** os arcos companion (cada companion tem ao menos 1 doc dedicado) e os antagonistas (Sterling, Patch-Zero, FIR via Dante). Ficaram 4 áreas com **densidade de lore menor que o ambient permite suportar**:

1. **Histórico Salviano/Alencar (Periferia, lore Era 3 família Dante):** F019-F022 plantam, mas único doc canônico relativo é DD-008 (memorando Vorto → Dante) que é **operacional, não familiar**. DD-016 fecha a lacuna emocional.
2. **Histórico Apex-Data (Era 3 pré-monopólio):** F036 + DD-005 cobrem o audit; DD-017 atribui canônicamente a Bartolo Penkin e ancora Underground como continuidade.
3. **Cultura Era 2 viva (Tomo, Pilha, Festa da Compilação fundadora):** F067 + F068 plantam; doc canônico não materializa voz Era 2 em texto humano. DD-018 fecha.
4. **Substrato emocional Gargi + Pyotor (safe base canônica + pai itinerante):** [[lore-bible]] §14 estabelece NPCs canônicos; cartas raras do Pyotor referenciadas (três ou quatro por ano), mas sem doc descobrível materializado. DD-019 materializa.

### Densidade por setting

Adicionais cobrem settings com lore canônica em [[lore-bible]] §13 mas sem doc físico catalogado:

5. **Pelicano Branco, surto -8 (Sterling como vetor experimental):** DD-007 cobre lore Era 2 / oral; surto -8 é canônico mas só lore-bible, sem doc físico. DD-020 materializa via Solano.
6. **Sterling Corp, Octantes de Reabsorção:** DD-014 menciona Octantes; manual operacional fecha a lacuna de "como Sterling treina" (paralelo retroativo Dante).
7. **Ordem Recursiva, saque -3 São Vargas:** F041 + F071 plantam densamente; DD-015 é a Catedral-Mãe ancestral, não São Vargas (recente). DD-022 fecha lacuna Era 3 vs Ordem Recursiva específica.
8. **Era 1 cotidiana (não só Catedral-Mãe):** DD-015 é cripto-glifo da Catedral-Mãe (gate Ouro, ato 3); só doc Era 1 visível no jogo. DD-023 adiciona doc Era 1 de **vida cotidiana** (topógrafo, marcação de rio); desenfeitiça Neo-Sylvania de "civilização mítica" pra "civilização técnica concreta" (Pillar 2).

### Critério de não-inflação

Foram **rejeitadas** propostas que iriam (a) duplicar foreshadow já adequado, (b) introduzir lore nova sem ancorar em [[lore-bible]] existente, (c) sobrecarregar settings com docs além do scope solo indie G1. Cada proposta serve a um vetor narrativo específico documentado em lore-bible.

---

## Notas de design (operacional)

### Fragmentos vs integral

Docs longos aparecem fragmentados no pickup, integrais após cross-reading. Exemplos canônicos:

- **DD-001:** fragmento (átrio público Cúpula) → integral (interior Cúpula, late ato 3).
- **DD-004:** panfleto público → versão decifrada Iara (Knowledge média).
- **DD-016:** páginas amostrais (sub-quest 1ª visita) → caderno integral (Knowledge alta destrava resto).
- **DD-017:** páginas 34 + 78 (Knowledge média) → página 80 marginal (Knowledge alta destrava).
- **DD-022:** placa remontada (Knowledge baixa) → margem lateral gravada por Bento aos 12 anos (Knowledge alta destrava).

### Linguagens criptadas

- **Asmódico:** Bento decifra parcial; integral requer Bento na party + Knowledge alta.
- **Óxido:** Iara decifra cifragem básica; Linda decifra sub-grave 47Hz signature; integral Óxido alto-nível requer ambas + terminal específico.
- **C-Arcane:** Gus decifra nativo; companions não-Gus precisam tradução in-Diário.
- **Cripto-glifo Era 1:** Bento + Gus = decifragem parcial. Mariana adiciona contexto botânico Era 1. Gate Ouro = combinação dos 3 (sub-quest específica para DD-023 e DD-015).

### Tom autoral Sterling

Todos os docs Sterling Corp seguem padrão estrito:

- Eufemismo institucionalizado ("Cidadão Não-Definido", "reabsorção", "transferido pra Heliópolis-Nova").
- Voz pseudo-cordial corporativa em superfície.
- Cláusula técnica restritiva escondida em letra miúda ou apêndice.
- Quando Sterling beira emoção (raro: DD-014, DD-021 último parágrafo), o tom muda para imperativo seco.

### Docs em outras eras

- **Era 1:** tom formal arcaico mas **funcional**. Engenheiros falando de engenharia, topógrafos falando de rio, mestres falando de protocolo. Sem misticismo decorativo. Sem palavra mística sem referente técnico.
- **Era 2:** pragmatismo cooperativo. Voz comunitária. "A pilha continua enquanto a gente lembra." Vocabulário técnico moderno acessível.
- **Era 3:** dois polos: Sterling (eufemístico) vs comunidade contida (Inácia, Davi, Tiago, Bartolo, Salviano, Solano). Pillar 4 nas vozes humanas.

### Mecânica de re-leitura

Toda doc descobrível fica permanentemente acessível em subseção "Lore" do Diário do Gus. Indexado por ID (DD-###), título canônico, era, e cross-link de coleta. Player pode buscar por palavra-chave (busca textual livre dentro dos docs já coletados).

### Pillar 4 (emoção contida)

Cenas de pickup emocional **nunca** envolvem música crescente, slow-motion, ou alavancagem de stats. Exemplos:

- **DD-013 (bilhete final Davi):** Cauã olha pro horizonte 4 segundos, depois "ele sabia. valeu, mano. valeu por trazer." Sem catarse explosiva.
- **DD-016 (caderno Salviano):** se Gus mostra trecho a Dante (pós-redenção ou pós-combate), Dante toca a página com um dedo, depois fecha o caderno e devolve. Não fala.
- **DD-020 (relatório Solano):** se Jaci entra no quarto com Gus, lê a última página, sai do quarto sem comentar. Pega ferramenta. Continua trabalho. Bonus epilogue: replanta a fileira do feijão na mesma distância do leito que o Solano havia anotado.

---

## Cross-refs

- **Base canônica imutável:** [[in-world-docs]] (15 docs originais; este doc preserva integralmente)
- **Lore-bible:** [[lore-bible]] §3 (eras), §6 (Selve), §8 (Patch-Zero), §13 (eventos cross-eras), §14 (NPCs lore-importantes)
- **Personagens:** [[characters/gus|gus]] (leitor + DD-019 substrato emocional), [[characters/caua-volt|caua-volt]] (DD-002 + DD-009 + DD-013 + DD-016 colateral), [[characters/iara-lumen|iara-lumen]] (DD-004 decifragem), [[characters/bento-requiem|bento-requiem]] (DD-003 + DD-015 + DD-022 + DD-023), [[characters/linda-siren|linda-siren]] (DD-005 + DD-006 + DD-011 + DD-017), [[characters/jaci-proxy|jaci-proxy]] (DD-007 + DD-020), [[characters/dante-grid|dante-grid]] (DD-008 + DD-016 colateral), [[characters/sterling-locke|sterling-locke]] (DD-001 + DD-014 + DD-021), [[characters/patch-zero|patch-zero]] (DD-010 + DD-014 + DD-015 + DD-020 + DD-021 + DD-023 colateral)
- **Foreshadowing tracker:** [[foreshadowing]]; cross-link denso registrado por entry em "Cross-ref F###"
- **Settings:** [[environments/_INDEX]]; cada doc localizado em landmark canônico
- **Timeline:** [[timeline]]; anos de eventos canônicos referenciados em cada doc
- **Tradições:** [[tradicoes-cultura]]; DD-018 (Lin Tórun fundador) ancora Festa da Compilação
- **Facções:** [[factions]]; Sterling, FIR, Ordem Recursiva, Cult Mirage, Underground, Pelicano Branco
- **Entries Manuscrito (irmão diretamente):** [[entries-manuscrito-glossario]]; Manuscrito Gus reage e cross-referencia docs descobríveis (MG-008 ↔ DD-002 + DD-009; MG-011 ↔ DD-004; MG-015 ↔ DD-003; MG-017 ↔ DD-010; MG-020 ↔ DD-005 + DD-006; MG-022 ↔ DD-011; MG-024 ↔ DD-007; MG-031 ↔ DD-008; MG-033 ↔ DD-013; MG-034 ↔ DD-001)
- **Pillars:** [[pillars]]; todo doc reforça Pillar 1 (Knowledge Progression), Pillar 2 (sistema formal), Pillar 4 (emoção contida) e Pillar 5 (setting bipartido)

---

**Última revisão:** 01/01/2027, 16:53 (o DD-015 passa a 75% ou mais, igual ao Ouro, nas duas linhas). Revisão anterior: 2026-12-30: o caderno do Salviano pede o Tavus-Drive com três lugares abertos, e a F064 é herança de ideia, pelas decisões do líder de 30/12/2026. Revisão anterior: 2026-12-30: as cartas do pai são três ou quatro por ano, pela decisão do líder de 23/12/2026 (Cobertura, item 4). Revisão anterior: 2026-12-26: o doc longo, quando o critério é atingido, aparece integral numa página nova do caderno escolar desenhado, sem animação, e o visual híbrido é o caderno escolar desenhado mais o texto limpo (Princípio), pela decisão do líder de 26/12/2026 sobre o Diário. Revisão anterior: 2026-12-25: a função do bilhete final do Pyotor, com a primeira volta dele às claras, em outubro, mostrada só no Retorno pós-clímax, pela decisão do líder de 25/12/2026 sobre o Pyotor (DD-019), como em [[in-world-docs]]; o Almagre pelo nome do inventário de personagens, Padim Tércio Almagre (DD-016); a causa real do surto de -8 no nível Ouro de Knowledge, que não é o final, pela aceitação antecipada do líder de 25/12/2026 (DD-020). Revisão anterior: 2026-05-16 (pós-aprovação). Canônico (Bloco H, doc 2 de 2). Os 23 DD-001 a DD-023 preservam integralmente o conteúdo canônico de [[in-world-docs]] (Bloco G originais 1-15 + Bloco H viralizado 16-23). Aprovação do criador supremo registrada em 2026-05-16: 8 propostas autorais DD-016 a DD-023 promovidas a canônicas.
