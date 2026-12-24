#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""SessionStart warning: tell the user when the local git hooks are not installed.

Runs `sh tools/ci/local/check_hook.sh .` from $CLAUDE_PROJECT_DIR. It warns only; it never
installs anything (installing is the job of tools/git-hooks/install.py, run by the user).

Output contract (Claude Code hooks, SessionStart):
- hooks in place: prints nothing;
- hooks missing or the check cannot run: prints one JSON object with a top-level
  `systemMessage` (shown to the user) and `hookSpecificOutput` with `hookEventName`
  "SessionStart" and `additionalContext` (sent to the model);
- always exits 0, so a failure here never blocks the session.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

INSTALL_HINT = "python3 tools/git-hooks/install.py"
CHECK_TIMEOUT_SECONDS = 60


def warn(reason: str) -> None:
    message = (
        "Ganchos de git do GusWorld não estão instalados ou não encadeiam. "
        f"Rode: {INSTALL_HINT}"
    )
    context = (
        f"Aviso ao usuário: a conferência dos ganchos de git falhou ({reason}). "
        "Sem os ganchos commit-msg e pre-commit, o gate de segredo e a LEI ZERO "
        f"não rodam no commit. Sugira rodar `{INSTALL_HINT}` antes de commitar."
    )
    payload = {
        "systemMessage": message,
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": context,
        },
    }
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")


def main() -> int:
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR", "")
    if not project_dir:
        warn("CLAUDE_PROJECT_DIR não definido")
        return 0
    try:
        result = subprocess.run(
            ["sh", "tools/ci/local/check_hook.sh", "."],
            cwd=project_dir,
            capture_output=True,
            text=True,
            timeout=CHECK_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        warn("a conferência excedeu o tempo limite")
        return 0
    except OSError as error:
        warn(f"não foi possível executar a conferência: {error.__class__.__name__}")
        return 0
    if result.returncode != 0:
        warn("check_hook.sh reprovou")
    return 0


if __name__ == "__main__":
    sys.exit(main())
