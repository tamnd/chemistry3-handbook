# Chemistry 3.0: the plan

Chemistry 3.0 is a handbook of all of chemistry, from the first spoon of salt that disappears in water to the research of December 2026. It is written for people who learn from the page, by themselves and with others. It is the third sibling: Math 3.0 gives the mathematics, Physics 3.0 gives the physics, Chemistry 3.0 gives the chemistry, and the three link to each other. Each law and model comes with its evidence: an experiment that the reader does with safe things, or real published data that the reader analyses, or both. Each reaction equation is balanced by a program, each structure is drawn from a checked record, each number has a source, each simulation is a Go program with a test, and the mathematical steps are checked in Lean where Lean can state them.

The second promise is pictures. Chemistry happens at a scale that nobody sees, and most of the trouble that learners have comes from there. So every main idea is drawn three times: what you see, what the particles do, and what the symbols say. A school or undergraduate volume has at least one figure for each page as a mean, and roadmap/levels.md says which pages may have none.

The map has 248 volumes and about 100,000 pages of budget on 12 shelves: 25 school volumes from age 5 to 18, 48 undergraduate volumes, 85 graduate volumes and 90 research volumes. The list of all volumes is [roadmap/volumes.md](roadmap/volumes.md). The plan of each volume is in its shelf file.

## The files of this plan

| File | What it decides |
| --- | --- |
| [00-README.md](00-README.md) | This file: the project in short, the decisions that all other files follow, the first weeks |
| [01-research-2026.md](01-research-2026.md) | The facts the plan stands on: open texts and their gaps, curricula, chemistry education research, chemistry in Lean, data and constants, tools, images, the state of chemistry in December 2026, the taxonomies |
| [02-the-goal.md](02-the-goal.md) | The goal, the meaning of "all of chemistry", the levels of success, the non-goals, the signals that the plan is wrong |
| [roadmap/levels.md](roadmap/levels.md) | The reader, the six levels, the design and the figure bar for each level, what makes a volume easy to learn from |
| [roadmap/README.md](roadmap/README.md) | Shelves, codes, the volume block, the rules for growing the map, the checks |
| [roadmap/volumes.md](roadmap/volumes.md) | The list of all 248 volumes, generated from `roadmap/tools/catalogue.py` |
| [roadmap/S-school.md](roadmap/S-school.md) to [roadmap/X-frontiers.md](roadmap/X-frontiers.md) | The 12 shelf files: the plan of each volume |
| [roadmap/paths.md](roadmap/paths.md) | Reading paths for 27 kinds of reader |
| [roadmap/coverage.md](roadmap/coverage.md) | The 80 sections of Chemical Abstracts and the volumes that cover each |
| [roadmap/graph.md](roadmap/graph.md) | The graph of prerequisites, the concept homes, the edges to Math 3.0 and Physics 3.0 |
| [roadmap/phases.md](roadmap/phases.md) | The order of writing, phase by phase |
| [volumes/P1.md](volumes/P1.md) | The detailed plan of P1, the first undergraduate volume: 14 chapters that several writers can write at the same time, with the battery lab in full |
| [volumes/P2.md](volumes/P2.md) | The detailed plan of a volume before its first chapter is written: notation, budgets, sections, figures, labs, data, simulations and Lean. P2 is the first, with the sample chapter in full |
| [volumes/F1.md](volumes/F1.md) | The detailed plan of F1, the mathematics for the first two years of chemistry: 13 chapters, eight of which can start at once, with the simulations and the Lean statements after the text |
| [volumes/F2.md](volumes/F2.md) | The detailed plan of F2, the hands and the habits of the laboratory: 14 chapters, twelve of which can start at once, with one table of hazards for all of them, the two tasks of the milestone, and fifteen decisions for a safety reviewer |
| [volumes/F3.md](volumes/F3.md) | The detailed plan of F3, the volume on uncertainty: 13 chapters that do not wait for each other, eight shared statements, and the points where P1, P2 and F3 agree |
| [volumes/F4.md](volumes/F4.md) | The detailed plan of F4, names, formulas and structures: 13 chapters, eleven of which can start at once, with the 60 substances of the milestone and the simulations and the Lean statements after the text |
| [volumes/I1.md](volumes/I1.md) | The detailed plan of I1, the first volume of inorganic chemistry: 14 chapters, twelve of which can start at once, with the shared tables of heats, potentials and distances, the two milestone pages on compounds that can exist, and the list of what the volume leaves out for safety |
| [volumes/O1.md](volumes/O1.md) | The detailed plan of O1, the first course of organic chemistry: 14 chapters, twelve of which can start at once, with the shared tables of numbers, the milestone of 1935 and the simulations and the Lean statements after the text |
| [volumes/S13.md](volumes/S13.md) | The detailed plan of S13, the first school volume, on atoms and the periodic table: 12 chapters, ten of which can start at once, with home labs for a reader of 14, and the ideas of S10 and S11 explained from zero |
| [volumes/S14.md](volumes/S14.md) | The detailed plan of S14, on bonds, shapes and crystals: 12 chapters, eight of which can start at once, with home labs for a reader of 14, and a table of the points where S13, S14 and P1 must say the same |
| [volumes/S15.md](volumes/S15.md) | The detailed plan of S15, on the mole, equations and concentration: 12 chapters, eight of which can start at once, with a short way for a reader of grade 8 and the pages that go one step further |
| [volumes/E1.md](volumes/E1.md) | The detailed plan of E1, one house on one ordinary day: 14 chapters, thirteen of which can start at once, with the ideas that each chapter tells from zero, the products that must never meet and a list of what is not checked |
| [volumes/E2.md](volumes/E2.md) | The detailed plan of E2, environmental chemistry: 14 chapters, twelve of which can start at once, each with a ledger of what is measured, calculated and still argued about, shared tables of numbers with their year, open data with their licences, home labs without a pollutant and a list of what is not checked |
| [volumes/E3.md](volumes/E3.md) | The detailed plan of E3, food chemistry: 14 chapters, eleven of which can start at once, with shared tables of water activity, heat and rates, eight home labs in which nothing is eaten, tasted or heated above 50 °C, data labs on browning, survival and headlines, and a list of what is not checked |
| [volumes/A1.md](volumes/A1.md) | The detailed plan of A1, quantitative analysis: 14 chapters, eleven of which can start at once, with the shared tables of constants and certificates, the milestone of one tablet, and nine home labs that use only a kitchen scale, food, water and paper |
| [volumes/A2.md](volumes/A2.md) | The detailed plan of A2, structure determination by spectroscopy: 14 cases, twelve of which can start at once, with their sections, figures, labs, problems, data and sources, shared tables of shifts and masses, and thirty sealed files |
| [volumes/T4.md](volumes/T4.md) | The detailed plan of T4, industrial chemistry: 14 chapters, eleven of which can start at once, with shared tables of energies, equilibria and tonnes, three home labs and twenty-seven paper and data labs, the milestone of the ammonia plant on one page, and a closed list of what the volume does not tell |
| [volumes/I3.md](volumes/I3.md) | The detailed plan of I3, organometallic chemistry: 14 chapters, eleven of which can start at once, with one way to count the electrons of a complex, shared tables of CO bands, phosphines, distances and rates, labs of paper, clay and data only, the two milestone pages, and a closed list of what the volume does not tell |
| [volumes/M3.md](volumes/M3.md) | The detailed plan of M3, materials chemistry: 14 chapters, eleven of which can start at once, with one rule (a part has a job, and the job decides), shared tables of real tensile and fatigue tests, diodes, magnets and heat, seven home labs with paper, clay and salt, the milestone page, and a closed list of what the volume does not tell |
| [volumes/P9.md](volumes/P9.md) | The detailed plan of P9, photochemistry: 14 chapters, ten of which can start at once, with one rule (count the fates of an excited molecule), shared tables of open data on acetone, glowing proteins, an oxygen sensor and ozone, four home labs with daylight behind a closed window and no lamp, the milestone "A line, a rate and a yield", and a closed list of what the volume does not tell |
| [volumes/P10.md](volumes/P10.md) | The detailed plan of P10, nuclear and radiochemistry: 14 chapters, ten of which can start at once, with one rule (write the book of nuclei), shared tables of half-lives, masses, doses and yields, no lab with radioactive material, three home labs with dice and paper, the milestone "A date and its judge" with IntCal20, and the list of what the volume leaves out with a reason for each |
| [volumes/E4.md](volumes/E4.md) | The detailed plan of E4, geochemistry: 14 chapters, nine of which can start at once, with one rule (ask the stone what it keeps, what it lost and when it closed), shared tables of crust, minerals, meteorites, springs and ores, four home labs with things from a shop and no found stone, the milestone "A date and a rain", and the list of what the volume leaves out with a reason for each |
| [40-the-chapter.md](40-the-chapter.md) | The chapter standard: the parts of a chapter, the voice, the three views, the forms of the text |
| [41-experiments.md](41-experiments.md) | Kitchen labs, phone labs, supervised labs, real data labs, the kits |
| [42-figures-and-code.md](42-figures-and-code.md) | Figures as programs, molecules in 3D, photographs, simulations in Go, the checks on all of them |
| [43-lean.md](43-lean.md) | Lean in a chemistry handbook: what is checked and what is not |
| [44-numbers-and-data.md](44-numbers-and-data.md) | Elements, substances, constants, thermodynamic data, uncertainties, data sets and their licences |
| [45-architecture.md](45-architecture.md) | The repositories, the toolchain `chb`, the build, the servers |
| [46-site.md](46-site.md) | The website |
| [47-languages.md](47-languages.md) | English and Vietnamese, the names of the elements and compounds, the glossary |
| [48-quality.md](48-quality.md) | The checks, the second reading, the list of chemistry faults, the definition of done |
| [49-milestones.md](49-milestones.md) | The first milestones with their issues, ready to create |
| [50-risks.md](50-risks.md) | Risks and the response to each |
| [51-open-questions.md](51-open-questions.md) | The decisions that are still open, with a recommendation for each |
| [52-hazard-policy.md](52-hazard-policy.md) | What the handbook teaches about dangerous chemistry, and what it never prints |
| [roadmap/tools/](roadmap/tools/catalogue.py) | The master catalogue (`catalogue.py`), the checker of the shelf files (`check_shelves.py`) and the generator of the tables (`regen.py`) |

## The decisions

Each other file follows these. A change to one of them is a change to this file first.

**D1. Four repositories, copied from Physics 3.0.** `tamnd/chemistry3-handbook` holds the content and nothing else: the text, the translations, the registries, the references, the program of each figure, the Go programs and the data folders. `tamnd/chemistry3-lean` holds the Lean source. `tamnd/chemistry3` holds the website. `tamnd/chemistry3-agent` holds the toolchain `chb`, a copy of `phb` of `tamnd/physics3-agent` with the checks that chemistry needs. A copy, not a shared library, so that work on one project never breaks another. A fix that a sibling needs is ported by hand in its own pull request. All four are public from the setup (45-architecture.md).

**D2. The reader.** The reader is a self-learner who learns in company (roadmap/levels.md). The school shelf takes a child with a parent, or an adult who starts again, from the kitchen to the end of school. The university volumes start there.

**D3. Shelves, levels and codes.** Twelve shelves: S, F, P, Q, A, I, O, B, M, E, T, X (roadmap/README.md). The code of a volume is the shelf letter and a number. The level is an attribute. In text that mixes the projects, a chemistry code is `chemistry3:O1`, a physics code `physics3:Q2`, and a mathematics code `math3:N4`.

**D4. Titles and files.** A title is the plain name of the subject. The folder of a volume is `content/<code>-<slug>/`. The files of a release are `<code>-<slug>-<version>.pdf` and `.epub`. The series title is "Chemistry 3.0".

**D5. Math 3.0 is the mathematics and Physics 3.0 is the physics.** A volume names its prerequisites there (`math3:`, `phys3:`) and does not teach them again. F1 gives the mathematics in the form that chemists use. A chemistry reader never needs more physics than the volume names, and the volume recalls the result that it uses in one paragraph.

**D6. One concept, one home.** Each concept has one home section. `concepts/` lists them. Each quantity has one symbol, from the IUPAC Green Book. Each substance has one record in the registry `substances/`, each element one record in `elements.yaml`, and each reaction that the text uses has one record with its equation.

**D7. Three views of each idea.** Each main idea appears as what you see (the macroscopic view), what the particles do (the particle view), and what the symbols say (formulas, equations, graphs). The three stand side by side in one figure, with the same colours for the same things. This is the signature of the series. Chemistry education research since Johnstone (1991) says that the steps between these views are where learners get lost (01-research-2026.md, 40-the-chapter.md).

**D8. Pictures come first.** Each level has a figure bar that `chb check` counts: a figure on each page up to the undergraduate level, and at least one for each main result above it (roadmap/levels.md). Each figure is a program, or a photograph or micrograph with an open licence and a source. From the high school level up, each chapter has at least one molecule or simulation that the reader can turn, drag or change on the site.

**D9. Each law with its evidence.** Each law, model and mechanism comes with the measurement that supports it and with the place where it fails. A reaction mechanism is a model: the text says which experiment rules out the alternatives.

**D10. Each equation is checked.** `chb` balances every reaction equation in atoms and charge, checks oxidation numbers and electron counts, and compares the formula, the name, the structure and the molar mass of each substance with its record. A structure is stored once as a line notation (SMILES) with its InChIKey, and every drawing of it comes from there.

**D11. Each number is checked.** Constants come from CODATA, atomic weights from IUPAC, thermodynamic values from named tables with their year. Worked examples are recomputed by the build. A measured value has its uncertainty and its source (44-numbers-and-data.md).

**D12. Simulations are Go programs.** Each simulation is a small Go program in `sims/<code>/<name>/` with a test against a known result: an exact solution, a conserved quantity or a published number. The same program runs in the book, on the command line and in the browser as WebAssembly (42-figures-and-code.md).

**D13. Lean where it helps, with an honest reason where it does not.** `chemistry3-lean` builds on Mathlib and Physlib. It checks the mathematics of chemistry: balancing as linear algebra, rate laws and their solutions, thermodynamic identities, reaction networks, symmetry, the simple quantum models. The book never says that Lean checked chemistry (43-lean.md).

**D14. Real data, kept and cited.** Each data set has a fetch script, checksums, a licence and a citation, and an extract under 2 MB in the repository. A data set with an unclear licence is linked, not copied. Readings that were made by a program for practice carry the word "simulated" in the text, the caption and the file.

**D15. Safety first, in two parts.** Home labs use kitchen and pharmacy materials only, and each has a safety box. The hazard policy (52-hazard-policy.md) says what the handbook never prints: no procedure for explosives, chemical weapons, toxins or controlled drugs. The subjects are taught as history, mechanism, detection, medicine, law and safety. No volume goes round this policy.

**D16. Plain English by people's standards.** The text reads as a good teacher talks: a question first, short sentences, one new idea at a time, a story where a story is true, no hype and no false ease. ASD-STE100 style, no em dash and no en dash, one paragraph on one line, and the banned list of the series. The books say in their front matter how they were made and who read them.

**D17. Budgets are checked.** Each volume has a page budget in the catalogue and each chapter has one in its volume plan. `chb check` warns at 10 percent over and fails at 25 percent over. The budgets of the first chapters are set again from a built draft, not from a guess.

**D18. Releases are regular.** A patch release goes out about once a day when something changed, with the PDF and the EPUB of every volume that changed, in both languages. A minor release ends a milestone. The release does not wait for the last small fix.

**D19. English and Vietnamese from the start.** English is the source. Each chapter gets its Vietnamese text in a pull request that follows the English one, and a volume is not complete without it. A glossary fixes one Vietnamese word for each term, and the names of the elements and compounds follow the IUPAC style of the Vietnamese school programme of 2018 (47-languages.md).

**D20. Research is dated.** Each graduate and research volume has `state: YYYY-MM`, the month when its survey of the literature closed. The yearly review renews it. A claim that fails later is corrected in the next release with a note.

**D21. Builds on the servers.** No build on the Mac: Go tests, Lean, books and figures run on server1 to server4, Lean on server3 or server4. The Mac edits and views.

**D22. Many hands, few conflicts.** Each pull request adds its own change note file, its own registry files and its own label prefixes, so that ten writers can work at the same time without a conflict. These are the main lessons of the first weeks of Physics 3.0 (45-architecture.md).

## The phases

| Phase | Releases | Content |
| --- | --- | --- |
| 0. Tools | v0.1.0 to v0.4.0 | The four repositories; the chemistry checks of `chb` (equations, substances, structures, hazards); Lean, figures with molecules, simulations and data; one sample chapter from end to end in English and Vietnamese |
| 1. Pilot | v0.5.0, v0.6.0 | P1 General Chemistry: The Structure of Matter, then P2 General Chemistry: Reactions and Energy |
| 2. First year | v0.7.0 to v0.12.0 | F4, F2, F3, F1, O1, E1 |
| 3. Review | v1.0.0 | A second reader for each of the eight first-year volumes; the first full public release |
| 4. Year two | v1.x, then v2.0.0 | The 11 year 2 volumes |
| 5. Year three | v2.x, then v3.0.0 | The 15 year 3 volumes |
| 6. Year four | v3.x, then v4.0.0 | The 14 year 4 volumes |
| 7. Graduate | v4.x, then v5.0.0 | The 85 graduate volumes |
| 8. Research | v5.x, then v6.0.0 | The 90 research volumes, with shelf X |
| S. School track | beside phases 2 to 8 | High school first (S13 to S23), then middle, elementary, and the olympiad volumes S24 and S25 |

roadmap/phases.md gives the order inside each phase, and 49-milestones.md the first milestones.

## The first weeks

1. Create the four repositories from those of Physics 3.0, with the labels and the milestones of 49-milestones.md, and copy this plan with the folder `roadmap/` and its tools into `chemistry3-handbook/docs/plan/`.
2. Add the chemistry checks to `chb`: balanced equations, elements, substances and structures, hazards (v0.2.0).
3. Add the figure library for molecules, energy profiles, apparatus and the three views, and the 3D viewer of the site (v0.3.0).
4. Pin Mathlib and Physlib in chemistry3-lean on server3 and tie the first statements to the book (v0.3.0).
5. Write the chapter "How Fast?" of P2 from end to end: text, the vitamin C clock at the kitchen table, real rate data, a Go simulation, more than thirty figures, a Lean box, Vietnamese (v0.4.0). Read it as a learner would, fix what is wrong, then start the pilot.
