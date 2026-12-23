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

# make_repo <name>: a repo whose .gitattributes marks the four protected areas as
# git-crypt, each with a ciphertext file, and no git-crypt driver configured, exactly
# like a clean CI clone.
make_repo() {
    d="$tmp/$1"
    mkdir -p "$d/docs/_secret" "$d/docs/narrative/deep/stinger" "$d/docs/book" "$d/tools/security"
    git -C "$d" init -q
    cat > "$d/.gitattributes" <<'EOF'
docs/_secret/** filter=git-crypt diff=git-crypt
docs/narrative/deep/stinger/** filter=git-crypt diff=git-crypt
docs/book/** filter=git-crypt diff=git-crypt
tools/security/termos_proibidos.txt filter=git-crypt diff=git-crypt
EOF
    printf 'int main() {}\n' > "$d/main.cpp"
    for f in docs/_secret/a.bin docs/narrative/deep/stinger/a.bin docs/book/a.bin tools/security/termos_proibidos.txt; do
        printf '\000GITCRYPT\000nonce-and-ciphertext' > "$d/$f"
    done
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

# Good case: the four areas ciphertext, clean config. Must pass.
good="$(make_repo good)"
expect "clean clone with ciphertext in the four areas passes" 0 "$good"

# Good case: a non-secret LFS binary (plaintext here, no git-crypt) is outside the
# four areas and must not be judged by the secret rules. Must pass.
lfs_ok="$(make_repo lfs_ok)"
mkdir -p "$lfs_ok/resources"
printf 'PNG sem cifra, mas fora das areas\n' > "$lfs_ok/resources/x.png"
printf 'resources/**/*.png filter=lfs diff=lfs merge=lfs -text\n' >> "$lfs_ok/.gitattributes"
git -C "$lfs_ok" add -A
expect "non-secret LFS binary outside the four areas passes" 0 "$lfs_ok"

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

# Bad: an LFS rule written AFTER the git-crypt rule wins (last match) and takes a
# binary out of git-crypt inside docs/_secret. Must reject, even though a.bin is
# still encrypted: the area holds a file that is not git-crypt.
lfs_win="$(make_repo lfs_win)"
printf 'docs/**/*.png filter=lfs diff=lfs merge=lfs -text\n' >> "$lfs_win/.gitattributes"
printf '\000GITCRYPT\000nonce-and-ciphertext' > "$lfs_win/docs/_secret/x.png"
git -C "$lfs_win" add -A
expect "LFS rule after git-crypt takes a file out of docs/_secret rejects" 1 "$lfs_win"

# Bad: an encrypted area with no tracked file at all (docs/book emptied). The
# area-level floor must reject, not pass on the other three areas (L-36).
nobook="$(make_repo nobook)"
git -C "$nobook" rm -q --cached -r docs/book
rm -rf "$nobook/docs/book"
git -C "$nobook" add -A
expect "area docs/book with no encrypted file rejects" 1 "$nobook"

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
git -C "$empty" rm -q --cached -r docs tools/security/termos_proibidos.txt
rm -rf "$empty/docs" "$empty/tools/security/termos_proibidos.txt"
printf '' > "$empty/.gitattributes"
git -C "$empty" add -A
expect "zero encrypted areas rejects" 1 "$empty"

# Bad: a protected area written in another case (DOCS/_SECRET) holds plaintext. The
# area rule is case-insensitive (the filesystem of a Windows or macOS clone folds case),
# so the plaintext must be rejected even though no attribute covers it. Must reject.
upper_plain="$(make_repo upper_plain)"
mkdir -p "$upper_plain/DOCS/_SECRET"
printf 'segredo em texto puro\n' > "$upper_plain/DOCS/_SECRET/x.md"
git -C "$upper_plain" add -A
expect "plaintext under DOCS/_SECRET (other case) rejects" 1 "$upper_plain"

# index_as <repo> <path>: puts a git-crypt ciphertext blob at exactly <path> in the index,
# whatever the filesystem does with case. On a case-folding clone (core.ignorecase=true),
# "mkdir DOCS/_SECRET" lands in docs/_secret and "git add" records the canonical spelling,
# so the non-canonical path never reaches the index and the case is never tested.
index_as() {
    local sha
    sha="$(printf '\000GITCRYPT\000nonce-and-ciphertext' | git -C "$1" hash-object -w --stdin)"
    git -C "$1" update-index --add --cacheinfo "100644,$sha,$2"
    # The working file matches the index path, so a rejection can only come from its spelling.
    mkdir -p "$1/$(dirname "$2")"
    printf '\000GITCRYPT\000nonce-and-ciphertext' > "$1/$2"
}

# Bad: a protected area in another case that is git-crypt ciphertext is still rejected:
# only the canonical spelling docs/_secret with the git-crypt filter is accepted.
upper_enc="$(make_repo upper_enc)"
git -C "$upper_enc" config --local core.ignorecase true
printf 'DOCS/_SECRET/** filter=git-crypt diff=git-crypt\n' >> "$upper_enc/.gitattributes"
git -C "$upper_enc" add -A
index_as "$upper_enc" DOCS/_SECRET/y.bin
expect "ciphertext under DOCS/_SECRET (non-canonical spelling) rejects" 1 "$upper_enc"

if [ "$failures" -ne 0 ]; then
    echo "FAIL: $failures self-test case(s) gave the wrong verdict"
    exit 1
fi
echo "PASS: check.sh accepts the clean clone and rejects every bad case"
