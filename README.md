# Chemistry 3.0

Chemistry 3.0 is a handbook of chemistry that starts with a child who sorts stones and spoons, and goes as far as current research. Each idea appears three times, side by side: what you see, what the particles do, and what the symbols say. Every law comes with its evidence: an experiment that you do at home, or real published data that you analyse. The build checks every number, every formula and the balance of every equation. The mathematical steps are checked by the Lean proof assistant where Lean can state them. The handbook is written in English and Vietnamese from the start.

Chemistry 3.0 is the sibling of Math 3.0 (https://math3.tamnd.com) and Physics 3.0 (https://physics3.tamnd.com). A chemistry volume names the volumes of the two that it needs, and does not teach them again.

This repository holds the content: the text of each volume in English and Vietnamese, the registries of concepts, quantities and substances, the references, the program behind each figure, the Go simulations, the data scripts and the plan. The tools that check and build the books live in tamnd/chemistry3-agent.

**State in December 2026:** the plan is written and the tools are being built. No volume is written yet. The first text will be the sample chapter "How Fast?" of the volume P2.

## Who it is for

The handbook is written for people who learn by themselves. Whatever a volume uses is either in it or in a volume that it names as a prerequisite. You read it from start to end. A substance or a change comes before each new idea, and you predict before you read the answer. Then come worked examples with numbers, labs that you do in a kitchen, simulations that you can change, and problems that climb from a few minutes of work to a hard project.

Chemistry is a subject of pictures, so the books have many: molecules that you can turn, crowds of particles with the right count, reaction paths, spectra, apparatus and photographs. A program draws each figure from data, so a wrong figure can be found and corrected like a wrong sentence.

Learning goes further when it is shared. Each chapter ends with "Talk about it": questions to discuss with a friend or a study group, and one thing to show someone.

## Shelves and levels

The handbook is split into shelves by subject. A volume has a code: the letter of its shelf and a number, as `P2`. In text that mixes the projects, a chemistry code is `chemistry3:P2`, a physics code is `physics3:T1` and a mathematics code is `math3:N1`.

| Letter | Shelf | Subject | Volumes |
| --- | --- | --- | --- |
| S | School chemistry | One sequence from materials and mixtures through particles, reactions, acids, atoms, bonds, moles, equilibrium, redox and organic chemistry to the olympiad | 25 |
| F | Foundations and methods | Mathematics, laboratory practice and safety, measurement, nomenclature, programming, symmetry, chemometrics, cheminformatics, machine learning, history, philosophy, research practice, education | 16 |
| P | Physical chemistry | General chemistry, thermodynamics, kinetics, spectroscopy, statistical thermodynamics, electrochemistry, surfaces, photochemistry, nuclear chemistry, reaction dynamics, magnetic resonance, reaction networks | 26 |
| Q | Quantum, theoretical and computational chemistry | Quantum chemistry, electronic structure, density functional theory, molecular simulation, rate theory, excited states, machine-learned potentials, quantum computing | 16 |
| A | Analytical chemistry and measurement | Titration to instruments, structure determination, separation, mass spectrometry, crystallography, microscopy, sensors, forensics, metrology, omics, imaging | 18 |
| I | Inorganic chemistry | Main group, coordination, organometallic, bioinorganic, ligand field theory, f elements, clusters, small molecules, superheavy elements, magnets, high pressure | 15 |
| O | Organic chemistry | Structure and reactivity, mechanisms, synthesis, heterocycles, catalysis, stereochemistry, natural products, carbohydrates, supramolecular chemistry, molecular machines | 21 |
| B | Biochemistry, chemical biology and medicinal chemistry | Biomolecules, metabolism, enzymes, nucleic acids, proteins, membranes, pharmacology, drug delivery, protein design, RNA medicines, synthetic biology, antimicrobials | 27 |
| M | Polymers and materials | Polymers, solids, nanochemistry, soft matter, ceramics, alloys, dyes, porous solids, thin films, biomaterials, batteries, perovskites, frameworks, two-dimensional materials | 24 |
| E | Environment, Earth, food and everyday life | Everyday things, environment, food, geochemistry, atmosphere, water, soil, oceans, space, isotopes, fragrance, art, aerosols, PFAS, microplastics, carbon removal | 20 |
| T | Technology, catalysis, energy and industry | Chemical engineering, green and industrial chemistry, catalysis, fuels, metallurgy, polymers and formulation, bioprocess, wood, electrochemical energy, nuclear technology, recycling, electrocatalysis, ammonia, carbon dioxide, chips | 31 |
| X | Frontiers | Origins of life, autonomous laboratories, artificial intelligence, systems chemistry, handedness, extreme conditions, a carbon-neutral industry, open science, open problems | 9 |

Each volume also has a level, which says who the reader is at the start. The levels are those of Math 3.0 and Physics 3.0, so that you can read the series side by side.

| Level | Reader | Pages of a volume |
| --- | --- | --- |
| elementary | School years 1 to 5, with an adult at first | 120 to 200 |
| middle | School years 6 to 8 | 200 to 280 |
| high | School years 9 to 12 | 250 to 400 |
| undergraduate | University years 1 to 4 | 300 to 500 |
| graduate | Master's and the first years of a PhD | 350 to 550 |
| research | A PhD student or a researcher who enters a field | 300 to 500 |

The roadmap lists all 248 planned volumes with their prerequisites: see `roadmap.yaml` and `docs/roadmap.md`. The detailed plans of 44 of them (O4 to O21, B11 to B27, X1 to X9) are not written yet.

## The first volumes

The first volumes are the core of a first year of university chemistry. The two volumes of general chemistry come first, as the pilot, because more than 210 of the other volumes stand on each of them.

| Code | Title | Prerequisites | Math 3.0 | Budget | State |
| --- | --- | --- | --- | --- | --- |
| P1 | General Chemistry: The Structure of Matter | S18 | | 460 pages | planned |
| P2 | General Chemistry: Reactions and Energy | P1 | N1 | 460 pages | planned |
| F4 | The Language of Chemistry: Names, Formulas and Structures | S21 | | 300 pages | planned |
| F2 | Laboratory Practice and Safety | S23 | | 320 pages | planned |
| F3 | Measurement and Statistics for Chemists | S23 | P1 | 320 pages | planned |
| F1 | Mathematics for Chemists | S17 | N1, A1 | 360 pages | planned |
| O1 | Organic Chemistry I | F4, P1 | | 500 pages | planned |
| E1 | Chemistry of Everyday Things | S20, S22 | | 320 pages | planned |

The volumes S18, S20, S21, S22 and S23 are school chemistry. A reader who finished school chemistry can start with P1.

## The four repositories

| Repository | What it holds |
| --- | --- |
| tamnd/chemistry3-handbook | This repository: the content only |
| tamnd/chemistry3-agent | All the tools: the builder `chb`, the figure package, the LaTeX, EPUB and web templates, and the checks of formulas, equations, units, substances, data and safety |
| tamnd/chemistry3-lean | The formal source in Lean 4, on Mathlib and Physlib, with one Lean declaration for each formal statement of the book |
| tamnd/chemistry3 | The website, generated from the same source as the PDF and the EPUB. It is at https://chemistry3.tamnd.com |

Issues are open in each repository. If you find an error, an unsafe step in a lab, or a sentence you had to read three times, please open an issue here; questions about the tools go to chemistry3-agent and questions about the Lean code to chemistry3-lean.

The file `EDITION` pins one release of chemistry3-agent, one commit of chemistry3-lean, one commit of math3-handbook and one commit of physics3-handbook, so that each release of the books can be built again exactly. The handbook keeps a copy of the Lean export `book.json` in `lean/`, so you do not need Lean to check or build the books.

## Check and build

The builder `chb` comes from tamnd/chemistry3-agent. Install the release that `EDITION` names, with Python 3.14 and `uv`, from the root of a checkout of this repository:

```sh
uv tool install --force --python 3.14 "git+https://github.com/tamnd/chemistry3-agent@$(sed -n 's/^agent_version: *\([^ ]*\).*/\1/p' EDITION)"
```

Then, in the same folder:

```sh
chb check                  # all checks: structure, labels, concepts, style, budgets, Lean ties
chb build P2               # the PDF and the EPUB of one volume
chb build --all --draft    # a draft of every volume
```

The PDF needs Tectonic and the web pages need pandoc. `scripts/ci.sh` runs the same steps that the CI runs, with the checks of the roadmap.

## Repository layout

| Path | What it holds |
| --- | --- |
| `content/` | `series.yaml` and one folder for each volume, as `content/P2-general-chemistry-reactions-and-energy/` |
| `i18n/` | The languages, the Vietnamese text and the glossary of chemistry terms |
| `figs/<code>/` | One small program for each figure |
| `sims/<code>/` | The Go simulations, each with a test |
| `data/<code>/` | The fetch script, checksums, licence, citation and extract of each data set |
| `examples/<code>/` | Code that the text prints as listings, with tests |
| `concepts/` | The concept registry: one home for each concept |
| `constants/`, `quantities/` | The constants with their source, and the quantities with their symbols and dimensions |
| `elements.yaml`, `substances/` | The 118 elements, and one record for each substance, with names in two languages and sources |
| `refs/` | One file for each work cited |
| `style/` | The banned list of the writing standard |
| `roadmap.yaml` | The catalogue of all volumes |
| `docs/` | The docs for writers and the plan |

## Write for Chemistry 3.0

Read `CONTRIBUTING.md` first. It has the writing rules in short, the steps of a pull request and the checks, and it points to the full rules in `docs/`. What the books teach about dangerous substances, and what they leave out, is in the hazard policy, `docs/plan/52-hazard-policy.md`.

## Licenses

The text of the handbook is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license (CC BY-NC-SA 4.0): see `LICENSE`. The figure programs in `figs/`, the simulations in `sims/`, the code examples in `examples/` and the scripts are licensed under the MIT license: see `LICENSE-CODE`.

Copyright 2026 Duc-Tam Nguyen.
