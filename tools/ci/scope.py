# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Decides what a run of build.yml has to prove, and checks at the end that it was proved.

`scope.py decide` writes these values to GITHUB_OUTPUT:
- closing: the complete run, on main, on a tag, on a pull request that is not a draft (its branch
  pushes included) and by hand with modo=completo. Any other run proves the smallest set.
- code: false when only text changed since `base`, or when a closing run finds a complete green run
  of the same tree. The tree is compared with git, never read from the other run. A difference in
  text alone is accepted, because no test reads a text file.
- entries: the build matrix of this run, from build_entries.json.
- lint_base: commit to compare with, to lint only the touched files. Empty: every file.
- selftest: a CI tool, or the data of its proof, changed since `base`.
- cve: an image or the scan changed since `base`. Never on main or on a tag: cve.yml covers them.
- base: the nearest green ancestor. A green run covers everything that changed since its own base,
  so a push of text after a red one still runs the code. No base, or any error: everything runs.

`scope.py verify` reads the results of the jobs (NEEDS) and fails when a job failed, was cancelled,
was skipped or ran against the decision, or when a decision was lost.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from itertools import islice
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
ENTRIES = json.loads(Path(__file__).with_name("build_entries.json").read_text(encoding="utf-8"))
SMALL = "Fedora (GCC)"
WORKFLOW = "build.yml"
# Names of the final job in build.yml. A run without one of them never becomes a base.
PARTIAL = "CI parcial (falta o fechamento)"
FINAL = "CI final"
CODE_JOBS = ("build", "portoes", "camadas")

# Positive lists on purpose: a new kind of file stays out until someone names it here.
CODE = re.compile(
    r"(core|content|domain|app|present|tests|cmake|tools/ci|\.github/workflows)/.+"
    r"|CMakeLists\.txt|\.clang-format|\.clang-tidy|\.gitattributes"
)
# A header reaches sources that did not change, and the policy and the build reach all of them.
LINT_ALL = re.compile(
    r".+\.(h|hh|hpp|hxx|h\+\+|ipp|inl|tpp|inc)|(.+/)?CMakeLists\.txt|(cmake|tools/ci|\.github/workflows)/.+"
    r"|\.clang-format|\.clang-tidy|\.gitattributes"
)
SELFTEST = re.compile(r"(tools/ci|\.github/workflows|tests/fixtures)/.+|\.clang-format|\.clang-tidy")
CVE = re.compile(r"tools/ci/(env|cve)/.+|tools/ci/fetch_verified\.sh|\.github/workflows/cve\.yml")


def entries(closing: bool) -> list[dict]:
    return ENTRIES if closing else [entry for entry in ENTRIES if entry["name"] == SMALL]


def api(path: str) -> object:
    request = Request(
        f"{os.environ.get('GITHUB_API_URL', 'https://api.github.com')}/{path}",
        headers={"Accept": "application/vnd.github+json"},
    )
    if os.environ.get("GH_TOKEN"):
        request.add_header("Authorization", f"Bearer {os.environ['GH_TOKEN']}")
    with urlopen(request, timeout=20) as answer:
        return json.load(answer)


def git(*args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, timeout=60)


def changed(commit: str) -> list[str]:
    """Paths that differ between the two trees. A rename counts as both of its names."""
    answer = git("diff", "--name-only", "--no-renames", "-z", commit, "HEAD")
    answer.check_returncode()
    return [path for path in answer.stdout.decode("utf-8", "surrogateescape").split("\0") if path]


def touches(pattern: re.Pattern[str], paths: list[str]) -> bool:
    return any(pattern.fullmatch(path) for path in paths)


def green_runs(repository: str, own_id: str) -> list[dict]:
    """Green runs of this workflow, newest first. Every field is checked again, not only queried."""
    answer = api(f"repos/{repository}/actions/workflows/{WORKFLOW}/runs?status=success&per_page=100")
    return [
        run
        for run in answer["workflow_runs"]
        if run["conclusion"] == "success"
        and run["path"] == f".github/workflows/{WORKFLOW}"
        and (run["head_repository"] or {}).get("full_name") == repository
        and str(run["id"]) != own_id
    ]


def passed(repository: str, run: dict) -> set[str]:
    answer = api(f"repos/{repository}/actions/runs/{int(run['id'])}/jobs?per_page=100")
    return {job["name"] for job in answer["jobs"] if job["conclusion"] == "success"}


def find_base(repository: str, runs: list[dict]) -> str:
    ancestors = (r for r in runs if git("merge-base", "--is-ancestor", r["head_sha"], "HEAD").returncode == 0)
    for run in islice(ancestors, 10):  # each one costs an API call
        if passed(repository, run) & {PARTIAL, FINAL}:
            return run["head_sha"]
    return ""


def find_complete(repository: str, runs: list[dict]) -> str:
    """Id of a complete green run over this same tree, text aside. Empty: none."""
    wanted = {FINAL} | {entry["name"] for entry in ENTRIES}
    for run in runs:
        known = git("cat-file", "-e", f"{run['head_sha']}^{{commit}}").returncode == 0
        if known and not touches(CODE, changed(run["head_sha"])) and wanted <= passed(repository, run):
            return str(run["id"])
    return ""


def has_ready_pull_request(repository: str, ref: str) -> bool:
    branch = ref.removeprefix("refs/heads/")
    head = quote(f"{repository.split('/')[0]}:{branch}", safe=":")
    return any(not pull["draft"] for pull in api(f"repos/{repository}/pulls?state=open&head={head}"))


def is_closing(event: str, ref: str, repository: str, env: dict) -> bool:
    if event == "pull_request":
        return env.get("DRAFT") != "true"
    if event == "workflow_dispatch":
        return env.get("MODE") == "completo"
    return on_main_or_tag(ref) or has_ready_pull_request(repository, ref)


def on_main_or_tag(ref: str) -> bool:
    return ref == "refs/heads/main" or ref.startswith("refs/tags/")


def attempt(what: str, action, fallback):
    """An error never decides less work: it is printed, and the fallback is the larger set."""
    try:
        return action()
    except Exception as error:  # noqa: BLE001 - any failure here means "run everything"
        print(f"{what}: {error!r}")
        return fallback


def decide(env: dict) -> dict[str, str]:
    event, ref, repository = env["GITHUB_EVENT_NAME"], env["GITHUB_REF"], env["GITHUB_REPOSITORY"]
    closing = attempt("pull request state", lambda: is_closing(event, ref, repository, env), True)
    runs = attempt("green runs", lambda: green_runs(repository, env["GITHUB_RUN_ID"]), [])
    base = attempt("base", lambda: find_base(repository, runs), "")
    paths = attempt("diff", lambda: changed(base), None) if base else None

    def since_base(pattern: re.Pattern[str]) -> bool:
        return paths is None or touches(pattern, paths)

    if closing:
        reuse = event != "workflow_dispatch"
        source = attempt("complete run", lambda: find_complete(repository, runs), "") if reuse else ""
        code = not source
        reason = f"complete green run of this tree: {source}" if source else "closing, everything runs"
    else:
        code = since_base(CODE)
        reason = f"compared with {base}" if paths is not None else "no green ancestor, everything runs"
    decided = {
        "closing": closing,
        "code": code,
        "selftest": code and since_base(SELFTEST),
        "cve": not on_main_or_tag(ref) and since_base(CVE),
    }
    print(f"::notice title=Scope::{reason}")
    return {name: str(value).lower() for name, value in decided.items()} | {
        "base": base,
        "lint_base": "" if closing or since_base(LINT_ALL) else base,
        "entries": json.dumps(entries(closing)),
    }


def verify(needs: dict, event: str, ref: str) -> list[str]:
    """Reasons to fail. Empty: every job did what the decision asked for."""
    decided = needs["decide"]["outputs"]
    results = {name: job["result"] for name, job in needs.items()}
    reasons = [f"{name}: {result}" for name, result in results.items() if result in ("failure", "cancelled")]
    if results["decide"] != "success":
        reasons.append("the decision job did not finish")
    reasons += [
        f"lost decision: {name}" for name in ("closing", "code", "cve") if decided.get(name) not in ("true", "false")
    ]
    closing = decided.get("closing") == "true"
    if event == "push" and on_main_or_tag(ref) and not closing:
        reasons.append("main or a tag without the complete run")
    if decided.get("entries") != json.dumps(entries(closing)):
        reasons.append("the build matrix is not the one of this kind of run")
    expected = {job: decided.get("code") for job in CODE_JOBS} | {"cve": decided.get("cve")}
    for job, asked in expected.items():
        wanted = "success" if asked == "true" else "skipped"
        if results[job] != wanted:
            reasons.append(f"{job}: expected {wanted}, got {results[job]}")
    return reasons


def main(argv: list[str]) -> int:
    if argv[1:] == ["decide"]:
        lines = [f"{name}={value}" for name, value in decide(dict(os.environ)).items()]
        print("\n".join(lines))
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            output.write("\n".join(lines) + "\n")
        return 0
    if argv[1:] == ["verify"]:
        reasons = verify(
            json.loads(os.environ["NEEDS"]), os.environ["GITHUB_EVENT_NAME"], os.environ["GITHUB_REF"]
        )
        print("\n".join(f"FAIL: {reason}" for reason in reasons) or "PASS: every job did what was decided")
        return 1 if reasons else 0
    print("usage: scope.py decide|verify", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
