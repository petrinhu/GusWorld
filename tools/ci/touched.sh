#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# Narrows a list of sources to the files that differ from a commit, so a lint gate judges only
# what changed. Without a commit, or when it cannot be read, the list stays whole.
# Writes run=true to GITHUB_OUTPUT, or run=false when no listed file changed.
#
# Usage: touched.sh <sources-list-file> <commit, may be empty>
set -eu -o pipefail

list="${1:?sources list path missing}"
base="${2-}"
run=true

if [ -z "$base" ]; then
  echo "no commit to compare with: every listed file is judged"
elif ! { git cat-file -e "${base}^{commit}" 2>/dev/null || git fetch -q --depth=1 origin "$base"; } \
  || ! changed="$(git -c core.quotePath=false diff --name-only --no-renames "$base" HEAD)"; then
  echo "cannot compare with ${base}: every listed file is judged"
else
  # The lists of clang-tidy and cppcheck write ./path, the one of clang-format writes path.
  kept="$(printf '%s\n' "$changed" | sed 'p; s|^|./|' | grep -Fxf - "$list" || true)"
  if [ -n "$kept" ]; then
    printf '%s\n' "$kept" > "$list"
  else
    run=false
  fi
  echo "listed files changed since ${base}:"
  printf '%s\n' "${kept:-none}"
fi
echo "run=${run}" >> "$GITHUB_OUTPUT"
