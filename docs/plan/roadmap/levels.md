# Levels and the reader

This file defines the six levels of Chemistry 3.0. A level says who the reader is at the start of a volume, what the volume promises at the end, how it speaks and looks, how large it is, what the reader does with their hands, and what a computer checks. It is an attribute of the volume, separate from its code. The levels are those of Math 3.0 and Physics 3.0, so that a reader can read the three series side by side.

## The reader

The reader is a self-learner who learns in company. They study from the page, with no teacher to explain a hard step, and they want to share what they learn: with a study group, a parent or a child, a forum, a friend who reads the same volume. Every design choice serves that reader.

- Every step is on the page. Nothing needs a lecture to be understood.
- Every claim can be checked: by an experiment the reader can do, by data the reader can download, by a derivation the reader can follow, or by a program the reader can run.
- Every idea that lives at the scale of atoms has a picture at the scale of atoms.
- Every chapter gives the reader something to show and something to talk about: a colour change on the kitchen table, a graph they made, a molecule they can turn on a screen, a question that the chapter leaves open.

Three readers stand for the others. The second reading (../48-quality.md) reads each chapter as one of them.

| Reader | Who they are | What stops them |
| --- | --- | --- |
| A child or teenager with a parent | Curious, likes to do things, reads the pictures first | A page with no picture; a word that nobody explained; an activity that needs things they do not have |
| An adult who starts again | Liked or feared chemistry at school, has an hour in the evening | A symbol used before it is explained; "it is easy to see"; a rule to learn by heart with no reason |
| A student or a professional who crosses a border | Knows one part of science well and needs another | A survey without the calculation; a claim without its source; out-of-date research |

## Summary

| Level | Usual age or stage | Reader at the start | Pages | Chapters | Hands-on | Lean target |
| --- | --- | --- | --- | --- | --- | --- |
| elementary | 5 to 11, school years 1 to 5 | Can speak and listen; reads with an adult at first | 120 to 200 | 8 to 12 short | An activity on most page spreads, with things from the kitchen and the garden | Not shown; the build checks the numbers |
| middle | 11 to 14, school years 6 to 8 | The elementary volumes and Math 3.0 to the same grade | 200 to 280 | 8 to 12 | One experiment in each section, with kitchen materials and a phone | Not shown; the build checks equations and numbers |
| high | 14 to 18, school years 9 to 12 | The middle volumes; Math 3.0 to the same grade | 250 to 400 | 8 to 12 | One experiment in each chapter with a data analysis; harder ones marked for a supervised laboratory | A few "a computer checked this" boxes: balancing, half-life, pH algebra |
| undergraduate | University years 1 to 4 (field `year`) | The high volumes or the prerequisites named, and the Math 3.0 and Physics 3.0 volumes named | 300 to 500 | 8 to 14 | A home lab or a data lab in each chapter | Lean boxes for the mathematical steps of the main derivations |
| graduate | Master's and the first years of a PhD | The undergraduate volumes of the area | 320 to 550 | 8 to 14 | Real spectra, structures, kinetics and trajectories from open data; simulations that reproduce published results | Lean boxes where Mathlib or Physlib has the tools |
| research | A PhD student who enters a field, or a researcher from another field | The graduate volumes of the area | 300 to 500 | 8 to 12 | Reproductions of published results from open data and open code | What Lean can state; the rest with a written reason |

The ranges of pages are a guess until the drafts of a volume are built; after that the budget comes from the drafts (D17), so F1 has 756 pages, with 70 pages of solutions in it, F2 has 758, with 72 pages of solutions in it, F3 has 698, with 50 pages of solutions in it, S13 has 514, with 38, E1 has 711, with 60, P1 has 808, with 70, P2 has 853, with 66, and O1 has 778, with 78. P3 has 772, with 60, and P4 has 751, with 58, and F5 has 720, with 70, and P7 has 653, with 42, counted in the draft of the whole volume. F7 has 655, with 70, counted in the same way. F6 has 750, with 66, counted in the same way; 23 of its pages stand for front and back matter that is not written. I1 has 751, with 62 pages of solutions. S14 has 534, with 52, and S15 has 465, with 42. S1 has 297, with 28 pages of solutions: it is set in 14 pt type for a child of six to eight, and the number is counted in the draft of the whole volume in that size. T1 has 634, with 56, counted in the draft of the whole volume.

The year field of an undergraduate volume says when a student usually reads it. Inside the undergraduate level, a prerequisite never has a larger year than the volume.

- Year 1, the core: P1 and P2 General Chemistry, O1 Organic Chemistry I, F1 Mathematics for Chemists, F2 Laboratory Practice and Safety, F3 Measurement and Statistics, F4 The Language of Chemistry, and E1 Chemistry of Everyday Things as the first elective.
- Year 2: P3 Chemical Thermodynamics, P4 Chemical Kinetics, O2 Organic Chemistry II, I1 Main Group Chemistry, A1 Quantitative Analysis, A2 Structure Determination, B1 Biochemistry, F5 Programming and Data, F6 History, E2 Environmental Chemistry, T1 Chemical Engineering Principles.
- Year 3: Q1 Quantum Chemistry, P5 Molecular Spectroscopy, P6 Statistical Thermodynamics, P7 Electrochemistry, F7 Symmetry, I2 Coordination Chemistry, O3 Physical Organic Chemistry, A3 Instrumental Analysis, B2 Metabolism, B3 Molecular Biology, M1 Polymer Chemistry, E3 Food Chemistry, and T2, T3, T4 in chemical technology.
- Year 4: O4 Organic Synthesis, O5 Heterocycles, I3 Organometallics, Q2 Computational Chemistry, P8 Surfaces and Colloids, P9 Photochemistry, P10 Nuclear and Radiochemistry, M2 Solid State, M3 Materials, B4 Chemical Biology, B5 Medicinal Chemistry, E4 Geochemistry, T5 Catalysis, T6 Reaction Engineering.

## The figure bar

Pictures carry half of the explanation. The bar is a minimum, and `chb check` counts it for each chapter and each built page.

| Level | Figures on the page | Kinds that each chapter must have | On the site |
| --- | --- | --- | --- |
| elementary | At least one on each page; most pages are more picture than text; a picture for each step of an activity | A large opening picture; a "zoom in" from the thing to its particles | One animation for each chapter |
| middle | At least one on each page, two on most pages | Opening picture; one three-views figure for each main idea; a drawing of each experiment | One slider or animation for each main idea |
| high | At least one on each page, about one for each 300 words | Opening figure; three views; energy or concentration graph; apparatus | At least three moving or 3D figures in each chapter |
| undergraduate | At least one on each page, about one for each 350 words | Opening figure; three views for each main idea; each mechanism with arrows and with its energy profile; each data set with its uncertainty | At least three moving or 3D figures in each chapter, and each named molecule in 3D |
| graduate | At least one for each 450 words, and one for each main result | A map of the ideas of the chapter; the key data, drawn again from the published numbers | 3D structures from the open databases; the simulations of the chapter |
| research | At least one for each 600 words, and one for each main result and each data set | A map of the field; the key data, drawn again; a table of what is known and what is open | The simulations and the reproduced results |

At least one problem in three has a figure, at every level.

**An exception: S1, S2 and S3 have no particles.** The table asks each elementary chapter for a "zoom in" from the thing to its particles, and the table below for dots and balls. This holds from the volume on where the shelf brings particles, and that is S7. In S1, S2 and S3 the zoom stops at what an eye or a hand lens shows: threads, holes, grains, crystals, bubbles. No page of them has dots or balls for matter, and a reader or a checker does not call this a fault. The reason is in the plan of the shelf ([S-school.md](S-school.md)) and in the plan of [S1](../volumes/S1.md): a child of six to eight can test what a lens shows, and cannot test a particle.

**The line for the adult in S1 to S3.** An adult reads these volumes aloud. Each spread has one line for the adult, at most two short sentences: what to ask and what not to say. The text for the child has no such note.

The bar of one figure for each page is a mean over the pages of the opening, the sections and the labs. Pages of problems, answers, summary and notes do not count, and a figure there is welcome. A single page of the text may have no figure only if it is a page of the high school level or above whose worked example or derivation goes on from the page before. A school volume below the high school level has no such page in its text.

## Design for each level

The chapter standard (../40-the-chapter.md) holds for every level. This table adds what changes.

| Part | elementary | middle | high | undergraduate | graduate | research |
| --- | --- | --- | --- | --- | --- | --- |
| Voice | Sentences of about 10 words; "you" and "we"; one new word on a page | Short sentences; the reason for each rule | Plain English; words and symbols together | Plain English | Plain English with the terms of the field | Plain English with the terms and the literature |
| Opening of a chapter | Something to see or do today, with a large picture | A puzzle from daily life that a test answers | A question about the world | A phenomenon, a measurement or a substance with a story | The question of the field that the chapter serves | The open question and why it matters now |
| The particle view | Dots and balls for "tiny pieces", never called proof | Particle drawings of each change; formulas at the end | Structures, orbitals as clouds, simple mechanisms | Mechanisms, orbitals, energy surfaces | Computed densities, trajectories, structures | As the subject needs |
| Experiments | A kitchen activity on most spreads, "with an adult" where needed | One in each section, record and explain | One in each chapter with a graph and an uncertainty | A home lab in most chapters and one analysis of real data in each | Published data sets | Reproduction of a published result in most chapters |
| Symbols and equations | Names only | Word equations, then formulas and balanced equations | Balanced equations, moles, equilibrium expressions | All, with mechanisms and state symbols | All | All |
| Numbers | Counting, comparing, "about" | Units, simple ratios | Moles, significant figures, uncertainties | Error propagation, fits, activities | As undergraduate, with a comparison of sources | As graduate, with the state of the measurement |
| Worked examples | Many, step by step with pictures | Many, each step named | Several in each section | Several in each section | One or two in each section | Model calculations |
| Check yourself | After each spread, two or three questions | After each section | After each section | After each section | At the end of a section | None; problems only |
| Problems | 10 to 20 for each chapter, all answers; games | 15 to 25, all answers | 15 to 25, solutions to ★ and ★★, hints to ★★★ | At least 15 on a ladder ★ to ★★★, of all kinds | At least 12, with hints | Problems and projects from the literature |
| Simulation | An animation on the site | A slider on the site | Short Go programs the reader can run and change | Go programs in most chapters | Go programs that reproduce published results | Go for the models; research codes cited |
| Safety | Every activity marked | The same, with the reason for each rule | A safety box for each experiment, with the hazard pictograms | A safety box for each home lab; full hazard data for each supervised lab | By reference to F2 and F15 | By reference to F2 and F15 |
| For adults | A note for parents and teachers in each chapter | A note for teachers | A note for teachers | None | None | None |

## What makes a volume easy to learn from

These hold at every level and the second reading checks them.

1. **A reason to read.** Each volume starts with "Why read it", and each chapter with a question that the reader wants answered. The answer comes in the chapter.
2. **See it before you name it.** First the thing on the table or the measured graph, then the particles, then the word, then the symbol.
3. **Small steps.** One new idea at a time. A section with two new ideas is two sections.
4. **The three views stay together.** When the text goes from grams to molecules to an equation, the figure shows the same step.
5. **No rule without a reason.** Oxidation numbers, the octet rule and Le Chatelier's principle are tools with limits. The text says what they are for and where they fail.
6. **Predict first.** The reader says what will happen before the experiment or the calculation shows it. The chapter comes back to the prediction.
7. **Wrong ideas are named.** Bonds do not store energy that breaking lets out. Atoms do not want full shells. Equilibrium is not the end of the reaction. Each chapter names the wrong ideas that learners bring and shows what settles them.
8. **Hard parts are marked.** The text says "this is hard", says why, and gives a way round for a first reading.
9. **Old ideas come back.** Each chapter recalls what it uses in one sentence, and each part ends with mixed problems.
10. **People are in it.** Who found it, what they got wrong first, who was left out of the story, and what changed in the world for good and for bad.
11. **Something to share.** Each chapter ends with "Talk about it": questions with no single answer, and one thing to show a friend.
12. **A path forward.** Each volume ends with "Where to go next", with one sentence on each volume that it opens.
