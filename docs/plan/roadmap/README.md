# The roadmap

This folder is the map of Chemistry 3.0: every volume that the handbook needs, from "What is this made of?" at age five to the research of December 2026. Each volume is one block of data plus a plan in prose, so that a script can build the full list, check the graph of prerequisites, and check that the graduate and research volumes cover every section of Chemical Abstracts. A new volume is one new block. The rules are those of the Math 3.0 and Physics 3.0 roadmaps, with four changes: the field `phys3` for the physics that a volume uses, the field `cas` for the sections of Chemical Abstracts, a part **Figures** in each block, and a part **Misconceptions** up to the graduate level.

The map has 248 volumes and 99,628 pages of budget: 6 elementary, 6 middle, 13 high, 48 undergraduate, 85 graduate and 90 research volumes (volumes.md).

## The files

| File | What it holds |
| --- | --- |
| [README.md](README.md) | This file: shelves, codes, the volume block, the rules for growing the map, the checks |
| [levels.md](levels.md) | The reader, the six levels, the figure bar, what makes a volume easy to learn from |
| [volumes.md](volumes.md) | The list of all volumes by level, generated from the catalogue |
| [S-school.md](S-school.md) | Shelf S: school chemistry, from the kitchen to the olympiad |
| [F-foundations.md](F-foundations.md) | Shelf F: mathematics, laboratory practice, measurement, names, programming, symmetry, data, history, philosophy, safety, research practice, education |
| [P-physical.md](P-physical.md) | Shelf P: general chemistry, thermodynamics, kinetics, spectroscopy, electrochemistry, surfaces, photochemistry, nuclear chemistry |
| [Q-quantum-computational.md](Q-quantum-computational.md) | Shelf Q: quantum chemistry, electronic structure, simulation, machine-learned models |
| [A-analytical.md](A-analytical.md) | Shelf A: quantitative and instrumental analysis, structure determination, separation, sensors, imaging |
| [I-inorganic.md](I-inorganic.md) | Shelf I: main group, coordination, organometallic, bioinorganic, f elements, magnetism |
| [O-organic.md](O-organic.md) | Shelf O: organic chemistry, mechanisms, synthesis, natural products, supramolecular chemistry |
| [B-biochemistry.md](B-biochemistry.md) | Shelf B: biochemistry, chemical biology, medicinal chemistry, pharmacology |
| [M-materials.md](M-materials.md) | Shelf M: polymers, solids, nanochemistry, soft matter, metals, ceramics, batteries, frameworks |
| [E-environment-food.md](E-environment-food.md) | Shelf E: everyday things, environment, food, geochemistry, atmosphere, oceans, space, art |
| [T-technology.md](T-technology.md) | Shelf T: chemical engineering, catalysis, green and industrial chemistry, energy, recycling, chips |
| [X-frontiers.md](X-frontiers.md) | Shelf X: research programmes that join two or more shelves |
| [paths.md](paths.md) | Reading paths for 27 kinds of reader |
| [coverage.md](coverage.md) | The 80 sections of Chemical Abstracts and the volumes that cover each one |
| [graph.md](graph.md) | The graph of prerequisites, the concept homes, the edges to the two sister projects |
| [phases.md](phases.md) | The order of writing |
| [tools/catalogue.py](tools/catalogue.py) | The master catalogue: one line per volume, the checks and the generators of the tables |
| [tools/check_shelves.py](tools/check_shelves.py) | Checks the shelf files against the catalogue and the form of each block |
| [tools/regen.py](tools/regen.py) | Rewrites `volumes.md` and the generated blocks of the other files; `--check` fails if one is stale |

## Shelves

| Shelf | Letter | Subject | Levels | Volumes |
| --- | --- | --- | --- | --- |
| School chemistry | S | One sequence from materials and mixtures through particles, reactions, acids, atoms, bonds, moles, equilibrium, redox and organic chemistry to the olympiad | elementary, middle, high | 25 |
| Foundations and methods | F | Mathematics, laboratory practice and safety, measurement, nomenclature, programming, symmetry, chemometrics, cheminformatics, machine learning, history, philosophy, research practice, education | undergraduate to research | 16 |
| Physical chemistry | P | General chemistry, thermodynamics, kinetics, spectroscopy, statistical thermodynamics, electrochemistry, surfaces, photochemistry, nuclear chemistry, reaction dynamics, magnetic resonance, reaction networks | undergraduate to research | 26 |
| Quantum, theoretical and computational chemistry | Q | Quantum chemistry, electronic structure, density functional theory, molecular simulation, rate theory, excited states, machine-learned potentials, quantum computing | undergraduate to research | 16 |
| Analytical chemistry and measurement | A | Titration to instruments, structure determination, separation, mass spectrometry, crystallography, microscopy, sensors, forensics, metrology, omics, imaging | undergraduate to research | 18 |
| Inorganic chemistry | I | Main group, coordination, organometallic, bioinorganic, ligand field theory, f elements, clusters, small molecules, superheavy elements, magnets, high pressure | undergraduate to research | 15 |
| Organic chemistry | O | Structure and reactivity, mechanisms, synthesis, heterocycles, catalysis, stereochemistry, natural products, carbohydrates, supramolecular chemistry, molecular machines | undergraduate to research | 21 |
| Biochemistry, chemical biology and medicinal chemistry | B | Biomolecules, metabolism, enzymes, nucleic acids, proteins, membranes, pharmacology, drug delivery, protein design, RNA medicines, synthetic biology, antimicrobials | undergraduate to research | 27 |
| Polymers and materials | M | Polymers, solids, nanochemistry, soft matter, ceramics, alloys, dyes, porous solids, thin films, biomaterials, batteries, perovskites, frameworks, two-dimensional materials | undergraduate to research | 24 |
| Environment, Earth, food and everyday life | E | Everyday things, environment, food, geochemistry, atmosphere, water, soil, oceans, space, isotopes, fragrance, art, aerosols, PFAS, microplastics, carbon removal | undergraduate to research | 20 |
| Technology, catalysis, energy and industry | T | Chemical engineering, green and industrial chemistry, catalysis, fuels, metallurgy, polymers and formulation, bioprocess, wood, electrochemical energy, nuclear technology, recycling, electrocatalysis, ammonia, carbon dioxide, chips | undergraduate to research | 31 |
| Frontiers | X | Origins of life, autonomous laboratories, artificial intelligence, systems chemistry, handedness, extreme conditions, a carbon-neutral industry, open science, open problems | research | 9 |

School chemistry is one shelf because a child learns science as one sequence. From the first year of university on, the subject shelves take over. A strong high school student reads S24 and S25, which reach the level of the International Chemistry Olympiad.

General chemistry has its home on shelf P, as P1 and P2, because the shelf has the ideas that every other shelf uses. The borders between P and Q, P and A, O and B, and M and T are in the introductions of the shelf files.

## Where Lean has each shelf

The Lean source builds on Mathlib and on Physlib. ../43-lean.md gives the design and ../01-research-2026.md the state of the libraries. The short form:

| Shelf | What Lean can check well | What has little support |
| --- | --- | --- |
| S, F | Balancing as linear algebra over the integers, units, the algebra of pH and half-life, error propagation, group theory and character tables | Nomenclature rules (checked by programs, not by proofs) |
| P | Rate laws as differential equations, thermodynamic identities, Langmuir and BET, reaction networks, partition functions of simple models | Real mixtures, spectra |
| Q | The simple exact models, the variational principle in finite dimension, Hückel theory, pair potentials | Molecular electronic structure beyond finite matrices |
| A | Speciation polynomials, least squares, Bragg's law and lattice sums | Instruments |
| I, O | Symmetry, crystal field splitting patterns, orbital symmetry as linear algebra, isomer counting by Pólya's theorem | Mechanisms |
| B | Michaelis-Menten, cooperative binding, compartment models | Most of biochemistry |
| M | Chain length distributions, random walks, crystallographic restriction, percolation bounds | Materials properties |
| E, T | Box models, mass balance, reactor equations, distillation stages | Complex systems |
| X | The pieces of the shelves that each volume joins | The rest, with a written reason |

## Codes

- A code is the shelf letter and a number: `S4`, `O2`, `M15`. Numbers are given in the order of the catalogue and are never given twice.
- The codes share letters with Math 3.0 and Physics 3.0 but live in their own namespace. In text that mixes the projects, write `chemistry3:P4`, `physics3:T1`, `math3:N4`. Inside a Chemistry 3.0 file, a bare code is a chemistry code.
- The level is an attribute of the volume, never read from the code.
- Before its first release a volume can be renumbered. After its first release a code never changes. A split or a merge gives new codes, and the old code becomes a redirect.

## The volume block

Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan in prose, one paragraph for each part.

````markdown
### P4 Chemical Kinetics

```yaml
code: P4
title: Chemical Kinetics
slug: chemical-kinetics
shelf: P
level: undergraduate        # elementary | middle | high | undergraduate | graduate | research
year: 2                     # undergraduate only: 1 to 4 (school levels have grades: [7, 8] here)
prereqs: [P2, F1]           # direct chemistry prerequisites only
math3: [math3:N4]           # direct Math 3.0 prerequisites
phys3: []                   # direct Physics 3.0 prerequisites
cas: [67]                   # sections of Chemical Abstracts, from the first year of university on
pages: 400                  # the budget
status: planned             # planned | writing | review | released | redirect | withdrawn
state: 2026-12              # graduate and research only: the month the survey of the literature was closed
```

**Why read it.** What this volume lets you do that you could not do before, and why it matters.

**Milestone.** The result that the volume reaches, stated so that a reader can check that they reached it.

**Chapters.** 1 Title: the question, and where the answer goes; 2 Title: ...; (8 to 14 chapters, in parts where the volume is long).

**Figures.** (1) ...; (2) ...; the pictures that the volume cannot do without, with the kind of each.

**Experiments.** What the reader does at home or in a supervised laboratory, and the published data that the volume analyses, with the sources.

**Simulations.** `name`: what it computes; check: the known result that it must reproduce.

**Misconceptions.** (up to graduate) The wrong ideas that readers bring, and what settles each.

**Recent research.** (graduate and research) Results and open problems from about 2015 to 2026, checked, with names and years.

**Sources.** The textbooks, reviews and open texts that the volume follows or answers.

**Lean.** What Lean can check in the volume, and what has little support, with the reason.

**Links.** The volumes of the three projects that it uses and opens.
````

## Rules for growing the map

1. **One milestone, one volume.** A new volume needs a milestone that no other volume reaches, and at least the minimum pages of its level to reach it.
2. **One concept, one home.** Each concept (a law, a quantity, a model, a reaction type, a technique, a class of substances) has one home volume where it is explained in full. Other volumes recall it in one paragraph and link to the home. If more than a third of the concepts of a proposed volume have a home elsewhere, it is a set of chapters for existing volumes.
3. **Levels do not go down.** Each prerequisite has a level at most the level of the volume, and inside undergraduate at most the same year. The same holds for the prerequisites in the sister projects.
4. **Graduate and research volumes cover all of chemistry.** Each of the 80 sections of Chemical Abstracts has at least one graduate and one research volume, or a written exception. The list has one exception: section 50, Propellants and Explosives, has no research volume, by the hazard policy (../52-hazard-policy.md).
5. **Research stays current.** The yearly review updates "Recent research". A volume whose `state` is older than three years gets an issue. A result that fails later is corrected in the next release, with a note.
6. **The experiment comes with the theory.** Each volume names its experiments or its data. A volume of theory names the measurements that test it.
7. **The pictures are planned with the text.** A volume without eight planned key figures is not ready to be written.
8. **One pull request.** A change to the map changes the catalogue, the shelf file, the generated files, and the paths and coverage that it touches, together.

## The checks

`chb roadmap check` fails on:

1. a YAML block with a missing or wrong field, or a code that does not match its heading;
2. a code or a title given twice, or a gap in the numbers of a shelf;
3. a prerequisite that does not exist, or that breaks the level rule, in any of the three projects;
4. a cycle, or a redundant prerequisite (one that another one implies);
5. a page budget outside the range of the level;
6. a section of Chemical Abstracts with no graduate or no research volume and no written exception;
7. a volume plan without all its parts, eight chapters and eight planned figures;
8. a generated part that differs from the output of the script.

The Python prototypes run these checks in this folder: `python3 tools/catalogue.py check` (2 to 6), `python3 tools/check_shelves.py` (1 and 7, with the style rules) and `python3 tools/regen.py --check` (8). The other commands of the catalogue print the generated parts: `volumes`, `budgets`, `paths`, `graph`, `phases`, `coverage`, `order`, `table` and `yaml`. The tools read the sister catalogues from `MATH3_ROADMAP` and `PHYSICS3_ROADMAP`.
