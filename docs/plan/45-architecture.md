# Architecture

This file gives the repositories, the toolchain, the layout, the build, the servers, and the way in which many writers work at the same time. The rule is D1: Chemistry 3.0 starts from a copy of the four repositories of Physics 3.0 and adds what chemistry needs. Work here never changes a repository of a sibling.

## The repositories

| Repository | What it holds | Copied from | Visibility |
| --- | --- | --- | --- |
| `tamnd/chemistry3-handbook` | The text in English and Vietnamese, the registries, the references, the figure programs, the Go simulations, the data folders, the plan in `docs/plan/` | The layout, docs and CI of `tamnd/physics3-handbook`, without its content | Public |
| `tamnd/chemistry3-lean` | The Lean source, on Mathlib and Physlib | `tamnd/physics3-lean`, without its volumes | Public |
| `tamnd/chemistry3-agent` | The toolchain `chb`: checks, PDF, EPUB and web builds, figures, releases | `phb` of `tamnd/physics3-agent` at a named release | Public |
| `tamnd/chemistry3` | The shell of the website | `tamnd/physics3` | Public |

The text and the figures have the licence CC BY-NC-SA 4.0, the code MIT, the Lean source Apache 2.0, as in the sister projects. Data extracts keep the licence of their source.

## The toolchain

`chb` is a copy of `phb` (Python with `uv`, pandoc and Tectonic). The package, the command and the variables have the new name (`chb`, `CHB_ROOT`, `CHB_SRC`), so that the tools can live on the same host. The file `docs/ports.md` names the `phb` release of the copy and each fix that was ported since.

### What chemistry adds

| Addition | What it does | Milestone |
| --- | --- | --- |
| Block kinds `reaction`, `mechanism`, `substance` | Parse, number and render in PDF, EPUB and web, with strings in two languages | v0.2.0 |
| `\ce{}`, `\sub{}` | Formulas and equations with one parser for all outputs and for the checks; links to substances | v0.2.0 |
| `chb/chem/formula.py` | Reads formulas, charges, state symbols; molar masses; composition matrices | v0.2.0 |
| `chb/chem/balance.py` | Atoms and charge of each equation; oxidation numbers; suggests the coefficients when they are wrong | v0.2.0 |
| `chb/chem/substances.py` | The records and their checks: structure, formula, InChIKey, name, mass | v0.2.0 |
| `chb/hazards.py` | The allowed materials for home labs, the hazard pictograms, the restricted list, the words that start a safety review | v0.2.0 |
| `chb/thermo.py` | Reads the thermodynamic tables; computes ΔH°, ΔG°, K of each reaction that gives them | v0.2.0 |
| `chb.figlib.chem` | Structures, three views, particles, mechanisms, profiles, spectra, glassware, crystals, the periodic table (42-figures-and-code.md) | v0.3.0 |
| `chb/mechanism.py` | Checks arrows against the bonds that change | v0.3.0 |
| `chb/figbar.py` | Counts the figures of each chapter and page against the bar | v0.3.0 |
| The 3D viewer | Molecules, crystals and orbitals on the site, with a still picture for print | v0.3.0 |

RDKit and the other chemistry libraries are needed to make structures and to check records. They run on the servers and in CI. Their results, the drawn SVG and the checked record, are kept in the repository, so that a writer can run `chb check` on a laptop without them.

## The layout of chemistry3-handbook

```
chemistry3-handbook/
  EDITION                    # the pins: chb, chemistry3-lean, Mathlib, Physlib, Lean, Python, CODATA, atomic weights
  roadmap.yaml               # generated from the catalogue
  concepts/                  # one file for each volume
  quantities/  constants/  substances/  reactions/  thermo/  spectra/
  elements.yaml
  refs/                      # one file for each work
  style/                     # banned.yaml, materials.yaml, restricted.yaml
  changes/                   # one small file for each pull request; the release joins them
  content/
    series.yaml
    P2-general-chemistry-reactions-and-energy/
      volume.yaml            # the budget, the kit, the label prefixes of each chapter
      06-how-fast/
        index.md
        01-*.md              # one file for each section
  i18n/vi/...                # the same folders and names
  figs/P2/                   # programs, the .svg of each language, and the sidecar of labels
  photos/                    # photographs with a record: source, licence, date, scale
  interactive/               # moving figures
  sims/                      # one Go module: chem/ (shared packages) and one folder for each volume
  examples/  calc/  data/
  docs/                      # writing, content format, figures, Lean, languages, quality, releasing
  docs/plan/                 # this plan, and docs/plan/volumes/<code>.md for each volume that starts
  scripts/ci.sh
```

The chapter "How Fast?" has the number that the plan of P2 gives it.

## Many hands, few conflicts

Physics 3.0 showed in its first weeks where many writers get in each other's way. These rules are in place from the first day (D22):

1. **Change notes are files.** A pull request adds `changes/<number or branch>.md` and never edits `CHANGELOG.md`. The release joins them.
2. **Registries are split** by volume or by letter. A writer adds a file or changes only the file of their volume. `chb check` finds a concept or substance given twice.
3. **Label prefixes are registered.** The volume plan gives each chapter a prefix of three letters (`fas` for How Fast), and `chb` fails on a label with a prefix of another chapter.
4. **The volume plan comes first.** `docs/plan/volumes/<code>.md` fixes the notation, the chapters, the sections, the budget of each, the figures and the labs before anyone writes a chapter. Then chapters can be written at the same time.
5. **Budgets come from drafts.** The first two chapters of a volume are built, their real pages are counted, and the budget of the volume is set again from them.
6. **Generated files are never edited**, and a merge conflict in one is solved by generating it again.
7. **A pull request is small enough to read:** a chapter, a set of figures, one data set, one tool.
8. **One worktree for one writer.** Two writers never share a checkout.
9. **Small faults are gathered.** Faults that stop nobody go into one weekly pull request for each volume and never hold back new chapters or a release.

## The build

| Step | Command | Where |
| --- | --- | --- |
| Check | `chb check` | The Mac (Python only) or a server |
| Records of substances, structures | `chb substances --verify` | A server |
| Figures | `chb figs` | A server |
| Simulations | `go test ./...` in `sims/`, then WebAssembly | A server |
| Lean | `lake build` | server3 or server4 only |
| Books | `chb build` (PDF, EPUB) | A server |
| Release | `git push origin vX.Y.Z` | GitHub Actions builds the books and makes the release (`books.yml`); by hand, `chb release vX.Y.Z --remote server3` |
| Website | `chb site build` | A server; the deploy waits for approval (46-site.md) |

## Releases

A patch release goes out about once a day when a chapter, a figure set or a fix was merged (D18). It has the PDF and the EPUB of each volume that has a finished chapter, in each language that is complete. It takes main as it is: it does not wait for an open pull request, a page budget or the last small fix. Books whose inputs did not change are taken from the store of built books. A minor release closes a milestone and has every check green. The files are `<code>-<slug>-<version>.pdf` and `.epub`, with `-vi` for Vietnamese, and a second copy with no version in the name, so that a link to the newest book never changes.

## The servers

| Host | Use |
| --- | --- |
| server3 | Lean, the full book builds, the release, the data cache; shared with Math 3.0 and Physics 3.0, so the jobs of the three projects take turns |
| server4 | Lean and books when server3 is busy; shared with other sessions: own folder `~/chemistry3/`, few jobs at a time |
| server1 | Small jobs: checks, the Go tests of one volume, figures of one chapter |
| server2 | Small checks only; it has little disk |

No rented hosts. The Mac edits, views and runs the Python checks. Its disk is nearly full: no data caches, no books and no clones that are not needed.

## CI

GitHub Actions run on each pull request as in the sister projects: pinned actions, read-only permissions, caches for `uv` and Go. The slow steps, Lean and full books, run on a server with `scripts/ci.sh`, and the pull request names the host and the commit of the run.
