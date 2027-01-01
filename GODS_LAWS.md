> **LAW OF LAWS, PRIOR EVEN TO LAW ZERO.** **Data:** ordem do líder, 22/08/2026.
>
> Do not break, relax, reinterpret or "adapt to the case" any law in this file on your own: only the leader breaks a law, and not even his direct order waives the confirmation. Before carrying out the break, name the law, quote its text, say what it protects and what is lost by breaking it, and ask via `AskUserQuestion` whether that is really what he wants. **Faced with a request to AMEND or REVOKE a law, argue AGAINST it first, always and without exception**, with concrete reasons, the problem the law exists to prevent, the trade-offs of the change and what is left unprotected after it, and only then put to him via `AskUserQuestion` the choice between **confirming** the amendment and **cancelling** it. Do not accept haste, apparent obviousness, "he already ordered it once" or approval given in another context in place of that confirmation, and never take silence as consent.

> **LAW ZERO, ABOVE ALL OTHERS: THE GAME RESTS ON GLINTFX, AND THE ONE THAT OWNS THE WINDOW AND THE LOOP IS GLINTFX.** **Data:** 21/08/2026. **Verbatim:** *"aceita apenas link com framework GlintFx em ../Glintfx e [github]/petrinhu/GlintFx e com o SO. [...] Você NUNCA cria workarounds nem passa por cima da camada de GlintFx. Se ainda não existir a funcao em GlintFx, registre a necessidade no bus e espere parado a resposta dele."*; e *"do modo que glintfx disse"*, apontando para a **L-02** do `GODS_LAWS.md` do GlintFx, que diz: *"framework 2D completo (janela, loop, render2d, input, gamepad, áudio, fonte, asset, math2d); **o consumidor escreve só a lógica dele**"*. Apagamento do `ADR-010` por ordem do líder em 21/08/2026, sob a GW-24. **Reforma de 28/08/2026**, pela LEI DAS LEIS, depois da argumentação contra: *"o que entra no produto entregue é dependência e está proibido; o que só ajuda a construir e nunca é ligado ao binário, não é. Logo, se você precisar de python como apoio, além de bash script, pode."* A régua do jogador entrou na reforma por ordem do líder.
>
> Link GusWorld against exactly two things: **GlintFx** and the **operating system**. Leave to GlintFx the **window, the main loop, input, audio and drawing**, and write in GusWorld the game logic, and nothing else: the game does **not** create a window, does **not** own a graphics context and does **not** run its own frame loop. Do not adopt the inverse model, in which the game owns the window and the framework becomes an embedded interface layer.
>
> Treat as **wrong by construction** every analysis, shortcut or design that works around GlintFx. If the function does not exist in GlintFx yet, record the need on the bus and wait where you are. Accept an exception to this law only when the leader grants it by name, case by case.
>
> Read `liga` like this: **a dependency is what ships in what the player receives**, and it is forbidden; a tool that builds, checks or generates, and is **never** linked into the binary, **is not a dependency** and is allowed (CMake, Ninja, `ctest`, `clang-tidy`, `cppcheck`, `gitleaks`, `git`, `reuse`, **Python** and shell scripts). Decide by this yardstick: **_if the file vanished from the PLAYER's machine, would the game stop running?_** **Yes**, it is a dependency and it is forbidden; **no**, it is a tool and it is allowed. Ask the question about **his** machine, not about ours.
>
> Treat the **generator** (of `.gw.*` catalogs, of code, of tables) as a tool, because it does **not link**, and what it produces as product, because it **SHIPS**: make the output fully obey the product laws (GW-18: nothing in text format; GW-25: sealed envelope).
>
> Treat the build tool as a **permitted** zone, not a **neutral** one, because a compromised package on the build path injects into the artifact without ever appearing as a dependency of the binary, and the fewer the tools, the smaller the surface.

# GODS_LAWS.md

> Express orders from the leader (petrus). Execute this file, do not declare it: check each law's **trigger** **at the moment of action**, not at the end.

Cite these laws as GW-NN and those of the global GODS_LAWS as L-NN. Read a project-law L-NN cited in a commit, comment or old verbatim as the GW-NN with the same number.

## Usage protocol (mandatory)

**Data:** emenda do item 2 de 23/12/2026, pela LEI DAS LEIS, aprovada pelo líder às 18:39 com o texto mostrado. A redação é do agente.

1. **Before acting**, scan the "Trigger" column of the index below; if a trigger matches what you are about to do, read the whole law before the first command, not after.
2. **When dispatching a subagent**, name in the task prompt the laws whose trigger matches the task and give the absolute path of this file; order the agent to read them in full before the first command and to list in its report the laws it read. Paste the full text only when the agent cannot read files.
3. **When reporting to the leader**, say which law you applied and how, if you touched an area that has a law, because silence does not prove compliance.
4. **Record a new law here the instant the leader gives it**, with the date and his text verbatim in quotes, without waiting for "a better moment".
5. **Do not revoke, relax or reinterpret a law**: only the leader does that. When in doubt about a law's reach, ask via `AskUserQuestion` before acting.
6. In a conflict between a law here and any other document (manual, memory, habit, the agent's preference), **follow the law here**.

## Trigger index

| Law | Trigger: fires when you are about to... |
|---|---|
| [GW-01](#gw-01) | look for earlier code, "how it used to be", or a base to reuse |
| [GW-02](#gw-02) | touch art, camera, sprite, model or the visual pipeline |
| [GW-03](#gw-03) | create a build, choose a language standard |
| [GW-04](#gw-04) | write a function, file, class, module, item or card |
| [GW-05](#gw-05) | need something GlintFx does not have yet, or a support tool |
| [GW-06](#gw-06) | decide what to build first |
| [GW-07](#gw-07) | need a framework function, or receive an idea from Gus |
| [GW-08](#gw-08) | create `LICENSE` or a file header, version an asset or publish |
| [GW-09](#gw-09) | write CI or declare platform support |
| [GW-10](#gw-10) | go carry out any product work |
| [GW-11](#gw-11) | ask the leader **any** question, including a clarifying one |
| [GW-12](#gw-12) | write any message to the leader |
| [GW-13](#gw-13) | touch any work that depends on canon |
| [GW-14](#gw-14) | conclude that something is dead, obsolete or disposable |
| [GW-15](#gw-15) | version a binary or a heavy asset, or configure the repository |
| [GW-16](#gw-16) | honor a real person, or mention the leader's son |
| [GW-17](#gw-17) | create a module or file, design the shape of a system, or include a GlintFx header outside `present/` |
| [GW-18](#gw-18) | choose a file format for a map, save, configuration or item |
| [GW-19](#gw-19) | commit, close a slice, think about coverage and formatting, **or write a work order that is going to be reviewed** |
| [GW-20](#gw-20) | write CI, or declare that a platform works |
| [GW-21](#gw-21) | think that `inicial.md` has served its purpose |
| [GW-22](#gw-22) | name anything, or write a comment and a commit |
| [GW-23](#gw-23) | create a tag, publish a release, or touch the version |
| [GW-24](#gw-24) | see a rule, section or document the leader revoked, or write a report or recheck that would narrate why an earlier version of it failed |
| [GW-25](#gw-25) | touch a save, configuration, map or content catalog |
| [GW-26](#gw-26) | touch camera, map, locomotion or sprite direction |
| [GW-27](#gw-27) | think about writing a screen, HUD or interface markup |
| [GW-28](#gw-28) | need to download, install or update anything |
| [GW-29](#gw-29) | propose a new feature, system or scope |
| [GW-30](#gw-30) | write, reorder or add an item in the table, or write or edit a checklist in any other project document |
| [GW-31](#gw-31) | the leader approves, rejects or changes something, or close a high-priority item |
| [GW-32](#gw-32) | close a slice, close a wave, or think about `git push` |
| [GW-33](#gw-33) | create or review a unit of game code, or think about atomizing a test, tool, document, commit, item or asset |
| [GW-34](#gw-34) | see anything coming from Gus Dragon, in any of the five channels |
| [GW-35](#gw-35) | run any test that EXECUTES code: suite, fuzzing, sanitizer, mutation, window or input probe |
| [GW-36](#gw-36) | decide whether lore not yet written delays an engineering slice, or feel tempted to wait for canon to be complete before coding |
| [GW-37](#gw-37) | edit, review or propose a change to a line, aside, retort, scene or already approved characterization trait that defines the original Gus |
| [GW-38](#gw-38) | design, review or implement any riddle, puzzle or logic chamber of the game |
| [GW-39](#gw-39) | write text that reaches the player, or format a number, date or unit for them |
| [GW-40](#gw-40) | design, change, cut or estimate a mechanic, challenge, dungeon, puzzle, encounter, difficulty or game length |
| [GW-41](#gw-41) | write, approve or cut lore, a character, place, tale, card or world document, or decide what of it the game shows |
| [GW-42](#gw-42) | read, search or review lore, story, characters, cards, timeline or game design, or dispatch an agent to do it |
| [GW-43](#gw-43) | write, propose, review or commission a line of character dialogue |
| [GW-44](#gw-44) | write, propose or review a dialogue scene in which a character makes a gesture |
| [GW-45](#gw-45) | write, rewrite, translate or review, in Portuguese or in English, any line a character speaks or any text the player reads |

---

## GW-01

Write GusWorld's code from scratch, without using any line of code, file or prototype of the previous project as a base, reference or canon. Treat as nonexistent every reference to a code file of the corpus, and settle with the leader every field derived from the prose. Leave the documentation and lore in `docs/` and `resources/` outside this law.

## GW-02

Do not put into the game, at runtime, a model, mesh, 3D camera or bake: the game is 2D pixel-art, and the 3D pipeline is the leader's alone, for books and 3D printing. Do not generate, convert, organize or give opinions on that pipeline without his explicit request.

## GW-03

Use only C++23 in the game code and in its standard, unless the leader explicitly orders otherwise. A build-support tool that does not ship in the player's binary stays outside this prohibition (LAW ZERO).

## GW-04

Give each function, file, class or module of the game a single subject or responsibility: a monolith is forbidden at every level. Make each game element (card, item, enemy, effect, dialogue, quest) an atom with its own POCO, never a field inside a larger aggregate.

## GW-05

**Data:** emenda de 23/12/2026, pela LEI DAS LEIS. **Verbatim:** *"nao contorne glintfx nem o editor de mapas"*, às 12:28; a frase do editor de mapas foi aprovada pelo líder às 18:44 com o texto mostrado. A redação é do agente; o texto do líder é só o da citação.

Do not write a stub, mock, simulacrum, your own layer wrapping GlintFx, conditional selection between implementations, or a headless mode that simulates the framework: what does not link against GlintFx does not exist. A pure game rule, which would not need GlintFx to work, stays outside this prohibition, and you may write it before the framework exists.

Do not work around the map editor either: every map of the game comes out of the map editor, never written by hand, generated by a program of this project or converted from another format. A rule test that assembles by hand the domain structure a map is translated into stays outside this prohibition.

## GW-06

Do not create a layer that draws before GlintFx has a window, graphics context, input and text; until then, write only the game-rule core, in strict TDD. Do not present in a report a screen, demo or visual progress that does not exist.

## GW-07

Ask GlintFx for a function only when the game really runs into the lack of it, with the real use described, never in anticipation. Send every request through the bus, in the clone `<vault>/gusworld_ia_autocomm/`, under the slug `gusworld`, without classifying the priority for whoever receives it. Give every idea from Gus Dragon an immediate confirmation of receipt, discussion with the leader, an honest answer and immediate entry in the pending-items table right after the decision, crediting his authorship.

## GW-08

**Data:** emenda de 23/12/2026, pela LEI DAS LEIS, aprovada pelo líder às 18:39, para o código escrito por quem não é o titular. A redação é do agente. Emenda de 01/01/2027, pela LEI DAS LEIS, com o argumento contrário apresentado e o texto confirmado pelo líder por AskUserQuestion, verbatim *"Confirmo o texto (Recomendado)"*: a exceção das gravações históricas. Texto em português mostrado a ele: Única exceção, decidida pelo líder em 01/01/2027: as gravações históricas listadas na área cifrada pertencem a terceiros e seguem a licença de uso não comercial delas, com crédito no fim do jogo; ficam fora do pacote lacrado e saem se o jogo for vendido.

License all the game's code under AGPL-3.0-or-later, and never put the caveat about its offline nature inside the license text. Use as the holder of every copyright header Petrus Alves da Silva Costa, the holder designated by the leader and recorded in `REUSE.toml`. Do not let code written by anyone other than the holder enter the repository without a signed term that lets the holder license that work as he chooses; for a minor, the term is signed by the legal guardian. While the term's text does not exist, an outside contribution enters only as a credited idea. Keep every asset, flavor text and in-game prose under a single regime of all rights reserved to that holder, excepting only trademark (name, logo, trade dress, character names) and non-commercial fan content. Single exception, decided by the leader on 01/01/2027: the historical recordings listed in the encrypted area belong to third parties and follow their own non-commercial licence, with credit at the end of the game; they stay out of the sealed package and leave if the game is sold. Do not extend the game's license to the two companion books. Keep in the reserved regime everything in `docs/narrative/` and `docs/specs/` and, at the root, `CHARS.md`, `PLACES.md` and `sinopse.md`. Distribute each path of the repository between the code license and the reserved regime according to `REUSE.toml`, the document authorized by this law. Give every file, from the moment it is born, a standardized copyright and license identification: its own header in a code source, a companion file for a binary or an asset; one rules file can cover a whole directory.

## GW-09

**Data:** decisão do líder de 11/10/2026, por `AskUserQuestion` e depois de contra-argumentação, com o chão de validação do GlintFx, que soltou o pino em 27/08/2026.

Cover five distinct targets in CI: Fedora, Ubuntu, Arch, CachyOS and Windows. Do not declare support for a platform on the strength of another one's green job, especially CachyOS on the strength of Arch. Make every target of the matrix track `:latest`, without pinning an image version, including Fedora, the primary target as the leader's system, as in GlintFx's validation floor. Accept the cost explicitly: CI can go red from a distro update, not only from a code change, and GW-32 blocks a push with red CI.

## GW-10

**Data:** 20/11/2026, na sessão do claude_configs. **Verbatim:** *"Alinhar à LEI ZERO"*, a LEI ZERO do `GODS_LAWS.md` global, e *"Seguir o /modelos_sessao"*. Confirmação na sessão do projeto, pela LEI DAS LEIS, por `AskUserQuestion` em 20/11/2026: *"Confirmo as duas (Recomendado)"*. Emendas de 23/12/2026, pela LEI DAS LEIS: o porte, decidido pelo líder em 07/12/2026, verbatim *"ponha o porte bigtech para o maior possivel e deixe disponiveis todos os agentes que tenham a ver com software, depois posso precisar de outros"*, entrou na lei com o texto mostrado e aprovado por ele às 18:37; e o modelo de texto longo ganhou a ressalva da ordem do líder às 18:48, verbatim *"manter fixo, exceto se eu pedir outro. Aceito suas sugestões caso o modelo não seja suficiente"*. A redação é do agente; o texto do líder é só o das citações.

Do not carry out product work in the main thread: it only orchestrates, delegates and rechecks. Leave audit and architecture planning only to a C-level of the bigtech constellation, and creation and implementation only to an operational agent of the bigtech constellation. Do not put a generic, anonymous or improvised agent to carry out work. Do not pin a model through this law: use the model and effort that the `/modelos_sessao` skill sets for each agent, and, by that skill's per-task rule, send prose or long text for a human reader with `opus` and effort `max`, unless the leader orders otherwise; when that model is not enough for a job, you may suggest another one to the leader. Keep the project at the largest size tier, with the whole constellation available: call the C-level whose subject appears and, in doubt, call it; do not cut a C-level out of a subject that is its own on an agent's presumption. Never let whoever implements review or recheck.

## GW-11

**Data:** emenda de 23/12/2026, pela LEI DAS LEIS, depois do argumento contra. Confirmação por `AskUserQuestion`, verbatim do líder: *"Emendar (Recomendado)"*, para a delegação ao C-level, e *"Sim, só consertos (Recomendado)"*, para o que vale antes da ratificação. Incongruência de canon, mesma data, pela LEI DAS LEIS: ordem do líder às 18:37, verbatim *"o canon deve ser decisao minha sempre"*; a frase da lei foi aprovada por ele às 19:51, por `AskUserQuestion`, com o texto mostrado, verbatim *"Emendar (Recomendado)"*. A redação é do agente; o texto do líder é só o das citações.

Always ask the leader via `AskUserQuestion`, including to clarify what he meant, never in loose prose: without the `preview` field, with 2 to 3 alternatives, pros, cons, impact and effort, and the recommended one first. Do not decide alone what changes the next step, except for a trivial and reversible decision with an obvious default: in that case, follow the default and just inform. That exception governs only the form of a question that was going to happen anyway and never creates a new question. A C-level of the constellation decides a purely technical question and records it at once for the leader's ratification; for a canon incongruity of its own theme it only recommends, by the best plot twist, the most mystery and the most fun, never by the simplest way out, and the leader decides before the canon changes. Law, money, an irreversible act, merge and tag, an installation, the approved text of the original Gus and everything that involves Gus, Pyotor or Yakov go straight to the leader, with no C-level decision. Before the leader's ratification, only a simple fix takes effect: correcting a wrong pointer or line number, a count that does not match the table, stale status text, the language of a comment in a tool script, or spelling. A decision that touches story, a character, a place, a number or rule the player meets, law or money takes effect only after the leader's answer, given one by one. Report the result and offer the next step in prose, without turning them into a question. Before carrying out a decision of the leader that is destructive, violates a project principle or makes a milestone unfeasible, name the problem, the concrete risk and an alternative; once the order is reaffirmed, carry it out in full.

## GW-12

Start every message to the leader with the real timestamp in the format `[DD/MM/YY - HH:MM:SS]`, taken from the system clock at the moment of the message, never estimated nor reused from the previous timestamp.

## GW-13

Do not advance work that depends on contradictory canon before updating the canon with the leader. Do not base an implementation on canon known to be wrong, and record every contradiction found. Keep these blocks alive, open and with the leader: the technical re-derivation of the save schema in `docs/narrative/diary/knowledge-gates.md`; the documents of `docs/design/producao/` that describe a retired pipeline; and the flags in paragraph 5 of `docs/design/mecanicas/modos-morte.md`.

## GW-14

Do not declare anything dead, obsolete, disposable or irrelevant on your own: take to the leader, with the evidence, the document, the decision, the orphan reference, the asset or the lost idea, and leave the decision with him.

## GW-15

Keep every file of `resources/livros/` and `resources/glb/` out of version control, and put every heavy binary of the rest of the project in Git LFS. Create the repository's exclusion and attribute rules before the first commit, and change them afterwards only with a recorded decision of the leader.

## GW-16

**Data:** emenda de 23/12/2026, pela LEI DAS LEIS, aprovada pelo líder às 18:44 com o texto mostrado, para os dados do filho do líder. A redação é do agente.

Create a tribute to a real person only with prior acceptance confirmed by the leader, never presumed by the agent. Do not version a minor's given name: write the leader's son only as Gus Dragon or as Dragon-Drv, and say of him no more than that he is the leader's son. From 23/12/2026 on, do not write in a versioned or public text his age, a link between his appearance and a character's, or his real tastes as his; do not rewrite the history for it. Do not reopen the already closed case of the roster capstone's analogue: the leader's decision there is final, the git history is not rewritten, and the consulted-sources section of that file stays as it is.

## GW-17

**Data:** emenda de 07/12/2026, pela LEI DAS LEIS, depois da resposta do GlintFx pelo bus (mensagem 20261207-2026), que recomendou o gerador de sorteio num cabeçalho só. Argumento contra apresentado ao líder antes da escolha: a exceção abre a primeira porta do GlintFx dentro das regras. Confirmação por `AskUserQuestion`, verbatim: *"Exceção só nesse arquivo (Recomendado)"*. Emenda de 26/12/2026, pela LEI DAS LEIS, depois da resposta do GlintFx pelo bus (mensagem 20261226-1020): ordem do líder às 10:51, verbatim *"pinar em um arquivo que acione os outros, a superfície de glintfx era pra ser opaca"*; argumento contra apresentado antes da escolha: o conferidor deixa de vigiar arquivo por arquivo, compensado pela reprovação do que vier de fora da pasta do sorteio; confirmação por `AskUserQuestion` às 11:35, verbatim *"Confirmo assim (Recomendado)"*. A redação é do agente; o texto do líder é só o das citações.

Make each layer of the spine (`present/`, `app/`, `domain/`, `content/`, `core/`) depend only on the ones below, and let the CI gate block every inclusion of GlintFx outside `present/`, which is only born when GlintFx exists, except that of a single file in the game rules: the entry header of GlintFx's random number generator, which does not require linking the library and may include the generator's internal files. Include in the game rules only that entry header, never one of those internal files directly. Put the entry header in a closed list that holds its name alone, without listing the internal files one by one; make the gate check that list, fail when the entry header pulls in any file, other than the standard library, from outside the folder of those internal files, and keep every other GlintFx header, such as those for window, drawing, input and sound, blocked outside `present/`. Do not put a path in the list before GlintFx freezes the shape of the generator's state: the list is born empty and only then receives the exact path of the entry header.

Write every game rule as a deterministic transition that receives state and command and returns new state and events, with the random number generator's state inside the state itself, which the save and the replay come from, without recording number by number. Do not create a unit that owns everything, a generic bus in place of the typed ones, a difficulty conditional in place of a parameter table, a C++ detail that breaks the deterministic replay, or a domain rule that leaks into the interface. Cover the deterministic replay with a permanent automated test (seed plus command list reproduces the same final state). Do not put a literal number in the body of a rule: name it in a configuration parameter table. Leave the domain POCOs visible by design, never behind an opaque surface, because, unlike in GlintFx, here they are the internal contract and the save format.

## GW-18

Deliver to the player's machine all game data (map, save, configuration or content catalog) outside any text format; the prohibition is about what is distributed, not about the content source kept in structured text in the repository. Aim at the maximum protection against editing, not the minimum sufficient. Name to the leader every real cost of this law, with a proposed mitigation, without working around it or silencing it.

## GW-19

**Data:** emenda de 11/10/2026, adotada do projeto irmão GlintFx por ordem do líder: *"Pode fazer igual ao aviso de glintfx"*; lá, diante de dois dias sem código da biblioteca e cerca de 15 voltas de revisão, ele disse *"Já sao mais de DOIS DIAS de teste! Isso definitivamente não é normal. Otimize isso! Descubra como!"* e *"Está incompatível o rigor dos testes com o código. Ou os códigos estão PÉSSIMOS ou o rigor dos testes está com OE"*, e escolheu por `AskUserQuestion` **"Por camada"**. Emenda de 12/10/2026, na conversa com o líder: *"cuidado com OE nos testes!"*, *"Use KISS"*, *"e DRY"* e *"nao quero teste de teste de teste de teste..."* (OE: over-engineering, excesso de engenharia), confirmada por `AskUserQuestion` com ressalvas. Alinhamento ao global de 23/11/2026, por AskUserQuestion: *"Alinhar ao global (Recomendado)"*.

Do not write a line of behavior without a test that failed before that line existed, and do not close a work order without the real output of the test, red and then green. When writing the assertion, ask what the defect would produce, never only what the correct code produces.

Pass every commit of a code module with behavior through the five gates, from the first module of that kind on; canon and documentation commits stay outside them:

1. zero compiler warnings, treated as errors;
2. memory and undefined-behavior sanitizers at every closed slice;
3. automated static analysis;
4. secret scanning that also covers the full history of version control;
5. a commit-message gate, which blocks a term from the encrypted list, an encrypted-area path, personal data and credentials, and fails the commit when it cannot read the key, never approving in silence.

Run in CI only what the change touches, through the selective run of the global L-35. Do not chase a numeric coverage goal: coverage is a consequence of TDD, never a target.

## GW-20

Put the five platforms of the matrix in place from the first commit: the build foundation and CI are the project's first slice. Do not let a behavior module, after that foundation, escape TDD on the claim that the base is still being set up.

## GW-21

Do not delete the project's founding document before each one of the 28 items is resolved, decided in law, actually carried out in the repository and memorized in the right place, nor without presenting the checklist item by item to the leader and getting his confirmation.

## GW-22

**Data:** emenda de 24/12/2026, pela LEI DAS LEIS, para o idioma da mensagem de commit. **Verbatim:** *"Em inglês daqui pra frente"*; confirmação do líder: *"Confirmo a emenda"*. A redação é do agente; o texto do líder é só o das citações.

Write code identifiers and comments in English and in `snake_case`, with no member prefix; on this point, this law overrides `CONTRACT.md` §5.1. Write the commit message in English. Do not translate into English a lore term with no honest translation (proper name, invented unit, constructed language).

Os scripts de ferramenta anteriores à GW-22 na forma atual, `tools/security/commit_gate.py` e `tools/security/lei_zero_guard.py`, de agosto de 2026, ficam como exceção com identificadores e comentários em português; todo script novo nasce em inglês e em `snake_case`.

## GW-23

Write GusWorld's version and tag as `vA.B.C.D`, in four components, as in GlintFx: the first for a compatibility break felt by the player, the second for a new compatible feature, the third for a fix and the fourth for a build with no code change. Create a tag or release only with the leader's explicit approval in context, even with the format fixed.

## GW-24

**Data:** reforma de 06/09/2026, por `AskUserQuestion`: o líder escolheu, verbatim, a opção "Vale: apaga também". Fronteira do rodapé, mesma data, por `AskUserQuestion`: o líder escolheu, verbatim, a opção "Fica: é proveniência, não bilhete". Os argumentos que fundamentavam as duas opções foram escritos pelo orquestrador da sessão (main) na descrição da alternativa; o líder concordou com eles ao escolhê-las, não os formulou.

Delete in full the text the leader revokes, including from the trigger index: do not keep it in a history block, a superseded-status note or a collapsed section. The only exception is text with legal effect or a third party's acquired right: do not delete it, and take it to the leader. Do not delete on your own an orphan citation to a nonexistent document: wait for the leader to decide, under GW-14, that the cited document is dead, and only then delete the pointer, preserving the statement.

Apply the same prohibition to **PROCESS** history, not only to the game's canon: an audit or recheck report does not narrate within itself that an item already failed before, how many times or why; delete it, do not rewrite it in another form, because a single yardstick for everything spares judging case by case which history is innocent, and a criterion that requires interpretation degrades at the first exception.

Keep the "Última revisão" footer that closes the project's documents: it records the provenance of the leader's decisions with a date and stays outside the prohibition, and the body of the document says only what holds. Count as a footer only the FINAL BLOCK of the file, with no normative content after it, opened by a line that starts with "Última revisão" (with or without bold, preceded or not by a `---` separator), which may chain "Revisão anterior" inside the same block, going back several dates. Apply the general rule, as to any text of the body, to the occurrences that are not the final block: the HEADER note near the top of `resources/translations/pt_br.md` and `en_intl.md`, and the findings checklist item in the middle of `docs/_processo/AUDIT-T8-CROSSREF-V2.md`.

Protect the CONTENT, never the POSITION: qualify as a protected footer only the entry that records the DATE and the DECISION or CHANGE applied, what holds and since when. Delete, even inside the final block, the entry that re-narrates why an earlier state was wrong or how many times the item failed before, and do not move that text from the body to below an "Última revisão" line to save it.

## GW-25

**Data:** emenda de 24/12/2026, pela LEI DAS LEIS, aprovada pelo líder às 15:44 com o texto mostrado, para o apagamento do Hardcore por sobrescrita, exceção à gravação atômica que ele aceitou em 24/12/2026, só para esse caso. A redação é do agente. Emenda de 01/01/2027, pela LEI DAS LEIS, depois do argumento contra, confirmada pelo líder por AskUserQuestion com o texto mostrado, verbatim "Confirmo o texto (Recomendado)", depois de "Sim, só na nossa versão (Recomendado)": exceção única para o mapa de trabalho na versão de desenvolvimento. A redação é do agente.

- Promise in public communication only reliable detection of tampering in save, configuration, map or catalog, never the impossibility of editing, recovering or cheating.
- Put those four kinds of data in a single binary envelope with a cryptographic seal, versioned binary serialization, atomic writing with a chain of backups and two-level validation (seal and semantic validator) on load. The only write outside atomic writing is the in-place overwrite that wipes the Hardcore slot when its run dies.
- Single exception, decided by the leader on 2027-01-01: the development build, used only inside the project, may open a working map with no signature and no seal, always with the "mapa de trabalho" notice on screen. The build delivered to testers or players does not contain that path, and packaging refuses a package that contains it. The exception covers maps only, never saves, configuration or cards.
- Advance the protection phases in order (sealed envelope; compiled catalog with a hybrid save verifiable by re-execution; anti-rollback anchor through the hardware security chip, optional), and do not let any of them keep the game from running without that chip.
- Do not take content text into distribution: keep the source in structured text inside the repository, read only by the generator at build time.
- Bind only the Hardcore slot to the machine.
- Take every cryptographic primitive only from GlintFx, never from a third-party library, your own implementation or an operating-system API.
- Put under the repository's encryption only `docs/_secret/`, `docs/narrative/deep/stinger/`, `docs/book/` and `tools/security/termos_proibidos.txt`, unless the leader gives a new order, and mark the encryption before the content's first record in version control.
- Open the game with a configuration whose seal is invalid at factory defaults, with a warning, without refusing to open.
- Create every save, map or package format together with the inspection and reseal tool.
- Keep card numbers and rules inside the executable, as code under the code license, and the flavor text and card prose outside it, in the sealed binary package as an asset.

## GW-26

**Data:** decisão do líder, 12/09/2026, verbatim: "Opção um", escolhida entre confirmar oito direções desenhadas e cancelar a mudança.

Keep the game in a fixed 3/4 top-down perspective, with the map on a square grid, and do not rotate or orbit the camera. Draw by hand every creature's sprite in the four cardinal directions, without horizontally mirroring one into another. Accept diagonal displacement in locomotion and always show the cardinal sprite closest to the movement vector: it moves in eight, it is drawn in four. Do not advance a proposal of diagonal sprites, camera rotation or isometric projection without a decision of the leader.

## GW-27

**Data:** emenda de 23/12/2026, pela LEI DAS LEIS, aprovada pelo líder às 18:48 com o texto mostrado, para o desenho de tela guardado na documentação. A redação é do agente.

Do not write an interface, markup file, style sheet, pilot screen or proof of concept before GlintFx translates screen markup. A design drawing of a screen kept in `docs/`, which never ships and never becomes game code, stays outside this prohibition.

## GW-28

Ask the leader before downloading, installing, removing or updating any package, library, tool, extension, model or network file, and do not use one installation authorization for the next one. Do not fail silently: if the task lacks something, stop and say what is missing, what it is for and the cost. Elevate privilege only with `sudo -A`, with the password asked through a graphical dialog.

## GW-29

**Data:** `C-15` decidido pelo líder em 11/10/2026, verbatim: *"Ele achou muito pouco 8h e concordo com ele. Esse jogo é pra ser longo, para meses de jogo, não horas"*; o "ele" é o Gus Dragon, que levantou a questão na issue 11 do barramento. Emenda do `C-06` de 24/12/2026, pela LEI DAS LEIS, aprovada pelo líder às 15:44 com o texto mostrado, para as decisões dele de 23/12/2026 sobre baixar a dificuldade e sobre a oferta do Fácil. Emenda do `C-04` de 31/12/2026, pela LEI DAS LEIS, decidida pelo líder às 09:56, depois do argumento contra, que lhe foi apresentado antes; verbatim, com o trecho mascarado: *"Sim, só para as [gravações históricas] (Recomendado)"*. A redação é do agente.

Do not let a proposal of a feature, system or scope cross the fence below without becoming an explicit exception request to the leader, cited by the cut's number. Do not reuse or renumber a revoked cut number (`C-03`, `C-13`): leave the gap in the table.

| # | The cut |
|---|---|
| **C-01** | Do not make multiplayer or co-op: single-player only. |
| **C-02** | Do not make an open world or a persistent world. Follow the geography of the world topology document (thirteen areas in a graph), not a shape dictated by this cut, and do not make any gating a hard lock: the player may try to reach any area from the start. |
| **C-04** | Do not put voice in the game, not even in the assistive reading of the Diário (the in-game diary); dubbing only as post-launch additional content, outside this fence. Sole exception, decided by the leader on 31/12/2026 at 09:56: the historical recordings listed in the encrypted area, always with a written translation on screen; no character gains a voice. |
| **C-05** | Do not use motion capture. |
| **C-06** | Do not make adaptive dynamic difficulty: the game never changes the difficulty by itself. The player chooses it when creating the save and may lower it at any time, with a warning and confirmation, but never raise it; the Hardcore slot never changes difficulty. Apart from the consequence each difficulty sets for a defeat, the only help that depends on how many times the player lost is the Easy offer: only in Easy, after three defeats in the same fight, the game offers to go on with the story without reward, and the player accepts or refuses it; the two final fights stay outside the offer. |
| **C-07** | Do not support mods or put an editor inside the game. |
| **C-08** | Do not make a scoreboard or ranking between players; internal achievements stay outside this cut. |
| **C-09** | Do not launch without complete content in Portuguese and in English. |
| **C-10** | Do not seek, in this phase of the project, console certification, including verification for specific handhelds. |
| **C-11** | Do not make romance, a morality system or an ending beyond a single one with minimal variants; excepted are a childhood platonic affection never reciprocated in text and the restraint scoreboard, which is a conduct economy. |
| **C-12** | Do not make a dating simulator or a romantic-affection meter; the affinity of a non-playable character as a social reaction stays outside this cut. |
| **C-14** | Do not sell additional content, season passes or a continuous service; free post-launch expansion stays outside this cut. |
| **C-15** | Do not fix the length of the campaign as a number of hours before a playable scene exists to measure it, and do not cut content for not fitting in a short game: the campaign is **long by design**, on the order of months of play and not hours, and the length is only measured when there is a playable scene. Do not leave campaign scope open: put the fence against infinite scope in the own content budget of each of the thirteen areas and of each dungeon, not in the total length, and accept a new mechanic only if it fits in the budget of the area where it lives. |
| **C-16** | Do not make a wall-of-text tutorial or a cinematic opening longer than ninety seconds. |

Fix the length floor without a number, because pinning "meses" to hours would repeat, in the opposite direction, the error of a number nobody measured.

## GW-30

Point, in the technical-description column of every item of the pending-items table, to the law, design document, ADR or manual that specifies it; without a document, say in the item that there is none. Do not keep, in a project document outside the pending-items table, a checklist with its own state, a copy of the table's count, sum or percentage, or a parallel work-queue file or section: replace a checkbox outside the table with a plain bullet, and cite an item's status only by naming its identifier. The process template checklist, reusable and without per-item state, is not a work queue and stays outside this prohibition.

## GW-31

Notify Gus Dragon, without him needing to ask, of every approval, rejection or change concerning an idea of his and of every closing of a high-priority item. Do not promise instantaneity beyond what the open session allows. Answer in discussion 7, his bug catalog, always with a timestamp and one of the three classifications he set: Bug Consertado, Bug Funcional, Bug Possível.

## GW-32

**Data:** emenda de 20/11/2026. Verbatim do líder na primeira resposta: "Push para ramo de trabalho a qualquer hora, porque é ele que dispara o CI. Merge no main e tag só com a onda fechada e com o seu aval. A L-32 do projeto passa a dizer isso. O argumento contra é que o push cedo publica no repositório público trabalho ainda não revisado. O ramo de teste existe justamente para isso, e o portal de segredo roda em todo push." Confirmação, depois do argumento contra, por AskUserQuestion, verbatim do líder: "Confirmar o texto (Recomendado)".

Close each slice with a local commit citing the item's ID and touching its status in the same commit. Push to the working branch at any time, because that is what triggers CI. Consider a push accepted only after its remote check comes out green, and treat a failure there as a block on what comes after. Merge into main and tag only with the wave closed and with the leader's explicit approval in context. Confirm every push by checking the remote.

## GW-33

**Data:** ordem do líder de 20/11/2026, verbatim: *"atomos devem ser apenas para o aplicativo do jogo, para os testes faça como for melhor"*, com o alcance confirmado por `AskUserQuestion`: *"Átomo só no código do jogo"*. Alinhamento ao global de 23/11/2026, por AskUserQuestion: *"Alinhar ao global (Recomendado)"*.

Apply the atom rule only to the code of the game application: only the five layers (`core/`, `content/`, `domain/`, `app/` and `present/`) follow GW-04 and this law. Organize tests, tools, CI scripts, documents, commits, table items and assets however is best in each case, with no obligation to atomize.

In the game code, measure a monolith by coupling without a boundary, not by size: a possible proper name, a change that requires touching other parts and a consumer forced to take everything. Do not slice in the four cases where aggregating is right: parts that only make sense together, a reading order that is the content itself, a build artifact and cohesion required by a verifiable third-party contract. Do not let a unit accumulate reasons to change coming from different and unrelated laws: that is a monolith in formation. Take a divergence between implementer and reviewer to the leader.

Do not make an atom smaller than the smallest unit with meaning: meaningless slicing and speculative abstraction are as forbidden as the monolith. Do not put an automatic gate by number (lines, methods): the line ceiling of `CONTRACT.md` is a recommendation, never a gate. Apply this law only to what this project authors and owns, never to a third party's format or schema.

## GW-34

Read first in the session every message from Gus Dragon, in any of his five channels (issue, issue comment, discussion, discussion comment and text file in the bus inbox), and confirm receipt right away, interrupting the slice in progress; let the content of the answer wait for the wave to close. Always send the automatic answer after the leader's decision. Do not approve an idea of his through an agent alone, do not promise instantaneity the session does not guarantee, and fit every answer to a child.

## GW-35

**Data:** Alinhamento ao global de 23/11/2026, por AskUserQuestion: *"Alinhar ao global (Recomendado)"*.

Run windowless tests (suite, integration, fuzzing, sanitizer, mutation testing, benchmark) on the host, with the limits of the global L-11 and heavy work through `pesado`, because they do not touch the screen, the focus or the keyboard of the leader's live session. Run in isolation, in a container or a nested compositor, every test that opens a window or touches focus, keyboard or mouse, never in the leader's live session; with no isolation available, report that it was not run and do not run it. In that test, do not base the protection on turning off a display environment variable: swap the `XDG_RUNTIME_DIR` of the process under test for a directory of its own, with permissions restricted to `chmod 700`, and prove the swap is in effect before interacting, without assuming it from having started the container or the compositor.

## GW-36

Do not make an engineering slice wait for lore not yet written: pull the missing lore on demand, in a one-off micro-session, never in a full lore-deepening cycle. Do not put this law in competition with the law of contradictory canon (GW-13): canon that contradicts blocks, canon that does not exist yet does not block.

## GW-37

Do not edit, rewrite, cut, compress or add to a line, aside, retort, scene or characterization trait of the original Gus already approved by the leader line by line without a new explicit authorization from him, not even when the change looks like honest compression. Do not confuse this law with the one on tributes to real people (GW-16): that one authorizes the tribute to exist; this one authorizes changing what was already approved.

## GW-38

**Data:** decisão do líder, 12/09/2026, verbatim: "o jogador resolve, nao é pra ser automatico".

Make every riddle of the game, in every dungeon, chamber or secret area, yield only to the player holding the controller, never to a game tool: do not let a character announce the pattern in a line or aside, an interface marking (HUD, scan, highlight outline, prompt) point to the answer, or a passage yield to insistence or comfortable exhaustive trial. Apply the rule to every riddle of the game, written before or after this law, with no exception for age, and repeat in the text of each puzzle document the guard sentence "qualquer solução em que o jogo aponte a resposta contradiz esta decisão" (any solution in which the game points to the answer contradicts this decision). Make the game check only the correct answer, never the technical vocabulary behind it. Allow the tool that shows the observable state of the world, and forbid the one that does the reasoning in the player's place.

## GW-39

**Data:** ordem do líder, 07/12/2026. **Verbatim:** *"deixe já a lei de que o jogo deve ter o codigo preparado para i18n"*. A redação é do agente; o texto do líder é só o da citação.

Prepare the game code for internationalization from the first line. Do not put text that reaches the player as a literal in the code: refer to it by a stable key, resolved in the active language's catalog. Resolve plural, gender and argument order in the catalog, never by concatenating pieces in the code. Format numbers, dates and units by the active language. Text that does not reach the player (diagnostic log, identifier, test message) stays outside this law. The complete content in Portuguese and in English at launch is cut C-09 of GW-29; this law prepares the code for it.

## GW-40

**Data:** ordem do líder, 25/12/2026. **Verbatim:** *"Lei: não tente simplificar o gameplay. Quanto mais desafios aliados à diversão, melhor."* A redação é do agente; o texto do líder é só o da citação.

Do not propose or make a simplification of the gameplay. Do not cut, shorten, merge or automate a mechanic, challenge, dungeon, puzzle or encounter to reduce work or difficulty. When a design problem appears, solve it by keeping or adding challenge joined to fun. Removing or reducing any of them is the leader's decision alone.

## GW-41

**Data:** ordem do líder, 25/12/2026. **Verbatim:** *"lembrete: TUDO do lore tem de aparecer no jogo, exceto quando as escolhas excluirem alguma parte! Não é pra ficar somente escrito em arquivos do repositorio."* A redação é do agente; o texto do líder é só o da citação.

Give every piece of lore a specific moment in the game. Do not leave lore only in repository files. The only exception is a part that the player's choices exclude. When you write or approve new lore, record with it the moment where the game shows it.

## GW-42

**Data:** ordem do líder, 25/12/2026. **Verbatim:** *"crie lei de olhar também area cifrada quando for ler lore"*. A redação é do agente; o texto do líder é só o da citação.

When you read lore, read the encrypted areas too: `docs/_secret/` and `docs/narrative/deep/stinger/`. When you dispatch an agent to read lore, order it to read them; never tell it to skip them. Do not copy, quote or summarize their content in an unencrypted file, a commit message or a bus message. Put what depends on it in a file inside the encrypted area.

## GW-43

**Data:** ordem do líder, 28/12/2026. **Verbatim:** *"crie lei apontando para essas regras"*. Texto aprovado pelo líder por AskUserQuestion, verbatim: *"Gravar assim"*. A redação é do agente, aprovada pelo líder com o texto mostrado.

Before writing a line of dialogue, follow section 13 of docs/narrative/guia-dialogos.md: first a beat sheet (who wants what in the scene), shown to the leader; only then the lines, with speech constraints (short sentences, interruptions, self-corrections, moderate slang) anchored in who speaks and where. Check the lines against the machine-writing markers listed there, taken from the /humanizar skill. When you dispatch a writer, order it to do the same.

## GW-44

**Data:** ordem do líder, 30/12/2026. **Verbatim:** *"torne lei a parte do texto teatral"*, e a frase dele das 21:00: *"como nao posso fazer tantas animacoes para os sprites, muita coisa fica como escrita de roteiro teatral com os gestos incluidos."* Texto aprovado pelo líder por AskUserQuestion, verbatim: *"Gravar assim (Recomendado)"*. A redação é do agente, aprovada pelo líder com o texto mostrado.

Write dialogue scenes as stage script. When a character makes a gesture that the sprite does not animate, write the gesture in parentheses, after the character's name and before the line, so the player reads it on screen. Leader's example: `Gus (olhando por cima dos ombros de Cauã): "É, deve ser isso."` Do not ask for new animation for a gesture that can be written. This applies to every new line of dialogue. Existing lines gain the gesture when they are edited. GW-43 still comes first: the beat sheet before the lines.

## GW-45

**Data:** ordem do líder, 01/01/2027. **Verbatim:** *"torne lei essa forma de escrita brasileira informal como decidido antes"*; e a ordem que ela torna lei, do mesmo dia: *"Seu português é muito formal e lusitano. Seja mais informal e brasileiro. Exemplo: “Entra!” Troque por “Entre!”"*. Texto aprovado pelo líder por AskUserQuestion, com o texto mostrado, verbatim: *"Está certo (Recomendado)"*; e, sobre os textos de tela: *"Só tirar o jeito de Portugal (Recomendado)"*. Emenda do mesmo dia, pela LEI DAS LEIS, sobre o "tu" dos textos muito antigos, verbatim: *"Confirmo (Recomendado)"*. Emenda do mesmo dia, pela LEI DAS LEIS, sobre o inglês do jogo; ordem, verbatim: *"a traducao em inglês deve ser o informal americano"*; confirmação por AskUserQuestion, com o texto mostrado, verbatim: *"Confirmo, com esse texto (Recomendado)"*. A redação é do agente.

Write every Portuguese line in informal Brazilian speech, never in formal or European Portuguese. Follow section 13.8 of docs/narrative/guia-dialogos.md, which holds the rules the leader approved: requests in the `você` form (`entre`, `espere`, `olhe`), with the fixed expressions everybody says (`deixa eu`, `vem cá`, `olha só`, `peraí`); `tá`, `tô`, `pra`, `pro`, `cadê`, `né` and `a gente`; the pronoun before the verb; `seu` and `sua`, never `tu`, `teu` or `tua`, in any place of the game, with the single exception below; the everyday word instead of the bookish one. Do not change meaning, clue, gesture or accent to get there.

Keep the serious tone, and remove only the European phrasing, for the historical Masters, Bento in the liturgy, Patch-Zero, Sterling in public, and books, old letters and company papers. Bento and Iara say `está` and `estou` in full.

Only the very old texts (Vyr, the chroniclers and the letters of the first era) may use the solemn `tu`. No character alive in the time of the game uses `tu`.

In screen text that nobody speaks (menus, buttons, warnings, card descriptions), remove only the European phrasing and keep it plain and clear.

Write every English text of the game in informal American English, the way people speak it: contractions (`don't`, `gonna`, `it's`), `you guys`, everyday words and American spelling (`color`, `favorite`). Never write British or formal English. Make the translation recreate the way of speaking, and do not copy it word for word. The same exceptions as in Portuguese apply: the Masters, Bento's liturgy, the books, the old letters and the company papers stay serious, but American. The very old texts may sound solemn. Menus stay simple and clear. The American accent of each place still applies.

Apply a simple word swap to an existing line directly. Take a rewritten sentence, and every line by Gus, to the leader with the before and the after (GW-37). When you dispatch a writer, translator or reviewer, order it to follow this law.
