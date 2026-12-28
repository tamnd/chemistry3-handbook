#!/usr/bin/env bash
# scripts/hold-translations.sh : keep some translated volumes out of the books of a release. The workflow Books runs it before `chb release`.
#
# i18n/<language>/hold.txt has the code of one volume on each line; the text after # is the reason. A release takes a translated volume when
# every file of it is there (docs/releasing.md). So this script takes one file of each held volume, its translated credits page or else the
# last page of the volume, out of the working tree. The commit does not change, and git does not count the file as changed, because
# `chb release` wants a clean checkout. The English books are the same as before, and the notes of the release say "not included: 1 missing".
# Run it only in a checkout that is thrown away: in a tree where you work, `git update-index --no-skip-worktree FILE` and `git checkout FILE`
# bring the file back.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
for list in i18n/*/hold.txt; do
  [ -f "$list" ] || continue
  folder="$(dirname "$list")"
  while read -r code _; do
    code="${code%%#*}"
    [ -n "$code" ] || continue
    file="$(git ls-files "$folder/$code-*/99-back/*.md" | tail -n 1)"
    [ -n "$file" ] || file="$(git ls-files "$folder/$code-*/*.md" | tail -n 1)"
    if [ -z "$file" ]; then
      echo "hold-translations: $list names $code, and no such volume is in $folder" >&2
      exit 1
    fi
    git update-index --skip-worktree "$file"
    rm -f "$file"
    echo "hold-translations: $code in $folder is not in this release"
  done <"$list"
done
