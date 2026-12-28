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

The ranges of pages are a guess until the drafts of a volume are built; after that the budget comes from the drafts (D17). The table has the volumes with such a budget; `python3 tools/regen.py` writes it from `PAGES_FROM_DRAFTS` in [tools/catalogue.py](tools/catalogue.py). The pages of the solutions are part of the pages of the volume. S1 and S2 are set in 14 pt type, and their numbers are counted in that size.

<!-- gen:budgets -->
| Volume | Pages | Of these, solutions | Where the number comes from |
| --- | --- | --- | --- |
| [S1](S-school.md#s1-what-things-are-made-of) What Things Are Made Of | 297 | 28 | Counted in the draft of the whole volume in 14 pt type: 11 chapters 232, front matter 16, back matter with the index 21, solutions 28 (docs/plan/volumes/S1.md, section 2.4). |
| [S2](S-school.md#s2-water-ice-and-steam) Water, Ice and Steam | 309 | 26 | Counted in the draft of the whole volume in 14 pt type: 11 chapters 252, front matter 16, back matter with the index 15, solutions 26 (docs/plan/volumes/S2.md, section 2.4). |
| [S13](S-school.md#s13-atoms-and-the-periodic-table) Atoms and the Periodic Table | 514 | 38 | Counted in the draft of the whole volume: 12 chapters 438, front matter 16, back matter with the index 22, solutions 38 (docs/plan/volumes/S13.md, section 2.4). |
| [S14](S-school.md#s14-bonding-and-structure) Bonding and Structure | 534 | 52 | Counted in the draft of the whole volume: 12 chapters 442, front matter 16, back matter with the index 24, solutions 52 (docs/plan/volumes/S14.md, section 2.4). |
| [S15](S-school.md#s15-moles-and-equations) Moles and Equations | 465 | 42 | Counted in the draft of the whole volume: 12 chapters 388, front matter 16, back matter with the index 19, solutions 42 (docs/plan/volumes/S15.md, section 2.4). |
| [F1](F-foundations.md#f1-mathematics-for-chemists) Mathematics for Chemists | 756 | 70 | Counted in the draft of the whole volume: 13 chapters 640, front matter 16, back matter with the index 30, solutions 70 (docs/plan/volumes/F1.md, section 2.3). |
| [F2](F-foundations.md#f2-laboratory-practice-and-safety) Laboratory Practice and Safety | 758 | 72 | Counted in the draft of the whole volume: 14 chapters 638, front matter 20, back matter with the index 28, solutions 72 (docs/plan/volumes/F2.md, section 2.3). |
| [F3](F-foundations.md#f3-measurement-and-statistics-for-chemists) Measurement and Statistics for Chemists | 698 | 50 | Counted in the draft of the whole volume: 13 chapters 612, front matter 18, back matter with the index 18, solutions 50 (docs/plan/volumes/F3.md, section 2.3). |
| [F5](F-foundations.md#f5-programming-and-data-for-chemists) Programming and Data for Chemists | 720 | 70 | Counted in the draft of the whole volume: 13 chapters 610, front matter 18, back matter with the index 22, solutions 70 (docs/plan/volumes/F5.md, section 2.3). |
| [F6](F-foundations.md#f6-history-of-chemistry-to-1945) History of Chemistry to 1945 | 765 | 66 | Counted in the draft of the whole volume: 14 chapters 650, front matter 20, back matter with the index 29, solutions 66 (docs/plan/volumes/F6.md, section 2.3). |
| [F7](F-foundations.md#f7-symmetry-and-group-theory-in-chemistry) Symmetry and Group Theory in Chemistry | 655 | 70 | Counted in the draft of the whole volume: 14 chapters 546, front matter 14, back matter with the index 25, solutions 70 (docs/plan/volumes/F7.md, section 2.3). |
| [P1](P-physical.md#p1-general-chemistry-the-structure-of-matter) General Chemistry: The Structure of Matter | 808 | 70 | Counted in the draft of the whole volume: 14 chapters 694, front matter 18, back matter with the index 26, solutions 70 (docs/plan/volumes/P1.md, section 2.3). |
| [P2](P-physical.md#p2-general-chemistry-reactions-and-energy) General Chemistry: Reactions and Energy | 853 | 66 | Counted in the draft of the whole volume: 13 chapters 742, front matter 16, back matter with the index 29, solutions 66 (docs/plan/volumes/P2.md, section 2.3). |
| [P3](P-physical.md#p3-chemical-thermodynamics) Chemical Thermodynamics | 772 | 60 | From drafts of all chapters: 14 chapters 680, solutions 60 from their words, index 2; front and back matter 30 from the plan (docs/plan/volumes/P3.md, section 2.3). |
| [P4](P-physical.md#p4-chemical-kinetics) Chemical Kinetics | 751 | 58 | Counted in the draft of the whole volume: 15 chapters 652, front matter 18, back matter with the index 23, solutions 58 (docs/plan/volumes/P4.md, section 2.3). |
| [P5](P-physical.md#p5-molecular-spectroscopy) Molecular Spectroscopy | 682 | 48 | Counted in the draft of the whole volume: 14 chapters 588, front matter 18, back matter 26, index 2, solutions 48 (docs/plan/volumes/P5.md, section 2.3). |
| [P6](P-physical.md#p6-statistical-thermodynamics) Statistical Thermodynamics | 671 | 44 | Counted in the draft of the whole volume: 14 chapters 590, front matter 16, back matter with the index 21, solutions 44 (docs/plan/volumes/P6.md, section 2.3). |
| [P7](P-physical.md#p7-electrochemistry) Electrochemistry | 653 | 42 | Counted in the draft of the whole volume: 14 chapters 568, front matter 18, back matter with the index 25, solutions 42 (docs/plan/volumes/P7.md, section 2.3). |
| [P8](P-physical.md#p8-surface-and-colloid-chemistry) Surface and Colloid Chemistry | 668 | 50 | Counted in the draft of the whole volume: 13 chapters 580, front matter 14, back matter 22, solutions 50, index 2 (docs/plan/volumes/P8.md, section 2.3). |
| [P9](P-physical.md#p9-photochemistry) Photochemistry | 645 | 62 | Counted in the draft of the whole volume: 14 chapters 538, front matter 16, back matter 28, solutions 62, index 1 (docs/plan/volumes/P9.md, section 2.3). |
| [P10](P-physical.md#p10-nuclear-and-radiochemistry) Nuclear and Radiochemistry | 683 | 58 | Counted in the draft of the whole volume: 14 chapters 582, front matter 14, back matter 28, solutions 58, index 1 (docs/plan/volumes/P10.md, section 2.3). |
| [Q1](Q-quantum-computational.md#q1-quantum-chemistry) Quantum Chemistry | 738 | 50 | Counted in the draft of the whole volume: 14 chapters 646, front matter 18, back matter with the index 24, solutions 50 (docs/plan/volumes/Q1.md, section 2.3). |
| [A1](A-analytical.md#a1-quantitative-analysis) Quantitative Analysis | 734 | 72 | Counted in the draft of the whole volume: 14 chapters 622, front matter 14, back matter with the index 26, solutions 72 (docs/plan/volumes/A1.md, section 2.3). |
| [A3](A-analytical.md#a3-instrumental-analysis) Instrumental Analysis | 676 | 64 | Counted in the draft of the whole volume: 14 chapters 570, front matter 16, back matter 24, index 2, solutions 64 (docs/plan/volumes/A3.md, section 2.4). |
| [I1](I-inorganic.md#i1-main-group-chemistry) Main Group Chemistry | 751 | 62 | Counted in the draft of the whole volume: 14 chapters 640, front matter 24, back matter with the index 25, solutions 62 (docs/plan/volumes/I1.md, section 2.3). |
| [I3](I-inorganic.md#i3-organometallic-chemistry) Organometallic Chemistry | 729 | 76 | Counted in the draft of the whole volume: 14 chapters 590, front matter 18, back matter 44, index 1, solutions 76 (docs/plan/volumes/I3.md, section 2.3). |
| [O1](O-organic.md#o1-organic-chemistry-i) Organic Chemistry I | 778 | 78 | Counted in the draft of the whole volume: 14 chapters 650, solutions 78, index 2; front and back matter 48, counted in their own draft (docs/plan/volumes/O1.md, section 2.3). |
| [O3](O-organic.md#o3-physical-organic-chemistry) Physical Organic Chemistry | 686 | 58 | Counted in the draft of the whole volume: 14 chapters 582, front matter 16, back matter 28, index 2, solutions 58 (docs/plan/volumes/O3.md, section 2.3). |
| [B1](B-biochemistry.md#b1-biochemistry) Biochemistry | 654 | 60 | Counted in the draft of the whole volume: 14 chapters 556, front matter 14, back matter with the index 24, solutions 60 (docs/plan/volumes/B1.md, section 2.3). |
| [B2](B-biochemistry.md#b2-metabolism-and-bioenergetics) Metabolism and Bioenergetics | 640 | 52 | Counted in the draft of the whole volume: 14 chapters 538, front matter 18, back matter 30, solutions 52, index 2 (docs/plan/volumes/B2.md, section 2.3). |
| [B3](B-biochemistry.md#b3-molecular-biology-for-chemists) Molecular Biology for Chemists | 646 | 60 | Counted in the draft of the whole volume: 14 chapters 538, front matter 16, back matter 30, index 2, solutions 60 (docs/plan/volumes/B3.md, section 2.3). |
| [M1](M-materials.md#m1-polymer-chemistry) Polymer Chemistry | 624 | 56 | Counted in the draft of the whole volume: 14 chapters 522, front matter 18, back matter with the index 28, solutions 56 (docs/plan/volumes/M1.md, section 2.3). |
| [M2](M-materials.md#m2-solid-state-chemistry) Solid State Chemistry | 692 | 54 | Counted in the draft of the whole volume: 14 chapters 590, front matter 16, back matter 30, index 2, solutions 54 (docs/plan/volumes/M2.md, section 2.3). |
| [M3](M-materials.md#m3-materials-chemistry) Materials Chemistry | 734 | 56 | Counted in the draft of the whole volume: 14 chapters 622, front matter 16, back matter 38, index 2, solutions 56 (docs/plan/volumes/M3.md, section 2.3). |
| [E1](E-environment-food.md#e1-chemistry-of-everyday-things) Chemistry of Everyday Things | 711 | 60 | Counted in the draft of the whole volume: 14 chapters 610, front matter 20, back matter with the index 21, solutions 60 (docs/plan/volumes/E1.md, section 2.3). |
| [E2](E-environment-food.md#e2-environmental-chemistry) Environmental Chemistry | 763 | 70 | Counted in the draft of the whole volume: 14 chapters 654, front matter 14, back matter with the index 25, solutions 70 (docs/plan/volumes/E2.md, section 2.3). |
| [E3](E-environment-food.md#e3-food-chemistry) Food Chemistry | 687 | 58 | Counted in the draft of the whole volume: 14 chapters 584, front matter 16, back matter 28, solutions 58, index 1 (docs/plan/volumes/E3.md, section 2.3). |
| [T1](T-technology.md#t1-chemical-engineering-principles) Chemical Engineering Principles | 634 | 56 | Counted in the draft of the whole volume: 12 chapters 540, front matter 16, back matter with the index 22, solutions 56 (docs/plan/volumes/T1.md, section 2.3). |
| [T2](T-technology.md#t2-transport-phenomena-and-unit-operations) Transport Phenomena and Unit Operations | 606 | 54 | Counted in the draft of the whole volume: 12 chapters 514, front matter 14, back matter 22, solutions 54, index 2 (docs/plan/volumes/T2.md, section 2.3). |
| [T3](T-technology.md#t3-green-chemistry) Green Chemistry | 556 | 46 | Counted in the draft of the whole volume: 12 chapters 470, front matter 16, back matter 22, solutions 46, index 2 (docs/plan/volumes/T3.md, section 2.3). |
| [T4](T-technology.md#t4-industrial-chemistry) Industrial Chemistry | 706 | 64 | Counted in the draft of the whole volume: 14 chapters 594, front matter 16, back matter 30, index 2, solutions 64 (docs/plan/volumes/T4.md, section 2.3). |
| [T6](T-technology.md#t6-chemical-reaction-engineering) Chemical Reaction Engineering | 626 | 52 | Counted in the draft of the whole volume: 13 chapters 532, front matter 16, back matter 24, solutions 52, index 2 (docs/plan/volumes/T6.md, section 2.3). |
<!-- /gen -->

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
