#!/usr/bin/env bash
# The checks of chemistry3-handbook. CI runs this script, and each pull request runs it on a server first, with the
# host and the commit in the pull request body.
#
# Usage: scripts/ci.sh [--build] [--no-install] [--no-chb] [--no-go]
#   --build        also build a draft of every volume with `chb build --all --draft` (or CHB_BUILD=1)
#   --no-install   use the `chb` on PATH as it is, and do not install the pinned release
#   --no-chb       skip the chb steps: install, both runs of `chb check` and the build (or CHB_CHECK=0)
#   --no-go        skip the Go steps of sims/ and examples/ (or SIMS_CHECK=0)
#
# Environment:
#   CHB_SRC         a local checkout of chemistry3-agent; chb is installed from it in place of the tag in EDITION
#   CHB_BUILD=1     the same as --build
#   CHB_CHECK=0     the same as --no-chb; the switch in .github/workflows/ci.yml is "1"
#   MATH3_ROADMAP   a local roadmap.yaml of math3-handbook; else the file is fetched at math3_commit of EDITION
#   PHYSICS3_ROADMAP  the same for physics3-handbook, at physics3_commit of EDITION
#   SIMS_CHECK=0    the same as --no-go
#   GO              the go command (default: go on PATH)
#   CHANGES_BASE    the commit that the pull request starts from, as origin/main; then the check asks for a change note,
#                   and a fault of `chb check` that this commit has too, in a volume that the pull request does not
#                   change, is only printed
#
# Steps: read the pins in EDITION, install chb at the pinned tag with uv, check the change notes, the data folders and
# elements.yaml, check the roadmap (roadmap.yaml is current, catalogue.py check and coverage, regen.py --check), check the text for
# em and en dashes, run
# gofmt, go vet and go test in sims/ and examples/, and again in the unpacked archive of the programs, run `chb check` for the English and
# the Vietnamese text, and on request `chb build --all --draft`. The Go tests and the two runs of `chb check` run side by side.
set -euo pipefail
cd "$(dirname "$0")/.."

build="${CHB_BUILD:-0}"
chb="${CHB_CHECK:-1}"
sims="${SIMS_CHECK:-1}"
install=1
for arg in "$@"; do
  case "$arg" in
    --build) build=1 ;;
    --no-install) install=0 ;;
    --no-chb) chb=0 ;;
    --no-go) sims=0 ;;
    -h | --help)
      awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"
      exit 0
      ;;
    *)
      echo "ci: unknown argument: $arg (see scripts/ci.sh --help)" >&2
      exit 2
      ;;
  esac
done

step() { printf '\n== %s\n' "$*"; }

# The value of a top-level key of EDITION, without quotes and comments.
edition() {
  sed -n "s/^$1:[[:space:]]*//p" EDITION | sed 's/[[:space:]]*#.*$//; s/^"\(.*\)"$/\1/' | head -n 1
}

step "pins"
agent_repo="$(edition agent_repo)"
agent_version="$(edition agent_version)"
python_version="$(edition python)"
math3_repo="$(edition math3_repo)"
math3_commit="$(edition math3_commit)"
physics3_repo="$(edition physics3_repo)"
physics3_commit="$(edition physics3_commit)"
if [ -z "$agent_repo" ] || [ -z "$agent_version" ] || [ -z "$python_version" ]; then
  echo "ci: EDITION needs agent_repo, agent_version and python" >&2
  exit 1
fi
if [ -z "$math3_repo" ] || [ -z "$math3_commit" ]; then
  echo "ci: EDITION needs math3_repo and math3_commit" >&2
  exit 1
fi
if [ -z "$physics3_repo" ] || [ -z "$physics3_commit" ]; then
  echo "ci: EDITION needs physics3_repo and physics3_commit" >&2
  exit 1
fi
echo "chemistry3-agent ${agent_version} from ${agent_repo}, Python ${python_version}"
echo "chemistry3-lean $(edition lean_commit) ($(edition lean_tag)), Lean $(edition lean_toolchain), Mathlib $(edition mathlib_tag), Physlib $(edition physlib_commit)"
echo "math3-handbook ${math3_commit} from ${math3_repo}"
echo "physics3-handbook ${physics3_commit} from ${physics3_repo}"
command -v uv >/dev/null || { echo "ci: uv is not installed; see https://docs.astral.sh/uv/" >&2; exit 1; }

if [ "$chb" = 1 ] && [ "$install" = 1 ]; then
  step "install chb"
  if [ -n "${CHB_SRC:-}" ]; then
    if [ ! -f "${CHB_SRC}/pyproject.toml" ]; then
      echo "ci: CHB_SRC=${CHB_SRC} is not a checkout of chemistry3-agent (no pyproject.toml)" >&2
      exit 1
    fi
    echo "from the local checkout ${CHB_SRC}"
    uv tool install --force --python "$python_version" "$CHB_SRC"
  else
    url="https://github.com/${agent_repo}"
    if ! git ls-remote --exit-code --tags "$url" "refs/tags/${agent_version}" >/dev/null 2>&1; then
      echo "ci: ${agent_repo} has no tag ${agent_version} yet." >&2
      echo "ci: wait for that release, or set CHB_SRC to a checkout of chemistry3-agent, or run with --no-chb." >&2
      exit 1
    fi
    echo "from ${url} at ${agent_version}"
    uv tool install --force --python "$python_version" "git+${url}@${agent_version}"
  fi
  PATH="$(uv tool dir --bin):${PATH}"
  export PATH
fi

# A picture with an old record is drawn again and compared (F010). chb gives the drawings of one check 300 seconds, and a
# picture that is not reached is a fault (F003). A slow runner did not reach 157 of the 1100 on 2026-12-24.
export CHB_REDRAW_SECONDS="${CHB_REDRAW_SECONDS:-1800}"

if [ "$chb" = 1 ]; then
  command -v chb >/dev/null || { echo "ci: chb is not on PATH" >&2; exit 1; }
  chb --version 2>/dev/null || echo "chb on PATH: $(command -v chb)"
fi

py() { uv run --no-project --python "$python_version" "$@"; }

step "change notes"
py python tools/test_changes.py
py python tools/changes.py check ${CHANGES_BASE:+--base "$CHANGES_BASE"}

step "elements.yaml"
py --with pyyaml python tools/elements.py check

step "data folders"
py python tools/test_data_check.py
py python tools/data_check.py

step "roadmap.yaml is current"
py --with pyyaml python tools/roadmap_export.py check

step "the roadmaps of Math 3.0 and Physics 3.0"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
# sister NAME LOCAL REPO COMMIT: the path of the roadmap of a sister handbook, a local file or a download at the pin.
sister() {
  local file="$2"
  if [ -z "$file" ]; then
    file="${tmp}/$1-roadmap.yaml"
    curl -fsSL --retry 3 -o "$file" "https://raw.githubusercontent.com/$3/$4/roadmap.yaml"
  fi
  if [ ! -s "$file" ]; then
    echo "ci: no roadmap.yaml of $3 at ${file}" >&2
    return 1
  fi
  echo "$file"
}
MATH3_ROADMAP="$(sister math3 "${MATH3_ROADMAP:-}" "$math3_repo" "$math3_commit")"
PHYSICS3_ROADMAP="$(sister physics3 "${PHYSICS3_ROADMAP:-}" "$physics3_repo" "$physics3_commit")"
export MATH3_ROADMAP PHYSICS3_ROADMAP
echo "Math 3.0: ${MATH3_ROADMAP}"
echo "Physics 3.0: ${PHYSICS3_ROADMAP}"

step "catalogue.py check"
(cd docs/plan/roadmap && py python tools/catalogue.py check)

step "catalogue.py coverage"
(cd docs/plan/roadmap && py python tools/catalogue.py coverage | tail -n 1)

step "regen.py --check"
(cd docs/plan/roadmap && py python tools/regen.py --check)

step "no em dash and no en dash"
en_dash="$(printf '\342\200\223')"
em_dash="$(printf '\342\200\224')"
# git grep in a checkout; grep -r in a copy without .git (as on a server after rsync). Exit 1 means no match.
rc=0
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  git grep -nI -e "$en_dash" -e "$em_dash" -- . ':!LICENSE' ':!LICENSE-CODE' || rc=$?
else
  grep -rnI --exclude-dir=.git --exclude=LICENSE --exclude=LICENSE-CODE -e "$en_dash" -e "$em_dash" . || rc=$?
fi
if [ "$rc" = 0 ]; then
  echo "ci: the lines above have an em dash or an en dash" >&2
  exit 1
elif [ "$rc" != 1 ]; then
  echo "ci: the dash check failed (exit $rc)" >&2
  exit 1
fi
echo "none"

# A picture with an old hash in its record is drawn again and compared (F010, or F003), which needs Tectonic and
# pdftocairo. A runner of GitHub gets them only when there is such a picture.
if [ "$chb" = 1 ] && [ "${GITHUB_ACTIONS:-}" = true ]; then
  step "pictures with an old record"
  old="$(chb figs --old)"
  echo "${old:-none}"
  if [ -n "$old" ]; then scripts/drawing-tools.sh; fi
fi

# The three slow parts run side by side, each with its own log: the Go tests, chb check, and chb check for the Vietnamese
# text. The logs are printed one after the other at the end, and one part that fails makes the whole script fail.
go_part() {
  # The Go modules of the handbook: the simulations of sims/ (github.com/tamnd/chemistry3-handbook/sims, sims/README.md)
  # and the code of the worked examples of examples/ (github.com/tamnd/chemistry3-handbook/examples).
  local go="${GO:-go}" gofmt mod unformatted
  command -v "$go" >/dev/null || { echo "ci: Go is not installed; install it, set GO, or run with --no-go" >&2; exit 1; }
  gofmt="$("$go" env GOROOT)/bin/gofmt"
  for mod in sims examples; do
    [ -f "$mod/go.mod" ] || continue
    if [ -z "$(find "$mod" -name '*.go' -print -quit)" ]; then
      # go vet and go test fail on a module without packages
      step "$mod: no Go files yet"
      continue
    fi
    step "$mod: gofmt, go vet, go test ($("$go" version))"
    unformatted="$(cd "$mod" && "$gofmt" -l .)"
    if [ -n "$unformatted" ]; then
      echo "ci: run gofmt -w on these files of $mod/:" >&2
      echo "$unformatted" >&2
      exit 1
    fi
    cd "$mod"
    "$go" vet ./...
    "$go" test ./...
    cd ..
  done
  step "scripts/examples-zip.sh --test: the archive of the programs, unpacked in an empty folder"
  GO="$go" scripts/examples-zip.sh --test
}

english_part() {
  step "chb check"
  chb check ${CHANGES_BASE:+--changed-since "$CHANGES_BASE"}
}

# --no-web leaves out the dry run of the web reader (P001), to save time.
vietnamese_part() {
  step "chb check --lang vi"
  chb check --lang vi --no-web ${CHANGES_BASE:+--changed-since "$CHANGES_BASE"}
}

# A pull request that changes no file which the Go tests read does not run them. A push to main and a release always do.
if [ "$sims" = 1 ] && [ -n "${CHANGES_BASE:-}" ] \
  && git diff --quiet "$CHANGES_BASE" HEAD -- sims examples data scripts .github EDITION; then
  sims=unchanged
fi

parts=()
if [ "$sims" = 1 ]; then parts+=(go_part); fi
if [ "$chb" = 1 ]; then parts+=(english_part vietnamese_part); fi

pids=()
for part in ${parts[@]+"${parts[@]}"}; do
  ("$part") >"${tmp}/${part}.log" 2>&1 &
  pids+=("$!")
done
bad=""
n=0
for part in ${parts[@]+"${parts[@]}"}; do
  rc=0
  wait "${pids[$n]}" || rc=$?
  cat "${tmp}/${part}.log"
  [ "$rc" = 0 ] || bad="${bad} ${part}"
  n=$((n + 1))
done
if [ -n "$bad" ]; then
  echo "ci: these parts failed:${bad}" >&2
  exit 1
fi

case "$sims" in
  1) ;;
  unchanged) step "go"; echo "not run: the pull request changes no file that the Go tests read" ;;
  *) step "go"; echo "off: SIMS_CHECK=0 or --no-go" ;;
esac

if [ "$chb" != 1 ]; then
  step "chb check"
  echo "off: CHB_CHECK=0 or --no-chb (the switch is in .github/workflows/ci.yml)"
elif [ "$build" = 1 ]; then
  if compgen -G "content/*/*/index.md" >/dev/null; then
    step "chb build --all --draft"
    chb build --all --draft
  else
    step "chb build: no chapter yet"
  fi
fi

printf '\nci: all checks passed\n'
