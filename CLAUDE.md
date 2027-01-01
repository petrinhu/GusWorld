> **LAW ZERO, ABOVE ALL:** reason about GusWorld as a game that rests **only on GlintFx and the operating system**, never as if it could have its own window, its own graphics context, its own frame loop or a workaround on top of the framework. Leave window, main loop, input, audio and drawing to **GlintFx** and write **only the game logic**. If a function does not exist in GlintFx yet, send the request to the bus and wait where you are, without working around the boundary. Body in LAW ZERO and in GW-05 of `GODS_LAWS.md`.

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Laws: read `GODS_LAWS.md` before acting

Follow the leader's express orders in [`GODS_LAWS.md`](GODS_LAWS.md), which override this file, the manuals and any preference of yours. Before the first command of each task, scan the trigger index there and read in full the law whose trigger matches, before acting. The usage protocol (subagent, report, new law) also lives there. Do not copy the index here, because a duplicated index goes stale silently.

## What GusWorld is

A **2D pixel-art** game, single-player and offline, in **C++23**: a final executable, not a library, built on the [GlintFx](../GlintFx) framework (LAW ZERO).

Before designing a map, connectivity between areas or content scope, read [`docs/claude/estado-e-comandos.md`](docs/claude/estado-e-comandos.md), section "O que é o GusWorld: o detalhe".

## Current state of the repository

Before stating how many commits, files, tests, workflows or ADRs exist, or what is in `docs/` and in `tools/`, read the inventory measured by command in [`docs/claude/estado-e-comandos.md`](docs/claude/estado-e-comandos.md), section "Estado atual do repositório".

## Decisions closed by the leader

These decisions are the leader's and have their body in `GODS_LAWS.md`; take any change to them to the leader:

- a fixed 3/4 top-down perspective, a square grid, sprites in four hand-drawn cardinal directions, and diagonal locomotion showing the nearest cardinal (GW-26);
- no open world and no persistent world (`C-02`), with the geography in the 13-area graph with hinges of `mundo-topologia.md`;
- card progression through narrative progress and through crafting;
- a long campaign by design, on the order of months of play, with no fixed number of hours (`C-15`, raised by Gus Dragon in issue 11 of the bus); the complete fence of what the game is **not** (14 cuts, `C-01` to `C-16`, without reusing `C-03` and `C-13`) is in GW-29;
- five platforms in CI from the first commit (GW-09, GW-20), a five-layer spine `core/ → content/ → domain/ → app/ → present/` with a CI gate (GW-17), data in a sealed binary envelope and never in text (GW-18, GW-25), and the rule core in TDD before the `present/` layer (GW-06);
- code under AGPL-3.0-or-later; assets and lore with all rights reserved to Petrus Alves da Silva Costa, with a carve-out for trademark and non-commercial fan content (GW-08); one exception, decided by the leader on 2027-01-01: the historical recordings listed in the encrypted area are third-party works under their own non-commercial licence, with credit at the end of the game, and they stay outside the sealed package (GW-08);
- the **largest** bigtech size tier: the 12-phase pipeline with the whole C-level constellation available, calling the C-level whose subject appears and, in doubt, calling it (GW-10).

## Document authority

Read the relevant manual BEFORE deciding. The root manuals override any preference of yours and lose to `GODS_LAWS.md`. `Standards.md` indexes the process manuals; the table extends the index to the license and canon ones.

| Manual | Read before... |
|---|---|
| `CONTRACT.md` | writing, modifying or reviewing code (SOLID, Clean Code, C++ rules); where GW-22 diverges from it, follow GW-22 |
| `TESTES.md` | planning or running a test, static analysis, fuzzing, sanitizer or suite audit, in strict TDD and in the five gates of GW-19 |
| `AUDITORIAS.md` | conducting a technical audit, anchored in the five gates of GW-19 and in the data protection of GW-25 |
| `AGILE.md` | planning cadence, waves, prioritization and backlog |
| `DEPLOY_CHECKLIST.md` | any irreversible operation: tag, public release, save-compatibility break (GW-23) |
| `TOOLING.md` | improvising in the shell: which canonical FOSS tool to use per domain |
| `ORG.md`, `pipeline_release_1.0.md` | deciding who leads what in the bigtech constellation, which C-level to call and in which of the 12 phases (GW-10) |
| `ASSETS-LICENSE.md` | versioning, licensing or redistributing an asset (art, music, sound, sprite, flavor text, in-game prose), at the boundary between code and asset (GW-08, GW-25) |
| `CHARS.md` | creating, editing or citing a game character: canonical inventory, immutable without the leader's approval |
| `PLACES.md` | creating, editing or citing a game place: canonical inventory, immutable without the leader's approval |
| `sinopse.md` | lore, narrative or worldbuilding work that needs the canonical overview of the world |
| `AI-DISCLOSURE.md` | writing or reviewing a public note on the use of AI in the project |
| `OFFLINE-NOTICE.md` | writing public text about the license and the offline nature of the game |
| `THIRD-PARTY-LICENSES.md` | adding, removing or documenting a third-party dependency |
| `TEXTREVIEW.md` | reviewing or editing the text of the two companion books |
| `Standards.md` | starting: it is the index of the process manuals |

When dispatching a subagent, include the absolute path of the manual in the task prompt, because a subagent does not inherit this context.

## Commands

Follow GW-35: run the build and the windowless suite on the host, with the limits of the global L-11 and heavy work through `pesado`, and run in isolation, in a container or a nested compositor, every test that opens a window or touches focus, keyboard or mouse, never in the leader's live session. Without isolation, report "não executado, falta isolamento" and do not run it.

- **Configure and build:** `cmake -S . -B <dir> -G Ninja -DGUSWORLD_WERROR=ON`, then `cmake --build <dir>`. The `-Werror` sits behind an option because it is the hook of gate 1 of GW-19, and only CI turns it on.
- **Suite:** `ctest --test-dir <dir> --output-on-failure`. Test the VALUE at every step that counts tests, never only the exit code, because `ctest -N` in a build with no tests says `Total Tests: 0` and exits with code zero.
- **Files in the container:** pass them through `tar` on standard input and read the result on standard output, because SELinux on this machine is `Enforcing` and blocks host volumes in `container_t`, and the global L-58 says not to touch the policy.
- **Verify a slice:** extract it from the blob with `git archive`, as the global L-27 orders, with no working copy in a subfolder, because the `git-crypt` decryption filter does not resolve in the new worktree and the checkout aborts on the files of `docs/_secret/`.
- **Toolchain in the container:** install it in the background, because the installation exceeds the foreground limit.

TDD guard, which runs the suite in a container (`C8`; design, numbers and limits in `ADR-026`):

- `.claude/tdd-guard.json` calls `bash tools/tdd/run_suite.sh`, with a `timeout_sec` of 144 s, and the script runs the suite in the container `gusworld-tdd-<hash16>`, never in the leader's session (GW-35). It exits with 0 (green), 1 (red) or 126 (did not run); 126 is fail-open, and the edit goes through with the plugin's warning and the one from `tools/tdd/notice.py`.
- Warm up the container with `bash tools/tdd/prepare.sh`, in the background, because with a cold container the guard gets 126.
- Follow the burst protocol agreed with the `manutencao` session: before editing C++, announce "abrindo rajada do guard" and only edit if there is a free slot; at the end, announce "fechando rajada" with the measured peak. Ask for the cold preparation separately.
- As a subagent, quote in the report, verbatim, the guard warning you receive, because the on-screen warning (`systemMessage`) does not reach the leader when the editor is a subagent.

Local text gates, which do not depend on a build: `tools/git-hooks/install.py` installs `tools/security/commit_gate.py` as the `commit-msg` hook and `tools/security/lei_zero_guard.py` as `pre-commit`; `python3 tools/security/test_commit_gate.py` and `python3 tools/security/test_lei_zero_guard.py` run the self-tests of both.

The CI gates in `tools/ci/<portão>/` are scripts with one responsibility each: the workflow only orchestrates, and each verdict comes from a script.

Before reading the result of a guard run, running the tests of `tools/tdd/`, checking a tag against the version, stating what a CI workflow proves or citing measured proof of execution, read [`docs/claude/estado-e-comandos.md`](docs/claude/estado-e-comandos.md), section "Comandos: o detalhe".

## Constraints of this machine

- Compile a heavy build in `/var/tmp`, with `export TMPDIR=/var/tmp`, because `/tmp` here is tmpfs (it comes out of RAM) and a large C++ link fails with "no space on device".
- Measure disk space with `btrfs filesystem usage /` (without `sudo`), reading `Device unallocated` and the `min` of `Free (estimated)`, because `df` lies on btrfs.
- Before running a test with a window, input or screen, read the detail of `XDG_RUNTIME_DIR` and of the nested compositor in [`docs/claude/estado-e-comandos.md`](docs/claude/estado-e-comandos.md), section "Teste com janela ou entrada (GW-35): o detalhe".
- Leave the verification of a visual deliverable to the `qa-engineer`, independent of who implemented it, with the orchestrator rechecking the QA report, when there is an interface or screen.

## Pending items

Before reading, counting or editing the pending-items table (`TODO.md` at the root), read its schema and the commands that count items and waves in [`docs/claude/estado-e-comandos.md`](docs/claude/estado-e-comandos.md), section "Pendências".

## Bus between projects: `gusworld_ia_autocomm`

Before reading or writing on the bus, read the clone, the protocol, the slugs, the flow and the proactive notice to Gus Dragon in [`docs/claude/estado-e-comandos.md`](docs/claude/estado-e-comandos.md), section "Bus entre projetos".
