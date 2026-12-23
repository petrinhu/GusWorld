#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# Lists every .cpp and .hpp of the tree, fixtures excluded, into the file given as argument.
# Single responsibility: build the source list. Zero is a failure: an empty scan is a
# broken scan, not a clean tree (L-36).
# Why the headers are listed: cppcheck analyses a header only when it is passed in the
# list or reached by an #include from a listed source. A header under <layer>/include/ that
# no source includes would pass in silence without this, so the headers are input too.
# Usage: enumerate.sh <sources-list-file>
set -eu -o pipefail

list="${1:?sources list path missing}"

find . \( -name '*.cpp' -o -name '*.hpp' \) -not -path './.git/*' -not -path './tests/fixtures/*' \
  | sort > "$list"
found="$(wc -l < "$list")"
echo "encontrados (.cpp e .hpp fora dos fixtures): ${found}"
cat "$list"

# Self-check, the one that catches a dropped header. judge.sh counts found and analysed from
# the same list, so a header missing from the list would pass green there. Here every header
# under <layer>/include/ must be in the list. It applies only when such a header exists.
# Layer list: the same five names as .clang-tidy (HeaderFilterRegex) and scan.sh (-I loop).
layer_dirs=()
for layer in core content domain app present; do
  if [ -d "$layer/include" ]; then
    layer_dirs+=("./$layer/include")
  fi
done
if [ "${#layer_dirs[@]}" -gt 0 ]; then
  layer_headers="$(find "${layer_dirs[@]}" -name '*.hpp' | wc -l)"
  missing="$(comm -23 <(find "${layer_dirs[@]}" -name '*.hpp' | sort) <(sort "$list"))"
  echo "cabecalhos sob <camada>/include/: ${layer_headers}"
  if [ -n "$missing" ]; then
    echo "FAIL: headers under a layer's include/ are missing from the list:"
    echo "$missing"
    exit 1
  fi
fi

# Harness self-check: tests/harness/*.hpp is test-runner code and must be analysed like any
# other header. A header of that folder missing from the list would pass in silence, so every
# one of them must be in the list. It applies only when the folder exists; zero headers in an
# existing folder is a broken scan (L-36).
if [ -d ./tests/harness ]; then
  harness_headers="$(find ./tests/harness -name '*.hpp' | sort)"
  harness_count="$(printf '%s\n' "$harness_headers" | grep -c . || true)"
  echo "cabecalhos em tests/harness/: ${harness_count}"
  if [ "$harness_count" -eq 0 ]; then
    echo "FAIL: tests/harness exists but holds no header, a broken scan (L-36)"
    exit 1
  fi
  harness_missing="$(comm -23 <(printf '%s\n' "$harness_headers") <(sort "$list"))"
  if [ -n "$harness_missing" ]; then
    echo "FAIL: tests/harness headers are missing from the list:"
    echo "$harness_missing"
    exit 1
  fi
fi

# Layer agreement: the five layer names must be identical in .clang-tidy (HeaderFilterRegex),
# in scan.sh (-I loop) and in this file (layer_dirs loop). Each list is read from its own file.
# A read that does not yield exactly five names fails, so a broken pattern cannot pass as an
# empty agreement (L-36).
here="$(cd "$(dirname "$0")" && pwd)"
layers_from_tidy="$(grep '^HeaderFilterRegex:' .clang-tidy | grep -oE '\([a-z|]+\)/include' \
  | head -n 1 | sed -e 's/^(//' -e 's|)/include$||' | tr '|' '\n' | sort || true)"
layers_from_scan="$(sed -n 's/^for layer in \(.*\); do$/\1/p' "$here/scan.sh" \
  | tr ' ' '\n' | sort || true)"
layers_from_self="$(sed -n 's/^for layer in \(.*\); do$/\1/p' "$0" | tr ' ' '\n' | sort || true)"
count_names() { printf '%s\n' "$1" | grep -c . || true; }
n_tidy="$(count_names "$layers_from_tidy")"
n_scan="$(count_names "$layers_from_scan")"
n_self="$(count_names "$layers_from_self")"
if [ "$n_tidy" -ne 5 ] || [ "$n_scan" -ne 5 ] || [ "$n_self" -ne 5 ]; then
  echo "FAIL: each layer list must hold 5 names (.clang-tidy ${n_tidy}, scan.sh ${n_scan}, enumerate.sh ${n_self})"
  exit 1
fi
if [ "$layers_from_tidy" != "$layers_from_scan" ] || [ "$layers_from_scan" != "$layers_from_self" ]; then
  echo "FAIL: the layer list differs between .clang-tidy, scan.sh and enumerate.sh"
  echo "--- .clang-tidy: $(printf '%s ' $layers_from_tidy)"
  echo "--- scan.sh:     $(printf '%s ' $layers_from_scan)"
  echo "--- enumerate.sh: $(printf '%s ' $layers_from_self)"
  exit 1
fi
echo "camadas (.clang-tidy, scan.sh, enumerate.sh) iguais: ${n_self}"

case "$found" in
  ''|*[!0-9]*)
    echo "FAIL: the source count is missing or not a number"
    exit 1
    ;;
esac
if [ "$found" -eq 0 ]; then
  echo "FAIL: zero sources found"
  exit 1
fi
