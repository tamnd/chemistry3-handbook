# The first milestones

This file lists the first milestones of Chemistry 3.0 with their issues, ready to create on GitHub: phase 0 (tools, v0.1.0 to v0.4.0), phase 1 (the pilot, v0.5.0 and v0.6.0), and the outline of phase 2. The setup step creates the issues in the order of this file.

## How a milestone runs

1. Each milestone has a tracking issue in chemistry3-handbook with the label `kind/release` and one checklist line for each issue, in all four repositories.
2. Each issue is closed by one or more pull requests. A pull request names its issue, has its labels and its milestone, and carries its own change note file.
3. After a merge, the writer ticks the line and says what changed, which checks ran, on which host and commit.
4. **A patch release goes out about once a day** when something for readers was merged. It never waits for the milestone.
5. When all lines are ticked, each repository with issues in the milestone makes its minor release.
6. **New chapters come first.** At any time most writers write new chapters and figures. Small faults are gathered for each volume and fixed once a week.

## Labels

The same labels are in the four repositories.

| Group | Labels |
| --- | --- |
| Kind | `kind/chapter`, `kind/apparatus`, `kind/lab`, `kind/data`, `kind/substance`, `kind/sim`, `kind/figure`, `kind/lean`, `kind/tool`, `kind/web`, `kind/translation`, `kind/fix`, `kind/docs`, `kind/plan`, `kind/ci`, `kind/release` |
| Language | `lang/vi` |
| Volume | `vol/P1`, `vol/P2`, more as volumes start |
| Shelf | `shelf/S`, `shelf/F`, `shelf/P`, `shelf/Q`, `shelf/A`, `shelf/I`, `shelf/O`, `shelf/B`, `shelf/M`, `shelf/E`, `shelf/T`, `shelf/X` |
| State | `doubt` (a question about the science), `safety` (a question about a hazard; comes first), `blocked`, `review` |

## Milestone v0.1.0 Repositories and plan

**Goal:** the four repositories exist as copies of those of Physics 3.0 with the new names, their checks pass, and the plan is in the handbook.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.1.0 Repositories and plan | chemistry3-handbook | `kind/release` | All lines ticked; the releases v0.1.0 made |
| The plan in docs/plan | chemistry3-handbook | `kind/plan` | This plan with `roadmap/` and its tools; the checks of the catalogue, the shelves and the generated files pass in CI; `roadmap.yaml` is generated |
| Repository files and CI | chemistry3-handbook | `kind/ci` | README, licences, CONTRIBUTING, SECURITY with the private safety report, EDITION, templates of issues and pull requests, `changes/` in place of a shared changelog |
| Writer docs for chemistry | chemistry3-handbook | `kind/docs` | `docs/writing.md`, `content-format.md`, `figures.md`, `lean.md`, `languages.md`, `quality.md`, `releasing.md`, and the hazard policy, written for chemistry |
| Registries | chemistry3-handbook | `kind/plan`, `lang/vi` | `elements.yaml` with 118 elements in two languages with sources; the split folders for concepts, substances, constants and quantities; `materials.yaml`; the first glossary |
| chb: the copy of phb | chemistry3-agent | `kind/tool` | A named release of `phb` copied; the package, the command, the variables and the docs carry the new name; all tests pass on a server; `docs/ports.md` |
| CI of chb | chemistry3-agent | `kind/ci` | Lint and tests on each pull request, pinned actions |
| chemistry3-lean skeleton | chemistry3-lean | `kind/lean` | Mathlib and Physlib pinned as in physics3-lean; `Chemistry3/Core` with the attribute book; the scripts; `lake build` passes on server3 |
| The site shell | chemistry3 | `kind/web` | The home page with the 12 shelves, the about page and the 404 page in two languages, built and looked at in light and dark, on a phone and a desktop width; online at chemistry3.tamnd.com (51-open-questions.md, A5) |

## Milestone v0.2.0 Chemistry checks in chb

**Goal:** `chb` builds the test volume Z0 with every block kind, in English and Vietnamese, and finds each planted fault.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.2.0 Chemistry checks in chb | chemistry3-handbook | `kind/release` | All lines ticked |
| Formulas and equations | chemistry3-agent | `kind/tool` | One parser of `\ce{}` for PDF, EPUB, web and the checks: charges, isotopes, hydrates, state symbols, arrows, conditions; tests with 300 real formulas and equations |
| The balance check | chemistry3-agent | `kind/tool` | Atoms, charge, oxidation numbers; a wrong equation fails with the right coefficients in the message |
| Substance records | chemistry3-agent, chemistry3-handbook | `kind/tool`, `kind/substance` | The checks of 44-numbers-and-data.md; 200 records for P1 and P2, verified on a server; planted faults found |
| Block kinds reaction, mechanism, substance | chemistry3-agent | `kind/tool`, `lang/vi` | Number and render in all outputs and both languages |
| Thermodynamic tables and computed examples | chemistry3-agent, chemistry3-handbook | `kind/tool`, `kind/data` | ΔH°, ΔG° and K computed from the table; a wrong printed value fails |
| Safety check | chemistry3-agent | `kind/tool`, `safety` | Allowed materials by age, safety boxes, pictograms, the restricted list; planted unsafe labs fail |
| The test volume Z0 | chemistry3-agent | `kind/tool`, `lang/vi` | Two short chapters with every block kind build to PDF, EPUB and web on a server |

## Milestone v0.3.0 Pictures, simulations, data, Lean

**Goal:** a writer can make each common kind of figure from data in minutes, and each kind of evidence works from end to end on one small example.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.3.0 Pictures, simulations, data, Lean | chemistry3-handbook | `kind/release` | All lines ticked |
| Figure library: structures and mechanisms | chemistry3-agent | `kind/figure`, `kind/tool` | Lewis, skeletal, wedge, Newman from records; curved arrows that the check reads; a gallery |
| Figure library: three views and particles | chemistry3-agent | `kind/figure`, `kind/tool` | `three_views`, beakers, gases, crystals with counted particles; the same colours everywhere |
| Figure library: graphs, profiles, spectra, periodic table, glassware, crystals | chemistry3-agent | `kind/figure`, `kind/tool` | One example of each in the gallery, in two languages, readable in grey |
| Orbitals and molecules in 3D | chemistry3-agent, chemistry3 | `kind/figure`, `kind/web` | Water, benzene and carvone turn on the page; orbitals come from a calculation; a still picture in print |
| The figure bar | chemistry3-agent | `kind/tool` | `chb` counts figures by chapter and page and by kind |
| Simulation module | chemistry3-handbook | `kind/sim` | `sims/chem/kin` with a stiff solver and a stochastic one, tested on exact solutions; one program runs in the page with a slider that moves the three views |
| Data folders | chemistry3-handbook | `kind/data` | One historic rate table typed twice, with its citation; the check fails on a folder with no licence |
| First Lean boxes | chemistry3-lean | `kind/lean`, `vol/P2` | The first-order and second-order rate laws and their half-lives, balancing as a kernel; `book.json` exported and tied |

## Milestone v0.4.0 Sample chapter

**Goal:** the chapter "How Fast?" of P2 is finished in English and Vietnamese and people like to read it. It goes through every step of the pipeline.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.4.0 Sample chapter | chemistry3-handbook | `kind/release` | All lines ticked |
| The plan of P2 | chemistry3-handbook | `kind/plan`, `vol/P2` | `docs/plan/volumes/P2.md`: notation, chapters, sections, label prefixes, figures, labs, simulations, Lean, budgets |
| The text | chemistry3-handbook | `kind/chapter`, `vol/P2`, `lang/vi` | The definition of done of 48-quality.md, in both languages |
| Thirty figures and more | chemistry3-handbook | `kind/figure`, `vol/P2` | Every kind that the chapter needs, five that move, each one looked at |
| The iodine clock at the kitchen table | chemistry3-handbook | `kind/lab`, `safety`, `vol/P2` | Done by a person, with readings and a photograph, or marked "not yet tested by a person" |
| The data lab | chemistry3-handbook | `kind/data`, `vol/P2` | Published rates with temperature; order and activation energy with uncertainties |
| The simulation `collide` | chemistry3-handbook | `kind/sim`, `vol/P2` | Particles that react when they meet with enough energy; the rate law comes out of the crowd; the test checks it |
| The Lean boxes | chemistry3-lean | `kind/lean`, `vol/P2` | Tied and complete |
| Read by five people | chemistry3-handbook | `review`, `vol/P2` | Five people who did not write it read it; what stopped them is fixed; what they said goes into `docs/writing.md` |

**Release v0.4.0:** the PDF, the EPUB and the web pages of the chapter in two languages.

## Milestone v0.5.0 P1 General Chemistry: The Structure of Matter

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.5.0 P1 | chemistry3-handbook | `kind/release`, `vol/P1` | A line for each chapter, lab, data set and simulation of the plan; the definition of done of a volume |
| The plan of P1 | chemistry3-handbook | `kind/plan`, `vol/P1` | As for P2 |
| P1 chapter N (one issue for each) | chemistry3-handbook | `kind/chapter`, `vol/P1`, `lang/vi` | The definition of done of a chapter |
| The figures of P1 (one issue for each part) | chemistry3-handbook | `kind/figure`, `vol/P1` | The figure bar of the level is met |
| Budget from the draft | chemistry3-handbook | `kind/plan`, `vol/P1` | The first two chapters built, the pages counted, the budgets of P1 and P2 set again |
| Lean partner: P1 | chemistry3-lean | `kind/lean`, `vol/P1` | The boxes of the plan |
| Safety and kit review | chemistry3-handbook | `kind/lab`, `safety`, `vol/P1` | Each lab with its mark and its review |

## Milestone v0.6.0 P2 General Chemistry: Reactions and Energy

The same issues as for P1, with the chapter "How Fast?" already done, and with the thermodynamic tables and the equilibrium package `chem/eq` used in every chapter that computes.

## Phase 2 outline

| Release | Volume | Why at this place |
| --- | --- | --- |
| v0.7.0 | F4 The Language of Chemistry | Names and structures, used by every later volume |
| v0.8.0 | F2 Laboratory Practice and Safety | Before the first volumes with supervised labs |
| v0.9.0 | F3 Measurement and Statistics | The home of uncertainty |
| v0.10.0 | F1 Mathematics for Chemists | With links to Math 3.0 |
| v0.11.0 | O1 Organic Chemistry I | The volume that most readers fear; mechanisms at full size |
| v0.12.0 | E1 Chemistry of Everyday Things | The volume for everybody |
| v1.0.0 | Review | A second reader for each of the eight first-year volumes; the first full public release |

The school track starts in phase 2 with S13 Atoms and the Periodic Table, which shares figures with P1. No open chemistry series in Vietnamese was found, so the Vietnamese S volumes matter from the first day. roadmap/phases.md gives the full order.
