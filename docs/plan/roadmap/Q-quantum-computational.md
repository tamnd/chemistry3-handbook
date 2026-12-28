# Shelf Q: Quantum, theoretical and computational chemistry

In 1929 Paul Dirac wrote that the laws behind the whole of chemistry were known, and that the only difficulty was that the equations were too hard to solve. This shelf is the story of that difficulty. Its sixteen volumes ask one question again and again: how much of the equation must you solve to get the chemistry right, and how do you know that you succeeded?

The shelf starts with two undergraduate volumes. Q1 gives you the wave function, the variational principle, Hückel theory and the Hartree-Fock method, and you end it with a program of your own that reproduces a published energy for H₂ and HeH⁺. Q2 puts existing programs in your hands and teaches the harder skill: to choose a method, to find the right minimum, and to say how wrong the answer can be. Six graduate volumes then go in two directions. One line follows the electrons: correlation in Q3, the density in Q4, excited states in Q8. The other line follows the nuclei: simulation of liquids in Q5, reactions as motion in Q6, and the weak forces that hold molecules together in Q7. The eight research volumes stand at places where these lines meet a wall, or a new tool. Q9 has the molecules that defeat one-determinant pictures. Q10 has potentials learned from a hundred million calculations. Q11 has quantum computers and the classical answers to their claims. Q12 has events too rare to wait for. Q13 has the heavy elements, where electrons need relativity. Q14 has the last kilojoule per mole. Q15 has enzymes, and Q16 has nuclei that behave as waves.

Two habits hold the shelf together. The first is the known answer. Every program that you write has a number to hit, from an exact solution, a national data table or an experiment. The second is the honest dispute. In December 2026 experts disagree about the best reference energy for two large flat molecules, about the need for explicit electrostatics in learned potentials, and about where a quantum computer will first pay its way. The volumes give the evidence of both sides and say what would settle the matter.

The borders are these. Periodic trends and the first molecular orbitals are in P1, and the first rate theory is in P4. Selection rules and the Franck-Condon principle have their home in P5, point groups in F7, the Woodward-Hoffmann rules in O7, Marcus theory in P12, and ligand field theory in I6. F9 and F10 teach cheminformatics and machine learning for chemistry in general; Q10 takes only the learned potential. The use of calculation to find catalysts is T25, protein design is B17 and drug discovery is B16.

Physics 3.0 gives the full theory of quantum mechanics (physics3:Q2, physics3:Q3), solids (physics3:C1), many-body methods (physics3:C3), tensor networks (physics3:C14) and quantum information (physics3:Q5). Math 3.0 gives linear algebra (math3:A2), numerical linear algebra (math3:C3), the calculus of variations (math3:N17), Monte Carlo methods (math3:C13) and stochastic calculus (math3:P6). This shelf does not repeat them. It recalls a result in one page, points to its home, and then asks what the result does for a molecule.

## Summary

| Code | Title | Level | Year or grades | Prerequisites | Pages | Milestone |
|---|---|---|---|---|---|---|
| Q1 | Quantum Chemistry | undergraduate | year 3 | P2, F1 | 738 | A Hartree-Fock calculation by hand gives −1.1167 hartree for H₂ and −2.8607 hartree for HeH⁺ |
| Q2 | Computational Chemistry | undergraduate | year 4 | P6, F5 | 440 | A computed study of one molecule that another person can repeat, with an error bar |
| Q3 | Electronic Structure Theory | graduate | | Q2, F7 | 520 | CCSD(T) for water from your own code, equal to a published test to 10⁻⁸ hartree |
| Q4 | Density Functional Theory | graduate | | Q3 | 460 | The helium atom in the local density approximation, −2.8348 hartree |
| Q5 | Molecular Simulation | graduate | | Q2 | 480 | Lennard-Jones pressure and energy equal to the NIST values inside the error bars |
| Q6 | Theory of Reaction Rates and Nonadiabatic Dynamics | graduate | | P4, Q3, Q5 | 440 | Transition state theory tested against exact quantum rates and Landau-Zener |
| Q7 | Intermolecular Forces | graduate | | Q2 | 380 | The London constant of two hydrogen atoms, 6.499 atomic units |
| Q8 | Excited States and Theoretical Spectroscopy | graduate | | P5, Q4 | 420 | A vertical excitation energy inside 0.1 eV of the QUEST reference |
| Q9 | Strong Electron Correlation in Molecules | research | | Q4 | 400 | Stretched N₂, and why the chromium dimer took decades |
| Q10 | Machine-Learned Potentials and Foundation Models | research | | Q4, Q5, F10 | 420 | A learned potential that conserves energy and passes a test outside its training data |
| Q11 | Quantum Computing for Chemistry | research | | Q3 | 400 | H₂ on a simulated quantum computer, and an honest resource estimate for FeMoco |
| Q12 | Free Energy, Rare Events and Enhanced Sampling | research | | Q6 | 380 | One free energy by four methods that agree inside the error bars |
| Q13 | Relativistic Quantum Chemistry | research | | Q4 | 380 | The lead-acid cell with relativity switched on and off |
| Q14 | Accurate Thermochemistry and New Functionals | research | | Q4 | 380 | D₀ of N₂, 941.15 kJ/mol, term by term |
| Q15 | Multiscale Modelling and Enzyme Simulation | research | | Q4, Q5, B1 | 400 | The barrier of chorismate mutase in water and in the enzyme |
| Q16 | Nuclear Quantum Effects | research | | Q6 | 360 | A ring polymer that gives the exact quantum energy of an oscillator |

## Undergraduate

### Q1 Quantum Chemistry

```yaml
code: Q1
title: Quantum Chemistry
slug: quantum-chemistry
shelf: Q
level: undergraduate
year: 3
prereqs: [P2, F1]
math3: [math3:A2, math3:N4]
phys3: [physics3:Q1]
cas: [65]
pages: 738
status: planned
```

**Why read it.** Atoms share electrons in bonds, but why does sharing lower the energy at all? You find the answer with your own hands, from a wave in a box to a calculation by hand that solves the smallest molecules. You will understand what an orbital is and what it is not.

**Milestone.** You do a restricted Hartree-Fock calculation with a pencil, for HeH⁺ and for H₂. You compute one integral of each kind yourself and get the others on a printed card. In the STO-3G basis the rounds end at −1.1167 hartree for H₂ at 1.4 bohr and at −2.8607 hartree for HeH⁺ at 1.4632 bohr. The last section shows the same path as a short program. You then say where the missing energy hides (exact H₂: −1.1745 hartree).

**Chapters.** Part I One particle. 1 Why Atoms Do Not Collapse: what stops the electron from falling into the nucleus? The size of the hydrogen atom comes from a balance of kinetic and potential energy; 2 Waves in Boxes: why does a longer dye molecule absorb redder light? The levels of a box answer it, and a measured dye series shows where the box fails; 3 States and Operators: what can you predict when you know the wave function? The rules arrive as tools; 4 Molecules That Vibrate and Turn: why can a bond never be at rest? The oscillator and the rotor give the zero-point energy and the first spectra; 5 The Hydrogen Atom: which numbers label an orbital, and what does its shape mean? One exact solution becomes the alphabet for all atoms. Part II From one electron to many. 6 Spin and Pauli: why is lithium not a small, tight helium? Antisymmetry keeps electrons with equal spin apart and builds the periodic table; 7 The Variational Principle: how can a wrong function give a useful energy? Every trial energy lies above the true one, so you can go downhill; 8 Helium: how much does one electron shield the other? An effective charge of 27/16 comes close; 9 Small Disturbances: what does an electric field do to an atom? Perturbation theory gives the polarizability. Part III The bond. 10 The Hydrogen Molecule Ion: is a bond made by charge between the nuclei, or by an electron with more room? You weigh both parts; 11 Two Pictures of H₂: why do molecular orbitals fail when you pull the atoms apart? The valence bond picture repairs it; 12 Hückel Theory: why is benzene stable and cyclobutadiene not? A small matrix with two parameters gives energies, bond orders and the 4n + 2 count; 13 The Hartree-Fock Method: how do you solve for orbitals that depend on themselves? You guess, solve and repeat; 14 What Is Missing: how large is the correlation energy, and does it matter? One percent of the total, and as large as a bond.

**Figures.** (1) three views of a dye solution: the colour in the glass, the chain with its electrons, the box levels; (2) interactive hydrogen orbitals in 3D with a cut plane and the radial distribution beside them; (3) a graph of trial energies of helium against the effective charge; (4) maps of electron density of H₂⁺ minus two half atoms, to show where charge moves; (5) potential energy curves of H₂: Hartree-Fock, valence bond and exact; (6) the self-consistent cycle as a loop that you can step through; (7) convergence of the energy for H₂ and HeH⁺; (8) a time line from Planck in 1900 to Roothaan in 1951.

**Experiments.** At home you measure the voltage of a red, a green and a blue indicator LED, each with a resistor on two 1.5 V cells, and compare it with the energy of the light. You hang a bag of rice on rubber bands and find how the time of a swing goes with the mass. The spectroscope from a card box is in P1 already, with its rule that nobody looks at the Sun or into a laser. On paper you draw a trial function, count a molecular orbital on squared paper and draw the levels of a ring with a compass. With real data you compute the lines of hydrogen and of deuterium and compare them with the NIST Atomic Spectra Database, and you use published absorption maxima of cyanine dyes to test the box model, and heats of hydrogenation of benzene and cyclohexene (206.0 and 118.8 kJ/mol) to measure the delocalization that Hückel theory predicts.

**Simulations.** `box-levels`: energies and functions in a box of any shape; check: levels in the ratio 1 : 4 : 9 for the flat box. `variational-helium`: the lowest energy with one effective charge; check: charge 27/16 and −2.8477 hartree. `h2plus`: H₂⁺ from two 1s orbitals; check: minimum −0.5648 hartree near 2.49 bohr. `huckel`: energies, charges and bond orders for any planar π system; check: benzene α ± 2β and α ± β, butadiene ±1.618β and ±0.618β. `hf-two-electron`: Hartree-Fock for H₂ and HeH⁺ with all integrals; check: −1.1167 and −2.8607 hartree.

**Misconceptions.** "Electrons are small balls that run on orbits, and the orbital is the track." Chemistry education studies find this picture even after a quantum course; a measured momentum distribution and the node of a 2s orbital settle it. "An orbital is a container that exists when it is empty." The orbital is a function for an electron, and an empty one is only a possible state. "Two electrons pair because opposite spins attract." Their charges repel; the pair shares one low orbital.

**Sources.** P. Atkins and R. Friedman, *Molecular Quantum Mechanics* (Oxford University Press, 5th edition 2010); D. A. McQuarrie, *Quantum Chemistry* (University Science Books, 2nd edition 2008); A. Szabo and N. S. Ostlund, *Modern Quantum Chemistry* (Dover reprint, 1996).

**Lean.** The best target is the matrix form of the variational principle: the Rayleigh quotient of a Hermitian matrix is never below its smallest eigenvalue. The spectrum of a ring in Hückel theory is that of a circulant matrix, so 2 cos(2πk/n) is a clean theorem, and the pairing of levels in alternant molecules is a statement about bipartite graphs. There is little support for the hydrogen atom itself.

**Links.** Uses math3:A2, math3:N4 and physics3:Q1, with P2 for energy and F1 for the mathematics. Opens P5 and P6 (spectra), F10, F11 and F12 (data and code), I5 and I8 (metals), O7 (pericyclic reactions), and Q2 and Q3 on this shelf.

### Q2 Computational Chemistry

```yaml
code: Q2
title: Computational Chemistry
slug: computational-chemistry
shelf: Q
level: undergraduate
year: 4
prereqs: [P6, F5]
math3: []
phys3: []
cas: [65]
pages: 440
status: planned
```

**Why read it.** Anyone can press "run". This volume teaches you what happens next: how to know that the structure is a minimum, that the method suits the question, and that the number means something. You learn to do chemistry on a computer as a careful person does it in a laboratory, with controls, blanks and a notebook.

**Milestone.** You choose one flexible molecule, for example the amino acid alanine in gas and in water, and produce a small study that a stranger can repeat from your files. It has a conformer search, optimized structures with no imaginary frequency, Gibbs energies at 298.15 K, a comparison of three methods with one better method, and an error bar in kJ/mol that you can defend.

**Chapters.** 1 A Question Before a Calculation: what do you want to know, and which number answers it? You write a plan before you open a program; 2 The Map of Methods: which way of cutting corners fits your problem? A grid of method against basis set shows cost and error together; 3 How Many Functions?: how many does an atom need? You watch energies and dipoles settle as the set grows; 4 Finding the Minimum: how does a program walk downhill in thirty dimensions? Gradients, a guess of the curvature and good coordinates make the path short; 5 Mountains and Passes: how do you find a place that is highest along one direction and lowest along all others? Transition states, one imaginary frequency and the path down both sides; 6 From One Molecule to a Mole: how does a vibration table become an equilibrium constant? Partition functions turn it into Gibbs energies, and low frequencies cause trouble; 7 Too Many Shapes: which conformer does nature use? Searches, Boltzmann weights and the risk of a missed one; 8 Water Around It: how do you add a solvent without a million molecules? A continuum does much, a few explicit molecules do the rest; 9 Balls and Springs: when can you forget the electrons? Force fields, their terms, what they can never do, and a first Lennard-Jones simulation of 108 balls that prepares Q5; 10 Spectra From a File: can you recognize a substance by its computed infrared and NMR spectra? Scale factors and references decide; 11 Charges, Orbitals and Stories: which pictures are observable and which are choices? Five kinds of atomic charge disagree on one molecule; 12 How Wrong Is It?: how do you give an error bar to a calculation? Benchmarks, outliers and the difference between precision and truth; 13 Work That Others Can Repeat: what must you save? Versions, inputs, seeds and data. The working plan is [../volumes/Q2.md](../volumes/Q2.md); it says why the fourteen chapters of an earlier form are thirteen now.

**Figures.** (1) three views of ethanol: the liquid, the moving molecules, the input file; (2) the grid of method against basis set as a map with cost as colour; (3) an interactive potential energy surface with minima, passes and the path of an optimizer; (4) a graph of the energy of butane against its central angle; (5) an energy profile for a substitution reaction in gas and in water; (6) computed and measured infrared spectra of one molecule in the same frame; (7) a violin graph of errors of several methods on one data set, with the worst molecule named; (8) a flow chart of a calculation and its common mistakes.

**Experiments.** You make conformers of butane and cyclohexane from toothpicks and soft sweets, feel the strain of the boat form, and photograph each shape beside its computed energy. Small Go programs in `examples/Q2` do the parts that fit on a page, each with a test. All larger work uses free programs (Psi4, PySCF, xtb) on a laptop. Real data come from the NIST Computational Chemistry Comparison and Benchmark Database (geometries, frequencies and energies of small molecules) and from the GMTKN55 collection. You repeat one page of the study "Reproducibility in density functional theory calculations of solids" (Lejaeghere and others, *Science* 2016).

**Simulations.** `scf-water`: Hartree-Fock for water in the STO-3G basis from a table of integrals; check: −74.94208 hartree for the test geometry of the Crawford programming projects. `geomopt`: a quasi-Newton optimizer on model surfaces; check: it finds the three minima of the Müller-Brown surface, the deepest at −146.70. `partition`: heat capacity and entropy from frequencies and moments of inertia; check: entropy of N₂ at 298.15 K, 191.6 J/(mol K). `conformers`: Boltzmann weights for butane from its two energies; check: the anti share falls towards one third at high temperature. `lj-first`: 108 atoms with a constant total energy; check: the error in the total energy falls by a factor of four when the time step is halved.

**Misconceptions.** "A higher level of theory always gives a better answer." Errors can cancel at a low level and appear at a higher one; a benchmark for your kind of molecule decides. "The program found the structure of the molecule." It found one minimum near your guess. "Computed charges are measured properties." Different definitions give different values, and only the density and its moments are observable. "Seven decimals in the output are seven decimals of truth." For a reaction energy, two digits are often a good day.

**Sources.** C. J. Cramer, *Essentials of Computational Chemistry* (Wiley, 2nd edition 2004); F. Jensen, *Introduction to Computational Chemistry* (Wiley, 3rd edition 2017); D. G. A. Smith and others, "PSI4 1.4: Open-source software for high-throughput quantum chemistry", *Journal of Chemical Physics* 152, 184108 (2020); NIST Computational Chemistry Comparison and Benchmark Database (Standard Reference Database 101).

**Lean.** Lean can check the second-order test: a smooth function with zero gradient and a positive definite Hessian has a strict local minimum there. It can check the limit of Boltzmann weights as the temperature goes to zero. No theorem says that a basis set is large enough for your molecule.

**Links.** Uses P6 (partition functions) and F5 (programs), and Q1 for the meaning of the numbers. math3:C4 has the optimizers and math3:C27 the study of uncertainty. Opens Q3 (better wave functions), Q5 (simulation) and Q7 (weak forces); F9 and F10 use its data, A2 its spectra, O3 its transition states.

## Graduate

### Q3 Electronic Structure Theory

```yaml
code: Q3
title: Electronic Structure Theory
slug: electronic-structure-theory
shelf: Q
level: graduate
prereqs: [Q2, F7]
math3: [math3:C3]
phys3: [physics3:Q3]
cas: [65]
pages: 520
status: planned
state: 2026-12
```

**Why read it.** Hartree-Fock gives 99 percent of the energy of a molecule yet gets the bond wrong, because the last percent is where chemistry happens. You learn how to win that percent back step by step, and what each step costs. You will know why one method is called the gold standard, and who disputes the name.

**Milestone.** Your own code runs the whole ladder for water in the STO-3G basis at the geometry of the Crawford programming projects: −74.94208 hartree from Hartree-Fock, then −0.04915 from MP2, or −0.07068 from CCSD with −0.00010 from the triples.

**Chapters.** 1 The Missing Percent: how do two electrons avoid each other, and what does a mean field forget? The Coulomb hole is the picture; 2 The Language of Many Electrons: how do you write a function of forty electrons without going mad? Second quantization, Wick's theorem and diagrams replace pages of algebra; 3 Integrals and Symmetry: how do you store and use billions of numbers? Point groups from F7, density fitting and Cholesky vectors shrink them; 4 Full Configuration Interaction: what is the exact answer in a basis, and why does its size explode? A table of determinant counts tells; 5 Two Molecules Far Apart: why must the energy of two be twice the energy of one? Truncated CI fails this test and the exponential passes it; 6 Perturbation Theory: how far do you get with small corrections? MP2 is fast, and higher orders can swing or diverge; 7 Coupled Cluster: why does an exponential of excitations work so well? You turn the equations into code; 8 The Triples: what does "(T)" add, and why at that price? Seventh-power cost for the famous kilocalorie per mole; 9 The Basis Set Limit: why does the energy settle so slowly? The cusp where two electrons meet explains it; 10 Big Molecules: must the cost grow as the seventh power? Local orbitals show that correlation is a near neighbour affair; 11 Forces and Properties: how do you get slopes without the slope of everything? One Lagrangian gives them all; 12 Other Roads: can random walks or neural networks replace the ladder? They give independent answers; 13 The Gold Standard on Trial: what do you do when two best methods disagree? You study the coronene dimer as a court case.

**Figures.** (1) the Coulomb hole of helium as a 3D surface; (2) the ladder of methods against the ladder of basis sets; (3) energy curves of N₂ from Hartree-Fock, CCSD(T) and full CI, with the false hump of the triples; (4) a graph of correlation energy against 1/X³ with its straight line; (5) interactive coupled cluster diagrams that you can join and count; (6) a graph of run time against size on logarithmic axes for five methods; (7) a tree of excitations: which products the exponential makes for free; (8) the coronene dimer energy with the error bars of both methods.

**Experiments.** The landmark data are Pekeris's helium energy (−2.903724 hartree) and the spectroscopic constants of diatomic molecules in the NIST Chemistry WebBook. You download W4-17 (Karton, Sylvetsky and Martin, *Journal of Computational Chemistry* 2017), 200 atomization energies of high confidence. You then read the raw numbers for the coronene dimer and the buckycatcher with C₆₀ from *Journal of Chemical Physics* 154, 154104 (2021), where the gaps between the two best methods were at least 2.0 and 10.3 kcal/mol.

**Simulations.** `fci-small`: full CI for two electrons in two orbitals; check: −1.1373 hartree for H₂ in STO-3G at 1.4 bohr. `mp2-water` and `ccsd-t`: correlation energies from the integrals of `scf-water`; check: −0.049149636 for MP2, −0.070680088 for CCSD, −0.000099877 for the triples. `size-test`: n helium atoms far apart; check: CCSD gives n times one atom, CISD does not. `cbs-line`: a fit of the X⁻³ law; check: the exact helium energy from sets of order 4, 5 and 6.

**Misconceptions.** "Correlation means that electrons repel." Hartree-Fock already has the average repulsion; correlation is the part that depends on where the other electron is at that moment. "CCSD(T) is right to one kilocalorie per mole for everything." That holds for well-behaved molecules near equilibrium with a large basis, not for stretched bonds. "The variational principle holds for all methods." Coupled cluster and perturbation energies can fall below the exact one.

**Recent research.** Coupled cluster and diffusion Monte Carlo disagree on large dimers. Schäfer, Irmler, Gallo and Grüneis (*Nature Communications* 2025) trace part of this gap to the (T) term, which overbinds large polarisable systems, and their variant CCSD(cT) removes nearly 2 kcal/mol for the coronene dimer. Fishman, Lesiuk, Martin and Boese (*Journal of Chemical Theory and Computation* 2025) find that CCSD(T) overbinds only slightly. Lambie, López-Ríos, Kats and Alavi (arXiv 2508.17937, 2025) blame the fixed nodes of diffusion Monte Carlo for hydrogen-bonded dimers. The case is open. Neural wave functions are a new road: FermiNet (Pfau and others, *Physical Review Research* 2020), PauliNet (Hermann, Schätzle and Noé, *Nature Chemistry* 2020) and Orbformer (Foster and others, *Nature Communications* 2026), pretrained on 22,000 structures and, by its authors' report, within 1 kcal/mol for bond breaking. Open problems: an affordable error bar for one single molecule, and a triples correction for large and metallic systems.

**Sources.** T. Helgaker, P. Jørgensen and J. Olsen, *Molecular Electronic-Structure Theory* (Wiley, 2000); R. J. Bartlett and M. Musiał, "Coupled-cluster theory in quantum chemistry", *Reviews of Modern Physics* 79, 291 (2007); C. Riplinger and F. Neese, "An efficient and near linear scaling pair natural orbital based local coupled cluster method", *Journal of Chemical Physics* 138, 034106 (2013).

**Lean.** Much of this volume is finite algebra, so Lean has good targets. The anticommutation rules define a Clifford algebra, which Mathlib has. The exponential of a nilpotent cluster operator is a finite sum, and the energy of two systems without interaction is additive for an exponential of a sum of commuting operators. The cusp condition has little support in 2026.

**Links.** Uses Q2 and F7, math3:C3 (eigenvalue solvers) and physics3:Q3. Opens Q4, Q6, Q8, Q9, Q11 and P22.

### Q4 Density Functional Theory

```yaml
code: Q4
title: Density Functional Theory
slug: density-functional-theory
shelf: Q
level: graduate
prereqs: [Q3]
math3: [math3:N17]
phys3: [physics3:C1]
cas: [65, 76]
pages: 460
status: planned
state: 2026-12
```

**Why read it.** A water molecule has ten electrons and a wave function in thirty dimensions, but its density lives in three. A theorem of 1964 says that the density is enough. You learn why that is true, why nobody can write down the formula that it promises, and how people compute with a guess in its place.

**Milestone.** You write a program for atoms that solves the Kohn-Sham equations on a radial grid. For helium in the local density approximation it gives −2.8348 hartree, the value in the NIST reference tables, against the exact −2.9037. You then run it from hydrogen to krypton against the same tables.

**Chapters.** Part I The idea. 1 Is the Density Enough?: how can three coordinates replace thirty? The cusp at each nucleus gives an argument in five lines; 2 The First Attempt: why does the Thomas-Fermi atom refuse to bond? The kinetic energy takes the blame; 3 The Kohn-Sham Trick: what if electrons without interaction had the same density? One exact rewriting leaves a single small unknown; 4 The Hole Around an Electron: what does the unknown describe? Sum rules for the hole explain why rough guesses work. Part II The ladder. 5 The Uniform Gas: how do you learn from the simplest metal? Monte Carlo data of 1980 become the local density approximation, and you build your atom; 6 Gradients: what does the slope of the density add? Two schools give two answers; 7 Kinetic Energy Density: how can a functional tell a bond from a metal? One more ingredient does it; 8 Hybrids: why does a quarter of exact exchange help? You follow the path between two worlds; 9 Double Hybrids and the Top Rungs: when does the density theory borrow from Q3? The price rises with the rung. Part III Where it breaks. 10 An Electron That Repels Itself: why does stretched H₂⁺ go wrong with only one electron? Self-interaction and fractional charge explain gaps, barriers and charge transfer; 11 Weak Forces: how do you add dispersion to a local theory? Pair corrections, many bodies and a non-local kernel; 12 Solids and Surfaces: what changes when the molecule never ends? Plane waves, k-points and pseudopotentials; 13 Learned Functionals: can a network find the missing formula from data? Claims, and tests by others; 14 Choosing: which functional for which question? A protocol with expected errors.

**Figures.** (1) three views of a density: a crystal in the hand, the electron cloud, the symbol n(r); (2) the density of a molecule with its cusps as a 3D surface; (3) an interactive exchange hole that follows the electron through an atom; (4) the ladder of functionals with one ingredient on each rung; (5) a graph of energy against electron number: straight lines for the exact theory, curves for approximations; (6) the energy curve of H₂⁺ from three functionals and the exact one; (7) a graph of errors of 29 functionals on a public benchmark; (8) a time line from Thomas in 1927 to the learned functionals of 2026.

**Experiments.** The landmark input is a computation: Ceperley and Alder, "Ground State of the Electron Gas by a Stochastic Method" (*Physical Review Letters* 45, 566, 1980), and you refit its numbers. You compare your atoms with the NIST Atomic Reference Data for Electronic Structure Calculations, hydrogen to uranium. You download GSCDB137 (Liang and Head-Gordon, *Journal of Chemical Theory and Computation* 2025: 137 sets and 8,377 reference values) and test the ranking of functionals for one kind of chemistry only.

**Simulations.** `atom-lda`: a self-consistent radial solver; check: helium −2.834836 hartree, neon against the NIST tables. `thomas-fermi`: the universal screening function; check: the total energy −0.7687 Z^(7/3) hartree. `h2plus-stretch`: local density energy of H₂⁺ from 1 to 20 bohr; check: the exact curve goes to −0.5 hartree and the local one falls below it. `piecewise`: energy of an atom with fractional electrons; check: the curve bends below the straight line for a semilocal functional.

**Misconceptions.** "Density functional theory is an approximation." The theory is exact; the functional that you type is the approximation. "Kohn-Sham orbitals are not real, so they mean nothing." The highest occupied level of the exact theory is minus the ionization energy, and the others are often useful guides. "The newest functional is the best." Tests on your kind of system decide.

**Recent research.** SCAN and its smoother heir r²SCAN (2020) follow exact limits. GSCDB137 (2025) finds ωB97M-V best among hybrid meta-GGAs, double hybrids about 25 percent lower in error than the best hybrids, and a warning: good energies do not predict good frequencies or field properties. Medvedev and others (*Science* 2017) argued that densities got worse while energies got better; Kepp's comment in the same journal disputed the test. Learned functionals are the new school. DM21 (Kirkpatrick and others, *Science* 2021) learned from fractional electrons, and a comment by Gerasimov and others (*Science* 2022) asked if its test molecules were too close to the training set; the authors replied. Skala (Luise and others, arXiv 2506.14665, version 6 of April 2026) reports 2.8 kcal/mol on GMTKN55 at semilocal cost. Tests by others are mixed (Q14). Open problems: strong correlation at low cost, and one functional for molecules, metals and their interface.

**Sources.** R. G. Parr and W. Yang, *Density-Functional Theory of Atoms and Molecules* (Oxford University Press, 1989); W. Koch and M. C. Holthausen, *A Chemist's Guide to Density Functional Theory* (Wiley-VCH, 2nd edition 2001); P. Hohenberg and W. Kohn, "Inhomogeneous Electron Gas", *Physical Review* 136, B864 (1964).

**Lean.** The Hohenberg-Kohn argument is short enough for Lean in a finite model: two Hamiltonians that differ by more than a constant cannot share a ground state density when the states are not degenerate. The constrained search of Levy is an equality of two minima. Lieb's universal functional needs convex analysis that Mathlib has only in part. No theorem ranks real functionals.

**Links.** Uses Q3 for the language of correlation, math3:N17 (functional derivatives), math3:C17 (convexity) and physics3:C1 (solids). Opens Q9, Q10, Q13, Q14, Q15, M20, T25 and X6.

### Q5 Molecular Simulation

```yaml
code: Q5
title: Molecular Simulation
slug: molecular-simulation
shelf: Q
level: graduate
prereqs: [Q2]
math3: [math3:C13]
phys3: []
cas: [65, 69]
pages: 480
status: planned
state: 2026-12
```

**Why read it.** Put 500 round atoms in a box, give them a push, and let Newton do the rest: you get a liquid with a pressure, a boiling point and waves of sound. You learn to build such worlds and ask them honest questions.

**Milestone.** Your Lennard-Jones program first gives the energy of the four sample configurations of NIST, for example −4351.5 in reduced units for the first with a cutoff of 3.0. Then it runs a liquid of 500 atoms at density 0.776 and temperature 0.851 and finds a pressure of 0.030 and an energy of −5.517, inside the error bars of the NIST tables. Molecular dynamics and Monte Carlo must agree.

**Chapters.** 1 Atoms in a Box: how can 500 atoms stand for a glass of liquid? Periodic images remove the walls and leave their own traces; 2 Rules for the Forces: where does a force field get its numbers, and what does it leave out? You follow one water model from its fit to its failures; 3 Steps in Time: which way of stepping keeps the energy for a billion steps? Verlet wins because it respects the geometry of motion; 4 Random Walks With a Purpose: how can dice find the Boltzmann distribution? Detailed balance is the whole secret of Monte Carlo; 5 Keeping Warm: how do you hold the temperature without spoiling the motion? Thermostats and barostats pass or fail a test on the spread of the energy; 6 Charges That Reach Forever: how do you sum a force that never ends? Ewald splits it into two sums that do; 7 Reading Structure: how do you turn a film into a scattering pattern? The radial distribution function meets X-ray and neutron data; 8 Reading Motion: how does a jitter tell you a viscosity? Correlations in time give diffusion, viscosity and spectra; 9 Phases: how do you know when a model freezes or boils? Coexistence without an interface, and the slow birth of a crystal; 10 Errors: how many independent pictures did you take? Block averages, finite size and the limits of a nanosecond; 11 From Atoms to Beads: what can you forget? Coarse models of polymers and membranes, and what you pay in transferability; 12 Reactive and Learned Forces: what if bonds break? First-principles dynamics and the door to Q10.

**Figures.** (1) three views of liquid argon: the cold flask, the atoms, the function g(r); (2) an interactive box in which you change density and temperature and see it melt; (3) a graph of the energy over a million steps for three integrators; (4) a histogram of the kinetic energy with a good and a bad thermostat; (5) measured and simulated g(r) of water in one frame; (6) a graph of diffusion against one over box length with its line to infinite size; (7) the phase diagram of the Lennard-Jones model as a map; (8) an error bar that grows and then settles as the blocks get longer.

**Experiments.** You repeat the paper that opened the field, Rahman's "Correlations in the Motion of Atoms in Liquid Argon" (*Physical Review* 136, A405, 1964): 864 atoms at 94.4 K. The NIST Standard Reference Simulation Website gives the energies, pressures and coexistence curves that you test against. For water you compare the density, the diffusion constant (2.3 × 10⁻⁹ m²/s at 298 K) and the oxygen-oxygen distances from X-ray scattering with two common water models.

**Simulations.** `lj-energy`: pair energy, virial and long-range correction of a given configuration; check: the four NIST configurations, among them −690.00, −1146.7 and −16.790. `lj-md` and `lj-mc`: a liquid by two roads; check: pressure 0.573 and energy −5.803 at density 0.820 and temperature 0.852. `ewald`: the energy of an ionic crystal; check: the Madelung constant of NaCl, 1.747565. `thermostats`: the kinetic energy distribution of three thermostats; check: the exact variance of the canonical ensemble, which the weak coupling method misses.

**Misconceptions.** "A smaller time step always gives a better simulation." Below the stable limit you mostly lose sampling. "The trajectory shows what the atoms will do." Two runs that differ in the last digit part within picoseconds; averages survive, paths do not. "If the energy looks flat, the system is at equilibrium." A slow change can hide for the whole run.

**Recent research.** AI2BMD (Wang and others, *Nature* 2024) runs proteins near the accuracy of density functional theory by fragments, and SO3LR (Kabylda, Frank and others, *Journal of the American Chemical Society* 2025) joins a neural network to physical long-range terms. Tests show where to be careful. Bigi, Langer and Ceriotti (ICML 2025) show that networks which predict forces without an energy can heat or cool a system for no reason. Kaiser, Voth and others (arXiv 2612.31292, December 2026) compare foundation models for water and find that several give a liquid that is too dense and has too little tetrahedral order. Olsson, Noé, Rotskoff and Lindorff-Larsen (arXiv 2610.12518, 2026) warn that common tests of generative models of dynamics can reward wrong ones. Open problems: one water model for all its anomalies, and slow relaxation at affordable cost.

**Sources.** D. Frenkel and B. Smit, *Understanding Molecular Simulation* (Academic Press, 3rd edition 2023); M. P. Allen and D. J. Tildesley, *Computer Simulation of Liquids* (Oxford University Press, 2nd edition 2017); A. P. Thompson and others, "LAMMPS", *Computer Physics Communications* 271, 108171 (2022); NIST Standard Reference Simulation Website (Standard Reference Database 173).

**Lean.** Detailed balance implies that the target distribution is stationary: this is a finite sum that Lean checks at once. The Verlet map preserves volume in phase space and runs backwards exactly, both good targets. The project LeanLJ (*Molecular Physics* 2025) already treats Lennard-Jones energies with proofs. The statement that long time averages equal ensemble averages for a real liquid is unproven mathematics.

**Links.** Uses Q2 for its first contact and math3:C13 for sampling; math3:P14 tells how long a chain needs and physics3:T2 gives the ensembles. Opens Q10 (learned forces), Q12 (rare events), Q15 (enzymes), Q16 (quantum nuclei), P23 (water) and P25 (the electrochemical interface).

### Q6 Theory of Reaction Rates and Nonadiabatic Dynamics

```yaml
code: Q6
title: Theory of Reaction Rates and Nonadiabatic Dynamics
slug: theory-of-reaction-rates-and-nonadiabatic-dynamics
shelf: Q
level: graduate
prereqs: [P4, Q3, Q5]
math3: [math3:P6]
phys3: []
cas: [67]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** A rate constant is one number, but behind it are millions of molecules that climb, hesitate, turn back or go through the wall. This volume shows you how to calculate that number from the forces, and when the simple theory of P4 fails. You also meet jumps between surfaces, the way your eye catches light.

**Milestone.** You compute the thermal rate of H + H₂ on one published surface in three ways: transition state theory, trajectories with recrossing, and ring polymer dynamics. You explain each difference. You then run surface hopping through one avoided crossing and recover the Landau-Zener probability in the limit where that formula holds.

**Chapters.** Part I One surface. 1 A Map for Nuclei: why may nuclei move on an energy surface at all? The Born-Oppenheimer step, and its price; 2 Counting What Crosses: how does a rate become a flux through a surface? Transition state theory appears as a count without return; 3 Choosing the Gate: where do you put the dividing surface? The variational idea moves it until the count is lowest; 4 Molecules That Turn Back: what does a solvent do to a crossing? Kramers and Grote and Hynes give the friction its due; 5 Unimolecular Clocks: how long does a hot molecule wait? RRKM theory counts states, and pressure keeps the energy moving; 6 Through the Wall: when do atoms tunnel? Wigner's correction, Eckart's barrier and the instanton path; 7 Roads Off the Map: what if products come from no transition state? Roaming atoms and paths that fork after the pass. Part II Two surfaces. 8 Where Surfaces Meet: how can a molecule change its electronic state in femtoseconds? Avoided crossings and conical funnels; 9 Landau and Zener: how fast is too fast to follow? One formula with speed, slope and coupling; 10 Hopping: how do you let classical nuclei take quantum decisions? Tully's recipe, its missing decoherence and its cures; 11 Wave Packets: what does the full quantum motion look like? Grids and trees of basis functions for a few atoms; 12 Rates in the Golden Limit: how do weak couplings give rates? Fermi's rule, spin change and the link to Marcus theory in P12; 13 Proof by Prediction: can theory call a result before the experiment? The cyclobutanone challenge of 2024 is the test.

**Figures.** (1) the H + H₂ surface as a contour map with trajectories that cross, bounce and return; (2) three views of a reaction: the flask, the collision, the flux formula; (3) an energy profile with zero-point levels and the tunnelling path cut under the top; (4) a graph of the rate against friction with its maximum (the Kramers turnover); (5) an interactive avoided crossing with a speed control; (6) a conical intersection in 3D with a path around the tip; (7) an Arrhenius graph that bends at low temperature; (8) an apparatus for ultrafast electron diffraction.

**Experiments.** You study "The Roaming Atom: Straying from the Reaction Path in Formaldehyde Decomposition" (Townsend and others, *Science* 306, 1158, 2004), where cold CO beside hot H₂ gave the road away. "Observation of the geometric phase effect in the H + HD → H₂ + D reaction" (Yuan and others, *Science* 362, 1289, 2018) shows interference between paths around a conical intersection. For data you take measured rate constants from the NIST Chemical Kinetics Database.

**Simulations.** `flux`: the transmission of a one-dimensional barrier; check: 1 for a classical particle above the top and the exact Eckart formula for a quantum one. `kramers`: a Brownian particle that leaves a well; check: Kramers's high-friction rate within the statistical error. `landau-zener`: two coupled states at constant speed; check: exp(−2πV²/(ħvΔF)). `fssh`: surface hopping on Tully's three models; check: the published curves of *Journal of Chemical Physics* 93, 1061 (1990). `rpmd-rate`: a ring polymer over a barrier; check: classical rate for one bead, and the exact rate of a parabolic barrier for many.

**Misconceptions.** "The transition state is a substance that you could isolate." It is a dividing surface or a pass with no lifetime of its own. "Transition state theory is exact if you know the surface well." Recrossing and tunnelling remain. "A conical intersection is a rare accident." In molecules with three or more atoms it is common.

**Recent research.** In 2024 fifteen groups were asked to predict what cyclobutanone does after a 200 nm flash, before the electron diffraction data were public. Predicted lifetimes of the first state differed from under one picosecond to more than two. The experiments appeared in 2025 (Green and others, and Wang and others, both *Journal of Chemical Physics* 162); Wang's group measured an excited-state lifetime near 230 femtoseconds and a ratio of 5 to 3 between the two ways to break the ring. Better hopping rules are active work: the mapping approach MASH was among the predictions (Lawrence and others, *Journal of Chemical Physics* 160, 174306, 2024). Open problems: which electronic structure is good enough near a crossing, and rates for reactions with thousands of coupled motions.

**Sources.** B. Peters, *Reaction Rate Theory and Rare Events* (Elsevier, 2017); N. E. Henriksen and F. Y. Hansen, *Theories of Molecular Reaction Dynamics* (Oxford University Press, 2nd edition 2018); J. C. Tully, "Molecular dynamics with electronic transitions", *Journal of Chemical Physics* 93, 1061 (1990); I. R. Craig and D. E. Manolopoulos, "Quantum statistics and classical mechanics", *Journal of Chemical Physics* 121, 3368 (2004).

**Lean.** Liouville's theorem makes the flux through a dividing surface independent of where the surface stands, and a version for smooth flows is within reach. The crossing of two levels of a real symmetric 2 × 2 matrix needs two conditions, which gives the dimension of a conical seam: a short proof. The Landau-Zener formula needs special functions that Mathlib has only in part, and surface hopping has no exact theorem behind it.

**Links.** Uses P4 (rates), Q3 (surfaces), Q5 (trajectories) and math3:P6 (noise), with physics3:T5 for irreversible motion. Opens Q12 (rare events), Q16 (quantum nuclei) and P20 (coupled transfer of protons and electrons).

### Q7 Intermolecular Forces

```yaml
code: Q7
title: Intermolecular Forces
slug: intermolecular-forces
shelf: Q
level: graduate
prereqs: [Q2]
math3: []
phys3: []
cas: [65, 66]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** Why is helium a liquid at 4 K, why does a gecko hold on a ceiling, and why does graphite write on paper? All of these are forces a hundred times weaker than a bond, between molecules that never share an electron pair. Here you take such a force apart and compute each piece.

**Milestone.** You compute the dispersion constant of two hydrogen atoms from their response to a field at imaginary frequency and get 6.499 atomic units. London's one-line estimate gives 7.59, and you explain the gap. You then split the energy of the water dimer (about 5 kcal/mol deep) into electrostatics, induction, dispersion and exchange repulsion.

**Chapters.** 1 Evidence for a Small Force: how do you know that atoms attract when they do not bond? Real gases, liquid helium and a dimer that is ten times larger than its atoms; 2 Molecules as Charges: how far does a picture of charges and dipoles take you? Multipoles, and the distance at which they fail; 3 Being Pushed Around: how does one molecule reshape another? Polarization makes the energy of three different from the sum of pairs; 4 The Force of Fluctuations: how can two neutral round atoms attract? London's story, then the exact version with response functions; 5 The Wall: why can you not push two atoms into one place? Exchange repulsion comes from Pauli, not from charge; 6 Taking an Energy Apart: can you divide a force into parts in only one way? Symmetry-adapted perturbation theory gives the clearest answer; 7 The Hydrogen Bond: is it electrostatics, or something of its own? The water dimer, its angle and its spectrum; 8 Other Sticky Places: why does a halogen attract a base at its tip? Halogen, chalcogen and π contacts as maps of potential; 9 More Than Pairs: how wrong is a sum over pairs? Three-body terms, many-body dispersion and layers of graphene; 10 Slow Light: what happens when atoms are so far apart that light needs time? Casimir and Polder change the power law from six to seven; 11 From Dimer to Crystal: can you predict which crystal a molecule will choose? Lattice energies, polymorphs and blind tests; 12 The Quarrel of the Two Best Methods: what is the energy of two coronene molecules? You weigh the evidence.

**Figures.** (1) three views of a wet surface: the drop, the molecules, the energy curve; (2) electrostatic potential maps in 3D of water, benzene and bromobenzene; (3) an interactive pair curve in which you switch each component on and off; (4) a graph of the measured helium dimer density, most of it outside the classical turning point; (5) a triangle map with electrostatics, induction and dispersion at the corners, and one hundred dimers as points; (6) a graph on logarithmic axes with the slope that changes from −6 to −7 for the potential; (7) three atoms in a triangle and in a line with the sign of the three-body term; (8) the coronene dimer with the error bars of five calculations.

**Experiments.** The key experiment is a photograph of a wave function: "Imaging the He₂ quantum halo state using a free electron laser" (Zeller and others, *Proceedings of the National Academy of Sciences* 113, 14651, 2016). You fit a potential to measured virial coefficients of argon. You test your lattice energies on the X23 set of molecular crystals. The seventh blind test of crystal structure prediction (Hunnisett and others, *Acta Crystallographica B* 80, 548, 2024) gives you a fair game: rank candidates before you look at the answer.

**Simulations.** `london-c6`: dispersion constants from oscillator strengths; check: 6.499 for H with H, and at most the London estimate of 7.59. `virial`: the second virial coefficient of a Lennard-Jones gas; check: zero at reduced temperature 3.418. `triple-dipole`: the Axilrod-Teller energy of three atoms; check: factor +11/8 for an equilateral triangle, −1/4 for a line of equal steps. `retarded`: the Casimir-Polder integral; check: slope −6 near and −7 far.

**Misconceptions.** "Van der Waals forces are only for large atoms." All matter has them; they grow with polarizability. "Dispersion is a small correction." It decides the shape of proteins and most crystals of organic molecules. "Atoms repel at short range because their electron clouds are negative." Two neutral clouds at first attract; the Pauli principle causes the wall.

**Recent research.** The largest dispute is about references. In 2021 coupled cluster and diffusion Monte Carlo differed by at least 2 kcal/mol for the coronene dimer. Schäfer and others (*Nature Communications* 2025) find that the (T) term overbinds large polarisable pairs. Fishman, Lesiuk, Martin and Boese (*Journal of Chemical Theory and Computation* 2025) see a much smaller fault. Lambie and others (arXiv 2508.17937) trace the gap for hydrogen-bonded pairs to fixed nodes in Monte Carlo. No experiment decides it. In crystal prediction a learned potential, CSP-MACE-Å (Midgley and others, arXiv 2605.28905, 2026), reports rankings near those of dispersion-corrected DFT on molecules of earlier blind tests, at far lower cost. Open problems: free energies of polymorphs to 1 kJ/mol, and forces between molecules and metals.

**Sources.** A. J. Stone, *The Theory of Intermolecular Forces* (Oxford University Press, 2nd edition 2013); J. N. Israelachvili, *Intermolecular and Surface Forces* (Academic Press, 3rd edition 2011); A. Tkatchenko, R. A. DiStasio, R. Car and M. Scheffler, "Accurate and Efficient Method for Many-Body van der Waals Interactions", *Physical Review Letters* 108, 236402 (2012).

**Lean.** The model of two coupled oscillators has an exact ground state energy, and its expansion for weak coupling starts at the sixth power of the distance: a complete proof is possible. That dispersion always attracts for real atoms in their ground states follows from second-order perturbation theory, which needs more operator theory than Mathlib offers.

**Links.** Uses Q2, and the response idea of P5; math3:N23 has the spherical functions and physics3:H2 the field behind slow light. P8 uses these forces for colloids, O12 for host and guest, A6 for crystals and B7 for proteins. Its energies return in Q10 and Q14.

### Q8 Excited States and Theoretical Spectroscopy

```yaml
code: Q8
title: Excited States and Theoretical Spectroscopy
slug: excited-states-and-theoretical-spectroscopy
shelf: Q
level: graduate
prereqs: [P5, Q4]
math3: []
phys3: []
cas: [73, 74]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** Light changes a molecule: a carrot is orange, a screen shines, a strand of DNA survives a sunny day. To explain any of these you must calculate states that live above the ground state, and there the easy minimum principle of Q1 no longer protects you. This volume gives the methods for excited states and turns their numbers into a spectrum that you can lay on a measured one.

**Milestone.** You compute the lowest vertical excitation energies of ten small molecules with four methods and compare them with the QUEST reference values. Your best method must land inside 0.1 eV for states with one excited electron. For one of them you also draw the band on the measured spectrum, with no shift by hand.

**Chapters.** 1 What a Band Contains: why is an absorption band broad when a level is sharp? Vibrations, solvent and lifetime each add width; 2 The Simplest Excited State: what is the energy of one electron moved up? Configuration interaction singles gives a first answer that is about 1 eV too high; 3 Asking the Ground State: can you learn about excited states without a visit? Response theory listens to how a molecule rings; 4 Time-Dependent Density Functional Theory: how does a changing density give colours? The most used method and its equation; 5 Where It Fails: why does charge transfer come out far too low? Long distance, double excitations and Rydberg states find the holes; 6 Wave Functions for Excited States: what do you use when you must be sure? Equation-of-motion coupled cluster and second-order methods; 7 Several Determinants at Once: how do you treat a state that is two states? Active spaces, and the art of choosing one; 8 The Shape of a Band: how do overlaps of vibrations draw a spectrum? The Franck-Condon idea of P5 becomes a calculation, and Herzberg and Teller lend intensity; 9 Funnels: how does DNA get rid of its energy in a picosecond? Conical intersections as chemistry; 10 Spin Flips: why does one molecule glow for a second and another not at all? Spin-orbit coupling, and molecules whose singlet lies under the triplet; 11 Many Molecules: why does a dye change colour when it stacks? Kasha's exciton model for pairs and chains; 12 Light With a Hand, and Hard Light: what do circular dichroism and X-rays see? The same response theory at other energies; 13 The Whole Comparison: how do you compare a calculation with a spectrum fairly? You compare bands, not sticks.

**Figures.** (1) three views of a fluorescent pen: the glow, the excited molecule, the level diagram; (2) natural transition orbitals of one excitation in 3D, hole and particle; (3) an interactive band: move the upper curve and see the progression change; (4) a graph of errors for four methods on the QUEST set, separate for each kind of state; (5) a graph of the charge transfer energy against distance, with the −1/R curve that simple functionals miss; (6) a conical intersection as an energy surface, with the paths back to two products; (7) sticks, broadened sticks and a measured spectrum in one frame; (8) the exciton pair: side by side blue shift, head to tail red shift.

**Experiments.** You use QUEST (Loos, Boggio-Pasqua, Blondel, Lipparini and Jacquemin, *Journal of Chemical Theory and Computation* 21, 8010, 2025): 1,489 vertical transitions, most of them within 0.05 eV of the exact answer in their basis. Measured gas spectra of benzene, formaldehyde and pyrazine show vibrational steps that your program must reproduce. Stacked cyanine dyes test the exciton chapter.

**Simulations.** `cis`: singles excitations of H₂ and HeH⁺ from the integrals of Q1; check: equal to a direct diagonalization. `franck-condon`: band shapes for displaced oscillators; check: intensities e^(−S)Sⁿ/n! that sum to one. `exciton`: a pair and a ring of dipoles; check: zero shift at 54.74 degrees, and a chain band edge of twice the coupling. `phase-loop`: an eigenvector carried around a crossing; check: the sign changes for one loop and returns after two.

**Misconceptions.** "The excitation energy is the gap between two orbitals." The electron and the hole attract each other, which can change the value by several electronvolts. "The peak of a band is the energy of the 0-0 line." In many molecules the two are different by tenths of an electronvolt. "The lowest triplet always lies below the singlet." Hund's rule is a good guide for molecules, and since the 2010s there are designed exceptions.

**Recent research.** The inverted gap is a hard test of theory. In a few triangular molecules with nitrogen the first singlet lies below the triplet, which may help light-emitting devices, and common time-dependent functionals give the wrong sign. Majumdar and Ramakrishnan (arXiv 2612.04618, December 2026) tested the learned functional Skala-1.1 on 363 molecules, 99 of them inverted. With relaxed orbitals it finds the inversion with 83.6 percent balanced accuracy, but its single energies have large errors. Trushin and Kühne (arXiv 2611.27711, 2026) find it good for small molecules and worse than PBE0 for charge transfer. Open problems: cheap and safe treatment of double excitations, excited states at metal centres.

**Sources.** L. González and R. Lindh, editors, *Quantum Chemistry and Dynamics of Excited States* (Wiley, 2021); C. A. Ullrich, *Time-Dependent Density-Functional Theory* (Oxford University Press, 2012); E. Runge and E. K. U. Gross, "Density-Functional Theory for Time-Dependent Systems", *Physical Review Letters* 52, 997 (1984); W. Domcke, D. R. Yarkony and H. Köppel, editors, *Conical Intersections* (World Scientific, 2004).

**Lean.** The Poisson distribution of Franck-Condon factors for displaced oscillators follows from the algebra of ladder operators. The Thomas-Reiche-Kuhn sum rule is a commutator identity, but the canonical commutator has no finite matrices. The theorem of Runge and Gross assumes a Taylor series in time.

**Links.** Uses Q4 and P5, with Q3 behind them; F7 gives the selection rules by symmetry and physics3:Q4 the atoms. P9 is the home of the Jablonski diagram and P24 has the clocks. Opens P21 (molecules in cavities); its methods serve M9 (dyes) and I13 (light-active complexes), and Q6 shares the funnels.

## Research

### Q9 Strong Electron Correlation in Molecules

```yaml
code: Q9
title: Strong Electron Correlation in Molecules
slug: strong-electron-correlation-in-molecules
shelf: Q
level: research
prereqs: [Q4]
math3: []
phys3: [physics3:C14]
cas: [65]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** Pull a nitrogen molecule apart, put two chromium atoms together, or look at the iron cluster that makes fertilizer in soil bacteria. In each case the picture of filled pairs fails, and so do the standard methods. This volume is about the molecules that fight back. You learn to recognize them, to treat them, and to read bold claims about them.

**Milestone.** You compute the full energy curve of N₂ from the bond length to two free atoms with a method that stays correct at every distance, and show where CCSD(T) turns over. With your own matrix product code you reach the energy of the Heisenberg chain, −0.4431 J for each site, and then rerun a published small model of an iron-sulfur cluster.

**Chapters.** 1 When One Picture Is Not Enough: how do you notice that a molecule has no leading determinant? Stretched H₂ gives the sign, and natural occupations measure it; 2 Two Sites, Two Electrons: what is the smallest model of the whole trouble? The Hubbard dimer goes from bond to magnet with one ratio, U/t; 3 Choosing the Stage: which orbitals must be active? Active spaces, their size limit, and choices made by a machine; 4 Entanglement and Chains: why can a chain of small matrices store a huge vector? White's renormalization of 1992 comes to chemistry; 5 Picking the Best Determinants: is most of the exact answer empty? Selected configuration interaction finds the few that count; 6 The Other Half: how do you add the many small effects to the few large ones? Second-order theories, and intruders that spoil them; 7 The Chromium Dimer: why did two atoms need decades? A sextuple bond with a strange shelf in its curve, and a spectrum that had to be numbered again; 8 Iron and Sulfur: how do spins on several metals talk? Ladders of near-equal states, and what "ground state" means there; 9 The Cofactor of Nitrogenase: can a classical computer do the famous model? The result of 2026 and its limits; 10 Embedding: can you treat one hard corner exactly and the rest cheaply? Baths that stand for the environment; 11 Networks and Walkers: what do neural wave functions and Monte Carlo add? Independent answers, and nodes that must be guessed; 12 Is It the Method or the Molecule?: how do you show that a hard result is right? Extrapolation, two independent codes and an experiment.

**Figures.** (1) an energy map of stretched N₂ with six methods and the exact curve; (2) a graph of natural occupation numbers that slide from 2 and 0 to 1 and 1; (3) an interactive Hubbard dimer with a slider for U/t; (4) a tensor network drawing of a molecule, orbitals in a line and bonds with thickness for entanglement; (5) the chromium dimer curve, theory and experiment, with the shelf; (6) a 3D structure of the iron-molybdenum cofactor with spin arrows; (7) a graph of energy against discarded weight with the extrapolated point and its error; (8) a map of active space size against method, 1990 to 2026.

**Experiments.** For Cr₂ the key data are the photoelectron spectra of the anion from the 1990s. "The Chromium Dimer: Closing a Chapter of Quantum Chemistry" (Larsson, Zhai, Umrigar and Chan, *Journal of the American Chemical Society* 144, 15932, 2022) moves the numbering of the vibrational levels by one quantum, and theory and experiment then agree; the data are open at github.com/h-larsson/Cr2Pes22, so you repeat the argument. For FeMoco you use the public integral file of the 76-orbital model with 113 electrons (Li and others, *Journal of Chemical Physics* 150, 024302, 2019).

**Simulations.** `hubbard-dimer`: two electrons on two sites; check: E = (U − √(U² + 16t²))/2 and a singlet-triplet gap of 4t²/U at large U. `n2-model`: a small active space along the stretch; check: the energy at large distance is twice that of one atom in the same basis. `dmrg-chain`: matrix product states for the Heisenberg chain; check: −1.6160 J for four sites and −0.4431 J for each site of a long chain. `selected-ci`: growth of a determinant list with a threshold; check: full diagonalization in the limit.

**Recent research.** Zhai, Li, Zhang, Li, Lee and Chan (*Science Advances*, October 2026) report the ground-state energy of the FeMoco model by coupled cluster to high order and matrix product states, near −22140.409 hartree, with an estimated error below 1.6 millihartree. Several spin arrangements lie almost at the same energy. The error is estimated and not proven, and the model is a cut-out of the cofactor, so it does not tell how the enzyme splits N₂. Langkabel and others (arXiv 2611.41837, November 2026) converge a matrix product state with bond dimension 10,000 for the same model in under a day. Lee and others (*Nature Communications* 2023) found no evidence of a general exponential advantage for ground states, while supporters expect useful polynomial gains. Open problems: safe error bars, dynamic correlation around large active spaces, and reaction barriers at clusters.

**Sources.** T. Helgaker, P. Jørgensen and J. Olsen, *Molecular Electronic-Structure Theory* (Wiley, 2000); S. R. White, "Density matrix formulation for quantum renormalization groups", *Physical Review Letters* 69, 2863 (1992); G. K.-L. Chan and S. Sharma, "The Density Matrix Renormalization Group in Quantum Chemistry", *Annual Review of Physical Chemistry* 62, 465 (2011).

**Lean.** The Hubbard dimer is a small matrix with an exact spectrum, so every claim of chapter 2 can be a theorem. The best approximation of a matrix by one of lower rank (Eckart and Young) justifies the cut in a matrix product state, and the total spin operator commutes with the model Hamiltonian by a finite check. No theorem gives the bond dimension that a given cluster needs.

**Links.** Uses Q4, and Q3 for coupled cluster; physics3:C14 has tensor networks, physics3:C11 the same problem in solids and math3:C39 the mathematics of many bodies. I9 and I14 have the magnetic molecules, I11 the chemistry of nitrogenase. Q11 asks the same questions of a quantum computer, and Q14 needs its diagnostics.

### Q10 Machine-Learned Potentials and Foundation Models

```yaml
code: Q10
title: Machine-Learned Potentials and Foundation Models
slug: machine-learned-potentials-and-foundation-models
shelf: Q
level: research
prereqs: [Q4, Q5, F10]
math3: []
phys3: []
cas: [65, 69]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** Until about 2020 you had a choice: forces that were right and slow, or fast and wrong. Now networks trained on quantum calculations give forces near the quantum result at a small part of the cost, and a few large ones claim to cover most of the periodic table. This volume lets you build such a potential from the first line, use the large ones, and find out where they fail before your paper does.

**Milestone.** You train a small equivariant potential on public data for one molecular liquid. It conserves energy over a nanosecond, it reproduces the density of its reference method, and you publish its error on structures outside the training set beside the smaller error inside. Then you run two foundation models through the same tests.

**Chapters.** 1 The Bargain: what do you give up when a fit replaces a calculation? Data, model and test share the error between them; 2 A Name for a Neighbourhood: how does a computer see that two rotated molecules are the same? Descriptors that do not change when you turn, move or swap atoms; 3 Behler and Parrinello: how can a small network hold a large system? The sum of atomic energies from 2007; 4 Kernels: how do you learn from two hundred structures and know your doubt? Gaussian processes give an error bar with each value; 5 Messages and Equivariance: how can arrows inside a network turn with the molecule? Tensor features make learning need less data; 6 Forces First or Energy First: what goes wrong when forces have no energy behind them? A closed path that makes heat from nothing; 7 Data: which structures must the model see? Active learning, off-equilibrium geometries and the errors of the reference; 8 Foundation Models: what do a hundred million calculations buy? MACE, OMol25 and UMA from the inside; 9 The Long Reach: do you need explicit charges? Two schools and their evidence; 10 Tests That Hurt: what does a good leaderboard hide? Water, barriers, melting and molecules of a new kind; 11 Fine-Tuning: how do you make a general model exact for your system? A few hundred structures, and forgetting; 12 Use and Misuse: when does a simulation leave the known world? Uncertainty signals, versions and licences.

**Figures.** (1) three views of a learned force: the melt, the atom with its neighbour sphere, the network; (2) an interactive descriptor: move an atom and see the numbers change, turn the molecule and see them stay; (3) message passing in three steps on a drawn molecule; (4) a map of cost against accuracy from classical force fields to coupled cluster; (5) a graph of total energy in time for a conservative and a direct-force model; (6) a map of chemical space with training points and the test points that fall outside; (7) the periodic table coloured by the count of training structures; (8) a time line of data sets from 2017 to 2026 with a logarithmic scale.

**Experiments.** The landmark is "Generalized Neural-Network Representation of High-Dimensional Potential-Energy Surfaces" (Behler and Parrinello, *Physical Review Letters* 98, 146401, 2007), which you repeat for silicon on a laptop. Open data: OMol25 (more than 100 million calculations with ωB97M-V, 83 elements, up to 350 atoms, licence CC BY 4.0), the SPICE set of drug-like molecules, and the Materials Project. You test on water (measured density, g(r) and diffusion) and on the X23 crystals.

**Simulations.** `symmetry-functions`: descriptors of an environment; check: equal to 10⁻¹² after a rotation or a swap of atoms. `nn-potential`: a small network with forces by the chain rule; check: forces equal to finite differences to 10⁻⁶. `loop-work`: work around a closed path; check: zero for an energy model, not zero for a direct-force model. `softening`: a fit trained near minima only; check: too small curvature away from them, repaired by added points.

**Recent research.** MACE-MP-0 (Batatia and others, *Journal of Chemical Physics* 2025) runs solids, liquids and reactions for 89 elements, at times only with qualitative accuracy. MACE-OFF (*Journal of the American Chemical Society* 2025) serves organic molecules. OMol25 (Levine and others, arXiv 2505.08762) and UMA (Wood and others, NeurIPS 2025; about 500 million structures and a medium model with 1.4 billion parameters) set the scale. The live dispute is about long-range forces. MACE-POLAR-1 (Batatia and others, arXiv 2602.19411, 2026) learns charge and spin densities and reports fourfold smaller errors for protein-ligand interactions than short-range models. AllScAIP (Qu and others, arXiv 2603.06567, 2026) reports that built-in physics helps with little data and can hurt with much. Eastman, Pretti and Markland (arXiv 2601.16331, 2026) compare 15 models and see no gain from explicit Coulomb terms. The faults are also documented: too soft surfaces (Deng and others, *npj Computational Materials* 2025), non-conservative forces (Bigi and others, ICML 2025), and water that is too dense (Kaiser and others, arXiv 2612.31292, 2026). Open problems: reactions and radicals, metals with open shells, magnetism, trustworthy error bars, and data above the level of density functional theory.

**Sources.** J. Behler, "Four Generations of High-Dimensional Neural Network Potentials", *Chemical Reviews* 121, 10037 (2021); O. T. Unke and others, "Machine Learning Force Fields", *Chemical Reviews* 121, 10142 (2021); V. L. Deringer and others, "Gaussian Process Regression for Materials and Molecules", *Chemical Reviews* 121, 10073 (2021); A. P. Bartók and others, "Gaussian Approximation Potentials", *Physical Review Letters* 104, 136403 (2010).

**Lean.** Two properties deserve proofs, because users depend on them: the energy does not change under rotation, translation and permutation, and forces that are minus a gradient do no work around a closed loop. Both hold for an architecture, whatever the weights. The theory of the rotation group behind equivariant layers is in Mathlib only in part.

**Links.** Uses Q4 (the reference), Q5 (the use) and F10 (the methods), with math3:C12, math3:A8 and physics3:F12. Q12 samples with these models, Q14 supplies better labels, Q15 takes them into enzymes and Q16 to quantum nuclei. X2 and X3 build on them, and X9 lists what is unsolved.

### Q11 Quantum Computing for Chemistry

```yaml
code: Q11
title: Quantum Computing for Chemistry
slug: quantum-computing-for-chemistry
shelf: Q
level: research
prereqs: [Q3]
math3: []
phys3: [physics3:Q5]
cas: [65]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** Chemistry is the example that people give when they ask for money for a quantum computer. Is the promise good? You program a quantum computer on paper and on a simulator, solve the hydrogen molecule on it, count the cost of a real catalyst, and hear the classical experts.

**Milestone.** Your state-vector simulator runs H₂ on four qubits and returns −1.1373 hartree by two routes, a variational circuit and phase estimation. Then you write a resource estimate for the 76-orbital model of FeMoco (qubits, gates, hours, each assumption on its own line) beside the best classical result of 2026.

**Chapters.** 1 The Promise: why did people think of molecules first? Feynman's argument and its limits; 2 Electrons on Qubits: how do you teach a row of switches that a swap changes the sign? Jordan-Wigner and Bravyi-Kitaev maps; 3 A Hamiltonian in Pieces: how many terms does a molecule have? Fifteen for the smallest H₂, millions for a cluster, and ways to compress them; 4 Time on a Circuit: how do you run the Schrödinger equation with gates? Products of small steps, and newer methods with signal processing; 5 Phase Estimation: how does a clock read an energy? Precision costs time in proportion; 6 The Starting State: what if your first guess has almost no overlap with the answer? The hard part that both kinds of computer share; 7 The Variational Years: what did small noisy machines reach? Many measurements, flat valleys and useful lessons; 8 Sampling and a Supercomputer: can a noisy device only suggest the determinants? The method of 2025 and its critics; 9 Errors, Corrected: what does a logical qubit cost? Codes, magic states and the first corrected molecule; 10 The Bill: how long would FeMoco take? The estimates fall from 2017 to 2025, and you find out why; 11 The Classical Answer: is the target still standing? Matrix product states, coupled cluster and the price for each result; 12 Where an Advantage Could Live: which problems are hard for classical methods and useful for chemists? Dynamics, spectra and strongly coupled metals under a fair test.

**Figures.** (1) three views of H₂: the gas, the orbitals, the four-qubit circuit; (2) an interactive phase estimation dial: more qubits, sharper peak; (3) a graph of physical qubits against year for the FeMoco estimate, each point with its paper; (4) a flat valley: cost surface for 4 and for 12 qubits; (5) a map of the field with system size against accuracy, hardware runs and classical records in two colours; (6) a graph of the energy against number of samples for a sampled subspace, beside a classical selected method; (7) the energy with error bar of the corrected H₂ experiment against the window of chemical accuracy; (8) a time line of claims and replies.

**Experiments.** Four landmark runs, each with its reply. "A variational eigenvalue solver on a photonic quantum processor" (Peruzzo and others, *Nature Communications* 2014) began the variational years. Robledo-Moreno and others (*Science Advances* 2025) used up to 77 qubits and a supercomputer for N₂ and iron-sulfur clusters. Yamamoto and others (*PRX Quantum* 7, 020319, 2026) ran corrected phase estimation for H₂ and got the exact energy within 0.001 ± 0.013 hartree, an uncertainty of about eight times chemical accuracy. The spin echo experiment on toluene (arXiv 2510.19550) reads a geometry, a proof of principle by its authors' words.

**Simulations.** `jordan-wigner`: the map from orbitals to Pauli strings; check: 15 terms for H₂ and the correct anticommutators. `vqe-h2`: a one-parameter circuit; check: −1.1373 hartree at 1.4 bohr. `phase-estimation`: an n-bit clock; check: the best n-bit value appears with probability at least 4/π². `trotter`: products of short steps; check: the error of the second-order formula falls by four when you double the steps. `coupon`: samples needed to see all of N equal determinants; check: N(1 + 1/2 + ... + 1/N).

**Recent research.** The estimates fell fast: Reiher and others (*PNAS* 2017), then Lee and others (*PRX Quantum* 2021) with four million physical qubits and under four days, then Low and others (*Physical Review X* 2025) with speedups of 4 to 195. The classical side moved too. Zhai and others (*Science Advances* 2026) report the energy of the FeMoco model to an estimated chemical accuracy with classical methods. Sampled diagonalization is disputed. Reinholdt and others (*Journal of Chemical Theory and Computation* 2025) show that it repeats samples and gives longer wave functions than classical selection; Rajakumar and others (arXiv 2612.31330, 2026) prove that specially built Hamiltonians exist where a version of it does solve a problem as hard as factoring. Lee and others (*Nature Communications* 2023) found no evidence for a general exponential advantage in ground states. Koh and others (arXiv 2611.34889, 2026) compare prices for 26 cases: at 7,000 dollars for each processor hour the classical route is cheaper for six of seven systems, and FeMoco depends on the assumptions. Supporters answer that controlled errors and polynomial gains have value. Open problems: state preparation, a useful molecule beyond classical reach, and verification.

**Sources.** S. McArdle, S. Endo, A. Aspuru-Guzik, S. C. Benjamin and X. Yuan, "Quantum computational chemistry", *Reviews of Modern Physics* 92, 015003 (2020); B. Bauer, S. Bravyi, M. Motta and G. K.-L. Chan, "Quantum Algorithms for Quantum Chemistry and Quantum Materials Science", *Chemical Reviews* 120, 12685 (2020); A. M. Dalzell and others, *Quantum Algorithms: A Survey of Applications and End-to-End Complexities* (Cambridge, 2025).

**Lean.** This volume has the best targets of the shelf. The Jordan-Wigner operators obey the anticommutation rules, phase estimation succeeds with probability at least 4/π², and the error of a product formula has a bound by commutators: all are finite linear algebra. That the general ground state problem is hard for quantum computers too (QMA-completeness) needs complexity classes that Lean has only in early form.

**Links.** Uses Q3 and physics3:Q5; physics3:Q10 has error correction, physics3:Q11 the algorithms, physics3:Q13 the machines, and math3:C38 the theory. Shares its hard molecules with Q9 and its reactions with I11. X9 keeps the question open.

### Q12 Free Energy, Rare Events and Enhanced Sampling

```yaml
code: Q12
title: Free Energy, Rare Events and Enhanced Sampling
slug: free-energy-rare-events-and-enhanced-sampling
shelf: Q
level: research
prereqs: [Q6]
math3: []
phys3: []
cas: [67, 69]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** A drug may stay on its target for an hour, and a droplet of a cold melt may wait a day before the first crystal appears. Your simulation lasts a microsecond. You learn how to see an event that will never happen while you look, and how to get the free energy that decides it.

**Milestone.** You compute the free energy to dissolve one methane molecule in water by four routes: thermodynamic integration, the Bennett ratio, umbrella sampling and nonequilibrium pulls. They agree inside error bars of about 0.5 kJ/mol. You set them beside the measured value, near 8 kJ/mol, and say which part of the gap belongs to the force field.

**Chapters.** 1 Why Waiting Fails: how long is the wait for a barrier of twenty kT? One exponential explains why faster computers do not help; 2 Free Energy as a Ratio: what do you compare when you compare two states? Zwanzig's formula and the overlap that it needs; 3 Paths That Nature Never Takes: can you turn a molecule into another in small steps? Alchemy is legal, because free energy forgets the path; 4 The Best Use of Two Ensembles: how do you waste no sample? Bennett's ratio of 1976 and its extension to many states; 5 Work Done in a Hurry: how can fast, wasteful pulls give an equilibrium answer? Jarzynski and Crooks; 6 Umbrellas: how do you hold a system where it does not want to be, and correct for it?; 7 Filling the Valleys: what if you drop sand until the system leaves? Metadynamics and its relatives; 8 The Right Coordinate: how do you know what to push? The committor is the perfect answer, and in 2024 it became a practical one; 9 Shooting for Paths: can you collect only the successful crossings? Transition path sampling, forward flux and rates; 10 First Crystals: how does order start? Nucleation, where theory and measured rates can differ by many powers of ten; 11 Generators: can a network draw independent samples without a trajectory? Boltzmann generators and their honest weights; 12 Binding: how well do we predict a drug? Blind tests, private data and the lessons of fifteen companies.

**Figures.** (1) three views of a rare event: a supercooled bottle that freezes, the first cluster of order, the free energy curve; (2) an interactive double well with a barrier slider and a clock of the waiting time; (3) the closed cycle for relative binding, drawn with two ligands; (4) two histograms with a small and a large overlap; (5) hills that fill a valley, in five frames; (6) a map of the committor with its 0.5 line, beside a bad coordinate; (7) a bundle of transition paths on the map of alanine dipeptide; (8) a scatter graph of predicted against measured affinity, public and private sets in two colours.

**Experiments.** You use FreeSolv, an open database of measured and calculated hydration free energies, to grade your own work. The OpenFE study (Baumann, Horton and others, *Journal of Chemical Information and Modeling* 66, 6429, 2026) is the largest open test of relative binding free energies, with 58 public and 37 private sets and more than 1,700 ligands. You read "Numerical calculation of the rate of crystal nucleation in a Lennard-Jones system" by ten Wolde, Ruiz-Montero and Frenkel (*Journal of Chemical Physics* 104, 9932, 1996), and repeat its barrier.

**Simulations.** `bennett`: free energy between two harmonic wells; check: (kT/2) ln(k₂/k₁). `jarzynski`: pulls of a bead in a moving trap at three speeds; check: mean work minus its variance over 2kT gives zero. `umbrella`: windows over a double well, joined by weights; check: the exact profile within the error bar. `metad`: hills on the same well; check: the same profile, with noise that falls when the hills shrink. `committor`: the solution of the backward equation on a grid; check: ½ at the top of a symmetric barrier, and equal to the hit count of trajectories.

**Recent research.** Kang, Trizio and Parrinello (*Nature Computational Science* 2024) made the committor learn itself in a loop, and Trizio, Kang and Parrinello (same journal, 2025) used it to sample whole processes evenly. BioEmu (Lewis, Hempel, Jiménez-Luna and others, *Science* 2025) generates equilibrium-like protein structures; enhanced diffusion sampling (Xie, Noé and others, arXiv 2602.16634, 2026) brings umbrellas and hills to such generators. A warning came in 2026: Olsson, Noé, Rotskoff and Lindorff-Larsen (arXiv 2610.12518) show that popular tests can pass wrong models. In drug work, OpenFE reports an error of 1.73 kcal/mol on public sets and 2.44 on private ones. Boltz-2 (bioRxiv, 2025) predicts affinities more than a thousand times faster by its authors' estimate, with a correlation of 0.62 on one benchmark; the authors themselves warn that public tests can flatter a model. Open problems: slow protein motions that nobody thought to bias, unbinding rates, and nucleation in real, impure liquids.

**Sources.** C. Chipot and A. Pohorille, editors, *Free Energy Calculations* (Springer, 2007); D. M. Zuckerman, *Statistical Physics of Biomolecules* (CRC Press, 2010); M. R. Shirts and J. D. Chodera, "Statistically optimal analysis of samples from multiple equilibrium states", *Journal of Chemical Physics* 129, 124105 (2008); A. Laio and M. Parrinello, "Escaping free-energy minima", *Proceedings of the National Academy of Sciences* 99, 12562 (2002); C. Jarzynski, "Nonequilibrium Equality for Free Energy Differences", *Physical Review Letters* 78, 2690 (1997).

**Lean.** Zwanzig's formula and the unbiasing of an umbrella are changes of measure, which Mathlib handles well. Jarzynski's equality for a finite Markov chain with detailed balance is a telescoping product and makes a fine exercise; the second law then follows from Jensen's inequality. The committor of a finite chain is the unique solution of a linear system. Convergence of well-tempered metadynamics needs stochastic approximation, which has little support.

**Links.** Uses Q5 and Q6, math3:P4 and math3:P14 for chains, and physics3:T9 for work and fluctuation. Q10 provides the forces and Q15 the enzymes. B16 uses binding free energies, B23 the birth of aggregates, P18 the phase diagrams, and E13 the nucleation of clouds.

### Q13 Relativistic Quantum Chemistry

```yaml
code: Q13
title: Relativistic Quantum Chemistry
slug: relativistic-quantum-chemistry
shelf: Q
level: research
prereqs: [Q4]
math3: []
phys3: [physics3:R1]
cas: [65, 70]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** Gold is yellow, mercury is a liquid, and your car starts on a cold morning. Without Einstein's theory of 1905 none of this comes out right in a calculation. In a heavy atom the inner electrons move at more than half the speed of light, and the effect reaches the outermost shell. Here you learn to put relativity into a molecule, and you follow it to the last elements of the table.

**Milestone.** You compute the voltage of the lead-acid cell with relativity and without it, as Ahuja and others did in 2011: about 2.1 V in all, of which 1.7 to 1.8 V come from relativity. Your own Dirac program gives the lowest level of the ion Hg⁷⁹⁺ (a point nucleus) at −3532.2 hartree, where the Schrödinger equation gives −3200.

**Chapters.** 1 Too Fast for Schrödinger: how fast is an electron near a nucleus of charge 79? A ratio of Z to 137 opens the subject; 2 Dirac's Equation for a Chemist: why four components? Large and small parts, and where spin comes from; 3 The Two Big Effects: why do s shells shrink while d shells swell? Contraction, screening and splitting; 4 Gold and Mercury: why is gold yellow and mercury liquid? The 6s shell pays for both; 5 From Four to Two to One: how do you remove the positrons without losing the physics? Exact two-component methods; 6 Cores That Stand Still: can a potential replace sixty electrons? Pseudopotentials and what they were fitted to; 7 Spin Meets Orbit: when is a triplet no longer a triplet? Splittings, forbidden light and intersystem crossing; 8 Relativity and Correlation Together: why can you not add them? Heavy elements need both at once; 9 Lead, Thallium and the Inert Pair: why does thallium like +1? The cell voltage as a test; 10 The f Block: how do you count electrons in uranium and einsteinium? Many open shells, measured spectra and dispute; 11 One Atom at a Time: is flerovium a metal or a noble gas? Gas columns, seconds of life and calculation; 12 Molecules That Test Physics: how can a molecule look for new laws? Strong inner fields and the electric dipole of the electron.

**Figures.** (1) three views of gold: the metal, the levels, the shrunken 6s function; (2) a graph of the radius of the 6s shell with and without relativity from caesium to radon, with its minimum at gold; (3) an interactive periodic table in which you change the speed of light; (4) a level diagram of the 6p shell that splits, for Tl, Pb and Bi; (5) a bar graph of the lead-acid voltage, term by term; (6) an energy ladder from Dirac to scalar methods with what each step loses; (7) the apparatus of a gas chromatograph for single atoms; (8) a map of adsorption energies on quartz and gold, measured and predicted, for elements 112 to 115.

**Experiments.** "Relativity and the Lead-Acid Battery" (Ahuja, Blomqvist, Larsson, Pyykkö and Zaleski-Ejgierd, *Physical Review Letters* 106, 018301, 2011) is short: repeat it. "Evidence for Low-Temperature Melting of Mercury owing to Relativity" (Calvo, Pahl, Wormit and Schwerdtfeger, *Angewandte Chemie International Edition* 52, 7583, 2013) does the same for a melting point. Gas chromatography of nihonium and moscovium (Yakushev and others, *Frontiers in Chemistry* 12, 1474820, 2024) gives adsorption energies on quartz of 58 and 54 kJ/mol from a handful of atoms; you study what an error bar means with so few.

**Simulations.** `dirac-ion`: the radial Dirac equation for one electron; check: −0.500007 hartree for Z = 1 and −3532.19 for Z = 80 with a point nucleus. `kinetic-balance`: the same in a finite basis, with and without the balance condition; check: no false states below the true one when the condition holds. `two-component`: an exact decoupling of a matrix Dirac problem; check: the positive levels equal the four-component ones to 10⁻¹⁰. `spin-orbit`: a p shell in LS and jj coupling; check: the levels of p² have weights that add to 15 at each coupling strength, and p¹ splits by 3ζ/2.

**Recent research.** At Berkeley, Pore and others (*Nature* 644, 376, 2025) identified molecules of actinium and nobelium one by one by their mass, nearly 2,000 in ten days. Yakushev and others (2024) find that nihonium and moscovium bind more strongly to quartz than their neighbours copernicium and flerovium, yet about 100 kJ/mol more weakly than thallium and bismuth, in line with relativistic theory. Radioactive molecules became tools of physics: Wilkins and others (*Science* 390, 386, 2025) saw how magnetism is spread inside the radium nucleus from the spectrum of ²²⁵RaF, and AcF was measured in the same year (*Nature* 648, 562). Trapped HfF⁺ ions gave the best limit on the dipole moment of the electron (Roussy and others, *Science* 381, 46, 2023), consistent with zero and 2.4 times tighter than before; theory turns the measured shift into the limit. Open problems: many open f shells with correlation, quantum electrodynamics in molecules, and whether the periodic law still guides you beyond element 118.

**Sources.** K. G. Dyall and K. Fægri, *Introduction to Relativistic Quantum Chemistry* (Oxford University Press, 2007); M. Reiher and A. Wolf, *Relativistic Quantum Chemistry* (Wiley-VCH, 2nd edition 2015); P. Pyykkö, "Relativistic Effects in Chemistry: More Common Than You Thought", *Annual Review of Physical Chemistry* 63, 45 (2012).

**Lean.** The Dirac matrices satisfy the Clifford relations, a finite check, and the algebra behind them is in Mathlib. The unitary matrix that decouples a finite Dirac problem exists under a gap condition, which is a theorem on Hermitian block matrices. The count of states in LS and jj coupling is a decomposition of representations. The spectrum of the full Dirac operator with a Coulomb field needs self-adjoint extensions for high charge and is out of reach in 2026.

**Links.** Uses Q4 and physics3:R1; physics3:Q3 has the Dirac equation and physics3:H19 the precision tests. I8 has the lanthanides and actinides, I12 the superheavy elements, I14 the magnets that live on spin-orbit coupling, and P7 the cell.

### Q14 Accurate Thermochemistry and New Functionals

```yaml
code: Q14
title: Accurate Thermochemistry and New Functionals
slug: accurate-thermochemistry-and-new-functionals
shelf: Q
level: research
prereqs: [Q4]
math3: []
phys3: []
cas: [65, 69]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** How much energy holds two nitrogen atoms together? Theory can now answer to better than one part in a thousand, sometimes better than experiment. This volume shows you how that is done, term by term, and how the same exact numbers become the school in which new density functionals learn.

**Milestone.** You build the dissociation energy of N₂ at 0 K from separate terms: Hartree-Fock, valence correlation, triples, higher excitations, core electrons, relativity and zero-point motion. The sum lands within 1 kJ/mol of the value that follows from the Active Thermochemical Tables, 941.15 ± 0.05 kJ/mol.

**Chapters.** 1 What a Kilojoule Buys: when does one kJ/mol change a decision? Equilibria, flames and climate models give prices; 2 The Ledger: which terms make a bond energy, and how large is each? You fill the first rows for N₂; 3 Reaching the Basis Limit: how do you add an infinite basis? Extrapolation and explicit correlation, tested against each other; 4 Beyond the Gold Standard: what do quadruple excitations do? Small terms with opposite signs, and lucky errors; 5 Core, Relativity and Moving Nuclei: which small effects are not small? The last rows of the ledger; 6 The Molecule Never Rests: how large is the error of a zero-point energy? Anharmonic motion often limits the whole sum; 7 A Net of Measurements: how do you find the one wrong value among thousands? Active Thermochemical Tables solve the net as a whole; 8 Recipes for Working Chemists: how do composite methods reach 4 kJ/mol in an hour? From G4 to local coupled cluster; 9 Benchmarks: who tests the tests? Sets, weights, outliers and leaks between training and test; 10 How Functionals Are Made: by exact rules or by data? Two schools with one ladder; 11 Skala and Its Kind: what did networks learn from their data? The claims, the outside tests and the limits; 12 References in Doubt: what do you do when the judges disagree? Large dimers, metals and an honest error bar.

**Figures.** (1) three views of a bond energy: a hot arc in nitrogen, two atoms that part, the ledger; (2) a waterfall graph of the terms for N₂ on a scale that breaks twice; (3) an interactive ledger: remove a row and see the error; (4) a graph of energy against basis size with two extrapolations; (5) the net of reactions around N₂ and NH₃ as a map with thickness for weight; (6) a violin graph of errors for 29 functionals on GSCDB137; (7) an exchange-correlation enhancement factor for PBE, r²SCAN and a learned functional; (8) a graph of the coronene dimer energy by method and year; (9) a time line from Pople's G1 to Skala.

**Experiments.** Your data are the Active Thermochemical Tables of Argonne National Laboratory (version 1.122), where ΔfH°(0 K) of the N atom is 470.577 kJ/mol. You use W4-17 (Karton, Sylvetsky and Martin, 2017), GSCDB137 (Liang and Head-Gordon, 2025), and the open set MSR-ACC/TAE25 (Ehlert and others, arXiv 2506.14492) with 73,040 atomization energies from coupled cluster theory. The landmark protocol is "HEAT: High accuracy extrapolated ab initio thermochemistry" (Tajti and others, *Journal of Chemical Physics* 121, 11599, 2004).

**Simulations.** `cbs-extrapolate`: two-point limits of correlation energies; check: the exact helium correlation energy, −0.04204 hartree, to 10⁻⁴. `zero-point`: levels of an anharmonic oscillator from spectroscopic constants; check: 1175.7 cm⁻¹, or 14.07 kJ/mol, for N₂. `thermo-net`: weighted least squares on a net of reactions; check: it finds a planted wrong value, and gives 941.15 kJ/mol for N₂ from the published atom value. `fit-functional`: a small functional with four parameters fitted to ten atoms; check: the uniform gas limit when you impose it, and its loss when you do not.

**Recent research.** Skala (Luise and others, arXiv 2506.14665; version 1.1 in April 2026) is a neural functional trained on some hundred thousand accurate energy differences. Its makers report 2.8 kcal/mol on GMTKN55, below the leading hybrids, at semilocal cost, and about 1 kcal/mol on atomization energies. Outside groups find a mixed picture. It does well for small excited molecules but not for charge transfer (Trushin and Kühne, arXiv 2611.27711), and finds inverted gaps with large errors for single states (Majumdar and Ramakrishnan, arXiv 2612.04618). A rival with learned exchange, CIDER (Abdallah, Jin, Kozinsky and Bystrom, arXiv 2608.21525, 2026), aims at solids and surfaces and reports the right site for CO on platinum. Wave functions answer too: SSD-OPMP3 (Bystrom, Berkelbach and Hait, *Journal of Physical Chemistry Letters* 2026) reports about 1 kcal/mol for the well-behaved molecules of W4-17 at sixth-power cost. The older dispute on DM21 (*Science* 2021, comment and response 2022) asks the question that all learned functionals must answer: did it learn physics or its test set? Open problems: transition metals, reference values for large molecules, and a functional with its own error bar.

**Sources.** K. A. Peterson, D. Feller and D. A. Dixon, "Chemical accuracy in ab initio thermochemistry and spectroscopy", *Theoretical Chemistry Accounts* 131, 1079 (2012); A. Karton, "Quantum mechanical thermochemical predictions 100 years after the Schrödinger equation", *Annual Reports in Computational Chemistry* 18, 123 (2022); N. Mardirossian and M. Head-Gordon, "Thirty years of density functional theory in computational chemistry", *Molecular Physics* 115, 2315 (2017); J. Liang and M. Head-Gordon, "Gold-Standard Chemical Database 137 (GSCDB137)", *Journal of Chemical Theory and Computation* 21, 12601 (2025).

**Lean.** The net of reactions is linear algebra: values are determined exactly when the reaction matrix has full rank on the unknowns, and weighted least squares gives the unique best estimate. Lean can check both, with the Gauss-Markov theorem behind them. An extrapolation formula is exact if the error has the assumed power, so the proof shows where the assumption enters. That a functional is accurate is an empirical statement.

**Links.** Uses Q4 and, for the ladder, Q3; Q13 gives the relativistic rows and Q7 the disputed dimers. math3:C27 treats uncertainty and math3:C28 learned models. A11 has the measurement side, P18 the calorimeter, T9 and E5 the flames and the air that need these numbers. Q10 learns from its labels.

### Q15 Multiscale Modelling and Enzyme Simulation

```yaml
code: Q15
title: Multiscale Modelling and Enzyme Simulation
slug: multiscale-modelling-and-enzyme-simulation
shelf: Q
level: research
prereqs: [Q4, Q5, B1]
math3: []
phys3: []
cas: [7, 65]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** An enzyme does in a millisecond what water would do in years, and it does so at body temperature with a few dozen atoms that matter and thousands that seem to watch. You learn to treat the few with quantum mechanics and the many with something cheaper, and to join them without a visible seam.

**Milestone.** You compute the free energy barrier for one reaction, chorismate to prephenate, in water and in the enzyme chorismate mutase. Your enzyme must lower the barrier by about the amount that one published study of 2026 finds with DFT, from 23.3 ± 1.1 to 10.8 ± 0.2 kcal/mol, and you must report how the result moves when you double the quantum region, change the functional and start from another snapshot.

**Chapters.** 1 Fifty Atoms and Twenty Thousand: what is the smallest honest model of an active site? The cut from 1976 and the idea of layers; 2 Cutting a Bond: what do you do with the loose end? Link atoms, frozen orbitals and the charges beside the cut; 3 How the Rest Is Felt: does the protein push, or does it also bend? Mechanical, electrostatic and polarizable embedding; 4 Getting the Protein Ready: which protons are where? Crystal structures, pKa values and the errors that no functional repairs; 5 From One Path to a Free Energy: why is one reaction path never enough? Sampling with the tools of Q12; 6 From Barrier to Rate: how do you compare with k_cat? Eyring's equation, and the trap of comparing the wrong step; 7 Chorismate Mutase: why does everybody use it as a test? One substrate, no covalent bond to the enzyme, and data in water; 8 What Makes an Enzyme Fast: fields, fit or motion? Three explanations and what each predicts; 9 Metals in Proteins: how do you treat iron, copper or zinc? Spin states and the door to Q9; 10 Learned Potentials in Proteins: can a network replace the quantum part, or the whole enzyme?; 11 Beyond One Active Site: how do you follow a machine of a million atoms? Coarse models, kinetic networks and hand-over between scales; 12 Prediction: can you call the effect of a mutation before the experiment? Blind tests, design and honest failure.

**Figures.** (1) three views of an enzyme at work: the test tube, the substrate in its pocket, the energy profile; (2) an onion drawing of a protein: quantum core, moving shell, fixed outside; (3) the link atom at a cut bond, with the charges that must move; (4) an energy profile for the same reaction in water and in the enzyme, with error bands; (5) an interactive active site in 3D with the electric field as arrows; (6) a graph of barrier against size of the quantum region that settles slowly; (7) a graph of measured rate against measured field in ketosteroid isomerase; (8) a ladder of scales from electrons to a cell, with the number that passes upward at each step.

**Experiments.** The founding paper is "Theoretical studies of enzymic reactions" (Warshel and Levitt, *Journal of Molecular Biology* 103, 227, 1976). Vibrational Stark spectroscopy gave the field in an active site: Fried, Bagchi and Boxer (*Science* 346, 1510, 2014) on ketosteroid isomerase, beside the critical comment of Natarajan and others (*Science* 349, 936, 2015). Structures come from the Protein Data Bank, rate constants from BRENDA.

**Simulations.** `link-atom`: ethane cut in two and joined again; check: bond length and rotation barrier within 5 percent of the uncut molecule. `embedding`: a model charge transfer in a field of point charges; check: mechanical embedding misses the polarization energy −αF²/2, electrostatic embedding finds it. `eyring`: rates from barriers; check: a change of 1.36 kcal/mol gives a factor of ten at 298.15 K. `valence-bond`: a two-state reaction whose diagonal energies feel an environment; check: the exact lower root of the 2 × 2 matrix. `michaelis-network`: binding, chemistry and release as a net; check: k_cat equals the chemical step only when release is fast.

**Recent research.** Learned potentials have entered the active site. Gradisteanu and others (*Chemical Science* 17, 8542, 2026) let a network feel the electric field of the protein. For chorismate mutase they find 12.8 ± 0.6 kcal/mol, against 10.8 ± 0.2 with full DFT and 15.4 ± 0.4 when the field is left out, at about 2,000 times the speed. Gao, Levine, Ferguson and others (arXiv 2609.09293, 2026) go further and run whole solvated enzymes of up to 54,000 atoms, chorismate mutase, a plastic-eating hydrolase and a kinase, with one learned model for one microsecond in total. The great argument also goes on. Boxer's group reads the speed of ketosteroid isomerase mainly from its electric field; the comment holds that the position of the catalytic groups explains much of it, and later simulations support strong fields. The role of protein motion is a second dispute: most calculations give it a small part, some experiments with heavy enzymes suggest more. Open problems: error bars for metal sites, reaction paths that nobody drew before, and proteins without one fixed shape.

**Sources.** H. M. Senn and W. Thiel, "QM/MM Methods for Biomolecular Systems", *Angewandte Chemie International Edition* 48, 1198 (2009); A. Warshel, *Computer Modeling of Chemical Reactions in Enzymes and Solutions* (Wiley, 1991); A. Warshel and others, "Electrostatic Basis for Enzyme Catalysis", *Chemical Reviews* 106, 3210 (2006).

**Lean.** The energy of a subtractive scheme does not depend on the cheap method when that method is exact on both pieces. The lower root of a 2 × 2 valence bond matrix lies below both diagonal entries. The steady state of a cycle of binding, reaction and release is the kernel of a small matrix, and the condition for a rate-limiting step is an inequality.

**Links.** Uses Q4, Q5 and B1. B6 has the kinetics and mechanisms, B18 the engineering and B17 the design of new enzymes; I4 has the metal sites and O19 the small catalysts for comparison. Q10 gives the potentials, Q12 the sampling and Q16 the tunnelling of hydrogen.

### Q16 Nuclear Quantum Effects

```yaml
code: Q16
title: Nuclear Quantum Effects
slug: nuclear-quantum-effects
shelf: Q
level: research
prereqs: [Q6]
math3: []
phys3: []
cas: [65, 67]
pages: 360
status: planned
state: 2026-12
```

**Why read it.** We draw nuclei as points. But a proton is so light that it spreads out, never rests, and can pass through a wall that it cannot climb. Heavy water boils higher and freezes higher than light water, although the forces are the same. In this volume you learn why, with a trick of Feynman's that turns one quantum particle into a necklace of classical ones.

**Milestone.** Your ring polymer program gives the energy of a harmonic oscillator at ħω = 10 kT. With one bead you get 0.10 ħω, with eight 0.424 and with 32 0.494, and the series goes to the exact 0.50005. Then you run a water model with light and heavy hydrogen, and find the sign and the size of the change in structure and in diffusion.

**Chapters.** 1 The Restless Proton: how large is a hydrogen nucleus in a molecule? Zero-point motion is worth many kT and shows in every heat of reaction; 2 Heavy Water: which properties of water change when you double the mass? A table of measured facts that a classical liquid cannot explain; 3 Feynman's Necklace: how can a quantum particle look like a ring of beads? The path integral at a temperature; 4 Making It Run: how do you move stiff springs and soft forces together? Normal modes, thermostats and fewer beads; 5 What a Ring Can Tell: how do you get energy, momentum and isotope ratios from beads? Estimators, good and noisy; 6 Isotopes in Balance: why does heavy hydrogen collect in one place? Fractionation, from laboratory to climate record; 7 Tunnelling: when does the wall stop to matter? The crossover temperature and the instanton; 8 Isotopes in Motion: how large can a kinetic isotope effect be? About seven from zero-point energy, more from tunnelling; 9 Real Time: what do rings say about motion? Ring polymer and centroid dynamics, where they are exact and where they fail; 10 Water, at Last: do two quantum effects cancel? The bond stretches and the bend loosens; 11 Extreme Lightness: what do muonium, solid hydrogen and hydrides under pressure teach? Nuclei that melt their own crystal; 12 Exchange: what if nuclei are identical? Helium, ortho and para hydrogen, and permutations of rings.

**Figures.** (1) three views of a proton in water: the glass, the cloud, the ring; (2) an interactive necklace: choose mass, temperature and number of beads; (3) a graph of the oscillator energy against bead number with the exact line; (4) the crossover from over the barrier to through it, on an Arrhenius graph; (5) an instanton path drawn on the surface of a proton transfer; (6) a graph of g(r) of oxygen and hydrogen with classical and quantum nuclei; (7) a cage of hydrogen around lanthanum in 3D, distorted for classical nuclei and symmetric for quantum ones; (8) a scale of masses from muonium at 0.11 to muonic helium at 4.1 units.

**Experiments.** "Kinetic Isotope Effects for the Reactions of Muonic Helium and Muonium with H₂" (Fleming and others, *Science* 331, 448, 2011) stretches the mass of hydrogen by a factor of 36. In "Methylhydroxycarbene: Tunneling Control of a Chemical Reaction" (Schreiner and others, *Science* 332, 1300, 2011) a cold molecule takes the narrow wall and not the low one. Wild and others (*Nature* 615, 425, 2023) measured tunnelling in the slow reaction H₂ + D⁻. You use published data on densities, diffusion and melting of H₂O, D₂O and T₂O, and the isotope ratios of rain from the network GNIP.

**Simulations.** `ring-oscillator`: exact and sampled energies for P beads; check: 0.4241 for P = 8 and 0.4941 for P = 32 at ħω = 10 kT, in units of ħω. `double-well`: quantum density from beads against a grid solution; check: the two densities agree within the noise. `crossover`: the temperature where tunnelling takes over; check: 229 K for a barrier frequency of 1,000 cm⁻¹. `isotope-ratio`: rates for C-H and C-D from zero-point energies; check: about 6.9 at 298 K for a difference of 400 cm⁻¹.

**Recent research.** Learned potentials made quantum nuclei affordable. Stolte, Daru, Forbert, Behler and Marx (*Journal of Physical Chemistry Letters* 15, 12144, 2024) ran water at coupled cluster quality and find that light and heavy water differ in structure by about a thousandth of an ångström only, while the dynamics change strongly. Shiga and others (arXiv 2509.19765, 2025) reach the measured heat capacity of water with 128 beads and a hybrid functional. In the solid state Errea and others (*Nature* 578, 66, 2020) find that zero-point motion holds the symmetric cage of the superconductor LaH₁₀ together at pressures where classical nuclei would distort it. Open problems: real-time quantum dynamics in liquids, where every affordable method is an approximation; and tunnelling in enzymes, where groups still disagree on the share of protein motion.

**Sources.** T. E. Markland and M. Ceriotti, "Nuclear quantum effects enter the mainstream", *Nature Reviews Chemistry* 2, 0109 (2018); M. Ceriotti and others, "Nuclear Quantum Effects in Water and Aqueous Systems", *Chemical Reviews* 116, 7529 (2016); R. P. Feynman and A. R. Hibbs, *Quantum Mechanics and Path Integrals* (1965, Dover edition 2010); M. E. Tuckerman, *Statistical Mechanics: Theory and Molecular Simulation* (Oxford University Press, 2nd edition 2023).

**Lean.** The product formula of Trotter for matrices is the theorem on which the necklace hangs, and Lean can check it for finite dimension with an error of order 1/P². For the oscillator the energy of P beads is a finite sum with a closed form, and its limit is (ħω/2) coth(ħω/2kT), a clean exercise. The Feynman-Kac formula for a real potential needs Brownian motion on path space, which has only young support.

**Links.** Uses Q5 and Q6; math3:P6 has the path measure and physics3:Q3 the path integral in quantum mechanics. O3 is the home of kinetic isotope effects and E10 of isotopes in nature. P20 needs proton tunnelling, P23 the quantum side of water, P22 cold collisions, B6 hydrogen transfer in enzymes, and X6 the hydrides under pressure.

## Concept homes

Chapter numbers are those of this file. Some neighbours live elsewhere: Franck-Condon factors and selection rules in P5, the Jablonski diagram in P9, Marcus theory in P12, the Woodward-Hoffmann rules in O7, ligand field theory in I6 and the use of kinetic isotope effects as evidence in O3.

| Concept | Home (volume, chapter) | Recalled in |
| --- | --- | --- |
| Why an atom is stable | Q1, 1 | P1 |
| Zero-point energy of a bond | Q1, 4 | P5, O3, Q16 |
| Atomic orbitals of hydrogen | Q1, 5 | P1, I2, Q13 |
| Pauli principle and antisymmetry | Q1, 6 | P1, Q7, Q11 |
| Variational principle | Q1, 7 | Q3, Q11 |
| Perturbation theory | Q1, 9 | P5, Q3, Q7 |
| Why a chemical bond lowers the energy | Q1, 10 | P1, I2 |
| Hückel theory | Q1, 12 | O7, M9 |
| Hartree-Fock method | Q1, 13 | Q2, Q3, Q4 |
| Correlation energy | Q1, 14 | Q3, Q4, Q9 |
| Basis sets | Q2, 3 | Q3, Q4, Q14 |
| Geometry optimization | Q2, 4 | F9, Q10 |
| Search for a transition state | Q2, 5 | O3, Q6, Q15 |
| Conformer search | Q2, 7 | A2, B5 |
| Continuum models of a solvent | Q2, 8 | O3, Q15 |
| Atomic charges as a choice | Q2, 12 | F9, Q7 |
| Second quantization | Q3, 2 | Q9, Q11 |
| Size consistency | Q3, 5 | Q7, Q14 |
| Coupled cluster and the (T) term | Q3, 7 and 8 | Q8, Q9, Q14 |
| Basis set limit and the cusp | Q3, 9 | Q14 |
| Hohenberg-Kohn theorem | Q4, 1 | M20, Q14 |
| Kohn-Sham equations | Q4, 3 | M20, T25, Q8, Q10 |
| Ladder of functionals | Q4, 5 to 9 | Q14, M20 |
| Self-interaction and fractional charge | Q4, 10 | Q8, M20 |
| Periodic boundaries | Q5, 1 | P23, Q10 |
| Force fields | Q5, 2 | B7, Q10, Q15 |
| Molecular dynamics with the Verlet step | Q5, 3 | Q6, Q10, Q16 |
| Metropolis Monte Carlo | Q5, 4 | Q12, Q16 |
| Ewald sum | Q5, 6 | P25, Q10 |
| Radial distribution function from a simulation (home P6, 11) | Q5, 7 | P23, Q16 |
| Block averages and sampling error | Q5, 10 | Q12 |
| Born-Oppenheimer step | Q6, 1 | Q8, Q16 |
| Friction and recrossing (Kramers) | Q6, 4 | P20, Q12 |
| RRKM theory | Q6, 5 | P20, E5 |
| Tunnelling corrections to a rate | Q6, 6 | O3, B6, Q16 |
| Conical intersections, first contact | P9, 9 | Q6 (calculation, 8), P14, P24, Q8 |
| Surface hopping | Q6, 10 | P24, Q8 |
| Polarization and dispersion | Q7, 3 and 4 | P8, O12, Q4 |
| Nature of the hydrogen bond | Q7, 7 | B7, O12, P23 |
| Prediction of crystal structures | Q7, 11 | A6, X3 |
| Time-dependent density functional theory | Q8, 4 | P21, M9 |
| Exciton model of stacked dyes | Q8, 11 | M9, P21 |
| Static correlation and active spaces | Q9, 1 and 3 | Q8, Q11, I9 |
| Matrix product states in chemistry | Q9, 4 | Q11, I14 |
| Equivariant networks for forces | Q10, 5 | F10, X3 |
| Foundation models of atoms | Q10, 8 | X2, X3, Q12, Q15 |
| Map from electrons to qubits | Q11, 2 | X9 |
| Phase estimation of an energy | Q11, 5 | X9 |
| Free energy perturbation | Q12, 2 | B16, Q15 |
| Metadynamics | Q12, 7 | Q15, B23 |
| Committor | Q12, 8 | P18, B23 |
| Relativistic contraction and expansion | Q13, 3 | I2, I8, I12 |
| Effective core potentials | Q13, 6 | Q2, I8 |
| Ledger of a bond energy | Q14, 2 | P18, T9 |
| Active Thermochemical Tables | Q14, 7 | P18, E5 |
| QM/MM embedding | Q15, 3 | B6, B18 |
| Path integrals and ring polymers | Q16, 3 | P23, X6, Q6 |

## Proposed changes

None open. Two proposals are in the catalogue now: Q8 requires Q4, whose Kohn-Sham equations carry time-dependent density functional theory, and Q6 requires Q5 for its trajectories and ring polymers.
