#!/usr/bin/env bash
# The patch release of the day. The workflow Release runs this script on GitHub (.github/workflows/release.yml, docs/releasing.md).
#
# Usage: scripts/patch-release.sh [--dry-run]
#   --dry-run   say what it would release, and change nothing
#
# RELEASE_BASE is a branch or a commit on GitHub from which the release is made. Without it the release is made from main. It is for a day when CI
# stops at one fault and main has moved on: the branch then holds the tested commit of main and the repair, and nothing else that is new.
#
# It needs git with the right to push, and gh with GH_TOKEN and GH_REPO. The token must be able to open a pull request.
set -euo pipefail
cd "$(dirname "$0")/.."

# What a reader gets: a change here is worth a release.
paths=(content figs interactive data labs lean mechanisms refs structures substances thermo)

say() {
  echo "$*"
  if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then echo "$*" >>"$GITHUB_STEP_SUMMARY"; fi
}

# Start a workflow at a branch or a tag. run_id is the number of its run.
start_run() { # workflow, ref, commit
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
  run_id="$id"
}

# Wait until a run ends. The exit code is the one of the run.
wait_run() { # number of the run
  gh run watch "$1" --exit-status --interval 15 >/dev/null
}

# A sentence that can hurt a reader does not go into a book. An issue with the label safety names such a place, and it closes with its repair.
unsafe="$(gh issue list --label safety --state open --limit 50 --json number,title --jq '.[] | "- #\(.number) \(.title)"')"
if [ -n "$unsafe" ]; then
  say "There is no release while an issue with the label safety is open. Repair these first:"
  say "$unsafe"
  exit 1
fi

for attempt in 1 2 3; do
  git fetch --quiet --force --tags origin main # --force: the tag draft moves
  base=origin/main
  if [ -n "${RELEASE_BASE:-}" ]; then
    git fetch --quiet origin "$RELEASE_BASE"
    base="$(git rev-parse FETCH_HEAD)"
    say "The release is made from $RELEASE_BASE at $base."
  fi
  last="$(git tag --list 'v[0-9]*' --sort=-v:refname | head -n 1)"
  IFS=. read -r major minor patch <<<"${last#v}"
  version="$major.$minor.$((patch + 1))"
  if git diff --quiet "$last" "$base" -- "${paths[@]}"; then
    say "Nothing new for readers since $last, so there is no release."
    exit 0
  fi
  if ! git ls-tree --name-only "$base" changes/ | grep -qv '/README.md$'; then
    say "No change note since $last, so there is no release."
    exit 0
  fi
  if [ "${1:-}" = "--dry-run" ]; then
    say "The next release is v$version, from $(git rev-parse --short "$base")."
    exit 0
  fi

  branch="release-$version"
  git switch --quiet --force-create "$branch" "$base"
  python3 tools/changes.py join "$version"
  git add --all CHANGELOG.md changes
  git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    commit --quiet --message "Release $version"
  commit="$(git rev-parse HEAD)"
  git push --quiet --force origin "$branch"
  # CI and the full build of the website run side by side, and both must be green. The build of the website finds faults that `chb check` does not see.
  start_run ci.yml "$branch" "$commit"
  ci_run="$run_id"
  start_run site.yml "$branch" "$commit"
  site_run="$run_id"
  if ! wait_run "$ci_run"; then
    say "CI is red for v$version at $commit, so there is no release: https://github.com/$GH_REPO/actions/runs/$ci_run. Repair main, then run this workflow again."
    exit 1
  fi
  if ! wait_run "$site_run"; then
    say "The website does not build for v$version at $commit, so there is no release: https://github.com/$GH_REPO/actions/runs/$site_run. Repair main, then run this workflow again."
    exit 1
  fi

  # CI was green on this commit, or the script has stopped above. GitHub does not count a run that was started by hand for the check of a pull
  # request, so the result of that run goes on the commit as a status with the same name and a link to the run.
  gh api "repos/$GH_REPO/statuses/$commit" -f state=success -f context=check -f description="CI passed on this commit" \
    -f target_url="https://github.com/$GH_REPO/actions/runs/$ci_run" --silent

  # The commit goes to main through a pull request. The rules of main ask for a green check on the head of the branch, and it has one, so the
  # merge works also when other pull requests came to main during CI. The tag goes on the commit of the branch, because CI and the website build
  # tested that commit. The commit that main gets has the other pull requests too, and nothing tested them together: v0.1.10 had no books for this
  # reason. What came to main during CI is in the next release.
  gh pr create --base main --head "$branch" --title "Release $version" --label kind/release \
    --body "The change notes since $last, joined by the workflow Release. CI ran on this commit: https://github.com/$GH_REPO/commit/$commit" >/dev/null
  for _ in 1 2 3 4 5 6; do
    if gh pr merge "$branch" --squash --match-head-commit "$commit" --subject "Release $version" --body ""; then break; fi
    sleep 10 # GitHub needs some seconds to find out that it can merge
  done
  merged="$(gh pr view "$branch" --json state,mergeCommit --jq 'select(.state == "MERGED") | .mergeCommit.oid')"
  if [ -n "$merged" ]; then
    git fetch --quiet origin main
    git push --quiet origin --delete "$branch" || true # GitHub deletes it too
    git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
      tag --annotate "v$version" --message "Chemistry 3.0 v$version" "$commit"
    git push --quiet origin "v$version"
    # The website of the release, for a deploy with no build. Nothing here waits for it, and the books do not need it.
    gh workflow run site.yml --ref "v$version" || say "The workflow Site did not start at v$version. Start it by hand: gh workflow run site.yml --ref v$version"
    start_run books.yml "v$version" "$commit"
    wait_run "$run_id"
    gh release view "v$version" --json url,assets --jq '.url, (.assets[] | "- " + .name)' | while read -r line; do say "$line"; done
    exit 0
  fi
  gh pr close "$branch" --delete-branch --comment "This pull request could not be merged. The notes are joined again." || true
  echo "Attempt $attempt did not reach main, so the notes are joined again."
done
say "The notes of v$version did not reach main in three attempts, so there is no release. Look at the pull requests with the label kind/release."
exit 1
