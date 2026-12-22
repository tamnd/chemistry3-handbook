#!/usr/bin/env bash
# One pull request with the new records of the pictures on main whose record is old and whose drawing is right (F010 of `chb check`). The workflow
# Records runs this script each day (.github/workflows/records.yml, docs/figures.md).
#
# Usage: scripts/renew-records.sh [--dry-run]
#   --dry-run   write the new records into the files, and make no pull request
#
# It needs chb, tectonic and pdftocairo, git with the right to push, and gh with GH_TOKEN and GH_REPO.
set -euo pipefail
cd "$(dirname "$0")/.."

branch=old-records-of-main

say() {
  echo "$*"
  if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then echo "$*" >>"$GITHUB_STEP_SUMMARY"; fi
}

new="$(mktemp)"
left="$(mktemp)"
chb figs --renew >"$new" 2>"$left"
if grep -q '^not renewed: ' "$left"; then
  say "These pictures have an old record and another drawing (F003). Run \`chb figs\` for them and look at each one:"
  say "$(sed -n 's/^not renewed: /- /p' "$left")"
fi
count="$(wc -l <"$new" | tr -d ' ')"
if [ "$count" = 0 ]; then
  say "No picture on main has an old record and the right drawing."
  exit 0
fi
say "$count pictures get a new record:"
say "$(sed 's/^/- /' "$new")"
if [ "${1:-}" = "--dry-run" ]; then exit 0; fi

git switch --quiet --force-create "$branch"
git add --all figs
git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
  commit --quiet --message "Renew the records of $count pictures"
commit="$(git rev-parse HEAD)"
git push --quiet --force origin "$branch" # the branch belongs to this script
title="Renew the records of $count pictures"
body="A helper or a data file changed after these pictures were drawn. \`chb figs --renew\` drew each one again on $(date -u +%Y-%m-%d) and found the same drawing, so only the hash in the record is new.

$(sed 's/^/- /' "$new")"
number="$(gh pr list --head "$branch" --state open --json number --jq '.[0].number // empty')"
if [ -n "$number" ]; then
  gh pr edit "$number" --title "$title" --body "$body" >/dev/null
else
  gh pr create --base main --head "$branch" --title "$title" --body "$body" >/dev/null
  number="$(gh pr list --head "$branch" --state open --json number --jq '.[0].number // empty')"
fi
say "The pull request is https://github.com/$GH_REPO/pull/$number"

# A pull request made with the token of a workflow starts no CI. So the script starts it, and puts the result on the commit, as scripts/patch-release.sh does.
gh workflow run ci.yml --ref "$branch"
run=""
for _ in $(seq 30); do
  sleep 5
  run="$(gh run list --workflow ci.yml --commit "$commit" --event workflow_dispatch --limit 1 --json databaseId --jq '.[0].databaseId // empty')"
  if [ -n "$run" ]; then break; fi
done
if [ -z "$run" ]; then
  say "No run of CI started at $branch."
  exit 1
fi
state=success
gh run watch "$run" --exit-status --interval 15 >/dev/null || state=failure
gh api "repos/$GH_REPO/statuses/$commit" -f state="$state" -f context=check -f description="CI ended with $state on this commit" \
  -f target_url="https://github.com/$GH_REPO/actions/runs/$run" --silent
say "CI ended with $state: https://github.com/$GH_REPO/actions/runs/$run"
[ "$state" = success ]
