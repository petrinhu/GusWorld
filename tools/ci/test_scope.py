# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Self-test of tools/ci/scope.py. No network: the API is faked, git is a real temporary repository.

Usage: python3 -I tools/ci/test_scope.py -v
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scope  # noqa: E402

REPOSITORY = "owner/game"
BRANCH = "refs/heads/work"
MAIN = "refs/heads/main"
OWN_ID = 999
GIT_ENV = {
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
}


class Case(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.runs: list[dict] = []
        self.jobs: dict[int, list[dict]] = {}
        self.pulls: list[dict] = []
        self.broken: set[str] = set()
        self.git("init", "-q", "-b", "work")
        self.first = self.commit("core/a.cpp", "core/a.hpp", "docs/a.md", "tools/ci/env/fedora.sh")

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=self.root, env=os.environ | GIT_ENV, check=True, capture_output=True, text=True
        ).stdout.strip()

    def commit(self, *paths: str) -> str:
        for path in paths:
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("a", encoding="utf-8") as file:
                file.write("line\n")
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "c")
        return self.git("rev-parse", "HEAD")

    def green(self, sha: str, full: bool = False, jobs: tuple[str, ...] = (), **changes: object) -> None:
        """Adds a green run on sha, newest first, with the jobs of a small or of a complete run."""
        number = len(self.runs) + 1
        run = {
            "id": number,
            "head_sha": sha,
            "event": "push",
            "path": ".github/workflows/build.yml",
            "conclusion": "success",
            "head_repository": {"full_name": REPOSITORY},
        }
        self.runs.insert(0, run | changes)
        names = jobs or ((scope.FEDORA, scope.OTHERS, scope.FINAL) if full else (scope.FEDORA,))
        self.jobs[number] = [{"name": name, "conclusion": "success"} for name in names]

    def api(self, path: str) -> object:
        kind = "pulls" if "/pulls?" in path else "jobs" if "/jobs?" in path else "runs"
        if kind in self.broken:
            raise OSError("502")
        if kind == "pulls":
            return self.pulls
        if kind == "jobs":
            return {"jobs": self.jobs[int(path.split("/runs/")[1].split("/")[0])]}
        return {"workflow_runs": self.runs}

    def decide(self, event: str = "push", ref: str = BRANCH, **env: str) -> dict[str, str]:
        base = {
            "GITHUB_EVENT_NAME": event,
            "GITHUB_REF": ref,
            "GITHUB_REPOSITORY": REPOSITORY,
            "GITHUB_RUN_ID": str(OWN_ID),
        }
        with (
            mock.patch.object(scope, "api", side_effect=self.api),
            mock.patch.object(scope, "ROOT", self.root),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            return scope.decide(base | env)


class Base(Case):
    def test_text_after_red_still_runs_the_code(self) -> None:
        self.green(self.first)
        self.commit("core/a.cpp")  # red: no green run was recorded
        self.commit("docs/a.md")
        answer = self.decide()
        self.assertEqual((answer["code"], answer["base"]), ("true", self.first))

    def test_text_after_green_runs_no_code(self) -> None:
        self.green(self.first)
        self.commit("docs/a.md")
        answer = self.decide()
        self.assertEqual((answer["code"], answer["cve"], answer["selftest"]), ("false", "false", "false"))

    def test_no_green_run_runs_everything_at_the_small_level(self) -> None:
        answer = self.decide()
        self.assertEqual(
            (answer["code"], answer["base"], answer["selftest"], answer["cve"], answer["closing"]),
            ("true", "", "true", "true", "false"),
        )

    def test_unreadable_api_runs_everything(self) -> None:
        self.green(self.first)
        self.commit("docs/a.md")
        self.broken = {"runs"}
        self.assertEqual(self.decide()["code"], "true")

    def test_runs_that_prove_nothing_are_not_a_base(self) -> None:
        other = self.git("commit-tree", "-m", "side", "HEAD^{tree}")
        for case, run in {
            "not an ancestor": {"sha": other},
            "without the job of the gates": {"sha": self.first, "jobs": ("Fedora (GCC)",)},
            "from a fork": {"sha": self.first, "head_repository": {"full_name": "fork/game"}},
            "of another workflow": {"sha": self.first, "path": ".github/workflows/cve.yml"},
            "not green": {"sha": self.first, "conclusion": "failure"},
            "own run": {"sha": self.first, "id": OWN_ID},
        }.items():
            with self.subTest(case):
                self.runs, self.jobs = [], {OWN_ID: [{"name": scope.FEDORA, "conclusion": "success"}]}
                self.green(**run)
                self.assertEqual(self.decide()["base"], "")


class Scope(Case):
    def test_source_change_lints_only_the_touched_files(self) -> None:
        self.green(self.first)
        self.commit("core/a.cpp")
        answer = self.decide()
        self.assertEqual((answer["lint_base"], answer["selftest"], answer["cve"]), (self.first, "false", "false"))

    def test_header_change_lints_everything(self) -> None:
        self.green(self.first)
        self.commit("core/a.hpp")
        self.assertEqual(self.decide()["lint_base"], "")

    def test_ci_change_runs_the_self_tests(self) -> None:
        self.green(self.first)
        self.commit("tools/ci/check_layers.py")
        answer = self.decide()
        self.assertEqual((answer["selftest"], answer["lint_base"], answer["cve"]), ("true", "", "false"))

    def test_image_change_runs_the_cve_scan_except_on_main(self) -> None:
        self.green(self.first)
        self.commit("tools/ci/env/fedora.sh")
        self.assertEqual(self.decide()["cve"], "true")
        self.assertEqual(self.decide(ref=MAIN)["cve"], "false")

    def test_source_moved_to_a_text_folder_counts_as_code(self) -> None:
        self.green(self.first)
        self.git("mv", "core/a.cpp", "docs/a.md.bak")
        self.commit("docs/a.md")
        self.assertEqual(self.decide()["code"], "true")


    def test_only_the_listed_text_is_text(self) -> None:
        text = ("docs/a.md", "docs/x/a.png", "resources/a.md", "assets/a.png", "LICENSES/a.txt", "LICENSE", "README.md")
        code = (
            "core/a.cpp", "engine/a.cpp", "third_party/a.txt", ".gitmodules", "CMakePresets.json", "vcpkg.json",
            "CMakeLists.txt", "content/a.md", "docs/a.cpp", "docs/a.hpp", "core/a\nb.cpp", "docs\n/a", "new-file",
            ".github/workflows/build.yml", ".github/actions/x/action.yml", "tools/ci/scope.py", ".gitattributes",
        )  # fmt: skip
        for path in text + code:
            with self.subTest(path):
                self.assertEqual(scope.is_code(path), path in code)

    def test_odd_names_run_everything(self) -> None:
        self.green(self.first)
        self.commit("core/a\nb.cpp")
        answer = self.decide()
        self.assertEqual((answer["code"], answer["lint_base"]), ("true", ""))


class Closing(Case):
    def test_level_by_event(self) -> None:
        ready = {"draft": False, "head": {"ref": "work", "repo": {"full_name": REPOSITORY}}}
        for case, pulls, env, expected in (
            ("branch without a pull request", [], {}, "false"),
            ("branch with a draft", [ready | {"draft": True}], {}, "false"),
            ("branch with a ready pull request", [ready], {}, "true"),
            ("main", [], {"ref": MAIN}, "true"),
            ("tag", [], {"ref": "refs/tags/v1"}, "true"),
            ("draft event", [], {"event": "pull_request", "DRAFT": "true"}, "false"),
            ("ready event", [], {"event": "pull_request", "DRAFT": "false"}, "true"),
            ("manual, default", [], {"event": "workflow_dispatch", "MODE": "parcial"}, "false"),
            ("manual, complete", [], {"event": "workflow_dispatch", "MODE": "completo"}, "true"),
        ):
            with self.subTest(case):
                self.pulls = pulls
                self.assertEqual(self.decide(**env)["closing"], expected)

    def test_unreadable_pull_requests_close(self) -> None:
        self.broken = {"pulls"}
        self.assertEqual(self.decide()["closing"], "true")

    def test_small_green_run_does_not_close(self) -> None:
        self.green(self.first)
        answer = self.decide(ref=MAIN)
        self.assertEqual((answer["code"], answer["lint_base"], answer["closing"]), ("true", "", "true"))

    def test_complete_run_of_the_same_tree_is_reused(self) -> None:
        self.green(self.first, full=True, event="workflow_dispatch")
        self.git("commit", "-q", "--allow-empty", "-m", "merge")  # other commit, identical tree
        self.assertEqual(self.decide(ref=MAIN)["code"], "false")
        self.assertEqual(self.decide(ref="refs/tags/v1")["code"], "false")

    def test_complete_run_is_reused_over_a_text_difference_only(self) -> None:
        self.green(self.first, full=True)
        self.commit("docs/a.md")
        self.assertEqual(self.decide(ref=MAIN)["code"], "false")
        self.commit("core/a.cpp")
        self.assertEqual(self.decide(ref=MAIN)["code"], "true")

    def test_manual_complete_run_never_reuses(self) -> None:
        self.green(self.first, full=True)
        self.assertEqual(self.decide(event="workflow_dispatch", MODE="completo")["code"], "true")


class Touched(Case):
    def narrow(self, base: str, *listed: str) -> tuple[bool, list[str]]:
        """Narrows a list and returns the answer and what is left of the list."""
        listing = self.root / ".git/list"
        listing.write_text("".join(f"{path}\n" for path in listed), encoding="utf-8")
        with mock.patch.object(scope, "ROOT", self.root), contextlib.redirect_stdout(io.StringIO()):
            answer = scope.touched(listing, base)
        return answer, listing.read_text(encoding="utf-8").splitlines()

    def test_keeps_only_what_changed(self) -> None:
        self.commit("core/b ção.cpp", "docs/a.md")
        self.assertEqual(self.narrow(self.first, "./core/a.cpp", "./core/b ção.cpp"), (True, ["./core/b ção.cpp"]))
        self.assertEqual(self.narrow(self.first, "core/a.cpp", "core/b ção.cpp"), (True, ["core/b ção.cpp"]))
        self.assertEqual(self.narrow(self.first, "core/a.cpp"), (False, []))

    def test_no_base_keeps_the_list(self) -> None:
        self.assertEqual(self.narrow("", "core/a.cpp"), (True, ["core/a.cpp"]))


class Verify(unittest.TestCase):
    def reasons(self, results: dict | None = None, **outputs: object) -> list[str]:
        decided = {"closing": "true", "code": "true", "cve": "false"} | outputs
        found = {
            "fedora": "success",
            "build": "success" if decided["code"] == "true" else "skipped",
            "cve": "success" if decided["cve"] == "true" else "skipped",
        } | (results or {})
        needs = {name: {"result": result, "outputs": {}} for name, result in found.items() if result}
        needs["fedora"]["outputs"] = {key: value for key, value in decided.items() if value is not None}
        return scope.verify(needs)

    def test_green(self) -> None:
        self.assertEqual(self.reasons(), [])
        self.assertEqual(self.reasons(code="false"), [])
        self.assertEqual(self.reasons(cve="true"), [])

    def test_red(self) -> None:
        for case, kwargs in {
            "job failed": {"results": {"build": "failure"}},
            "job cancelled": {"results": {"build": "cancelled"}},
            "job skipped without the decision asking": {"results": {"build": "skipped"}},
            "scan skipped without the decision asking": {"cve": "true", "results": {"cve": "skipped"}},
            "job ran against the decision": {"code": "false", "results": {"build": "success"}},
            "gates failed": {"results": {"fedora": "failure"}},
            "lost code decision": {"code": None},
            "lost cve decision": {"cve": None},
            "lost closing decision": {"closing": None},
            "main decided as a small run": {"closing": "false"},
            "unknown job": {"results": {"new": "skipped"}},
            "missing job": {"results": {"cve": None}},
        }.items():
            with self.subTest(case):
                self.assertNotEqual(self.reasons(**kwargs), [])


class Workflows(unittest.TestCase):
    """What scope.py assumes about the workflows. Read as text: the runner needs no YAML library."""

    def setUp(self) -> None:
        folder = scope.ROOT / ".github/workflows"
        self.files = {path.name: path.read_text(encoding="utf-8") for path in folder.glob("*.yml")}

    def found(self, pattern: str, name: str) -> list[str]:
        return re.findall(pattern, self.files[name], re.MULTILINE)

    def test_the_last_job_needs_every_job(self) -> None:
        jobs = re.findall(r"^  ([\w-]+):", self.files["build.yml"].split("\njobs:\n")[1], re.MULTILINE)
        (needs,) = self.found(r"^    needs: \[(.+)\]$", "build.yml")
        self.assertEqual(set(jobs), scope.JOBS | {"final"})
        self.assertEqual(set(needs.split(", ")), scope.JOBS)

    def test_names_of_the_jobs(self) -> None:
        names = self.found(r"^  fedora:\n    name: (.+)$", "build.yml")
        names += self.found(r"^  portoes:\n    name: (.+)$", "portoes-codigo.yml")
        self.assertEqual(" / ".join(names), scope.FEDORA)
        self.assertEqual(self.found(r"^          - name: (Windows .+)$", "build.yml"), [scope.OTHERS])
        self.assertIn(f"|| '{scope.FINAL}' }}}}", self.files["build.yml"])

    def test_every_image_is_scanned(self) -> None:
        images = {name: set(self.found(r"^ +(?:image|container): ([\w./:@-]+)$", name)) for name in self.files}
        scanned = images.pop("cve.yml")
        self.assertEqual(set().union(*images.values()), scanned)


if __name__ == "__main__":
    unittest.main()
