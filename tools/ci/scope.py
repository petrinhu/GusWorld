# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Decides what a run of build.yml has to prove, and checks at the end that it was proved.

`scope.py decide` writes these values to GITHUB_OUTPUT:
- closing: the complete run, on main, on a tag, on a pull request that is not a draft (its branch
  pushes included) and by hand with modo=completo. Any other run proves the smallest set.
- code: false when only text changed since `base`, or when a closing run finds a complete green run
  of the same tree. The tree is compared with git, never read from the other run. A difference in
  text alone is accepted, because nothing in the code job reads a text file.
- lint_base: commit to compare with, to lint only the touched files. Empty: every file.
- selftest: a CI tool, or the data of its proof, changed since `base`.
- cve: an image or the scan changed since `base`. Never on main or on a tag: cve.yml covers them.
- base: the nearest green ancestor. A green run covers everything that changed since its own base,
  so a push of text after a red one still runs the code. No base, or any error: everything runs.

`scope.py touched <list> <commit>` keeps in a list of sources only the files that changed since the
commit, and writes run=false when none did. An empty commit keeps the whole list.

`scope.py verify` closes a complete run: it reads the results of the jobs (NEEDS) and fails when a
job failed, was cancelled, was skipped or ran against the decision, or when a decision was lost.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from itertools import islice
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = "build.yml"
# Names of jobs, as the API shows them. The self-test compares them with the workflows.
FEDORA = "Fedora (GCC) / Decisão, build, testes e portões na mesma imagem"
FINAL = "CI final"
OTHERS = "Windows (MSVC)"  # `CI final` is green only with the whole matrix green, so one entry stands for it
JOBS = {"fedora", "build", "cve"}

# What is text. Everything else is code: a new kind of file runs the code until someone names it here.
# Checked on 28/12/2026: neither the build, nor a test, nor a gate of the code job reads these paths,
# except for the C and C++ sources, which the lint gates enumerate in the whole tree.
TEXT_FOLDERS = ("docs/", "resources/", "assets/", "LICENSES/")
TEXT_FILES = ("LICENSE", "NOTICE")
SOURCES = (".c", ".cc", ".cpp", ".cxx", ".C", ".c++", ".h", ".hh", ".hpp", ".hxx", ".h++", ".ipp", ".inl", ".tpp",
           ".cppm", ".ixx", ".inc")

SELFTEST = ("tools/ci/", ".github/", "tests/fixtures/", ".clang-format", ".clang-tidy")
# The images of the other workflows are the ones of cve.yml: the self-test compares them.
CVE = ("tools/ci/env/", "tools/ci/cve/", "tools/ci/fetch_verified.sh", ".github/workflows/cve.yml")


def is_code(path: str) -> bool:
    if path.endswith(SOURCES):
        return True
    root_manual = "/" not in path and path.endswith(".md")
    return not (path.startswith(TEXT_FOLDERS) or path in TEXT_FILES or root_manual)


def lints_alone(path: str) -> bool:
    """A .cpp reaches only itself. A header, a policy or the build reaches files that did not change."""
    return not is_code(path) or (path.endswith(".cpp") and "\n" not in path)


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
        if FEDORA in passed(repository, run):
            return run["head_sha"]
    return ""


def find_complete(repository: str, runs: list[dict]) -> str:
    """Id of a complete green run over this same tree, text aside. Empty: none."""
    for run in runs:
        known = git("cat-file", "-e", f"{run['head_sha']}^{{commit}}").returncode == 0
        if known and not any(map(is_code, changed(run["head_sha"]))) and {FINAL, OTHERS} <= passed(repository, run):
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

    def since_base(prefixes: tuple[str, ...]) -> bool:
        return paths is None or any(path.startswith(prefixes) for path in paths)

    if closing:
        reuse = event != "workflow_dispatch"
        source = attempt("complete run", lambda: find_complete(repository, runs), "") if reuse else ""
        code = not source
        reason = f"complete green run of this tree: {source}" if source else "closing, everything runs"
    else:
        code = paths is None or any(map(is_code, paths))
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
        "lint_base": "" if closing or paths is None or not all(map(lints_alone, paths)) else base,
    }


def touched(listing: Path, base: str) -> bool:
    """Narrows the list of sources in place. The lists write path or ./path."""
    if not base:
        print("no commit to compare with: every listed file is judged")
        return True
    names = set(changed(base))
    kept = [line for line in listing.read_text(encoding="utf-8").splitlines() if line.removeprefix("./") in names]
    listing.write_text("".join(f"{line}\n" for line in kept), encoding="utf-8")
    print("\n".join([f"listed files changed since {base}: {len(kept)}", *kept]))
    return bool(kept)


def verify(needs: dict) -> list[str]:
    """Reasons to fail a complete run. Empty: every job did what the decision asked for."""
    if set(needs) != JOBS:
        return [f"jobs {sorted(needs)} are not the known ones {sorted(JOBS)}"]
    decided = needs["fedora"]["outputs"]
    results = {name: job["result"] for name, job in needs.items()}
    reasons = [f"{name}: {result}" for name, result in results.items() if result in ("failure", "cancelled")]
    if decided.get("closing") != "true":
        reasons.append(f"a complete run was needed, and the decision says closing={decided.get('closing')!r}")
    expected = {"fedora": "true", "build": decided.get("code"), "cve": decided.get("cve")}
    for job, asked in expected.items():
        if asked not in ("true", "false"):
            reasons.append(f"{job}: lost decision")
        elif results[job] != ("success" if asked == "true" else "skipped"):
            reasons.append(f"{job}: the decision was {asked}, the result is {results[job]}")
    return reasons


def write_output(values: dict[str, str]) -> None:
    lines = [f"{name}={value}" for name, value in values.items()]
    print("\n".join(lines))
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write("\n".join(lines) + "\n")


def main(argv: list[str]) -> int:
    match argv[1:]:
        case ["decide"]:
            write_output(decide(dict(os.environ)))
        case ["touched", listing, base]:
            write_output({"run": str(touched(Path(listing), base)).lower()})
        case ["verify"]:
            reasons = verify(json.loads(os.environ["NEEDS"]))
            print("\n".join(f"FAIL: {reason}" for reason in reasons) or "PASS: every job did what was decided")
            return 1 if reasons else 0
        case _:
            print("usage: scope.py decide | touched <list> <commit> | verify", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
