#!/usr/bin/env bash
# Is there a green run of the workflow Figures that drew every picture again with the figure library of this commit? A minor release needs one
# (docs/releasing.md). It prints the run, or says what to do and ends with 1. It needs gh with GH_TOKEN and GH_REPO.
#
# Usage: scripts/full-draw.sh [COMMIT]
set -euo pipefail

commit="$(git rev-parse "${1:-HEAD}^{commit}")"
library() { git show "$1:EDITION" | sed -n 's/^agent_version:[[:space:]]*//p' | sed 's/[[:space:]]*#.*$//; s/"//g' | head -n 1; } # chb.figlib comes with chb

want="$(library "$commit")"
if [ -z "$want" ]; then
  echo "EDITION at ${commit:0:9} names no agent_version"
  exit 1
fi
runs="$(gh run list --workflow figures.yml --branch main --status success --limit 60 --json displayTitle,headSha,url \
  --jq '.[] | select(.displayTitle == "Figures, all drawn again") | "\(.headSha) \(.url)"')"
while read -r sha url; do
  if [ -n "$sha" ] && git cat-file -e "$sha^{commit}" 2>/dev/null && [ "$(library "$sha")" = "$want" ]; then
    echo "All pictures were drawn again with chb $want at ${sha:0:9}: $url"
    exit 0
  fi
done <<<"$runs"
echo "No green run drew all pictures again with chb $want. Start one on main and wait for it: gh workflow run figures.yml -f all=true"
exit 1
