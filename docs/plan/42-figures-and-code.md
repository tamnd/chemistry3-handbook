# Figures and code

Most of chemistry happens where no eye can see it. The pictures of a chemistry book are therefore not decoration: they are the only place where the reader meets the thing itself. This file sets how many pictures there are, which kinds, how each is made and checked, and the same for the simulations. The bar that `chb check` counts for each level is in roadmap/levels.md.

## The size of the task

At one figure or more on each page up to the undergraduate level, the first eight volumes (3,468 pages) need more than 3,000 figures, in two languages. That is possible only if a common figure takes minutes and not hours. So the figure library comes before the first chapter (v0.3.0), and it draws from data: a writer names a substance, a reaction or a data set and gets a correct picture in the style of the series.

## The kinds of figure

| Kind | What it shows | Made with |
| --- | --- | --- |
| Three views | What you see, what the particles do, what the symbols say, in one frame | `three_views` of the library |
| Particle drawing | A beaker, a gas or a crystal at the scale of atoms, with the right counts | `particles`, with positions from a small simulation or a seeded random packing, never placed by hand |
| Structure | Lewis, skeletal, wedge and Newman drawings | From the record of the substance (SMILES), laid out by RDKit, with Indigo as the start of a reaction scheme, drawn in the style of the series |
| Molecule in 3D | Ball and stick, space-filling, surfaces with charge | From computed or measured coordinates; a still picture for print, a model that turns on the site |
| Orbital | Atomic and molecular orbitals, densities | From a calculation (the Go programs of Q1 or a named code), never drawn as a balloon from memory |
| Mechanism | Structures with curved arrows, step by step | `mechanism`, with the check of atoms and electrons |
| Energy profile | Reactants, transition states, intermediates, products | `profile`, from numbers with a source, or marked "drawn, not measured" |
| Graph of data | Points with uncertainties, a fit and its residuals | `plot_frame`, from `data/<code>/` |
| Spectrum | NMR, IR, mass, UV and visible, X-ray | `spectrum`, from open records, with the axis the way chemists draw it |
| Phase diagram, Pourbaix, Ellingham, speciation | Regions and lines calculated from data | `phase_map`, from the thermodynamic tables |
| Apparatus | Glassware and instruments in section, with labels | `glass`, a library of parts that fit together |
| Crystal | Unit cells, close packing, polyhedra | From the crystal record (COD) |
| Periodic table | Any property as colour or height | `ptable`, from `elements.yaml` |
| Map of ideas, time line | How the ideas or the events join | `ideas`, `timeline` |
| Photograph or micrograph | Real things: a crystal, a flame, a mineral, a cell | An open licence, a source, a date, a scale bar; never changed in a way that changes what it shows |
| Comic strip, picture story | School volumes: a sequence of pictures that a child can follow alone | `strip`, with the same figures of children and things through a volume |
| Drawing | A scene, an object, an analogy or a flow scheme that no other kind fits | The basic shapes of the library. The caption of an analogy says where it fails |

## Rules for figures

1. **Each figure is a program**, or a photograph with its record. The program is in `figs/<code>/`, and the reader can open its source from the site.
2. **Numbers come from data.** A figure reads its numbers from the registries, from `data/`, or from the output of a simulation. It never types a number that the text also gives.
3. **Atoms are conserved.** A figure of a reaction has the same atoms before and after. The library counts them.
4. **Colours are fixed.** Elements have the usual colours of molecular models (hydrogen white, carbon dark grey, nitrogen blue, oxygen red, and so on), made safe for colour-blind readers with a letter or a pattern. Positive and negative charge, heat in and heat out, reactants and products have one colour each in all volumes.
5. **Scale is stated.** Each particle drawing has a scale bar or the words "not to scale". Each volume from the middle level up has the picture of powers of ten from the hand to the atom, with "you are here".
6. **It reads without colour**, and its labels are at least 7 points in print.
7. **Alt text says what the figure shows**, not only what it is. For a structure, it comes from the record and never from the drawing, and it gives the name, the formula and what matters. A longer text walks along the chain and names each group and each stereocentre. A SMILES string is offered as text to copy, not as alt text, because a screen reader spells it letter by letter: "ethanol, with the OH group at the end of a chain of two carbon atoms".
8. **English and Vietnamese labels** come from a sidecar file, so that one program draws both.
9. **One idea in one figure.** If the caption needs "and also", make two.
10. **The three wrong pictures.** No picture may show electrons as planets as the true picture of an atom, water molecules that are larger when hot, or lone molecules with empty space in a liquid. The fault list of 48-quality.md has more.
11. **No picture made by an image generator stands for a real thing.** A generated picture is not used for apparatus, crystals, cells, people or data. Drawings are programs, and photographs are real.
12. **Look at it.** Each figure is seen by a person or an agent as a picture, at print size and on a phone, before it is merged. The machine checks cannot see a wrong molecule that has the right atoms.

## Pictures from others

Each borrowed picture has the fields `source`, `author`, `licence`, `changed` and `date_read`, taken from the page of the file and not from the site. Public domain, CC0, CC BY and CC BY-NC-SA pictures may be changed, with credit. A CC BY-SA photograph stands in the chapter unchanged, as a separate item with its own licence. When we label it or redraw it, the new picture is a file of its own under CC BY-SA. `chb check` fails when a field is missing or when a changed CC BY-SA picture has no licence of its own.

## Moving figures

From the high school level up each chapter has at least three figures that the reader can move, and the lower levels have at least one animation for each chapter. Five kinds:

| Kind | The reader | Example |
| --- | --- | --- |
| Turn | Turns a molecule, a crystal or an orbital | Why do the two hands of carvone not fit on each other? Beside each figure of this kind on stereochemistry stands a "build it" step with clay and toothpicks: in one study physical models helped learners and models on a screen did not (01-research-2026.md) |
| Slide | Moves a slider and sees the three views change together | Temperature up: the thermometer, the speeds of the crowd, the Boltzmann curve |
| Build | Puts atoms, electrons or glassware together | Build methane; place the electrons of nitrogen |
| Step | Goes through a mechanism or a derivation step by step | SN2, with the energy profile beside it |
| Measure | Takes data from a virtual instrument that has noise | Titrate, read the burette, find the end point |

The still picture for the PDF is one frame of the same program. A moving figure can be paused, works from the keyboard, and has its values in text. Structures in 3D load a small viewer only when the reader comes to them. The library of the viewer is kept in the site, not loaded from another host: 3Dmol.js for small molecules and orbitals, Mol* for proteins.

## Simulations

- **Go is the language.** Each simulation is a program in `sims/<code>/<name>/` with a `main.go`, a test and a short README, on the standard library and gonum. The same source runs on the command line and, as WebAssembly, in the page.
- **Each simulation has a test** against a known result: an exact solution, a conserved quantity, a limit, or a published number. The plan of each volume names the check.
- **The reader changes it.** The text names two or three things to change and what to look for.
- **The text does not wait for it.** The text, its figures and its numbers are complete without the simulation. A figure computes its own curve and compares it with an exact result or a published number. A picture with chance has a fixed seed and carries the word "simulated". The simulation comes later, and its numbers must agree with the text.
- **The method is named**, with its error: Euler, Runge-Kutta, implicit steps for stiff rates, velocity Verlet, Monte Carlo, Gillespie, self-consistent field. F5 is the home of the methods for chemists.

The shared packages keep the simulations small:

| Package | What it does | First used in |
| --- | --- | --- |
| `chem/kin` | Rate equations, stiff solver, stochastic simulation | P2, P4, P17 |
| `chem/eq` | Equilibrium and speciation with activities | P2, A1, E6 |
| `chem/thermo` | Heat capacities, enthalpies, Gibbs energies from tables | P3, P18 |
| `chem/md` | Lennard-Jones and simple molecular dynamics and Monte Carlo | S7, P6, Q5 |
| `chem/qm` | Hückel, small Hartree-Fock with Gaussian functions | P1, Q1 |
| `chem/graph` | Molecules as graphs, SMILES reader, isomer counting | O1, F9 |
| `chem/spec` | Line shapes, spin systems, rotational and vibrational levels | A2, P5 |
| `chem/poly` | Chain growth, chain statistics | M1, M4 |

A program for a dangerous reaction shows the concept only and uses made-up substances A and B. No simulation gives conditions, yields or quantities that the hazard policy forbids.

## Code in the text

Listings in the text come from `sims/` or `examples/<code>/` and are included by `chb`, never typed, so that the printed code is the tested code. A listing over 40 lines is shown in part with a link to the file.

Research volumes name the codes of the field (electronic structure, molecular dynamics, crystallography, cheminformatics) with their licences and versions. The handbook does not ship them. A lab that needs one gives the command and the version, and a small Go program does a model case that the reader can follow line by line.

## Checks

`chb check` fails on: a figure without its program or its photograph record; a program that fails; a figure of a reaction that loses atoms; a structure that differs from its record; a mechanism whose steps do not balance; a simulation without a passing test; a listing that differs from its source; a missing alt text; a chapter under the figure bar of its level when the volume is released (a warning before that).
