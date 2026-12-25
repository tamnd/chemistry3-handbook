# Shelf F: Foundations and methods

Shelf F holds what every chemist needs and no single branch owns: the mathematics, the hands, the measurement, the language, the code, the symmetry, the data, the past, the open questions about what chemistry is, the safety, and the ways to do research and to teach. It has seven undergraduate volumes, eight graduate volumes and one research volume.

The shelf starts in year 1 with four volumes that you read beside P1 and P2. F1 gives the mathematics as chemists use it. F2 trains the hands and the eye for danger. F3 says what a number from a balance is worth. F4 teaches the names, formulas and drawings that all other volumes speak. In year 2, F5 turns the numbers of F3 and the mathematics of F1 into programs, and F6 tells how people found all this. F7 in year 3 brings symmetry, which I2, P5 and I6 use on almost every page.

The graduate volumes go three ways. The first way is data: F8 designs experiments and reads many signals at once, F9 stores and searches molecules, and F10 lets models learn from both. The second way is reflection: F11 asks what a molecule, a bond and an element are, and F12 carries the history of F6 to the present. The third way is practice: F13 is about research, F14 about learning, and F15 about safety, law and the treaties that keep chemistry peaceful. F16 ends the shelf with the research on how people learn chemistry, and it also studies this handbook.

The borders are these. Titration, calibration and the detection limit belong to A1; F3 gives the statistics under them. The mole and the gas laws belong to S15, S16 and P1. Crystal field splitting belongs to I2 and selection rules to P5; F7 gives the group theory that they apply. Machine-learned potentials get their full story in Q10, drug design with models in X3, and robot laboratories in X2; F8 and F10 give the methods. Dose and response belong to B11, plant safety and process design to T8. The history of one discovery is told in the volume of that discovery, and F6 and F12 give the thread between them.

Math 3.0 supplies the calculus (math3:N1), linear algebra (math3:A1), probability (math3:P1), groups (math3:A3) and graphs (math3:D3). Physics 3.0 supplies the theory of measurement (physics3:F2) and its own histories (physics3:F7, physics3:F14). This shelf links to them and does not teach them again.

F15 follows the hazard policy (../52-hazard-policy.md) line by line. It teaches you to recognize danger, to read accidents, to know the law and the treaties, and to know who to call. It gives no recipe.

## Summary

| Code | Title | Level | Year or grades | Prerequisites | Pages | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Mathematics for Chemists | undergraduate | 1 | S17 | 756 | The full solution of A to B to C, checked against real rate data |
| F2 | Laboratory Practice and Safety | undergraduate | 1 | S23 | 758 | A separation with a closed mass balance and a written risk assessment |
| F3 | Measurement and Statistics for Chemists | undergraduate | 1 | S23 | 698 | The density of water with an uncertainty budget, and Rayleigh's argon gap |
| F4 | The Language of Chemistry: Names, Formulas and Structures | undergraduate | 1 | S21 | 300 | Name to structure to InChIKey and back for 60 substances |
| F5 | Programming and Data for Chemists | undergraduate | 2 | F1, F3 | 720 | A published result rebuilt from raw data with one command |
| F6 | History of Chemistry to 1945 | undergraduate | 2 | S20, S21 | 750 | Atomic weights rebuilt from the data of Cannizzaro and Mendeleev |
| F7 | Symmetry and Group Theory in Chemistry | undergraduate | 3 | F1, P1 | 380 | Infrared and Raman bands of a molecule counted from its shape alone |
| F8 | Chemometrics and Experimental Design | graduate | | F5, A3 | 400 | A validated spectral calibration and an optimum found in few runs |
| F9 | Cheminformatics | graduate | | F5, O2 | 420 | A working structure search engine over an open database |
| F10 | Machine Learning for Chemistry | graduate | | F5, Q1 | 450 | Chemical accuracy on QM9, and the honest test that breaks it |
| F11 | Philosophy of Chemistry | graduate | | F6, Q1 | 340 | A defended position on where molecular shape comes from |
| F12 | History of Chemistry since 1945 | graduate | | F6, B1, Q1 | 420 | The CFC story rebuilt from papers, treaties and air data |
| F13 | Doing Research in Chemistry | graduate | | F5, A3 | 320 | One published result reproduced and one preregistered plan |
| F14 | How People Learn Chemistry | graduate | | F3, P2 | 350 | A lesson built on evidence, with its learning gain measured |
| F15 | Chemical Safety, Hazards and Security | graduate | | F2, O2, P4 | 380 | An accident analysed to its causes, and a verified treaty record |
| F16 | Research in Chemistry Education | research | | F13, F14 | 340 | A study designed, run and reported with open data |

## Undergraduate

### F1 Mathematics for Chemists

```yaml
code: F1
title: Mathematics for Chemists
slug: mathematics-for-chemists
shelf: F
level: undergraduate
year: 1
prereqs: [S17]
math3: [math3:N1, math3:A1]
phys3: []
cas: [65]
pages: 756
status: planned
```

**Why read it.** You may have met calculus and hated it, or passed it and forgotten it. This volume starts from the opposite end: a cup that cools, a tablet that dissolves, a curve on a screen, and the one piece of mathematics that each of them needs. At the end you can read any equation in the first three years of chemistry as a sentence about matter, and you can solve the ones that you need.

**Milestone.** You solve the reaction chain A to B to C completely: the concentrations at every time, the moment when B is at its largest, t = ln(k₁/k₂)/(k₁ − k₂), and the same answer again from the eigenvalues of a 3 by 3 matrix. You then compute the pH of 0.10 mol/L acetic acid from its equilibrium equation without a shortcut (2.88 at 25 °C) and prove that the angle in methane is arccos(−1/3) = 109.47°.

**Chapters.** Part I Quantities. 1 Numbers with Units: why does a wrong unit break a right formula? You learn to carry units through each line and to use them as a free check. 2 Powers and Logarithms: why do chemists hide big ranges behind a small letter p? You go from the taste of lemon to pH, absorbance and decades on an axis. 3 Balancing as Algebra: is there a method that balances every equation? Atoms become rows, substances become columns, and the answer is the kernel of a matrix. Part II Change. 4 Slopes: how fast is it going right now? You draw tangents on a real rate curve and meet the derivative. 5 Areas: how much has passed in total? Integrals give heat from a heating curve and amount from a chromatogram. 6 Many Variables: what does "at constant pressure" do to a slope? Partial derivatives on the surface of a gas, and the difference between a state and a path. 7 Rate Equations: what does the law "the more there is, the faster it goes" predict? Exponential decay, half-life and the chain A to B to C. Part III Shape and vibration. 8 Vectors: how do you compute a bond angle from coordinates? Dot and cross products on methane, water and a real crystal file. 9 Matrices and Eigenvalues: why do coupled things have their own special combinations? Coupled reactions and two joined pendulums, with a first look at molecular orbitals. 10 Waves and Complex Numbers: how does a decaying hum become a spectrum? Sines, the imaginary unit and the Fourier idea, heard first as sound. Part IV Chance and computing. 11 Counting and Chance: why do 20 coins behave worse than 20 million? Binomials, averages and the Boltzmann factor. 12 Approximation: when may you drop a term? Series, linear forms and the size of the error. 13 When Algebra Fails: how do you solve an equation with no formula? Newton's method and small time steps, by hand first and then by program.

**Figures.** (1) A three-views figure of one dissolving tablet: the fizz in the glass, the particles that leave the surface, and the falling curve with its tangent; (2) one pH scale from battery acid to drain cleaner drawn twice, linear and logarithmic, on the same width; (3) a drawing of the atom matrix of the combustion of propane, with coloured columns that must cancel; (4) a graph from Wilhelmy's 1850 sugar data with the exponential through it; (5) an interactive figure of A, B and C against time with two sliders for the rate constants; (6) the PVT surface of a gas as a 3D relief, cut at constant pressure and at constant temperature; (7) a tetrahedron inside a cube, which shows why the angle has cosine −1/3; (8) two joined pendulums beside two mixed orbitals, with the same matrix under both; (9) a hum, its waveform and its spectrum in one column; (10) a map of the volume that shows which chemistry volume uses which chapter.

**Experiments.** Kit: a kitchen scale, a thermometer, a phone, fizzy vitamin C tablets, coins, balloons, string. You film a fizzy tablet on the scale at three water temperatures and take the slope of the mass curve; toss 100 coins again and again and remove the heads, which gives a half-life of one throw; tie four balloons and measure the angle from a photograph; follow the temperature of a cup of tea and test whether it falls as an exponential. Real data: Ludwig Wilhelmy's measurements of sugar inversion (1850), the first rate law; the reaction of hydrogen peroxide with iodide studied by Harcourt and Esson (1866); vapour pressures from the NIST Chemistry WebBook; coordinates of ice from the Crystallography Open Database.

**Simulations.** `balance`: finds the smallest whole-number kernel of an atom matrix; check: every element and the charge sum to zero for 200 known equations. `chain`: integrates A to B to C in small steps; check: the maximum of B at ln(k₁/k₂)/(k₁ − k₂) and a constant total amount. `weakacid`: solves the exact pH equation by Newton's method; check: pH 2.88 for 0.10 mol/L acetic acid with pKₐ 4.76. `hum`: Fourier transform of a decaying cosine; check: a line at the set frequency with width 1/(πT).

**Misconceptions.** "A logarithm is a button": two sugar solutions, one ten times as strong, move the scale by one step each time, and the reader sees why. "A steep curve means a lot of substance": the tablet has its steepest slope at the start and its largest gas volume at the end. "Balancing is trial and guess": the matrix method also shows when an equation has no unique balance. "Half-life means that all is gone after two": the coins show a quarter left. "The equals sign means compute now": in a rate equation it states a law that holds at each moment.

**Sources.** Atkins, de Paula and Keeler, *Atkins' Physical Chemistry* (12th edition, 2022), for the problems that need this mathematics; Barrante, *Applied Mathematics for Physical Chemistry* (3rd edition, 2003); McQuarrie, *Mathematics for Physical Chemistry: Opening Doors* (2008); Strang, *Calculus* (open text, MIT OpenCourseWare).

**Lean.** Good support in Mathlib. Lean checks that a balanced equation is an element of the kernel of an integer matrix, that the solution of the first-order rate law is unique, that the formulas for A, B and C solve the chain and add up to the initial amount, that the cosine between the arms of a regular tetrahedron is −1/3, and that the exact pH equation has one positive root. Numerical error bounds of the time-step methods have partial support. Lean says nothing about whether a real reaction follows the law.

**Links.** Uses math3:N1 (calculus), math3:A1 (linear algebra) and S17. Later chapters point to math3:N2, math3:N4 and math3:N8 for more. Opens F5, F7, P3, P4, Q1 and T1.

### F2 Laboratory Practice and Safety

```yaml
code: F2
title: Laboratory Practice and Safety
slug: laboratory-practice-and-safety
shelf: F
level: undergraduate
year: 1
prereqs: [S23]
math3: []
phys3: []
cas: [47]
pages: 758
status: planned
```

**Why read it.** A chemist thinks with the hands. In this volume you learn how to weigh, pour, filter, heat, separate and write down, and you learn to see what could go wrong before it goes wrong. You can do half of it in a kitchen. The other half prepares you so well for a teaching laboratory that nothing on the bench is a surprise. It does not replace that laboratory: a degree approved by the American Chemical Society asks for 350 supervised hours, and no book can give them.

**Milestone.** At home you separate a mixture of sand, salt and iron filings and get each part back dry, with a mass balance between 97 and 101 percent and a notebook that a stranger can follow. On paper you write a complete risk assessment for a supervised preparation of aspirin, from the safety data sheets to the waste bottle, and you state the test that shows that the product is pure: a sharp melting point near 135 °C that does not fall when the product is mixed with a pure sample.

**Chapters.** Part I Before you start. 1 What Could Go Wrong: what is the difference between a hazard and a risk? The RAMP steps (recognize, assess, minimize, prepare), tried on a pan of hot oil. 2 Reading the Label: what do the nine pictograms and the H codes tell you? You read the label of vinegar, then of a bottle in a laboratory. 3 Eyes, Hands and Air: what stops a splash, a vapour or a burn? Goggles, glove charts and how a fume hood works. Part II Amounts. 4 Weighing and Volume: which tool for which job? The balance, the pipette, the flask, and why you read the meniscus at eye level. 5 Making a Solution: how do you get exactly the concentration that you want? Dissolve, transfer, make up to the mark. Part III Techniques. 6 Heat, Cold and Stirring: how do you hold a temperature? Baths, reflux and heat that comes late. 7 Solids from Liquids: how do you get a pure solid from a dirty one? Filtration and crystallization, first with sugar. 8 Liquids from Liquids: how does boiling separate? Distillation and extraction, with the theory left for T2 and A4. 9 Following a Reaction: how do you know that it is finished? Spots on paper and on plates. 10 Is It Pure: what can a melting point prove? The mixed melting point and the limits of one test. 11 Keeping Air Out: how do people handle substances that burn in air? A guided look at vacuum lines and glove boxes, for reading and not for home. Part IV Habits. 12 The Notebook: could a stranger repeat your work? Paper and electronic notebooks, and why you never erase. 13 Waste and Storage: where does it go afterwards? Compatible storage, labels and waste streams. 14 When Something Happens: what do you do in the first minute? Spills, burns, splashes, and why people who report near misses make a laboratory safe.

**Figures.** (1) The nine GHS pictograms, each beside a thing from home that carries it; (2) a cutaway drawing of a fume hood with the air flow, sash low and sash high; (3) a meniscus seen from above, at eye level and from below, with the three readings; (4) a filmstrip of a solution made in a volumetric flask, one frame for each step; (5) a three-views figure of a crystallization: the cooling beaker, the molecules that join a crystal face, and the solubility curve; (6) an exploded apparatus drawing of a simple distillation with each joint named; (7) a filter paper folded in five steps; (8) a melting point graph of a pure and an impure solid; (9) a page of a real notebook with notes in the margin that say what is good and what is missing; (10) a storage map that shows which classes of substance never share a shelf; (11) a time line of one accident with the decision points marked.

**Experiments.** Home kit: a kitchen scale (0.1 g, or 0.01 g if you have one), coffee filters, sand, salt, steel wool, a magnet, sugar, food colours, a measuring jug. You separate the three-part mixture; grow and filter sugar crystals and weigh the yield; separate food colours on a coffee filter with salt water; test how well you pour 100 mL ten times; and write a RAMP sheet for each. In a supervised laboratory: crystallization, a simple distillation of coloured water, thin-layer chromatography and the preparation of aspirin. Real cases for analysis: the US Chemical Safety Board report on the 2010 explosion at Texas Tech University, and the public record of the 2008 fire at the University of California, Los Angeles, that killed the research assistant Sheri Sangji. The volume reads both for decisions and habits, not for blame.

**Simulations.** `crystallize`: computes the yield and purity of repeated crystallizations from a solubility curve; check: the mass of solute in crystal and mother liquor equals the start. `pour`: Monte Carlo spread of a volume from ten pours with a given reading error; check: the spread of the mean falls as one over the square root of the number. `hood`: concentration in a ventilated box after a spill stops; check: decay to 1/e in one air-change time.

**Misconceptions.** "Natural means safe, chemical means dangerous": the reader reads the hazard statements of ordinary vinegar and salt. "Gloves protect": a glove chart gives minutes for one liquid and hours for another. "More washing gives a purer solid": the balance shows how much product goes down with each wash. "The accident had one cause": the case studies show a chain with several places to stop it. "Safety is a list of rules": in the RAMP sheets the reader makes the rules from the hazards.

**Sources.** Hill and Finster, *Laboratory Safety for Chemistry Students* (2nd edition, 2016); National Research Council, *Prudent Practices in the Laboratory* (updated edition, 2011, free to read); Zubrick, *The Organic Chem Lab Survival Manual* (11th edition, 2020); Harwood, Moody and Percy, *Experimental Organic Chemistry* (2nd edition, 1999).

**Lean.** Little to check, because this volume is about hands. Lean confirms the dilution formula, the mass balance of a separation as a sum that is conserved, the limit of repeated extraction (many small portions beat one large portion, with a proof), and the exponential decay of a vented vapour. The rules of safe work are not mathematics, and the volume says so.

**Links.** Uses S23. The analytical techniques go on in A1 and A3, the theory of separation in T2 and A4, the synthesis techniques in O4, and hazard analysis, law and security in F15.

### F3 Measurement and Statistics for Chemists

```yaml
code: F3
title: Measurement and Statistics for Chemists
slug: measurement-and-statistics-for-chemists
shelf: F
level: undergraduate
year: 1
prereqs: [S23]
math3: [math3:P1]
phys3: [physics3:F2]
cas: [79, 80]
pages: 698
status: planned
```

**Why read it.** In the early 1890s Lord Rayleigh weighed nitrogen from air and nitrogen from ammonia and found a difference of about half a percent. A careless person calls that an error. Rayleigh knew what his balance could do, so he knew that the gap was real, and it led to argon. This volume gives you that judgement: you learn to say how far you trust a number, and when a difference deserves a second look.

**Milestone.** You measure the density of water at home with a kitchen scale and a jug, write a full uncertainty budget, and find that your interval contains 0.998 g/cm³ at 20 °C. Then you take Rayleigh's published weighings and show with a two-sample test that the gap between the two kinds of nitrogen is many times the scatter.

**Chapters.** Part I One number. 1 What Is a Measurement: what is hidden behind "5.2 g"? The quantity, the unit, the reference and the doubt. 2 The Units of Chemistry: why did the mole change in 2019? The seven SI units and what a fixed Avogadro constant means for a balance. 3 Scatter: why do ten readings differ? Histograms, mean and standard deviation, drawn from your own pours. 4 Trueness and Precision: can ten equal readings all be wrong? A scale with a coin taped under the pan. Part II Uncertainty. 5 The Budget: which error matters most? Type A and type B parts, bars side by side, and where to spend your effort. 6 Combining: how do errors pass through a formula? Propagation by derivatives and by Monte Carlo. 7 Reporting: how many digits did you earn? Rounding, intervals and honest tables. Part III Decisions. 8 Comparing Two Means: is the difference real? The t test, born at the Guinness brewery in 1908. 9 A Line through Points: which line is best, and how sure is its slope? Least squares, residuals and the pull of a far point. 10 Outliers: may you throw a point away? Tests, causes and the rule to write it down. 11 Many Laboratories: why do good laboratories disagree? Interlaboratory trials, reference materials and Horwitz's trumpet. Part IV Numbers that everybody uses. 12 Atomic Weights: why is hydrogen an interval? Isotopes, natural variation and the IUPAC table. 13 The Constants: who decides the value of N_A or F? The road to the silicon sphere and the CODATA adjustment.

**Figures.** (1) Rayleigh's weighings as dots on one axis, two clouds with a gap that anyone can see; (2) four targets for trueness and precision, each beside the balance that would give it; (3) a three-views figure of one weighing: the display, the particles on the pan and in the air, and the interval on a number line; (4) an uncertainty budget as a stack of bars, before and after one improvement; (5) an animation on the site where the histogram of pours grows into a bell; (6) Anscombe's four data sets of 1973 with the same line and four different stories; (7) residual plots for a good line, a curved one and one with a rogue point; (8) the Horwitz trumpet from percent to parts per billion; (9) a photograph of the silicon-28 sphere with its number of atoms; (10) a map of the hydrogen isotope ratio in natural waters, with the atomic weight on the side; (11) a decision tree from a question to a test.

**Experiments.** Kit: a kitchen scale, a jug, a ruler, a thermometer, coins, a measuring syringe from the pharmacy. You find the density of water and of salt water; weigh 30 coins of one kind and look for the year when the alloy changed; check the scale with water of a known volume; let three people read the same meniscus 20 times; and tape a hidden coin under the pan of a friend's scale and see whether they can detect it. Real data: Rayleigh, "On an Anomaly encountered in Determinations of the Density of Nitrogen Gas" (*Proceedings of the Royal Society*, 1894); Student, "The Probable Error of a Mean" (*Biometrika*, 1908); the NIST Statistical Reference Datasets for linear regression; the IUPAC table of standard atomic weights.

**Simulations.** `scatter`: draws samples and computes 95 percent intervals; check: 95 percent of them contain the true value, within the counting error. `propagate`: Monte Carlo against the derivative formula for a density; check: the two agree when the relative errors are below 2 percent. `fitline`: weighted least squares; check: the certified slopes and standard deviations of the NIST reference sets. `horwitz`: the spread between laboratories against concentration; check: 2 percent at a mass fraction of 1 and 16 percent at one part per million.

**Misconceptions.** "Error means mistake": the scatter stays when everybody works well. "More digits mean more accuracy": the hidden coin shifts all digits together. "The average of many readings is always right": averaging removes scatter and leaves the offset. "Not significant means equal": two noisy methods with a real offset fail the test with three readings and pass it with 30. "A good r² proves a straight line": Anscombe's sets and a residual plot settle it.

**Sources.** Miller, Miller and Miller, *Statistics and Chemometrics for Analytical Chemistry* (7th edition, 2018); the Joint Committee for Guides in Metrology, *Guide to the Expression of Uncertainty in Measurement* (2008, free); Ellison and Williams (editors), *Quantifying Uncertainty in Analytical Measurement* (Eurachem/CITAC guide, 3rd edition, 2012, free); Taylor, *An Introduction to Error Analysis* (3rd edition, 2022).

**Lean.** Good support. Mathlib has expectation, variance and independence, so Lean checks that the variance of a sum of independent readings adds, that the mean of n readings has 1/n of the variance, and that the least-squares line minimizes the sum of squares and is unique unless all x values are equal. The first-order propagation formula is a statement about derivatives and also checks. The exact t distribution has only partial support, so its tables are tested by program.

**Links.** Uses math3:P1 (probability), physics3:F2 (the general theory of uncertainty, which this volume does not repeat) and S23. Opens F5, A1 and F14; the metrology of traceability is in A11.

### F4 The Language of Chemistry: Names, Formulas and Structures

```yaml
code: F4
title: "The Language of Chemistry: Names, Formulas and Structures"
slug: the-language-of-chemistry-names-formulas-and-structures
shelf: F
level: undergraduate
year: 1
prereqs: [S21]
math3: []
phys3: []
cas: [20, 21, 78]
pages: 300
status: planned
```

**Why read it.** A name like 2-acetoxybenzoic acid looks like a password. It is a drawing in words, and after this volume you can read it: a benzene ring, an acid group, an acetate next door, the thing that you know as aspirin. You learn to go from the name to the drawing, from the drawing to the letters that a computer reads, and back. Then a label, a patent, a medicine leaflet and a database all speak to you.

**Milestone.** For a list of 60 substances, from baking soda to caffeine and cisplatin, you give the name, the formula, the drawing and the line notation, starting from any one of the four, and a program confirms each answer by its InChIKey. For aspirin that key is BSYNRYMUTXBXSQ-UHFFFAOYSA-N, and nobody else in the world has a different one.

**Chapters.** Part I Signs. 1 Why Names Fail: how many names does one white powder have? Lead sugar, muriatic acid and the great clean-up of 1787 by Guyton de Morveau, Lavoisier, Berthollet and Fourcroy. 2 Symbols and Formulas: who thought of using letters? Berzelius, and what a formula does and does not tell. 3 Ions and Salts: why is it iron(III) oxide and not only iron oxide? Charges, oxidation numbers as book-keeping, and names of simple compounds. 4 Complexes: how do you read a name with square brackets? Ligands, order and charge, on cisplatin and on the pigment Prussian blue. Part II Drawing. 5 Skeletons: where did all the hydrogens go? From Lewis drawings to zigzag lines, step by step. 6 Drawing in Depth: how do you show three dimensions on paper? Wedges, Newman and Fischer projections, and the same molecule in the 3D viewer. 7 Arrows: what do the eight kinds of arrow mean? Reaction, equilibrium, resonance, electron pair and the mistakes that readers make with them. Part III Organic names. 8 Chains and Branches: how do you name a tree? Parent chain, numbers and alphabetical order. 9 Groups: which group gets the ending? The order of priority and the prefixes. 10 Rings and Trivial Names: why do chemists still say toluene? Aromatic rings, heterocycles and the names that survived. 11 Left and Right: how do you name a hand? The Cahn-Ingold-Prelog rules for R, S, E and Z. Part IV Names for machines and people. 12 Lines for Computers: how do you type a molecule? SMILES, InChI and the InChIKey. 13 Names in the World: who names a new element, a medicine or a plastic? Element names since 2016, drug names, codes on bottles, and chemistry in other languages, Vietnamese among them.

**Figures.** (1) One spoon of white powder with 12 historical and modern names around it; (2) a three-views figure of table salt: the crystal, the ions in the lattice, and what NaCl does and does not say; (3) a page of alchemical signs beside Dalton's circles and Berzelius's letters; (4) caffeine drawn six ways, from every atom shown to one line of text; (5) a colour-coded dissection of the name 2-acetoxybenzoic acid, each syllable tied to a part of the drawing; (6) a flow chart that names an alkane; (7) an interactive figure where the reader turns a wedge drawing into its 3D model; (8) the CIP rules as a tournament between four neighbours; (9) a table of arrows with a right and a wrong use of each; (10) an InChI cut into its layers, with the atoms of each layer lit; (11) a time line of names from *Méthode de nomenclature chimique* to the element names nihonium, moscovium, tennessine and oganesson; (12) photographs of labels from four countries with the shared codes marked.

**Experiments.** Kit: a kitchen shelf, a pharmacy leaflet, toothpicks and gumdrops, a phone. You collect 20 ingredients from labels and find the systematic name, the CAS number and the structure of each in PubChem; build pairs of mirror-image models and name each hand; play a relay with a friend in which one draws, one names and one draws again, and count where the message breaks; and look for three products that share one substance under different names. Real data: the tables of the 1787 *Méthode de nomenclature chimique* (digitized); PubChem records; the open test suites of the InChI software.

**Simulations.** `formula`: parses a formula and gives the molar mass; check: 180.16 g/mol for aspirin and 194.19 g/mol for caffeine. `smiles`: reads a line notation, counts hydrogens and rings, and draws the graph; check: the molecular formulas of 500 PubChem records. `alkanes`: counts the structural isomers of an alkane; check: 75 for decane and 366,319 for icosane. `cip`: ranks four neighbours and assigns R or S; check: the published validation set of the CIP rules.

**Misconceptions.** "A formula shows the shape": ethanol and dimethyl ether share C₂H₆O and nothing else. "NaCl is a molecule": the lattice picture has no pair that belongs together. "R means right and turns light to the right": the volume lists an R compound that turns it to the left. "An oxidation number is a real charge": the reader compares +7 in permanganate with a measured charge density. "There is one correct name": IUPAC accepts several, and the InChIKey is what stays the same.

**Sources.** Favre and Powell, *Nomenclature of Organic Chemistry: IUPAC Recommendations and Preferred Names 2013* (2014, the Blue Book, free online); Connelly and others, *Nomenclature of Inorganic Chemistry: IUPAC Recommendations 2005* (the Red Book, free); the IUPAC brief guides to nomenclature (free, four pages each); Leigh (editor), *Principles of Chemical Nomenclature* (2011 edition); Crosland, *Historical Studies in the Language of Chemistry* (1962).

**Lean.** Names are conventions, so programs check them and not proofs. What Lean can check is the mathematics under the names: a molecule as a labelled graph, the number of rings as edges minus vertices plus components, the count of small alkane isomers by enumeration, the formula of an acyclic alkane (2n + 2 hydrogens) as a theorem about trees, and that swapping two neighbours of a stereocentre changes its hand.

**Links.** Uses S21. Isomer counting goes on in math3:D2 and math3:D3. Opens O1 (where chirality has its home), F9 (where names become a database) and all shelves that write a formula; oxidation numbers and complexes return in I1 and I2.

### F5 Programming and Data for Chemists

```yaml
code: F5
title: Programming and Data for Chemists
slug: programming-and-data-for-chemists
shelf: F
level: undergraduate
year: 2
prereqs: [F1, F3]
math3: [math3:C1]
phys3: []
cas: [65]
pages: 720
status: planned
```

**Why read it.** Two people measure the same spectrum. One of them moves peaks by hand in a spreadsheet and cannot repeat it a week later. The other one types one command. This volume makes you the second person. You write small programs in Go that parse a formula, fit a curve, integrate a peak, read a molecule and step a reaction through time, and you learn to prove to yourself that they are right.

**Milestone.** You take the raw data behind one figure of a published open-access paper and rebuild the figure and its fitted numbers with one command. A friend runs the same command on another computer and gets the same digits. Your own first-order fit gives the rate constant of a public data set within its stated uncertainty.

**Chapters.** Part I First programs. 1 Hello, Water: can a program read H₂O? You parse formulas, brackets and hydrates, and compute molar masses. 2 Tests: how do you know that your code is right? Known answers, conserved atoms and a bug found on purpose. 3 Files from Instruments: what is inside a spectrum file? Text tables, JCAMP-DX, units and the missing metadata. Part II Numbers from curves. 4 Plots: which plot tells the truth? Axes, error bars and colours that all eyes can read. 5 Fitting: why does a straight line sometimes give the wrong rate constant? Linear against non-linear fits of the same kinetics. 6 Peaks: how much is under the bump? Baselines, integration and overlapping peaks in a chromatogram. 7 Spectra: what does the instrument do before you see a spectrum? Fourier transforms, windows and noise. Part III Models in time. 8 Many Reactions: how do you solve 20 rate laws at once? Stiff equations and why a simple stepper blows up. 9 Equilibrium by Computer: what is in the bottle when 15 species compete? Mass balances and a solver that keeps amounts positive. 10 Random Molecules: how do you simulate a cell that holds 30 copies? A first Monte Carlo, with the algorithm of Gillespie left for P17. Part IV Molecules as data. 11 Graphs: how does a program see a ring? Atoms as nodes, bonds as edges, SMILES as text. 12 Databases: where do the numbers of chemistry live? The Crystallography Open Database, asked by program with good manners, and PubChem and the NIST WebBook, opened by hand. 13 One Command: could a stranger run your work in five years? Version control, fixed inputs, licences and a small project from start to end.

**Figures.** (1) A formula parser drawn as a railway with switches at brackets and digits; (2) a three-views figure of a chromatogram: the coloured bands, the molecules on the column, and the integrated trace; (3) the same kinetic data fitted as a straight line and as a curve, with the residuals under each; (4) an interactive figure where the reader drags a baseline and sees the peak area change; (5) a stiff reaction solved by two methods, one of which explodes; (6) the interferogram of an infrared spectrometer and its transform; (7) a molecule as a drawing, as a graph and as a table of neighbours; (8) a species diagram of phosphate computed by the solver; (9) a map that follows one number from the instrument to the published figure, with the five places where it can be lost; (10) a bad plot from the author's own drawer and its repaired version; (11) a tree of a project folder with one line on each file.

**Experiments.** Kit: a computer, a phone, a USB or phone thermometer if you have one. You log the cooling of a cup for an hour and fit it; film a drop of food colour in water and turn the pixels into a curve; and photograph 10 dilutions of food colour and fit the brightness. Open data: spectra from the MassBank collection; crystal files from the Crystallography Open Database; the hourly air measurements of a national network, as an extension for readers whose network allows it; and the raw data of an open-access kinetics paper from Zenodo.

**Simulations.** `fitrate`: fits first-order data by a line and by a curve; check: both agree without noise, and only the curve stays unbiased when noise is constant. `robertson`: solves the classical stiff problem of Robertson (1966); check: the three amounts add up to 1 at all times and match the reference values at t = 40. `speciate`: Newton solver for equilibrium in water; check: pH 7.00 for pure water and exact mass balance. `rings`: counts rings in a molecular graph; check: 1 for benzene, 4 for a steroid skeleton. `peaks`: integrates overlapping Gaussian peaks; check: the area of each within 1 percent of the input.

**Misconceptions.** "It runs, so it is right": the planted bug gives a plausible wrong molar mass, and one test finds it. "A higher r² means the better model": a curve with more free numbers comes closer to its own points and often predicts the next point worse. "Smoothing improves data": the peak loses height and gets wider, and only the area stays. "The computer gives more digits, so it knows more": the uncertainty of the input fixes the digits. "My data are safe on my laptop": the project of chapter 13 is rebuilt from the archive after a pretended loss.

**Sources.** Donovan and Kernighan, *The Go Programming Language* (2015); Press, Teukolsky, Vetterling and Flannery, *Numerical Recipes* (3rd edition, 2007); Wilson and others, "Good enough practices in scientific computing" (*PLOS Computational Biology*, 2017); Hill, *Learning Scientific Programming with Python* (2nd edition, 2020), for readers who also want that language.

**Lean.** Partial support. Lean proves statements about the methods: that the formula parser returns the sum of the parts for a small grammar, that the Euler method converges for a decay with a small step and diverges for a large one, that a rate equation built from balanced reactions conserves every element, and that least squares has one solution for data with two different x values. Floating-point arithmetic has only early support, so programs are tested and not proved.

**Links.** Uses F1, F3 and math3:C1 (numerical analysis); physics3:F5 is the sibling course. Gillespie's algorithm has its home in P17. Opens F8, F9, F10, F13 and Q5.

### F6 History of Chemistry to 1945

```yaml
code: F6
title: History of Chemistry to 1945
slug: history-of-chemistry-to-1945
shelf: F
level: undergraduate
year: 2
prereqs: [S20, S21]
math3: []
phys3: [physics3:F7]
cas: [20]
pages: 750
status: planned
```

**Why read it.** Nobody has ever been given an atom to look at and told "this is it". People had to work out atoms, elements and bonds from ash, gas, colour and weight, and they were wrong for good reasons many times on the way. In this volume you stand beside them with the same data. You see that phlogiston was a sensible idea, that dyers and miners knew things that professors did not, and that the periodic table was a card game played against missing cards.

**Milestone.** You take the vapour densities that Stanislao Cannizzaro gave out in 1858 and work out the atomic weights of hydrogen, oxygen, carbon and chlorine with his own argument. Then you place Mendeleev's elements of 1869 and predict the density of the gap under aluminium. He said 5.9 g/cm³ for a metal that nobody had seen, and gallium turned out to have 5.9.

**Chapters.** Part I Before chemistry had a name. 1 Fire, Clay and Metal: who were the first chemists? Potters, smiths and the brewers of Mijiaya in China, with residues read by modern instruments. 2 Alchemies: what did alchemists do all day? Zosimos, Jabir, Chinese elixirs, Indian metallurgy, and the discoveries that hid in odd words. 3 The Sceptic: what is an element if you cannot split it? Robert Boyle in 1661 and the air pump. Part II Airs and weights. 4 Phlogiston: why did good chemists believe in it? The theory of Stahl, told so that you believe it for ten pages. 5 Three People, One Gas: who found oxygen? Scheele, Priestley, Lavoisier, and the work of Marie-Anne Paulze Lavoisier. 6 Atoms with Weights: how do you weigh what you cannot see? Dalton, Berzelius, and Avogadro's idea that waited 50 years. 7 Karlsruhe: how did a meeting in 1860 settle an argument? Cannizzaro's pamphlet, and a list of 126 names where the story says 140. Part III Structure and order. 8 The Shape of Molecules: how can you know a shape without a microscope? Kekulé, Couper, Pasteur's crystals, van 't Hoff's tetrahedron and its angry critic. 9 The Table: what did Mendeleev do that others did not? Döbereiner, Newlands, Meyer, and three predictions. 10 Colour and Money: how did a failed medicine dye a queen's dress? Perkin's mauve in 1856, the German dye firms and the birth of the research laboratory. Part IV Into the atom, and into war. 11 Ions, Rays and Bonds: what holds atoms together? Arrhenius's doubtful examiners, Marie Curie's tonnes of ore, Moseley's lines, Lewis's pairs. 12 Bread and War: what do we do with a chemist like Fritz Haber? Fertilizer, poison gas as a crime and a turning point, and Clara Immerwahr. 13 New Matter: who believed in giant molecules? Staudinger, Carothers, nylon and penicillin up to 1945. 14 Who Is Missing: whose names fell out of the story? Women, artisans, colonies and laboratories outside Europe.

**Figures.** (1) A time line from Egyptian blue to nylon on one long strip; (2) a map of trade routes of ores, dyes and saltpetre; (3) a redrawing of Lavoisier's calorimeter with the ice and the guinea pig; (4) a three-views figure of mercury and oxygen: the red powder in the flask, the atoms, and the balance sheet of the weights; (5) Dalton's symbols of 1808 beside modern drawings, with his wrong water HO marked; (6) Cannizzaro's table as a bar graph in which whole numbers jump out; (7) Pasteur's two crystals as 3D models that the reader can turn; (8) Mendeleev's draft table of 1869 with his question marks, from an open-licence photograph; (9) Moseley's straight lines with the gaps for elements that nobody had found; (10) a graph of the price of indigo when the synthetic product came; (11) a network of who taught whom, from Liebig's laboratory in Giessen.

**Experiments.** Kit: steel wool, a jar, water, a kitchen scale, a coin, dry beans, tea, red cabbage, paper cards. No flame. You repeat the old puzzle of rust: wet steel wool in a jar over water draws the water up by about a fifth of the air, and you find the answer that a follower of phlogiston would give; you use Boyle's plant indicator, made from cabbage, to learn the difference between what is done, seen and thought; and you play Mendeleev's game with cards that have the weights of 1869, the wrong ones too. Real data: the weighings in Lavoisier's *Traité élémentaire de chimie* (1789); Cannizzaro's *Sunto* (1858) in English translation; Moseley's X-ray lines (1913); and the radium notes of Marie Curie.

**Simulations.** `cannizzaro`: finds the largest common step in a set of weights per volume; check: 1, 12, 16 and 35.5 from his own table. `cards`: sorts elements by weight and by property and scores every table; check: tellurium and iodine must change places if properties are to match. `moseley`: fits the square root of the frequency against position; check: a straight line and the three gaps that Moseley named, at 43, 61 and 75. `radium`: fractional crystallization over many steps; check: conserved mass and growing enrichment in the head fraction.

**Misconceptions.** "Alchemists were fools and frauds": their apparatus and several acids are still in use. "Lavoisier discovered oxygen alone": the letters and dates of three people are on the table. "Mendeleev ordered by atomic number": he had no atomic number, and tellurium proves it. "Dalton saw atoms": he had only weights, and he got water wrong. "Science moves from error to truth in a line": Avogadro's answer lay unused for almost 50 years.

**Sources.** Brock, *The Fontana History of Chemistry* (1992); Principe, *The Secrets of Alchemy* (2013); Scerri, *The Periodic Table: Its Story and Its Significance* (2nd edition, 2020); Rayner-Canham and Rayner-Canham, *Women in Chemistry* (1998); Stoltzenberg, *Fritz Haber: Chemist, Nobel Laureate, German, Jew* (2004).

**Lean.** History has no theorems, but two of its arguments do. Lean checks Cannizzaro's step: if all weights are whole multiples of a common unit, the greatest common divisor of the data is a multiple of that unit, and more compounds can only lower it. It also checks that Dalton's multiple proportions follow from whole-number formulas. Whether atoms exist was settled by experiment, and the volume tells that part in words.

**Links.** Uses S20 and S21. Physics3:F7 tells the parallel story of heat, light and the atom. The story of the table goes on in P1 and I1, the ammonia process in T4, and the time after 1945 in F12.

### F7 Symmetry and Group Theory in Chemistry

```yaml
code: F7
title: Symmetry and Group Theory in Chemistry
slug: symmetry-and-group-theory-in-chemistry
shelf: F
level: undergraduate
year: 3
prereqs: [F1, P1]
math3: [math3:A3]
phys3: []
cas: [65, 75]
pages: 380
status: planned
```

**Why read it.** Turn a snowflake by 60 degrees and nothing seems to happen. This "nothing" is worth a lot: it tells you which vibrations of a molecule can take up infrared light, which orbitals can combine, and which crystals can turn pressure into voltage, all before you compute one integral. The algebra looks strange for a week. Then you find that you can count the bands in a spectrum by moving a paper model with your fingers.

**Milestone.** From the shape alone you predict that carbon dioxide has two infrared bands and one Raman band (with Fermi resonance as a known extra), that they never coincide, and that sulfur hexafluoride shows only two infrared bands for its 15 vibrations. Then you open the measured spectra and find them. You also settle a real question: which isomer of a square-planar platinum complex is in a sample, cis or trans, from the number of bands in a published spectrum.

**Chapters.** Part I Seeing symmetry. 1 The Moves That Change Nothing: how do you say how symmetrical a thing is? Rotations, mirrors, inversion and the improper axis, found on fruit, logos and molecules. 2 Point Groups: how many kinds of molecular symmetry are there? The flow chart and the names C₂ᵥ, D₆ₕ and O_h. 3 What Symmetry Forbids at Once: which molecules can have a dipole or a hand? Two answers with no calculation. Part II The algebra. 4 Multiplication Tables: what happens when you do one move after another? Groups, classes and subgroups on ammonia. 5 Moves as Matrices: how can a table of numbers turn a molecule? Representations and why there are always many. 6 The Character Table: how can so few numbers say so much? You build the table of C₃ᵥ by hand from the moves of ammonia, and then check the great orthogonality theorem on it. 7 Taking Apart: what is a muddle of 15 numbers made of? The reduction formula, step by step. Part III Vibrations. 8 Counting Wiggles: how many ways can water shake? From 3N motions to labelled vibrations. 9 Which Ones Light Can See: why is the symmetric stretch of CO₂ missing in the infrared? The rule of the zero integral, applied to infrared and Raman. Part IV Electrons. 10 Combining Orbitals: which orbitals may mix? Projection operators and the diagram of water. 11 Octahedra: why do five equal d orbitals split two and three? The symmetry part only; the energies belong to I2. 12 Symmetry That Breaks: why does nature leave a perfect octahedron? Jahn and Teller in 1937, and descent in symmetry. Part V More symmetry. 13 Crystals: why are there 230 space groups and no fivefold crystal? Lattices, plane groups on wallpaper, and Shechtman's surprise of 1982. 14 Fluxional Molecules: what is the symmetry of a molecule that will not hold still? Ammonia, PF₅ and permutation groups.

**Figures.** (1) A page of kitchen things sorted by point group; (2) an interactive 3D model where the reader applies each operation to ammonia and sees which atoms move; (3) a flow chart for point groups with a small molecule at each end; (4) a three-views figure of CO₂: dry ice, the four vibrations with arrows, and the measured infrared spectrum; (5) a coloured multiplication table of C₃ᵥ in which the classes form blocks; (6) the 3N motions of water sorted into translation, rotation and vibration; (7) the orbital diagram of water built from labelled pieces; (8) an octahedral field drawn round the five d orbitals; (9) a surface of energy with three wells for a Jahn-Teller complex; (10) Alhambra tiles with their plane groups; (11) the tenfold diffraction pattern of a quasicrystal; (12) two infrared spectra, cis and trans, with the bands counted.

**Experiments.** Kit: two hinged mirrors of plastic, paper, scissors, paper straws, toothpicks, modelling clay, a phone or a pencil. You use the hinged mirrors to make every rotation order and find that some angles never close; build models of ammonia, ethane and allene and mark each symmetry element with coloured straws; cut paper snowflakes with a chosen group; and photograph ten wallpapers or tiles from your town and classify each. No experiment has a chemical, a flame or a laser. Real data: the places of the infrared and Raman bands of CO₂, water, benzene and SF₆ from the CCCBDB of NIST; the metal-chlorine and metal-nitrogen bands of cis and trans platinum complexes from open papers; the distances in five crystals with the ion M(H₂O)₆²⁺; and the diffraction photograph of Shechtman and others (*Physical Review Letters*, 1984).

**Simulations.** `pointgroup`: finds the group of a set of atoms within a tolerance; check: known groups of 100 small molecules, and the order of each group. `reduce`: applies the reduction formula to a list of characters; check: whole numbers only, and dimensions that add up to 3N. `project`: builds symmetry-adapted combinations; check: they are orthogonal and give a block-diagonal matrix. `vibrate`: normal modes of a ball-and-spring molecule; check: six zero modes (five for a linear molecule) and the degeneracies that the group predicts.

**Misconceptions.** "Symmetrical means pretty, or left equal to right": a propeller has a threefold axis and no mirror. "A character table must be memorized": the reader builds two and looks up the rest. "All vibrations absorb infrared light": nitrogen and oxygen do not, or the Earth would be a different place. "A molecule without a mirror plane is chiral": an S₄ molecule settles it. "Symmetry gives the energies": it gives the number and the kinds of levels and never the distances between them.

**Sources.** Cotton, *Chemical Applications of Group Theory* (3rd edition, 1990); Vincent, *Molecular Symmetry and Group Theory* (2nd edition, 2001), a programmed text for first contact; Bishop, *Group Theory and Chemistry* (1973, Dover reprint 1993); Harris and Bertolucci, *Symmetry and Spectroscopy* (1978, Dover reprint 1989).

**Lean.** Strong support. Mathlib has finite groups, matrix representations, Maschke's theorem, Schur's lemma and the orthogonality of characters. Lean checks that the listed matrices form the group, that the character tables of C₂ᵥ, C₃ᵥ and T_d are complete and orthogonal, that the regular representation contains each irreducible one as often as its dimension, and that a lattice allows only rotations of order 1, 2, 3, 4 and 6. The classification into 230 space groups has no complete proof in Mathlib.

**Plan.** [The plan of F7](../volumes/F7.md) has the sections, figures and labs of each chapter.

**Links.** Uses F1, P1 and math3:A3 (groups); math3:A8 gives the full theory of representations and physics3:F9 the use in physics. This volume is the home of point groups and character tables. Opens P5, I2, I6, Q1, Q2, A6 and O7.

## Graduate

### F8 Chemometrics and Experimental Design

```yaml
code: F8
title: Chemometrics and Experimental Design
slug: chemometrics-and-experimental-design
shelf: F
level: graduate
prereqs: [F5, A3]
math3: [math3:C5]
phys3: []
cas: [79, 80]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** You have five knobs on a reaction and money for 30 experiments. Turn one knob at a time and you will miss the best corner. Or you have 80 spectra with 700 numbers each, and somewhere in them is the amount of water in a grain of corn. This volume teaches you to ask matter many questions at once and to know which answers you may believe. It is also a defence: chemometrics can find a pattern in pure noise, and you learn to catch it.

**Milestone.** From an open set of near-infrared spectra of corn you build a calibration that predicts moisture for samples that the model never saw, with an honest error from an outside test set. Then you optimize a five-variable reaction in a public data set with a designed experiment and with Bayesian optimization, and you report which one needed fewer runs over 100 repeats, not over one lucky one.

**Chapters.** Part I Asking well. 1 One Knob at a Time: why does the common method miss the top of the hill? Two variables that depend on each other. 2 Factorials: how do 16 runs answer 15 questions? Main effects, interactions and orthogonal columns, starting with Fisher's fields. 3 Fractions: which questions can you give up? Screening designs and the price called aliasing. 4 Hills: how do you climb in fog? Response surfaces and the central composite design of Box and Wilson (1951). 5 Mixtures: what changes when the parts must add up to 100 percent? Triangles, from paint to solvent blends. Part II Seeing many signals. 6 Turning the Cloud: what is the best shadow of a 700-dimensional cloud? Principal components, first drawn with a potato and a lamp. 7 Cleaning Spectra: which correction helps and which one lies? Baselines, scatter correction and derivatives. 8 Calibration with Many Channels: how do you predict without choosing one peak? Principal component regression and partial least squares. 9 Pulling Mixtures Apart: can you find the spectra of pure substances in a mixture that nobody separated? Curve resolution and its ambiguity. 10 Sorting: is this olive oil Greek? Classification, one-class models and food fraud. Part III Being honest. 11 Validation: how do people fool themselves? Leaky cross-validation and a perfect model of noise. 12 Learning from the Last Run: which experiment is worth the most? Gaussian processes, acquisition functions and stopping rules. 13 Moving a Model: why does a calibration die when the lamp is replaced? Transfer, drift and upkeep.

**Figures.** (1) A hill of yield with contour lines and two paths: one knob at a time, and a design; (2) a cube with an experiment at each corner and the effect as a difference of faces; (3) an aliasing map that shows which questions share one answer; (4) near-infrared spectra of 80 corn samples, raw and corrected; (5) an interactive 3D cloud that the reader turns until its shadow is widest; (6) a three-views figure of a wine: the glass, the molecules that absorb, and its point in a score plot; (7) a predicted against measured plot with the test samples in another colour; (8) two different sets of pure spectra that explain the same mixture equally well; (9) a Gaussian process with its band of doubt after 3, 6 and 12 runs; (10) a histogram of the best result over 100 repeats of each optimizer; (11) a control chart of a calibration that drifts.

**Experiments.** Landmark work: Box and Wilson's paper on finding optimum conditions (1951); the near-infrared grain analysis of Karl Norris at the US Department of Agriculture in the 1960s; the mislabelled olive oils found by fatty acid data (Forina and others, 1983). Open data: the corn near-infrared set and the gasoline octane set; the Buchwald-Hartwig yields of Ahneman and others (*Science*, 2018); the 1,632 optimization results released with "Highly parallel optimisation of chemical reactions through automation and machine intelligence" (*Nature Communications*, 2025); the wine set of the UCI repository. At a bench without hazard: a mixture design for the foam of a baking soda and citric acid tablet.

**Simulations.** `factorial`: builds full and fractional designs; check: the design matrix is orthogonal and a planted interaction comes back. `pls`: partial least squares; check: with all components it equals ordinary least squares, and on pure noise the outside test error, averaged over many repeats, is no better than guessing the mean. `mcr`: alternating least squares on mixtures; check: the residual falls at each step and the known rotational freedom shows up. `bayesopt`: Gaussian process search on the Branin function; check: the known minimum 0.3979. `regret`: 100 repeats of each strategy on a stored reaction table; check: random search matches the exact hypergeometric expectation.

**Misconceptions.** "Vary one thing at a time, that is science": the hill of figure 1 defeats it. "Principal components are substances": they are directions of largest spread, and one component often mixes two substances. "Cross-validation protects me": it does not if the wavelengths were chosen with all samples in view. "More components fit better, so use more": the error on new samples has a minimum. "Bayesian optimization always wins": on small smooth problems a classical design is as good.

**Recent research.** Machine-led optimization moved from demonstrations to benches. Shields and others, "Bayesian reaction optimization as a tool for chemical synthesis" (*Nature*, 2021), compared an optimizer with 50 expert chemists on one reaction; Angello and others (*Science*, 2022) found general conditions for a cross-coupling in closed loops; Sin and others (*Nature Communications*, 2025) ran batches of 96 experiments with noise and constraints. Taylor and others review the field in *Chemical Reviews* (2023). A warning came from data: Beker and others (*Journal of the American Chemical Society*, 2022) showed that models trained on published Suzuki couplings mostly repeated what is popular, and Strieth-Kalthoff and others (*Angewandte Chemie*, 2022) showed how much failed reactions matter. Open problems: how to choose the first batch, how to compare optimizers fairly when real tables are small, how to carry knowledge from one reaction to the next, and how to state an uncertainty for a prediction outside the range of the calibration.

**Sources.** Box, Hunter and Hunter, *Statistics for Experimenters* (2nd edition, 2005); Brereton, *Chemometrics: Data Driven Extraction for Science* (2nd edition, 2018); Montgomery, *Design and Analysis of Experiments* (10th edition, 2019); Garnett, *Bayesian Optimization* (2023, free online); Taylor and others, "A Brief Introduction to Chemical Reaction Optimization" (*Chemical Reviews*, 2023).

**Lean.** Partial. The linear algebra checks well: orthogonality of a two-level factorial, independence of the effect estimates, the first principal component as the largest eigenvector of a covariance matrix, and the non-uniqueness of a two-component factorization up to an invertible matrix. The conditional distribution of a Gaussian vector is within reach. Convergence of partial least squares and regret bounds have little ready support, so programs test them on known cases.

**Links.** Uses F5, A3, math3:C5 (data analysis) and math3:P7. Robot laboratories that run these loops are in X2, process quality in T11 and T18, and non-target screening in A17.

### F9 Cheminformatics

```yaml
code: F9
title: Cheminformatics
slug: cheminformatics
shelf: F
level: graduate
prereqs: [F5, O2]
math3: [math3:D3]
phys3: []
cas: [20, 21]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** Somebody may have made your molecule already. Or a cousin of it has failed in a trial, or a patent holds it, or a plant makes it by the kilogram. More than 119 million compounds sit in PubChem alone, and one badly drawn bond hides the answer. In this volume you build the machine that finds it: you teach a computer when two drawings are the same molecule, what "similar" could mean, and how to search billions of molecules that nobody has made yet.

**Milestone.** You build a search engine over 1 million open compounds that answers three questions in under a second on a laptop: is this exact molecule here, which molecules contain this piece, and which are most like it. Every answer to the second question is checked against a slow exact method, and none is missing.

**Chapters.** Part I Molecule as data. 1 The Same or Not: when are two drawings one substance? Labelled graphs, canonical order and Morgan's 1965 idea at Chemical Abstracts. 2 One Line of Text: how do you write a graph on one line? SMILES, its grammar and its traps. 3 An Address for Each Substance: what does the InChI promise? Layers, the 27-character key and its collisions. 4 Tautomers and Salts: which of these five drawings is right? Standardization, and why there is no perfect answer. 5 What Graphs Cannot Hold: how do you store ferrocene, a polymer or a mixture? The hard cases. Part II Searching. 6 Finding a Piece: how do you find a needle that is part of the hay? Subgraph matching, its worst case and the screen that saves you. 7 Fingerprints: can you describe a molecule with 2,048 yes and no answers? Keys, circular fingerprints and bit clashes. 8 Similar: is a neighbour in the list a neighbour in the body? Tanimoto, and the activity cliffs that break the rule. Part III Shape and reaction. 9 Shapes: which of 10,000 folds matters? Conformers, pharmacophores and docking, with PoseBusters as the judge. 10 Reactions as Data: how do you write a change? Atom maps, templates and the Open Reaction Database. 11 Names in Text: how do you read a million patents? Name to structure, image to structure and their errors. Part IV Judgement. 12 Dirty Data: how many entries are wrong? Units off by a thousand, twins with two activities, and how to audit. 13 Molecules That Nobody Has Made: how many drug-like molecules could exist? Enumeration, make-on-demand libraries and what a virtual hit is worth.

**Figures.** (1) Six drawings of one molecule that all end in one InChIKey; (2) a three-views figure of ibuprofen: the tablet, the molecule in 3D and the labelled graph; (3) Morgan's numbers spreading through a skeleton in four frames; (4) a SMILES string with the path that it walks through the graph; (5) a funnel of a substructure search from 1 million to 41 with the time at each stage; (6) an interactive fingerprint: click a bit and see the piece of the molecule; (7) an activity cliff: two molecules that differ in one methyl group and in activity by a factor of 1,000; (8) a docked pose that scores well and breaks the laws of geometry; (9) an atom-mapped reaction with the moving bonds in colour; (10) a map of chemical space made from ChEMBL, with the approved drugs lit; (11) a graph on a logarithmic scale of the size of real and virtual libraries by year.

**Experiments.** Open data and landmark work. The reader audits 500 entries of PubChem or ChEMBL against the original papers and publishes the error rate; repeats a published similarity search and reports recall; and repeats one prospective test on paper: the ultra-large docking of Lyu and others (*Nature*, 2019), in which made-on-demand molecules were synthesized and measured. Data: ChEMBL (release 37 of 2026 holds about 2.9 million compounds), PubChem, the Open Reaction Database, the CIP validation suite, the PoseBusters benchmark. No wet chemistry is needed.

**Simulations.** `canon`: gives each molecular graph a canonical order; check: 1,000 random renumberings of a molecule give one string. `subfind`: subgraph search with a fingerprint screen; check: the same hits as brute force, with no false negative. `tanimoto`: similarity search with bounds; check: one minus Tanimoto obeys the triangle inequality on all triples of a sample. `enumerate`: lists all graphs of a formula; check: 217 distinct valence-correct structures for C₆H₆. `birthday`: collisions of a hash of n bits; check: the first clash near the square root of 2ⁿ.

**Misconceptions.** "A SMILES string is an identifier": one molecule has many until a program puts them in canonical order, and two programs may disagree. "A Tanimoto value of 0.85 means the same activity": the activity cliffs say no. "The database is right because it is big": the audit finds errors in the reader's own sample. "A good docking score means that it binds": the score ranks, poorly, and an assay decides. "Aromaticity is a fact in the file": it is a rule of the software.

**Recent research.** Identifiers became more open: InChI version 1.07 (2024) moved to a public repository under the MIT licence, and Blanke and others proposed how to extend InChI to organometallic compounds, where the old code cuts metal bonds (*Faraday Discussions*, 2025). Searching moved to scales of billions: Lyu and others (*Nature*, 2019) docked up to 138 million molecules against one receptor, Sadybekov and others (*Nature*, 2022) searched 11 billion through building blocks, and Lyu, Irwin and Shoichet, "Modeling the expansion of virtual screening libraries" (*Nature Chemical Biology*, 2023), asked what growth does to the hits, including the artefacts that a large library brings to the top. PoseBusters (*Chemical Science*, 2024) showed that many deep learning docking poses were physically impossible. Data sharing is still weak: the Open Reaction Database gives a schema (Kearnes and others, *Journal of the American Chemical Society*, 2021), but most reactions, above all the failed ones, stay in private notebooks. Open problems: identifiers for mixtures, polymers and materials, a similarity that predicts activity cliffs, and curation that keeps up with growth.

**Sources.** Leach and Gillet, *An Introduction to Chemoinformatics* (revised edition, 2007); Engel and Gasteiger (editors), *Chemoinformatics: Basic Concepts and Methods* (2018); Weininger, "SMILES, a chemical language and information system. 1." (*Journal of Chemical Information and Computer Sciences*, 1988); Heller and others, "InChI, the IUPAC International Chemical Identifier" (*Journal of Cheminformatics*, 2015); Rogers and Hahn, "Extended-Connectivity Fingerprints" (*Journal of Chemical Information and Modeling*, 2010).

**Lean.** Good for the core. Lean checks that a canonical form decides isomorphism, that a screen with set inclusion never loses a true hit, that the Jaccard distance is a metric, that the cyclomatic number counts independent rings, and the pigeonhole fact that any fixed-length key has collisions. The full InChI algorithm is not formalized, and its practical success is a matter of tests.

**Links.** Uses F5, O2, math3:D3 (graph theory) and math3:D12 (algorithms). Isomer counting is in math3:D2. Opens X3 and X8; medicinal use is in B12, synthesis planning in O15.

### F10 Machine Learning for Chemistry

```yaml
code: F10
title: Machine Learning for Chemistry
slug: machine-learning-for-chemistry
shelf: F
level: graduate
prereqs: [F5, Q1]
math3: [math3:C12]
phys3: [physics3:F12]
cas: [65]
pages: 450
status: planned
state: 2026-12
```

**Why read it.** In 2017 papers began to report models that predict the energy of a molecule as well as the calculation that they learned from, a hundred thousand times faster. In the same decade other models with excellent scores turned out to know nothing except which laboratory had made the sample. This volume teaches you to build the first kind and to unmask the second. You need no belief in artificial intelligence, only the habit to ask: compared with what, and tested on what?

**Milestone.** You train a model on the QM9 set (about 134,000 small molecules) to a mean absolute error under 1 kcal/mol (4.2 kJ/mol) for atomization energies. Then you split the data by size and by scaffold, watch the error grow, and write one page that says where your model may be used.

**Chapters.** Part I Before the network. 1 What a Model Can Know: can you predict a boiling point from a drawing? A straight line on alkanes and its limits. 2 Turning Molecules into Numbers: what must a description respect? Turn, shift and swap of equal atoms. 3 Neighbours and Kernels: can similarity alone predict? Kernel ridge regression and learning curves that fall by a power law. 4 Baselines: which stupid model must you beat? The mean, the nearest neighbour and the fingerprint forest. Part II Networks. 5 Neurons: what does training do? Gradients on a two-parameter error surface, by hand. 6 Messages on Graphs: how do atoms talk to neighbours? Message passing, and two different molecules that it cannot tell apart. 7 Built-in Symmetry: must the network learn that up is not special? Invariant and equivariant networks. 8 Words and Molecules: can a language model do chemistry? Text models, tools and tests such as ChemBench. Part III Trust. 9 Leaks: how does the answer get into the question? Random splits, near twins and a catalogue of errors. 10 I Do Not Know: how does a model say so? Ensembles, calibration and conformal intervals. 11 Clever Hans: did it learn chemistry or the habits of chemists? The debate on Buchwald-Hartwig yields. Part IV At work. 12 Forces: how do you learn a potential energy surface? A first look, with the full story in Q10. 13 Models That Propose: how do you judge a molecule that a machine invents? Validity, novelty, and can it be made. 14 A Model Card: what must you publish? Data, code, limits and the energy bill.

**Figures.** (1) Learning curves of four methods on one logarithmic plot; (2) a three-views figure of one prediction: the substance, the graph with messages, and the point on a parity plot; (3) the 2D error surface with the path of the optimizer; (4) two different molecules with the same message-passing fingerprint; (5) an interactive molecule that turns while the arrows of an equivariant network turn with it; (6) the same test set under random, scaffold and time splits, three bars; (7) a reliability diagram of an overconfident model and its repair; (8) a model with real descriptors against one with random numbers, with nearly equal scores; (9) a map of chemical space where colour shows the error; (10) a sample of generated molecules with the impossible ones crossed out and the reason; (11) a time line from Hammett's line (1937) to the universal potentials of 2025.

**Experiments.** Landmark work and open data: QM9 (Ramakrishnan and others, *Scientific Data*, 2014); MoleculeNet (Wu and others, *Chemical Science*, 2018); the coupling yields of Ahneman and others (*Science*, 2018) with the comment of Chuang and Keiser, who trained on random features and lost little; the halicin study of Stokes and others (*Cell*, 2020), where a model's proposal was tested against bacteria; OMol25 (2025), an open set of more than 100 million density functional calculations. The reader repeats the random-feature test, which takes one evening and changes how one reads papers.

**Simulations.** `krr`: kernel ridge regression; check: zero training error without regularization and a power-law learning curve on QM9. `mpnn`: a small message-passing network; check: the output does not change under any renumbering of atoms. `equi`: an equivariant layer; check: rotated input gives rotated output to rounding error. `leak`: puts copies of test molecules into training; check: the score jumps while the external error stays. `conformal`: split conformal intervals; check: coverage of at least 90 percent on exchangeable data, and its failure on a shifted set.

**Misconceptions.** "A high score means that it understands": the random-feature model has a high score as well. "More data always helps": more of the same region does not help outside it. "A neural network needs no chemistry": the symmetry built into it is chemistry, and it saves data. "The model gives a number, so it is sure": the reliability diagram answers. "Language models know chemistry because they speak well": the reader tests one with questions whose answers can be computed.

**Recent research.** Scale is the first theme. OMol25 (Levine and others, arXiv 2505.08762, 2025) covers 83 elements and systems of up to 350 atoms, and MACE-OFF (Kovács and others, *Journal of the American Chemical Society*, 2025) gives transferable short-range force fields for organic molecules. Honest tests are the second. Eastman, Pretti and Markland (arXiv 2601.16331, 2026) compared 15 pretrained potentials; other preprints of 2026 report high success in the search for transition states and larger errors for ions in solvents, so the field of use still has to be found by test. Masters, Mahmoud and Lill (*Nature Communications*, 2025) showed that structure models that place a drug in a protein keep the pose even when the binding site is changed so that it should not bind. ChemBench (Mirza and others, *Nature Chemistry*, 2025) compared language models with chemists on more than 2,700 questions and found strong recall beside false confidence. Kapoor and Narayanan (*Patterns*, 2023) list data leakage in 17 fields of science. Open problems: long-range charge, reactions far from the training data, uncertainty that holds outside it, and benchmarks that do not leak into the next model.

**Sources.** Bishop and Bishop, *Deep Learning: Foundations and Concepts* (2024); Schütt and others (editors), *Machine Learning Meets Quantum Physics* (2020); White, *Deep Learning for Molecules and Materials* (open online book, 2022); Butler and others, "Machine learning for molecular and materials science" (*Nature*, 2018).

**Lean.** Partial. Lean checks that kernel ridge regression has one solution, that a message-passing layer commutes with permutations, that averaging over a finite group makes any function invariant, that the listed pair of graphs gives equal messages for ever, and the coverage theorem of conformal prediction for exchangeable data. No theorem says that a trained network is right about a molecule; only tests can do that.

**Links.** Uses F5, Q1, math3:C12 (mathematics of learning) and physics3:F12. Conformal prediction is in math3:P18. Machine-learned potentials have their home in Q10, molecular discovery in X3 and self-driving laboratories in X2.

### F11 Philosophy of Chemistry

```yaml
code: F11
title: Philosophy of Chemistry
slug: philosophy-of-chemistry
shelf: F
level: graduate
prereqs: [F6, Q1]
math3: []
phys3: [physics3:F13]
cas: [20]
pages: 340
status: planned
state: 2026-12
```

**Why read it.** Ask a chemist what a chemical bond is. Then ask a second one. You have used the bond on every page so far, and yet it does not appear in the Schrödinger equation of a molecule. Is water H₂O, when a glass of water holds ions, chains and clusters that change a trillion times in a second? This volume takes such questions seriously. It has no final answers to sell. It gives you the best arguments on each side, and experiments that press on them.

**Milestone.** You write and defend a paper of 3,000 words on one question: does molecular shape come from quantum mechanics, or is it put in by hand? You must state the opposite view so well that its friends would sign it, and you must use the calculation in which ethanol and dimethyl ether share one full Hamiltonian.

**Chapters.** Part I Stuff. 1 Is Water H₂O: what makes a sample water? Kinds, impurity, heavy water and the famous Twin Earth of Putnam. 2 The Same Substance: when are two samples one substance? Ostwald's operational answer, Gibbs's mixing puzzle and Needham's thermodynamic test. 3 What Is an Element: is the sodium in salt the metal? The two meanings of Mendeleev and Paneth, and the vote on isotopes. Part II Structure. 4 What Is a Bond: thing, region or story? Structural and energetic views, quantum topology and bonds as real patterns. 5 Is an Orbital Real: what did the 1999 headlines see? Orbitals as mathematics, densities as measurable, and a fair hearing for both. 6 Where Does Shape Come From: why does a pyramid of ammonia need explaining? Woolley's 1978 argument, Born and Oppenheimer, and the reply of Schwarz. 7 Reduction: is chemistry physics with bad manners? Dirac's sentence of 1929 read to its end, and three meanings of "reduce". 8 Emergence: can the whole do what the parts cannot? Strong and weak claims, and what would count against each. Part III Knowing. 9 Models That Lie Usefully: why do we teach a wrong hybrid? Idealization, from VSEPR to the ideal gas. 10 Making as Knowing: does a synthesis prove a structure? Total synthesis as an argument, and structures that it overturned. 11 Mechanisms: can you see an arrow? Evidence, rival mechanisms and why a mechanism is ruled out and never proved. 12 Laws and Trends: is the periodic law a law? Classification, exceptions and prediction. Part IV Doing. 13 Creating the World We Study: what does it mean that most known substances never existed in nature? Berthelot's sentence, and what we owe for new matter. 14 Machine Answers: is a prediction without a reason an explanation? Models that predict folds and yields.

**Figures.** (1) A glass of water at four scales, with a different answer to "what is this" beside each; (2) a phase diagram used as a test of sameness; (3) the electron density of ethanol with bond paths, beside the usual drawing; (4) one Hamiltonian with two molecules below it, ethanol and dimethyl ether, and the question mark between them; (5) an argument map of the shape debate, with each premise in a box and its attackers; (6) the double well of ammonia with its two shapes and the state that is neither; (7) images from the 2025 X-ray laser study in which an 11-atom molecule exploded and showed its zero-point motion; (8) a time line from Aristotle's elements to Paneth's; (9) a table of six models with what each keeps and what each throws away; (10) an interactive slider that turns a wave function into a density and then into a stick drawing, with the loss at each step named.

**Experiments.** Landmark work that bears on the questions: the copper oxide density of Zuo and others (*Nature*, 1999) and the replies in the literature; the ammonia inversion line at 23.8 GHz; matter-wave interference of large molecules in Vienna; and Richard and others, "Imaging collective quantum fluctuations of the structure of a complex molecule" (*Science*, 2025). Thought experiments get the same care: Twin Earth, and a sample of water from which each ion is removed. Bench tests for a seminar: classify 12 household liquids by a boiling curve alone and see which "substances" survive the test.

**Simulations.** `doublewell`: tunnelling between two shapes; check: a splitting that corresponds to 0.79 cm⁻¹ with the measured ammonia barrier model. `density`: electron density of H₂⁺ from two orbitals; check: it integrates to one electron and has a bond critical point at the centre. `mixing`: entropy of mixing of two ideal gases as they become more alike; check: 2R ln 2 for one mole of each until they are the same, then zero. `patterns`: compresses a table of molecular energies with and without bonds as a concept; check: the bond description needs fewer bits for the same error.

**Misconceptions.** "Philosophy starts where science stops": the shape question changes how a nuclear quantum calculation is set up. "Quantum mechanics has reduced chemistry, end of story": the textbooks fix the nuclei first. "Orbitals have been photographed": what was mapped was a density. "Everything is a model, so all is equal": models fail different tests. "Water is H₂O by definition": the reader tries to write the definition.

**Recent research.** The debate on shape is alive. Franklin and Seifert, "The Problem of Molecular Structure Just is the Measurement Problem" (*British Journal for the Philosophy of Science*, 2024), argue that the puzzle is not special to chemistry; Seifert examines the case for strong emergence in "The Strong Emergence of Molecular Structure" (*European Journal for Philosophy of Science*, 2020) and reads bonds as real patterns in "The Chemical Bond is a Real Pattern" (*Philosophy of Science*, 2023). Hendry argues for a downward role of structure, and others answer that no physics is left out. Havstad, "Messy Chemical Kinds", and Needham, "Determining Sameness of Substance" (both *British Journal for the Philosophy of Science*), dispute what makes a chemical kind. The article "Philosophy of Chemistry" in the *Stanford Encyclopedia of Philosophy* was revised in March 2026. Open questions: whether decoherence supplies shape, whether any experiment could tell strong from weak emergence, and what kind of understanding a black-box model gives.

**Sources.** Weisberg, Needham and Hendry, "Philosophy of Chemistry" (*Stanford Encyclopedia of Philosophy*, 2011, revised 2026, free); Scerri and Fisher (editors), *Essays in the Philosophy of Chemistry* (2016); van Brakel, *Philosophy of Chemistry* (2000); Chang, *Is Water H₂O? Evidence, Realism and Pluralism* (2012); Woolley, "Must a Molecule Have a Shape?" (*Journal of the American Chemical Society*, 1978).

**Lean.** Little, by nature. Lean can check the formal pieces that the arguments use: that two molecules with the same particles have the same Hamiltonian because the operator names only charges and masses, that the ground state of a symmetric double well can be taken even or odd, that the entropy of mixing jumps when two gases become equal, and that an operational sameness test is or is not an equivalence relation. The step from such a statement to a claim about the world is what philosophy is for, and Lean cannot take it.

**Links.** Uses F6 and Q1; the measurement problem is in physics3:Q15 and general philosophy of physics in physics3:F13. The bond in computation is in Q1 and Q2, the element in P1, and explanation by machines returns in F10 and X3.

### F12 History of Chemistry since 1945

```yaml
code: F12
title: History of Chemistry since 1945
slug: history-of-chemistry-since-1945
shelf: F
level: graduate
prereqs: [F6, B1, Q1]
math3: []
phys3: [physics3:F14]
cas: [20]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** In 1945 a chemist determined a structure by taking a molecule apart over years. In 2026 a student loads a tube, goes for coffee, and has the answer. In the same 81 years chemistry fed billions, thinned the ozone layer and closed the hole again in part, gave us the contraceptive pill, silicone, lithium batteries and persistent pollution. Many of the people who did this left letters, interviews and laboratory books. You read them here, and you learn to doubt the neat version that winners tell.

**Milestone.** You rebuild one full story from sources: from the paper of Molina and Rowland in 1974, through the hole that Farman, Gardiner and Shanklin reported in 1985 and the Montreal Protocol of 1987, to your own plot of CFC-11 in the air from NOAA data, with the slowdown of its decline after 2012 that led investigators to new, illegal production.

**Chapters.** Part I New eyes. 1 After the War: what did chemists do with the machines of the war? Isotopes, vacuum tubes, surplus radar and the new funding of science. 2 The Instrument Revolution: what happened to the art of degradation when spectra arrived? NMR, mass spectrometry and the loss of a craft. 3 Lines in a Photograph: who saw what in the structure of DNA? Franklin, Gosling, Wilkins, Crick and Watson, with the letter and the draft that came to light in 2023. 4 Bonds by Computer: who computed when "computer" was a person? From rooms of calculators to Gaussian and density functionals. Part II New matter. 5 Woodward's Art: why would a hundred people build vitamin B₁₂? Synthesis as sport, school and theory. 6 Plastic Century: how did a dirty reactor give straight chains? Ziegler, Natta, polypropylene and what came after. 7 Heavy Elements: who may name an element? Berkeley, Dubna, Darmstadt, RIKEN and the wars about names. 8 Football and Sheets: how do you find a molecule by accident? C₆₀ in 1985, nanotubes and graphene. Part III Chemistry in society. 9 Pills: who tested, who gained and who was not asked? The contraceptive pill, thalidomide and Frances Kelsey. 10 Silent Spring: who listened to Rachel Carson? DDT, regulation and green chemistry. 11 The Sky: how did a spray can reach the stratosphere? CFCs, a hole and a treaty that works. 12 Bhopal: what happened on the night of 2 to 3 December 1984, and who paid? Responsibility after a disaster. 13 Batteries: why did a 1970s idea need until 1991? Whittingham, Goodenough, Yoshino and an industry in Asia. Part IV The near past. 14 From Click to Code: what do the prizes of 2020 to 2026 say about where chemistry went? Editing, catalysis with small molecules, click, dots, proteins, frameworks and handedness, and who was left out.

**Figures.** (1) A double time line, chemistry above and world events below, 1945 to 2026; (2) one structure proof in 1940 and in 2026, drawn as two paths with their time; (3) a redrawing of photograph 51 with the geometry that gives the helix; (4) a graph of the largest molecule computed at a fixed quality by year; (5) a family tree of Woodward's students; (6) a map of the three laboratories that made the superheavy elements, with claims and dates; (7) the NOAA curve of CFC-11 with the 2012 change of slope marked; (8) a three-views figure of ozone loss: the satellite map, the chlorine cycle with atoms, and the hole area by year; (9) an open-licence photograph of the first rack of lithium cells beside its reaction scheme; (10) a network of co-authors that shows how teams grew from two names to 60; (11) a world map of chemistry papers by country in 1960, 1990 and 2020.

**Experiments.** Primary sources: Watson and Crick, Wilkins and others, and Franklin and Gosling (*Nature*, 25 April 1953); Molina and Rowland (*Nature*, 1974); Farman, Gardiner and Shanklin (*Nature*, 1985); Kroto and others, "C₆₀: Buckminsterfullerene" (*Nature*, 1985); the oral histories of the Science History Institute, which are free to read. Data: NOAA records of halocarbons; the Nobel nomination archive, which opens after 50 years; bibliographic data from OpenAlex. A task in oral history: you interview an older chemist or technician in your town, with written consent, and deposit the record.

**Simulations.** `cfcair`: a box model of CFC-11 with emissions and a lifetime; check: with zero emission it falls to 1/e in the published lifetime of about 52 years. `helix`: diffraction of a helix; check: the cross of photograph 51 and the missing fourth layer line for a double strand with the right offset. `priority`: counts claims, confirmations and dates for elements 102 to 118; check: the published decisions of the joint IUPAC and IUPAP groups. `teams`: author numbers by year in open data; check: totals against the source database.

**Misconceptions.** "Franklin was a wronged helper who did not understand her photograph": the documents show an equal member of a group of four who came close by herself. "Laws killed the chemical industry": the CFC substitutes came from the same firms. "One genius, one discovery": the author lists and the technicians say otherwise. "Regulation follows science at once": the file on leaded petrol covers half a century. "The Nobel list is the history of chemistry": the reader compiles a second list without it.

**Recent research.** Historians keep finding new papers. Cobb and Comfort (*Nature*, 2023) used an unpublished magazine draft and a letter of 1953 to show Franklin as an equal partner. Solomon and others, "Emergence of healing in the Antarctic ozone layer" (*Science*, 2016), turned a treaty into a measured result, and Montzka and others (*Nature*, 2018) found the unexpected emissions of CFC-11. The search for elements goes on: Gates and others (*Physical Review Letters*, 2024) made livermorium with a titanium-50 beam as a step to element 120, and up to December 2026 nobody has reported an accepted atom of 119 or 120. Open questions for historians: how computing changed what counts as an explanation, the history of chemistry in China, India, Africa and South-East Asia after independence, the archives of firms, and how to preserve born-digital laboratory records. The significance of the prizes of 2024 and 2025 is still too close to judge, and the volume says so.

**Sources.** Morris, *From Classical to Modern Chemistry: The Instrumental Revolution* (2002); Reinhardt (editor), *Chemical Sciences in the 20th Century* (2001); Brock, *The Fontana History of Chemistry* (1992), last chapters; Chapman, *Superheavy: Making and Breaking the Periodic Table* (2019); Carson, *Silent Spring* (1962), as a primary source.

**Lean.** Only the small quantitative arguments: the box model of a gas with constant emission has one steady state, equal to emission times lifetime, and approaches it as an exponential; the layer lines of a helix come from a Fourier series; a chlorine cycle is catalytic because the net reaction does not contain chlorine. Lean says nothing about who deserves credit. For that you need archives, dates and fair judgement.

**Links.** Uses F6, B1 and Q1; physics3:F14 tells the sibling story. The science of the ozone layer is in E3, batteries in M9, polyolefins in M11, superheavy elements in I12, frameworks in M13, and handedness in X5.

### F13 Doing Research in Chemistry

```yaml
code: F13
title: Doing Research in Chemistry
slug: doing-research-in-chemistry
shelf: F
level: graduate
prereqs: [F5, A3]
math3: []
phys3: []
cas: [20]
pages: 320
status: planned
state: 2026-12
```

**Why read it.** Courses give you questions that have answers. Research gives you a fume hood, a vague idea and a failed reaction on Friday evening. Most of what helps then is never written down: how to choose a problem that you can finish, how to read forty papers without drowning, what to do when the supervisor is wrong, and when to stop. This volume writes it down. It also tells you that nearly everybody feels like a fraud in the first year.

**Milestone.** You finish two things that will stand in public. The first is a careful reproduction of one published result, computed or measured, with every deviation reported. The second is a plan for a small project of your own: question, prediction, method, stopping rule and safety, registered with a date before the first measurement.

**Chapters.** Part I Choosing. 1 A Question That Fits: how do you find a problem that is neither done nor hopeless? Size, luck and a list of ten bad questions made good. 2 Reading: how do you read a paper in ten minutes, and when do you give it ten hours? Figures first, then the supporting information. 3 The Map of What Is Known: how do you search so that you do not repeat 1987? Citation chains, patents and reaction databases. Part II Working. 4 The First Week: what do you try first? The cheapest test that could kill the idea. 5 Controls: which experiment would show that you are wrong? Blanks, positive controls and the palladium in the "metal-free" flask. 6 When It Fails: is it you, the reagent or the idea? A tree of doubt, one branch at a time. 7 The Record: what will you need in five years? Notebooks, sample names, files and backups. 8 Is It New, Is It Pure, Is It Yours: what proof does a new compound need? Characterization, yields and round numbers that look suspicious. Part III Telling. 9 Figures and Words: how do you tell a story without bending it? One paper built figure by figure. 10 Review: how do you judge a stranger's work kindly and hard? A real referee report line by line. 11 The Talk: what will a tired audience keep? One question and three pictures. Part IV People. 12 Integrity: how do good people slide? Cropped spectra, selected runs and the famous retractions. 13 Credit and Care: who is an author, and what do you do about a bad supervisor? Rights, help and mental health. 14 Money and Time: how do you ask for support? A two-page proposal, a budget and a plan for finishing.

**Figures.** (1) A map from a vague wish to a testable question in five steps; (2) an annotated first page of an open-access paper with the reading path drawn on it; (3) a tree of doubt for a failed coupling; (4) two bar charts of the same data, honest and bent; (5) a graph of replicate yields with their spread beside the single number that was printed; (6) a facsimile of a good notebook page and of a bad one; (7) a three-views figure of one claim: the crystal, the structure, the spectrum, each with its test; (8) a flow chart of a paper from submission to correction, with the real waiting times of one journal; (9) a time line of a doctorate with the low points included; (10) a retraction network that shows how a false result spreads through later papers; (11) a filled-in budget for a project that costs less than a bicycle.

**Experiments.** Data and cases: *Organic Syntheses*, where editors repeat every procedure before print; Bergman and Danheiser, "Reproducibility in Chemical Research" (*Angewandte Chemie*, 2016), who report from that experience; the CO₂ isotherms compared by Park, Howe and Sholl (*Chemistry of Materials*, 2017); the retraction notes on room-temperature superconductivity (*Nature*, 2022 and 2023); Crossref and Retraction Watch data, which are open. Your own work: a computational reproduction with F5 methods, or a kitchen-safe measurement such as the kinetics of vitamin C and iodine tincture in drops, with five replicates and a written plan.

**Simulations.** `fork`: 20 outcomes and a free choice of the best; check: the chance of at least one false finding is 1 − 0.95²⁰ = 0.64. `replicate`: yields drawn with day-to-day and person-to-person spread; check: the variance parts come back from the data. `stopping`: stop when the result looks good; check: the false alarm rate grows above 5 percent and returns to it with a corrected rule. `citation`: how a retracted claim spreads in a random citation graph; check: totals conserve papers and match the exact branching mean.

**Misconceptions.** "A good project never fails": the tree of doubt shows that a clear failure is a result. "I must read everything first": the first cheap test tells you what to read. "One good run is proof": the replicate figure answers. "Negative results cannot be published": the volume lists where they were. "Asking for help shows weakness": the case studies show what silence cost.

**Recent research.** Chemistry began to measure itself. In a survey of 1,576 researchers (Baker, *Nature*, 2016) 87 percent of the chemists said that they had failed to reproduce a result of others. In 2022 a team of more than 100 authors gave the same 18 isotherms to 61 laboratories and got widely different BET areas ("How Reproducible are Surface Areas Calculated from the BET Equation?", *Advanced Materials*). Leeman and others (*PRX Energy*, 2024) disputed the claims of an autonomous laboratory, and the original authors published a correction in January 2026 that lowers the count of made targets from 41 to 36. High-pressure superconductivity papers were retracted in 2022 and 2023. Open questions: which small change in training or publishing makes chemistry more reproducible, how to reward people who check others, how much text written by language models editors should accept, and how to give credit for data, code and technical work.

**Sources.** Booth and others, *The Craft of Research* (5th edition, 2024); Whitesides, "Whitesides' Group: Writing a Paper" (*Advanced Materials*, 2004); National Academies, *On Being a Scientist* (3rd edition, 2009, free); Nosek and others, "The preregistration revolution" (*Proceedings of the National Academy of Sciences*, 2018); the *ACS Guide to Scholarly Communication* (2020 onward, online).

**Lean.** Little. Lean checks the arithmetic of deceit and care: the chance of a false finding among n independent tests, the bound of Bonferroni, and the fact that stopping at a chosen moment changes the error rate, shown on a finite tree of outcomes. It cannot check honesty, novelty or a good choice of problem.

**Links.** Uses F5 and A3; physics3:F15 is the sibling for physics. Reproducibility as a research subject is in X8, writing for learners in F14, and safety plans in F15. Opens F16 and X8.

### F14 How People Learn Chemistry

```yaml
code: F14
title: How People Learn Chemistry
slug: how-people-learn-chemistry
shelf: F
level: graduate
prereqs: [F3, P2]
math3: []
phys3: [physics3:F16]
cas: [20]
pages: 350
status: planned
state: 2026-12
```

**Why read it.** You explain the mole three times. The student nods three times, and the test shows that nothing arrived. This is not bad will. A chemist jumps between the beaker, the particles and the symbols without noticing, and a beginner stands in front of three foreign worlds at once. This volume shows you what learners see, how you can find it out, and which ways of teaching have evidence behind them.

**Milestone.** You choose one stubborn idea, such as "bubbles in boiling water are hydrogen and oxygen", build a lesson on it, and teach at least ten people. A question set before and after gives a normalized gain with its uncertainty, and you compare it with a second group that got the usual explanation. If the lesson fails, you publish that too.

**Chapters.** Part I How minds meet matter. 1 Three Worlds at Once: why is chemistry hard? Johnstone's triangle of 1991, and why these books show three views together. 2 The Narrow Door: how much can you hold in your head? Working memory, chunks and why experts forget. 3 What They Already Believe: where do wrong ideas come from? Good everyday reasons for sugar that "disappears". 4 Intuition as Material: are misconceptions stones in the way, or bricks? Two theories and what each tells a teacher to do. Part II The hard places. 5 Particles: do atoms of gold shine? Sizes, empty space and motion. 6 The Mole: why does a counting word scare people? Proportional reasoning first, then the word. 7 Balance: why do students add water to push an equilibrium the wrong way? Reasoning by a slogan against reasoning by Q and K. 8 Bonds: where does the energy come from? Why "breaking bonds releases energy" survives so many exams. 9 Arrows on Paper: do students think with curved arrows or decorate with them? Part III Teaching. 10 Active Classes: does talking to a neighbour help? The meta-analyses and their limits. 11 The Laboratory: what do people learn there? Recipes, inquiry and what the evidence cannot yet say. 12 Pictures and Screens: when does an animation mislead? Simulations, 3D models and Mayer's principles. 13 Asking: how do you write a question that shows thinking? Diagnostic tests, interviews and rubrics. 14 Everyone: who feels welcome in the room? Language, disability, belonging, and teaching where there is no laboratory. 15 The Machine Tutor: when does an AI help, and when does it think for the student?

**Figures.** (1) Johnstone's triangle with salt water at its three corners; (2) six drawings of a boiling pot by learners, each with the idea behind it; (3) a memory meter that fills while a student converts grams to particles; (4) a flow diagram of answers before and after one lesson, with the paths that got worse; (5) a forest plot of the active learning studies; (6) two versions of one figure, crowded and repaired; (7) an interactive test item with the share of learners who choose each answer; (8) a three-views figure that breaks its own rules, for the reader to mend; (9) an equilibrium problem solved by slogan and by quotient, side by side; (10) a graph of a gain curve over a year with the forgetting included; (11) a photograph of a kitchen laboratory in a school without gas or fume hood.

**Experiments.** Landmark studies: Nurrenbern and Pickering, "Concept learning versus problem solving: Is there a difference?" (*Journal of Chemical Education*, 1987), who found students that solved gas problems and could not choose the right particle picture; Freeman and others (*Proceedings of the National Academy of Sciences*, 2014), 225 studies of active learning; Theobald and others (same journal, 2020) on narrowing gaps for underrepresented students. Your own work, with consent and without risk to grades: ten clinical interviews with a glass, a teabag and a sheet of paper; a two-group lesson; a repeat of a published test item in another language, for example Vietnamese.

**Simulations.** `gain`: normalized gain with bootstrap intervals; check: known values for made-up classes, and the bias for students who start near the top. `clusters`: classes and not persons are assigned to a method; check: the effective sample size falls as 1 + (m − 1)ρ predicts. `forget`: spaced against massed practice in a simple memory model; check: the exponential limit for one repetition. `regress`: weakest students "improve" with no teaching; check: the exact regression to the mean for a given test reliability.

**Misconceptions.** "Clear explanation is enough": the before and after flow says no. "Students are empty vessels": the interviews show full ones. "People have learning styles, visual or verbal": controlled tests do not support teaching to a style. "A fun experiment teaches by itself": ask the audience one week later what it showed. "If the class average rose, the lesson worked": `regress` and a comparison group settle it.

**Recent research.** The active learning evidence is strong but uneven: Rahman and Lewis (*Journal of Research in Science Teaching*, 2020) found for chemistry that effects vary with method and with study quality. Cooper and Stowe, "Chemistry Education Research: From Personal Empiricism to Evidence, Theory, and Informed Practice" (*Chemical Reviews*, 2018), set the frame of the field. Generative AI is the new variable. Clark and Fergus and others (both *Journal of Chemical Education*, 2023) tested chatbots on chemistry exams and found uneven answers; a randomized trial with an AI tutor in a physics course reported larger gains than an active class (Kestin and others, *Scientific Reports*, 2025), while a field study in school mathematics found harm when the tool was taken away (Bastani and others, *Proceedings of the National Academy of Sciences*, 2025). The two do not conflict: the design of the help matters. Open questions: how long gains last, what laboratories teach that nothing else does, and what works outside rich countries, where few studies are done.

**Sources.** Taber, *The Nature of the Chemical Concept* (2019); Bretz, "Novak's Theory of Education: Human Constructivism and Meaningful Learning" (*Journal of Chemical Education*, 2001); Johnstone, "Why is science difficult to learn? Things are seldom what they seem" (*Journal of Computer Assisted Learning*, 1991); National Research Council, *How People Learn* (expanded edition, 2000, free); Schwartz, Tsang and Blair, *The ABCs of How We Learn* (2016).

**Lean.** Almost nothing, and that is fitting. Lean checks the design effect for classes of equal size, regression to the mean for jointly normal scores, and bounds on the normalized gain. No theorem says how a person learns; only careful studies with real people do.

**Links.** Uses F3 and P2; physics3:F16 is the sibling. The methods for a full study are in F16. The handbook's own design rules (three views, question first) are tested here. Causal inference is in math3:P16.

### F15 Chemical Safety, Hazards and Security

```yaml
code: F15
title: Chemical Safety, Hazards and Security
slug: chemical-safety-hazards-and-security
shelf: F
level: graduate
prereqs: [F2, O2, P4]
math3: []
phys3: []
cas: [4, 47, 50, 59]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** On 23 March 2005 a tower in Texas City overfilled, and 15 people died in trailers that need not have stood there. Nobody that morning wanted harm. The same chemistry that feeds and heals can crush, burn and poison, by accident or by will, and people have built laws, sensors, habits and one of the most successful arms treaties in history to hold it back. In this volume you learn to see danger early, to read accidents without blame, and to stand with those who refuse to misuse chemistry.

**Milestone.** You analyse one accident from the full report of the US Chemical Safety Board: a time line, a cause map with at least three broken barriers, and three changes that would have saved lives. You also draw up the record of the Chemical Weapons Convention from OPCW documents: 193 States Parties, 72,304 tonnes of declared agents destroyed by 7 July 2023, and what has been found since. The volume teaches recognition, law and prevention. It contains no recipe and no hint of one.

**Chapters.** Part I Seeing danger. 1 Hazard, Risk and Fear: why do we fear the wrong things? Numbers for kitchens, roads and laboratories. 2 The Data Sheet: how do you read 16 sections in five minutes? What a sheet knows and what it leaves out. 3 Poison Is Dose and Route: how do experts set a safe limit? A short recall of B11 and the meaning of exposure limits. 4 Fire: what does a flame need, and what takes it away? Flash points, vapours that creep along floors, and extinguishers. 5 Heat That Runs Away: why does a big pot behave unlike a small one? Heat grows with volume and escapes through a surface. 6 Bad Neighbours: what must never share a shelf? Incompatibility as a pattern, read from accidents. Part II Reading accidents. 7 Dust, Tanks and Trailers: what do Texas City, Imperial Sugar, West and Superior have in common? Four investigations. 8 Laboratories: why are universities more dangerous than many factories? Training, culture and what a near miss is worth. 9 Barriers: why do holes line up? Layers of protection, design that removes the hazard, and human factors. Part III Law and life. 10 Who Decides: how does a substance get permission? GHS, REACH, occupational limits, transport rules and waste. 11 Emergencies: what do you do, whom do you call, and what must you never do? Sirens, shelter, decontamination as a public skill, and the poison centre. Part IV Security. 12 A Century of Chemical Weapons: how did a crime become a ban? Ypres in 1915, Halabja, Ghouta and the survivors. 13 The Convention: how do you check that nobody cheats? The OPCW, inspections, schedules, designated laboratories and the work that is left. 14 The Chemist's Conscience: what do you owe the world for what you know? Dual use, The Hague Ethical Guidelines and how to refuse.

**Figures.** (1) A risk ladder with everyday and industrial risks on one logarithmic scale; (2) an annotated safety data sheet with the five lines to read first; (3) heat made and heat lost against temperature, with the point of no return; (4) an interactive figure where the reader scales a vessel and sees surface per volume fall; (5) a cause map of Texas City with each barrier and its hole; (6) a three-views figure of a dust hazard: the sugar on a beam, the particle with its surface, and the pressure curve from an investigation; (7) a storage plan of a school prep room, before and after; (8) a graph of declared stockpile destruction from 1997 to 2023; (9) a world map of the States Parties and of the states outside; (10) a drawing of how a sample travels sealed from a site to two designated laboratories; (11) a time line from the Hague conventions to the review conference planned for 2028; (12) an open-licence photograph of the memorial at Ypres.

**Experiments.** Case studies and exercises, not hazard on a bench: the free reports and animations of the US Chemical Safety Board on Texas City (2005), Imperial Sugar (2008), West (2013) and Husky Superior (2018); the Bhopal record of 1984; the OPCW annual reports. At home: a survey of cupboards with a list of what must stay apart and how to store it; a walk to find exits and extinguishers in a public building; a table-top drill with a pretended spill of coloured water. In a supervised laboratory: training with an extinguisher simulator, a glove change test with fluorescent dye, and a check of a fume hood.

**Simulations.** `runaway`: the heat balance of a cooled vessel for an imaginary reaction, with pure numbers and no substance; check: Semenov's critical value 1/e. `bowtie`: failure chances through layers of protection; check: the exact product for independent layers, and the much larger value when two share one cause. `plume`: Gaussian spreading of a harmless tracer; check: total mass conserved and agreement with a published open tracer experiment. `inspect`: chance that random inspections find a rare violation; check: the hypergeometric formula.

**Misconceptions.** "No accident for ten years means safe": the near-miss log says more. "The operator was to blame": the cause maps lead to design, training and money. "Chemical weapons are history": inspectors destroyed newly found munitions in Syria in 2026. "Natural products are mild": botulism settles it. "Safety rules are paperwork": each rule in chapter 10 has an accident behind it.

**Recent research.** Ménard and Trant, "A review and critique of academic lab safety research" (*Nature Chemistry*, 2020), found that few studies measure what works, and many depend on what people say about themselves. In 2025 the US government proposed to close the Chemical Safety Board, and Congress kept its funding (*Chemistry World*, 2026). On the treaty side, the Director-General told the States Parties in November 2026 that 42 aerial bombs were destroyed in Syria in August, the first verified destruction there since 2014, that a riot control agent was confirmed in samples from Ukraine, where its use as a method of warfare is forbidden, and that recovery of abandoned weapons in China goes on. A paper by Urbina and others in *Nature Machine Intelligence* (2022) warned that generative models can be misused, and it started a debate on access and safeguards; this volume treats it only as a question of policy. Open problems: safety training with proved effect, early detection of runaway conditions, verification in a time of small flexible plants and AI, and stable money for inspectors.

**Sources.** National Research Council, *Prudent Practices in the Laboratory* (updated edition, 2011, free); Crowl and Louvar, *Chemical Process Safety* (4th edition, 2019); Kletz, *What Went Wrong?* (6th edition with Amyotte, 2019); the *Chemical Weapons Convention* and the OPCW annual reports (free); *The Hague Ethical Guidelines* (OPCW, 2015, free).

**Lean.** Small and useful. Lean checks that surface per volume falls as one over the size, the critical point of the Semenov heat balance as a tangency condition, the product rule for independent barriers and its failure for a common cause, and the inspection formula. It cannot say what risk is acceptable. That is a decision of people, and the volume shows who makes it.

**Links.** Uses F2, O2 and P4. Toxicology has its home in B11, pollution in E11, process safety calculations in T8 and nuclear waste in T29. AI and security return in X3, the mirror-life debate in X5. The handbook's hazard policy is printed as an appendix.

## Research

### F16 Research in Chemistry Education

```yaml
code: F16
title: Research in Chemistry Education
slug: research-in-chemistry-education
shelf: F
level: research
prereqs: [F13, F14]
math3: [math3:P2]
phys3: [physics3:F17]
cas: [20]
pages: 340
status: planned
state: 2026-12
```

**Why read it.** Every teacher has an opinion on how chemistry should be taught, and most of us have the same evidence: it worked for me. This volume is for the reader who wants to know better. You learn to design a study that could prove you wrong, to interview without putting words in a mouth, and to handle data from classes and not from flasks. The first object of study lies in your hands: does this handbook teach, or does it only please?

**Milestone.** You carry one study from question to open archive: a registered plan, ethical approval or its equivalent, an instrument with evidence for its validity, data from at least two groups, an analysis that respects classes, and a report that another team could repeat. Before that, you reproduce one published effect size from open data to two digits.

**Chapters.** 1 A Question Worth a Year: what do we not know about learning chemistry? From "does it work" to "for whom, when and why". 2 Theories That Forbid Something: which theory could your data hurt? Information processing, meaningful learning, resources and social views. 3 Measuring a Thought: how do you know that a test measures understanding? Validity as an argument, reliability and response process interviews. 4 Listening: how do you learn from 20 people? Think-aloud protocols, coding and agreement between coders. 5 Eyes, Clicks and Pens: what can traces tell? Eye tracking on spectra and mechanisms, log files and drawings. 6 Comparing Fairly: what do you do when you cannot toss a coin for each student? Clusters, matching and honest causal claims. 7 Item by Item: does a question favour one group? Rasch models and differential functioning. 8 Words by the Thousand: can a machine read explanations? Text models for reasoning about mechanisms, their agreement with people and their bias. 9 The Laboratory Question: what does practical work add, and how would you measure it? 10 Pooling: what does the whole literature say? Meta-analysis, small studies and missing failures. 11 Outside Rich Classrooms: whose learners are in the data? Languages, large classes and schools without equipment. 12 The AI Classroom: does help become dependence? Trials with guardrails, delayed tests and the test without the tool. 13 This Handbook on Trial: which of our own rules survive? Three views, question first, home labs, with a protocol that anyone can run.

**Figures.** (1) A map of claims in the field with the weight of evidence as the size of each dot; (2) a validity argument drawn as a bridge whose pillars are kinds of evidence; (3) an open eye-tracking record of a novice and an expert on one infrared spectrum; (4) an item characteristic curve with real responses on it; (5) one study's result with students as units and with classes as units, and the interval that grows; (6) a funnel plot with its empty corner; (7) a causal diagram of a teaching trial with the paths that must be blocked; (8) an interactive figure that shows how a cut-off for significance fills the literature with large effects; (9) a confusion matrix of a machine scorer against two people; (10) a world map of where the studies of one journal were done; (11) the design of the trial of this handbook on one page.

**Experiments.** Landmark studies and open data: Nurrenbern and Pickering (1987) and its many repeats; Freeman and others (2014) and Theobald and others (2020), with data sets that can be analysed again; Harris and others, "Reducing achievement gaps in undergraduate general chemistry could lift underrepresented students into a 'hyperpersistent zone'" (*Science Advances*, 2020), a study of records of many thousand students; the randomized AI tutor trial of Kestin and others (2025). Field work: a small registered replication in the reader's own school or town, with consent, private data kept private and a check that no learner loses.

**Simulations.** `cluster`: a trial with classes as units; check: 5 percent false alarms with the right model and far more with the wrong one. `rasch`: item and person parameters; check: planted difficulties come back, and the total score is sufficient. `funnel`: publishes only significant studies; check: the mean effect is inflated by the exact amount for a truncated normal. `coders`: agreement by chance; check: Cohen's kappa is zero for random coders. `handoff`: performance with and without a tool as skill grows; check: the limit of no tool gives the plain learning curve.

**Recent research.** Methods matured in the last decade. The review of Cooper and Stowe (*Chemical Reviews*, 2018) asked the field to move from personal experience to evidence, and Rahman and Lewis (*Journal of Research in Science Teaching*, 2020) showed for chemistry how strongly effect sizes depend on design. Machine reading of student explanations grew: Yik, Raker and colleagues (*Chemistry Education Research and Practice*, 2021) trained models to judge explanations of acid and base behaviour, and Watts and others (*Journal of Chemical Education*, 2023) did it for organic mechanisms. Studies of generative AI came fast: Tassoti (*Journal of Chemical Education*, 2024) looked at how future teachers write prompts, Kestin and others (*Scientific Reports*, 2025) reported gains with a designed tutor in physics, and Bastani and others (*Proceedings of the National Academy of Sciences*, 2025; a correction was published) reported worse results after free access was taken away. Disputed: how large the benefit of active learning is when classes, and not students, are the units, and what learners gain in laboratories. Open: durable learning after a year, transfer from symbols to matter, evidence from Africa and South-East Asia, and a chemistry-only randomized trial of AI tutors with delayed tests, which the literature search for this plan did not find.

**Sources.** Bunce and Cole (editors), *Nuts and Bolts of Chemical Education Research* (2008) and *Tools of Chemistry Education Research* (2014); American Educational Research Association and others, *Standards for Educational and Psychological Testing* (2014, free); Shadish, Cook and Campbell, *Experimental and Quasi-Experimental Designs for Generalized Causal Inference* (2002); Taber, *Foundations for Teaching Chemistry* (2019); Arjoon and others, "Psychometric Aspects of Chemistry Education" (*Journal of Chemical Education*, 2013).

**Lean.** A few statements of statistics: sufficiency of the total score in the Rasch model, the variance of a class mean with a shared part, the bias of an estimate that is reported only when it is large, and the back-door condition on a finite causal graph. The claims about people stay with experiment. Lean can guard the inference from data to number, and never the step from number to classroom.

**Links.** Uses F13, F14, math3:P2 (statistics) and math3:P16 (causal inference); physics3:F17 is the sibling and shares its instruments. The results feed back into the design rules of this whole handbook and into the reproducibility work of X8.

## Concept homes

| Concept | Home (volume, chapter) | Recalled in |
| --- | --- | --- |
| Dimensional checks and unit algebra | F1, 1 | S15, A1, T1 |
| Logarithmic scales | F1, 2 | P2, E3 |
| Balancing as a kernel of the atom matrix | F1, 3 | S14, P17, T1 |
| Solution of the chain A to B to C (mathematics) | F1, 7 and 9 | P4, B1 |
| Eigenvalues for coupled systems, in chemical form | F1, 9 | P5, Q1 |
| RAMP risk assessment | F2, 1 | F13, F15, O4 |
| GHS pictograms and H codes | F2, 2 | S23, F15 |
| Volumetric technique | F2, 4 and 5 | A1 |
| Crystallization, filtration and reflux as techniques | F2, 6 and 7 | A4, O4, T11 |
| Laboratory notebook | F2, 12 | F13, X8 |
| Uncertainty budget and propagation in chemistry | F3, 5 and 6 | A1, A11, P18 |
| t test and least squares for laboratory data | F3, 8 and 9 | A1, F8 |
| Interlaboratory trials and Horwitz's rule | F3, 11 | A11, X8 |
| Standard atomic weights and natural variation | F3, 12 | P1, A9 |
| Oxidation number as book-keeping in names | F4, 3 | P2, I1 |
| Systematic nomenclature, organic | F4, 8 to 10 | O1, F9 |
| Systematic nomenclature, coordination compounds | F4, 4 | I2 |
| CIP descriptors R, S, E, Z (the naming rule) | F4, 11 | O1, X5 |
| SMILES and InChI, first contact | F4, 12 | F5, F9 |
| Formula parsing and tests of code | F5, 1 and 2 | F9, T1 |
| Stiff rate equations in practice | F5, 8 | P4, E3, P17 |
| Peak integration and baselines | F5, 6 | A3 |
| Phlogiston and the chemical revolution | F6, 4 and 5 | S6, F11 |
| The Karlsruhe congress and atomic weights | F6, 6 and 7 | S20, P1 |
| Discovery of the periodic table | F6, 9 | S21, I1 |
| Point groups of molecules | F7, 2 | P1, I2, P5 |
| Character tables and the reduction formula | F7, 6 and 7 | P5, I6, Q1 |
| Projection operators and symmetry-adapted orbitals | F7, 10 | Q1, I2, I3 |
| Jahn-Teller theorem (the symmetry argument) | F7, 12 | I2, I6 |
| Plane groups and the crystallographic restriction | F7, 13 | A6, M2 |
| Factorial and response surface designs | F8, 2 to 4 | T18, O13 |
| Principal components and partial least squares | F8, 6 and 8 | A13, A17 |
| Bayesian optimization of reactions | F8, 12 | X2, T18 |
| Canonical ordering and InChI in full | F9, 1 and 3 | X8 |
| Molecular fingerprints and Tanimoto similarity | F9, 7 and 8 | F10, B12, X3 |
| Substructure search | F9, 6 | O15 |
| Reaction data and atom mapping | F9, 10 | O15, X3 |
| Message-passing networks for molecules | F10, 6 | Q10, X3 |
| Equivariance as a design rule | F10, 7 | Q10 |
| Data leakage and honest splits | F10, 9 | X3, X8 |
| Uncertainty of learned predictions | F10, 10 | Q10, X2 |
| Molecular shape and the full Hamiltonian | F11, 6 | Q1, X9 |
| Reduction and emergence in chemistry | F11, 7 and 8 | F12 |
| The instrument revolution | F12, 2 | A2, A3 |
| CFC history and the Montreal Protocol | F12, 11 | E3 |
| Preregistration and controls in chemistry | F13, 4 and 5 | F16, X8 |
| Proof of identity for a new compound | F13, 8 | O4, A2 |
| Johnstone's triangle | F14, 1 | F16 |
| Diagnostic questions for chemistry | F14, 13 | F16 |
| Thermal runaway as a danger to recognize | F15, 5 | T8 |
| Cause maps, with layers of protection in use (home T8, 12) | F15, 9 | T8 |
| Chemical Weapons Convention and OPCW | F15, 13 | B11, X3 |
| Ethics of dual use | F15, 14 | X3, X5 |
| Cluster trials and Rasch models in chemistry education | F16, 6 and 7 | F14 |

## Proposed changes

None for codes, titles, levels or page counts. Two small prerequisites could help readers, and the writer left the catalogue as it is: P4 as a second prerequisite of F5, because its chapters 5 and 8 use rate laws (they can also be read with F1 chapter 7 alone), and A2 as a prerequisite of F13, because chapter 8 there asks for the proof of a new structure.
