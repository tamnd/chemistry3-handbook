#!/usr/bin/env bash
# The patch release of the day. The workflow Release runs this script on GitHub (.github/workflows/release.yml, docs/releasing.md).
#
# Usage: scripts/patch-release.sh [--dry-run]
#   --dry-run   say what it would release, and change nothing
#
# It needs git with the right to push, and gh with GH_TOKEN and GH_REPO.
set -euo pipefail
cd "$(dirname "$0")/.."

# What a reader gets: a change here is worth a release.
paths=(content figs interactive data labs lean mechanisms refs structures substances thermo)

say() {
  echo "$*"
  if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then echo "$*" >>"$GITHUB_STEP_SUMMARY"; fi
}

# Start a workflow at a branch or a tag, and wait until its run ends. The exit code is the one of the run.
run_and_wait() { # workflow, ref, commit
  local id=""
  gh workflow run "$1" --ref "$2"
  for _ in $(seq 30); do
    sleep 5
    id="$(gh run list --workflow "$1" --commit "$3" --event workflow_dispatch --limit 1 --json databaseId --jq '.[0].databaseId // empty')"
    if [ -n "$id" ]; then break; fi
  done
  if [ -z "$id" ]; then
    say "No run of $1 started at $2."
    return 1
  fi
  gh run watch "$id" --exit-status --interval 15 >/dev/null
}

for attempt in 1 2 3 4 5; do
  git fetch --quiet --force --tags origin main # --force: the tag draft moves
  last="$(git tag --list 'v[0-9]*' --sort=-v:refname | head -n 1)"
  IFS=. read -r major minor patch <<<"${last#v}"
  version="$major.$minor.$((patch + 1))"
  if git diff --quiet "$last" origin/main -- "${paths[@]}"; then
    say "Nothing new for readers since $last, so there is no release."
    exit 0
  fi
  if ! git ls-tree --name-only origin/main changes/ | grep -qv '/README.md$'; then
    say "No change note since $last, so there is no release."
    exit 0
  fi
  if [ "${1:-}" = "--dry-run" ]; then
    say "The next release is v$version, from $(git rev-parse --short origin/main)."
    exit 0
  fi

  branch="release-$version"
  git switch --quiet --force-create "$branch" origin/main
  python3 tools/changes.py join "$version"
  git add --all CHANGELOG.md changes
  git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    commit --quiet --message "Release $version"
  commit="$(git rev-parse HEAD)"
  git push --quiet --force origin "$branch"
  if ! run_and_wait ci.yml "$branch" "$commit"; then
    say "CI is red for v$version at $commit, so there is no release. Repair main, then run this workflow again."
    exit 1
  fi

  # The rules of main ask for a green check on the commit. When main moved in the meantime, the push fails and the work starts again.
  if git push --quiet origin "$commit:refs/heads/main"; then
    git push --quiet origin --delete "$branch"
    git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
      tag --annotate "v$version" --message "Chemistry 3.0 v$version" "$commit"
    git push --quiet origin "v$version"
    run_and_wait books.yml "v$version" "$commit"
    gh release view "v$version" --json url,assets --jq '.url, (.assets[] | "- " + .name)' | while read -r line; do say "$line"; done
    exit 0
  fi
  echo "main moved during attempt $attempt, so the notes are joined again."
done
say "main moved five times during CI, so there is no release. Run this workflow again."
exit 1
