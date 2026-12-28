#!/usr/bin/env bash
# gh-again.sh: the program gh, and the same call once more while the network of the runner fails.
# The workflows Books and Release put it into the path under the name gh. A release run works for hours, and one call that
# does not reach GitHub at its end threw all books of v0.1.17 away. An answer of GitHub, good or bad, is given on at once.
#   GH_REAL   the real gh (default: /usr/bin/gh)
#   GH_WAITS  the seconds before each new try (default: about 45 minutes in all)
set -uo pipefail
real="${GH_REAL:-/usr/bin/gh}"
read -r -a waits <<<"${GH_WAITS:-15 30 60 120 240 300 300 300 300 300 300 300}"

# These errors come before the request goes out, so a second call can never do a thing twice.
again='dial tcp|error connecting to|no such host|TLS handshake timeout|connection refused|network is unreachable'
case "${1:-} ${2:-}" in
  "run watch" | "run view" | "run list" | "pr view" | "issue list" | "release view" | "release upload")
    # These calls only read, or they put the same file in its place again.
    again="$again|i/o timeout|connection reset|unexpected EOF|deadline exceeded|HTTP 50[0234]" ;;
esac

out="$(mktemp)"
err="$(mktemp)"
trap 'rm -f "$out" "$err"' EXIT
for wait in "${waits[@]}" end; do
  "$real" "$@" >"$out" 2>"$err"
  code=$?
  if [ "$code" = 0 ] || [ "$wait" = end ] || ! grep -qE "$again" "$err"; then break; fi
  echo "gh ${1:-} ${2:-}: the network failed, once more in $wait seconds: $(tail -n 1 "$err" | cut -c1-200)" >&2
  sleep "$wait"
done
cat "$out"
cat "$err" >&2
exit "$code"
