---
title: Pictures, data and where to go next
---

## The pictures

One picture of this volume is a photograph, and another person took it. It has a page in the folder `photos` of the repository, with its source.

| Picture | Who made it | Licence | Where |
| ------------------------------ | -------------------- | ---------------- | ------------------ |
| The visible lines of hydrogen, 2009, unchanged | Jan Homann | CC BY-SA 3.0 | @fig:hat-opening-four-colours |

Programs of the book drew all other pictures, and each program is in the folder `figs/Q1`. Where a caption says that a cloud is computed, the program computed it. Where a caption says "drawing" or "not to scale", the picture is there for the idea only. The programs have the MIT licence, and you may change them.

The text has the licence CC BY-NC-SA 4.0: share it and change it, name the source, do not sell it, and pass it on under the same terms.

## The data

Each set of numbers stands in `data/Q1` with a script that gets it or computes it, a note on the licence, and a note on its errors. The middle column says whether somebody measured the numbers or a program made them.

| Folder | What it holds | Source |
| ------------------------ | ---------------------------------------- | ---------------------------- |
| `atoms-hf` | the atoms from hydrogen to neon with one determinant, and their measured prices | our own; [@kramida2024] |
| `bonds-hf` | eight bonds with one determinant and with more, beside the measured ones | our own; [@cox1989; @huberherzberg2026] |
| `co-lines` | the lines of turning CO | [@jplco2026] |
| `cyanine-dyes` | the colours of dyes with chains of different length | [@lakehead2013; @kuhn1949] |
| `diatomic-constants` | the shaking and turning of molecules of two atoms | [@huberherzberg2026; @nistisotopes2015] |
| `h2-five-functions` | H₂ along the distance with five functions, and the known curve | our own; [@pachucki2010] |
| `h2plus-exact` | H₂⁺ along the distance, the exact curve and two guesses | our own, compared with [@linstrom2026] |
| `heats-of-hydrogenation` | the heat that double bonds give with hydrogen | [@linstrom2026] |
| `helium-like-ions` | the price of the first of two electrons, helium to calcium | [@kramida2024] |
| `hydrogen-lines` | the lines of hydrogen and of deuterium | [@kramida2024; @codata2022] |
| `hydrogen-momentum` | how fast the electron of hydrogen is | our own |
| `integral-cards` | the two cards of Chapter 13 and the rounds | our own |
| `ionization-energies` | the prices of electrons one after the other | [@kramida2024] |
| `one-electron-ions` | ions that kept one electron | [@kramida2024] |
| `soft-atoms` | how far ten atoms lean in a field | [@cccbdbpolarizability2026; @kramida2024] |
| `trial-energies` | two series of guesses that come down to a right value | our own |

Two sets came with Volume P1 and stand in `data/P1`: `davisson-germer-1927`, a beam of electrons that bends, and `pachucki-2010`, the known curve of H₂. "Our own" means that a program of this book computed the numbers. You can run it again, and the folder says what it needs. A computed number is only as good as its method, and the caption or the text names the method.

We owe much to the people who keep the tables of the atoms and of the molecules. Without the measured prices of the ions, half of this volume would be a story without a test.

## The words

Each chapter ends with its own notes, where a claim or a story has its source, and with the list of the works that it cites. The wrong ideas in the boxes come from studies with students where there is such a study. A box without one says so.

## Where to go next

Not all the volumes behind these doors are written yet. The plan of the series is at github.com/tamnd/chemistry3-handbook, and it says what is ready. @lab:mis-ten-questions lets you practise the choice.

- *How do I compute a molecule on Monday morning?* Volume Q2, Computational Chemistry, takes one determinant into daily work.
- *What if one determinant is not enough?* Volume Q3, Electronic Structure Theory, breaks bonds and counts what is missing.
- *Can the density do it without the function?* Volume Q4, Density Functional Theory, says how, and where it fails.
- *And a glass of water?* Volume Q5, Molecular Simulation, lets many molecules move.
- *How fast does it react?* Volume Q6, Theory of Reaction Rates and Nonadiabatic Dynamics, follows the nuclei over the hill.
- *What holds two molecules together without a bond?* Volume Q7, Intermolecular Forces, starts where @sec:nud-soft-hard ends.
- *What does the light say about it all?* Volume P5, Molecular Spectroscopy, reads the lines.
- *Why are some areas zero before we compute them?* Volume F7, Symmetry and Group Theory in Chemistry, has a table for this.

Or take a pencil. Choose a curve that nobody has shown you, and ask what it costs. The answer lies above the right one, and now you know why.
