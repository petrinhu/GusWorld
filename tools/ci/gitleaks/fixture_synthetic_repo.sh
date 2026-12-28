#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# Builds the synthetic repository of the red proofs, halves 1 and 3: one fabricated key, in one commit
# or, with "merge", only in a merge commit whose two parents do not have it.
# Single responsibility: build the fixture. It never scans and never judges.
# Usage: fixture_synthetic_repo.sh <new-repo-dir> [merge]
# The directory must not exist yet. The key is generated at runtime, printed nowhere, and
# written only into this disposable repository.
set -eu

repo="${1:?new repository directory missing}"
mkdir "$repo"
git init -q -b main "$repo"
as_ci=(-c user.name=ci -c user.email=ci@example.invalid)
if [ "${2:-}" = merge ]; then
  echo clean > "$repo/clean.txt"
  git -C "$repo" add clean.txt
  git -C "$repo" "${as_ci[@]}" commit -q -m "test: first parent"
  second=$(git -C "$repo" "${as_ci[@]}" commit-tree -p HEAD -m "test: second parent" 'HEAD^{tree}')
fi
# Generated here, never printed, never committed to this repository.
key=$(python3 -c 'import secrets; print("AKIA" + "".join(secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ234567") for _ in range(16)))')
if [ "${#key}" -ne 20 ]; then echo "synthetic key has the wrong length"; exit 1; fi
printf 'aws_access_key_id = %s\n' "$key" > "$repo/fixture.txt"
git -C "$repo" add fixture.txt
if [ -n "${second:-}" ]; then
  merge=$(git -C "$repo" "${as_ci[@]}" commit-tree -p HEAD -p "$second" \
    -m "test: synthetic key only in the merge" "$(git -C "$repo" write-tree)")
  git -C "$repo" update-ref HEAD "$merge"
  exit 0
fi
git -C "$repo" "${as_ci[@]}" commit -q -m "test: synthetic fixture for the red proof"
