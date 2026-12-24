#!/usr/bin/env bash
# The store of drawings of `chb` on a runner of GitHub (.github/workflows/figures.yml, docs/figures.md, "The drawings on GitHub").
# The name of a drawing in the store is made from its program, its data, its labels, the figure library and the versions of Tectonic and matplotlib.
# So a drawing that is old is never found: `chb` draws the figure again.
#
# Usage: scripts/figure-store.sh name      the first part of the name of the store in the cache of GitHub, with the version of pdftocairo
#        scripts/figure-store.sh start     before the drawing: remember what the store has
#        scripts/figure-store.sh summary   after it: write to the summary of the run how many drawings came from the store and how many are new
#        scripts/figure-store.sh trim      remove the drawings that nothing used since `start`
set -euo pipefail

store="${CHB_FIG_DIR:-${XDG_CACHE_HOME:-$HOME/.cache}/chb/figs}"
mark="${RUNNER_TEMP:-/tmp}/figure-store"

entries() { find "$store" -mindepth 2 -maxdepth 2 -type d ! -name '.*' "$@" 2>/dev/null | sort; }

case "${1:-}" in
name)
  echo "figure-store-$(dpkg-query -W -f '${Version}' poppler-utils | tr -c 'A-Za-z0-9.\n' '-')-"
  ;;
start)
  mkdir -p "$store"
  entries >"$mark.before"
  touch "$mark.start"
  sleep 1 # a drawing that is used from now on is newer than the mark
  echo "$(wc -l <"$mark.before" | tr -d ' ') drawings are in the store"
  ;;
summary)
  entries -newer "$mark.start" >"$mark.used"
  new="$(comm -13 "$mark.before" "$mark.used" | wc -l | tr -d ' ')"
  old="$(comm -12 "$mark.before" "$mark.used" | wc -l | tr -d ' ')"
  line="Drawings: $old came from the store, and $new are new."
  echo "$line"
  if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then echo "$line" >>"$GITHUB_STEP_SUMMARY"; fi
  if [ -n "${GITHUB_OUTPUT:-}" ]; then echo "new=$new" >>"$GITHUB_OUTPUT"; fi
  ;;
trim)
  entries ! -newer "$mark.start" >"$mark.unused"
  while IFS= read -r d; do rm -rf -- "$d"; done <"$mark.unused"
  echo "$(wc -l <"$mark.unused" | tr -d ' ') drawings that no figure uses now are removed"
  ;;
*)
  sed -n '2,9p' "$0"
  exit 2
  ;;
esac
