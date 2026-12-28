# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Finds the green run of the same workflow that already proved this commit.

A push to main or of a tag usually carries a commit that the work branch already
ran green. The same commit is the same tree and the same workflow file, so the
heavy job does not need to run again.

Writes `origem=<run id>` to GITHUB_OUTPUT, or `origem=` when the job must run.
Any error or doubt gives the empty value and exit code 0: the job runs.

Only runs of the `push` event count, because a push needs write access: a run
started by a fork's pull request can never be the source.

Usage: python3 -I tools/ci/reuso.py <workflow file, for example build.yml>
Reads GITHUB_SHA, GITHUB_REF, GITHUB_REPOSITORY, GITHUB_RUN_ID and GITHUB_OUTPUT.
GH_TOKEN is optional (a public repository answers without it, at a lower rate).
"""

from __future__ import annotations

import json
import os
import sys
from urllib.request import Request, urlopen


def fetch_runs(workflow: str) -> list[dict]:
    """Green push runs of this workflow for GITHUB_SHA, as the API lists them."""
    api = os.environ.get("GITHUB_API_URL", "https://api.github.com")
    url = (
        f"{api}/repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/{workflow}/runs"
        f"?head_sha={os.environ['GITHUB_SHA']}&event=push&status=success"
    )
    request = Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GH_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=20) as answer:
        return json.load(answer)["workflow_runs"]


def proves_this_commit(run: dict, workflow: str) -> bool:
    """Checks every field again, without trusting the filters of the API query."""
    return (
        run["head_sha"] == os.environ["GITHUB_SHA"]
        and run["event"] == "push"
        and run["path"] == f".github/workflows/{workflow}"
        and run["conclusion"] == "success"
        and run["head_repository"]["full_name"] == os.environ["GITHUB_REPOSITORY"]
        and str(run["id"]) != os.environ["GITHUB_RUN_ID"]
    )


def find_source(workflow: str) -> str:
    """Id of the run to reuse, or the empty string."""
    ref = os.environ["GITHUB_REF"]
    if ref != "refs/heads/main" and not ref.startswith("refs/tags/"):
        return ""
    for run in fetch_runs(workflow):
        if proves_this_commit(run, workflow):
            return str(run["id"])
    return ""


def main(argv: list[str]) -> int:
    try:
        source = find_source(argv[1])
    except Exception as error:  # noqa: BLE001 - any failure here means "run everything"
        print(f"reuse check failed, the job runs: {error!r}")
        source = ""
    if source:
        print(f"::notice title=Green run reused::{argv[1]}: this commit is already green in run {source}")
    else:
        print(f"{argv[1]}: no green run to reuse, the job runs")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"origem={source}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
