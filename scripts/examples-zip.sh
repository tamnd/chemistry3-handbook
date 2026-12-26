#!/usr/bin/env bash
# Pack the programs of the books and the data that they read into one small zip file.
#
#   scripts/examples-zip.sh REF FILE.zip     scripts/examples-zip.sh v0.1.15 chemistry3-examples-v0.1.15.zip
#   scripts/examples-zip.sh --test [REF]     pack REF (HEAD), unpack it in an empty folder, look for the licence
#                                            files, and run go vet, go test and the first program there
#
# The files come from the commit REF and not from the working tree. The zip file has one folder with the name of the
# zip file, and in it examples/, elements.yaml (a test reads it), the two licences, README.md (examples/README.md) and
# each folder of data/ that a program or the text of F5 names. The workflow books.yml adds the file to each release (docs/releasing.md).
set -euo pipefail
cd "$(dirname "$0")/.."

folders() { # the folders of data/ that the programs of commit $1 or the text of F5 name
  git grep -hoE 'data[/=][A-Z]+[0-9]+/[a-z0-9-]+' "$1" -- 'examples/*.go' 'content/F5-*' | sed 's/^data=/data\//' | sort -u
}

pack() { # commit, zip file
  local name data
  name="$(basename "$2" .zip)"
  data="$(folders "$1")"
  # shellcheck disable=SC2086 # one word for each folder
  git archive --format=zip --prefix="$name/" \
    --add-virtual-file="$name/README.md:$(git show "$1:examples/README.md")" \
    -o "$2" "$1" LICENSE LICENSE-CODE elements.yaml examples ':(exclude)examples/README.md' $data
}

try() ( # commit; the ( ) keep the cd and the trap here
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  pack "$1" "$tmp/chemistry3-examples-test.zip"
  mkdir "$tmp/new"
  python3 -m zipfile -e "$tmp/chemistry3-examples-test.zip" "$tmp/new"
  echo "$(wc -c <"$tmp/chemistry3-examples-test.zip") bytes"
  cd "$tmp/new/chemistry3-examples-test"
  bad=0
  for file in README.md LICENSE LICENSE-CODE; do
    [ -s "$file" ] || { echo "examples-zip: $file is missing" >&2; bad=1; }
  done
  for folder in data/*/*/; do
    for file in LICENSE.md CITATION.md SHA256SUMS; do
      [ -s "$folder$file" ] || { echo "examples-zip: $folder$file is missing" >&2; bad=1; }
    done
  done
  [ "$bad" = 0 ] || exit 1
  cd examples
  "${GO:-go}" vet ./...
  "${GO:-go}" test ./... | { grep -v "no test files" || true; }
  "${GO:-go}" run ./F5/cmd/01-water | tee "$tmp/water.txt"
  grep -q '^H2O ' "$tmp/water.txt"
)

case "${1:-}" in
  --test) try "${2:-HEAD}" ;;
  "" | -*) sed -n '2,10s/^# \{0,1\}//p' "$0" >&2; exit 2 ;;
  *) pack "$1" "${2:?give the name of the zip file}" ;;
esac
