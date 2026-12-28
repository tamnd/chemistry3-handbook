#!/usr/bin/env bash
# The patch release of the day. The workflow Release runs this script on GitHub (.github/workflows/release.yml, docs/releasing.md).
#
# Usage: scripts/patch-release.sh [--dry-run]
#   --dry-run   say what it would release, and change nothing. It joins the change notes in a folder that it throws away, asks GitHub whether it
#               may push the branch of the release, and looks that the workflows are switched on. The workflow Release has it as the input `dry`.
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

# Commit the joined notes as the robot of GitHub.
bot=(-c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com")
commit_notes() {
  git add --all CHANGELOG.md changes
  git "${bot[@]}" commit --quiet --message "Release $version"
}

# Say a sentence and a list of files below it, or nothing when the list is empty.
say_files() { # sentence, files
  if [ -n "$2" ]; then
    say "$1"
    while read -r line; do say "- $line"; done <<<"$2"
  fi
}

# Join main and the release in memory. tree is the tree of it, and conflicts are the files that changed on both sides.
join_with_main() { # commit of the release
  local out
  out="$(git merge-tree --write-tree --name-only --no-messages origin/main "$1")" || [ $? = 1 ] # 1: there are conflicts
  tree="$(head -n 1 <<<"$out")"
  conflicts="$(sed 1d <<<"$out")"
}
both="These files changed in the release and on main, so the pull request of the release cannot merge. Main then gets only the change notes and keeps its own files:"

# Merge a pull request. merged is the commit that main got, or empty.
merge_pr() { # branch, commit
  for _ in 1 2 3 4 5 6; do
    if gh pr merge "$1" --squash --match-head-commit "$2" --subject "Release $version" --body ""; then break; fi
    sleep 10 # GitHub needs some seconds to find out that it can merge
  done
  merged="$(gh pr view "$1" --json state,mergeCommit --jq 'select(.state == "MERGED") | .mergeCommit.oid')"
}

# A sentence that can hurt a reader does not go into a book. An issue with the label safety names such a place, and it closes with its repair.
unsafe="$(gh issue list --label safety --state open --limit 50 --json number,title --jq '.[] | "- #\(.number) \(.title)"')"
if [ -n "$unsafe" ]; then
  say "There is no release while an issue with the label safety is open. Repair these first:"
  say "$unsafe"
  exit 1
fi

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
if ! grep -qv '/README.md$' <<<"$(git ls-tree --name-only "$base" changes/)"; then
  say "No change note since $last, so there is no release."
  exit 0
fi
if [ "${1:-}" = "--dry-run" ]; then
  say "The next release is v$version, from $(git rev-parse --short "$base")."
  join_with_main "$base"
  say_files "$both" "$conflicts"
  try="$(mktemp -d)"
  trap 'rm -rf "$try"' EXIT
  git archive "$base" CHANGELOG.md changes tools | tar -x -C "$try"
  python3 "$try/tools/changes.py" join "$version"
  notes="$(git ls-tree --name-only "$base" changes/ | grep -vc '/README.md$')"
  left="$(find "$try/changes" -type f ! -name README.md | wc -l | tr -d ' ')"
  say "The change notes join: $notes notes, $left left over, $(diff <(git show "$base:CHANGELOG.md") "$try/CHANGELOG.md" | grep -c '^>') new lines in CHANGELOG.md."
  git push --quiet --dry-run origin "$base:refs/heads/release-$version"
  for name in ci site books; do
    state="$(gh api "repos/$GH_REPO/actions/workflows/$name.yml" --jq .state)"
    if [ "$state" != active ]; then
      say "The workflow $name.yml is $state."
      exit 1
    fi
  done
  say "This run may push the branch release-$version, and the workflows CI, Site and Books are active. Nothing was changed."
  exit 0
fi

branch="release-$version"
git switch --quiet --force-create "$branch" "$base"
python3 tools/changes.py join "$version"
commit_notes
commit="$(git rev-parse HEAD)"
join_with_main "$commit"
say_files "$both" "$conflicts"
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

# The commit goes to main through a pull request, also when other pull requests came to main during CI. The tag goes on the commit of the branch,
# because CI and the website build tested that commit. The commit that main gets has the other pull requests too, and nothing tested them
# together: v0.1.10 had no books for this reason. What came to main during CI is in the next release.
gh pr create --base main --head "$branch" --title "Release $version" --label kind/release \
  --body "The change notes since $last, joined by the workflow Release. CI ran on this commit: https://github.com/$GH_REPO/commit/$commit" >/dev/null
merge_pr "$branch" "$commit"

# When it does not merge, a file or a change note changed in the release and on main. Then main gets a commit of its own: main as it is, the new
# section of CHANGELOG.md, and without the notes that the release used. The tested commit stays the same, so CI does not run again.
if [ -z "$merged" ]; then
  gh pr close "$branch" --comment "This pull request could not be merged. A second one brings only the change notes to main." || true
fi
for _ in 1 2 3; do
  if [ -n "$merged" ]; then break; fi
  git fetch --quiet origin main
  git switch --quiet --force --detach origin/main
  out="$(python3 tools/changes.py carry "$version" --base "$commit^" --release "$commit")"
  say "$out"
  commit_notes
  joined="$(git rev-parse HEAD)"
  git push --quiet --force origin "HEAD:refs/heads/$branch-notes"
  gh pr create --base main --head "$branch-notes" --title "Release $version" --label kind/release \
    --body "The change notes since $last. CI ran on the commit of the release: https://github.com/$GH_REPO/commit/$commit. It does not merge with main, so this pull request changes only CHANGELOG.md and changes/." >/dev/null
  merge_pr "$branch-notes" "$joined"
  if [ -z "$merged" ]; then gh pr close "$branch-notes" --delete-branch || true; fi
done
if [ -z "$merged" ]; then
  say "The notes of v$version did not reach main, so there is no tag and no release. CI and the website are green on $commit, the head of the branch $branch, and need no second run. Bring the notes to main and tag that commit by hand, as docs/releasing.md says."
  exit 1
fi

join_with_main "$commit"
if [ -n "${joined:-}" ]; then
  # A repair that only the base of the release has is not on main after the second pull request.
  say_files "The release has another text than main in these files. Look whether main still needs a repair from the release:" \
    "$(git diff --name-only origin/main "$tree" -- . ':!changes' ':!CHANGELOG.md')"
else
  # A note that came to main and to the base in two pull requests is still on main.
  say_files "These notes are in this release and still on main. Delete them, or the next release prints them again:" \
    "$(comm -12 <(git diff --name-only --no-renames --diff-filter=D "$commit^" "$commit" -- changes) <(git ls-tree --name-only "$tree" changes/))"
fi

git fetch --quiet origin main
git push --quiet origin --delete "$branch" || true # GitHub deletes it too
git "${bot[@]}" tag --annotate "v$version" --message "Chemistry 3.0 v$version" "$commit"
git push --quiet origin "v$version"
# The website of the release, for a deploy with no build. Nothing here waits for it, and the books do not need it.
gh workflow run site.yml --ref "v$version" || say "The workflow Site did not start at v$version. Start it by hand: gh workflow run site.yml --ref v$version"
start_run books.yml "v$version" "$commit"
if [ -n "${GITHUB_OUTPUT:-}" ]; then # the next job of the workflow Release waits for the books
  printf 'books=%s\nversion=%s\n' "$run_id" "$version" >>"$GITHUB_OUTPUT"
  exit 0
fi
wait_run "$run_id"
gh release view "v$version" --json url,assets --jq '.url, (.assets[] | "- " + .name)' | while read -r line; do say "$line"; done
