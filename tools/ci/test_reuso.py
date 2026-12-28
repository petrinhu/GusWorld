# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Self-test of the green-run reuse (tools/ci/reuso.py). No network.

Each case runs main() end to end over a fake API answer and reads the value that
the workflow would read. Only the first case may reuse; every other one must run.

Usage: python3 -I tools/ci/test_reuso.py -v
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reuso  # noqa: E402

SHA = "a" * 40
REPOSITORY = "owner/game"
SOURCE_ID = 101
OWN_ID = 202


def green_run(**changes: object) -> dict:
    """A run that proves SHA, with the given fields changed."""
    run = {
        "id": SOURCE_ID,
        "head_sha": SHA,
        "event": "push",
        "path": ".github/workflows/build.yml",
        "conclusion": "success",
        "head_repository": {"full_name": REPOSITORY},
    }
    return run | changes


class Reuse(unittest.TestCase):
    def decide(self, *runs: dict, body: bytes | None = None, ref: str = "refs/heads/main") -> str:
        """Run main() and return the value of `origem`, demanding exit code 0."""
        if body is None:
            body = json.dumps({"workflow_runs": list(runs)}).encode()
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "output"
            env = {
                "GITHUB_SHA": SHA,
                "GITHUB_REF": ref,
                "GITHUB_REPOSITORY": REPOSITORY,
                "GITHUB_RUN_ID": str(OWN_ID),
                "GITHUB_OUTPUT": str(output),
            }
            # stdout is captured so that a fake notice never reaches the real run page.
            with (
                mock.patch.dict(os.environ, env),
                mock.patch.object(reuso, "urlopen", return_value=io.BytesIO(body)),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                self.assertEqual(reuso.main(["reuso.py", "build.yml"]), 0)
            name, _, value = output.read_text(encoding="utf-8").strip().partition("=")
        self.assertEqual(name, "origem")
        return value

    def test_hit(self) -> None:
        self.assertEqual(self.decide(green_run()), str(SOURCE_ID))

    def test_hit_on_tag(self) -> None:
        self.assertEqual(self.decide(green_run(), ref="refs/tags/v1"), str(SOURCE_ID))

    def test_other_commit(self) -> None:
        self.assertEqual(self.decide(green_run(head_sha="b" * 40)), "")

    def test_pull_request_event(self) -> None:
        self.assertEqual(self.decide(green_run(event="pull_request")), "")

    def test_other_repository(self) -> None:
        self.assertEqual(self.decide(green_run(head_repository={"full_name": "fork/game"})), "")

    def test_other_workflow(self) -> None:
        self.assertEqual(self.decide(green_run(path=".github/workflows/cve.yml")), "")

    def test_run_not_green(self) -> None:
        self.assertEqual(self.decide(green_run(conclusion="failure")), "")

    def test_own_run(self) -> None:
        self.assertEqual(self.decide(green_run(id=OWN_ID)), "")

    def test_unreadable_api(self) -> None:
        self.assertEqual(self.decide(body=b"<html>502</html>"), "")

    def test_empty_list(self) -> None:
        self.assertEqual(self.decide(), "")

    def test_branch_ref(self) -> None:
        self.assertEqual(self.decide(green_run(), ref="refs/heads/onda-8"), "")


if __name__ == "__main__":
    unittest.main()
