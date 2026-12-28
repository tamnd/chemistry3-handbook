# Shelf P: Physical chemistry

A candle, a rusting nail and a glass of salt water ask the same four questions. What is it made of? Will it change? How far does the change go? How fast? This shelf answers them with numbers. It starts at the first day of a university course and it ends at the open problems of December 2026: a cavity that may or may not change a reaction, molecules that react at a few hundred nanokelvin, and a second critical point that water may hide below its freezing temperature.

The shelf has three steps. Volumes P1 and P2 are General Chemistry, and every university reader of the project starts there. They need school chemistry (S18) and, for P2, the first volume of calculus. Volumes P3 to P10 are the undergraduate course of physical chemistry: energy (P3), rate (P4), light (P5, P9), the count of molecular states that joins the two worlds (P6), charge (P7), surfaces (P8) and the nucleus (P10). Volumes P11 to P19 are for graduate readers, who take real data and rebuild the published result. Volumes P20 to P26 stand at the edge of research. Each one says which results have been repeated, which are in dispute, and which failed.

One figure form returns in all volumes: the three views. You see the thing in the glass, you see what the particles do, and you see what the symbols say. Most of the hard moments in physical chemistry are a silent jump between two of these views, so the figure makes the jump slowly.

The borders are these. Quantum chemistry and its computer methods are shelf Q, and P5 borrows orbitals and energy levels from Q1. Measurement for analysis, such as titration, chromatography and NMR for structures, is shelf A, while P15 explains why the spins behave as they do. Catalysts for industry are shelf T, but the electron transfer and the surface science below them are here (P12, P13). The chemistry of materials is shelf M, and the air, the sea and the rocks are shelf E.

The shelf links to its siblings and does not repeat them. Physics 3.0 has the general laws of heat (`physics3:T1`, `physics3:T2`), Maxwell's equations, lasers as devices (`physics3:E6`) and nuclear structure (`physics3:H1`). Math 3.0 has the calculus, the linear algebra, the differential equations and the stochastic processes. When a volume needs a theorem from there, it states the theorem, shows what it means for a beaker, and gives the link.

The home laboratory is part of the shelf from P1 to P10. It uses kitchen and pharmacy materials only, a phone, a kitchen scale and a battery of at most 9 V. Work with more hazard is marked "in a supervised laboratory". The best known home experiment here is the vitamin C clock of P2, because its published data, its model and its simulation fit on one kitchen table.

Lean checks the mathematics of the shelf and never the chemistry. The strongest case is P17: by December 2026 several public Lean projects cover the theory of reaction networks, and the volume shows a reader how to judge them.

## Summary

| Code | Title | Level | Year or grades | Prerequisites | Pages | Milestone |
|---|---|---|---|---|---|---|
| P1 | General Chemistry: The Structure of Matter | undergraduate | 1 | S18 | 808 | Count atoms with a battery and a clock, and predict 40 molecular shapes |
| P2 | General Chemistry: Reactions and Energy | undergraduate | 1 | P1 | 853 | Measure a rate law in the kitchen and predict a clock reaction |
| P3 | Chemical Thermodynamics | undergraduate | 2 | P2, F1 | 772 | Compute an equilibrium constant from calorimeter data |
| P4 | Chemical Kinetics | undergraduate | 2 | P2, F1 | 751 | Take a mechanism from a rate law, and an activation energy from 1921 data |
| P5 | Molecular Spectroscopy | undergraduate | 3 | Q1, F7 | 682 | Read the bond length of HCl from its infrared lines |
| P6 | Statistical Thermodynamics | undergraduate | 3 | P3, Q1 | 671 | Compute an equilibrium constant from spectra alone |
| P7 | Electrochemistry | undergraduate | 3 | P3, P4 | 653 | Predict the voltage of a cell to a millivolt |
| P8 | Surface and Colloid Chemistry | undergraduate | 4 | P7 | 668 | Measure the surface area of a powder from gas uptake |
| P9 | Photochemistry | undergraduate | 4 | P4, P5 | 400 | Count photons and state a quantum yield with its error |
| P10 | Nuclear and Radiochemistry | undergraduate | 4 | P4, A1 | 400 | Date a sample and defend the uncertainty |
| P11 | Solutions, Electrolytes and Ionic Liquids | graduate | graduate | P6, P7 | 420 | Predict activity coefficients of brines and state where theory fails |
| P12 | Electrode Kinetics and Electrochemical Methods | graduate | graduate | P7 | 450 | Fit a voltammogram and defend the rate constant |
| P13 | Surface Science | graduate | graduate | P5, P8 | 420 | Rebuild CO oxidation on platinum from site-resolved rates |
| P14 | Chemical Reaction Dynamics | graduate | graduate | P5, P6 | 440 | Compute the H + H₂ rate from a potential surface |
| P15 | Magnetic Resonance | graduate | graduate | P5, A2 | 480 | Simulate a two-dimensional spectrum from the spin Hamiltonian |
| P16 | Laser and Ultrafast Spectroscopy | graduate | graduate | P5 | 440 | Recover couplings from a two-dimensional spectrum |
| P17 | Reaction Networks and Stochastic Chemistry | graduate | graduate | P6 | 440 | Prove the deficiency zero theorem and test it by simulation |
| P18 | Phase Equilibria, Calorimetry and Applied Thermodynamics | graduate | graduate | P6 | 440 | Compute a phase diagram from one Gibbs energy model |
| P19 | Photophysics and Radiation Chemistry | graduate | graduate | P9, P10 | 400 | Follow one deposit of energy from 1 fs to 1 µs |
| P20 | Electron Transfer and Proton-Coupled Electron Transfer | research | research | P12, Q6 | 380 | Reproduce an inverted region for coupled transfer |
| P21 | Polariton Chemistry | research | research | P16, Q8 | 360 | Judge a claimed cavity effect with a written protocol |
| P22 | Cold and Controlled Chemistry | research | research | P14, Q3 | 380 | Predict a loss rate of ultracold KRb from universal theory |
| P23 | Water, Ice and Aqueous Interfaces | research | research | P11, P13, Q5 | 380 | Weigh the evidence for a second critical point |
| P24 | Watching Reactions as They Happen | research | research | P14, P16 | 380 | Turn a diffraction movie into bond lengths against time |
| P25 | The Electrochemical Interface | research | research | P12, P13, Q5 | 400 | Compute the capacitance of a metal and water interface |
| P26 | Frontiers of Magnetic Resonance | research | research | P15 | 380 | Reproduce an enhanced signal and count the spins |

## Undergraduate

### P1 General Chemistry: The Structure of Matter

```yaml
code: P1
title: "General Chemistry: The Structure of Matter"
slug: general-chemistry-the-structure-of-matter
shelf: P
level: undergraduate
year: 1
prereqs: [S18]
math3: []
phys3: []
cas: [65, 78]
pages: 808
status: planned
```

**Why read it.** You will learn to look at a formula and see a shape, and to look at a shape and predict what the substance does in your hand. You start with a fair doubt: nobody has seen an atom with their eyes, so why believe in them? By the last page you have counted atoms yourself with a battery, a clock and a small tube. This is the first university volume of the whole project, and all the others stand on it.

**Milestone.** You obtain the Avogadro constant at your kitchen table within 10 percent of 6.022 × 10²³ per mole, from the hydrogen that a 9 V battery releases, and you write down where the 10 percent comes from. Then you take 40 small molecules, predict the shape and the polarity of each from its electron count, and compare your answers with measured gas-phase data: water 104.5°, ammonia 107°, methane 109.5°.

**Chapters.** 1 Who Has Seen an Atom?: what evidence would convince a sceptic, from Dalton's whole-number ratios to the counts of Jean Perrin in 1908 and a scanning tunnelling image; 2 Counting by Weighing: how can a scale count things that are too small to see, and how the mole turns grams into numbers of particles; 3 Who Runs Out First?: which ingredient stops a reaction, shown with baking soda and citric acid, so that you can predict a yield; 4 What Is Inside?: how a glowing tube, an oil drop and a gold foil opened the atom, and why isotopes make atomic masses that are not whole numbers; 5 The Bar Code of Light: why hydrogen glows in four visible lines and not in all colours, which leads to energy levels; 6 An Electron Is Not a Planet: what an orbital is, what its picture shows and what it hides, and how four quantum numbers label it; 7 Why Does the Table Have This Shape?: why rows of 2, 8, 8 and 18 appear, read from real photoelectron spectra; 8 Pull and Shield: why sodium gives an electron away and fluorine holds on, so that one idea, effective nuclear charge, explains size, ionization energy and electronegativity; 9 Give, Share or Pool: what holds salt, water and copper together, three corners of one triangle; 10 Dots That Predict: how Lewis structures, formal charge and resonance tell you where electrons are, and the molecules for which they fail; 11 Why Is Water Bent?: how electron pairs that keep apart give shape, and how shape gives polarity; 12 The Magnet and the Liquid Oxygen: which picture of the bond survives this test, hybrid orbitals or molecular orbitals, and when each one is the right tool; 13 The Crowd in the Box: how the motion of particles makes pressure and temperature, where the ideal gas law comes from, and where real gases leave it; 14 Sticky Molecules: why ethanol boils at 78 °C and dimethyl ether at −24 °C with the same atoms, and how dispersion, dipoles and hydrogen bonds build liquids, ice, metals and salts.

**Figures.** (1) A three views figure of melting ice: the glass, the molecules, the equation H₂O(s) → H₂O(l), the key for the whole series; (2) a time line of the evidence for atoms, 1803 to 1990; (3) an apparatus drawing of the battery lab with tube, graphite electrodes and clock; (4) Perrin's graph of grain number against height; (5) the visible hydrogen spectrum above an energy level diagram, with each line joined to its jump; (6) an interactive 3D orbital viewer that shows cloud, boundary surface and radial graph of the same function; (7) photoelectron spectra of the elements from hydrogen to argon stacked as a mountain range; (8) a periodic table as a relief map, with height for the first ionization energy; (9) a bonding triangle with 30 real substances placed in it; (10) balloon models beside electron-pair drawings for two to six pairs; (11) the molecular orbital diagrams of N₂ and O₂ side by side; (12) an openly licensed photograph of liquid oxygen held between the poles of a magnet; (13) a graph of boiling point against row for the hydrides of groups 14 to 17, with water far above its line; (14) an atom-scale drawing of ice.

**Experiments.** *Home, count atoms.* Electrolyse a solution of washing soda between two pencil graphites with a 9 V battery and a multimeter, collect a few cubic centimetres of hydrogen in a small upside-down tube, and combine current, time and gas volume into the Avogadro constant (window open, no flame, tube emptied outside). *Home, who runs out first.* Give a fixed mass of baking soda to rising amounts of citric acid in water, record the mass lost as carbon dioxide on a 0.01 g scale, and find the kink in the graph. *Home, three short ones.* A spectroscope from a compact disc, balloon models with measured angles, and a closed syringe loaded with books for Boyle's law. *Supervised laboratory.* Flame colours of salts, and liquid oxygen at a magnet as a demonstration. *Real data.* The X-ray lines of Henry Moseley (*Philosophical Magazine* 1913 and 1914), the NIST Atomic Spectra Database, and the measured geometries of the NIST Computational Chemistry Comparison and Benchmark Database.

**Simulations.** `electron-pairs`: lets two to six points repel each other on a sphere until they rest; check: 180°, 120°, 109.47°, then the trigonal bipyramid and the octahedron. `hydrogen-orbitals`: computes and samples the electron cloud of hydrogen; check: energy −13.6 eV and most probable distance 52.9 pm in the ground state. `gas-box`: moves hard spheres in a box and measures the push on the walls; check: pV = nRT within 1 percent for a dilute gas. `isotope-pattern`: combines natural isotopes into a mass spectrum; check: the peaks of Cl₂ at 70, 72 and 74 in the ratio 57 to 37 to 6. `battery-mole`: repeats your home measurement 10,000 times with random reading errors; check: the spread agrees with the error that you computed by hand.

**Misconceptions.** *Atoms want a full shell.* Interviews collected by Keith Taber show that many students treat the octet as a wish; the energy needed to pull an electron from sodium, 496 kJ/mol, settles it, because the electron never leaves for free. *A bond stores energy that comes out when it breaks.* Breaking always costs energy, and the 436 kJ/mol of H₂ is a measured cost. *Salt is made of NaCl molecules.* The crystal drawing has six equal neighbours around each ion. *Lewis structures are shapes.* The study "Lost in Lewis Structures" reports that students have trouble with the drawing, and that many do not connect it with the reasons for learning it; Chapter 11 goes from the drawing to the shape. *Hybrid orbitals are things that a molecule has.* They are a choice of description, and the photoelectron spectrum of methane, with two valence levels and not one, makes the point.

**Sources.** Peter Atkins, Loretta Jones and Leroy Laverman, *Chemical Principles: The Quest for Insight*, W. H. Freeman, 7th edition, 2016. Paul Flowers, Klaus Theopold, Richard Langley and William R. Robinson, *Chemistry 2e*, OpenStax, 2019, open text. Jean Perrin, *Les Atomes*, Félix Alcan, 1913. Melanie M. Cooper, Nathaniel Grove, Sonia M. Underwood and Michael W. Klymkowsky, "Lost in Lewis Structures: An Investigation of Student Difficulties in Developing Representational Competence", *Journal of Chemical Education* 87, 869, 2010.

**Lean.** Three small statements fit a first reader. The number of states in shell n, the sum of 2(2l + 1) for l from 0 to n − 1, is 2n². The largest possible extent of a reaction is the smallest ratio of amount to coefficient, which is the whole theory of the limiting reagent. Four unit vectors with zero sum and equal angles have the cosine −1/3. Mathlib has all that is needed for these. What Lean cannot reach is the chemistry around them: that electron pairs keep apart, or that oxygen has two single electrons, is a matter for the magnet.

**Links.** Needs S18. Points to `physics3:Q1` for more on orbitals. Opens P2, F7 (symmetry of the shapes) and O1 (the shapes of carbon). Orbitals return in Q1, forces between molecules in Q7, crystals in M2, isotope patterns in A5.

### P2 General Chemistry: Reactions and Energy

```yaml
code: P2
title: "General Chemistry: Reactions and Energy"
slug: general-chemistry-reactions-and-energy
shelf: P
level: undergraduate
year: 1
prereqs: [P1]
math3: [math3:N1]
phys3: []
cas: [65, 68, 69]
pages: 853
status: planned
```

**Why read it.** You will be able to answer the three questions that every reaction asks: will it go, how far, and how fast? These are different questions: a diamond has every reason to become graphite and does not hurry. The heart of the volume is Chapter 6, "How Fast?", the sample chapter of the whole project. In it you make a glass of clear liquid turn dark blue at a moment that you predicted.

**Milestone.** You measure the order of a reaction with vitamin C, iodine tincture, 3 percent hydrogen peroxide, starch and a phone clock, and you predict the switching time of a new mixture within 15 percent before you pour it. Your model is the one that Kerr, Thomson and Smith published in 2019, and you test it on their numbers as well: when they raised the vitamin C four times, from 0.0016 to 0.0065 mol/L, the mean time rose from 46 s to 227 s. You also compute the voltage of a zinc and copper cell, 1.10 V.

**Chapters.** 1 What Does an Equation Promise?: which things are conserved when everything seems to change, and how balancing turns into bookkeeping of atoms and charge; 2 A Kitchen of Solutions: how do you measure an amount in a liquid, and which pairs of ions fall out as a solid; 3 Where Does the Heat Come From?: why a cold pack cools and a hand warmer warms, answered with enthalpy, Hess's law and a coffee cup; 4 Why Does Anything Happen?: why ice melts in your hand although melting takes in heat, which leads to entropy and to the Gibbs energy; 5 How Far?: why so many reactions stop halfway, and how one number, K, foretells the mixture from either side; 6 How Fast?: why does a mixture wait and then turn blue in a second, answered in five steps (what a rate is, what the clock measures, how an order is found, why warm is faster, what a mechanism is) with your own data and published data on one page; 7 The Way Over the Hill: what a catalyst changes and what it cannot change, from yeast to the exhaust pipe; 8 Give a Proton, Take a Proton: what an acid does to water, why pH is a logarithm, and why vinegar is weak and can still be concentrated; 9 The Mixture That Refuses to Change: how a buffer holds its pH, and what your blood does with the carbon dioxide of a run; 10 When Does a Stone Dissolve?: why limestone caves grow and how solubility products and complexes decide it; 11 Who Takes the Electron?: how oxidation numbers follow electrons, and how a wire between two half-reactions makes a battery; 12 Rust, Silver and Aluminium: how current forces a reaction uphill, why iron rusts under a drop, and what electrolysis costs; 13 One Glass of Sea Water: what happens to a shell when more carbon dioxide enters the sea, a last problem that uses the whole volume and opens P3, P4 and E2.

**Figures.** (1) Three views of the vitamin C clock: a strip of photographs with times, the particles before and after the switch, the two equations; (2) a graph of concentration against time for iodine, iodide and vitamin C from the model, with the switch marked; (3) the published switching times of 2019 against vitamin C and against total iodine, with room for your own points; (4) an apparatus drawing of the home clock lab with volumes; (5) an energy profile with and without a catalyst, drawn to scale for hydrogen peroxide; (6) an Arrhenius graph of the 1921 measurements for dinitrogen pentoxide; (7) an interactive figure where two molecules meet with a chosen energy and angle; (8) an atom-scale drawing of a proton that moves along water molecules; (9) a ladder of pH with 20 things from the home; (10) a bar chart of the species in a buffer before and after acid; (11) curved arrows for ethanoic acid with hydroxide; (12) a cut through a zinc and copper cell with electrons in the wire and ions in the bridge; (13) a "how far, how fast" chart with 25 reactions placed by K and half-life.

**Experiments.** *Home, the signature lab: the vitamin C clock.* Kit: one 1,000 mg vitamin C tablet, iodine tincture used in drops, 3 percent hydrogen peroxide, a spoon of starch paste, measuring syringes, two glasses, a phone. Change one amount at a time, record 15 runs, plot, find the order, then repeat with warm and cold water and find an activation energy. Iodine stains, so wear gloves, and vitamin C removes the stains. *Home, four short ones:* a coffee cup calorimeter (citric acid with baking soda cools, yeast in peroxide warms); a pH ladder of red cabbage in 12 cups; a buffer duel, where you count drops of vinegar into water and into baking soda solution; a coin battery with vinegar-soaked paper. *Supervised laboratory:* the titration of vinegar. *Real data.* The switching times of Kerr, Thomson and Smith (Dryad, doi 10.5061/dryad.68q4hf7); the first-order decay of N₂O₅ measured by Farrington Daniels and Elmer Johnston (*Journal of the American Chemical Society* 1921), with k from 7.9 × 10⁻⁷ s⁻¹ at 0 °C to 4.9 × 10⁻³ s⁻¹ at 65 °C.

**Simulations.** `vitamin-c-clock`: integrates the slow and the fast step and finds the switch; check: the published formula t = (c₀ − b₀)/(k₀m₀²) within 1 percent when the fast step is fast, and the 2019 data for k₀ near 0.57 L mol⁻¹ s⁻¹. `one-by-one`: runs the same clock with single molecules and random events; check: the mean of many runs meets the smooth curve as the number of molecules grows. `arrhenius-1921`: fits the N₂O₅ data; check: an activation energy near 103 kJ/mol. `ph-solver`: solves mass and charge balance for any mix of weak acids and bases; check: 0.10 mol/L ethanoic acid gives pH 2.88 at 25 °C when activity is neglected.

**Misconceptions.** *A reaction that gives out much heat is fast.* The review by Kinsey Bain and Marcy Towns (2016) reports this mixture of "how far" and "how fast"; figure 13 separates the two axes. *The rate stays the same until something runs out.* Students in the study of Gultekin Cakmakci (2010) held this, and the clock data against your first graph test it. *At equilibrium the reaction has stopped.* Isotope exchange shows marked atoms that move both ways. *Energy is stored in bonds and is set free when they break.* Melanie Cooper and Michael Klymkowsky (2013) trace this one to biology lessons, and Chapter 3 counts the bonds made as well as those broken. *Electrons swim through the salt bridge.* James Garnett and David Treagust (1992) documented it; ions carry the charge in the liquid.

**Sources.** Paul Flowers and co-authors, *Chemistry 2e*, OpenStax, 2019, open text. Stephen W. Wright, "The Vitamin C Clock Reaction", *Journal of Chemical Education* 79, 41, 2002. R. Kerr, W. M. Thomson and D. J. Smith, "Mathematical modelling of the vitamin C clock reaction", *Royal Society Open Science* 6, 181367, 2019, open access. Asia Alsaleh, David J. Smith and Sara Jabbari, "Mathematical modelling of the vitamin C clock reaction: a study of two kinetic regimes", *Royal Society Open Science* 12, 241340, 2025: the order in iodide falls from two to one at moderate peroxide, so your kitchen may disagree with the 2019 model for a good reason. Kinsey Bain and Marcy H. Towns, "A review of research on the teaching and learning of chemical kinetics", *Chemistry Education Research and Practice* 17, 246, 2016.

**Lean.** The "How Fast?" chapter has a Lean box: the only function with y′ = −ky and y(0) = y₀ is y₀e^(−kt), and its half-life does not depend on y₀. Mathlib has the uniqueness theorem for differential equations that this needs. Next come three more: the second-order law 1/y = 1/y₀ + kt, the claim that balancing an equation is finding the kernel of an integer matrix, and the claim that a weak acid in water has exactly one positive hydrogen ion concentration (one sign change in a cubic). That iodide is oxidized in the slow step is a matter for experiments.

**Links.** Needs P1 and `math3:N1`. Opens P3 (how far, with full thermodynamics), P4 (how fast, with full mechanisms), Q1, I1, O2, A1 (titration), B1, E2, T1 and F14. The clock returns in P4 and P17; `math3:N4` has the theory of its equations.

### P3 Chemical Thermodynamics

```yaml
code: P3
title: Chemical Thermodynamics
slug: chemical-thermodynamics
shelf: P
level: undergraduate
year: 2
prereqs: [P2, F1]
math3: [math3:N2]
phys3: [physics3:T1]
cas: [68, 69]
pages: 772
status: planned
```

**Why read it.** You will be able to say, without mixing anything, whether a reaction can go, and how much product it can give at any temperature and pressure. Four laws, a calorimeter and a table are enough for that. This volume brings in each letter only when a question needs it, and it says which experiment measures it.

**Milestone.** You start with heat capacities and heats of combustion, and you end with the equilibrium of ammonia at 450 °C and 100 atm. From the tables of NIST-JANAF, with one part of nitrogen to three parts of hydrogen, you calculate 16.2 percent ammonia for ideal gases and 16.9 percent for real gases with the equation of Peng and Robinson. Alfred Larson and R. L. Dodge measured 16.35 percent (*Journal of the American Chemical Society* 45, 2918, 1923) with a gas of 76.2 percent hydrogen, 23.5 percent nitrogen and 0.3 percent argon; for that gas the two calculations give 16.1 and 16.7. So the ideal answer is near the measured one because two errors partly cancel: the gases are not ideal, and the table value for the enthalpy of formation of ammonia is uncertain by 0.35 kJ/mol. You show how large each error is, and then you use the 28 measured points to find a better value for the enthalpy.

**Chapters.** 1 What Does a Thermometer Tell You?: what must be equal when two bodies stop changing, and which quantities forget the path; 2 Where Did the Energy Go?: how heat and work share one account book; 3 The Heat Tables: how a bomb calorimeter and Hess's law give the heat of a reaction that nobody can run cleanly, and how the answer moves with temperature; 4 The One-Way Street: why hot coffee never warms itself, from Carnot's engine to a definition of entropy that you can measure; 5 Down to Zero: how to add up entropy from 0 K, and why ice keeps 3.4 J/(K mol) too much, a puzzle that P6 solves; 6 Two Energies for Chemists: why a beaker on a bench follows the Gibbs energy and a sealed vessel the Helmholtz energy; 7 What Pushes Matter?: why sugar spreads, water evaporates and ions cross a wall, all with the chemical potential; 8 Gases That Do Not Behave: how fugacity repairs the ideal law, tested on carbon dioxide near its critical point; 9 Ice, Water, Steam: which slope each line of a phase diagram has, and how the phase rule counts your freedom; 10 The Mixing Problem: when does a mixture obey Raoult, when Henry, and what activity repairs; 11 Salt on the Road: why solutes lower the freezing point and raise the osmotic pressure, and what this does to a carrot; 12 The Balance Point: where a reaction stops, from the slope of the Gibbs energy against extent; 13 Heat It or Squeeze It?: how K moves with temperature and why pressure moves the mixture and not K, with ammonia worked to the end; 14 One Reaction Pulls Another: how smelters and living cells drive uphill reactions, which opens P7, T2 and B2.

**Figures.** (1) Three views of a cold pack: the bag with frost, the ions and the water, the signs of ΔH and TΔS; (2) an apparatus drawing of a bomb calorimeter with a real temperature trace; (3) the measured heat capacity of ice from 15 to 273 K and the area that is entropy; (4) an interactive tangent that turns U(S) into the other energies; (5) a 3D surface p, V, T for carbon dioxide with the critical point; (6) phase diagrams of water, carbon dioxide and sulfur on one scale; (7) the valley of the Gibbs energy against extent of reaction, with the minimum moving as you turn a temperature knob; (8) the phase diagram of salt water with its lowest melting point at −21.1 °C; (9) an atom-scale drawing of osmosis through a wall; (10) ammonia percentage against pressure at five temperatures, data and calculation; (11) an Ellingham diagram with the metals of the ancient world.

**Experiments.** *Home.* Melt weighed ice in warm water and find the heat of fusion (334 J/g) with a foam cup; freeze salt water of five strengths and plot the freezing point; soak carrot sticks in sugar water and find the strength at which they keep their mass; boil lukewarm water in a closed syringe by pulling the plunger. *Real data.* The heat capacity of ice by Giauque and Stout (*Journal of the American Chemical Society* 1936); Larson and Dodge, "The Ammonia Equilibrium" (same journal, 1923); the NIST Chemistry WebBook for fluids and gases.

**Simulations.** `third-law`: integrates measured heat capacities and phase changes; check: 188.8 J/(K mol) for water vapour from spectra against 185.4 from the calorimeter, so the gap of ice appears. `gibbs-valley`: finds the minimum of G along the reaction; check: the same extent as the root of the equation for K. `real-gas`: solves the van der Waals and the Peng-Robinson equation with equal-area steps; check: the critical point of van der Waals at pV/(nRT) = 3/8. `ammonia-map`: computes the ammonia fraction over temperature and pressure; check: the 1923 table within one percentage point at 450 °C and 100 atm. `freezing-salt`: predicts the freezing curve; check: 1.86 K kg/mol for a dilute solute in water.

**Misconceptions.** *Entropy is disorder.* A tidy crystal can form while the entropy of the room rises; counting energy spread over states replaces the word. *A reaction with positive ΔH cannot go by itself.* The cold pack does. *Pressure changes K.* Pressure changes the mixture; K of ideal gases depends on temperature only, and the ammonia table shows both facts. *Le Chatelier's rule never fails.* Adding an inert gas at constant pressure or at constant volume gives different results; Q against K settles each case.

**Sources.** Peter Atkins, Julio de Paula and James Keeler, *Atkins' Physical Chemistry*, Oxford University Press, 12th edition, 2022. Kenneth Denbigh, *The Principles of Chemical Equilibrium*, Cambridge University Press, 4th edition, 1981. J. Willard Gibbs, "On the Equilibrium of Heterogeneous Substances", *Transactions of the Connecticut Academy of Arts and Sciences*, 1875 to 1878.

**Lean.** Good first targets: the Maxwell relations as the equality of mixed second derivatives; the Gibbs-Duhem relation from Euler's theorem on homogeneous functions; and the statement that the Gibbs energy of an ideal reaction mixture is strictly convex in the extent, so that the equilibrium is unique. The Legendre transform of a convex function has some support in Mathlib, and the volume uses `math3:C17` for it. The phase rule is a count of equations and unknowns, and it holds only under a rank condition that a formal proof forces you to write down. The second law itself enters as an axiom.

**Links.** Needs P2, F1, `math3:N2` and `physics3:T1`. Opens P6 (why the tables have these numbers), P7, A4, O12, B2, B7, B10, M1, M2, E4, E6, T2 and T3; the calculation of whole phase diagrams is in P18, and activity in strong brines in P11.

### P4 Chemical Kinetics

```yaml
code: P4
title: Chemical Kinetics
slug: chemical-kinetics
shelf: P
level: undergraduate
year: 2
prereqs: [P2, F1]
math3: [math3:N4]
phys3: []
cas: [67]
pages: 751
status: planned
```

**Why read it.** Thermodynamics says that the paper in your hand should burn. Kinetics says why you can read it. You will learn to take a table of concentrations and times and find in it the steps that molecules take, and you will learn the hard lesson of the subject: a rate law can kill a mechanism, but it can never prove one.

**Milestone.** You solve three historic cases from their numbers. From the 1921 data for N₂O₅ you obtain an activation energy near 103 kJ/mol. From the strange rate law of hydrogen with bromine, measured by Max Bodenstein and Samuel Lind in 1907, you find a chain of radicals. From the way in which the rate constant of a one-molecule reaction falls at low pressure, you find the collisions that Lindemann proposed. In the last chapter you return to your kitchen clock of P2 and decide from your own data which of its two published regimes you are in.

**Chapters.** The plan in [../volumes/P4.md](../volumes/P4.md) has fifteen. 1 What Is a Rate?: how do you turn a colour, a pressure or a voltage into a speed, and why the same reaction has one rate and many slopes; 2 The Shape of a Fading Line: which curves belong to order zero, one and two, and why half-life tells them apart; 3 Honest Fits: how sure is a rate constant; 4 One Step or Many?: what an elementary step is, how steps add up, and why forward and backward rates must meet at equilibrium; 5 Why Warm Is Fast: what Arrhenius saw in 1889, what an activation energy means, and why "ten degrees doubles the rate" holds only near one barrier; 6 The Ingredient That You Never See: how intermediates hide, and when the steady state and the fast first equilibrium are fair; 7 Counting Collisions: how often molecules meet, and why most meetings do nothing; 8 Over the Pass: how transition state theory computes a rate from the top of the hill, what its entropy means, and where its assumptions break, so that P14 can repair them; 9 A Molecule Alone: how a single molecule finds the energy to fall apart, from Lindemann to a first look at RRK; 10 Chains: how one radical makes thousands of molecules, how a chain ends, and why some chains branch and run away, which opens M1 and E5; 11 Helpers: how acids, metal ions and enzymes open another path; 12 In a Crowd: how a solvent cages, slows and shields, and what the speed limit of a reaction in water is; 13 Faster Than Mixing: how Manfred Eigen jumped the temperature and how Norrish and Porter used a flash, down to the 1.4 × 10¹¹ L/(mol s) of H⁺ with OH⁻; 14 Back and Forth: how a colour can come and go more than a hundred times while the Gibbs energy only falls; 15 The Clock Again: how two mechanisms fit one blue flash, and how a new experiment tells them apart.

**Figures.** (1) Three views of a decay: a cuvette that fades, dots that vanish at random, the exponential curve; (2) one set of data drawn as order zero, one and two, with residuals under each; (3) the N₂O₅ Arrhenius line with a confidence band; (4) an energy profile with two humps and the intermediate in the valley; (5) an interactive potential surface where you roll over the pass; (6) the distribution of collision energies at 300 K and 310 K with the tail above the barrier; (7) a chain drawn as a wheel, with start, turn and end; (8) the fall-off curve of a one-molecule reaction from published data; (9) a temperature jump trace with its relaxation time; (10) a logarithmic ruler of half-lives from femtoseconds to the age of the Earth; (11) a time line from Wilhelmy's sugar in 1850 to femtosecond lasers.

**Experiments.** *Home.* Time a fizzing vitamin tablet in water from 5 °C to 45 °C and find an apparent activation energy (not warmer, because water of 60 °C burns skin); follow yeast in hydrogen peroxide of 3 percent and less by the loss of mass on an open scale, so that no gas is collected, and find where more peroxide stops helping; run the vitamin C clock with little and with much peroxide and compare orders. *Real data.* Daniels and Johnston, "The Thermal Decomposition of Gaseous Nitrogen Pentoxide" (1921); Bodenstein and Lind (*Zeitschrift für physikalische Chemie* 1907); the IUPAC evaluation of gas reactions of the air (Atkinson and co-authors 2004); an open record of an oscillating reaction.

**Simulations.** `rate-fit`: fits raw concentrations with and without the straight-line trick; check: the hidden rate constant returns with a correct 95 percent interval in 95 of 100 synthetic sets. `mechanism-lab`: integrates any list of elementary steps, stiff ones too; check: atom totals constant to 10⁻¹⁰, and the published rate law of H₂ with Br₂ in the steady state. `falling-off`: solves the Lindemann scheme from low to high pressure; check: order two at one end and order one at the other. `t-jump`: relaxes a small push on A + B ⇌ C; check: 1/τ = k₁([A] + [B]) + k₋₁ at equilibrium concentrations. `cage`: random walkers that react on contact; check: Smoluchowski's constant 4πDR.

**Misconceptions.** *The coefficients of the equation are the orders.* N₂O₅ breaks this: 2 N₂O₅ → 4 NO₂ + O₂ has order one. *A catalyst lowers the barrier of the same path.* It opens a different path, and its energy profile has a different number of humps. *The slowest step is the one with the highest number in the table.* The highest point of the profile decides, not the largest single climb. *A mechanism that fits the rate law is proved.* Chapter 15 shows two that fit.

**Sources.** Michael J. Pilling and Paul W. Seakins, *Reaction Kinetics*, Oxford University Press, 1995. Jeffrey I. Steinfeld, Joseph S. Francisco and William L. Hase, *Chemical Kinetics and Dynamics*, Prentice Hall, 2nd edition, 1999. Henry Eyring, "The Activated Complex in Chemical Reactions", *Journal of Chemical Physics* 3, 107, 1935.

**Lean.** The integrated laws of order zero, one and two are unique solutions, and each is a short proof. Positive concentrations stay positive for any mass-action scheme, a statement that P17 takes up. The relaxation time formula is a linearization at a fixed point. The steady-state approximation needs more: it is a theorem about two time scales (Tikhonov's theorem), and in December 2026 we know of no complete chemical version in Mathlib, so the volume states its conditions by hand.

**Links.** Needs P2, F1 and `math3:N4`. Opens P7, P9, P10, Q6 (rates from quantum chemistry), I7, O3 (isotope effects), F15, M1, E5, E6 and T6. The full theory of reaction networks is P17, the dynamics of single collisions P14, and enzyme kinetics B6.

### P5 Molecular Spectroscopy

```yaml
code: P5
title: Molecular Spectroscopy
slug: molecular-spectroscopy
shelf: P
level: undergraduate
year: 3
prereqs: [Q1, F7]
math3: []
phys3: [physics3:E3]
cas: [73]
pages: 682
status: planned
```

**Why read it.** Nobody has a ruler for a molecule of carbon monoxide, yet its bond length is known to a thousandth of a picometre. The ruler is light. You will learn to read a spectrum the way that you read a page: where a line stands, how strong it is, how wide it is and what is missing. The same reading works for a gas cell in a teaching laboratory, for the air above a city and for a cloud between the stars.

**Milestone.** You take the infrared spectrum of hydrogen chloride and obtain from its lines the bond length, 127.5 pm at equilibrium, and the stiffness of the bond. You explain the gap in the middle of the band and the small twin beside each line, which comes from ³⁷Cl. Then you name five unknown gases from open infrared spectra, and a sixth one that has no infrared band and gives itself away in the Raman spectrum.

**Chapters.** 1 What Can a Molecule Do with Light?: which part of a molecule answers to microwaves, infrared, visible and ultraviolet light; 2 Who May Jump?: why some transitions are forbidden, answered with the transition dipole, the home of the selection rules; 3 The Spinning Stick: how evenly spaced microwave lines give a distance between two nuclei; 4 The Shaking Spring: why a bond never rests, and why real bonds stretch more easily than they compress; 5 Shake and Spin Together: why a band has two wings and often a hole, solved on HCl; 6 Many Atoms, Many Dances: how to count and draw the vibrations of water and carbon dioxide with the tables of F7, and which of them absorb; 7 The Light That Comes Back Changed: what Raman saw in 1928, and why infrared and Raman are partners; 8 Frozen Nuclei: why electronic bands have long progressions, with the Franck-Condon principle and iodine vapour; 9 Why Are Things Coloured?: why carrots are orange and a leaf is green, from boxes for electrons to charge transfer; 10 How Wide Is a Line?: what lifetime, motion and collisions do to a line, and what a width tells you; 11 Knocking Electrons Out: how photoelectron spectra test the orbitals of P1; 12 Inside the Instrument: how an interferometer measures all colours at once, and what resolution costs; 13 Air and Stars: how carbon dioxide holds heat and how carbon monoxide draws the map of a galaxy; 14 The Unknown Gas: how to work from a spectrum to a structure without fooling yourself.

**Figures.** (1) A map of the electromagnetic spectrum with a small moving molecule under each region; (2) three views of an absorption: the dark line, the molecule, the two levels with an arrow; (3) the HCl band at high resolution, each line labelled, with the isotope twins enlarged; (4) an interactive level ladder where you choose a molecule and see its lines appear; (5) the three vibrations of water and the four of carbon dioxide as arrows; (6) infrared and Raman spectra of one compound, one above the other; (7) two shifted potential curves with a vertical arrow, and the band that results; (8) iodine vapour bands with the point where they merge; (9) one line at three pressures and three temperatures; (10) an apparatus drawing of an interferometer with the signal and its transform; (11) the photoelectron spectrum of nitrogen beside its orbital diagram; (12) the outgoing heat radiation of the Earth from a satellite with the carbon dioxide bite.

**Experiments.** *Home.* Look at a covered room lamp through a green leaf with the box spectroscope of P1, and see which colours go. Tap a thick empty glass softly and compare how long it rings with how wide its peak is in a sound app. The box never looks at the Sun or its image, at a laser or at an ultraviolet lamp. The other twelve chapters have a lab on paper. *School laboratory.* None yet. *Real data.* The infrared library of the US Environmental Protection Agency (1992), with bands and a raw signal of an interferometer; the iodine spectrum of Saiz-Lopez and others (2004) in the atlas of the Max Planck Institute in Mainz; the Raman lines that Rasetti printed in 1929; heat light of the Earth from the PREFIRE mission; the constants of molecules in the NIST Chemistry WebBook, from Huber and Herzberg and from Shimanouchi.

**Simulations.** `diatomic-band`: computes line positions and strengths at any temperature; check: B = 10.44 cm⁻¹ for the ground state of H³⁵Cl and R(2) as the strongest line of the R branch at 298 K, with R(3) at 0.99 of it. `normal-modes`: finds vibrations from masses and springs; check: three modes for water, four for carbon dioxide, and zero frequency for motion of the whole. `morse-ladder`: solves a Morse oscillator on a grid; check: the exact level formula to 10⁻⁶. `franck-condon`: overlaps two displaced oscillators; check: a Poisson distribution for equal frequencies, with sum 1. `interferogram`: builds and transforms the signal of an interferometer; check: line width inversely proportional to mirror travel.

**Misconceptions.** *A molecule jumps when light is strong enough.* The colour decides whether, the strength decides how often. *Symmetric molecules do not vibrate.* Nitrogen vibrates at 2330 cm⁻¹ and Raman light shows it. *A forbidden transition never happens.* It is weak, and Chapter 2 lists what breaks the rule. *A spectrum is a photograph of the levels.* It shows differences and populations; a warm gas shows more lines than a cold one with the same levels.

**Sources.** Peter F. Bernath, *Spectra of Atoms and Molecules*, Oxford University Press, 4th edition, 2020. J. Michael Hollas, *Modern Spectroscopy*, Wiley, 4th edition, 2004. Gerhard Herzberg, *Molecular Spectra and Molecular Structure I: Spectra of Diatomic Molecules*, Van Nostrand, 2nd edition, 1950.

**Lean.** The selection rules hide clean theorems. The integral of three spherical harmonics is zero unless the numbers fit, and for the rigid rotor this gives ΔJ = ±1. For the harmonic oscillator, the position operator joins only neighbouring levels; Physlib has the oscillator as a base. The count 3N − 6 is the dimension of a quotient by rigid motions, and it fails for linear molecules for a reason that Lean makes you state. The Franck-Condon weights of a complete set add up to 1. The spherical harmonics have only partial support, so the first of these is a project and not an exercise.

**Links.** Needs Q1, F7 and `physics3:E3`. Uses `math3:N8` for the interferometer. Opens P9, P13, P14, P15, P16, Q8, I6, A9 and E9. Light absorption as a measurement of concentration is in A1.

### P6 Statistical Thermodynamics

```yaml
code: P6
title: Statistical Thermodynamics
slug: statistical-thermodynamics
shelf: P
level: undergraduate
year: 3
prereqs: [P3, Q1]
math3: [math3:P1]
phys3: [physics3:T2]
cas: [69]
pages: 671
status: planned
```

**Why read it.** Two great descriptions of matter do not mention each other. One has molecules with energy levels, the other has heat, entropy and equilibrium. This volume builds the bridge between them, and it is a bridge made of counting. You will compute the entropy of a gas from its mass alone, and you will see an equilibrium constant come out of nothing but spectra.

**Milestone.** You compute the constant of H₂ + D₂ ⇌ 2 HD at 298 K from vibrational and rotational constants and get 3.26, near the 3.3 that was measured in the 1930s, and you show that it climbs towards exactly 4 when the gas is hot. You compute the molar entropy of argon, 154.8 J/(K mol) at 298.15 K and 1 bar, with no experiment on argon except its mass, and you find the 3.4 J/(K mol) that ice keeps at 0 K. The honest test of the entropy of a gas is mercury, because the table value of argon was itself computed from the mass.

**Chapters.** 1 Why Do Big Numbers Behave?: how ten coins surprise you and 10²³ coins do not, which gives the idea of a most probable state; 2 The Boltzmann Factor: how molecules share energy when nobody deals it out fairly, first with a game of paper squares and then with a derivation, and the factor comes out of counting; 3 One Sum That Knows Everything: what a partition function is, and how energy, entropy and pressure come out of it by derivatives; 4 A Gas from Its Mass: how the entropy of argon follows from translation, and why it needs Planck's constant although nothing looks quantum; 5 Spinning and Shaking: why the heat capacity of a gas climbs in steps, tested on hydrogen and nitrogen; 6 The Two Hydrogens: why hydrogen gas is a mixture of two kinds that hardly change into each other, and what nuclear spin has to do with it; 7 Equilibrium from Spectra: how to compute K for a gas reaction, with HD, iodine atoms and an isotope thermometer that goes to E10; 8 Solids That Go Quiet: why diamond holds so little heat, from Einstein in 1907 to Debye; 9 Leftover Entropy: why some crystals are not quiet at 0 K, with Pauling's count for ice and small sheets of ice that are counted in full; 10 When Molecules Feel Each Other: how the second virial coefficient reports the forces of Q7; 11 The Structure of a Liquid: what a radial distribution function is and how a simulation gives it; 12 Ups and Downs: why fluctuations measure heat capacity, and what one stretched RNA molecule teaches about work and free energy; 13 Neighbours on a Grid: how the Ising model gives a real phase change, and how the same model serves adsorption, alloys and helix formation; 14 Rates from Counting: how a partition function at the top of a barrier gives a rate.

**Figures.** (1) Three views of warming: a thermometer, molecules on a ladder, the exponential; (2) an interactive game with packets that settles into Boltzmann's curve; (3) populations of rotational levels of CO at three temperatures beside the measured band from P5; (4) the staircase of heat capacity for hydrogen against temperature; (5) the measured heat capacities of hydrogen with the para curve, the ortho curve and the 3 to 1 mixture; (6) heat capacity of diamond, with Einstein's points of 1907 and Debye's line; (7) an atom-scale figure of ice with the six allowed proton arrangements around one oxygen; (8) the potential between two argon atoms above the second virial coefficient that it gives; (9) the radial distribution function of a counted liquid with coloured shells of neighbours, and of liquid argon when free numbers are found; (10) fluctuations of energy in boxes of 10, 100 and 1,000 particles; (11) spins on a grid below, at and above the critical temperature.

**Experiments.** *Home and paper.* Play the energy game with 30 paper squares and 10 players, and plot the result; find the heat capacity of table salt with cold salt and salt water; count beads in one layer in a tray; play a grid of 16 squares with one die; find the 18 ways of the smallest sheet of ice. *Data labs.* The abundance of each rotational level of carbon monoxide from the line strengths of the JPL catalog, which acts as a thermometer; the heat capacity of diamond in Einstein's paper of 1907; the vapour pressure and the heats of mercury; the measured constants of HD from the 1930s. *Real data.* Giauque and Stout on ice (1936); the pulling experiment of Liphardt and co-authors, "Equilibrium Information from Nonequilibrium Measurements in an Experimental Test of Jarzynski's Equality" (*Science* 296, 1832, 2002).

**Simulations.** They are written after the text, in Go, each with an exact answer. `coin-exchange`: random trades of energy packets; check: the counted mean numbers for 10 players and 30 packets. `gas-properties`: translation, rotation, vibration for small molecules; check: argon 154.8 and nitrogen 191.6 J/(K mol). `spectra-to-k`: K from constants; check: 4 as the hot limit of the HD reaction. `ice-count`: allowed proton arrangements on small sheets; check: 18, 148 and 2970 ways for sheets of 4, 9 and 16 molecules. The number for a sheet without end, (3/2) ln(4/3) for each molecule, is from Elliott Lieb and is cited. `rods-on-a-line`: three rods on ten places; check: 35 ways. `ideal-chain`: free links; check: the ten-link counts and the mean square of the length. `metropolis-grid`: the rule of Metropolis on a ring and on 4 × 4 squares; check: the full count of all 65,536 ways. Onsager's critical temperature, 2.269 J/k, is cited, because no small grid can test it.

**Misconceptions.** *All molecules of a warm body have the same energy.* The ladder figure shows most in the low steps. *Equal chance means equal share.* The coin game starts equal and does not stay so. *Absolute zero means that all motion stops.* Zero-point vibration remains and shifts the HD constant. *A state with low energy always wins.* A higher level with many partners can hold more molecules, as the rotational populations show.

**Sources.** Donald A. McQuarrie, *Statistical Mechanics*, University Science Books, 2000. Ken A. Dill and Sarina Bromberg, *Molecular Driving Forces: Statistical Thermodynamics in Biology, Chemistry, Physics, and Nanoscience*, Garland Science, 2nd edition, 2010. David Chandler, *Introduction to Modern Statistical Mechanics*, Oxford University Press, 1987. Linus Pauling, "The Structure and Entropy of Ice and of Other Crystals with Some Randomness of Atomic Arrangement", *Journal of the American Chemical Society* 57, 2680, 1935.

**Lean.** For a finite set of levels everything is within reach: the Boltzmann distribution is the unique maximum of entropy at fixed mean energy, the mean energy is minus the derivative of ln q, and the energy variance is positive. Physlib already has parts of the canonical ensemble and the ideal gas. Jensen's inequality gives the second-law form of Jarzynski's equality in one line. Out of reach for a normal reader: the limit of infinitely many particles, Lieb's constant and Onsager's solution.

**Links.** Needs P3, Q1, `math3:P1` and `physics3:T2`. Uses `math3:C13` for sampling. Opens P11, P14, P17, P18, Q2 and M4. Molecular simulation is taught in full in Q5, and the exact theory of phase changes in `physics3:T4` and `physics3:T8`.

### P7 Electrochemistry

```yaml
code: P7
title: Electrochemistry
slug: electrochemistry
shelf: P
level: undergraduate
year: 3
prereqs: [P3, P4]
math3: []
phys3: [physics3:E1]
cas: [72]
pages: 653
status: planned
```

**Why read it.** Put a wire between two metals in a lemon and electrons walk through your meter. That small current is a chemical reaction that you can count, reverse and weigh. After this volume you can take a table of electrode potentials and predict the voltage of a cell that nobody has built, find the entropy of a reaction with a voltmeter and an oven, and explain why a nerve, a rusting ship and a phone battery obey one equation.

**Milestone.** You predict the voltage of the cell with a hydrogen electrode and a silver chloride electrode in hydrochloric acid at 25 °C, within 1 mV from 0.001 to 0.1 mol/kg, with the Nernst equation and a theory of ion crowding. Then you do the step in reverse: from the voltages that Roger Bates and Vincent Bower published in 1954 you extract the standard potential, 0.222 V, and the activity coefficients.

**Chapters.** The plan of the volume is in [../volumes/P7.md](../volumes/P7.md). It starts where P2 stops. *Part I The voltage at rest.* 1 Can Water Carry a Current?: how ions move in a field, and why H⁺ outruns all others; 2 Where the Voltage Sits: what the frog and the pile settled, at which borders the volts are, and why nobody can measure one electrode alone; 3 Ions Are Never Alone: why each ion wears a cloud of the opposite charge, which gives the Debye-Hückel limiting law and its border at about 0.01 mol/kg; 4 The Thin Layer: what the liquid looks like in the last nanometre before the metal, and how it holds charge; 5 The Nernst Equation: how voltage reports a concentration, and why the factor of 59 mV returns everywhere; 6 A Voltmeter That Measures Entropy: how ΔG, ΔH and ΔS come from the voltage and its change with temperature. *Part II Currents.* 7 How Fast Does an Electron Cross?: how a rate depends on voltage, the home of the Butler-Volmer equation and of Tafel's line; 8 Walls That Choose: how a membrane makes a voltage, from the Donnan effect to a resting nerve and the glass electrode; 9 The Way to the Electrode: diffusion and stirring, the home of Cottrell's law and of the limiting current; 10 The Curve With Two Peaks: the voltammogram of a fast couple and its two exact marks; 11 Listening to an Electrode: one half circle and one line in an impedance spectrum. *Part III Metals, batteries and the zero.* 12 Rust and Its Map: how a Pourbaix diagram says when iron is safe, and how the mixed potential says how fast it goes; 13 Boxes of Charge: where the volts of a fuel cell go, how lithium commutes, and what limits the energy of a battery; 14 The Absolute Question: can one electrode have a voltage of its own, and how empty space gives about 4.4 V to the hydrogen electrode.

**Figures.** (1) The staircase of the potential through a whole cell; (2) the mobility of ions, with the relay of H⁺ along hydrogen bonds at atom scale; (3) an ion in its cloud, with the Debye length to scale for four concentrations; (4) a flat cloud at a metal, with the voltage as a handle; (5) the prediction of the milestone with its band of 1 mV and the points of 1954; (6) the barrier that a voltage tilts, with both currents beside it; (7) a nerve membrane with two ions that pull two ways; (8) profile and voltammogram that move together; (9) the impedance of a cell as an arc and a line, with the parts named; (10) the Pourbaix diagram of iron, built line by line, with rain, sea and concrete marked; (11) voltage against current for a fuel cell with its three kinds of loss.

**Experiments.** *Home.* Only cells that give their own small current, and one bought cell of 1.5 V: strips of zinc and copper in vinegar at three distances; a pile of strips with salt paper; the same pair with seven resistors, for the logarithm of the current; four steel nails for a week in tap water, salt water, washing soda and salt water with zinc; the resistance inside a 1.5 V cell. No current is pushed through salt water, and no lithium cell is used. *Supervised laboratory.* A copper and zinc cell at ten ratios, and its slope of 30 mV for each factor of ten, as a page on what a class sees. *Real data.* The cell voltages of Bates and Bower (1954), the conductances of Hamer and DeWane (1970), and open sets on platinum in thin acid, a fuel cell, a palladium foil, ferrocenes, a lithium-ion cell and steel in soil.

**Simulations.** `to-the-electrode`: diffusion to an electrode after a step of the voltage; check: the exact current of Cottrell within 0.1 percent. `one-voltammogram`: a fast one-electron couple; check: the peak 0.4463 and 57 mV between the peaks. `ion-cloud`: solves the linear and the full Poisson-Boltzmann equation around an ion; check: the Debye length 0.96 nm at 0.1 mol/L in water. `volts-to-zero`: fits the data of 1954; check: 0.2223 V. `nerve-rest`: the Goldman equation; check: the Nernst value when one ion alone can pass. `pourbaix-map`: draws a stability map from Gibbs energies; check: the two water lines 1.229 V apart at all pH, with slope −59 mV.

**Misconceptions.** *Current uses up electrons.* The meter reads the same on both sides of the lamp. *The anode is always negative.* In electrolysis it is positive; oxidation defines it, a point that the studies of Pamela Garnett and David Treagust (1992) found confused in good students. *Ions wait until the wire is closed and electrons then swim after them.* Two different carriers share the loop. *A negative standard potential means that nothing reacts.* It is a place on a ladder, and only differences count.

**Sources.** Allen J. Bard, Larry R. Faulkner and Henry S. White, *Electrochemical Methods: Fundamentals and Applications*, Wiley, 3rd edition, 2022. John O'M. Bockris and Amulya K. N. Reddy, *Modern Electrochemistry 1: Ionics*, Springer, 2nd edition, 1998. Peter Debye and Erich Hückel, "Zur Theorie der Elektrolyte", *Physikalische Zeitschrift* 24, 185, 1923.

**Lean.** Within reach: the Nernst equation as algebra from the Gibbs energy; the uniqueness of the spherical solution of the linear Poisson-Boltzmann equation that vanishes at infinity; the claim that the Goldman equation lies between the largest and the smallest Nernst potential of the ions; and the statement that a rising and a falling current balance at one voltage only. The limiting law of Debye and Hückel is an asymptotic statement about many particles, and its rigorous proof is far outside Mathlib in 2026.

**Links.** Needs P3, P4 and `physics3:E1`. Opens P8, P12, A7, M8, T10, T15 and O18. P7 is the home of the Butler-Volmer equation, because M8 and T15 need it without P12. Marcus theory, slow and coupled steps, small electrodes and honest fits are P12, strong brines in P11, and the atomic view of the thin layer in P25.

### P8 Surface and Colloid Chemistry

```yaml
code: P8
title: Surface and Colloid Chemistry
slug: surface-and-colloid-chemistry
shelf: P
level: undergraduate
year: 4
prereqs: [P7]
math3: []
phys3: []
cas: [66]
pages: 668
status: planned
```

**Why read it.** Milk is white, paint does not settle, soap lifts fat, and a spoon of charcoal holds a surprising amount of gas. In each case most of the action happens at a surface. A gram of good charcoal has 1000 square metres of surface or more. You will learn to measure such a surface without seeing it, to predict when small particles stay apart and when they clump, and to understand foams, films and cells as the same kind of thing.

**Milestone.** You take a published nitrogen isotherm of silica at 77 K and turn it into a surface area with the BET equation and the size of one nitrogen molecule, 0.162 nm². Then you learn humility: in 2022 a study led by Johannes Osterrieth gave the same isotherms to 61 laboratories and received widely different areas, and you find out which choices make the difference. You also predict from DLVO theory how much salt makes two kinds of latex grains clump, and hold it against measured rates. (Working plan: [volumes/P8.md](../volumes/P8.md).)

**Chapters.** 1 Why Are Drops Round?: what surface tension is, as a force and as an energy, and how to measure it with a dropper; 2 Curved Is Different: why small drops evaporate first and small bubbles feed large ones, with the laws of Laplace and Kelvin; 3 Wet or Not Wet: why water beads on a leaf and climbs in paper, from contact angles to the lotus; 4 One Layer Deep: how thick is a film of oil on a pond, with Franklin's spoon of oil and the kitchen trough of Agnes Pockels; 5 Seats for Molecules: how Langmuir found the law of a surface with a fixed number of places, the home of his isotherm; 6 Layers on Layers: how Brunauer, Emmett and Teller measured powders, and where the method misleads; 7 Holes: why porous solids fill at once and empty late; 8 Heads and Tails: why soap molecules meet in balls at one concentration, the home of micelles; 9 Shape from Packing: why some molecules make balls, others tubes and walls, a road to cells and to B10; 10 Small Things Fall Slowly: how Brownian motion, gravity and light scattering give a particle size; 11 Friends at a Distance: why particles attract each other, why charge keeps them apart, and how DLVO theory adds the two; 12 Guards, Films and Foams: how chains keep grains apart or push them together, why a black film lasts, and three ways in which a foam dies; 13 Creams and Gels: which liquid is outside in a cream, how grains guard a drop, how a gel holds water, and why ketchup waits. A table "Which question needs which tool" stands in the back matter.

**Figures.** (1) Three views of a drop: photograph, molecules at the edge with missing neighbours, γ as energy per area; (2) the angles of five drops, and the leaf of a lotus from afar and from near; (3) an apparatus drawing of the trough of Pockels beside a modern one; (4) an interactive Langmuir surface where molecules land and leave as you turn pressure and temperature; (5) the nitrogen isotherm of silica with the BET line and its valid range; (6) six types of isotherm, each with a drawing of its pores; (7) a micelle with its loose surface, turned by the reader; (8) surface tension, conductivity and scattering against soap concentration, with the common kink; (9) the DLVO curve taken apart into attraction and repulsion; (10) the measured clumping of latex against the salt, with its corner; (11) a map of colloids: what is dispersed in what, from fog to jam.

**Experiments.** *Home.* Weigh fifty drops of cold and of warm tap water; catch a film on a bent paper clip; read the angle of a drop from a photograph; stop a paper boat with washing-up liquid; weigh the water that a gram of paper holds; count drops to find where more washing-up liquid stops helping; make washing-up liquid thick with salt; get the size of a starch grain from a clock; watch a foam die; find how little gelatine holds a cup. No solvent, no charcoal dust, no garden soil and no nanoparticle is used. *Real data.* Open isotherms of nitrogen, butane and methane (pyGAPS), clumping rates of latex, a mercury curve, a soap film that drains. Brunauer, Emmett and Teller, "Adsorption of Gases in Multimolecular Layers" (*Journal of the American Chemical Society* 60, 309, 1938); the isotherm set of the 2022 study in *Advanced Materials*.

**Simulations.** `langmuir-seats`: random landing and leaving on a grid; check: coverage Kp/(1 + Kp). `bet-window`: applies published selection rules to an isotherm; check: a synthetic BET powder returns its hidden area, and a microporous one does not. `dlvo-curve`: adds attraction and screened repulsion; check: the critical salt concentration falls with the sixth power of charge at high surface potential. `micelle-count`: mass action of soap molecules; check: a sharp kink near 8 mmol/L with parameters of sodium dodecyl sulfate. `settling`: Brownian particles in gravity; check: the exponential height law of Perrin.

**Misconceptions.** *Surface tension is a skin.* No layer of other stuff exists; the molecules change places all the time. *Soap works by a chemical reaction with fat.* The fat comes back unchanged. *Below the micelle concentration soap does nothing.* The surface tension changes most there. *BET gives the true area.* It gives an area under rules, and Chapter 6 has the laboratories that disagreed.

**Sources.** Duncan J. Shaw, *Introduction to Colloid and Surface Chemistry*, Butterworth-Heinemann, 4th edition, 1992. Jacob N. Israelachvili, *Intermolecular and Surface Forces*, Academic Press, 3rd edition, 2011. Agnes Pockels, "Surface Tension", *Nature* 43, 437, 1891. J. W. M. Osterrieth and co-authors, "How Reproducible Are Surface Areas Calculated from the BET Equation?", *Advanced Materials* 34, 2201502, 2022.

**Lean.** This is the undergraduate volume with the richest Lean history. The Langmuir and BET derivations were among the first in the paper of Maxwell Bobbin and co-authors (*Digital Discovery* 2024), where the formal proof corrected steps that the original left loose. LeanBET (arXiv 2605.16169, 2026) goes on to the analysis program. New targets for the reader: the Langmuir isotherm is increasing and concave, the Young-Laplace pressure of a sphere is 2γ/r from an area derivative, and the DLVO curve with constant repulsion has at most one barrier. The double layer integral itself is a job for numerics with checked error bounds.

**Links.** Needs P7, and P3 for the energies. Opens P13, B12, M5, M6, M10, M11, T7 and T12. Dispersion forces are at home in Q7, soft matter as physics in `physics3:C4`, and the salt cloud around a particle comes from P7.

### P9 Photochemistry

```yaml
code: P9
title: Photochemistry
slug: photochemistry
shelf: P
level: undergraduate
year: 4
prereqs: [P4, P5]
math3: []
phys3: []
cas: [74]
pages: 654
status: planned
```

**Why read it.** Every meal you ate began with a photon. Light can bring two eV to one bond in a cold molecule, which no flame can do without heating everything. You will learn to follow the energy after the flash: does it come back as light, turn into heat, jump to a neighbour, or break and make bonds? And you will learn to count photons, so that "light did it" becomes a number.

**Milestone.** You take a published, open table of a reaction in light that a gas slows down, plot it in the form of Otto Stern and Max Volmer, and obtain a slope with an error bar. With the slope for salt and quinine and the known lifetime of quinine, about 19 ns, you get a rate and find that most meetings count. Then you state a quantum yield in full, with its event, its wavelength, its reference and its doubt, and see what happens to it when the reference moves, as that of Hatchard and Parker (1956) did.

**Chapters.** 1 The Meal of Light: what is special about a photon as a reagent, and the two laws that open the subject; 2 A Map After the Flash: where can an excited molecule go, drawn as the diagram of Jabłoński, the home of the idea; 3 The Glow: why emitted light is redder than absorbed light, and why it rarely depends on the colour that went in; 4 Forbidden Afterglow: why a molecule in a frozen glass shines for seconds, with singlets, triplets and heavy atoms, and why the light of a toy that shines for minutes comes from traps in a solid; 5 Counting Photons: what a quantum yield is, and how to measure it without fooling yourself; 6 Putting Out the Light: how quenchers work, and how to tell a collision from a sticky pair; 7 Energy That Jumps: how one molecule hands energy to another across 5 nm, a ruler for biology; 8 Excited Molecules Are New Molecules: why a naphthol becomes a stronger acid in light and why excited states give and take electrons more easily; 9 Bonds That Turn: what happens in your eye in the first 200 fs, and why two surfaces that cross act as a funnel; 10 Bonds That Break: how ketones split, with the work of Ronald Norrish, and how plastics age; 11 Rings from Light: why light allows ring closures that heat forbids; 12 Air in the Sun: which light stays at which height, and what the excited oxygen atom does; 13 Light as a Tool: photography, chips, dyes that fade, photoredox catalysts and solar fuel, with sun filters and the light treatment of illness as mechanism and history, and with the numbers that separate hope from product; 14 The Green Machine: how a leaf spends eight or more photons for each O₂.

**Figures.** (1) Three views of quinine from published values: the glow, the molecule, the arrows between levels; (2) an interactive energy map with rates as widths of streams; (3) absorption and glow of three proteins as mirror images; (4) the Stern-Volmer line of acetone and helium from an open archive; (5) energy transfer against distance with a sixth-power curve and a molecular ruler; (6) the shape of retinal before and after, 3D; (7) two potential surfaces meeting at a point, with a rolling ball; (8) a mechanism with curved half-arrows for ketone splitting; (9) an apparatus drawing of a photon-counting lifetime instrument; (10) the thickness of ozone and the light at the ground by wavelength; (11) an account sheet of photons in a leaf; (12) a drawing of a print with cabbage juice and daylight, until a person has made one.

**Experiments.** Four home labs, all with paper, a die, food plants and daylight behind a closed window. Throw a die for the fates of 120 molecules. Leave a strip of newspaper in the window and one in a box. Make a print with the juice of red cabbage, pressed in cold water by an adult. Let cress grow in light and in the dark. Nobody uses an ultraviolet lamp or a solvent, nobody looks at the Sun, and nothing is tasted. *Paper and data labs.* Twenty-six, among them the yields of acetone on three disputed scales, the overlap of two protein spectra, a ladder of potentials that slides, and the light at five heights of the air. *Real data.* Yields of acetone (Link and colleagues 2025, CC BY 4.0), spectra of glowing proteins (FPbase), an oxygen sensor (CC BY 4.0), the blind test of twenty laboratories (CC BY 4.0), ozone and light from E2. Actinometers stand here as published data only, with no preparation and no amounts.

**Simulations.** `after-the-flash`: random fates of 10⁵ excited molecules; check: quantum yields equal rate ratios and add up to 1. `quench`: Stern-Volmer with collisions and with pairs; check: only the pair model changes the intensity and leaves the lifetime alone. `forster-ruler`: energy transfer between moving dyes; check: 50 percent at the Förster distance. `funnel`: a wave packet on two crossed surfaces in one dimension; check: the Landau-Zener probability. `chapman-ozone`: the four reactions over altitude; check: a maximum in the stratosphere, and too much ozone against measurement, as in E2.

**Misconceptions.** *More light always means a higher quantum yield.* Yield is per photon. *Fluorescent things make light from nothing.* Block the lamp and the glow stops within nanoseconds. *Phosphorescence is slow fluorescence.* Spin makes the difference, and a heavy atom changes it. *A photon heats a molecule as a flame does.* The excess sits in one bond region for a moment, and that moment is the chemistry. *A catalyst driven by light stores the light in all its products.* Many photoredox reactions run downhill and only start with light.

**Sources.** Nicholas J. Turro, V. Ramamurthy and Juan C. Scaiano, *Modern Molecular Photochemistry of Organic Molecules*, University Science Books, 2010. Joseph R. Lakowicz, *Principles of Fluorescence Spectroscopy*, Springer, 3rd edition, 2006. Petr Klán and Jakob Wirz, *Photochemistry of Organic Compounds: From Concepts to Practice*, Wiley, 2009. Bernard Valeur and Mário N. Berberan-Santos, *Molecular Fluorescence: Principles and Applications*, Wiley-VCH, 2nd edition, 2012.

**Lean.** The kinetic core is linear and small: for any finite set of decay channels the population decays with the sum of the rates, and the yields add up to 1. The Stern-Volmer law follows in one line, and the steady state of Chapman's four reactions exists and is unique for positive rates. The Landau-Zener formula needs special functions that Mathlib does not hold in full. The rules of spin and orbital symmetry belong to representation theory (F7), and the funnel between surfaces is a research topic for mathematics too.

**Links.** Needs P4 and P5. Opens P19, I13, M9, M17, O18, O20, T22 and T27. The volume has what it needs on the signs of orbitals in a ring; the orbitals themselves are in Q1 and O3. The ozone layer is in E2, the air as a whole in E5, photosynthesis in B2, and the fastest events in P16 and P24. The detailed plan is in [../volumes/P9.md](../volumes/P9.md).

### P10 Nuclear and Radiochemistry

```yaml
code: P10
title: Nuclear and Radiochemistry
slug: nuclear-and-radiochemistry
shelf: P
level: undergraduate
year: 4
prereqs: [P4, A1]
math3: []
phys3: [physics3:H1]
cas: [8, 70]
pages: 400
status: planned
```

**Why read it.** Chemistry normally leaves the nucleus alone. Here it does not, and three doors open: a clock that dates a scroll, a tracer that finds a tumour, and an energy a million times larger than fire. You will learn to speak about radiation with numbers, without fear and without comfort talk. You will also learn why a chemist with a few thousand atoms, or with one atom at a time, can still do chemistry.

**Milestone.** You take the counts of a sample, of a modern standard and of a background, turn them into a radiocarbon age with its doubt, and lay it on the IntCal20 curve. The count allows two ranges of calendar years about a hundred years apart, and you give both with their probability. The page says which numbers are real (the curve) and which are chosen (the counts). You explain why laboratories still report "radiocarbon years" with the old half-life of 5,568 years, although the value of today is 5,700 ± 30, and you defend the two ranges against a sceptical judge.

**Chapters.** 1 The Fogged Plate: how Becquerel, Marie and Pierre Curie found that atoms change, and what it cost the people who worked with it; 2 Which Nuclei Last?: why the chart of nuclides has a valley, and which way an atom outside it rolls; 3 A Clock with No Winding: why decay is random for one atom and exact for many, with half-life, activity and chains of daughters; 4 How Sure Is a Count?: why 100 counts mean 10 percent, and how background sets the smallest activity that you can see; 5 Rays Meet Matter: how far alpha, beta and gamma travel, and what stops each; 6 What a Dose Means: how energy, tissue and time combine into risk, with food, flights and X-rays on one scale; 7 Reading Old Things: how carbon, uranium with lead, and potassium with argon date bones, zircons and lava, and how each method can go wrong; 8 Chemistry with Invisible Amounts: why a trace sticks to glass, and how carriers and separations work; 9 Follow the Atom: how marked atoms showed the path of carbon in a leaf, and what tracers do in 2026; 10 Making Nuclei: how the first new nuclei were proved in 1934, how the air makes carbon-14, and how a generator gives a hospital technetium-99m each morning; 11 Splitting: how Otto Hahn and Fritz Strassmann found barium and Lise Meitner with Otto Frisch explained it, where the energy is, and which elements the pieces are; 12 The Edge of the Table: what eight atoms of element 114 can prove, and what relativity does to it; 13 Seeing and Healing: how fluorine-18 maps glucose and how lutetium-177 treats; 14 After the Accident: what iodine, caesium and strontium do in soil and body, what was counted after Chernobyl and Fukushima, and what the rock of Oklo remembers.

**Figures.** (1) Three views of a decay: a clicking counter, one nucleus, the equation; (2) the chart of nuclides as a coloured valley, interactive, with zoom to one square; (3) 1,000 dice of a computer fading as an exponential; (4) a decay chain of uranium-238 as a staircase to lead; (5) tracks in a cloud chamber, photograph with open licence, with alpha and beta labelled; (6) a gamma spectrum of soil with peaks named, a model from tabulated lines; (7) a dose ladder on a logarithmic scale; (8) one radiocarbon count crossing the IntCal20 curve at two places; (9) the technetium generator cut open, with mother and daughter curves; (10) the yields of fission products with their two humps; (11) the caesium-137 of western Europe in 1963, 1986 and 2009, split into tests and accident; (12) a time line of new elements to 2016, when IUPAC approved the names nihonium, moscovium, tennessine and oganesson.

**Experiments.** Nobody handles radioactive material for this volume. *Home.* Three labs with paper and up to five dice, or with printed digits: a sheet of a hundred atoms and ten runs against theory; a two-step decay with sixty atoms; your own yearly dose from official tables. *Paper and data labs.* Twenty-six, among them distance and lead from computed counts, tracks on an open photograph, the peaks of a soil spectrum, and a week of mornings at a generator. Never open a smoke detector or collect old radium objects. *Real data.* J. R. Arnold and W. F. Libby, "Age Determinations by Radiocarbon Content: Checks with Samples of Known Age" (*Science* 110, 678, 1949); Paula Reimer and co-authors, "The IntCal20 Northern Hemisphere Radiocarbon Age Calibration Curve" (*Radiocarbon* 62, 725, 2020); evaluated decay data from the Live Chart of Nuclides; caesium in the soils of western Europe (Meusburger and colleagues 2020, CC BY 4.0).

**Simulations.** `decay-chain`: solves mother, daughter and granddaughter; check: total nuclei constant and equal activities in secular equilibrium. `count-statistics`: random counts with background; check: Poisson variance equal to the mean. `calibrate-date`: turns a count into a calendar probability; check: published intervals for test samples within 5 years. `generator`: daily milking of a technetium-99m generator; check: maximum daughter activity after about 23 hours. `shield`: photons in lead by Monte Carlo; check: exponential loss with the tabulated coefficient for a narrow beam.

**Misconceptions.** *Food treated with radiation becomes radioactive.* Exposure and contamination are different, and Chapter 6 keeps them apart. *After two half-lives all is gone.* One quarter remains, as the dice show. *Heat or chemistry can speed up decay.* Almost never; ⁷Be, which captures its own electrons, shifts by about one percent. *Natural radiation is harmless and artificial radiation is not.* A gamma photon has no birth certificate; dose decides. *An old atom is about to decay.* The dice have no memory.

**Sources.** Gregory R. Choppin, Jan-Olov Liljenzin, Jan Rydberg and Christian Ekberg, *Radiochemistry and Nuclear Chemistry*, Academic Press, 4th edition, 2013. Walter D. Loveland, David J. Morrissey and Glenn T. Seaborg, *Modern Nuclear Chemistry*, Wiley, 2nd edition, 2017. Jens-Volker Kratz and Karl Heinrich Lieser, *Nuclear and Radiochemistry: Fundamentals and Applications*, Wiley-VCH, 3rd edition, 2013.

**Lean.** The Bateman equations are linear differential equations with a triangular matrix, and Lean can check the solution, its positivity and the equal-activity limit. The memoryless waiting time forces the exponential law, a short proof from a functional equation that suits this level well. The Poisson count is the limit of many rare events, and Mathlib has the Poisson distribution. The calibration of a date is Bayes' rule with a measured curve, so Lean can check the rule and never the curve. Nuclear half-lives are data.

**Links.** Needs P4, A1 and `physics3:H1`. Opens P19, I12, B24, E10 and T16. The physics of doses is in `physics3:B9` and `physics3:B5`, mass spectrometry for dating in A5, the f elements in I8, and single atoms in depth in I12. The detailed plan, with the list of what the volume leaves out and why, is in [../volumes/P10.md](../volumes/P10.md).

## Graduate

### P11 Solutions, Electrolytes and Ionic Liquids

```yaml
code: P11
title: Solutions, Electrolytes and Ionic Liquids
slug: solutions-electrolytes-and-ionic-liquids
shelf: P
level: graduate
prereqs: [P6, P7]
math3: []
phys3: [physics3:T3]
cas: [68]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** The sea, your blood and the liquid in a battery are not dilute, and most textbook theory of ions is. This volume takes you from the ideal limit into the crowd. You learn which theory to trust at 0.01, 1 and 20 mol/kg, how to measure where the ions are, and why liquids made of ions alone still puzzle the people who study them.

**Milestone.** You compute the mean activity coefficient of sodium chloride in water at 25 °C from 0.001 to 6 mol/kg with four theories and compare them with tabulated data: 0.657 at 1 mol/kg, with a minimum near that strength and a rise after it. Then you reach the honest end of the subject. You analyse published force curves between two surfaces in an ionic liquid and state which decay length they support, and which part of the claim a second group could not find.

**Chapters.** 1 What Does Water Do to an Ion?: how large is the energy of hydration, why does it order the ions by size and charge, and what Born's model misses; 2 Structure in a Liquid: how neutrons with swapped isotopes and X-rays give the shell of six waters around Na⁺ or Mg²⁺, and how long a water stays; 3 Exact Accounts: how Kirkwood and Buff turned the structure of a mixture into its thermodynamics without a model; 4 The Cloud Done Right: how Debye and Hückel reached a law from a screened potential, and why it is exact only in a limit; 5 Pairs: when do two ions travel together, from Bjerrum's length to conductivity and dielectric data; 6 Crowded Water: how the equations of Pitzer describe brines, and what their parameters do and do not mean; 7 Ions with Size: what the mean spherical approximation and the hypernetted chain add, and how you test a closure against simulation; 8 Moving Together: why conductivity falls at high strength, with Onsager's coefficients and the transference number of a battery; 9 The Order of Hofmeister: why some salts throw proteins out and others keep them in; 10 Liquids Made Only of Ions: why a salt can be liquid at room temperature, and what its nanometre domains look like; 11 Too Little Water: how a "water-in-salt" liquid widens the voltage window, a case for T15; 12 The Long Tail: do forces in concentrated electrolytes decay over many nanometres, and who disagrees with whom; 13 Learned Liquids: what machine-learned potentials with quantum accuracy change for activity and structure.

**Figures.** (1) Atom-scale drawings of the shells around Li⁺, Na⁺, K⁺ and Cl⁻ from simulation; (2) a graph of ln γ against √I for NaCl, CaCl₂ and HCl, with four theories fading out one by one; (3) three views of an ion cloud: conductivity meter, simulation, equation; (4) an interactive slider from 0.001 to 20 mol/kg that shows box, Debye length and ion spacing together; (5) molar conductivity of lithium salts against concentration with its fall; (6) a map of ionic liquid structure with polar and non-polar regions; (7) surface force curves on a logarithmic scale with two slopes; (8) the reported long decay length against concentration, with each laboratory in its own symbol; (9) a time line of the dispute from 2013 to 2026; (10) the voltage window of dilute and of superconcentrated electrolytes.

**Experiments.** *Landmark data.* The osmotic and activity coefficients collected by Robert Robinson and Robert Stokes; the conductances behind Kohlrausch's square-root law; the surface force measurements of Matthew Gebbie and co-authors (*PNAS* 110, 9674, 2013) and of Alexander Smith, Alpha Lee and Susan Perkin (*Journal of Physical Chemistry Letters* 7, 2157, 2016). *Reader's analysis.* Fit Pitzer parameters for one salt from vapour pressure data and predict a mixture that was not in the fit; fit one force curve with one exponential, with two, and with a drifting baseline that can invent a tail.

**Simulations.** `poisson-boltzmann`: linear and full solutions for a sphere and a wall; check: Gouy-Chapman's exact wall solution. `pitzer-brine`: activity of mixed salts; check: 0.657 for NaCl at 1 mol/kg and 25 °C, within 0.005. `primitive-mc`: charged hard spheres in a continuum by Monte Carlo; check: the Debye-Hückel limit below 0.01 mol/L and electroneutrality of the cloud, whose charge adds up to −1. `kirkwood-buff`: integrals from simulated structure; check: the ideal mixture result, then recovery of the known activity derivative of the model. `ion-pairs`: association with conductivity; check: Ostwald's dilution law for a weak electrolyte.

**Misconceptions.** *Activity is a correction for bad behaviour.* It is the measured quantity; concentration is the approximation. *A strong electrolyte has no pairs.* Magnesium sulfate in water shows them in its dielectric spectrum. *Added salt always screens more.* The theory says so, and Chapter 12 has the evidence that crowding may reverse it. *An ionic liquid is a solvent with ions in it.* It has no solvent.

**Recent research.** Gebbie and co-authors (2013) saw forces in an ionic liquid that decay over a distance far longer than the Debye length. Smith, Lee and Perkin (2016) found the same rise in concentrated salt solutions, and the effect became known as anomalous underscreening. Kumar and co-authors (*Journal of Colloid and Interface Science* 622, 819, 2022) measured between smooth silica surfaces and did not find it. The review "The known-unknowns of anomalous underscreening in concentrated electrolytes" (2024) lists what theory cannot explain. Tilger and co-authors (arXiv 2603.08326, 2026) report long decay lengths with a colloidal probe in lanthanum chloride and connect them with ion clusters. In December 2026 the dispute is open, and the volume gives no winner. In another field, Liumin Suo and co-authors, "'Water-in-salt' electrolyte enables high-voltage aqueous lithium-ion chemistries" (*Science* 350, 938, 2015), started a wave of work on liquids with fewer waters than ions need. *Open problems:* a theory of the long tail or a proof that it is an artefact; single-ion quantities, which thermodynamics cannot measure alone; and accurate free energies from learned potentials with long-range electrostatics.

**Sources.** R. A. Robinson and R. H. Stokes, *Electrolyte Solutions*, Butterworths, 2nd revised edition, 1959, Dover reprint. Kenneth S. Pitzer (editor), *Activity Coefficients in Electrolyte Solutions*, CRC Press, 2nd edition, 1991. Jean-Pierre Hansen and Ian R. McDonald, *Theory of Simple Liquids*, Academic Press, 4th edition, 2013. Yizhak Marcus, *Ions in Solution and Their Solvation*, Wiley, 2015.

**Lean.** The Gibbs-Duhem relation that turns osmotic into activity coefficients is an integral identity that Lean can check. So is the Gouy-Chapman solution, and the zeroth moment condition, which says that the cloud cancels the ion. The convexity of the Poisson-Boltzmann functional gives existence and uniqueness of the potential, a good project on top of Mathlib's analysis. The step from many charged particles to the Debye-Hückel law was proved on paper for special cases only, and no formal version is known to us.

**Links.** Needs P6, P7 and `physics3:T3`. Opens P23 and gives the bulk picture for P25. Hofmeister effects on proteins return in B7, battery electrolytes in T15, brines of the sea and of rocks in E8, and the simulation methods come from Q5.

### P12 Electrode Kinetics and Electrochemical Methods

```yaml
code: P12
title: Electrode Kinetics and Electrochemical Methods
slug: electrode-kinetics-and-electrochemical-methods
shelf: P
level: graduate
prereqs: [P7]
math3: [math3:N9]
phys3: []
cas: [72]
pages: 450
status: planned
state: 2026-12
```

**Why read it.** A voltmeter tells you what a cell could do. A potentiostat tells you what it does. With one small electrode and a voltage that sweeps up and down, you can see a molecule take an electron, count how many electrons go, catch a product that lives for microseconds, and measure how fast the electron jumps. This volume teaches the experiment, the mathematics behind the curve, and the doubt that a good fit deserves.

**Milestone.** You compute a cyclic voltammogram from Fick's law and Butler-Volmer kinetics and reproduce two exact marks: a peak separation of 57 mV at 25 °C for a fast one-electron couple with a far reversal, and a peak current of 0.4463 in Nicholson and Shain's units. You then fit a measured ferrocene curve and report a rate constant with an interval, together with the resistance and the capacitance that could have fooled you.

**Chapters.** 1 Three Electrodes: why two wires are not enough, and what a potentiostat holds constant; 2 The Uphill Electron: the Butler-Volmer equation of P7 for several steps and electrons, and what its transfer coefficient means; 3 Marcus's Question: why moving one electron needs a push from the whole solvent, and how the parabola gives the barrier, the home of the theory; 4 Why the Parabola Meets a Metal: how a sea of levels changes Marcus theory into the Marcus-Hush-Chidsey rate, and when Butler-Volmer is good enough; 5 Getting There: how diffusion, migration and stirring feed an electrode, from the law of Cottrell, which P7 derives, to the rotating disc; 6 The Duck: how sweep speed separates a fast couple, which P7 has, from a slow one; 7 What Happens Next?: how a following reaction changes the curve, and how the zone diagrams of Jean-Michel Savéant name each case; 8 Small Electrodes: why micrometre electrodes show steady currents and nanosecond events; 9 Listening with Many Tones: what an impedance spectrum says beyond the one half circle of P7, and why ten circuits can fit one curve; 10 Layers: how adsorbed molecules and films behave, with hydrogen on platinum as the classic; 11 Bubbles and Slopes: what a Tafel slope can and cannot tell about hydrogen evolution, for T19; 12 Scanning a Current: how a moving tip maps activity, from scanning electrochemical microscopy to droplets; 13 Metals and Ions In and Out: how lithium enters a solid, and which kinetic law it follows; 14 A Fit You Can Defend: how to turn curves into parameters with intervals and blind tests.

**Figures.** (1) Three views of a voltammogram: beaker with three electrodes, concentration profiles near the metal, curve; (2) an interactive sweep where profile and curve move together; (3) two Marcus parabolas with driving force as a handle; (4) rate against overpotential for Butler-Volmer, Marcus and Marcus-Hush-Chidsey on one graph; (5) the flow lines under a rotating disc; (6) peak separation against sweep rate with the working curve of Nicholson; (7) Savéant's zone diagram for catalysis with small voltammograms in each zone; (8) impedance of a simple cell as a half circle and a line, with the parts named; (9) an apparatus drawing of a scanning droplet cell; (10) one Tafel plot fitted over four different ranges with four slopes; (11) corner plot of a Bayesian fit with correlated rate constant and resistance.

**Experiments.** *Landmark data.* Richard Nicholson and Irving Shain, "Theory of Stationary Electrode Polarography" (*Analytical Chemistry* 36, 706, 1964), whose tables you recompute; the free-energy curve of Christopher Chidsey, "Free Energy and Temperature Dependence of Electron Transfer at the Metal-Electrolyte Interface" (*Science* 251, 919, 1991), in which ferrocene on a molecular leash shows a rate that levels off; the fast lithium measurements of David Boyle and co-authors (*ACS Energy Letters* 5, 701, 2020). *Reader's analysis.* A blind set of ten simulated voltammograms with hidden kinetics, noise and resistance; you submit parameters and then see the truth.

**Simulations.** `cv-sim`: implicit finite differences on a growing grid; check: 0.4463 peak current and 57 mV separation. `cottrell`: a potential step; check: current falls as t^(−1/2) with the exact prefactor within 0.1 percent. `marcus-metal`: integrates over the metal's levels; check: Butler-Volmer slope with α = 1/2 at small overpotential, and a flat limit at large. `impedance-lab`: spectra from circuits and from diffusion; check: the Kramers-Kronig relations hold, and break when you add drift. `fit-honestly`: Markov chain fit of voltammograms; check: 95 percent intervals hold the truth in 95 percent of blind sets.

**Misconceptions.** *A reversible wave means a stable product.* It means stable on the time scale of the sweep. *The transfer coefficient is the fraction of the electron that moved.* It is a slope, and Marcus theory shows that it changes with voltage. *A Tafel slope names the mechanism.* Several mechanisms share 120 mV, and transport bends all of them. *A good impedance fit proves the circuit.* Two circuits can have the same spectrum at all frequencies, and Chapter 9 constructs a pair.

**Recent research.** For fifty years engineers wrote Butler-Volmer for lithium cells without a microscopic reason. Yirui Zhang, Dimitrios Fraggedakis and co-authors, "Lithium-ion intercalation by coupled ion-electron transfer" (*Science* 390, eadq2541, 2025), measured many cathode materials and found rates that follow a theory in which the ion's move and the electron's jump happen together. Boyle and co-authors (2020) had shown a Marcus-type curve for lithium metal with microelectrodes at high sweep speed. Ethan Abraham and co-authors, "Effective reorganization energy for electron transfer" (arXiv 2510.10996, 2025, revised December 2026), argue that the barrier in the normal region depends on the electronic coupling, so that the classical parabola is a limit. *Open problems:* rate constants of the same couple on the same metal still differ between laboratories; inner-sphere steps have no theory as simple as Marcus's; the potential that a molecule feels in the double layer is not the potential of the instrument (P25).

**Sources.** Allen J. Bard, Larry R. Faulkner and Henry S. White, *Electrochemical Methods: Fundamentals and Applications*, Wiley, 3rd edition, 2022. Jean-Michel Savéant and Cyrille Costentin, *Elements of Molecular and Biomolecular Electrochemistry*, Wiley, 2nd edition, 2019. Rudolph A. Marcus, "Electron transfer reactions in chemistry. Theory and experiment", *Reviews of Modern Physics* 65, 599, 1993. Noémie Elgrishi and co-authors, "A Practical Beginner's Guide to Cyclic Voltammetry", *Journal of Chemical Education* 95, 197, 2018.

**Lean.** The algebra of the Marcus barrier, (λ + ΔG)²/(4λ), and its maximum of the rate at −ΔG = λ are short proofs. Cottrell's law follows from a solution of the heat equation on a half line, which can be verified by differentiation, while its uniqueness needs growth conditions that Mathlib does not package. Two equivalent circuits with one impedance are an identity of rational functions, and this is the most useful Lean exercise here because it kills a common belief. The integral equation of Nicholson and Shain has numbers and not closed forms; checked interval arithmetic can support 0.4463.

**Links.** Needs P7 and `math3:N9`. Opens P20, P25 and T19. Sensors are in A7, batteries in T15 and M13, photochemical electron transfer in I13, and the inference methods in F8 and `math3:C27`.

### P13 Surface Science

```yaml
code: P13
title: Surface Science
slug: surface-science
shelf: P
level: graduate
prereqs: [P5, P8]
math3: []
phys3: [physics3:C1]
cas: [66]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** Most of the ammonia that feeds the world, and most of the clean-up of car exhaust, happens in a layer one atom thick. This volume teaches you to see that layer. You will learn how to make a surface that is clean for an hour, how to find where each atom sits, what holds a molecule to a metal, and why the few atoms at a step edge can do more than the thousands on the flat.

**Milestone.** You rebuild the oxidation of carbon monoxide on platinum in the form that Jannis Neugebohren and co-authors gave it in 2018. With velocity-resolved data as input you separate the rate on flat terraces from the rate at steps, and you reproduce the published temperature behaviour with a model that has both. You also solve a structure by electron diffraction and state it in nanometres.

**Chapters.** 1 Why Is Clean So Hard?: how long a surface stays clean at a given pressure, why the answer is a few seconds at 10⁻⁶ mbar, and what vacuum buys you; 2 Cutting a Crystal: how atoms arrange on different cuts, how steps and kinks are named, and why some surfaces rebuild themselves; 3 Spots on a Screen: what electron diffraction shows of a surface lattice, the home of LEED, and what its intensities add; 4 Feeling Atoms: how a tip images a surface by tunnelling or by force, and when the picture lies; 5 What Is on It?: how photoelectrons and Auger electrons name the elements and their charge; 6 Weak and Strong: how a molecule first sticks loosely and then bonds, with the crossing that decides whether it splits; 7 What Holds CO on a Metal?: how orbitals and bands make a chemisorption bond, the home of the subject, with the donation picture and the d-band model side by side; 8 Vibrations of the Bound: how infrared light and slow electrons tell top sites from bridge sites; 9 Warming the Crystal: how desorption curves give binding energies and orders, and where the simple analysis fails; 10 Walking and Meeting: how atoms diffuse, repel each other and form islands; 11 The Reaction on the Surface: why most surface reactions join two bound partners, tested on CO with oxygen; 12 One Site at a Time: how a molecular beam and a laser measure the rate of a named kind of site; 13 The Pressure Gap: does a surface at one bar look like a surface in vacuum, with photoemission at working conditions; 14 Oxides, Water and Films: what changes when the solid is not a metal.

**Figures.** (1) Three views of one experiment: a shiny crystal in a chamber, atoms with CO on top, a rate curve; (2) models of the (111), (100) and (110) cuts of platinum with steps, 3D and interactive; (3) a LEED pattern beside the lattice that makes it; (4) an apparatus drawing of an ultra-high vacuum chamber with each tool named; (5) energy against distance for weak and strong binding with the crossing; (6) orbital picture of CO above a metal atom with donation and back-donation; (7) the volcano of binding energy against d-band centre; (8) desorption spectra of CO from flat and stepped platinum; (9) the kinetic trace of velocity-resolved CO₂, slow and fast parts coloured; (10) an energy profile of CO oxidation at a terrace and at a step; (11) photoemission of a working catalyst at rising pressure.

**Experiments.** *Landmark data.* Neugebohren and co-authors, "Velocity-resolved kinetics of site-specific carbon monoxide oxidation on platinum surfaces" (*Nature* 558, 280, 2018); the molecular beam study of CO oxidation on Pt(111) by Charles Campbell, Gerhard Ertl and co-authors (*Journal of Chemical Physics* 73, 5862, 1980). *Reader's analysis.* Index four LEED patterns; fit a set of desorption curves by three methods and compare the energies; fit a published velocity-resolved trace with one and with two sites.

**Simulations.** `leed-pattern`: diffraction from any overlayer; check: the spots of a p(2 × 2) layer at exact half positions. `desorb`: desorption with coverage-dependent energy; check: Redhead's peak temperature for order one within 1 percent. `surface-kmc`: kinetic Monte Carlo on terraces and steps; check: the mean-field rate when diffusion is fast and particles do not interact. `newns-anderson`: one level that meets a band; check: Lorentzian width in the wide-band limit. `clean-time`: gas arrival from kinetic theory; check: about 3 × 10¹⁴ molecules of N₂ per cm² and second at 10⁻⁶ mbar and 300 K.

**Misconceptions.** *A surface is where the bulk stops.* Many surfaces move their atoms; silicon needs a cell 49 times larger. *A tunnelling image shows atoms.* It shows electronic states; an adsorbed atom can look like a hole. *The strongest binding makes the best catalyst.* The volcano has two sides. *One rate constant describes a catalyst.* Chapter 12 finds at least two on one crystal.

**Recent research.** The method of Neugebohren and co-authors (2018) opened a series. Dmitriy Borodin and co-authors, "Quantum effects in thermal reaction rates at metal surfaces" (*Science* 377, 394, 2022), showed that hydrogen atoms that recombine on platinum need quantum statistics even at high temperature. A study of ammonia oxidation on Pd(332) (*ACS Catalysis* 15, 10521, 2025) needed a correction of 0.17 eV to a computed barrier, which shows the size of an honest error. Theory moves as well: Chen Li and co-authors (arXiv 2503.00734, 2025) computed CO oxidation on Pt(111) with a learned potential and found that many trajectories cross the barrier more than once. At working pressure, Christopher Goodwin and co-authors saw iron and ruthenium during ammonia synthesis at up to 1 bar (*Nature* 625, 282, 2024), and Peter Amann and co-authors saw zinc and copper during methanol synthesis (*Science* 376, 603, 2022). An old problem remains useful: standard density functionals put CO on the wrong site of Pt(111), the "CO/Pt(111) Puzzle" of Peter Feibelman and co-authors (2001). *Open problems:* site-resolved rates on oxides; bond energies on metals with an error below 5 kJ/mol; and a bridge from one crystal to a porous pellet.

**Sources.** Gabor A. Somorjai and Yimin Li, *Introduction to Surface Chemistry and Catalysis*, Wiley, 2nd edition, 2010. Kurt W. Kolasinski, *Surface Science: Foundations of Catalysis and Nanoscience*, Wiley, 4th edition, 2019. Anders Nilsson, Lars G. M. Pettersson and Jens K. Nørskov (editors), *Chemical Bonding at Surfaces and Interfaces*, Elsevier, 2008. B. Hammer and J. K. Nørskov, "Why gold is the noblest of all the metals", *Nature* 376, 238, 1995.

**Lean.** The geometry is a rich field: the reciprocal lattice of a two-dimensional lattice, the area ratio of an overlayer as a determinant, and the list of five Bravais lattices in the plane. The Redhead condition for the peak of a desorption curve is one derivative. The mean-field limit of a lattice reaction model is a hard theorem of probability, and P17 explains the simplest case. The bond of CO to platinum has no exact statement; it lives in approximate quantum mechanics.

**Links.** Needs P5, P8 and `physics3:C1`. Opens M22, P23 and P25, and T7 builds on it. Density functional theory is in Q4, the Sabatier principle in T5, photoemission as an analytical tool in A8, and industrial ammonia in T4 and T20.

### P14 Chemical Reaction Dynamics

```yaml
code: P14
title: Chemical Reaction Dynamics
slug: chemical-reaction-dynamics
shelf: P
level: graduate
prereqs: [P5, P6]
math3: []
phys3: [physics3:Q4]
cas: [67]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** A rate constant is an average over all speeds, angles and spins. In this volume you take the average apart. You will follow one atom that hits one molecule, ask from which side it came and how fast the product turns, and compare a full quantum calculation with a measurement that has no free parameter. For small reactions, chemistry comes as near to first principles as it ever does.

**Milestone.** You compute the rate of H + H₂ and its isotopes from the potential surface up: barrier near 0.42 eV, then trajectories, then quantum scattering in reduced dimension, then transition state theory with tunnelling. You compare your curves with the rates that Steven Mielke and co-authors united in "H + H₂ thermal reaction: a convergence of theory and experiment" (2003), and you say at which temperature each method fails.

**Chapters.** 1 One Collision: how do you go from a rate constant to a cross section and back, and what detail the average hides; 2 A Map Without a Hiker: what a potential energy surface is, where it comes from, and why a valley with a pass explains so much; 3 Crossed Beams: how an experiment lets two molecules meet once, and how the product's flight tells the story; 4 Rebound, Strip, Stick: how the angle of the product names the mechanism, from K + CH₃I to long-lived complexes; 5 Push It Where?: when is speed better than vibration for crossing a barrier, with the rules of John Polanyi and their limits; 6 Rolling Balls: what classical trajectories get right, and how they cheat with zero-point energy; 7 The Whole Wave: how quantum scattering is done exactly for three atoms, and what a resonance is, with F + H₂; 8 Through the Hill: when hydrogen tunnels, and how a rate shows it; 9 The Best Surface to Count: why transition state theory gives an upper bound in classical mechanics, and how to move the dividing surface; 10 One Molecule, Much Energy: how RRKM theory counts states, and when a molecule breaks before it has mixed its energy; 11 Straying Atoms: how a fragment can wander off the lowest path and still react, the story of roaming; 12 When Two Surfaces Touch: how conical intersections and a hidden phase change the products; 13 Aiming a Molecule: how lasers line up molecules and choose one spin state, a door to P22; 14 Liquids and Surfaces: what remains of the single collision when the crowd returns.

**Figures.** (1) An interactive potential surface for H + H₂ with a ball that you launch; (2) three views of one reaction: two beams in a chamber, a collision strip, the state-to-state equation; (3) an apparatus drawing of crossed beams with a velocity-map detector; (4) a real product image with rings labelled by quantum state; (5) early and late barriers with the best approach for each; (6) reaction probability against energy with steps and a resonance peak; (7) an Arrhenius graph that bends at low temperature, for H and for D; (8) the roaming path of an H atom around HCO beside the normal path; (9) a double cone with a path around it and the sign change; (10) the fast oscillations in backward H + HD products, theory and experiment; (11) a time line from Eyring and Polanyi in 1931 to stereodynamic control.

**Experiments.** *Landmark data.* Dave Townsend and co-authors, "The Roaming Atom: Straying from the Reaction Path in Formaldehyde Decomposition" (*Science* 306, 1158, 2004); the F + H₂ resonance measured by Minghui Qiu and co-authors (*Science* 311, 1440, 2006); Daofu Yuan and co-authors on the geometric phase in H + HD (*Science* 362, 1289, 2018). *Reader's analysis.* Convert a time-of-flight curve to an energy balance and find the vibrational states; invert a synthetic product image; extract a tunnelling correction from published rates for H and D and test it against `eckart-tunnel`.

**Simulations.** `h3-trajectories`: classical collisions on an analytic H₃ surface; check: total energy and angular momentum constant to 10⁻⁸. `collinear-scatter`: quantum wave packet for three atoms on a line; check: probabilities add up to 1 and agree with published collinear H₃ values. `eckart-tunnel`: exact transmission through one barrier; check: the analytic formula. `rrkm-count`: direct counting of states; check: the Beyer-Swinehart count for a set of small oscillators against brute force. `product-image`: projects and reconstructs a velocity sphere; check: the input angular distribution returns within noise.

**Misconceptions.** *Molecules follow the lowest path.* Trajectories cut corners, and roaming leaves the path altogether. *Tunnelling is exotic.* Below room temperature it carries most of the hydrogen transfer in many reactions. *A transition state is a compound.* It is a surface with no return, in the best case. *More total energy means more reaction.* The kind of energy matters, as early and late barriers show.

**Recent research.** The geometric phase, predicted long ago, was seen in the products of H + HD: Yuan and co-authors (*Science* 2018) above the conical intersection, and later work far below it (*Nature Communications* 2020 and 15, 1698, 2024, at 1.72 eV). Yufeng Wang and co-authors, "Stereodynamical control of the H + HD → H₂ + D reaction through HD reagent alignment" (*Science* 379, 191, 2023), turned the reagent with light and changed the products. Wentao Chen and co-authors resolved spin-orbit partial waves in F + HD (*Science* 371, 936, 2021). For roaming, Tomoyuki Endo and co-authors, "Capturing roaming molecular fragments in real time" (*Science* 370, 1072, 2020), reported fragments of formaldehyde in flight; Debadarshini Mishra and co-authors (*Nature Communications* 15, 6656, 2024) followed roaming H₂ in ionized acetonitrile and question how direct the earlier evidence is. *Open problems:* exact quantum dynamics beyond about six atoms; learned potential surfaces with a trusted error; roaming in solution; and how much of single-collision detail survives in a liquid.

**Sources.** Raphael D. Levine, *Molecular Reaction Dynamics*, Cambridge University Press, 2005. Mark Brouard and Claire Vallance (editors), *Tutorials in Molecular Reaction Dynamics*, RSC Publishing, 2010. Niels E. Henriksen and Flemming Y. Hansen, *Theories of Molecular Reaction Dynamics*, Oxford University Press, 2nd edition, 2018. S. L. Mielke and co-authors, *Physical Review Letters* 91, 063201, 2003.

**Lean.** Energy conservation along Hamilton's equations and Liouville's theorem on phase volume are the ground for the classical upper bound of transition state theory. The bound itself is a neat formal target: every reactive trajectory crosses the dividing surface at least once. The unitarity of a finite scattering matrix is easy linear algebra, while the existence of the scattering operator for three atoms needs analysis that Mathlib lacks. The sign change around a conical intersection has a small exact model, a real symmetric 2 × 2 matrix, that a reader can finish in a week.

**Links.** Needs P5, P6 and `physics3:Q4`. Opens P22 and P24. The quantum theory of rates is in Q6, tunnelling with many atoms in Q16, learned surfaces in Q10, and reactions in the sky in E17.

### P15 Magnetic Resonance

```yaml
code: P15
title: Magnetic Resonance
slug: magnetic-resonance
shelf: P
level: graduate
prereqs: [P5, A2]
math3: [math3:N8]
phys3: [physics3:Q3]
cas: [73, 77]
pages: 480
status: planned
state: 2026-12
```

**Why read it.** A proton in a magnet is a small clock with a voice so weak that the thermal energy around it is ten thousand times larger. Yet that voice draws the structure of proteins and the inside of a knee. You will learn why a pulse sequence works, step by step, so that you can read any new sequence and write your own. The book A2 tells you what a spectrum means; this one tells you why it exists.

**Milestone.** You write down the spin Hamiltonian of a small molecule, choose a sequence of pulses, and compute the two-dimensional spectrum that a real spectrometer gives, with the right peak positions, signs and intensities. As a test you derive the gain that polarization transfer gives to ¹³C, the ratio 3.98 of the two magnetic constants, and find it in measured data.

**Chapters.** 1 A Compass That Turns: why a spin precesses instead of lining up, and why the signal is so small; 2 Pulses: how a radio field tips the magnetization, seen from a turning frame, and what phase means; 3 The Echo: how Erwin Hahn made a lost signal come back in 1950, and what it says about time; 4 Three Numbers from Quantum Mechanics: where shift, coupling and dipolar interaction come from, joined in one Hamiltonian; 5 Two Spins: why the arrow picture breaks, and how product operators replace it; 6 Handing Over: how coupling moves order from a strong nucleus to a weak one; 7 The Second Dimension: how Jean Jeener's idea and Richard Ernst's work turned one time into two, and what a cross peak proves; 8 Choosing Paths: how phase cycles and gradients keep one pathway and kill the rest; 9 Forgetting: how motion causes relaxation, why T₁ and T₂ differ, and how the nuclear Overhauser effect measures distance; 10 Large Molecules: how two relaxation mechanisms can cancel, the TROSY idea; 11 Solids: why spinning at 54.74° sharpens lines, and how to bring back the couplings that you removed; 12 The Electron's Turn: how electron spin resonance measures radicals and distances of 2 to 8 nm; 13 Making Spins Shout: how electrons, light and parahydrogen raise a signal ten thousand times, a door to P26; 14 Pictures: how gradients make an image, and how computers design pulses.

**Figures.** (1) Three views of resonance: the magnet and the tube, the turning arrows, the line; (2) an interactive sphere where you apply pulses and watch the arrow; (3) runners on a track as an echo, beside the real decay; (4) a "score" of a pulse sequence with each line explained; (5) product operators as a map of rooms joined by couplings; (6) coherence pathways as a railway plan; (7) T₁ and T₂ against the speed of tumbling; (8) an apparatus drawing cut through a probe and a 28.2 T magnet; (9) powder patterns at 0, 5, 20 and 160 kHz spinning; (10) distance distribution between two spin labels in a protein; (11) energy levels of an electron and a proton with the pumped transitions.

**Experiments.** *Landmark data.* E. L. Hahn, "Spin Echoes" (*Physical Review* 80, 580, 1950); Konstantin Pervushin and co-authors on TROSY (*PNAS* 94, 12366, 1997); Jan Ardenkjær-Larsen and co-authors, "Increase in signal-to-noise ratio of > 10,000 times in liquid-state NMR" (*PNAS* 100, 10158, 2003). *Open data.* Raw time signals from the Biological Magnetic Resonance Data Bank and from public benchtop data sets. *Reader's analysis.* Process a raw two-dimensional data set by hand from time signal to peaks; measure T₁ and T₂ from an array; fit an exchange process between two shapes of N,N-dimethylformamide.

**Simulations.** `spin-sim`: density matrix for up to ten spins with any sequence; check: trace constant, and the strong-coupling pattern of an AB pair against the exact formula. `bloch-ball`: arrow picture with relaxation; check: null of inversion recovery at T₁ ln 2. `two-d`: builds COSY and HSQC data and their transforms; check: cross peaks only between coupled spins. `magic-spin`: powder average under spinning; check: the isotropic line plus side bands at multiples of the spin rate, and no first-order dipolar width at 54.74°. `pulse-design`: gradient search for a robust pulse; check: gradient against finite differences to 10⁻⁶.

**Misconceptions.** *Spins line up with the field.* The excess is a few in 100,000 at common fields; the arrow is an average. *T₂ is the time until the energy is gone.* T₂ loses phase, T₁ exchanges energy. *A cross peak means that two atoms are bonded.* It means what the sequence was built to show. *More field is always better.* Relaxation by shift anisotropy grows with the square of the field, and TROSY has a best field.

**Recent research.** Two races go on. The first is to higher field and faster spinning: commercial magnets reach 1.2 GHz for protons (28.2 T), and spinning at 160 kHz gives proton-detected spectra of solid proteins; Nakajima and co-authors (*Chemical Communications* 62, 16717, 2026) used less than 1 mg in a 0.4 mm rotor. The second is to small and cheap: nuclear resonance without a strong magnet reads couplings instead of shifts, and in 2026 a diamond magnetometer with a sensitivity of 13 pT/√Hz resolved the J-spectrum of acetonitrile (*Communications Chemistry* 2026). Bridges between them are enhanced signals: reversible exchange with parahydrogen (Ralph Adams and co-authors, *Science* 323, 1708, 2009) reached the body of a living mouse with ¹³C pyruvate (Henri de Maissin and co-authors, *Angewandte Chemie International Edition* 2023). *Open problems:* a full theory of electron-to-nucleus transfer in real glasses; automatic assignment of crowded solid spectra with a stated error; relaxation from simulation without a fitted scale.

**Sources.** Malcolm H. Levitt, *Spin Dynamics: Basics of Nuclear Magnetic Resonance*, Wiley, 2nd edition, 2008. James Keeler, *Understanding NMR Spectroscopy*, Wiley, 2nd edition, 2010. Richard R. Ernst, Geoffrey Bodenhausen and Alexander Wokaun, *Principles of Nuclear Magnetic Resonance in One and Two Dimensions*, Oxford University Press, 1987. Charles P. Slichter, *Principles of Magnetic Resonance*, Springer, 3rd edition, 1990. Arthur Schweiger and Gunnar Jeschke, *Principles of Pulse Paramagnetic Resonance*, Oxford University Press, 2001.

**Lean.** Few subjects fit so well: a few spins are finite matrices. Lean can check the commutators of spin operators, the cyclic rule for product operators, the fact that a 180° pulse refocuses shifts and leaves the coupling of two like spins, and the zero of 3cos²θ − 1 at the magic angle. The bound on polarization transfer is a statement about eigenvalues under unitary change, with the sorted spectra as the answer, a fine project on `math3:A17`. Relaxation theory averages over a random bath, and its second-order step has no formal version that we know.

**Links.** Needs P5, A2, `math3:N8` and `physics3:Q3`. Opens P26 and I14. Structures by NMR stay in A2 and B7, medical images in `physics3:B5`, and quantum information with spins in `physics3:Q5`.

### P16 Laser and Ultrafast Spectroscopy

```yaml
code: P16
title: Laser and Ultrafast Spectroscopy
slug: laser-and-ultrafast-spectroscopy
shelf: P
level: graduate
prereqs: [P5]
math3: []
phys3: [physics3:E7]
cas: [73]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** A molecule turns in a picosecond, shakes in a hundredth of that, and moves an electron faster still. No shutter and no wire is so quick, so chemists let one flash of light start the clock and a second flash read it. You will learn how such flashes are made, why the order of the pulses decides what you see, and how a spectrum with two frequency axes shows which parts of a molecule talk to each other.

**Milestone.** You take the two-dimensional infrared spectrum of a molecule with two coupled carbonyl groups and recover the coupling and the angle between the groups, and you predict the spectrum back from these two numbers. Then you use the same tools on the famous beats of a photosynthetic protein, and you decide from data at two temperatures whether they come from electrons or from vibrations.

**Chapters.** 1 Light in Step: what makes laser light different from a lamp, and how many colours in step make a pulse of 10 fs; 2 Making and Measuring a Flash: how do you time something when nothing is faster, with the pulse as its own ruler; 3 One Language: how a density matrix and paths of light and matter describe every experiment of the volume; 4 Start and Look: what a transient absorption map contains, how to split it into bleach, emission and new absorption, and how global fits mislead; 5 A Wave That Runs: what Ahmed Zewail saw in ICN and NaI, and why a molecule can swing in step; 6 Why Lines Are Broad: how an echo tells slow disorder from fast motion; 7 Two Colours at Once: how a second frequency axis shows coupling and exchange, the core of the volume; 8 Proteins in the Infrared: how the amide band reports shape and how water moves around it; 9 Coloured Aggregates: when neighbouring dyes share an excitation, and what a leaf does with it; 10 The Beats That Were Not: how the claim of long quantum coherence in photosynthesis rose from 2007 and was corrected by 2020; 11 Surfaces Only: why sum frequency light ignores the bulk, a tool for P23 and P25; 12 Raman with Help: how stimulated and surface-enhanced Raman reach short times and few molecules; 13 New Lamps: how X-ray and attosecond pulses watch one element or one electron, for P24; 14 From Signal to Claim: how to report a time constant with its instrument, its noise and its model.

**Figures.** (1) A logarithmic ruler of time from the attosecond to the second, with a chemical event at each step; (2) an apparatus drawing of a pump and probe table with a delay stage, 1 µm marked as 6.7 fs of double path; (3) three views of a pump-probe run: the table, the molecule at three delays, the decay curve; (4) potential curves of NaI with the running wave and the signal steps; (5) a double-sided diagram explained like a comic strip; (6) an interactive two-dimensional spectrum of two oscillators with coupling, angle and disorder as sliders; (7) the change of a peak from cigar to circle as memory fades; (8) the amide band for helix and sheet; (9) the pigments of the Fenna-Matthews-Olson protein, 3D; (10) the beats of 2007 beside the data of 2017; (11) the sum frequency geometry at a water surface.

**Experiments.** *Landmark data.* The NaI experiment of Zewail's group (1988 to 1989); Gregory Engel and co-authors, "Evidence for wavelike energy transfer through quantum coherence in photosynthetic systems" (*Nature* 446, 782, 2007), read together with Hong-Guang Duan and co-authors (*PNAS* 114, 8493, 2017); Michael Cowan and co-authors on the lost memory of liquid water (*Nature* 434, 199, 2005). *Reader's analysis.* Fit one transient absorption set with two, three and four components and learn to stop; extract a frequency memory function from peak shapes; remove the instrument response from a decay. *At the bench, supervised.* Laser class 4 work happens only in a trained laboratory with interlocks and goggles, so the volume gives raw data for each method.

**Simulations.** `pulse-maker`: adds modes in step and passes them through glass; check: time-bandwidth product 0.441 for a Gaussian pulse. `pump-probe`: density matrix of a three-level molecule; check: zero signal without the pump and total population 1. `nai-wave`: wave packet on two crossed curves; check: norm conserved to 10⁻⁸ and a period near 1.3 ps. `two-d-ir`: response functions for coupled oscillators; check: the cross peak vanishes at zero coupling, and the peak pairs give back the input. `memory-loss`: random frequency jumps with a chosen memory; check: Kubo's exact line shape at both limits.

**Misconceptions.** *A short pulse has one colour.* The product of width and duration has a floor. *An oscillation in the data is quantum coherence of electrons.* Vibrations in the ground state give the same beats. *The number of time constants is the number of species.* A smooth relaxation can need three. *The probe only watches.* Its own artefacts fill the first 100 fs.

**Recent research.** The largest correction of the field is part of the course: "Quantum biology revisited" by Jianshu Cao and co-authors (*Science Advances* 6, eaaz4888, 2020) concludes that the long-lived beats in photosynthetic complexes come mainly from vibrations. In liquid water, Shuai Li and co-authors, "Attosecond-pump attosecond-probe x-ray spectroscopy of liquid water" (*Science* 2024), froze nuclear motion by speed and found that a split X-ray line comes from moving hydrogen atoms, not from two structures of the liquid. Taran Driver and co-authors, "Attosecond delays in X-ray molecular ionization" (*Nature* 632, 762, 2024), timed electrons that leave nitric oxide. The attosecond methods themselves received the Nobel Prize in Physics in 2023 (Pierre Agostini, Ferenc Krausz, Anne L'Huillier). *Open problems:* unique inversion of two-dimensional spectra to structures; electronic motion that chemists can use, and not only see; reliable spectra from simulation for flexible molecules in water.

**Sources.** Peter Hamm and Martin Zanni, *Concepts and Methods of 2D Infrared Spectroscopy*, Cambridge University Press, 2011. Shaul Mukamel, *Principles of Nonlinear Optical Spectroscopy*, Oxford University Press, 1995. Minhaeng Cho, *Two-Dimensional Optical Spectroscopy*, CRC Press, 2009. Ahmed H. Zewail, "Femtochemistry: Atomic-Scale Dynamics of the Chemical Bond", *Journal of Physical Chemistry A* 104, 5660, 2000.

**Lean.** The time and bandwidth limit is the uncertainty inequality of Fourier analysis, a true target for Lean with growing support in Mathlib. For two coupled oscillators the recovery of coupling and angle is an algebraic inverse problem, and Lean can show that the answer is unique up to a sign, which tells the experimenter what the spectrum cannot decide. Perturbation series for the response need operator exponentials in finite dimension, which exist. The random line shape needs a stochastic integral; Mathlib's support for it is new and thin in 2026.

**Links.** Needs P5 and `physics3:E7`. Opens P21 and P24. Calculated excited states come from Q8, conical intersections from P14 and Q6, routine Raman and infrared from A9, and X-ray sources from A18 and `physics3:E13`.

### P17 Reaction Networks and Stochastic Chemistry

```yaml
code: P17
title: Reaction Networks and Stochastic Chemistry
slug: reaction-networks-and-stochastic-chemistry
shelf: P
level: graduate
prereqs: [P6]
math3: [math3:N10, math3:P4]
phys3: [physics3:T5]
cas: [67]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** Take the arrows of a chemical scheme and forget the chemistry for a moment. What can you say from the drawing alone, before you know one rate constant? The answer is a surprise: sometimes everything. A count of dots, arrows and dimensions can guarantee one stable steady state, or rule out oscillation, whatever the constants are. This volume teaches that theory, and then shows what happens when the beaker holds fifty molecules and chance takes over.

**Milestone.** You prove the deficiency zero theorem of Martin Feinberg, Fritz Horn and Roy Jackson in the form that a weakly reversible network of deficiency zero has exactly one positive steady state in each compatibility class, and that this state is locally stable, for all rate constants. You compute the deficiency of 20 networks by hand and by program. Then you simulate the same networks molecule by molecule, find the product of Poisson distributions that Anderson, Craciun and Kurtz proved in 2010, and watch fluctuations shrink as one over the square root of the volume.

**Chapters.** Part I The Drawing. 1 Dots and Arrows: how does a reaction scheme become a graph and two matrices, and which totals never change; 2 Mass Action: what the drawing says about motion, why amounts stay positive, and when a trajectory can run away; 3 Balance: how detailed balance differs from the weaker balance of complexes, and what thermodynamics demands; 4 Counting to Zero: what the deficiency counts, the home of the theorem, with a proof in five steps; 5 One More: what deficiency one allows, and which small networks can switch; 6 Many States or One: how signs of a determinant exclude or permit a second steady state; 7 Networks That Tick: when a network oscillates, from Lotka to the Brusselator, and why two species with only two-body steps need care; 8 A Shield Against Noise: how a structure can hold one concentration fixed against all changes of total amounts. Part II The Dice. 9 One Molecule at a Time: how chance enters, what the master equation says, and the few cases that can be solved; 10 Gillespie's Two Dice: how to draw exact random histories, the home of the algorithm; 11 The Bridge: how Thomas Kurtz showed that large volumes return the smooth equations, and what the first correction is; 12 When Chance Decides: how a small system leaves one state for another that the smooth equations call stable, and how genes use it. Part III The Use. 13 Which Constants Can You Know?: when data cannot tell two networks apart, and how to reduce a model; 14 Building with Reactions: how networks compute, copy themselves and grow, the entrance to X4 and X1.

**Figures.** (1) Three views of one network: a flask, a graph of complexes, a system of equations; (2) the space of three amounts cut by a plane of constant total, with trajectories that stay in it; (3) deficiency as a gap between two counts, drawn for four networks; (4) an interactive editor: draw a network and see deficiency, reversibility and verdict; (5) level curves of the free-energy-like function with trajectories that always go down; (6) the two-state switch as a folded curve; (7) the orbit of the Brusselator with its birth as a parameter moves; (8) one history of 50 molecules above the smooth solution; (9) histograms of a birth and death network on the exact Poisson line; (10) two valleys with a rare jump between them; (11) a map of proved, claimed and open theorems in December 2026.

**Experiments.** *Landmark data.* Michael Elowitz and co-authors, "Stochastic Gene Expression in a Single Cell" (*Science* 297, 1183, 2002), where two colours separate two kinds of noise; Sergey Semenov and co-authors, "Autocatalytic, bistable, oscillatory networks of biologically relevant organic reactions" (*Nature* 537, 656, 2016), a designed oscillator in a flow reactor; Guy Shinar and Martin Feinberg, "Structural Sources of Robustness in Biochemical Reaction Networks" (*Science* 327, 1389, 2010), checked against bacterial data. *Reader's analysis.* Split published two-colour cell data into intrinsic and extrinsic noise; test which of 200 curated models of the BioModels database have deficiency zero.

**Simulations.** `crn-count`: reads a network and gives rank, linkage classes and deficiency in exact integer arithmetic; check: published values for the Edelstein network (deficiency one) and 20 others. `gillespie`: exact histories; check: a birth and death network gives the Poisson law with mean equal to birth over death rate. `kurtz-limit`: compares histories with the smooth equation for growing volume; check: the error falls with slope −1/2 on a log-log graph. `product-form`: long runs of a deficiency zero network; check: the product of Poisson distributions restricted to the conserved totals. `schlogl-jump`: a one-species switch; check: exact mean jump time from the linear system of the master equation.

**Misconceptions.** *Bigger networks behave worse.* Size is not the point; a network with 100 species and deficiency zero is calm. *The smooth equation is the average of the random one.* Only for first-order networks; with pairs the two differ at small numbers. *A steady state is an equilibrium.* A flow can hold a state that makes entropy all the time. *Noise is measurement error.* The two-colour experiment sees it inside one cell.

**Recent research.** For half a century the central question was the global attractor conjecture: do trajectories of a complex-balanced network reach their steady state from everywhere? David Anderson proved it in 2011 for one linkage class. Gheorghe Craciun posted a proof for all cases in 2015 (arXiv 1501.02860), and the latest major revision is of September 2026; we found no journal version. In 2026 the activity grew: OpenAI published "Boundedness and persistence of weakly reversible mass-action systems", a proof produced by an internal model; Peng, Deng, Zou and Li (arXiv 2611.36789) proved that weakly reversible stochastic networks are positive recurrent, with a key bound checked in Lean; and Jiangtao Liu and Pengtao Huang (arXiv 2612.13307) gave a formal proof of global convergence for deficiency zero. All of these are preprints or releases of 2026, and independent review was not complete in December 2026. In the laboratory, Mathieu Baltussen and co-authors used the formose network as a computer (*Nature* 631, 549, 2024), and Alex Blokhuis and co-authors classified the motifs of autocatalysis (*PNAS* 117, 25230, 2020). *Open problems:* persistence beyond weak reversibility; which networks oscillate for some constants; error bounds for simulation shortcuts; and learning a network from noisy data.

**Sources.** Martin Feinberg, *Foundations of Chemical Reaction Network Theory*, Springer, 2019. David F. Anderson and Thomas G. Kurtz, *Stochastic Analysis of Biochemical Systems*, Springer, 2015. Daniel T. Gillespie, "Exact stochastic simulation of coupled chemical reactions", *Journal of Physical Chemistry* 81, 2340, 1977. Thomas G. Kurtz, "The Relationship between Stochastic and Deterministic Models for Chemical Reactions", *Journal of Chemical Physics* 57, 2976, 1972. David F. Anderson, Gheorghe Craciun and Thomas G. Kurtz, "Product-Form Stationary Distributions for Deficiency Zero Chemical Reaction Networks", *Bulletin of Mathematical Biology* 72, 1947, 2010.

**Lean.** This is the strongest Lean target of the shelf, and much of it exists in December 2026. The open project crnt-lean (Lean 4 with Mathlib, no `sorry` in its default import, and an automatic audit of axioms) covers Birch's theorem, results for deficiency zero and deficiency one, complex balance, and the product-form law; its path-space limit theorems are incomplete. Ripple (Ho-Lin Chen and Xiang Huang, arXiv 2607.13531, 2026) has a checked mean-field theorem of Kurtz and results on computing with networks, and its authors report that the work exposed gaps in published proofs. The reader's path is: deficiency as a rank, positivity of trajectories, the entropy-like function that never rises, then one of these proofs read line by line. What a reader must still judge: whether the formal statement says what the paper says. No Lean file says that a real beaker obeys mass action.

**Links.** Needs P6, `math3:N10`, `math3:P4` and `physics3:T5`. Uses `math3:D3` for graphs and points to `math3:G39` for toric geometry. Opens M21, X1, X4 and X5. Enzyme networks are in B6, patterns in space in `physics3:M12`, and entropy production in `physics3:T9`.

### P18 Phase Equilibria, Calorimetry and Applied Thermodynamics

```yaml
code: P18
title: Phase Equilibria, Calorimetry and Applied Thermodynamics
slug: phase-equilibria-calorimetry-and-applied-thermodynamics
shelf: P
level: graduate
prereqs: [P6]
math3: [math3:C4]
phys3: []
cas: [68, 69]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** An engineer who designs a solder, a distillation column or a pipe for captured carbon dioxide asks one question first: which phases will be there? This volume teaches you to answer with a calculation whose every number comes from a measurement that you can name. It is also a book about trust. You will learn why some heats of formation are known to a few hundredths of a kilojoule per mole, how a network of old measurements found its own bad members, and when a table should not be believed.

**Milestone.** From one Gibbs energy model with a handful of parameters you compute the full silver and copper phase diagram: the lowest melting mixture lies near 780 °C with about 40 percent copper atoms, and each solid dissolves only a little of the other. You then compute the boiling diagram of ethanol with water and its azeotrope at 78.2 °C and 1 atm, and the liquid and vapour of carbon dioxide with decane under pressure.

**Chapters.** 1 The Lowest Tangent: why nature picks the convex hull of the Gibbs energy, and how one straight line gives two phases; 2 Measuring Heat Well: how adiabatic, combustion and scanning calorimeters work, and which error each one hides; 3 Heats That Check Each Other: how a network of thousands of reactions gives better values than any single experiment, and catches the wrong one; 4 The Third Law in Practice: how entropies come from heat capacities near 0 K, and how both routes to one number are compared; 5 Fluids Under Pressure: how cubic equations of state work, why they still design plants, and where they miss; 6 Reference Fluids: how the formulation for water reaches parts per million, and what it is based on; 7 Liquids That Mix Badly: how activity models such as NRTL and UNIQUAC store a measurement, and what they may predict; 8 Columns and Corners: why ethanol cannot be distilled dry, and how residue maps show which cuts are possible; 9 Chains, Bonds and Charges: how molecular theories of the SAFT kind describe polymers, water and ionic liquids; 10 Metals and Salts: how the CALPHAD method joins data and models into one database, for M8 and M23; 11 Many Components: how software finds stable phases among hundreds, and how it can miss one; 12 Close to the Edge: what happens near a critical point, where all smooth equations fail in the same way; 13 Phases from Atoms: how free energies come from simulation and from learned potentials, with ice as the test; 14 Data with a Birth Certificate: how to judge, combine and publish numbers.

**Figures.** (1) Three views of melting an alloy: a cooling pan, the atoms, two curves with their common tangent; (2) an interactive pair of Gibbs curves that draws the phase diagram as temperature moves; (3) the silver and copper diagram, calculated, with measured points; (4) an apparatus drawing of an adiabatic calorimeter; (5) a scanning calorimetry trace with a glass step, a crystallization peak and a melting peak; (6) a thermochemical network as a web, with one suspicious strand in red; (7) isotherms of carbon dioxide from three equations against reference data; (8) the ethanol and water boiling diagram with staircase steps of a column; (9) the critical region with the flattened curve of real fluids; (10) the phase diagram of water from a learned potential over the measured one.

**Experiments.** *Landmark data.* The Active Thermochemical Tables of Branko Ruscic and co-workers at Argonne, whose version 1.220 covers 3,444 species (2025); Wolfgang Wagner and Andreas Pruß, "The IAPWS Formulation 1995 for the Thermodynamic Properties of Ordinary Water Substance for General and Scientific Use" (*Journal of Physical and Chemical Reference Data* 31, 387, 2002). *Reader's analysis.* Test a published set of vapour and liquid data with the Gibbs-Duhem relation and find the set that fails; build a network of 15 reactions, plant one wrong enthalpy, and find it by weighted least squares; assess a binary alloy from ten points and then add the eleventh.

**Simulations.** `hull`: lower convex hull of sampled Gibbs curves; check: an ideal solution never separates, and a regular solution separates below T = Ω/(2R). `alloy-map`: computes a binary diagram; check: the silver and copper eutectic within 5 K of the assessed value. `flash`: splits a mixture at given temperature and pressure; check: mass balance to 10⁻¹² and equal fugacities. `heat-web`: least squares on a network of reactions; check: Hess's law around each loop. `ising-critical`: a small fluid model near its critical point; check: the exponent 1/8 in two dimensions, against 1/2 of a cubic equation.

**Misconceptions.** *A phase diagram is measured line by line.* Most published ones are a model with data. *The minimum of G of each phase tells which is stable.* The common tangent decides, and it seldom touches a minimum. *A cubic equation with a good fit predicts mixtures.* It needs a mixture parameter, and the volume shows a case with the wrong sign. *Two tables that agree confirm each other.* They may share one old source.

**Recent research.** Thermochemical networks keep correcting tables. Ruscic and David Bross found in 2025 that the enthalpy of formation of the gaseous boron atom is 570.5 ± 0.6 kJ/mol at 298.15 K, below the value near 575 that some earlier analyses preferred (*Chemical Physics Letters* 862, 141841), and in 2026 the group revised the sulfur atom to 279.10 ± 0.12 kJ/mol. On the side of simulation, Linfeng Zhang and co-authors, "Phase Diagram of a Deep Potential Water Model" (*Physical Review Letters* 126, 236001, 2021), and Aleks Reinhardt and Bingqing Cheng, "Quantum-mechanical exploration of the phase diagram of water" (*Nature Communications* 12, 588, 2021), computed the ices from quantum-trained potentials. Zi-Kui Liu reviewed how density functional results feed alloy databases (*Acta Materialia* 200, 745, 2020, with an erratum of 2025). *Open problems:* error bars that travel from data to the finished diagram; magnetic and disordered phases from first principles; equations of state for mixtures with hydrogen or captured carbon dioxide at the accuracy that custody transfer asks for.

**Sources.** Hans Leo Lukas, Suzana G. Fries and Bo Sundman, *Computational Thermodynamics: The Calphad Method*, Cambridge University Press, 2007. John M. Prausnitz, Rüdiger N. Lichtenthaler and Edmundo Gomes de Azevedo, *Molecular Thermodynamics of Fluid-Phase Equilibria*, Prentice Hall, 3rd edition, 1999. Mats Hillert, *Phase Equilibria, Phase Diagrams and Phase Transformations: Their Thermodynamic Basis*, Cambridge University Press, 2nd edition, 2008.

**Lean.** Here the mathematics is convexity, and Mathlib is strong in it. The minimum of a mixture's Gibbs energy at fixed composition is the lower convex envelope; by Carathéodory's theorem at most n phases are needed for n components at fixed temperature and pressure; a regular solution has two minima exactly when Ω > 2RT. All three are within reach, and `math3:C17` prepares them. A certificate for a computed phase split (a tangent plane that lies below all curves on a grid with a Lipschitz bound) would let Lean check software output. Critical exponents of real fluids have no proof on paper, so none in Lean.

**Links.** Needs P6 and `math3:C4`. Opens M23. Ice and its phases go on in P23, polymer mixtures in M4, computed heats of formation in Q14, and uncertainty in `math3:C27`.

### P19 Photophysics and Radiation Chemistry

```yaml
code: P19
title: Photophysics and Radiation Chemistry
slug: photophysics-and-radiation-chemistry
shelf: P
level: graduate
prereqs: [P9, P10]
math3: []
phys3: []
cas: [8, 74]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** One fast electron passes through a glass of water and in a millionth of a second the water holds hydrogen, peroxide and radicals. One photon enters a crystal of tetracene and two excitations come out. Both stories are about a deposit of energy and the race to spend it. This volume follows the race from the first femtosecond to the last microsecond, for light and for radiation with the same tools, because lamps, solar cells and tumour treatment depend on who wins.

**Milestone.** You follow one deposit of energy in water from 1 fs to 1 µs with a track simulation and arrive at the measured yields: about 2.7 hydrated electrons and 2.7 hydroxyl radicals for each 100 eV absorbed in neutral water. In the second half you take the decay data of a light-emitting molecule and decide between three mechanisms, among them one in which the singlet lies below the triplet against a rule that students learn by heart.

**Chapters.** 1 Two Ways to Pay: how does a photon spend its energy in one molecule while a fast particle leaves a trail, and what a yield means for each; 2 The Speed of Going Dark: why excited molecules lose energy faster when the gap is small, the energy gap law; 3 Crossing Spin: how singlet turns into triplet, and what heavy atoms and shape do to the rate; 4 Harvesting the Dark Ones: why three quarters of the excitations in a lamp made by current are triplets, and how phosphors and delayed fluorescence recover them; 5 The Rule Upside Down: can a singlet lie below its triplet, and what follows for light sources; 6 One Becomes Two: how singlet fission splits an excitation, and how fusion joins two; 7 Excitons on the Move: how excitation travels in a solid, by hops or by waves, and where it ends; 8 The First Picosecond of Radiation: how an ionized water molecule loses a proton in tens of femtoseconds, and what the pair left behind does; 9 The Electron in Water: what a hydrated electron looks like, with the cavity picture and its critics; 10 Tracks and Spurs: how yields depend on the kind of particle, and why close radicals find each other; 11 Pulse Radiolysis: how a flash of electrons gave chemistry thousands of rate constants, from Hart and Boag in 1962; 12 Radiation at Work: how it makes cables, sterilizes instruments and ages reactor water; 13 Cells and Dose: how radicals break DNA, and why dose rate may matter; 14 Fast Dose: what FLASH irradiation does to oxygen and radicals, and why no mechanism has won.

**Figures.** (1) Three views of a radiation spur: a glass vial that turns colour, molecules along a track, the reaction list; (2) a time line from 10⁻¹⁶ to 10⁻⁶ s with an event at each decade; (3) an interactive energy level scheme with fission, fusion and delayed glow; (4) orbitals of an inverted-gap molecule with no overlap of the two; (5) two tetracene molecules that share one excitation; (6) a simulated electron cloud in its water cage; (7) the absorption of the hydrated electron, broad with a top near 720 nm; (8) tracks of an electron, a proton and an alpha particle on one scale; (9) an apparatus drawing of a pulse radiolysis line; (10) yields against time from 1 ps to 1 µs with data from several laboratories; (11) survival of cells against dose at two dose rates, from published work.

**Experiments.** *Landmark data.* Edwin Hart and Jack Boag, "Absorption Spectrum of the Hydrated Electron in Water and in Aqueous Solutions" (*Journal of the American Chemical Society* 84, 4090, 1962); Zhi-Heng Loh and co-authors, "Observation of the fastest chemical processes in the radiolysis of water" (*Science* 367, 179, 2020); Hiroki Uoyama and co-authors, "Highly efficient organic light-emitting diodes from delayed fluorescence" (*Nature* 492, 234, 2012). *Reader's analysis.* Fit a two-part decay to the three-state model and find which rates the data fix and which they do not; combine rate constants from the Notre Dame Radiation Laboratory tables into a prediction of hydrogen peroxide in irradiated water.

**Simulations.** `track-water`: random ionizations and diffusing radicals; check: yields near 2.7 for the electron and 2.7 for OH per 100 eV at 1 µs, and atoms balanced. `three-state`: singlet, triplet and ground state; check: prompt and delayed yields from the exact eigenvalues. `fission-spin`: triplet pairs in a magnetic field; check: Merrifield's change of sign with field. `exciton-hop`: walkers in a film; check: diffusion length √(Dτ). `radiolysis-kinetics`: thirty reactions in closed water; check: hydrogen reaches a plateau when it is added first, as reactor chemists use it.

**Misconceptions.** *Radiation heats the water and this breaks it.* A lethal dose warms a body by about a thousandth of a degree. *A triplet cannot emit.* Phosphors with iridium do it in a microsecond. *Two excitations from one photon break energy conservation.* Each has less than half. *All dose is equal if the number of gray is equal.* Tracks and rates differ.

**Recent research.** Markus Einzinger and co-authors coupled tetracene to silicon through a thin oxynitride layer and reported a combined yield of about 133 percent (*Nature* 571, 90, 2019). Naoya Aizawa and co-authors (*Nature* 609, 502, 2022) made emitters whose singlet lies below the triplet. For water, simulations led by Ali Hassanali show how light makes a hydrated electron ("Simulating the Photochemical Birth of the Hydrated Electron in Liquid Water", *Nature Communications* 17, 3764, 2026), while the shape of the electron remains in dispute (arXiv 2508.03318, 2025, argues against the simple cavity). Vincent Favaudon and co-authors (*Science Translational Medicine* 2014) opened FLASH radiotherapy: a dose given in a fraction of a second spared normal tissue in mice. In December 2026 Praßelsperger and co-authors, "Direct capture of the electron cycle in water under extreme proton dose-rates" (*Nature Communications* 17, 12513), measured the electron itself under such rates. *Open problems:* the mechanism of FLASH; blue emitters that live long; fission that pays in a real solar cell; and chemistry of water in the first 50 fs.

**Sources.** John W. T. Spinks and Robert J. Woods, *An Introduction to Radiation Chemistry*, Wiley, 3rd edition, 1990. Nicholas J. Turro, V. Ramamurthy and Juan C. Scaiano, *Modern Molecular Photochemistry of Organic Molecules*, University Science Books, 2010. Anna Köhler and Heinz Bässler, *Electronic Processes in Organic Semiconductors: An Introduction*, Wiley-VCH, 2015. George V. Buxton, Clive L. Greenstock, W. Phillip Helman and Alberta B. Ross, "Critical Review of Rate Constants for Reactions of Hydrated Electrons, Hydrogen Atoms and Hydroxyl Radicals in Aqueous Solution", *Journal of Physical and Chemical Reference Data* 17, 513, 1988.

**Lean.** The three-state model is a linear system with two negative eigenvalues, and Lean can show it and derive prompt and delayed yields. A more useful theorem says that a two-part decay fixes only some combinations of the four rates; it is a statement about a map that is not injective. Radicals that diffuse and react in pairs lead to stochastic processes with coagulation, where Mathlib offers little. The energy gap law is an asymptotic estimate of an overlap integral, possible and long.

**Links.** Needs P9 and P10. It feeds M9 and M14 (light emitters and solar cells), T16 (reactor water), B24 (dose at the scale of a cell) and T22. The physics of dose is in `physics3:B5` and `physics3:B9`, track structure methods in `math3:C13`.

## Research

### P20 Electron Transfer and Proton-Coupled Electron Transfer

```yaml
code: P20
title: Electron Transfer and Proton-Coupled Electron Transfer
slug: electron-transfer-and-proton-coupled-electron-transfer
shelf: P
level: research
prereqs: [P12, Q6]
math3: []
phys3: []
cas: [72, 74]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** When you breathe, when a leaf splits water and when a fuel cell runs, electrons and protons travel together and often in one step. Neither the theory of the electron alone nor the chemistry of the acid alone describes that step. You will learn a theory in which the proton is a wave that must overlap with itself, and you will meet a result that surprised the field in 2019: give such a reaction more driving force and it can become slower.

**Milestone.** You reproduce the inverted region for coupled transfer from published data. Giovanny Parada and co-authors made three anthracene, phenol and pyridine triads in which a stronger drive, changed by 0.17 eV, gave slower return of charge. With a vibronic model you obtain the measured order of the three rates, and you explain why the lifetime of one charge-separated state grows from 27 ps in acetonitrile to 2.5 ns in toluene. Then you state which of your parameters the data fix and which came from calculation.

**Chapters.** 1 The Electron Alone: what did Marcus predict, and how did Miller and Closs find the falling side of the curve in 1984, the recall that the rest builds on; 2 Four Corners: how does one draw a square of states, and when does the pair go by the diagonal instead of the edges; 3 Whose Free Energy?: how bond energies, acidities and potentials join into one scale that works in water and in oil; 4 A Proton Is a Wave: how tunnelling between wells gives a rate, and why a shift of 0.1 nm costs orders of magnitude; 5 One Rate Constant from Many Pairs: how a sum over vibronic pairs gives rates, isotope effects and their dependence on temperature; 6 Fast or Slow Electrons, Fast or Slow Protons: which limits of the theory exist, and how you test which one you are in; 7 The Inverted Region Returns: what the triads showed, and why others do not show it; 8 Energy Without Charge: how a proton can move while energy, and no electron, jumps between dyes; 9 Isotope Effects Above One Hundred: what a lipoxygenase enzyme says about tunnelling, and what classical barriers cannot say; 10 The Long Walk: how a radical crosses 3.5 nm in ribonucleotide reductase, and how tyrosine works in photosystem II; 11 At the Electrode: how an electrode surface gives and takes both particles, and what potential the pair feels; 12 Catalysts That Couple: what a proton relay next to a metal buys, and what scaling relations take back; 13 What Would Settle It?: which experiments of December 2026 could rule a mechanism out.

**Figures.** (1) Three views of one coupled step: a cuvette, a phenol with its proton between two wells, the square of states; (2) Marcus parabolas with the normal and the inverted side; (3) the data of 1984 with their falling branch; (4) the structure of the triads, 3D, with the three parts coloured; (5) proton wave functions in two wells at three distances, with overlap as a shaded area; (6) an interactive sum over vibronic pairs, where bars show which pair carries the rate; (7) rate against driving force for transfer of charge and for coupled transfer; (8) isotope effect against temperature for three enzyme variants; (9) a map of the radical path through ribonucleotide reductase; (10) the oxygen-evolving site with tyrosine Z and its hydrogen bond; (11) an electrode with a surface proton site and the potential across the layer; (12) a ladder of bond free energies of 30 reagents.

**Experiments.** *Landmark data.* J. R. Miller, L. T. Calcaterra and G. L. Closs, "Intramolecular long-distance electron transfer in radical anions" (*Journal of the American Chemical Society* 106, 3047, 1984); Parada and co-authors, "Concerted proton-electron transfer reactions in the Marcus inverted region" (*Science* 364, 471, 2019); Belinda Pettersson Rimgard and co-authors, "Proton-coupled energy transfer in molecular triads" (*Science* 377, 742, 2022). *Reader's analysis.* Rebuild the free-energy ladder from the open tables of Rishi Agarwal and co-authors (*Chemical Reviews* 122, 1, 2022); fit published isotope effects with a tunnelling model and with a classical one, and compare the predicted temperature dependence; test how far one can change the reorganization energy before the order of the three triads breaks.

**Simulations.** `marcus-curve`: rates over driving force; check: maximum at −ΔG = λ and symmetry about it. `double-well`: proton levels in any potential by a grid method; check: the harmonic levels in the limit of one well, to 10⁻⁶. `vibronic-sum`: the full sum over pairs; check: returns the plain Marcus rate when the proton does not move, and the published order of the triads. `square-paths`: kinetics on the four corners; check: detailed balance around the square, product of the four constants equal to 1. `relay-walk`: hopping of a radical along a chain of sites; check: the exact mean passage time for equal steps.

**Recent research.** The review of Sharon Hammes-Schiffer, James Mayer and Leif Hammarström, "Proton-Coupled Electron and Energy Transfer in Molecular Triads" (*Accounts of Chemical Research* 59, 1536, 2026), sums up why the triads show inversion: excited proton levels that would open a barrierless path have almost no overlap. The same family gave proton-coupled energy transfer in 2022. For electrodes, Noah Lewis and co-authors, "A molecular-level mechanistic framework for interfacial proton-coupled electron transfer kinetics" (*Nature Chemistry* 16, 343, 2024), used acid groups fixed in graphite to give the surface a known structure. Ethan Abraham and co-authors (arXiv 2510.10996, revised December 2026) argue that the reorganization energy in the barrier of the normal region is a quantum quantity that depends on the electronic coupling, and that the classical picture is its limit for weak coupling. "Proton-Coupled Electron Transfer Guidelines, Fair and Square" by Robin Tyburski and co-authors (*Journal of the American Chemical Society* 143, 560, 2021) is the field's own advice on claims of concerted steps. *Open problems:* a second family of molecules with an inverted region; whether proton-coupled energy transfer occurs in proteins; rates at metals, where a proton, the solvent and a sea of electrons move on similar times; and predictions without a fitted proton distance.

**Sources.** Sharon Hammes-Schiffer and Alexander A. Stuchebrukhov, "Theory of Coupled Electron and Proton Transfer Reactions", *Chemical Reviews* 110, 6939, 2010. Robert E. Warburton, Alexander V. Soudackov and Sharon Hammes-Schiffer, "Theoretical Modeling of Electrochemical Proton-Coupled Electron Transfer", *Chemical Reviews* 122, 10599, 2022. Rudolph A. Marcus and Norman Sutin, "Electron transfers in chemistry and biology", *Biochimica et Biophysica Acta* 811, 265, 1985. Abraham Nitzan, *Chemical Dynamics in Condensed Phases*, Oxford University Press, 2006.

**Lean.** The Marcus curve is a parabola in an exponent, and Lean can check its maximum, its symmetry and the cross relation between self-exchange rates. The free-energy square is a statement on loops: four numbers around a square add up to zero, and the same lemma catches errors in published tables. A sum over vibronic pairs with positive weights can still fall with driving force if the overlaps fall fast enough; a clean sufficient condition would be a new small theorem. The golden rule itself, as a limit of quantum dynamics, is out of reach in 2026.

**Links.** Needs P12, Q6. The base theory is at home in P12, tunnelling with many atoms in Q16, enzyme cases in B6 and B2, and electrocatalysts in T19. Opens X9, where the coupled steps of water and nitrogen chemistry stand among the open problems, and informs I11 and T22.

### P21 Polariton Chemistry

```yaml
code: P21
title: Polariton Chemistry
slug: polariton-chemistry
shelf: P
level: research
prereqs: [P16, Q8]
math3: []
phys3: [physics3:Q6]
cas: [73, 74]
pages: 360
status: planned
state: 2026-12
```

**Why read it.** Put a liquid between two mirrors a few micrometres apart, with no lamp and no laser, and a reaction is said to change its speed. If true, this would be a new way to steer chemistry by empty space. Some laboratories saw it, others looked and did not. You will learn the physics that is certain, the claims that are not, and how a field decides. Few volumes of this handbook teach more about how science checks itself.

**Milestone.** You take one published claim of a rate change in a cavity and judge it with a protocol that you wrote before you opened the data: mirror distance measured for each run, control cavities off resonance, blind analysis, and the optical error of the method computed with a transfer matrix. You state a rate ratio with an interval. You also derive the part that nobody disputes, the splitting of a molecular line in two, which grows with the square root of concentration.

**Chapters.** 1 Two Mirrors: how does a cavity choose its light, and what is left inside when the light is off; 2 One Molecule, One Mode: what strong coupling means, and why a swap of energy splits a line; 3 A Trillion Molecules, One Mode: why the splitting grows with the crowd, and why almost all states stay dark; 4 Is It Quantum?: which part of the spectrum follows from classical optics alone, a test for every claim; 5 The Claims: what was reported from 2012 on for light-driven and from 2016 on for thermal reactions; 6 The Null Results: who repeated what, and what they found; 7 The Mirror That Moved: how pathlength, temperature, spectral fits and surfaces can imitate a rate change; 8 Can Theory Give a Reason?: what transition state theory, classical and quantum dynamics predict for one molecule and for many, and why the many are the problem; 9 Where It Works: how cavities move energy, change emission and guide excitons, with evidence that has been repeated; 10 Pumped and Watched: what ultrafast experiments see when the vibration in the cavity is driven; 11 Small Gaps: what plasmonic cavities do with one or a few molecules; 12 A Fair Test: how to preregister, share cells, run round-robin trials and report a null; 13 After the Verdict: which uses survive if the thermal claims do not, and which open if they do.

**Figures.** (1) Three views of a cavity cell: photograph, standing wave with molecules, split line; (2) an interactive cavity where you set mirror distance and concentration and see the two branches part; (3) an energy map with one bright pair and a crowd of dark states drawn to scale; (4) splitting against the square root of concentration, real data; (5) an apparatus drawing of a flow cell with piezo mirrors and thermometer; (6) all published thermal rate ratios as a forest plot, with positive and null results in the same frame; (7) the false rate change made by a drifting mirror, computed; (8) an absorption line and its transmission through a cavity at four thicknesses; (9) a time line of claims, comments and null results from 2012 to 2026; (10) exciton motion in a cavity against a control film; (11) a plasmonic gap with one molecule, to scale; (12) a decision tree for the reader of a new claim.

**Experiments.** *Landmark data.* James Hutchison and co-authors, "Modifying Chemical Landscapes by Coupling to Vacuum Fields" (*Angewandte Chemie International Edition* 51, 1592, 2012); Anoop Thomas and co-authors, "Tilting a ground-state reactivity landscape by vibrational strong coupling" (*Science* 363, 615, 2019); Wonmi Ahn and co-authors, "Modification of ground-state chemical reactivity via light-matter coherence in infrared cavities" (*Science* 380, 1165, 2023); and, with equal weight, "Reproducibility of cavity-enhanced chemical reaction rates in the vibrational strong coupling regime" (*Journal of Chemical Physics* 154, 191103, 2021), which did not find the reported effect. *Reader's analysis.* Fit transmission spectra with a transfer matrix to obtain mirror distance and concentration together; re-derive rates from raw traces with three baseline choices; simulate a drift of 1 percent in thickness and see the rate that it invents.

**Simulations.** `transfer-matrix`: spectra of any stack of layers; check: energy conserved (reflection, transmission and absorption add up to 1) and the free spectral range of an empty cavity. `tavis-cummings`: N molecules with one mode; check: splitting 2g√N and N − 1 dark states. `fake-rate`: a reaction in a cell with a drifting mirror; check: the true constant returns when the thickness is fitted and not when it is fixed. `cavity-tst`: classical barrier crossing with one coupled light mode; check: the transition state rate does not depend on the coupling in the classical limit. `forest`: random-effects summary of published ratios; check: known mean and spread of synthetic studies.

**Recent research.** The record of December 2026 is mixed, and the volume reports it so. For: the study of an alcohol and an isocyanate by Ahn and co-authors (2023), and the review "Chemistry under Vibrational Strong Coupling" by Kalaivanan Nagarajan, Anoop Thomas and Thomas Ebbesen (2021). Against: the null result of 2021 on cyanate hydrolysis and a second one, "Negligible rate enhancement from reported cooperative vibrational strong coupling catalysis" (*Journal of Chemical Physics* 2021). A preprint of August 2026 with Blake Simpkins, a co-author of the 2023 paper, reports systematic pathlength errors in such cells (ChemRxiv, doi 10.26434/chemrxiv.15006929/v1), and a summary by the same laboratory for a meeting in May 2026 says that its results then showed no change of rates. Robrecht Vergauwe, Jussi Toppari and Gerrit Groenhof (arXiv 2605.06002, 2026) show how shifts of thickness distort kinetics read at one wavelength. Thomas and co-authors (*Advanced Materials* 36, 2309393, 2024) found effects in cavity photochemistry that need no polaritons. On firmer ground, Teng-Teng Chen and co-authors watched a driven cavity change the flow of vibrational energy in Fe(CO)₅ (*Science* 378, 790, 2022), and theory by Lachlan Lindoy, Arkajit Mandal and David Reichman (*Nature Communications* 14, 2733, 2023) finds a sharp resonance only for a single molecule in special conditions. *Open problems:* one thermal reaction with an effect that three laboratories agree on; a theory for 10¹⁰ molecules that gives any effect at all; and a control experiment for each optical artefact.

**Sources.** Arkajit Mandal and co-authors, "Theoretical Advances in Polariton Chemistry and Molecular Cavity Quantum Electrodynamics", *Chemical Reviews* 123, 9786, 2023. Felipe Herrera and Jeffrey Owrutsky, "Molecular polaritons for controlling chemistry with quantum optics", *Journal of Chemical Physics* 152, 100902, 2020. Pochi Yeh, *Optical Waves in Layered Media*, Wiley, 1988. Serge Haroche and Jean-Michel Raimond, *Exploring the Quantum: Atoms, Cavities, and Photons*, Oxford University Press, 2006.

**Lean.** The certain part of the field is small matrices, so Lean is at home. The coupled matrix of N equal molecules and one mode has two bright eigenvalues and an eigenvalue that repeats N − 1 times, a complete proof for a patient reader. Unit determinant and energy conservation of the transfer matrix are of the same kind. The classical statement that a momentum-free coupling can leave the partition function ratio unchanged is a change of variables in an integral. No theorem can say whether a rate changed in a flask in 2019; that is a question for thermometers and mirrors.

**Links.** Needs P16, Q8 and `physics3:Q6`. The optics of thin gaps is in `physics3:E12`, open quantum systems in `physics3:Q7`, transition state theory in Q6, and the culture of repetition in X8. No volume depends on this one, because its main question is still open; the verdict will first reach X9.

### P22 Cold and Controlled Chemistry

```yaml
code: P22
title: Cold and Controlled Chemistry
slug: cold-and-controlled-chemistry
shelf: P
level: research
prereqs: [P14, Q3]
math3: []
phys3: [physics3:Q8]
cas: [67]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** At room temperature a gas is a storm: molecules in thousands of states collide at the speed of a rifle bullet, and a rate is an average over all of it. At 500 nK the storm is over. Each molecule is in one chosen state, waves are larger than molecules, and chemists can ask the question of their dreams: what does one collision do, when everything about it is known? The first answers are strange. Reactions do not stop in the cold.

**Milestone.** You predict how fast a gas of ultracold potassium-rubidium molecules disappears, from two numbers only: the mass and the strength of the long-range attraction. The theory says that every pair that comes close is lost. It gives a rate that grows in proportion to temperature for identical fermions and that stays constant for molecules in different spin states, and you compare both laws with the measurements of 2010. Then you compute the statistical distribution of the product states of 2 KRb → K₂ + Rb₂ and compare it with the 57 state pairs that Yu Liu and co-authors counted in 2021.

**Chapters.** 1 How Cold Is Cold?: what a kelvin, a millikelvin and a nanokelvin mean for a molecule, and why laser cooling was made for atoms first; 2 Two Roads Down: how to build cold molecules from cold atoms, and how to slow and cool molecules that exist; 3 When Waves Collide: why only a few partial waves remain, and how rates behave at the threshold; 4 The Universal Limit: how fast can a reaction go when the short distance swallows everything, a law without chemistry; 5 Seeing the Products: how ions and lasers caught both product molecules of one reaction and counted their states; 6 Statistics or Memory?: does a complex of four atoms forget how it was formed; 7 Sticky Pairs: why molecules that cannot react vanish as well, and what light and long lives have to do with it; 8 Resonances: how a magnetic field turns a collision on and off; 9 Beams That Merge: how to reach a kelvin without cooling, and what steps and peaks appear; 10 Interference on Purpose: how two paths to one product add or cancel, from a molecular double slit to nuclear spins; 11 Shields: how microwaves keep molecules apart so well that they condense, and join them in pairs of pairs; 12 Many at Once: what a reaction becomes when a whole condensate takes part; 13 What For?: which clocks, simulators and tests of theory pay for the effort, and what reaches the chemistry of clouds in space.

**Figures.** (1) A thermometer from 10⁴ K to 10⁻⁹ K with an object at each step; (2) three views of a cold reaction: a glowing cloud in a chamber, two waves that meet, the state-to-state equation; (3) an apparatus drawing of the path from two atom clouds to ground-state molecules; (4) the long-range potential with its centrifugal barrier, where the wave tunnels; (5) loss rate against temperature for the two kinds of pairs; (6) the product state counts of 2021 against the statistical model, one bar for each pair; (7) an interactive wave that hits a partly absorbing short range; (8) merged beams, with the steps and peaks of the rate; (9) a double slit made of two orientations of one molecule; (10) loss against magnetic field with a resonance; (11) two shielded molecules with the potential that pushes them apart; (12) a map of the field: mass against temperature, with each species as a point.

**Experiments.** *Landmark data.* Silke Ospelkaus and co-authors, "Quantum-State Controlled Chemical Reactions of Ultracold Potassium-Rubidium Molecules" (*Science* 327, 853, 2010); Ming-Guang Hu and co-authors, "Direct observation of bimolecular reactions of ultracold KRb molecules" (*Science* 366, 1111, 2019); Yu Liu and co-authors, "Precision test of statistical dynamics with state-to-state ultracold chemistry" (*Nature* 593, 379, 2021); Alon Henson and co-authors on resonances in merged beams (*Science* 338, 234, 2012). *Reader's analysis.* Fit loss curves with a two-body law and see how heating of the cloud imitates a changed rate; count the open product states of KRb from published constants; test the 57 populations for agreement with statistics, with a chi-squared test that you state before you look.

**Simulations.** `threshold-laws`: scattering from a −C₆/R⁶ tail with an absorbing core; check: loss constant for s waves and proportional to temperature for p waves as T → 0. `count-states`: open product levels with energy and angular momentum conserved; check: the published number of open pairs for KRb. `resonance-scan`: two coupled channels with a magnetic handle; check: unitarity of the scattering matrix and the scattering length formula with one pole. `two-path`: interference of two reaction paths; check: the yields of all products add up to 1 for every phase. `cloud-loss`: a trapped gas with loss and heating; check: 1/n grows as a straight line when the temperature is held.

**Recent research.** After the products of KRb were seen (2019) and found mostly statistical with clear exceptions (2021), the group of Kang-Kuen Ni reported "Quantum interference in atom-exchange reactions" (*Science* 2024): the parity of the products follows the entangled nuclear spins, with coherence kept through the reaction. The entanglement of the products is inferred and not yet proven. Adrien Devolder, Timur Tscherbul and Paul Brumer (arXiv 2505.10684, 2025) propose to entangle the reactants first and so control the outcome. Hyungmok Son and co-authors controlled reactive collisions by interference (*Science* 375, 1006, 2022), and Juliana Park and co-authors found a magnetic resonance between triplet molecules (*Nature* 614, 54, 2023). Niccolò Bigagli and co-authors made a condensate of dipolar NaCs molecules with microwave shields (*Nature* 631, 289, 2024), and Xing-Yan Chen and co-authors joined pairs of molecules into weakly bound four-atom molecules (*Nature* 626, 283, 2024). The puzzle of the sticky pairs stays: Kevin Xu and John Bohn, "Limits of Statistical Models of Ultracold Complex Lifetimes" (*Physical Review A*, 2026), argue that better collision calculations alone may not explain the long lifetimes. *Open problems:* those lifetimes; direct proof of entangled products; cold reactions of molecules with carbon and oxygen; and potential surfaces accurate enough to predict one resonance.

**Sources.** Roman V. Krems, *Molecules in Electromagnetic Fields: From Ultracold Physics to Controlled Chemistry*, Wiley, 2018. Olivier Dulieu and Andreas Osterwalder (editors), *Cold Chemistry: Molecular Scattering and Reactivity Near Absolute Zero*, Royal Society of Chemistry, 2018. Zbigniew Idziaszek and Paul S. Julienne, "Universal Rate Constants for Reactive Collisions of Ultracold Molecules", *Physical Review Letters* 104, 113202, 2010. Lincoln D. Carr, David DeMille, Roman V. Krems and Jun Ye, "Cold and ultracold molecules: science, technology and applications", *New Journal of Physics* 11, 055049, 2009.

**Lean.** Symmetry statements are the best targets: identical fermions in one state cannot meet in an s wave, a claim about antisymmetric functions that fits in a page. For a finite number of channels, unitarity bounds every reaction rate, and Lean can check the bound from the matrix. The Wigner threshold laws need the behaviour of solutions of a differential equation near zero energy, a worthy project on Mathlib's analysis. A proof that a real complex is ergodic is not in sight for anybody; the statistical model stays a model.

**Links.** Needs P14, Q3 and `physics3:Q8`. Uses random matrices from `math3:P9` for the crowded resonances. Precision clocks with molecules are in `physics3:Q12`, quantum simulation in `physics3:Q14`, and the cold ion chemistry of the sky in E17. The entangled products lead to `physics3:Q5`.

### P23 Water, Ice and Aqueous Interfaces

```yaml
code: P23
title: Water, Ice and Aqueous Interfaces
slug: water-ice-and-aqueous-interfaces
shelf: P
level: research
prereqs: [P11, P13, Q5]
math3: []
phys3: []
cas: [66, 68, 69]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** You know water better than any other substance, and it is the one that behaves worst. It is densest at 4 °C, it floats when it freezes, and it freezes in more than twenty forms. A theory of 1992 explains the oddities with a claim that sounds like fiction: far below the freezing point, water is two liquids. In March 2026 a team reported the point where the two become one, and by September others had read the same signals as a glass. This volume puts you on the jury.

**Milestone.** You weigh the evidence for a second critical point of water. You fit the published maxima of compressibility, heat capacity and correlation length with a two-state model and with a model that has no critical point, and you compare them with a criterion that you fixed first. You then list what each experiment assumes about temperature after a laser pulse of femtoseconds, and you write a verdict of one page with a probability in it. The verdict may be "not yet".

**Chapters.** 1 The List of Oddities: which properties of water are strange, and which are strange only because we compare it with the wrong liquids; 2 A Potential for Water: how does one build a force field, a many-body potential and a learned one, and what must it reproduce; 3 Cold and Still Liquid: how far water can be cooled, and what "no man's land" was; 4 Two Glasses: how ice under pressure became a glass in 1984, and what the jump between two densities suggests; 5 The Second Critical Point: what the hypothesis of 1992 says, and what simulations of 2020 found in two models; 6 Drops, Lasers and X-rays: how one measures a liquid that lives for microseconds, and what the experiments of 2017, 2020 and 2026 report; 7 The Case Against: how a glass transition or uneven heating could give the same signals; 8 A Zoo of Ices: how twenty and more crystals differ, and how a proton can be ordered, disordered or free; 9 The Skin of Ice: why ice is wet below 0 °C, and at which temperature the first layer goes; 10 The Skin of Water: which ions sit at the surface, which way the molecules point, and why the old picture was redrawn; 11 Water in a Slit: why water between sheets of graphene has a dielectric constant near 2, and what one layer of it does under pressure; 12 Proton and Hydroxide: how the two ions of water move, and why at different speeds; 13 Tiny Drops, Big Claims: does the surface of a microdroplet make hydrogen peroxide from water alone; 14 How a Dispute Ends: which measurement would change your verdict.

**Figures.** (1) Water in three views: a snowflake, a network with its hydrogen bonds coloured, the phase diagram; (2) an interactive phase diagram from 100 K to 5,000 K on a logarithmic pressure scale, with a crystal at each region; (3) the P, T map of the supercooled region with the points of each experiment and simulation; (4) correlation length against temperature, two fits and their residuals; (5) an apparatus drawing of drops in vacuum hit by an infrared pulse and then by X-rays; (6) density against pressure for the two glasses; (7) structures of ices Ih, VII and XXI, 3D; (8) the melting surface of ice in atomic force images; (9) density of ions against depth at the air surface, old and new picture; (10) the dielectric constant against the width of a slit; (11) a chain of a moving proton; (12) reported amounts of peroxide in microdroplets against oxygen present, by laboratory; (13) a balance of evidence that you fill in.

**Experiments.** *Landmark data.* Osamu Mishima, L. D. Calvert and Edward Whalley on the amorphous ices ("'Melting ice' I at 77 K and 10 kbar", *Nature* 310, 393, 1984); Kyung Hwan Kim and co-authors on maxima in supercooled drops (*Science* 358, 1589, 2017) and on a transition under pressure (*Science* 370, 978, 2020); Laura Fumagalli and co-authors on the dielectric constant of confined water (*Science* 360, 1339, 2018). *Reader's analysis.* Refit the maxima with their published errors; compute how far a temperature error of 3 K moves the critical point; rebuild the oxygen to oxygen distribution function from open scattering data and compare three water models; put the microdroplet results of six papers in one table with the gas that surrounded the drops.

**Simulations.** `two-state`: a mixture of two local structures with cooperativity; check: density maximum at 4 °C after the fit, and mean-field exponents at the critical point. `md-water`: molecular dynamics of a rigid model; check: the published density and diffusion constant of that model, not of real water. `ice-rules`: proton disorder on the ice lattice by loop moves; check: residual entropy near Pauling's R ln(3/2). `slab-surface`: ions near an air surface; check: surface tension by two routes agrees. `heated-drop`: temperature of a thin drop after a laser pulse; check: energy balance to 0.1 percent.

**Recent research.** *The critical point.* Seonju You and co-authors, "Experimental evidence of a liquid-liquid critical point in supercooled water" (*Science* 391, 1387, 2026), place it near 210 K and 1,000 atm. Florian Pabst and Ali Hassanali (arXiv 2609.26442, September 2026) reproduce the heat-capacity signal with a learned potential and explain it by a glass transition under very fast heating. Simulation had spoken first: Pablo Debenedetti, Francesco Sciortino and Gül Zerze (*Science* 369, 289, 2020) found critical fluctuations in two realistic models. *New ices.* Medium-density amorphous ice made in a ball mill (Alexander Rosu-Finsen and co-authors, *Science* 379, 474, 2023); plastic ice VII, whose molecules turn while they stay in place (Maria Rescigno and co-authors, *Nature* 640, 662, 2025); and ice XXI, a metastable crystal at room temperature with 152 molecules in its cell (*Nature Materials* 25, 302, 2026). *Surfaces.* Yair Litman and co-authors (*Nature Chemistry* 16, 644, 2024) find that simple salts leave an ion-poor layer above an ion-rich one. *Microdroplets.* Reports of spontaneous hydrogen peroxide (for example *PNAS* 121, e2321064121, 2024) meet the work of Muzzamil Eatoo and Himanshu Mishra: "No O₂, No H₂O₂" (*Journal of the American Chemical Society* 147, 35392, 2025) traces the peroxide to dissolved oxygen at solid surfaces. *Open problems:* a measurement of density, not of scattering alone, in the critical region; the temperature scale of heated drops; and a potential that gets water, ice and vapour right at once.

**Sources.** Paola Gallo and co-authors, "Water: A Tale of Two Liquids", *Chemical Reviews* 116, 7463, 2016. Peter H. Poole, Francesco Sciortino, Ulrich Essmann and H. Eugene Stanley, "Phase behaviour of metastable water", *Nature* 360, 324, 1992. Olle Björneholm and co-authors, "Water at Interfaces", *Chemical Reviews* 116, 7698, 2016. Victor F. Petrenko and Robert W. Whitworth, *Physics of Ice*, Oxford University Press, 1999.

**Lean.** Ice gives a theorem of rare quality: on the square lattice, the number of ways to obey the ice rules grows with a rate that Elliott Lieb found in 1967, the 3/2 power of 4/3 for each site. Pauling's 3/2 for each molecule is only an estimate; the proof that it is a lower bound is a feasible formal project. In a two-state model, Lean can derive the condition for a critical point from the derivatives of one function. No proof can say whether water follows the two-state model.

**Links.** Needs P11, P13, Q5. Phase transitions in general are in `physics3:T4`, glasses in `physics3:C16`, exactly solved ice in `physics3:T8`, learned potentials in Q10, ice inside planets in E18, and cloud ice in E13. The electrode side of the water surface is P25.

### P24 Watching Reactions as They Happen

```yaml
code: P24
title: Watching Reactions as They Happen
slug: watching-reactions-as-they-happen
shelf: P
level: research
prereqs: [P14, P16]
math3: []
phys3: [physics3:E13]
cas: [67, 73]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** Chemists draw reactions as arrows, and for two centuries nobody had seen what the arrows stand for. Now there are films. Pulses of electrons and X-rays, shorter than one swing of a bond, catch a ring as it opens and two gold atoms as they join. You will learn how such a film is made, how much of it is data and how much is model, and why a sharp picture of a molecule still needs a sceptic.

**Milestone.** You turn a diffraction movie into bond lengths against time. You start from published difference patterns of 1,3-cyclohexadiene after an ultraviolet flash, obtain the change of the pair distribution function, and follow the loss of the short carbon pairs as the ring opens in about 100 fs. You then try to fit the data with a wrong mechanism. If the wrong one fits as well, you say so, and you compute which extra angle of scattering would separate the two.

**Chapters.** 1 What a Film Needs: which wavelength, pulse length, dose and number of molecules make one frame possible; 2 The Flash and the Clock: how pulses are made to arrive in order, and how one corrects a jitter larger than the event; 3 Seeing with Electrons: how a gas of random molecules gives distances, and what aligned molecules add; 4 Seeing with X-rays: how scattering in solution finds a solute in a sea of solvent; 5 One Element at a Time: how an absorption edge reports on charge, spin and bond of one atom; 6 The Film of a Ring: how cyclohexadiene opens, told by five methods and compared; 7 Through the Intersection: can one see electrons and nuclei change together; 8 Break It to See It: how a molecule stripped of electrons explodes, and what its fragments remember; 9 A Bond Is Born: what the gold trimer in water shows about making, and not breaking, a bond; 10 Water and Its Neighbours: how a hydrogen bond tightens before it warms; 11 Faster Than Nuclei: what attosecond pulses see, and whether moving charge steers chemistry; 12 Crystals and Proteins: how a film is made inside an enzyme, and why light intensity became a dispute; 13 From Pattern to Structure: which inverse problem you solve, how prior knowledge enters, and how one tests it blind.

**Figures.** (1) A time ruler from 10⁻¹⁸ s to 1 s with a chemical event at each step; (2) one reaction in three views: the flask, the film frames, the curly arrows; (3) an apparatus drawing of an electron diffraction line with pump, gas jet and detector; (4) difference patterns of real data, raw and after subtraction; (5) an interactive molecule: pull an atom and see its pattern and its pair distribution change; (6) pair distances of cyclohexadiene against time, with an error band; (7) carbon edge spectra on the way through the ring opening; (8) an explosion map of iodopyridine with one spot for each atom; (9) the gold trimer in the plane of its two bond lengths, with the path of the data; (10) arrival times with and without correction; (11) two mechanisms, two predicted signals and the data between them; (12) a chart of methods: time resolution against length resolution.

**Experiments.** *Landmark data.* J. C. Williamson, Jianming Cao, Hyotcherl Ihee, Hans Frey and Ahmed Zewail, "Clocking transient chemical changes by ultrafast electron diffraction" (*Nature* 386, 159, 1997); Kyung Hwan Kim and co-authors, "Direct observation of bond formation in solution with femtosecond X-ray scattering" (*Nature* 518, 385, 2015); Andrew Attar and co-authors, "Femtosecond x-ray spectroscopy of an electrocyclic ring-opening reaction" (*Science* 356, 54, 2017); Thomas Wolf and co-authors, "The photochemical ring-opening of 1,3-cyclohexadiene imaged by ultrafast electron diffraction" (*Nature Chemistry* 11, 504, 2019). *Reader's analysis.* Use the data deposited with these papers: subtract, bin and transform them yourself, vary the cut at large angle, and record how the answer moves; compare the opening time from diffraction with that from carbon edge spectra and explain the difference.

**Simulations.** `debye-pattern`: diffraction of any molecule from its coordinates; check: the pattern of N₂ and the forward limit from the electron count. `pair-map`: from pattern to distances; check: known bond lengths of CF₃I return within the resolution 2π/s_max. `ring-film`: a set of computed trajectories turned into a film; check: the number of molecules is conserved in every frame. `explode`: Coulomb explosion of point charges; check: total kinetic energy equals the starting Coulomb energy. `blind-fit`: a hidden mechanism with noise, to be found by the reader; check: a 90 percent interval holds the truth in about 90 of 100 trials.

**Recent research.** Jie Yang and co-authors saw nuclei and electrons change in one electron diffraction experiment on pyridine (*Science* 368, 885, 2020), and used the same method in 2021 for a hydrogen bond of liquid water that contracts before it heats (*Nature* 596, 531). Rebecca Boll and co-authors imaged iodopyridine with all its atoms by explosion (*Nature Physics* 18, 423, 2022). In 2025 a method of super-resolution sharpened electron diffraction at conical intersections (Hui Jiang and co-authors, *Nature Communications* 16, 6703). The community also set itself a public exam: theory groups predicted the diffraction film of cyclobutanone after a 200 nm flash before it was measured, and the measured results appeared in the *Journal of Chemical Physics* (volume 162, papers 184201 and 184303, 2025); the predictions differed from each other in lifetimes and in products. On the attosecond side, the claim that charge runs across phenylalanine in a few femtoseconds (Francesca Calegari and co-authors, *Science* 346, 336, 2014) opened a debate that still goes on: how long such motion stays coherent, and whether it steers which bond breaks. *Open problems:* films of reactions that no light starts; structures of a minor path at 5 percent yield; honest error bars for models fitted with learned priors; and electrons and nuclei in one film with a time resolution below 10 fs.

**Sources.** Martin Centurion, Thomas J. A. Wolf and Jie Yang, "Ultrafast Imaging of Molecules with Electron Diffraction", *Annual Review of Physical Chemistry* 73, 21, 2022. Ahmed H. Zewail, "4D Ultrafast Electron Diffraction, Crystallography, and Microscopy", *Annual Review of Physical Chemistry* 57, 65, 2006. Mauro Nisoli and co-authors, "Attosecond Electron Dynamics in Molecules", *Chemical Reviews* 117, 10760, 2017. Jens Als-Nielsen and Des McMorrow, *Elements of Modern X-ray Physics*, second edition, Wiley, 2011.

**Lean.** The question under each film is whether two different structures can give one pattern. Lean can hold the answer for points on a line, where examples with equal distance sets are known, and can check that the averaged pattern depends on the distances alone. Conservation of energy in an exploding set of charges is a standard exercise in calculus. The sampling statement that links the largest angle to the smallest distance needs a careful version of the uncertainty principle, which rests on Fourier theorems that Mathlib already has.

**Links.** Needs P14, P16 and `physics3:E13`. The large machines are described in A18, conical intersections in Q6, inverse problems in `math3:N40`, protein films in B7 and A14, and the ring opening as a rule of symmetry in O7.

### P25 The Electrochemical Interface

```yaml
code: P25
title: The Electrochemical Interface
slug: the-electrochemical-interface
shelf: P
level: research
prereqs: [P12, P13, Q5]
math3: []
phys3: []
cas: [66, 72]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** All of the voltage of a battery, a rusting ship or a fuel cell falls across a layer about 1 nm thick, with a field near 10⁹ V/m. Textbooks draw it as two neat rows of charges, a picture from the 1920s. In the last ten years laser light, X-rays and computers have looked inside, and on platinum in dilute salt water, close to the simplest case one can ask for, the textbook curve failed. You will learn what is known about the most used and least seen layer in chemistry.

**Milestone.** You compute the capacitance of a metal and water interface against potential, from three levels of model: Gouy, Chapman and Stern on paper, a molecular dynamics run at constant potential, and a published quantum calculation. You compare all three with measured curves for mercury and for Pt(111). You then name the part of the curve that comes from ions, the part from water that binds to the metal, and the part that no model of yours explains.

**Chapters.** 1 One Nanometre: what must happen between a metal and a solution, and how large the field is; 2 The Paper Layer: how far do Helmholtz, Gouy, Chapman and Stern get, and where does the theory of points break; 3 Mercury, the Good Teacher: how the tension of a drop gave charge and capacitance without any model; 4 The Point of Zero Charge: what it is, why platinum needs two of them, and how it follows from the work function; 5 Platinum Disobeys: why the capacitance in dilute salt does not follow the curve of Gouy and Chapman; 6 Water at Attention: which way the molecules of the first layer point, and how light tells; 7 Ions Up Close: when an ion loses its water shell, and what a cation does beside a reacting molecule; 8 Holding the Potential in a Computer: how to charge a slab, set a reference and let electrons come and go; 9 Learned Forces, Long Forces: why machine-learned potentials must be taught electrostatics; 10 The Local World: how pH and concentration at the surface differ from those in the beaker; 11 Oxides and Semiconductors: where charge comes from protons, and the layer reaches into the solid; 12 No Water, or Almost None: what happens in ionic liquids and concentrated salts; 13 Working Interfaces: which methods can look while current flows, and what beam and bubbles spoil.

**Figures.** (1) The interface in three views: an electrode in a beaker, atoms with water and ions, the potential curve; (2) an interactive Gouy, Chapman and Stern layer with sliders for salt and potential; (3) the electrocapillary curve of mercury with its first and second derivatives; (4) capacitance of Pt(111) in dilute salt, data against theory; (5) water density and orientation against distance at three charges, from simulation; (6) the energy level diagram that ties work function to the scale of potential; (7) sum frequency and Raman spectra against potential, side by side; (8) a hydrated and a half-dried cation at the surface beside a CO₂ molecule, 3D; (9) local pH against current density at a flat and at a rotating electrode; (10) an apparatus drawing of an X-ray cell with a graphene window; (11) band bending in a semiconductor electrode; (12) a table chart of methods: what each one sees, and in which state of work.

**Experiments.** *Landmark data.* David Grahame, "The Electrical Double Layer and the Theory of Electrocapillarity" (*Chemical Reviews* 41, 441, 1947), with its tables for mercury; Kasinath Ojha, Nakkiran Arulmozhi, Diana Aranzales and Marc Koper, "Double Layer at the Pt(111)-Aqueous Electrolyte Interface: Potential of Zero Charge and Anomalous Gouy-Chapman Screening" (*Angewandte Chemie International Edition*, 2020); Juan-Jesús Velasco-Vélez and co-authors, X-ray absorption of water at gold under bias (*Science* 346, 831, 2014); Mariana Monteiro and co-authors, "Absence of CO₂ electroreduction on copper, gold and silver electrodes without metal cations in solution" (*Nature Catalysis* 4, 654, 2021). *Reader's analysis.* Integrate the capacitance of mercury twice and recover its measured surface tension; make a plot of inverse capacitance at several salt levels and test the slope for platinum; estimate the local pH in the cation experiments and ask if it could explain the result.

**Simulations.** `gcs`: the layer of the three classic theories; check: linear limit with capacitance ε/λ_D, which is 23 µF/cm² for 0.01 mol/L of a 1:1 salt in water at 25 °C. `size-limit`: ions that take up space; check: returns the point-ion theory when dilute, and capacitance falls at high potential. `constant-potential`: charges on metal atoms that respond to a moving liquid; check: capacitance from charge fluctuation equals that from the slope. `reference-shift`: from work function to potential; check: 4.44 V for the standard hydrogen electrode. `local-ph`: diffusion with buffer reactions; check: the exact profile for no buffer.

**Recent research.** *Platinum.* Jia-Bo Le, Qi-Yuan Fan, Jie-Qiong Li and Jun Cheng (*Science Advances* 6, eabb1219, 2020) explain a peak in the capacitance of Pt(111) by water that binds and turns with potential, a negative part of the response. Seung-Jae Shin and co-authors (*Nature Communications* 13, 174, 2022) assign one of its two peaks to ions that adsorb and the other to a structural transition in the layer. The accounts overlap but are not the same, and the weak screening in dilute salt waits for a full theory. *Water.* Chao-Yu Li and co-authors followed water on gold with Raman light (*Nature Materials* 18, 697, 2019), and Yao-Hui Wang and co-authors on palladium (*Nature* 600, 81, 2021), where ordered water near sodium ions goes with faster hydrogen evolution. Raiden Speelman, Ezra Marker and Franz Geiger (*Science Advances* 11, eado8536, 2025) counted the water molecules that flip on nickel before oxygen forms. *Cations.* The report that CO₂ does not react without metal cations started a dispute on the reason: a direct bond, the field, or the local pH. *Open problems:* the solvation force on a proton at the interface; simulations of 10 ns at constant potential with the accuracy of quantum chemistry; capacitance of real, rough catalysts; and a direct image of an ion next to a charged metal at work.

**Sources.** Wolfgang Schmickler and Elizabeth Santos, *Interfacial Electrochemistry*, second edition, Springer, 2010. Ravishankar Sundararaman, Derek Vigil-Fowler and Kathleen Schwarz, "Improving the Accuracy of Atomistic Simulations of the Electrochemical Interface", *Chemical Reviews* 122, 10651, 2022. Grazia Gonella and co-authors, "Water at charged interfaces", *Nature Reviews Chemistry* 5, 466, 2021. Allen J. Bard, Larry R. Faulkner and Henry S. White, *Electrochemical Methods: Fundamentals and Applications*, third edition, Wiley, 2022.

**Lean.** The classic layer is a differential equation with an exact solution, so Lean can prove it, together with the Grahame relation between charge and potential. A good second target is the inequality behind stability: at constant potential the total capacitance is a variance and so never negative, while one part of it may be. That theorem tells a reader of recent papers what "negative capacitance" can and cannot mean. The continuum limit of ions with size, and water with structure, has no agreed equation to formalize.

**Links.** Needs P12, P13, Q5. The bulk salt theory is in P11, learned potentials in Q10, coupled proton steps in P20, electrocatalysts in T19, batteries in T15 and M13, corrosion in M8, and semiconductor electrodes in T22.

### P26 Frontiers of Magnetic Resonance

```yaml
code: P26
title: Frontiers of Magnetic Resonance
slug: frontiers-of-magnetic-resonance
shelf: P
level: research
prereqs: [P15]
math3: []
phys3: [physics3:Q12]
cas: [77]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** Magnetic resonance is the most informative and the most wasteful method in chemistry. In a hospital magnet, about ten protons in a million give signal, and the rest cancel. The frontier is a war on this waste, and it is being won in several ways at once: borrow order from electrons or from hydrogen gas, build a magnet of 28 T, or drop the coil and listen with a single defect in diamond. The prize runs from tumours that show their metabolism to the spin of one atom on a surface.

**Milestone.** You reproduce an enhanced signal and count the spins behind it. From the published numbers of a hyperpolarized pyruvate experiment you compute the polarization, the gain over thermal equilibrium at the same field, and the time that relaxation leaves for a scan. Then you do the same sum for a diamond sensor above one protein. You state for each case how many nuclei gave the signal, how long the measurement took, and what a claim of "10,000 times" is compared with.

**Chapters.** 1 The Waste: why is magnetization so small, and which factors can one change; 2 Order from Electrons: how microwaves carry polarization to nuclei, by which routes, and what a good radical is; 3 Dissolve and Run: how to freeze, polarize and melt, and why the clock then ticks; 4 Order from Hydrogen: why one spin isomer of H₂ is a store of order, and how a catalyst unlocks it; 5 The Exchange That Spends Nothing: how a molecule borrows order from hydrogen and leaves unchanged; 6 Spins in the Clinic: what a pyruvate scan shows of a tumour, and what limits it; 7 Stronger Magnets, Faster Spins: what 28 T and rotation at 160 kHz do for proteins and solids; 8 Weaker Than the Earth: what a spectrum without a magnet contains; 9 The Diamond That Listens: how a defect reads a field of nanotesla from nanometres; 10 One Molecule, One Atom: how a tunnelling tip and a diamond see single spins; 11 Rulers for Proteins: how pairs of electron spins measure 2 nm to 10 nm, also in cells; 12 Spins as Qubits: which molecules can be set, kept and read with light; 13 Counting Honestly: how to compare sensitivities between methods.

**Figures.** (1) A ladder of polarization, from 10⁻⁶ to 1, with each method on its rung; (2) three views of one experiment: patient in a scanner, pyruvate with its labelled carbon, the decaying spectrum; (3) an interactive sample: choose field, temperature and nucleus, and see how many spins remain; (4) an apparatus drawing of a dissolution polarizer; (5) the energy levels of para- and orthohydrogen, and how symmetry breaks at a metal; (6) signal against field for exchange with parahydrogen, calculated and measured; (7) proton spectra of one solid at five rotation speeds; (8) the defect in diamond, 3D, with its cycle of light and microwaves; (9) detection volume against number of spins for all methods, on logarithmic axes; (10) a map of 27 carbon nuclei around a defect; (11) a distance distribution from electron spin echoes, with its uncertainty band; (12) relaxation as a race: signal left against time for four molecules.

**Experiments.** *Landmark data.* Jan Ardenkjær-Larsen and co-authors, "Increase in signal-to-noise ratio of >10,000 times in liquid-state NMR" (*PNAS* 100, 10158, 2003); Ralph Adams and co-authors, "Reversible Interactions with para-Hydrogen Enhance NMR Sensitivity by Polarization Transfer" (*Science* 323, 1708, 2009); Igor Lovchinsky and co-authors, "Nuclear magnetic resonance detection and spectroscopy of single proteins using quantum logic" (*Science* 351, 836, 2016); Mohamed Abobeih and co-authors, "Atomic-scale imaging of a 27-nuclear-spin cluster using a quantum sensor" (*Nature* 576, 411, 2019). *Reader's analysis.* Turn published enhancement factors into polarizations at stated field and temperature, and rank the methods again; fit the conversion of pyruvate to lactate with a two-pool model and see how the flip angle biases the rate; analyse a public set of electron spin echo data and compare your distance distribution with those of other laboratories.

**Simulations.** `polarization`: thermal order of any spin at any field and temperature; check: 3.4 parts per million for each tesla for protons at 298 K. `solid-effect`: one electron and one nucleus under microwaves; check: the gain never passes the ratio of magnetic moments, 658 for protons. `para-order`: spin order from hydrogen through a metal complex; check: transfer peaks at the field where two levels cross. `nv-lock`: a diamond sensor with a pulse train; check: filter function peaks at the nuclear frequency. `two-pool`: pyruvate and lactate with decay and pulses; check: total signal conserved when decay and pulses are off.

**Recent research.** *Hydrogen as a source.* Henri de Maissin and co-authors made pyruvate by reversible exchange and used it in mice (*Angewandte Chemie International Edition* 62, e202306654, 2023); in 2026 a benchtop instrument followed the metabolism of yeast with the same source (*Analytical Chemistry* 98, 8051). *Diamond.* David Glenn and co-authors reached chemical resolution in volumes of picolitres (*Nature* 555, 351, 2018), and a sensor of 2026 read couplings of acetonitrile without a magnet at 13 pT/√Hz (*Communications Chemistry*). *Single spins.* Susanne Baumann and co-authors joined electron resonance to a tunnelling microscope (*Science* 350, 417, 2015). *Molecular qubits.* Sam Bayliss and co-authors read chromium molecules with light (*Science* 370, 1309, 2020), and Jacob Feder and co-authors made a qubit from a fluorescent protein (*Nature* 645, 73, 2025). *Points in dispute:* enhancement factors that compare with different references; whether a contrast from diamond is one molecule or dirt on the surface, a problem that needs controls with isotopes. *Open problems:* parahydrogen order clean of metal and ready for people; polarized spins that last for an hour; a map of one protein, atom by atom; and a price that lets a school own a spectrometer with hyperpolarization.

**Sources.** James Eills and co-authors, "Spin Hyperpolarization in Modern Magnetic Resonance", *Chemical Reviews* 123, 1417, 2023. Christian L. Degen, Friedemann Reinhard and Paola Cappellaro, "Quantum sensing", *Reviews of Modern Physics* 89, 035002, 2017. Bernd Reif, Sharon E. Ashbrook, Lyndon Emsley and Mei Hong, "Solid-state NMR spectroscopy", *Nature Reviews Methods Primers* 1, 2, 2021. Olav Schiemann and co-authors, "Benchmark Test and Guidelines for DEER/PELDOR Experiments on Nitroxide-Labeled Biomolecules", *Journal of the American Chemical Society* 143, 17875, 2021.

**Lean.** Limits are the theorems here. How much order can move from one spin to another under reversible steps is a question on eigenvalues: the final expectation is bounded by the sum of the products of two sorted lists. Lean can prove this bound with the majorization results on doubly stochastic matrices, and then the special cases for two and three spins fall out. The spin algebra of the singlet state is a small computation with 4 by 4 matrices. Relaxation in a real liquid needs a model of motion, and no proof can supply that.

**Links.** Needs P15 and `physics3:Q12`. Molecular qubits continue in I14, imaging in A16 and B24, protein structures in B7, and the majorization theorem in `math3:A17`.

## Concept homes

Chapter numbers are those of this file. Some neighbours live elsewhere: titration and speciation in A1, Hückel theory in Q1, chemiosmosis in B2, ligand field theory in I6, kinetic isotope effects as evidence in O3, dispersion forces in Q7, and the statistical form of transition state theory for many atoms in Q6.

| Concept | Home (volume, chapter) | Recalled in |
| --- | --- | --- |
| Mole at university level | P1, 2 | P2, A1 |
| Limiting reagent and yield | P1, 3 | O4, T1 |
| Periodic trends | P1, 8 | I1, M1 |
| Lewis structures and formal charge | P1, 10 | O1, I1 |
| VSEPR | P1, 11 | I1, O1 |
| Hybridization and first molecular orbitals | P1, 12 | Q1, O1, I2 |
| Ideal gas law | P1, 13 | P3, E1 |
| Enthalpy and Hess's law | P2, 3 | P3, P18 |
| Equilibrium constant, first form | P2, 5 | P3, A1 |
| Rate of reaction, first form | P2, 6 | P4, B1 |
| Acids, bases and pH | P2, 8 | A1, B1, E2 |
| Buffers | P2, 9 | A1, B1, E6 |
| Solubility product | P2, 10 | A1, E6 |
| Oxidation numbers | P2, 11 | P7, I1 |
| Third law and absolute entropy | P3, 5 | P6, P18 |
| Chemical potential | P3, 7 | P7, P8, P18, M3 |
| Phase rule and Clapeyron equation | P3, 9 | P18, M3, T2 |
| Activity, Raoult's and Henry's laws | P3, 10 | P7, P11, T2 |
| Colligative properties | P3, 11 | M4, B1 |
| Gibbs energy of reaction | P3, 12 | P7, B2 |
| Van 't Hoff equation | P3, 13 | P18, T4 |
| Integrated rate laws | P4, 2 | B1, P10, F5 |
| Detailed balance | P4, 4 | P17, P20, B6 |
| Arrhenius equation | P4, 5 | P14, T5 |
| Steady-state approximation | P4, 6 | B1, P17, E5 |
| Transition state theory, first form | P4, 8 | P14, Q6, I7 |
| Diffusion-controlled rates | P4, 12 | P9, B6 |
| Selection rules | P5, 2 | P9, P13, A2 |
| Normal modes | P5, 6 | A2, P16, Q2 |
| Franck-Condon principle | P5, 8 | P9, P12, P19 |
| Partition function | P6, 3 | P14, P18, Q5 |
| Nuclear spin isomers of hydrogen | P6, 6 | P26, P22 |
| Residual entropy of ice | P6, 9 | P23 |
| Radial distribution function | P6, 11 | P11, Q5, P23 |
| Debye-Hückel limiting law | P7, 3 | P11, P25 |
| Nernst equation | P7, 5 | A7, P12, T15 |
| Butler-Volmer equation | P7, 7 | P12, P25, M8, T15, T19 |
| Membrane potential | P7, 8 | B2 |
| Cottrell's law and the limiting current | P7, 9 | P12, A7, T15 |
| Voltammogram of a fast couple | P7, 10 | P12, A7 |
| Pourbaix diagram | P7, 12 | M8, T10 |
| Absolute electrode potential | P7, 14 | P25 |
| Surface tension and Kelvin equation | P8, 1 and 2 | P23, E13 |
| Langmuir and BET isotherms | P8, 5 and 6 | P13, T5 |
| Micelles | P8, 8 | M6, T12, B10 |
| DLVO theory | P8, 11 | P11, M11 |
| Jabłoński diagram | P9, 2 | A2, P19, M17 |
| Quantum yield | A3, 5 | P9, P19, I13, T22 |
| Förster energy transfer | P9, 7 | P19, M17 |
| Radioactive decay chains | P10, 3 | I8, T16 |
| Counting statistics | P10, 4 | A1, P26 |
| Radiocarbon calibration | P10, 7 | E10, E12, E16 |
| Hofmeister series | P11, 9 | B1, P23 |
| Marcus theory | P12, 3 | P19, P20, B2 |
| Low-energy electron diffraction | P13, 3 | M22 |
| Chemisorption bond and d-band model | P13, 7 | T5, T19 |
| Potential energy surface for collisions | P14, 2 | Q2, Q6, P22 |
| Conical intersection, first contact | P9, 9 | P14, Q6, P24 |
| Density matrix for spectroscopy | P15, 5; P16, 3 | P21, P26 |
| Deficiency of a network | P17, 4 | X4, B6 |
| Gillespie algorithm | P17, 10 | B14, F5 |
| Common tangent and convex hull | P18, 1 | M8, M23 |
| Energy gap law | P19, 2 | I7, P21 |

## Proposed changes

No change to codes, titles, levels or page counts. Two links could help readers. P19 now opens M9, because its excitons and delayed fluorescence are the ground there; its radiolysis helps in T16 and T27, which name it as a recommended volume. P18 (phase diagrams by calculation) could be a second road into M8, which uses the convex hull and CALPHAD. That second road stays a recommendation.
