#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Testes herméticos de tools/ci/local/check_hook.sh e de tools/git-hooks/install.py.

Stdlib unittest. Cada teste usa repositórios temporários, GIT_CONFIG_GLOBAL temporário,
GIT_CONFIG_NOSYSTEM=1 e um TMPDIR próprio. Nenhum teste lê ou escreve fora do diretório
temporário, exceto a leitura dos próprios scripts sob teste.

Execução: python3 tools/ci/local/test_check_hook.py
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
CHECK = REPO / "tools" / "ci" / "local" / "check_hook.sh"
INSTALL = REPO / "tools" / "git-hooks" / "install.py"
SESSION = REPO / "tools" / "git-hooks" / "session_check.py"
HOOKCHECK_KEY = "hook.gusworld-hookcheck"
REAL_GIT = shutil.which("git") or "git"

FAKE_HOOK = "#!/bin/sh\nexit 0\n"
SHIM = '#!/bin/sh\nexec "$(git rev-parse --git-common-dir)/hooks/$(basename "$0")" "$@"\n'


def make_env(root: Path, extra: dict[str, str] | None = None) -> dict[str, str]:
    """Ambiente sem nenhuma variável GIT_* herdada, com config global temporária."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    home = root / "home"
    tmp = root / "tmp"
    home.mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)
    gconf = root / "gitconfig-global"
    gconf.write_text("", encoding="utf-8")
    env.update(
        {
            "HOME": str(home),
            "TMPDIR": str(tmp),
            "GIT_CONFIG_GLOBAL": str(gconf),
            "GIT_CONFIG_NOSYSTEM": "1",
        }
    )
    if extra:
        env.update(extra)
    return env


def git(repo: Path, env: dict[str, str], *args: str, timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(
        [REAL_GIT, "-C", str(repo), *args],
        env=env, capture_output=True, text=True, timeout=timeout,
    )


def make_repo(root: Path, env: dict[str, str], name: str) -> Path:
    repo = root / name
    repo.mkdir(parents=True)
    subprocess.run([REAL_GIT, "init", "-q", str(repo)], env=env, check=True, timeout=60)
    git(repo, env, "config", "--local", "user.name", "Teste")
    git(repo, env, "config", "--local", "user.email", "teste@example.invalid")
    git(repo, env, "config", "--local", "commit.gpgsign", "false")
    return repo


def write_exec(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)


def install_hooks_by_hand(repo: Path) -> None:
    for name in ("commit-msg", "pre-commit"):
        write_exec(repo / ".git" / "hooks" / name, FAKE_HOOK)


def run_check(repo: Path, env: dict[str, str], timeout: int = 60, script: Path = CHECK) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["sh", str(script), str(repo)],
        env=env, capture_output=True, text=True, timeout=timeout,
    )


def snapshot(directory: Path) -> dict[str, str]:
    """Hash de cada arquivo sob o diretório, para provar que nada mudou."""
    out: dict[str, str] = {}
    for p in sorted(directory.rglob("*")):
        if p.is_file():
            out[str(p.relative_to(directory))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


class CheckHookTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.env = make_env(self.root)
        self.tmpdir = Path(self.env["TMPDIR"])

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def no_probe_left(self) -> None:
        leftovers = sorted(p.name for p in self.tmpdir.glob("gw-hookprobe.*"))
        self.assertEqual(leftovers, [], "sonda da conferência sobrou no TMPDIR")

    # (a) ganchos presentes e sem core.hooksPath: passa
    def test_a_hooks_present_without_hookspath_passes(self) -> None:
        repo = make_repo(self.root, self.env, "a")
        install_hooks_by_hand(repo)
        p = run_check(repo, self.env)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("HOOK CHECK PASSED", p.stdout)

    # (b) commit-msg ausente: falha e cita o gancho
    def test_b_missing_commit_msg_fails_and_names_hook(self) -> None:
        repo = make_repo(self.root, self.env, "b")
        write_exec(repo / ".git" / "hooks" / "pre-commit", FAKE_HOOK)
        p = run_check(repo, self.env)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("HOOK CHECK FAILED", p.stdout)
        self.assertIn("commit-msg", p.stdout)

    # (c) core.hooksPath que nao encadeia: falha com "does not chain"
    def test_c_hookspath_without_chain_fails(self) -> None:
        repo = make_repo(self.root, self.env, "c")
        install_hooks_by_hand(repo)
        empty = repo / "empty-hooks"
        empty.mkdir()
        git(repo, self.env, "config", "--local", "core.hooksPath", str(empty))
        p = run_check(repo, self.env)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("does not chain", p.stdout)
        self.no_probe_left()

    # (d) core.hooksPath com cadeia: passa
    def test_d_hookspath_with_chain_passes(self) -> None:
        repo = make_repo(self.root, self.env, "d")
        install_hooks_by_hand(repo)
        shims = repo / "shims"
        for name in ("commit-msg", "pre-commit"):
            write_exec(shims / name, SHIM)
        git(repo, self.env, "config", "--local", "core.hooksPath", str(shims))
        p = run_check(repo, self.env)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("HOOK CHECK PASSED", p.stdout)
        self.no_probe_left()

    # (e) GIT_DIR e GIT_INDEX_FILE apontando para outro repo: veredito do repo certo,
    # o outro intocado, sem recursao
    def test_e_foreign_git_env_does_not_redirect_verdict(self) -> None:
        repo = make_repo(self.root, self.env, "e-certo")
        install_hooks_by_hand(repo)
        other = make_repo(self.root, self.env, "e-outro")
        before = snapshot(other / ".git")
        env = dict(self.env)
        env["GIT_DIR"] = str(other / ".git")
        env["GIT_INDEX_FILE"] = str(other / ".git" / "index")
        p = run_check(repo, env, timeout=10)
        self.assertEqual(p.returncode, 0, "veredito saiu do repo errado:\n" + p.stdout + p.stderr)
        self.assertIn("HOOK CHECK PASSED", p.stdout)
        self.assertEqual(snapshot(other / ".git"), before, "o repositorio alheio foi alterado")
        self.no_probe_left()

    # (f) nenhum gw-hookprobe.* sobra no TMPDIR, passando ou falhando
    def test_f_probe_removed_on_pass_and_on_fail(self) -> None:
        ok = make_repo(self.root, self.env, "f-ok")
        install_hooks_by_hand(ok)
        shims = ok / "shims"
        for name in ("commit-msg", "pre-commit"):
            write_exec(shims / name, SHIM)
        git(ok, self.env, "config", "--local", "core.hooksPath", str(shims))
        p = run_check(ok, self.env)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.no_probe_left()

        bad = make_repo(self.root, self.env, "f-bad")
        install_hooks_by_hand(bad)
        empty = bad / "empty-hooks"
        empty.mkdir()
        git(bad, self.env, "config", "--local", "core.hooksPath", str(empty))
        p = run_check(bad, self.env)
        self.assertNotEqual(p.returncode, 0)
        self.no_probe_left()


class InstallEndToEndTests(unittest.TestCase):
    """(g) install.py e check_hook.sh reais, em repo temporario com fontes de gancho falsas."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.env = make_env(self.root)
        self.repo = make_repo(self.root, self.env, "g")
        (self.repo / "tools" / "git-hooks").mkdir(parents=True)
        shutil.copy(INSTALL, self.repo / "tools" / "git-hooks" / "install.py")
        (self.repo / "tools" / "ci" / "local").mkdir(parents=True)
        shutil.copy(CHECK, self.repo / "tools" / "ci" / "local" / "check_hook.sh")
        for name in ("commit-msg", "pre-commit"):
            write_exec(self.repo / "tools" / "git-hooks" / name, FAKE_HOOK)
        git(self.repo, self.env, "add", "-A")
        git(self.repo, self.env, "commit", "-q", "-m", "base")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def install(self, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["python3", "tools/git-hooks/install.py"], cwd=self.repo,
            env=env or self.env, capture_output=True, text=True, timeout=60,
        )

    def commit(self, *extra: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [REAL_GIT, "commit", "--allow-empty", "-m", "teste", *extra], cwd=self.repo,
            env=self.env, capture_output=True, text=True, timeout=120,
        )

    def test_g_end_to_end(self) -> None:
        p1 = self.install()
        self.assertEqual(p1.returncode, 0, p1.stdout + p1.stderr)
        p2 = self.install()
        self.assertEqual(p2.returncode, 0, p2.stdout + p2.stderr)

        events = git(self.repo, self.env, "config", "--get-all", f"{HOOKCHECK_KEY}.event").stdout.split()
        self.assertEqual(events, ["pre-commit"], "instalar duas vezes deixou mais de um evento")

        ok = self.commit()
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertIn("HOOK CHECK PASSED", ok.stdout + ok.stderr)

        hook = self.repo / ".git" / "hooks" / "commit-msg"
        hook.chmod(hook.stat().st_mode & ~(stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH))
        bad = self.commit()
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("HOOK CHECK FAILED", bad.stdout + bad.stderr)
        hook.chmod(hook.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

        git(self.repo, self.env, "config", "--local", "core.hooksPath", "nochain")
        (self.repo / "nochain").mkdir()
        nochain = self.commit()
        self.assertNotEqual(nochain.returncode, 0)
        self.assertIn("HOOK CHECK FAILED", nochain.stdout + nochain.stderr)
        self.assertIn("does not chain", nochain.stdout + nochain.stderr)
        git(self.repo, self.env, "config", "--local", "--unset", "core.hooksPath")

    def test_g_old_git_fails_and_does_not_skip(self) -> None:
        fake_bin = self.root / "fakebin"
        fake_bin.mkdir()
        write_exec(
            fake_bin / "git",
            "#!/bin/sh\nif [ \"$1\" = \"--version\" ]; then echo 'git version 2.40.0'; exit 0; fi\n"
            f"exec {REAL_GIT} \"$@\"\n",
        )
        env = dict(self.env)
        env["PATH"] = f"{fake_bin}{os.pathsep}{self.env['PATH']}"
        p = self.install(env)
        self.assertNotEqual(p.returncode, 0, "git antigo nao falhou: " + p.stdout + p.stderr)
        self.assertIn("2.54", p.stdout + p.stderr)
        events = git(self.repo, self.env, "config", "--get-all", f"{HOOKCHECK_KEY}.event").stdout.strip()
        self.assertEqual(events, "", "com git antigo a configuracao nao deveria ter sido gravada")


class SessionCheckTests(unittest.TestCase):
    """(h) o aviso de SessionStart: silencioso quando passa, JSON quando falha."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.env = make_env(self.root, {"CLAUDE_PROJECT_DIR": str(self.root / "h")})
        self.repo = make_repo(self.root, self.env, "h")
        (self.repo / "tools" / "ci" / "local").mkdir(parents=True)
        shutil.copy(CHECK, self.repo / "tools" / "ci" / "local" / "check_hook.sh")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_session(self) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["python3", str(SESSION)], cwd=self.repo,
            env=self.env, capture_output=True, text=True, timeout=120,
        )

    def test_h_silent_when_hooks_pass_and_json_when_they_fail(self) -> None:
        install_hooks_by_hand(self.repo)
        ok = self.run_session()
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(ok.stdout, "", "sem falha, o aviso deveria sair vazio")

        (self.repo / ".git" / "hooks" / "commit-msg").unlink()
        bad = self.run_session()
        self.assertEqual(bad.returncode, 0, bad.stdout + bad.stderr)
        out = json.loads(bad.stdout)
        specific = out["hookSpecificOutput"]
        self.assertEqual(specific["hookEventName"], "SessionStart")
        self.assertTrue(specific["additionalContext"].strip())
        self.assertIn("tools/git-hooks/install.py", out["systemMessage"])


if __name__ == "__main__":
    unittest.main()
