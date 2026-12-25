#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# Judges the ctest inventory of the sanitizers build. Single responsibility: the count
# of registered tests and the red proofs, from the inventory to a verdict.
#
# The registered proof set must equal the listed set because a proof the gate does not
# know about can be added or dropped without any verdict noticing, so the gate would
# pass with an unchecked red proof.
#
# Why the verdict is written this way:
#   ctest -N exits 0 even with zero tests, so the count is read from the value, and
#   zero fails on purpose: an empty scan is a broken scan (L-36).
#   The red proofs must be registered by name. Without them the suite runs under
#   the sanitizers and the gate can pass with no red proof (L-36).
#
# Usage: judge_inventory.sh <inventory>
#   <inventory> is the output of "ctest -N", written by the workflow before this call.
# Exit 0 only when the count is above zero, every listed proof is registered once, and
# the proofs matching the sanitizer pattern are exactly the listed ones.
set -eu

inventory="${1:?inventory path missing}"

# The single list of red proofs. Its size is the expected total.
proofs=(
  sanitizer_heap_buffer_overflow_is_detected
  sanitizer_signed_overflow_is_detected
  sanitizer_leak_is_detected
)
expected="${#proofs[@]}"

total="$(sed -n 's/^Total Tests: //p' "$inventory")"
echo "registered tests: ${total:-<unreadable>}"
case "$total" in
  ''|*[!0-9]*)
    echo "FAIL: the test count is missing or not a number"
    exit 1
    ;;
esac
if [ "$total" -eq 0 ]; then
  echo "FAIL: zero tests registered"
  exit 1
fi
# Every listed proof must be registered exactly once.
found_count=0
for name in "${proofs[@]}"; do
  found="$(grep -c ": $name\$" "$inventory" || true)"
  if [ "${found:-0}" -eq 1 ]; then
    found_count=$((found_count + 1))
    echo "proof found: $name"
  else
    echo "proof MISSING: $name (matches: ${found:-0})"
  fi
done
echo "proof tests found: $found_count of $expected"
if [ "$found_count" -ne "$expected" ]; then
  echo "FAIL: a proof test is not registered"
  exit 1
fi
# The sanitizer-pattern proofs registered must be exactly the listed ones.
registered="$(grep -cE ': sanitizer_[a-z0-9_]*_is_detected$' "$inventory" || true)"
echo "proof set: $registered registered by pattern, $expected listed"
unlisted=0
while IFS= read -r reg; do
  listed=0
  for name in "${proofs[@]}"; do
    if [ "$reg" = "$name" ]; then listed=1; fi
  done
  if [ "$listed" -eq 0 ]; then
    unlisted=$((unlisted + 1))
    echo "FAIL: unlisted proof registered: $reg"
  fi
done < <(sed -n 's/^.*: \(sanitizer_[a-z0-9_]*_is_detected\)$/\1/p' "$inventory")
if [ "$registered" -ne "$expected" ] && [ "$unlisted" -eq 0 ]; then
  echo "FAIL: registered proof count $registered differs from listed $expected"
  exit 1
fi
if [ "$unlisted" -ne 0 ]; then
  exit 1
fi
