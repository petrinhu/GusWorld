#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# Self-test of check.sh (TODO item C15, L-36). Builds synthetic fixture repositories
# in a throwaway directory and checks that check.sh accepts the one good case and
# rejects every bad one. A check that cannot go red is not a gate, so the negatives
# are the point. Exit 0 only when every case gives the expected verdict.
set -eu

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
check="$here/check.sh"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

# make_repo <name>: a repo whose .gitattributes marks docs/_secret/** as git-crypt,
# with no git-crypt driver configured, exactly like a clean CI clone.
make_repo() {
    d="$tmp/$1"
    mkdir -p "$d/docs/_secret"
    git -C "$d" init -q
    printf 'docs/_secret/** filter=git-crypt\n' > "$d/.gitattributes"
    printf 'int main() {}\n' > "$d/main.cpp"
    printf '\000GITCRYPT\000nonce-and-ciphertext' > "$d/docs/_secret/a.bin"
    git -C "$d" add -A
    printf '%s\n' "$d"
}

failures=0
expect() {
    # expect <name> <wanted-rc> <repo>
    local name="$1" want="$2" repo="$3" got=0
    bash "$check" "$repo" >/dev/null 2>&1 || got=$?
    if [ "$got" -eq "$want" ]; then
        echo "ok   $name (rc $got)"
    else
        echo "FAIL $name: wanted rc $want, got rc $got"
        failures=$((failures + 1))
    fi
}

# Good case: ciphertext header, clean config. Must pass.
good="$(make_repo good)"
expect "clean clone with ciphertext passes" 0 "$good"

# Bad: plaintext inside the encrypted area. Must reject.
plain="$(make_repo plain)"
printf 'segredo em texto puro\n' > "$plain/docs/_secret/b.md"
git -C "$plain" add -A
expect "plaintext in docs/_secret rejects" 1 "$plain"

# Bad: a file shorter than the 10-byte header. Must reject.
short="$(make_repo short)"
printf '\000GIT' > "$short/docs/_secret/a.bin"
git -C "$short" add -A
expect "truncated header rejects" 1 "$short"

# Bad: filter.git-crypt.required set in the clone. Must reject (not a clean clone).
req="$(make_repo required)"
git -C "$req" config --local filter.git-crypt.required true
expect "filter.git-crypt.required set rejects" 1 "$req"

# Bad: a smudge driver set in the clone. Must reject (not a clean clone).
smudge="$(make_repo smudge)"
git -C "$smudge" config --local filter.git-crypt.smudge 'git-crypt smudge'
expect "filter.git-crypt.smudge set rejects" 1 "$smudge"

# Bad: no encrypted area at all. The floor must reject, never an empty pass (L-36).
empty="$(make_repo empty)"
git -C "$empty" rm -q --cached -r docs/_secret
rm -rf "$empty/docs/_secret"
git -C "$empty" add -A
expect "zero encrypted areas rejects" 1 "$empty"

if [ "$failures" -ne 0 ]; then
    echo "FAIL: $failures self-test case(s) gave the wrong verdict"
    exit 1
fi
echo "PASS: check.sh accepts the clean clone and rejects every bad case"
