#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Petrus Alves da Silva Costa
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# TODO item C15, GW-25. Proves that a clean clone (no git-crypt key, no git-crypt
# configuration) receives every git-crypt area as ciphertext, and that the clone
# carries no git-crypt filter configuration of its own.
#
# Usage: check.sh <repo>
# Exit 0 only when every check passes. Prints analisados (tracked files) and
# cifrados (files whose attribute filter is git-crypt), then the verdict.
#
# The four protected areas are listed here explicitly (the same set as is_secret_path
# in tools/tdd/secret_areas.sh, which this script sources for the per-file rule). A
# protected path must carry filter=git-crypt, whatever the attribute order says: an
# LFS rule written after the git-crypt rule wins and would take a binary out of the
# cipher. Each protected area must also hold at least one encrypted file.
# Only the 10-byte git-crypt magic is read from each file, and no byte of content
# is printed: a failure names the path only.
# Limits: it does not detect content moved out of the protected areas, and it reads only
# the 10-byte git-crypt magic of each file; it runs after the push, so a leak is already public.
# A path whose lowercase form matches a protected area must use the canonical spelling
# and carry filter=git-crypt; any other case or attribute fails.
set -eu

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../../tdd/secret_areas.sh
. "$here/../../tdd/secret_areas.sh"

repo="${1:?usage: check.sh <repo>}"

areas=(
    docs/_secret
    docs/narrative/deep/stinger
    docs/book
    tools/security/termos_proibidos.txt
)

fail() {
    echo "FAIL: $1"
    exit 1
}

git -C "$repo" rev-parse --is-inside-work-tree >/dev/null 2>&1 \
    || fail "$repo is not a git work tree"

# 1. Clean clone: no git-crypt filter configured anywhere. "git config --get-regexp"
#    exits 1 when nothing matches, which is the expected case; any other failure stops.
rc=0
cfg="$(git -C "$repo" config --get-regexp '^filter\.git-crypt\.' 2>/dev/null)" || rc=$?
case "$rc" in
    0) fail "clone is not clean: git-crypt filter keys set: $(printf '%s\n' "$cfg" | cut -d' ' -f1 | tr '\n' ' ')" ;;
    1) ;;
    *) fail "git config could not be read (rc=$rc)" ;;
esac

# 2. Walk every tracked file and its filter attribute. NUL separators keep odd paths intact.
analisados=0
cifrados=0
falhas=0
expected_magic='00474954435259505400' # "\0GITCRYPT\0", the 10-byte header (git-crypt commands.cpp)
area_enc=()
for _ in "${areas[@]}"; do area_enc+=(0); done

while IFS= read -r -d '' path \
    && IFS= read -r -d '' attr \
    && IFS= read -r -d '' value; do
    analisados=$((analisados + 1))

    encrypted=0
    [ "$attr" = filter ] && [ "$value" = git-crypt ] && encrypted=1

    # A protected path that is not git-crypt is a plaintext leak, whatever the attribute says.
    if [ "$encrypted" -eq 0 ] && is_secret_path "$path"; then
        echo "protected path without git-crypt ($attr=$value): $path"
        falhas=$((falhas + 1))
        continue
    fi
    # Case-insensitive area match (clones on case-folding filesystems): a path in another
    # spelling of a protected area fails, encrypted or not, because only the canonical
    # spelling with filter=git-crypt is accepted.
    path_lower="$(printf '%s' "$path" | tr '[:upper:]' '[:lower:]')"
    if is_secret_path "$path_lower" && ! is_secret_path "$path"; then
        echo "protected area in non-canonical spelling ($attr=$value): $path"
        falhas=$((falhas + 1))
        continue
    fi
    [ "$encrypted" -eq 1 ] || continue
    cifrados=$((cifrados + 1))

    for i in "${!areas[@]}"; do
        case "$path" in
            "${areas[$i]}"|"${areas[$i]}"/*) area_enc[i]=$((area_enc[i] + 1)) ;;
        esac
    done

    work="$repo/$path"
    if [ ! -f "$work" ]; then
        echo "not checked out: $path"
        falhas=$((falhas + 1))
        continue
    fi
    magic="$(head -c 10 -- "$work" | od -An -tx1 | tr -d ' \n')"
    if [ "$magic" != "$expected_magic" ]; then
        echo "not ciphertext (plaintext in an encrypted area): $path"
        falhas=$((falhas + 1))
    fi
done < <(git -C "$repo" ls-files -z | git -C "$repo" check-attr --stdin -z filter)

# Per-area floor: every protected area must hold at least one encrypted file.
for i in "${!areas[@]}"; do
    if [ "${area_enc[i]}" -eq 0 ]; then
        echo "protected area with no encrypted file: ${areas[$i]}"
        falhas=$((falhas + 1))
    fi
done

echo "analisados=$analisados cifrados=$cifrados falhas=$falhas"

# 3. Floor (L-36): a scan that finds no encrypted area is a broken scan, not a clean tree.
[ "$cifrados" -gt 0 ] || fail "zero git-crypt areas found by the attributes"
[ "$falhas" -eq 0 ] || fail "$falhas encrypted file(s) not ciphertext or not checked out, or protected path/area not under git-crypt"

echo "PASS: $cifrados git-crypt file(s) arrive as ciphertext in a clean clone"
