# Shelf A: Analytical chemistry and measurement

What is in it, how much, where, and how sure are you? Every claim in chemistry rests on an answer to these four questions, and shelf A teaches how to give one. It has 18 volumes: 3 undergraduate, 8 graduate and 7 research volumes, with 7,854 pages of budget.

The shelf starts with things that you can do at a kitchen table. A1 Quantitative Analysis takes a scale, two glasses and an eye and asks how much acid is in the lemon, how much dye is in a glass of water and how far the answer may be from the truth. A2 Structure Determination by Spectroscopy is a book of detective puzzles: a white powder, four spectra, a list of suspects, and one structure that fits all the clues. A3 Instrumental Analysis opens the boxes. It shows what happens inside a spectrometer or a chromatograph, and it lets you build a small one from a shoe box, a diffraction film and a phone.

The graduate volumes each take one family of instruments to the depth that a user in a research laboratory needs. A4 separates mixtures, A5 weighs molecules, A6 reads crystals, A7 turns chemistry into volts and currents, A8 looks at surfaces and single atoms, and A9 uses light. A10 and A11 are about trust: evidence that must stand in court, and numbers that must agree between laboratories all over the world. The research volumes then follow the instruments to the edge of 2026: all proteins of a cell (A12), one cell and one molecule (A13), protein structures from frozen water (A14), diagnosis on a strip of paper (A15), maps of molecules (A16), the unknown compounds around us (A17), and the brightest X-ray sources (A18).

The borders are these. Shelf A owns the measurement: how the signal forms, how large its error is, and what the result can and cannot say. The theory of spectra is in P5, the spin physics of magnetic resonance in P15, electrode kinetics in P7 and P12 and the science of clean surfaces in P13. The statistics of a measurement start in F3, and many-variable data analysis is in F8. Biology that uses the instruments is on shelf B, pollutants and their fate are on shelf E.

Two rules hold on the whole shelf. First, open data come with a licence that somebody has read. The Protein Data Bank, the Electron Microscopy Data Bank and the image archive EMPIAR give their data under CC0. So do most files of the Crystallography Open Database, but the files from journals of the International Union of Crystallography have terms of their own. MassBank gives each record its own licence, and a part of them forbids commercial use. GNPS puts spectra that were given to it directly under CC0 by default, but imported libraries keep their own terms. The data of nmrshiftdb2 are under an extended Open Database License. SDBS is free to look at, asks for at most 50 items a day and keeps all rights, so the handbook links to it and never copies it. The spectra of the NIST Chemistry WebBook also carry copyright notices, so they are linked too. Second, a home laboratory is a real laboratory. The kitchen experiments of A1 to A3 have calibration lines, blanks and uncertainties, and only materials that are safe at home.

From Math 3.0 the shelf uses partial differential equations (math3:N9), Fourier analysis (math3:N8) and statistics (math3:P2). From Physics 3.0 it uses electricity (physics3:E1), optics (physics3:E3), lasers (physics3:E6), solid state physics (physics3:C1) and atomic physics (physics3:Q4). It recalls their results and does not derive them again.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Quantitative Analysis | undergraduate | 2 | P2, F2, F3 | 734 | The vitamin C in a tablet from the readings of a complete analysis, with an uncertainty budget |
| A2 | Structure Determination by Spectroscopy | undergraduate | 2 | O1 | 440 | An unknown structure solved from four spectra, with every rival ruled out |
| A3 | Instrumental Analysis | undergraduate | 3 | A1, A2 | 676 | A home spectrometer with a wavelength error, its own noise and a smallest amount |
| A4 | Separation Science | graduate | | A3, P3 | 440 | The van Deemter curve predicted from diffusion and found in data |
| A5 | Mass Spectrometry | graduate | | A3 | 440 | A formula from an accurate mass and an isotope pattern |
| A6 | X-ray Crystallography and Diffraction | graduate | | A3, F7 | 480 | A crystal structure solved and refined from open intensities |
| A7 | Electroanalysis and Chemical Sensors | graduate | | A3, P7 | 420 | 59.2 mV for each pH unit, and a glucose sensor modelled from enzyme to current |
| A8 | Electron Microscopy and Surface Analysis | graduate | | A3 | 440 | The composition of the top nanometres from a photoelectron spectrum |
| A9 | Vibrational and Optical Spectroscopy | graduate | | A3, P5 | 440 | The gases of a real infrared spectrum measured by a line-by-line fit |
| A10 | Forensic and Trace Analysis | graduate | | A4, A5 | 400 | A likelihood ratio from open data, stated in words a jury can use |
| A11 | Elemental Analysis and Chemical Metrology | graduate | | A3 | 400 | An amount traced to the SI through isotope dilution |
| A12 | Proteomics, Metabolomics and Lipidomics | research | | A4, A5, B2, F8 | 420 | A public proteome searched again with a tested false discovery rate |
| A13 | Single-Cell and Single-Molecule Analysis | research | | A9, B3 | 380 | Molecules counted one at a time, with the loss at each step |
| A14 | Cryo-EM and Electron Diffraction | research | | A6, A8, B1 | 420 | Noise separated from structure in a reconstruction |
| A15 | Lab on a Chip, Wearables and Diagnostics | research | | A7, B1 | 380 | What a positive test means, from binding to the patient |
| A16 | Chemical Imaging | research | | A5, A9 | 380 | A molecular map with a tested error rate for each name |
| A17 | Nontarget Analysis and the Exposome | research | | A10 | 380 | An unknown pollutant taken from a mass to a confirmed structure |
| A18 | Chemistry at Synchrotrons and X-ray Lasers | research | | A6, A8 | 400 | An oxidation state and a bond length read from an absorption edge |

## Undergraduate

### A1 Quantitative Analysis

```yaml
code: A1
title: Quantitative Analysis
slug: quantitative-analysis
shelf: A
level: undergraduate
year: 2
prereqs: [P2, F2, F3]
math3: []
phys3: []
cas: [79]
pages: 734
status: planned
```

**Why read it.** The label on the juice says 30 mg of vitamin C. Who checked, and how? After this volume you can plan the check, follow it from the sample to the report and say how far the number may be from the truth. You measure the acid of a lemon and the solids of a mineral water at home with a kitchen scale. Medicine doses, water safety and fair trade all stand on this skill, and most of it needs patience more than money.

**Milestone.** You get the readings of a complete analysis of a 500 mg tablet of vitamin C (2.84 mmol, which takes 2.84 mmol of I₂): a certificate, three standardisations, five tablets, a blank and a recovery. You give the result with a combined uncertainty, name the largest source of that uncertainty, and then predict the whole titration curve of an acid with three protons from its three constants with no approximation. The titration with iodine tincture at home is a lab of E1.

**Chapters.** The detailed plan is in [../volumes/A1.md](../volumes/A1.md). Part I A number you can trust. 1 The Question before the Balance: what does "how much is in it" mean, and why does the sample decide more than the instrument? 2 From the Sample to the Clear Solution: what gets lost between the spoon and the flask? Drying, dissolving, separating, masking, the recovery and the blank of a whole method. 3 Standards: how can you know a concentration that nobody told you? Part II Equilibrium put to work. 4 Speciation: which form of citric acid is in your lemonade? One balance of charge gives all the forms. 5 Acid-Base Titration: why is the curve flat, then steep, then flat? Mass and charge balance draw the whole curve and choose the indicator. 6 Activity: why does adding table salt shift a pH? Ionic strength and the Debye-Hückel correction. 7 Complexes and Hard Water: how does one claw count calcium and leave iron alone? Conditional constants, masks and metal indicators. 8 Redox Titration: how do you make the oxygen in a river stand up and be counted? Iodine chemistry, end points and side reactions with air. 9 Precipitates and Gravimetry: how did chemists find atomic weights with only a balance? Solubility, purity of a solid and the factor from a solid to an ion. Part III Instruments. 10 Colour and Concentration: why does twice the tea not look twice as dark? The Beer-Lambert law and the three ways in which it fails. 11 Calibration: which line do you draw through the points? Residuals, the matrix, standard additions and detection limits. 12 Electrodes in Use: why does a meter need two buffers before it says a word? Slope and zero, the plot of Gran, electrodes for other ions. Part IV The whole analysis. 13 The Uncertainty Budget: which step should you improve first? The full budget of the vitamin C result. 14 Quality: how do you know that the method of Monday is right today? Control charts, slow drifts and nine laboratories with one serum.

**Figures.** (1) two scatters, of the sample and of the method, as two sides of a right angle; (2) three views of the iodine end point: the blue flash, triiodide in a starch helix, and the ionic equation; (3) speciation diagram of citric acid with a slider for pH; (4) titration curve in three parts, with small particle drawings of what is in the flask at each part; (5) EDTA wrapped round Ca²⁺ in 3D; (6) Beer-Lambert as a stack of thin slices, each of which takes the same fraction of the light; (7) the line of a pH electrode that you age with a slider; (8) two calibration lines with the same r² and different shapes of residuals; (9) a control chart of one kilogram over twelve years, with a step that no single point shows; (10) the standard addition plot that runs back to a negative intercept.

**Experiments.** At home, with a 0.01 g scale, clear glasses and a phone: an honest sample of beans; salt that comes back out of sand in one large or three small washes; three powders that stand open for a week; the acid of a lemon, titrated by weight with washing soda and red cabbage, with weighed citric acid beside it; the solids of a mineral water against its label; two depths of tea with one colour; food colour in an unknown by standard additions; the smallest colour that an eye can see; a control chart of the own scale over twenty mornings. In a supervised laboratory, as pages to read: a base against potassium hydrogen phthalate, EDTA with a metal indicator, oxygen in river water by iodine, a gravimetric precipitate, a pH meter with two buffers. Data labs: certificates of reference materials, a titration curve of 1955, activity coefficients of table salt, river waters, a calibration with an arch, nine laboratories with one serum.

**Simulations.** `speciate`: solves the charge balance of any mixture of acids, bases and ligands; check: mass and charge balance close to 1 part in 10¹², and 0.1 mol/L acetic acid (pKa 4.76) gives pH 2.88. `titrate`: draws exact titration curves; check: pH equals pKa at half equivalence within the known error of that rule for the given dilution. `budget`: propagates uncertainty by formula and by random draws; check: the two agree for a linear model. `calib`: weighted least squares with prediction intervals; check: the 95 percent interval covers the true value in 95 percent of 10,000 simulated lines.

**Misconceptions.** "The equivalence point is always at pH 7": the curve of a weak acid ends above it. "A good r² shows a straight line": figure 8 has two lines with the same r² and one is curved. "A more expensive instrument gives a better result": with 5 percent from the sample, no balance helps. "The end point is the equivalence point": a second indicator gives another end point for the same flask. "The meter measures the pH": it measures a small voltage, and two buffers turn it into a pH.

**Sources.** Harris and Lucy, *Quantitative Chemical Analysis* (10th edition, 2020); Harvey, *Analytical Chemistry 2.1* (open text, CC licence); Skoog, West, Holler and Crouch, *Fundamentals of Analytical Chemistry* (10th edition, 2022); Ellison and Williams (editors), *Quantifying Uncertainty in Analytical Measurement*, the EURACHEM/CITAC Guide CG 4 (3rd edition, 2012).

**Lean.** Lean can prove that the proton balance of a mixture of weak acids has exactly one positive root, because the balance is monotone in [H⁺]; that the fractions of the forms of a polyprotic acid sum to 1; that absorbance is additive when each thin slice absorbs a fixed fraction; and that the least squares line minimises the sum of squares. Real activity coefficients are measured models, so Lean has nothing to prove there.

**Links.** Uses P2 for equilibrium, F2 for safe work and F3 for uncertainty. Opens A3 and P10, and through A3 the graduate shelf; F8 continues calibration with many variables; E6 uses speciation in rivers. The phone as a colorimeter is in P2, the balance and the flask in F2, the comparison between laboratories in F3. Math 3.0: math3:P2 for regression.

### A2 Structure Determination by Spectroscopy

```yaml
code: A2
title: Structure Determination by Spectroscopy
slug: structure-determination-by-spectroscopy
shelf: A
level: undergraduate
year: 2
prereqs: [O1]
math3: []
phys3: []
cas: [73, 80]
pages: 440
status: planned
```

**Why read it.** Nobody has ever seen the label on a molecule. A chemist gets a white powder and a few wiggly lines, and says "this is it, and nothing else". This volume makes you the detective. Each chapter is a case with a victim, suspects, clues, false trails and a verdict, and you close the book able to read the four great witnesses: mass, infrared, carbon and proton.

**Milestone.** Given a mass spectrum, an infrared spectrum, and ¹H, ¹³C and two-dimensional NMR spectra of an unknown of up to 15 carbon atoms, you write one structure, assign each signal to an atom, and give for each rival isomer the one clue that excludes it. The final test is a sealed case from open data that you solve in under an hour.

**Chapters.** The detailed plan is in [../volumes/A2.md](../volumes/A2.md). Part I The witnesses. 1 The Case of the Two Colourless Liquids: both are C₃H₆O, so how do you tell nail polish remover from its twin? Count rings and double bonds first, as F4 taught it. 2 The Case of the Missing Mass: four gases all weigh 44, so who was in the bottle? 3 The Case of the Twin Peaks: why do two peaks of equal height, two units apart, shout "bromine"? 4 The Case of the Broken Vase: can you rebuild a molecule from its pieces? Fragments and the McLafferty rearrangement. 5 The Case of the Singing Bond: which group rings at 1715 cm⁻¹? Infrared as springs and masses, and a section of its own on ultraviolet and visible light. Part II The star witness. 6 The Case of the Quiet Carbons: why does a molecule with ten carbons show only seven lines? ¹³C NMR counts kinds of atom, and symmetry explains the silence. 7 The Case of the Shielded Proton: what does a proton know about its neighbours' electrons? Chemical shift, ring currents and integrals. 8 The Case of the Talking Neighbours: why do three lines stand in the ratio 1 : 2 : 1? Spin coupling, and the 16 Hz that says "trans". 9 The Case of the Vanishing Signal: who left when a drop of heavy water came in? Part III The hard cases. 10 The Map of the Crime: who is bonded to whom? 11 The Case of the Spice Jar: thymol and carvacrol share a formula and a smell of oregano, so which is in the jar? NOE and long-range correlation decide. 12 The Case of the Two Hands: can a spectrum see left from right? Polarised light, chiral helpers and their limits. 13 The Wrong Verdicts: how did good chemists publish wrong structures? Hexacyclinol and aquatolide, and the computed shifts and crystals that corrected them. 14 The Cold Cases: thirty sealed files from open data, from easy to mean, with hints in steps.

**Figures.** (1) opening spread as an evidence board: spectrum clippings, strings and suspect cards; (2) a decision flow from formula to rings and double bonds; (3) isotope patterns for Cl, Cl₂, Br and BrCl as bars that the reader can build; (4) three views of a carbonyl stretch: the band, the moving atoms, the spring equation; (5) three views of chemical shift: the signal, electrons that shield the nucleus, the ppm formula; (6) splitting trees that open step by step; (7) ring current of benzene with its field lines, protons in and out; (8) an HMBC map with the arrows drawn on the molecule at the same time; (9) one full solved case as a comic of eight panels; (10) the two proposed structures of aquatolide in 3D with their computed and measured shifts.

**Experiments.** At home: clay models of every suspect; a pack of cards in which one suit stands for ³⁷Cl builds an isotope pattern; a bag on a rubber band for mass and note; coloured water before a card spectroscope; a pair of gloves that tells left from right. The polarimeter with sugar syrup is a lab of O1. In a supervised laboratory, as pages to read: a mass spectrometer, infrared spectra of a kitchen set of pure compounds, the magnet, a crystal in X-rays. Real data: records of the Chemotion repository whose own licence is CC BY 4.0, the metabolomics records of the BMRB, the records of Empa in MassBank (CC BY), and the NMR data of aquatolide (CC0). nmrshiftdb2 (extended Open Database License) and SDBS are places to look up a spectrum by hand, by link only, SDBS within its limit of 50 items a day.

**Simulations.** `isotopes`: computes the pattern of any formula; check: Br₂ gives 1 : 1.95 : 0.95 from the natural abundances. `formulas`: lists all formulas for a mass and a tolerance; check: at the formula mass 44.0262 within 5 parts per million only C₂H₄O remains among C, H, N and O (the ion has 44.0257, because it lacks an electron). `spins`: exact spectra of up to eight coupled spins; check: an AB pair keeps its total intensity and goes to two clean doublets when the shift difference is large. `suspects`: lists every isomer of a small formula and strikes out those that a clue excludes; check: C₄H₁₀O has seven constitutional isomers.

**Misconceptions.** "Each peak in a mass spectrum is a piece that must be explained": many are not, and the case is still solved. "The tallest peak is the molecule": in most electron ionisation spectra it is a fragment. "Splitting counts the protons on the same carbon": case 8 counts the neighbours. "A spectrum that fits proves the structure": case 13 shows spectra that fitted a wrong one, and a good detective tries to break the verdict.

**Sources.** Silverstein, Webster, Kiemle and Bryce, *Spectrometric Identification of Organic Compounds* (8th edition, 2014); Field, Sternhell and Kalman, *Organic Structures from Spectra* (6th edition, 2020); Pavia, Lampman, Kriz and Vyvyan, *Introduction to Spectroscopy* (5th edition, 2015); Kuhn and colleagues, "Twenty years of nmrshiftdb2: A case study of an open database for analytical chemistry", *Magnetic Resonance in Chemistry* (2024); Nicolaou and Snyder, "Chasing Molecules That Were Never There: Misassigned Natural Products and the Role of Chemical Synthesis in Modern Structure Elucidation", *Angewandte Chemie International Edition* (2005).

**Lean.** Lean can check the formula for rings and double bonds from the handshake lemma of a graph, the binomial and multinomial intensities of isotope patterns and first-order multiplets, the eigenvalues of the 4 by 4 Hamiltonian of two coupled spins, and a count of isomers by enumeration. The link from a shift to a structure is evidence, not a theorem, so it has no Lean part.

**Links.** Uses O1 for structures and isomers and F4 for the count of rings and double bonds. Opens A3, O4 and P15; P5 explains why the lines are there, A5 goes deeper into fragments, F9 lets a program play detective. Physics 3.0: physics3:Q2 for spin, as further reading.

### A3 Instrumental Analysis

```yaml
code: A3
title: Instrumental Analysis
slug: instrumental-analysis
shelf: A
level: undergraduate
year: 3
prereqs: [A1, A2]
math3: []
phys3: [physics3:E1]
cas: [73, 79, 80]
pages: 676
status: planned
```

**Why read it.** A modern instrument is a closed box that prints a number to six digits. If you do not know what is inside, you must believe it. In this volume you open the boxes one by one on paper, build one of them from a shoe box, a film and a phone, and learn to ask the question that separates an operator from an analyst: what would this number be if the substance were not there?

**Milestone.** You build a spectrometer from a box, a slit and a diffraction film, take its scale from a ruler and the grating rule, and photograph the band of a food colour in water. You report four numbers: the wavelength of the darkest place with its error in nanometres, the band that your slit lets through, the scatter of twenty blanks, and the smallest number of drops in a litre that you can tell from water. Then you read the mercury lines at 435.8 nm and 546.1 nm in the open spectrum of a lamp and find by how much a real instrument was wrong.

**Chapters.** The detailed plan is in [../volumes/A3.md](../volumes/A3.md). Part I Signals. 1 Inside the Box: what do all instruments have in common? Source, sample, selector, detector, and a number at the end. 2 Noise: why does the needle tremble? Shot noise, drift, and why 100 repeats give 10 times less noise. 3 The Smallest Amount: when is a bump a signal? Blanks, detection limits, and two ways to be wrong. Part II Light. 4 Build a Spectrometer: how does a film with fine lines sort colours? Gratings, slits, resolution and stray light. 5 Molecules that Absorb and Glow: why does tonic water glow blue, and why can glow be measured at far lower levels than colour? 6 Atoms in Flames and Plasmas: how do you find a few micrograms of iron in a litre of tap water? Atomic absorption, plasma emission and interference. 7 Infrared and Raman Instruments: why does an interferometer measure all colours at once? A section shows how a magnet listens to nuclei. Part III Apart and weighed. 8 Paper and Thin Layers: why does a brown food colour run into three? Retention, the liquid and the paper, on your own table. 9 Gas and Liquid Chromatography: what do a peak's place, width and area each tell? 10 Mass Spectrometers: how do you weigh a molecule that nobody can put on a balance? The quadrupole, the time of flight, and the link to a column. 11 Electrodes and Sensors: how does a glass bulb feel acid? Part IV The whole analysis. 12 Sample Preparation: where do most errors come from? Extraction, recovery and contamination. 13 Validation: how do you show that a method works before someone trusts it? 14 Choose Your Instrument: caffeine in tea, nickel in a coin, quinine in tonic water: which box do you open first, and which second? A section is about melting and heat.

**Figures.** (1) the inside of a real spectrophotometer beside the cardboard one, with matching colours for matching parts; (2) noise that shrinks as repeats add up, an interactive figure; (3) blank and sample distributions with the two kinds of error shaded; (4) three views of diffraction: colours on the wall, waves in step, the grating equation; (5) energy ladder of quinine in tonic water, with the energy that the molecule loses between absorption and glow; (6) three views of a paper chromatogram: the coloured bands, molecules that move and rest, the retardation factor; (7) an interferogram and its spectrum, linked so that a change in one moves the other; (8) flame, furnace and plasma drawn to one temperature scale; (9) cutaway of a gas chromatograph; (10) ion paths through a quadrupole, stable and unstable; (11) an ion that walks from a drop into a vacuum; (12) a decision map from question to instrument; (13) an error chain from field to report.

**Experiments.** At home, with paper, tap water, salt, sugar, food colours and coffee filters: the box spectrometer of P1 with a bought diffraction film, a phone and a room lamp with a white cover of its own or a white screen (never the sun, a laser or a reflection of them, and nobody opens or touches a lamp); what the number in a picture says about the light; twenty pictures and their noise; a blank repeated twenty times for your own smallest amount; food colours on paper with plain, salt and sugar water; a coloured cup that is rinsed once or three times. On paper: a line of glow that bends, two waves in one sum, coins that walk down the plates, an electrode set with two buffers, and three cases for fourteen instruments. The phone as a colorimeter is a lab of P2, and the plate with a solvent is a page of F2. In a supervised laboratory, as pages to read without instructions: sodium by flame emission, and caffeine in tea by liquid chromatography. Real data: the open file of a mercury lamp and of a chromatogram (both CC BY 4.0), one record of caffeine in MassBank with its own licence, an infrared spectrum of the Chemotion collection, Method 200.7 of the US EPA (public domain), and two open papers, on quinine in tonic water and on caffeine in tea.

**Simulations.** `grating`: predicts where each colour falls in the home spectrometer; check: in a box 300 mm long with 500 lines in a millimetre the mercury lines at 435.8 nm and 546.1 nm fall at 67.0 mm and 85.2 mm. `average`: adds noisy scans; check: noise falls as the square root of the number of scans. `ftir`: turns an interferogram into a spectrum; check: two lines 1 cm⁻¹ apart separate when the path difference reaches about 1 cm. `plates`: moves substances down a column by repeated partition; check: the peak becomes Gaussian and its relative width falls as one over the square root of the plate number. `quad`: follows ions in a quadrupole; check: the tip of the first stability region is at a = 0.237 and q = 0.706.

**Misconceptions.** "Not detected means zero": your own blank distribution shows what it means. "A more expensive instrument repairs a bad sample": the recovery test fails on both. "The colour that travels furthest is the lightest molecule": change the water and the order can change. "One peak is one substance": a second column splits it. "A glow and a colour are the same thing": tonic water is clear in a glass and glows blue in ultraviolet light.

**Sources.** Harvey, *Analytical Chemistry 2.1* (open text, CC BY-NC-SA, read in parts for the plan; nothing is copied); McGonigle and colleagues, "Smartphone Spectrometers", *Sensors* 18, 223 (2018, CC BY); Method 200.7 of the US EPA (public domain). For further reading, not used for the plan: Skoog, Holler and Crouch, *Principles of Instrumental Analysis* (7th edition, 2018); Harris and Lucy, *Quantitative Chemical Analysis* (10th edition, 2020).

**Lean.** Lean can check that the mean of n independent readings has a variance n times smaller, that repeated partition gives a binomial distribution over the plates, that the grating equation has finitely many orders, and that a cosine transform recovers a finite sum of lines. A working instrument has losses, drift and dirt, which are measured and not proved.

**Links.** Uses A1, A2 and physics3:E1 (circuits, fields). Opens every graduate volume of the shelf from A4 to A11, and also E12, F8 and F13. The Fourier transform has its home in math3:N8, gratings in physics3:E3.

## Graduate

### A4 Separation Science

```yaml
code: A4
title: Separation Science
slug: separation-science
shelf: A
level: graduate
prereqs: [A3, P3]
math3: [math3:N9]
phys3: []
cas: [64, 66, 80]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** Nature mixes and chemists unmix. In A3 you watched a food colour run into its parts on a coffee filter. Here you learn why the bands move, why they spread, and how to win the race between the two. With that you can design a separation on paper before you waste a day at the column, and you can say when a separation is impossible, not only difficult.

**Milestone.** You derive the plate height curve H = A + B/u + Cu from diffusion and slow exchange, fit it to published data for one column, and find the best velocity at the square root of B/C. For an open tube with no retention you obtain the exact minimum of 0.289 tube diameters from the Golay equation.

**Chapters.** Part I Why bands move and spread. 1 Moving and Resting: what does a molecule do in a column all day? Retention is a share of time, and the share is an equilibrium constant. 2 The Spreading Band: why can a sharp start not stay sharp? Random walks, plates and variance that adds. 3 The Speed Limit: why is there a best flow? The van Deemter and Golay equations from the advection-diffusion equation. 4 Resolution: which of three knobs do you turn: number of plates, retention or selectivity? 5 Too Many Peaks: how many substances hide under one peak? Peak capacity and the statistics of overlap. Part II The families. 6 Gas Chromatography: how do you separate things that boil within a degree of each other? 7 Liquid Chromatography: what pushes a molecule out of water into an oily layer? Reversed phase, gradients and the solvent strength model. 8 Ions, Sizes and Affinities: how do charge, bulk and a perfect fit each sort molecules? 9 Left from Right: how can a column tell mirror images apart when they boil and dissolve alike? 10 Separation by Voltage: why does electric flow give a flat front? Capillary electrophoresis and ion mobility. 11 Supercritical and Greener Solvents: can carbon dioxide replace acetonitrile? Part III Large and hard. 12 Two Dimensions: when is a second column worth it? 13 From Milligrams to Tonnes: how does the simulated moving bed purify a medicine? 14 The Column in the Computer: can a program predict the retention of a molecule that nobody has made?

**Figures.** (1) opening map of separations: size, charge, boiling point, polarity and shape as axes; (2) three views of retention: a chromatogram, molecules that switch between moving and resting, the retention equation; (3) the van Deemter curve pulled apart into its three terms, interactive; (4) parabolic and flat flow in a tube as coloured velocity fields; (5) resolution as a contour map of retention and selectivity; (6) a crowded chromatogram simulated twice, once with every hidden peak in colour; (7) 3D model of two mirror-image molecules in a chiral pocket; (8) a two-dimensional chromatogram as a map with peaks as hills; (9) a simulated moving bed as a carousel; (10) predicted against measured retention times with the outliers named.

**Experiments.** The landmark papers, with their numbers redrawn: van Deemter, Zuiderweg and Klinkenberg, "Longitudinal diffusion and resistance to mass transfer as causes of nonideality in chromatography" (*Chemical Engineering Science*, 1956); Davis and Giddings on the statistics of overlapping peaks (*Analytical Chemistry*, 1983). Data for the reader's own analysis: RepoRT, a repository of retention times on many columns (Kretschmer and colleagues, *Nature Methods*, 2024), and the METLIN small molecule retention data set (Domingo-Almenara and colleagues, *Nature Communications*, 2019), each used under the licence stated in its release.

**Simulations.** `walkers`: thousands of molecules that move and rest at random; check: the mean and variance of the arrival time agree with the exact two-state result. `golay`: plate height in an open tube; check: the minimum for an unretained substance is 0.289 tube diameters at a reduced velocity of 13.9. `overlap`: random peaks in a window; check: single peaks follow m exp(-2m/n), with a best yield of 18 percent of the peak capacity n. `gradient`: integrates the retention equation for a changing solvent; check: it agrees with the closed form for a linear gradient. `smb`: a four-zone moving bed; check: pure products only inside the triangle of the equilibrium theory for linear isotherms.

**Misconceptions.** "Slower is always better": the curve turns up at low flow. "Plates are real layers in the column": they are a measure of variance. "A longer column doubles the resolution when you double its length": it gains a factor of 1.41. "A symmetrical peak is a pure substance": the overlap simulation makes symmetrical peaks from two substances.

**Recent research.** Sholl and Lively, "Seven chemical separations to change the world" (*Nature*, 2016) made the energy cost of industrial separation a research goal. Ion mobility became long: serpentine paths in structures for lossless ion manipulations (Deng and colleagues, *Analytical Chemistry*, 2017) and a ring that ions can circle many times (Giles and colleagues, *Analytical Chemistry*, 2019) separate isomers that a mass spectrometer alone cannot tell apart. The AGREE metric (Pena-Pereira, Wojnowski and Tobiszewski, *Analytical Chemistry*, 2020) scores how green a method is, and its weights are a choice that users can dispute. RepoRT (2024) showed how large the obstacle for learned retention models is: each laboratory has its own column and gradient. Open problems: retention prediction that transfers between columns, columns with perfect order at a useful price, and separations of racemates chosen by calculation and not by trial.

**Sources.** Giddings, *Unified Separation Science* (1991); Snyder, Kirkland and Dolan, *Introduction to Modern Liquid Chromatography* (3rd edition, 2010); Poole, *The Essence of Chromatography* (2003); Miller, *Chromatography: Concepts and Contrasts* (2nd edition, 2005).

**Lean.** Lean can state and check that A + B/u + Cu with positive constants has one minimum at the square root of B/C, that variances of independent steps add, that a Gaussian solves the advection-diffusion equation, and that the overlap formula follows from a Poisson process. The constants of a real packed bed come from experiment. The convergence of the discrete column to the differential equation needs partial differential equation tools that Mathlib has only in part.

**Links.** Uses A3, P3 (equilibrium between phases) and math3:N9 (diffusion with flow). Opens A10 and A12. T2 does distillation at the scale of a plant, O9 needs the chiral columns, X5 asks why mirror images exist in unequal amounts at all.

### A5 Mass Spectrometry

```yaml
code: A5
title: Mass Spectrometry
slug: mass-spectrometry
shelf: A
level: graduate
prereqs: [A3]
math3: []
phys3: []
cas: [9, 73, 80]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** How do you weigh something that no balance can feel? You make it fly. Since J. J. Thomson found two kinds of neon with a photographic plate, chemists have learned to fly atoms, medicines, proteins and whole viruses. You learn here how each analyser turns a flight into a mass, how an ion breaks, with a fair idea of when the reading is a guess.

**Milestone.** From an accurate mass and an isotope pattern alone you reduce an unknown to a short list of formulas, as for protonated caffeine at m/z 195.0877, and you read a peptide sequence from its fragments. You explain each analyser by one equation of motion: 1 metre of flight at 20 kV takes 16.1 microseconds at m/z 1000.

**Chapters.** Part I Make it fly. 1 Two Kinds of Neon: how did a spot on a glass plate show that atoms of one element differ? 2 Electrons that Break: why does electron ionisation give the same pattern in every laboratory? 3 Elephants with Wings: how does a protein get from water into a vacuum without damage? Electrospray, MALDI and the 2002 Nobel Prize. 4 Ions from the Open Air: can you take a mass spectrum of an apple skin? Desorption electrospray, paper spray and the surgeon's pen. Part II Weigh it. 5 The Race: time of flight, and why a mirror for ions makes it sharper. 6 The Cage: the quadrupole and the ion trap as a stability problem. 7 The Orbit: why does an Orbitrap or a magnet measure mass as a frequency? 8 From Peak to Formula: how many formulas fit 5 parts per million, and which rules remove the impossible ones? Part III Break it. 9 Energy and Entropy of Falling Apart: which bond goes first? Unimolecular rates and proton mobility. 10 Tandem Experiments: precursor, product and the logic of a scan. 11 Reading a Peptide: how do b and y ions spell a sequence? 12 Shape and Size: what does a drift through gas add to a mass? Part IV How sure? 13 Counting with Ions: why can the same amount give two signals? Matrix effects and labelled standards. 14 Libraries and Machines: is the best hit right? Scores, decoys, false annotations and learned spectra.

**Figures.** (1) opening photograph of Thomson's parabolas redrawn next to a modern neon spectrum; (2) three views of electrospray: the cone at the needle, the drop that splits, the charge states as a formula; (3) four analysers drawn as four races on one sheet; (4) stability diagram of the quadrupole with a slider that moves an ion in and out; (5) image current of an Orbitrap turning into peaks as time goes on; (6) isotope envelope of insulin at four resolving powers; (7) energy profile with two ways to break, one fast and one easy; (8) peptide ladder with each step labelled; (9) curved-arrow mechanism of a McLafferty rearrangement; (10) mirror plot of a measured and a library spectrum with a false match that looks good.

**Experiments.** Landmarks: Thomson's neon (1912 to 1913), Aston's mass spectrograph, Paul's trap, and the ambient method of Takáts and colleagues (*Science*, 2004). Open data that the reader analyses: MassBank releases, with the licence read for each record because part of them forbids commercial use; the GNPS libraries of directly given spectra (CC0 by default); MassSpecGym, a benchmark of 231,104 tandem spectra (Bushuiev and colleagues, NeurIPS 2024, MIT licence); one public proteomics file from PRIDE. The reader blinds a set of library spectra, identifies them, and measures their own error rate.

**Simulations.** `tof`: flights with a spread of start energies; check: 16.1 microseconds for 1 metre at m/z 1000 and 20 kV, and a reflectron that focuses first-order energy spread. `icr`: cyclotron motion in a magnet; check: 107.5 kHz for m/z 1000 at 7 T. `mathieu`: ion paths in a radiofrequency field; check: the stability border by Floquet theory. `envelope`: isotope envelopes by convolution; check: the mean equals the average molar mass from the IUPAC abundances. `rrk`: breaking of a set of oscillators; check: the rate goes to the exact RRK limit for many quanta.

**Misconceptions.** "A mass spectrometer measures mass": it measures mass over charge, and the myoglobin envelope shows why that matters. "Accurate mass proves a formula": the formula counter shows how many fit at m/z 600. "The peak height is the amount": two substances at equal amounts can give peaks of different height. "A high library score is an identification": the mirror plot of figure 10 has a high score and a wrong name.

**Recent research.** Resolution met speed: Guzman and colleagues (*Nature Biotechnology*, 2024) report about 10,000 human proteins in half an hour with narrow-window acquisition, and Serrano and colleagues (*Molecular and Cellular Proteomics*, 2024) described a one hour human proteome. Single ions are now weighed with their charge: Kafader and colleagues and Wörner and colleagues (both *Nature Methods*, 2020), and nanomechanical devices weighed virus capsids above 100 MDa with no charge at all (Dominguez-Medina and colleagues, *Science*, 2018). DreaMS learned from tens of millions of unlabelled spectra (Bushuiev and colleagues, *Nature Biotechnology*, online 2025). MassSpecGym gives the sober side: none of its first baselines produced an exact structure from a spectrum alone. Giera and colleagues (*Nature Metabolism*, 2024) argued that fragments made in the source explain many unknown peaks in metabolomics, and El Abiead and colleagues (*Nature Metabolism*, 2025) disagreed about how many. Open problems: a prediction of fragment spectra from first principles, absolute response without a standard, and an honest probability for each name.

**Sources.** Gross, *Mass Spectrometry: A Textbook* (3rd edition, 2017); de Hoffmann and Stroobant, *Mass Spectrometry: Principles and Applications* (3rd edition, 2007); McLafferty and Tureček, *Interpretation of Mass Spectra* (4th edition, 1993); Steen and Mann, "The abc's (and xyz's) of peptide sequencing", *Nature Reviews Molecular Cell Biology* (2004).

**Lean.** Lean can check the flight time and cyclotron equations from Newton's law, the trace condition for stable motion in a periodic field, the product form of the generating function of an isotope envelope, and a bound on the number of formulas in a mass window. Rates of fragmentation rest on potential energy surfaces, which Lean cannot supply.

**Links.** Uses A3. Opens A10, A12 and A16. P14 has the rate theory, B9 the peptides, F9 the structure search. Physics 3.0: physics3:E1 for motion in fields.

### A6 X-ray Crystallography and Diffraction

```yaml
code: A6
title: X-ray Crystallography and Diffraction
slug: x-ray-crystallography-and-diffraction
shelf: A
level: graduate
prereqs: [A3, F7]
math3: [math3:N8]
phys3: [physics3:E3]
cas: [75]
pages: 480
status: planned
state: 2026-12
```

**Why read it.** The pictures of molecules in every chemistry book come from spots on a film. No lens makes them: the detector loses half of the information, and people learned to win it back with mathematics and nerve. You learn to go from spots to atoms yourself, to read a published structure with a critical eye, and to see why a structure is a model with an error, not a photograph.

**Milestone.** You take the open intensities of a small-molecule crystal, find the space group, solve the phases with charge flipping, refine the model, and defend each hydrogen atom and each disorder. On the way, the powder lines of table salt give you its cell edge, 5.640 Å, from Bragg's law.

**Chapters.** Part I Order. 1 The Shape of Salt: why do crystals have flat faces? Lattices, cells and Lonsdale's flat ring. 2 Symmetry in Space: why exactly 230 space groups, and how do you read one symbol? 3 Waves Meet Atoms: why do spots appear? Bragg's law, the reciprocal lattice and Ewald's sphere. 4 The Structure Factor: how does each spot know about every atom? Fourier series and missing reflections. Part II From crystal to data. 5 Growing and Choosing a Crystal: why is patience a method? 6 The Experiment: sources, detectors, absorption and radiation damage. 7 The Lost Phases: why does half of the information vanish, and how did Patterson, Hauptman, Karle and Hodgkin bring it back? Part III From data to a structure. 8 Direct Methods and Charge Flipping: how can positive density alone fix the phases? 9 Refinement: what do R, residual density and thermal ellipsoids tell you? 10 Hydrogen, Disorder and Handedness: how sure are you of the lightest atom and of left and right? 11 Wrong Structures: how do you spot a swapped atom, a missed symmetry or a fraud? Part IV Beyond one crystal. 12 Powders: how do you solve a structure when the spots fall onto lines? Rietveld refinement, phase fractions and their abuse. 13 Large Molecules: how do proteins differ, and what does 2 Å let you claim? 14 Little Order: neutrons, electrons, pair distribution functions and guests in a crystalline sponge.

**Figures.** (1) opening: a salt grain, its spots and its map, side by side; (2) three views of Bragg's law: a peak, planes and waves, the equation; (3) Ewald's sphere that the reader turns in 3D; (4) a wallpaper pattern that builds up from one motif under each operation; (5) the famous swap: the amplitudes of one picture with the phases of another; (6) density of one molecule at 0.8, 1.5, 2.5 and 4 Å; (7) charge flipping as a film of frames; (8) ellipsoids of one molecule at two temperatures; (9) a powder pattern with calculated, observed and difference curves; (10) benzene ring residual density with the bonding electrons visible; (11) flow chart from crystal to deposited file; (12) time line from von Laue to cryo-cooled detectors with the people named; (13) a good and a doubtful structure with the alerts explained.

**Experiments.** At the table: a laser pointer of class 2 or lower through a fine cloth or two crossed gratings shows a reciprocal lattice on a wall. Landmarks: the Braggs' salts (1913), Bijvoet's absolute configuration of tartrate (1951), Hodgkin's penicillin and vitamin B₁₂, and Franklin's fibre pattern. Data that the reader analyses: the Crystallography Open Database, 535,110 entries in December 2026 under CC0, with structure factors for a part of them; the Protein Data Bank, CC0. Two case files on trust: the faked entries that *Acta Crystallographica Section E* retracted from 2010 on, and the dispute on powder evidence in an autonomous laboratory (Szymanski and colleagues, *Nature*, 2023, with a later correction; Leeman and colleagues, *PRX Energy*, 2024).

**Simulations.** `bragg`: powder lines from a cell and atoms; check: with 1.5406 Å radiation the salt lines (111) and (200) lie at 27.4 and 31.7 degrees. `phases`: swaps amplitudes and phases of two pictures; check: the result correlates more with the source of the phases. `flip`: charge flipping on calculated data; check: the known structure returns up to origin and inversion. `rietveld`: whole pattern fit; check: phase fractions of a simulated mixture return within the stated error. `extinct`: finds systematic absences; check: agreement with the tables for all 14 lattices.

**Misconceptions.** "A crystal structure is a photograph of atoms": the phases are a model. "A low R factor proves the structure": chapter 11 has wrong structures with good R factors. "X-rays see nuclei": they see electrons, and the bond to hydrogen looks short. "Ellipsoids are the size of atoms": they show movement and disorder, and they shrink on cooling. "The structure in the crystal is the structure in solution": polymorphs of one molecule differ from each other.

**Recent research.** Quantum crystallography put hydrogen in its place: Woińska and colleagues (*Science Advances*, 2016) and the open program NoSpherA2 (Kleemiss and colleagues, *Chemical Science*, 2021). The crystalline sponge (Inokuma and colleagues, *Nature*, 2013, with an erratum) solves structures of guests that do not crystallise, and its critics ask for care with weak occupancy. Learned models attacked the phase problem: PhAI for small centrosymmetric cells (Larsen, Rekis and Madsen, *Science*, 2024), and generative models for powders (Riesel and colleagues, *Journal of the American Chemical Society*, 2024; Guo and colleagues, *Nature Materials*, 2025, with a correction). Klar and colleagues (*Nature Chemistry*, 2023) gave accurate structures and absolute configuration from electron diffraction (continued in A14). Open problems: learned phasing for large cells and all space groups, trustworthy phase identification in automated laboratories, and charge densities of flawed crystals.

**Sources.** Giacovazzo and colleagues, *Fundamentals of Crystallography* (3rd edition, 2011); Massa, *Crystal Structure Determination* (2nd edition, 2004); Clegg and colleagues, *Crystal Structure Analysis: Principles and Practice* (2nd edition, 2009); Rupp, *Biomolecular Crystallography* (2009); Glazer and Burns, *Space Groups for Solid State Scientists* (3rd edition, 2013).

**Lean.** Good support: the crystallographic restriction (only rotations of order 1, 2, 3, 4 and 6 fit a lattice), the reciprocal lattice as a dual lattice, the equality of the Bragg and Laue conditions, Parseval's identity for a finite Fourier series and Friedel's law are all in reach of Mathlib. The full list of 230 groups is a large computation that needs a certificate. That charge flipping converges is not a theorem at all, only an experience.

**Links.** Uses F7, math3:N8 and physics3:E3. Opens A14, A18 and M15. M2 has the crystal types, B7 the protein folds, I15 the crystals under pressure.

### A7 Electroanalysis and Chemical Sensors

```yaml
code: A7
title: Electroanalysis and Chemical Sensors
slug: electroanalysis-and-chemical-sensors
shelf: A
level: graduate
prereqs: [A3, P7]
math3: []
phys3: []
cas: [72, 79, 80]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** Millions of people read their blood sugar from a patch on the arm. Inside the patch an enzyme passes electrons to a wire, and a current of some nanoamperes becomes a number on a phone. You learn how to turn chemistry into volts and amperes, why sensors drift and lie, and what it takes to make one that somebody can stake their life on.

**Milestone.** You derive the 59.2 mV per pH unit of the glass electrode at 25 °C and the current of a glucose sensor from the enzyme rate and diffusion, show when the current follows glucose and when it follows oxygen, and calibrate a set of public sensor traces with an error grid.

**Chapters.** Part I Voltage without current. 1 The Glass that Feels Acid: how can a glass wall report pH, and what did Cremer, Haber and Klemensiewicz see? 2 Membranes that Choose: how does a plastic film with a ring molecule pick potassium out of blood? Ionophores and selectivity. 3 The Other Electrode: why does a bad reference spoil a good sensor? Part II Current as a count. 4 Diffusion Decides: why does a current fall with time? The Cottrell equation in a picture. 5 Pulses and Stripping: how do you measure lead at a part in a billion with a small drop of water? 6 Tiny Electrodes: why does a small disc give a steady current? 7 One at a Time: what does a single nanoparticle or bubble say when it hits an electrode? Part III Recognition. 8 The Glucose Story: from Clark's enzyme electrode to a patch on the arm, in three generations. 9 Antibodies, Aptamers and DNA: how does a binding event move an electron? 10 Transistors and Impedance: can you read a charge with no redox label? 11 Gases and Smells: how does a warm oxide grain detect carbon monoxide, and can an array learn a smell? Part IV Out of the laboratory. 12 Drift, Fouling and Blood: why do sensors that shine in buffer fail in the body? 13 Build Your Own Potentiostat: what is inside, for the price of a book? 14 Can You Trust It? Calibration in use, error grids and the ethics of a number that never sleeps.

**Figures.** (1) opening cutaway of a glucose patch from skin to phone; (2) three views of the glass electrode: a meter reading, ions that exchange at the glass, the Nernst equation; (3) valinomycin round K⁺ in 3D, with Na⁺ too small for a good fit; (4) concentration profiles that grow out from an electrode, as an animation; (5) linear and hemispherical diffusion side by side; (6) stripping: slow collection, fast release; (7) Clarke style error grid with real points; (8) three generations of the enzyme electrode as three relay races of electrons; (9) circuit of an open potentiostat with the job of each amplifier; (10) an aptamer that folds and brings its label close to the metal; (11) trace of a sensor in buffer, serum and body; (12) a radar chart of an electronic nose for coffee, tea and vinegar.

**Experiments.** Landmarks: Cremer (1906), Haber and Klemensiewicz (1909), Clark and Lyons (1962), and real-time drug levels in moving animals (Arroyo-Currás and colleagues, *Proceedings of the National Academy of Sciences*, 2017). On the bench of a school or university: an open potentiostat, CheapStat (Rowe and colleagues, *PLoS ONE*, 2011) or DStat (Dryden and Wheeler, *PLOS ONE*, 2015), with pencil graphite electrodes and vitamin C in a salt-free buffer. At home: a cheap pH meter checked against buffers, its slope and its drift over a week. Data: the continuous glucose traces of Hall and colleagues, "Glucotypes reveal new patterns of glucose dysregulation" (*PLOS Biology*, 2018), an open access paper with its data.

**Simulations.** `cottrell`: diffusion to a flat electrode by finite differences; check: current times the square root of time is constant within 0.1 percent of the exact value. `disc`: current at a disc microelectrode; check: steady state 4nFDcr. `glucose`: enzyme layer with diffusion of glucose and oxygen; check: linear response in the limit of diffusion control and saturation in the enzyme limit. `nikolsky`: selectivity in mixtures; check: the Nernst slope with no interfering ion. `clamp`: noise and bandwidth of a potentiostat; check: thermal noise of a resistor, 4kTR per hertz.

**Misconceptions.** "Current means that everything in the solution reacts": only a thin layer does, and the profile figure shows it. "The glass lets H⁺ through": tracer work shows that the ions of the glass carry the charge inside it. "A lower detection limit makes a better sensor": blood glucose needs accuracy at millimolar levels, not femtomolar ones. "A sensor calibrated once is calibrated": the week of pH readings drifts. "Selective means blind to everything else": the Nikolsky equation puts a number on it.

**Recent research.** Continuous sensing left the glucose niche: Das and colleagues read proteins with a molecular pendulum without added reagents (*Nature Chemistry*, 2021), and Zargartalebi and colleagues reset a protein sensor in the body to follow inflammation in animals (*Science*, 2024). In March 2024 the United States regulator cleared the first glucose patch for sale without a prescription, for adults who do not use insulin. The benefit of such patches for healthy people is not settled. Open problems: stable references without a liquid, sensors for proteins that last for weeks in the body, standard tests that let two papers be compared, and electronic noses that work the day after they were trained.

**Sources.** Bard, Faulkner and White, *Electrochemical Methods: Fundamentals and Applications* (3rd edition, 2022); Wang, *Analytical Electrochemistry* (3rd edition, 2006); Bakker, *Fundamentals of Electroanalysis* (2014); Janata, *Principles of Chemical Sensors* (2nd edition, 2009).

**Lean.** Lean can check the Nernst slope as an identity from equal electrochemical potentials, the Cottrell current from the solution of the diffusion equation on a half line, and the monotone response of a Langmuir or Michaelis-Menten layer. Uniqueness for the diffusion problem has only part of its tools in Mathlib. Drift and fouling are facts of the world with no theorem.

**Links.** Uses A3 and P7. Opens A15. P7 is the home of the rate at an electrode, P12 of its full theory, B6 of the enzyme rates, B13 of antibodies. Physics 3.0: physics3:E2 for amplifiers, physics3:C5 for transistors.

### A8 Electron Microscopy and Surface Analysis

```yaml
code: A8
title: Electron Microscopy and Surface Analysis
slug: electron-microscopy-and-surface-analysis
shelf: A
level: graduate
prereqs: [A3]
math3: []
phys3: [physics3:C1]
cas: [66, 73]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** Rust, catalysis, glue and chips all happen in the outer few atomic layers. Ordinary analysis averages them away. This volume gives you eyes for surfaces and for single atoms: beams of electrons, X-rays and ions, and a sharp tip that feels its way. It also gives you doubt, because surface analysis has a known problem with wrong peak fits, and you learn to catch them.

**Milestone.** From an open photoelectron spectrum you determine the composition of a surface and the thickness of its oxide layer from the attenuation of the metal signal, with an error, and you find the fault in a published fit. You explain a sub-angstrom image with the 1.97 pm wavelength of a 300 kV electron and the lens errors that spoil it.

**Chapters.** Part I Beams and matter. 1 Why Electrons? What can a wave of 1.97 pm see, and why is the picture 25 times worse than the wavelength? 2 What the Beam Knocks Out: which signals leave a sample, and from how deep? Part II Images. 3 The Scanning Microscope: why do insects look so three-dimensional? Secondary electrons, tilt and charging. 4 Which Element Is Here? X-rays from a spot, and why the spot is larger than the beam. 5 Through Thin Things: how does phase become contrast in a transmission microscope? 6 Correcting the Lens: why did round lenses hold microscopy back for 60 years? 7 Atoms by Weight: how does a ring detector sort light atoms from heavy ones? 8 Energy Lost: what does an electron tell about bonding when it leaves with less energy? 9 Pictures without a Lens: how does ptychography beat the lens? Part III Surfaces. 10 Photoelectrons: how does light from one X-ray line show the oxidation state of a surface? 11 The Peak Fit Trial: when is a fitted line shape evidence? 12 Ions and Tips: SIMS depth profiles, atom probe and force microscopy. Part IV Life of a sample. 13 The Beam Does Damage: how do you know that you did not make what you see? 14 Which Method, for Which Question? One corroded coin, studied in six ways.

**Figures.** (1) opening zoom from a coin to a single atom in eight frames; (2) the teardrop of beam and matter with the depth of each signal; (3) three views of photoemission: the peak, an electron that leaves the atom, the energy balance; (4) lens errors shown on the picture of a small star; (5) phase contrast of one lattice as defocus changes, interactive; (6) the same area in light, electrons, X-rays and force; (7) map of an oxide by energy loss; (8) one spectrum with three different fits, all with good residuals; (9) overlapping diffraction discs of a ptychography data set; (10) attenuation of a metal signal by its oxide, layer by layer; (11) atom probe point cloud in 3D; (12) dose scale from a chest X-ray to a high resolution image; (13) table of methods as a map of depth against sideways resolution.

**Experiments.** Landmarks: Ruska's first images, Siegbahn's photoelectron lines of oxidised and reduced sulfur, Binnig, Quate and Gerber's force microscope (1986), and the aberration correctors of the 1990s. Open data: raw images from EMPIAR (CC0) for the study of dose and drift; example data sets of the open programs HyperSpy and py4DSTEM, each with its licence noted; published photoelectron spectra whose authors gave the raw file. The reader refits a spectrum from a published paper, with physical limits on widths, splittings and areas, and writes a short referee report.

**Simulations.** `scatter`: Monte Carlo of electrons in a solid; check: the backscattered part rises with atomic number and agrees with published yields for carbon and gold within 10 percent. `overlayer`: photoelectron signal of a film; check: the thickness formula returns the input, and 95 percent of the signal comes from three attenuation lengths. `ctf`: contrast transfer with defocus; check: the first zero at the calculated spatial frequency. `ptycho`: phase retrieval from overlapping patterns; check: a known object returns up to a global phase. `fitjury`: fits noisy doublets with free and with bound parameters; check: bound fits recover the true ratio of 2 to 1 for a p level.

**Misconceptions.** "A microscope shows what is there": figure 5 turns bright atoms dark with one knob. "The resolution is the wavelength": lens errors and dose decide. "Photoelectron spectroscopy analyses the sample": it analyses the top few nanometres and the dirt on them. "The carbon line at 284.8 eV is a safe ruler": chapter 11 shows that it moves with the work function. "A better fit has more peaks": it has more freedom.

**Recent research.** Multislice ptychography reached the limit that the thermal movement of atoms sets (Chen and colleagues, *Science*, 2021), and Nguyen and colleagues (*Science*, 2024) went below 0.5 Å in a microscope without a corrector. Clark and colleagues (*Nature*, 2022) followed single metal atoms in a liquid between graphene sheets. Chen and colleagues (*Science*, 2020) saw hydrogen, as deuterium, trapped in steel by atom probe. The self-criticism of the field is as important: Major and colleagues (*Journal of Vacuum Science and Technology A*, 2020) measured how often published photoelectron analysis is wrong, and Greczynski and Hultman (*ChemPhysChem*, 2017) attacked the common carbon reference. Open problems: a reference for binding energy that all accept, three-dimensional positions of all atoms in a real glass or catalyst, and images of soft matter at a dose that it survives.

**Sources.** Williams and Carter, *Transmission Electron Microscopy* (2nd edition, 2009); Goldstein and colleagues, *Scanning Electron Microscopy and X-Ray Microanalysis* (4th edition, 2018); Briggs and Grant (editors), *Surface Analysis by Auger and X-Ray Photoelectron Spectroscopy* (2003); Vickerman and Gilmore (editors), *Surface Analysis: The Principal Techniques* (2nd edition, 2009).

**Lean.** Lean can check the exponential depth law and its 95 percent rule, the relativistic wavelength formula within interval bounds, the thickness formula as an inverse function, and the convolution theorem on a finite grid. Uniqueness of phase retrieval holds only up to known ambiguities, and proofs for real data do not exist. Scattering cross sections are inputs.

**Links.** Uses A3 and physics3:C1. Opens A14 and A18. P13 is the home of clean surfaces and chemisorption, T7 uses the images on catalysts, M5 on nanoparticles. The Fourier tools are in math3:N8.

### A9 Vibrational and Optical Spectroscopy

```yaml
code: A9
title: Vibrational and Optical Spectroscopy
slug: vibrational-and-optical-spectroscopy
shelf: A
level: graduate
prereqs: [A3, P5]
math3: []
phys3: [physics3:E6]
cas: [73, 79]
pages: 440
status: planned
state: 2026-12
```

**Why read it.** Point a beam of invisible light at a room and it tells you who has been breathing there. Molecules hum at fixed pitches, and each pitch is a name. Here you learn to read the names, and you learn why the prettiest spectrum is the one that people trust too soon.

**Milestone.** You take a measured infrared spectrum of air, choose the lines of water, carbon dioxide and carbon monoxide from a line list, fit their Voigt shapes, and report the amount of each gas with an uncertainty. From the spacing of the carbon monoxide lines, about 3.8 cm⁻¹, you also get the bond length of 1.13 Å.

**Chapters.** Part I The hum. 1 Herschel's Warm Shadow: how did a thermometer find light that no eye sees? 2 Balls and Springs, Counted Properly: how many ways can a molecule vibrate, and which atoms move in each? 3 All Colours at Once: how does a moving mirror record a whole spectrum? The interferometer and the Fourier transform. 4 Touching Is Enough: how can you measure a wet leaf or a black tyre? Part II Gases. 5 The Barcode of Air: why is a gas spectrum a comb of thin lines, and what makes each line wide? 6 Fitting a Real Spectrum: how do you get four gases out of one crowded window? 7 Mirrors, Kilometres and Combs: how do you make light pass a small sample ten thousand times? Part III Scattered light. 8 Raman's Blue Flask: why does one photon in many millions come back with a changed colour? 9 Fighting the Glow: how do you save a Raman spectrum that fluorescence has drowned? 10 Silver Whispers: how can a rough metal make a signal millions of times stronger, and why do two laboratories disagree on how many? 11 Pigments, Pills and Plastics: how do you use a library without fooling yourself? Part IV Finer questions. 12 Left Light and Right Light: how does circular dichroism show the fold of a protein or the hand of a drug? 13 Thinner than a Wave: how does ellipsometry weigh a film of 2 nm? 14 The Spectrometer in the Field: how do you spot a sick instrument that still prints numbers?

**Figures.** (1) opening picture of a kitchen seen in ordinary light and again at the wavelength of a carbon dioxide band; (2) three views of a normal mode: the band, the arrows on the atoms, the matrix whose eigenvalue it is; (3) an interferogram that turns into a spectrum as the mirror travels, interactive; (4) the evanescent wave in a diamond with its depth marked; (5) a crowded window of air pulled apart into one coloured layer for each gas, with the residual below; (6) energy ladder for infrared absorption, Raman scattering and fluorescence; (7) field between two silver spheres as the gap closes; (8) mirror-image molecules with mirror-image vibrational circular dichroism; (9) a library search that puts a wrong polymer first because of a dirty surface.

**Experiments.** Landmarks: William Herschel's infrared (1800); Coblentz's atlas of 1905; Raman and Krishnan, "A New Type of Secondary Radiation" (*Nature*, 1928), done with sunlight and coloured filters; Jeanmaire and Van Duyne's silver electrodes (1977). Data for the reader: HITRAN line lists after a free registration, with its terms read first; infrared files of the Chemotion repository (CC BY-SA 4.0); the reference spectra of Open Specy for plastics, whose default licence forbids commercial use, so the handbook links to them. The reader measures nothing dangerous: at the desk they take one fringe pattern from a transparent film with the phone spectrometer of A3 and get its thickness.

**Simulations.** `voigt`: line shapes from temperature and pressure; check: the area stays fixed while the width goes from the Doppler limit to the pressure limit. `barcode`: rotation-vibration band of carbon monoxide; check: at 296 K the most populated level is J = 7. `modes`: normal modes from masses and springs; check: a linear carbon dioxide with only bond springs gives a frequency ratio of the square root of 1 + 2m(O)/m(C), which is 1.91, while experiment gives about 1.7, and the reader finds what the model leaves out. `stokes`: Raman bands on both sides of the laser; check: their ratio returns the temperature that was put in.

**Misconceptions.** "Raman is infrared by another road": for a molecule with a centre of symmetry the two see different modes, and carbon dioxide in chapter 8 shows it. "Each bond has its own band": normal modes move many atoms at once. "A match of 95 percent means 95 percent sure": figure 9 has a high score and the wrong polymer.

**Recent research.** Frequency combs came to breath: Liang and colleagues, "Modulated ringdown comb interferometry for sensing of highly complex gases" (*Nature*, 2025). Pupeza and colleagues (*Nature*, 2020) recorded the infrared field of a wave after a short pulse had passed through blood serum, which removes the bright background; the use for diagnosis still needs large independent trials. The line list itself is research: 88 authors wrote the HITRAN2020 paper (Gordon and colleagues, *Journal of Quantitative Spectroscopy and Radiative Transfer*, 2022). At the other end of the scale a tip mapped the inside of one molecule (Zhang and colleagues, *Nature*, 2013) and then its single modes (Lee and colleagues, *Nature*, 2019). Alberts, Laino and Vaucher (*Communications Chemistry*, 2024) trained a transformer to propose structures from an infrared spectrum and a formula. Open problems: enhancement factors that agree between laboratories, and surface-enhanced signals with honest calibration in blood or food.

**Sources.** Griffiths and de Haseth, *Fourier Transform Infrared Spectrometry* (2nd edition, 2007); Wilson, Decius and Cross, *Molecular Vibrations* (1955); Bernath, *Spectra of Atoms and Molecules* (4th edition, 2020); Smith and Dent, *Modern Raman Spectroscopy* (2nd edition, 2019); McGonigle and colleagues, "Smartphone Spectrometers", *Sensors* (2018).

**Lean.** Lean can check that two quadratic forms, one of them positive definite, have common normal coordinates; that a molecule of N atoms has 3N - 6 vibrations if it is not linear; that the Voigt profile, as a convolution of two probability densities, has area one; and the rule of mutual exclusion from the parity of functions.

**Links.** Uses A3, P5 for selection rules and physics3:E6 for lasers; F7 supplies the symmetry labels and F8 the many-variable calibration. Opens A13 and A16. P16 follows vibrations in time, E5 watches the air with them, and E12 takes the Raman microscope to paintings.

### A10 Forensic and Trace Analysis

```yaml
code: A10
title: Forensic and Trace Analysis
slug: forensic-and-trace-analysis
shelf: A
level: graduate
prereqs: [A4, A5]
math3: []
phys3: []
cas: [4, 80]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** A person may go to prison because of your peak. A baby may drink the milk that you passed. In this volume a number has consequences, so you learn the chemistry of tiny amounts together with the discipline that keeps it honest: blanks, custody, blind tests, and the words that you may and may not say to a court.

**Milestone.** From an open table of glass fragments you compute how much better the evidence fits "same window" than "some other window", state the likelihood ratio in one plain sentence, and explain why it is not the chance of guilt. A match with odds of 1 in 10,000 in a city of one million still leaves about 100 people.

**Chapters.** Part I From the scene to the number. 1 The Poisoned Cocoa: how did a black mirror on a dish end the age of easy arsenic? The Marsh test and its first trials. 2 One Drop in Twenty Swimming Pools: what does one part in a trillion mean, and how do you not add it yourself? 3 Is Anything There? Detection limits, false alarms and the difference between "none" and "none found". 4 Getting It Out: how do you take nanograms out of blood, soil or fish? 5 Two Locks on the Door: why do courts want two independent methods? Part II Cases. 6 What Did the Body Do with It? Metabolites, time windows and hair as a tape recorder with faults. 7 The Athlete's Isotopes: how can carbon atoms tell the hormone of the body from the hormone of a bottle? 8 Milk, Honey and Olive Oil: how do people cheat food tests, and how do tests cheat back? The melamine scandal of 2008. 9 Glass, Paint, Ink and Soil: what does "matches" mean for things made by the tonne? 10 Fire Scenes: what did wrong ideas about burn marks do to innocent people? 11 Forever Chemicals: how does a laboratory measure 40 fluorinated compounds when its own tubing contains some? Part III In court. 12 The Weight of Evidence: likelihood ratios, and the two famous fallacies. 13 The Chemist Who Did Not Test: how can one dishonest analyst spoil tens of thousands of cases? 14 Blind the Expert: how do you keep the police report out of your integration?

**Figures.** (1) opening photograph-like scene with every trace marked, and the reader chooses what to sample; (2) sample to number as a relay race, with the loss at each hand-over; (3) three views of a detection limit: two overlapping hills, wrong alarms in a crowd, the formula with 3.29 standard deviations; (4) one drug in blood, urine and hair against time; (5) carbon isotope ratios of a hormone and its reference steroid; (6) scatter map of glass composition with two fragments on it; (7) a city of one million dots with the 100 matching ones lit; (8) the chain of custody of one bag, with a break to be found; (9) the same chromatogram integrated by an analyst who knows the story and by one who does not.

**Experiments.** At home: rinse a cup that held food colour ten times and photograph each rinse water, so that carry-over becomes a straight line on a log scale. Landmark cases: Marsh (1836) and the trial of Marie Lafarge (1840). Open data: the glass table of Evett and Spiehler, 214 fragments, in the UCI Machine Learning Repository (CC BY 4.0); public documents such as EPA Method 1633A (December 2024), which fixes the steps for 40 PFAS in water, soil and fish tissue; the SWGDRUG recommendations (version 8.3, September 2026).

**Simulations.** `city`: a population with a rare trait and one culprit; check: at 1 in 10,000 among one million people about 100 innocent people match. `glass`: likelihood ratios from the density of composition; check: over fragments from other windows the mean ratio is one, an exact property. `currie`: signals near the blank; check: a decision line at 1.645 standard deviations and an amount at 3.29 give 5 percent of false alarms and 5 percent of misses. `kjeldahl`: protein from nitrogen with the usual factor of 6.25; check: 1 g of melamine counts as 4.2 g of protein that is not there.

**Misconceptions.** "Not detected means absent": it means below the limit of this method on this day. "A trace on your hands means that you handled it": many banknotes carry traces of drugs. "One in 10,000 means a 99.99 percent chance of guilt": the city simulation has about 100 people who match. "A colour test identifies a substance": harmless goods give the same colour.

**Recent research.** Trust is the main subject. In April 2017 a court in Massachusetts dismissed more than 21,000 drug cases because one chemist had faked results. Ulery and colleagues (*Proceedings of the National Academy of Sciences*, 2011) measured the errors of fingerprint experts. Dror, Charlton and Péron (*Forensic Science International*, 2006) showed that context can change an expert's verdict. Skinnider and colleagues (*Nature Machine Intelligence*, 2021) used a generative model to help laboratories recognise new drugs from their mass spectra before a standard exists. The first method of the United States for PFAS in many kinds of sample came only in 2024. Open problems: error rates for methods of comparison, population data for glass, paint and soil, how a jury understands a likelihood ratio, and total fluorine that known compounds do not explain.

**Sources.** Aitken, Taroni and Bozza, *Statistics and the Evaluation of Evidence for Forensic Scientists* (3rd edition, 2021); Houck and Siegel, *Fundamentals of Forensic Science* (3rd edition, 2015); National Research Council, *Strengthening Forensic Science in the United States: A Path Forward* (2009); Currie, "Limits for qualitative detection and quantitative determination", *Analytical Chemistry* (1968).

**Lean.** The logic of evidence is mathematics, so much of it fits: Bayes' rule in the form of odds, the theorem that the expected likelihood ratio is one when the evidence comes from elsewhere, the product rule with its condition of independence, and the detection limit for normal errors. Independence of two real traces is an assumption about the world.

**Links.** Uses A4, A5 and F3. Opens A17. F15 treats rules, treaties and security, and this volume gives no advice on making anything. B11 is the home of dose and poison, E14 of PFAS, E3 of food, E10 of the isotope theory in chapter 7.

### A11 Elemental Analysis and Chemical Metrology

```yaml
code: A11
title: Elemental Analysis and Chemical Metrology
slug: elemental-analysis-and-chemical-metrology
shelf: A
level: graduate
prereqs: [A3]
math3: [math3:P2]
phys3: [physics3:Q4]
cas: [79]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** A blood test in Lagos and one in Lima must mean the same thing. Who makes sure? Behind each number stands a chain that ends at the definition of the mole. You learn to find out what elements a thing contains, from a rock on Mars to a grain of rice, and to follow the chain link by link until no link rests on "trust me".

**Milestone.** You derive the equation of isotope dilution, use it to find the copper in a certified material from two measured isotope ratios, and trace the result to the mole, defined since 2019 as exactly 6.022 140 76 × 10²³ entities. Your uncertainty budget names the largest term, and your value agrees with the certificate within that uncertainty.

**Chapters.** Part I Which elements? 1 Liebig's Five Bulbs: how do you weigh the carbon of a molecule as captured gas? 2 Colours in a Flame: why does each element sing its own notes in light? 3 A Flame of Argon: why does a plasma at about 7,000 K turn almost every metal into ions? 4 Ions and Impostors: how do you weigh iron when argon oxide has almost the same mass? 5 X-rays Ask, Atoms Answer: how do you analyse a painting or an ore without touching it? 6 A Laser on Mars: how does a spark on a rock become an analysis? 7 Neutrons and the Dinosaurs: how did a few parts per billion of iridium change the story of the Earth? 8 Which Form? Why is the arsenic in shrimp mostly harmless and the arsenic in some wells deadly? Speciation. Part II How sure? 9 What Is a Mole Now? A silicon sphere, a counted number and the new SI. 10 The Trick with the Labelled Atoms: why does isotope dilution forgive a spilled sample? 11 The Budget of Doubt: uncertainty from bottle, balance, blank and brain. 12 The Chain: reference materials, calibration and traceability. 13 When Nations Compare: what happens when ten institutes measure one sample and one of them differs? 14 The Weights that Wander: why does the periodic table give hydrogen an interval?

**Figures.** (1) opening table of the elements in a phone, with the amount of each; (2) three views of atomic emission: a coloured line, an electron that falls, the energy formula; (3) cutaway of a plasma torch with a temperature map; (4) iron-56 and argon oxide at low and at high resolution; (5) degree of ionisation across the periodic table as a heat map; (6) the iridium spike in the clay at Gubbio; (7) jar of beans that explains isotope dilution; (8) error magnification against the ratio of spike to sample, with a flat valley; (9) chain of traceability from a hospital to the SI; (10) comparison of national institutes with their error bars and one outlier.

**Experiments.** At home: isotope dilution with beans. Add 50 brown beans to a jar of white ones, shake, take a handful, count, and compute the number of white beans; then spill some on purpose and see that the answer does not change. Landmarks: Liebig (1831); Kjeldahl's nitrogen method, made for a brewery (1883); Alvarez, Alvarez, Asaro and Michel, "Extraterrestrial Cause for the Cretaceous-Tertiary Extinction" (*Science*, 1980). Open data: the public certificates of reference materials, the key comparison database of the BIPM, and the abundance tables of the IUPAC commission on atomic weights, each with its terms of use.

**Simulations.** `dilute`: isotope dilution with noise; check: the error is smallest when the ratio of the blend lies near the geometric mean of the ratios of spike and sample. `combust`: formula from percentages; check: caffeine gives C 49.48, H 5.19 and N 28.85 percent. `plasma`: ionisation by the Saha equation; check: at 7,500 K and 10¹⁵ electrons in a cubic centimetre arsenic is about half ionised and sodium almost fully. `impostor`: peaks at chosen resolving power; check: iron-56 and argon oxide separate at about 2,500, arsenic-75 and argon chloride at about 7,700. `budget`: Monte Carlo of an uncertainty; check: agreement with linear propagation for small errors and a visible gap for large ones.

**Misconceptions.** "A mole is a mass": it is a number of entities, fixed by definition. "Precise means right": the outlier of chapter 13 repeats well. "A reference value is the truth": it has an uncertainty and sometimes a revision. "Natural means harmless and total means toxic": the shrimp of chapter 8 separate amount from form. "Atomic weights are constants of nature": hydrogen from the sea and hydrogen from Antarctic ice differ.

**Recent research.** The new mole rests on spheres of silicon-28 whose atoms were counted by X-rays and on the adjustment of the constants before 2019 (Newell and colleagues, *Metrologia*, 2018). Atomic weights still move: the IUPAC report of 2022 (Prohaska and colleagues, *Pure and Applied Chemistry*) gave revised values, and the commission changed gadolinium, lutetium and zirconium in 2024. Kuveke and colleagues, "An International Study Evaluating Elemental Analysis" (*ACS Central Science*, 2022), gathered results from 18 service laboratories: about one carbon result in six missed the 0.4 per cent limit that journals ask for. Open problems: reference materials for nanoparticles, microplastics and proteins, traceable values for substances that cannot be pure, a rule for combining institutes that disagree, and the measurement of single cells and particles element by element with known loss.

**Sources.** De Bièvre and Günzler (editors), *Traceability in Chemical Measurement* (2005); Thomas, *Practical Guide to ICP-MS* (3rd edition, 2013); Joint Committee for Guides in Metrology, *Evaluation of measurement data: Guide to the expression of uncertainty in measurement* (2008); Bureau International des Poids et Mesures, *The International System of Units* (9th edition, 2019).

**Lean.** Lean can check the isotope dilution equation, including the fact that a loss after mixing cancels, the position of the best blend ratio for a simple error model, the linear rule for small uncertainties with a bound on what it leaves out, and that the weighted mean has the least variance among unbiased linear estimates. Whether the spike truly mixed with the sample is a matter for the chemist.

**Links.** Uses A3, math3:P2 and physics3:Q4. F3 has the first statistics, P10 the nuclear reactions of chapter 7, E10 the reasons for wandering isotopes, E9 the meteorites. Physics 3.0 goes on with physics3:Q12, where quantum standards for time and voltage live.

## Research

### A12 Proteomics, Metabolomics and Lipidomics

```yaml
code: A12
title: Proteomics, Metabolomics and Lipidomics
slug: proteomics-metabolomics-and-lipidomics
shelf: A
level: research
prereqs: [A4, A5, B2, F8]
math3: []
phys3: []
cas: [9, 13, 64]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** Your genome says what your cells could make. Proteins, fats and small metabolites say what they are doing this minute. A modern instrument lists ten thousand proteins before lunch, and nobody can check such a list by hand. So this volume is about a hard question of honesty: when a machine gives you ten thousand names, how many are wrong, and how do you find out?

**Milestone.** You take one public data file of a human cell line, search it with an open program, and reach a list of proteins at a stated false discovery rate of 1 percent. Then you test that promise yourself: you add proteins of a foreign species to the search and count how often the program "finds" what cannot be there.

**Chapters.** Part I Lists. 1 The Parts List: how many proteins does a human have, and how many has anybody seen? The 2025 count of the Human Proteome Project: 93.6 percent of 19,435. 2 Cut First, Ask Later: why do we chop proteins into peptides, and what is lost when we do? 3 Who Gets Chosen? How does an instrument spend its seconds? 4 Naming a Peptide: how does a spectrum meet its sequence? 5 Lies, Decoys and Traps: how do you measure your own error rate with nonsense proteins? 6 From Peptides Back to Proteins: what do you do with a peptide that fits two parents? Part II Amounts. 7 More or Less? Why can a true tenfold change look like a threefold one? 8 The Small Marks: how do you find one phosphate and say on which residue it sits? 9 Blood, the Hardest Sample: how do you see one molecule beside ten thousand million others? Part III Small molecules and fats. 10 The Metabolite Zoo: why does one compound give twenty signals, and are the unknown ones new? 11 What's in a Name? How sure is "phosphatidylcholine 34:1", and how many molecules hide behind it? 12 One Plasma, Many Laboratories: why did the same blood give different numbers of lipids in different places? Part IV Use. 13 Reading without a Book: can a program spell a peptide with no database? 14 From List to Meaning: ten thousand tests, batch effects, and markers that did not survive a second hospital.

**Figures.** (1) opening staircase of amounts in blood plasma over ten orders of magnitude, with a familiar object for each step; (2) three views of a false discovery rate: a list with wrong names in red, two score hills, the ratio; (3) windows of data-independent acquisition as a moving shutter; (4) measured and predicted spectrum as a mirror plot; (5) decoy and entrapment tests side by side as two kinds of trap; (6) web of shared peptides between sister proteins; (7) ion family of one metabolite: adducts, isotopes, dimers and fragments born in the source; (8) one lipid sum formula that opens into its isomers; (9) volcano plot from pure noise next to one from real data.

**Experiments.** The landmark studies: the target-decoy strategy of Elias and Gygi (*Nature Methods*, 2007), and the comparison in which laboratories measured lipids in one standard plasma, SRM 1950 (Bowden and colleagues, *Journal of Lipid Research*, 2017). Open data: a PRIDE file with a two-species or three-species mixture of known ratios, chosen from deposits under CC0; GNPS libraries; records from MassBank with their own licences. The reader searches, plants traps, compares the measured ratios with the mixed ones, and writes the result as a table that a stranger could repeat.

**Simulations.** `decoys`: true and random matches compete for a score; check: wrong matches fall on targets and decoys equally, so the estimate equals the true rate on average. `traps`: entrapment with a foreign set r times as large as the real one; check: the count of trapped names times (1 + 1/r) recovers the planted false ones. `parents`: proteins inferred from peptides; check: an error rate of 1 percent for peptides gives a higher one for proteins as the data grow. `volcano`: 10,000 tests of nothing; check: about 500 fall below 0.05, and the Benjamini-Hochberg rule at 5 percent then reports a hit in only 5 percent of runs.

**Recent research.** Depth met speed. Guzman and colleagues (*Nature Biotechnology*, 2024) reached about 10,000 human proteins in half an hour with narrow windows and a fast analyser. Programs followed: DIA-NN (Demichev and colleagues, *Nature Methods*, 2020), predicted spectra with Prosit (Gessulat and colleagues, *Nature Methods*, 2019), and reading without a database with Casanovo (Yilmaz and colleagues, *Nature Communications*, 2024) and InstaNovo (Eloff and colleagues, *Nature Machine Intelligence*, 2025). Then came the audit. Wen and colleagues (*Nature Methods*, 2025) put entrapment tests on a firm base and reported that common tools for data-independent data do not always keep their promised error rate. Panels of binders scaled to whole populations: Sun and colleagues (*Nature*, 2023) linked plasma proteins to genes in the UK Biobank, and the agreement between different platforms is still under study. In metabolomics, Gentry and colleagues (*Nature*, 2024) made mixtures by simple reactions and searched for the products in public data. Giera and colleagues (*Nature Metabolism*, 2024) argued that in-source fragments explain much of the "dark matter"; El Abiead and colleagues answered in "Discovery of metabolites prevails amid in-source fragmentation" (*Nature Metabolism*, 2025). The share is still open. Open problems: error control for single cells and modified peptides, a confident name for each lipid isomer, and markers that hold in a second population.

**Sources.** Elias and Gygi, "Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry", *Nature Methods* (2007); Aebersold and Mann, "Mass-spectrometric exploration of proteome structure and function", *Nature* (2016); Wang and colleagues, "Sharing and community curation of mass spectrometry data with Global Natural Products Social Molecular Networking", *Nature Biotechnology* (2016); Lovric (editor), *Introducing Proteomics* (2011).

**Lean.** Lean can check that target-decoy competition controls the false discovery rate when wrong matches choose either side with equal chance, the theorem of Benjamini and Hochberg for independent tests, and the counting behind lipid isomers. The assumption of equal chance is the weak point in practice, and only an entrapment experiment can test it.

**Links.** Uses A4, A5, B2 and F8. A13 brings the methods to one cell, A16 to a map, A17 to the environment. B1 names the proteins, B9 the modifications, B10 the lipids, and F8 the many-variable statistics. X8 treats open data as a duty.

### A13 Single-Cell and Single-Molecule Analysis

```yaml
code: A13
title: Single-Cell and Single-Molecule Analysis
slug: single-cell-and-single-molecule-analysis
shelf: A
level: research
prereqs: [A9, B3]
math3: []
phys3: []
cas: [3, 9]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** An average can describe nobody. Mix a red paint and a blue one and the average cell is purple, though no purple cell exists. To see who is there you must ask cells one by one, and at last molecules one by one. Then chemistry changes its character: concentrations turn into counts, and chance itself becomes part of the signal.

**Milestone.** You follow a known number of molecules through a measurement: capture, conversion, detection and counting. With a capture chance of 10 percent, a gene with 10 copies stays unseen in 35 percent of cells, and you separate this blindness from true differences in an open data set of cells.

**Chapters.** Part I Counting. 1 Six Hundred Molecules: what does one zeptomole look like, and how do you know that you see one? 2 Chance as a Ruler: how does the number of empty drops tell you how many molecules there were? 3 The Leaky Bucket: where do molecules get lost, and how do barcodes for each molecule repair the count? Part II One cell. 4 Catching a Cell: drops, wells and lasers. 5 What Is It Saying? RNA of ten thousand cells, and zeros that mean two different things. 6 What Is It Doing? A few thousand proteins out of 200 picograms, with nothing that can copy them. 7 The Helper that Shouts: when does a carrier sample drown the cell that you want? Part III One molecule. 8 A Dot of Light: how did people first see a single molecule, and how does a dot give a position ten or a hundred times finer than its width? 9 Rulers of Light: energy transfer, and expansion of the sample when the microscope cannot shrink the light. 10 Weighing with Shadows: how does a protein that touches glass reveal its mass? 11 Threading the Needle: how does a pore read DNA, and why is a protein so much harder? 12 Pulling: what do force and time tell about one folding molecule? Part IV Judgement. 13 Reading Proteins Letter by Letter: which claims of protein sequencing stand on 31 December 2026? 14 Designing a Fair Experiment: controls, cell size, batches, and how many cells are enough.

**Figures.** (1) opening crowd of cells, coloured first by the average and then one by one; (2) three views of a digital count: lit and dark drops, molecules that land by chance, the formula with its logarithm; (3) loss diagram from living cell to final table, as a river that shrinks; (4) blurred dot and the narrow distribution of its centre as photons arrive, interactive; (5) scale of methods from 200 nm down to a few tenths of a nanometre; (6) mass photometry landing events and the histogram they build; (7) protein in a pore with a motor that pulls it; (8) map of cells in two dimensions and the same data with another random start; (9) two histograms with one mean, one from equal cells and one from two kinds; (10) table of claims for protein sequencing with the evidence for each.

**Experiments.** Landmarks: Moerner and Kador (*Physical Review Letters*, 1989) and Orrit and Bernard (*Physical Review Letters*, 1990), the first single molecules seen by light in a solid; Specht and colleagues (*Genome Biology*, 2021), proteins and RNA of the same kind of single cell; Young and colleagues (*Science*, 2018), masses of single proteins on glass. At home: scatter a known number of lentils over an egg box, count only the empty cups, and compute the number from the logarithm. Open data: public tables of single-cell counts and single-cell proteomics files in PRIDE, each with its licence checked.

**Simulations.** `droplets`: molecules land in 20,000 drops; check: when half the drops stay dark the mean is 0.693 for each drop. `leaky`: capture with chance p; check: 10 copies at 10 percent leave 35 percent of cells empty. `dot`: position from photons; check: the error falls with the square root of the photon number, so a dot of width 100 nm gives 1 nm after 10,000 photons without background. `ruler`: energy transfer against distance; check: half transfer at the Förster distance. `threading`: a noisy pore signal with two to twenty repeated reads; check: independent errors of 10 percent fall under a majority vote as the binomial sum says.

**Recent research.** Single-cell proteomics went from hundreds of proteins to thousands: Bubis and colleagues (*Nature Methods*, 2025) report up to 5,300 for one cultured cell, and a preprint of November 2025 claims more than 7,000, which waits for review. Gatto and colleagues (*Nature Methods*, 2023) wrote rules for how to run and report such work. Light microscopes reached molecular size: Balzarotti and colleagues (*Science*, 2017) with MINFLUX, Reinhardt and colleagues (*Nature*, 2023), Sahl and colleagues with distances inside one protein (*Science*, 2024), and one-step expansion (Shaib and colleagues, *Nature Biotechnology*). Protein reading has several roads. Reed and colleagues (*Science*, 2022) watched binders that recognise the end of a peptide on a chip; Brinkerhoff and colleagues (*Science*, 2021) and Motone and colleagues (*Nature*, 2024) pulled the same strand through a pore again and again. Short or prepared strands can be read in part; an unknown full protein from a cell cannot yet be read from end to end. Open problems: loss that nobody measures, a fair test set for protein reading, all 20 amino acids with their modifications, and living cells that are measured without being destroyed.

**Sources.** Selvin and Ha (editors), *Single-Molecule Techniques: A Laboratory Manual* (2008); Moerner, "Single-molecule spectroscopy, imaging, and photocontrol: foundations for super-resolution microscopy (Nobel Lecture)", *Reviews of Modern Physics* (2015); Lu, Bonini, Viel and Maglia, "Toward single-molecule protein sequencing using nanopores", *Nature Biotechnology* (2025).

**Lean.** Lean can check the thinning theorem (a Poisson number with random loss stays Poisson), the estimator of digital counting and its variance, the square root law for the mean of independent photon positions, and the error of a majority vote. The theorem on thinning also gives a warning: from the counts alone nobody can separate fewer molecules from a smaller capture chance, and that is a proof that a calibration is needed.

**Links.** Uses A9 and B3. A12 has the error control for peptides, A15 uses digital counts for diagnosis, A16 keeps the cells in their place. P17 is the home of random reactions with few molecules, B8 of nucleic acids, B9 of protein chemistry.

### A14 Cryo-EM and Electron Diffraction

```yaml
code: A14
title: Cryo-EM and Electron Diffraction
slug: cryo-em-and-electron-diffraction
shelf: A
level: research
prereqs: [A6, A8, B1]
math3: []
phys3: []
cas: [9, 75]
pages: 420
status: planned
state: 2026-12
```

**Why read it.** Take a hundred thousand photographs, each so grainy that you see almost nothing, and out comes a protein with its atoms. That sounds like a trick, and sometimes it was one: noise alone can produce a perfect portrait of Einstein. You learn the method and its doubt together.

**Milestone.** You reproduce the "Einstein from noise" trap, then you take a small open set of particle images, reconstruct the map in two independent halves, and state a resolution that survives a test with randomised phases. You show by calculation why the usual threshold of 0.143 for two half maps belongs to 0.5 for the full map against the truth.

**Chapters.** Part I Images. 1 Freezing without Ice: how do you cool water so fast that it forgets to crystallise? 2 The Price of a Look: how many electrons can a protein bear, and why are the pictures so dark? 3 Shadows of a Molecule: how does a flat picture hold a slice of a solid one? The projection-slice theorem. 4 Finding the Pose: how do you learn the direction of each particle when you do not know the particle? 5 Einstein from Noise: how did careful people see what they hoped for? Part II Maps. 6 How Good Is the Map? Half maps, shells, local resolution and honest masks. 7 Same Protein, Many Shapes: how do you sort particles that move? 8 From Fog to Atoms: building a model by hand and by network, and validation. 9 The Awkward Specimens and the Modest Machines: what do you do with small, floppy or lopsided particles, and what can a cheaper microscope at 100 kV do? 10 Inside the Cell: tomograms, and a ribosome caught at work. 11 A Film at a Microsecond: how do you melt and freeze again before the protein notices? Part III Diffraction. 12 Crystals from a Dust Grain: how does a crystal of 100 nm give a full structure? 13 When Electrons Scatter Twice: why did the old theory fail, and how did the fault turn into a tool for left and right? 14 Seeing Charge: can electrons show how electrons are shared?

**Figures.** (1) opening pair: one raw micrograph and the final map; (2) three views of the projection-slice theorem: a shadow, a plane through a cloud of Fourier points, the equation; (3) Einstein appearing from averaged noise as the number of images grows, interactive; (4) damage curve of a protein with its amino acids that go first; (5) shell correlation curves with a good mask, a tight mask and randomised phases; (6) globe of viewing directions with empty regions; (7) one side chain at 1.2, 2, 3 and 4 Å; (8) hills and valleys of shape from one data set, with a path between two valleys; (9) slice through a cell with ribosomes coloured by their working state; (10) rotating crystal and its electron pattern; (11) partial charges on the atoms of a small medicine; (12) growth of the archive by method until December 2026.

**Experiments.** Landmarks: vitrified water (Dubochet and colleagues, 1980s), bacteriorhodopsin by Henderson and Unwin (*Nature*, 1975), Henderson's warning "Avoiding the pitfalls of single particle cryo-electron microscopy: Einstein from noise" (*Proceedings of the National Academy of Sciences*, 2013). Open data, all CC0: raw images from EMPIAR, such as the ribosome set EMPIAR-10028, of which the reader takes only a small part because full sets fill a disk; maps from EMDB, 65,822 of them on 16 December 2026; models from the Protein Data Bank. The reader picks two entries of one protein, compares map, half maps and model, and writes a review of the weaker one.

**Simulations.** `einstein`: aligns pure noise to a template; check: the likeness to the template grows with the number of images although no signal exists. `slices`: volume from projections; check: for a particle of 200 Å about 210 equally spaced views about one axis give 3 Å, by Crowther's rule. `halves`: two half maps of a known object; check: a half-map correlation of 0.143 corresponds to 0.5 for the full map against the truth. `poses`: matching of noisy views; check: the error of the angle rises suddenly below a signal limit. `twice`: many-beam electron diffraction; check: the total intensity is conserved, and the result goes to the simple theory for a thin crystal.

**Recent research.** In 2020 two groups showed single atoms in apoferritin (Nakane and colleagues; Yip and colleagues, both *Nature*), and the archive now holds a map at 1.09 Å (EMD-19436). Networks changed the later steps: cryoDRGN for moving molecules (Zhong and colleagues, *Nature Methods*, 2021) and ModelAngelo for building (Jamali and colleagues, *Nature*, 2024). Xue and colleagues (*Nature*, 2022) followed translation inside a bacterium. Cheaper machines work: McMullan and colleagues solved structures at 100 keV (*Proceedings of the National Academy of Sciences*, 2023). Small molecules got their turn in 2018 (Jones and colleagues, *ACS Central Science*; Gruene and colleagues, *Angewandte Chemie*). Brázda, Palatinus and Babor (*Science*, 2019) read absolute configuration by dynamical refinement. Mahmoudi and colleagues, "Experimental determination of partial charges with electron diffraction" (*Nature*, 2025, with a publisher correction), measured charges on atoms, and Kumar and colleagues (*Science Advances*, 2026) a charge density. A hope that did not come true yet: in 2026 X-ray work still released more entries in a year than cryo-EM. Open problems: small proteins below about 50 kDa, the water surface that harms particles, continuous motion with error bars, and refereeing of maps that a network improved.

**Sources.** Frank, *Three-Dimensional Electron Microscopy of Macromolecular Assemblies* (2nd edition, 2006); Glaeser, Nogales and Chiu (editors), *Single-particle Cryo-EM of Biological Macromolecules* (2021); Zou, Hovmöller and Oleynikov, *Electron Crystallography* (2011).

**Lean.** Lean can check the projection-slice theorem for suitable functions, the relation between the two thresholds for independent noise, and the conservation of intensity in the many-beam equations as unitarity. For Einstein from noise the expected gain from picking the best of many alignments can be bounded by a theorem on maxima of Gaussian variables. No proof can say that a given map is right, since the noise of a real microscope is not the noise of the theorem.

**Links.** Uses A6, A8 and B1. A18 has the X-ray side of damage and of fast films, B7 the biology of the structures, Q15 the simulation of moving proteins. F13 and X8 take up the duty to share raw images.

### A15 Lab on a Chip, Wearables and Diagnostics

```yaml
code: A15
title: Lab on a Chip, Wearables and Diagnostics
slug: lab-on-a-chip-wearables-and-diagnostics
shelf: A
level: research
prereqs: [A7, B1]
math3: []
phys3: []
cas: [9, 80]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** Two lines on a strip, and a life changes. Behind the lines lie antibodies, gold particles and a flow that needs no pump. This volume shrinks the laboratory to a strip, a chip, a mask and a watch. It also asks what happens after the line appears, because a good test used on the wrong people gives mostly wrong answers.

**Milestone.** You follow one test from the binding constant to the bedside. You compute the colour of the line from the equilibrium, then the chance that a positive person is ill. With a sensitivity of 90 percent and a specificity of 99 percent that chance is 48 percent when 1 in 100 people are ill, and 96 percent when 20 in 100 are.

**Chapters.** Part I Small worlds. 1 Water that Will Not Mix: why do two streams in a thin channel flow side by side like cars in lanes? Reynolds and Péclet numbers. 2 Pumps without Motors: how does paper pull a liquid along? 3 Drops as Test Tubes: how do you run a million reactions in a millilitre? 4 Making a Chip: moulds, prints, and what plastic does to your sample. Part II Tests. 5 Two Lines: how does a pregnancy test know? Lateral flow from the pad to the gold. 6 Too Much of a Good Thing: why can a huge amount of hormone give a negative strip? The hook effect. 7 Copies without a Thermocycler: how can one temperature multiply a gene, and how does a CRISPR enzyme switch on a light? 8 What a Positive Means: sensitivity, specificity, and how common the disease is. 9 The Drop that Could Not: what did the Theranos case teach about one drop of blood, secrecy and proof? Part III On the body. 10 Sweat, Tears and Breath: do they tell the same story as blood, and how late? 11 Under the Skin: how does a sensor live in the body for two weeks? 12 Clothes that Smell a Virus: masks, wristbands and power without a battery. Part IV Into the world. 13 Organs on a Chip: when can living cells in a channel replace an animal test? 14 From Paper to People: trials, regulators, price, waste and who owns the data of a body.

**Figures.** (1) opening cutaway of a pregnancy test with the moving gold front; (2) three views of laminar flow: two coloured lanes, layers that slide, the Reynolds number with its values; (3) a drop generator frame by frame; (4) test line signal against amount, which rises and then falls; (5) a crowd of 1,000 people sorted into true and false positives, with a slider for how common the illness is; (6) sweat gland to sensor with the delay at each step; (7) glucose in blood and under the skin with the time shift; (8) paper microfluidic device unfolded like a map; (9) route of a test from an idea to a clinic with the points where most fail; (10) what a watch sends, to whom, and who can read it.

**Experiments.** At home: draw a flower with thick wax crayon on both sides of a coffee filter, let red cabbage water climb inside it, add a drop of vinegar and a drop of baking soda water to two petals, and read the colours with a phone. Landmarks: Whitesides, "The origins and the future of microfluidics" (*Nature*, 2006), and Martinez and colleagues, "Patterned Paper as a Platform for Inexpensive, Low-Volume, Portable Bioassays" (*Angewandte Chemie International Edition*, 2007). Open data: the glucose traces of Hall and colleagues (*PLOS Biology*, 2018) and the published performance summaries of approved tests, with trial numbers that the reader turns into predictive values.

**Simulations.** `lanes`: two streams with diffusion across a channel; check: the mixed zone widens with the square root of time in the middle of the channel. `wick`: capillary rise in paper; check: Washburn's law, length squared in proportion to time, when gravity is left out. `sandwich`: a target that bridges two antibodies; check: the signal peaks when the free target equals the geometric mean of the two dissociation constants. `verdict`: a tested population; check: 48 and 96 percent for the two cases of the milestone. `drops`: random loading of droplets; check: at a mean of 0.1 about 0.5 percent of drops hold two or more.

**Recent research.** Enzymes from bacterial defence became detectors of genes: Gootenberg and colleagues, "Nucleic acid detection with CRISPR-Cas13a/C2c2" (*Science*, 2017). Gao and colleagues (*Nature*, 2016) put a full sensor array for sweat on the skin, and Ye and colleagues (*Nature Nanotechnology*, 2024) followed a female hormone in sweat with an aptamer. Zargartalebi and colleagues (*Science*, 2024) followed inflammation proteins in living animals with a sensor that shakes itself free. The gap between a paper and a product stays wide. In February 2024 the United States regulator warned that it had cleared no watch or ring that claims to measure glucose without piercing the skin; in March 2024 it cleared the first glucose patch for sale without a prescription. How well sweat follows blood is disputed for many substances, since the flow and the age of the sweat change the number. Open problems: proteins in the body for months, tests for several diseases that cost less than a cup of tea, chip data that regulators accept in place of an animal test, and privacy for signals that never stop.

**Sources.** Kirby, *Micro- and Nanoscale Fluid Mechanics: Transport in Microfluidic Devices* (2010); Tabeling, *Introduction to Microfluidics* (2005); Land, Boeras, Chen, Ramsay and Peeling, "REASSURED diagnostics to inform disease control strategies, strengthen health systems and improve patient outcomes", *Nature Microbiology* (2019); Carreyrou, *Bad Blood: Secrets and Lies in a Silicon Valley Startup* (2018).

**Lean.** Lean can check the predictive values from Bayes' rule and that they rise with the frequency of the disease, Washburn's law as the solution of its differential equation, the peak of the bridging equilibrium by an inequality between means, and the Poisson loading of drops. The reversibility of slow flow follows from the linearity of the Stokes equations.

**Links.** Uses A7 and B1; A7 owns the electrodes, B13 the antibodies, B8 the copying of nucleic acids, T2 the flow of fluids at large scale. M12 has materials that the body accepts, B20 the medical use of gene-cutting enzymes, F15 the public debate on dual use.

### A16 Chemical Imaging

```yaml
code: A16
title: Chemical Imaging
slug: chemical-imaging
shelf: A
level: research
prereqs: [A5, A9]
math3: []
phys3: []
cas: [9, 73]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** Grind up a painting and you know its pigments but not the painting. The same is true of a tumour, a leaf or a battery. Chemical imaging keeps the place of each molecule and gives you a map with thousands of layers, one for each substance. Maps persuade people quickly, so you also learn to ask the map maker for the error of each colour.

**Milestone.** From an open mass spectrometry image you make a map for one lipid, estimate the false discovery rate of its name with decoy ions, and find out how far the molecule may have spread during preparation. You justify the pixel size with a count: a cube of 10 µm that holds a substance at 1 micromole per litre has about 600,000 molecules, and the instrument sees only a few of them.

**Chapters.** Part I What is a chemical map? 1 The Painting under the Painting: how does an X-ray scan read a hidden face from its lead and mercury? 2 Pixels Are Promises: size, depth, time and the four-way bargain with sensitivity. 3 Freeze, Slice, Do Not Smear: why does preparation decide most of the result? Part II Maps by mass. 4 A Laser on a Slice: how does a matrix lift molecules out of tissue spot by spot? 5 Rain, Sprays and Pens: imaging and sampling in open air, up to the operating room. 6 Ion Beams: atoms at 50 nm, or whole molecules at a few micrometres? 7 Whose Peak Is This? Names, decoys and isobars in a million spectra. 8 Is Bright the Same as Much? Ion suppression, standards and honest colour bars. Part III Maps by light. 9 Raman, One Point at a Time: patience as an instrument. 10 Two Lasers in Step: how does a stimulated signal film living cells without a dye? 11 Seeing Infrared with a Warm Tip or a Green Beam: how do you beat the long wave? Part IV Many layers. 12 Forty Proteins on One Slice: metals and dyes as labels, and one cut-out cell at a time. 13 Putting Maps on Maps: registration, unmixing and false friends. 14 Batteries, Leaves and Old Masters: three full studies, with the question first and the instrument second.

**Figures.** (1) opening stack: one brain slice as a photograph and as 20 molecular maps; (2) resolution against number of substances, with each method as an island; (3) three views of a mass image: the map, ions that leave one spot, the cube of data with two axes of space and one of mass; (4) the same slice prepared well and badly; (5) decoy ions with impossible added elements as a trap; (6) one data set in four colour scales, one of them misleading; (7) two lasers that drive one bond, as a pushed swing; (8) an unmixing of three overlapping spectra into three maps, interactive; (9) element maps of a painting beside visible light; (10) one cell cut out by laser and its proteins listed; (11) checklist that a reader can lay on any published map.

**Experiments.** At home: write the same word with several black pens, photograph it through pieces of red, green and blue plastic film, and find the pen that differs; this is spectral imaging with three channels. Landmarks: Caprioli, Farmer and Gile, "Molecular Imaging of Biological Samples: Localization of Peptides and Proteins Using MALDI-TOF MS" (*Analytical Chemistry*, 1997). Open data: public projects of METASPACE, with the terms of each data set read first, and tissue sets that authors put in open archives. The reader makes a map, plants a false ion, and checks that the decoy method catches names at the promised rate.

**Simulations.** `blur`: spot size of a light microscope; check: green light of 532 nm and an aperture of 1.4 gives a limit of 190 nm. `smear`: molecules that diffuse during preparation; check: the variance grows as 2Dt along each axis. `unmix`: sums of spectra with noise; check: known shares return when each substance has one pure pixel. `raster`: sampling of a striped sample; check: stripes finer than two pixels appear as false broad ones. `fewions`: images from counted ions; check: at a mean of 4 ions in a pixel the relative noise is 50 percent, so patterns in single pixels mean little.

**Recent research.** Mass images reached the size of a cell and below: Kompauer, Heiles and Spengler (*Nature Methods*, 2017) worked with a 1.4 µm laser spot in open air, and Soltwisch and colleagues (*Science*, 2015) raised the signal with a second laser. Passarelli and colleagues (*Nature Methods*, 2017) joined an ion beam with an Orbitrap. Palmer and colleagues (*Nature Methods*, 2017) gave names in images an error rate, and Rappez and colleagues (*Nature Methods*, 2021) assigned molecules to single cells. Broers and colleagues (*Science Advances*, 2023) found an unknown layer of lead in Rembrandt's *Night Watch* with X-rays. Wei and colleagues (*Nature*, 2017) separated up to 24 colours in one sample by electronic resonance in stimulated Raman scattering. Deep Visual Proteomics cuts out cells that a network has classified (Mund and colleagues, *Nature Biotechnology*, 2022); with it Nordmann and colleagues (*Nature*, 2024) found a pathway behind a deadly skin reaction, and patients who received a medicine against it recovered. Open problems: amounts instead of brightness, a full set of names for lipids in place, three-dimensional maps without a thousand slices, and maps of living tissue at the depth of an organ.

**Sources.** Cheng and Xie (editors), *Coherent Raman Scattering Microscopy* (2013); Salzer and Siesler (editors), *Infrared and Raman Spectroscopic Imaging* (2nd edition, 2014); Vickerman and Briggs (editors), *ToF-SIMS: Materials Analysis by Mass Spectrometry* (2nd edition, 2013); Janssens and colleagues, *Analytical Chemistry for Cultural Heritage* (2017).

**Lean.** Lean can check the sampling theorem on a finite grid, the growth of variance under diffusion, the square root law of counted ions, and one uniqueness theorem: non-negative unmixing has a single answer, up to order and scale, when each substance has a pure pixel. Without that condition there are examples with two different answers, and Lean can check those too.

**Links.** Uses A5 and A9. A12 owns the error control of lists, A13 the single molecules, A8 the electrons, E12 the paintings, M13 the batteries. B24 images living people with radioactive tracers, and P16 explains the stimulated signals.

### A17 Nontarget Analysis and the Exposome

```yaml
code: A17
title: Nontarget Analysis and the Exposome
slug: nontarget-analysis-and-the-exposome
shelf: A
level: research
prereqs: [A10]
math3: []
phys3: []
cas: [4, 59, 80]
pages: 380
status: planned
state: 2026-12
```

**Why read it.** Salmon died in clean-looking streams near Seattle after each rain, and nobody knew why. The usual tests looked for the usual poisons and found nothing guilty. Somebody had to ask the water an open question: what is in you? This volume teaches that question.

**Milestone.** You take one unknown signal in an open data set through the whole trial: accurate mass, isotope pattern, formula, fragments, candidates, retention, and the plan for a confirming standard. You state the confidence on the five-level scale of Schymanski and colleagues (2014), and you do not claim level 1, a confirmed structure, until a true standard gives the same mass, fragments and time.

**Chapters.** Part I The open question. 1 The Dying Salmon: how did a tyre leave a killer in a stream? 2 Known, Suspected, Unknown: which search answers which question? 3 Taking a Sample of Everything: which molecules does your method lose before it starts? 4 Ten Thousand Peaks: how do you turn raw data into features, and which come from your own bottle? Part II Giving a name. 5 From Mass to Formula: when do five parts per million leave one answer? 6 From Formula to Structure: fragments, libraries, and candidates ranked by a program. 7 Families in the Data: how do repeated steps of CF₂ betray a whole tribe of fluorinated compounds? 8 Five Levels of Sure: how do you say "maybe" with precision? 9 The Forty-Year Ghost: how did chloronitramide hide in drinking water in plain sight? 10 The Standard Arrives: why did the measured strength of a poison change when a pure sample came on sale? Part III The exposome. 11 A Diary of the Body: can you measure all that a person meets from the womb to old age? Blood, dust and silicone wristbands. 12 Which One Hurts? How do you find the guilty part of a mixture? 13 The Registered World: how many chemicals are on the market, and how many can anybody measure? Part IV Action. 14 From a Peak to a Law: early warning, open suspect lists, and what a scientist owes to the people who drink the water.

**Figures.** (1) opening map of a stream, a road and a rain cloud, with the clue at each stop; (2) three circles: what is there, what your method can see, what you can name; (3) three views of a mass defect: a pattern of points, a molecule that grows by one unit, the formula; (4) family of fluorinated compounds as a straight line of dots, interactive; (5) staircase of the five levels with one compound that climbs it; (6) the structures of 6PPD and of its quinone with the two new oxygen atoms in colour; (7) chloronitramide with its rivals and the clue that struck each one out; (8) retention index of a candidate against the measured one; (9) one person's week as a stream of exposures; (10) world inventory of chemicals with the measured part as a small corner.

**Experiments.** At home: read the label of one shampoo and one cleaner, look up each ingredient in PubChem, and mark what a method for oily substances would miss; then list all plastics that touched your last glass of water, which is a first plan for blanks. The two landmark cases: Tian and colleagues, "A ubiquitous tire rubber-derived chemical induces acute mortality in coho salmon" (*Science*, 2021), and Fairey and colleagues, "Chloronitramide anion is a decomposition product of inorganic chloramines" (*Science*, 2024). Open data: the NORMAN Suspect List Exchange (Mohammed Taha and colleagues, *Environmental Sciences Europe*, 2022), MassBank and GNPS with the licence of each record, and raw files of water samples from public archives.

**Simulations.** `tyreclue`: all formulas for a mass; check: 299.1754 in positive mode includes C₁₈H₂₂N₂O₂ plus a proton, the quinone from the tyre. `kendrick`: masses rescaled so that CF₂ counts as 50; check: members of one fluorinated series fall on one horizontal line. `blanks`: random peaks in samples and blanks; check: the rate of false survivors equals the binomial value for the chosen rule. `funnel`: chain of filters; check: the share of true compounds that survive is the product of the shares when the filters are independent. `mixture`: concentration addition; check: ten parts, each at a tenth of its effect dose, together reach the effect.

**Recent research.** Two cases define the field. The killer of the salmon was 6PPD-quinone, which forms when ozone meets a protective additive of tyres. The first estimate of its strength came from material that the team had purified; with a commercial standard Tian and colleagues (*Environmental Science and Technology Letters*, 2022) revised the lethal concentration down to about 95 ng per litre. Chloronitramide had been known as an unidentified product of chloramine since the 1980s; its structure is now fixed, its effect on health is not. Wang and colleagues (*Environmental Science and Technology*, 2020) counted more than 350,000 chemicals and mixtures registered for use. Vermeulen and colleagues (*Science*, 2020) set out how to join exposure to health. Tools grew too: a common query language for mass spectra, MassQL (Damiani and colleagues, *Nature Methods*, 2025, with a correction). Laboratories that get the same sample still report different lists, so a missing name says little. Open problems: an amount without a standard, molecules that neither ionise nor stick to a column, an error rate for suspect screening, and causes rather than correlations in the exposome.

**Sources.** Schymanski and colleagues, "Identifying Small Molecules via High Resolution Mass Spectrometry: Communicating Confidence", *Environmental Science and Technology* (2014); Vermeulen, Schymanski, Barabási and Miller, "The exposome and health: Where chemistry meets biology", *Science* (2020); Wild, "Complementing the Genome with an 'Exposome'", *Cancer Epidemiology, Biomarkers and Prevention* (2005); Reemtsma and Jekel (editors), *Organic Pollutants in the Water Cycle* (2006).

**Lean.** Lean can check that the rescaled mass defect is the same for all members of a series, that an enumeration of formulas within a window is complete, the binomial rule for blanks, and the arithmetic of concentration addition. The last step, "this standard is the same molecule", stays with the laboratory.

**Links.** Uses A10 and through it A4 and A5. A12 shares the libraries and their faults. E14 is the home of PFAS, E15 of new contaminants, E6 of water treatment, B11 of doses and effects. F9 has the structure search, X8 the open lists.

### A18 Chemistry at Synchrotrons and X-ray Lasers

```yaml
code: A18
title: Chemistry at Synchrotrons and X-ray Lasers
slug: chemistry-at-synchrotrons-and-x-ray-lasers
shelf: A
level: research
prereqs: [A6, A8]
math3: []
phys3: [physics3:E5]
cas: [73, 75, 79]
pages: 400
status: planned
state: 2026-12
```

**Why read it.** Some machines for chemistry are as large as a village, and you can apply for a week in one with a good idea and no fee at many of them. Their light shows the state of one element inside a working catalyst, a tooth or a painting, and their fastest flashes beat the movement of atoms. You learn what the light does, how to win beam time, and how to know that the beam did not write the answer.

**Milestone.** From an open absorption spectrum of a copper foil you extract the fine structure, transform it, and find the first neighbours at 2.55 Å within 0.02 Å. From a series of iron compounds you read an oxidation state from the edge near 7,112 eV and give the error that the choice of standards adds.

**Chapters.** Part I The light. 1 A Storm in a Ring: why do electrons shine when they turn a corner? 2 The Wiggle that Sharpens: how does a row of magnets turn 6 GeV electrons into light of 1 Å? 3 The Laser that Destroys Its Sample: how do electrons learn to shine in step? 4 Your Week at the Beam: proposal, shift plan, safety and what to do at three in the morning. Part II One element at a time. 5 The Edge: how does one element report its charge? 6 Echoes from the Neighbours: how does an electron wave measure a bond without a crystal? 7 Colder Light, Finer Questions: emission, resonant scattering and spin. 8 Watching a Catalyst Work: how do you build a reactor with a window, and is the spectrum that of the active part? Part III Structure. 9 Ten Thousand Crystals, One Shot Each: serial crystallography at both kinds of source. 10 The Molecule that Makes Our Oxygen: photosystem II flash by flash. 11 Exploding Molecules: how do flying fragments draw the shape of the molecule that they left? 12 Pictures without Lenses: how do you compute an image of a chip or a cell from scattered light alone? Part IV Doubt. 13 Did the Beam Do That? Dose, reduced metals and tests for damage. 14 What to Believe: models with too many parameters, difference maps near the noise, and shared raw data.

**Figures.** (1) opening aerial view of a ring with a person, a beamline and an atom at three scales; (2) three views of an undulator: the bright spot, electrons that slalom, the wavelength formula; (3) brightness of light sources over a century on a log scale; (4) electron bunch that breaks into thin slices as the laser grows; (5) edge of one metal in three oxidation states; (6) electron wave that leaves an atom and comes back from its neighbour, interactive; (7) from raw spectrum to distances in five steps; (8) cell for a working catalyst, exploded view; (9) stream of small crystals that meets the pulses; (10) the cycle of the oxygen-making cluster with what is known at each step and what is disputed; (11) momentum map of fragments from one ring molecule; (12) absorbed dose from a dental picture to a focused beam.

**Experiments.** Landmarks: Sayers, Stern and Lytle, "New Technique for Investigating Noncrystalline Structures: Fourier Analysis of the Extended X-Ray-Absorption Fine Structure" (*Physical Review Letters*, 1971); Neutze and colleagues (*Nature*, 2000), who calculated that a short pulse can outrun damage; Chapman and colleagues, "Femtosecond X-ray protein nanocrystallography" (*Nature*, 2011). Open data: XASLIB, a library of absorption spectra that its keepers have put in the public domain; structures and structure factors of photosystem II from the Protein Data Bank (CC0); sets of diffraction patterns from the CXI data bank, with the terms checked for each entry. The reader fits a mixture of iron standards to an unknown soil spectrum and learns how the answer changes when one standard is missing.

**Simulations.** `undulator`: light from a row of magnets; check: 6 GeV, a period of 20 mm and K = 1 give 1.09 Å on the axis. `echo`: fine structure of a known shell with noise; check: the distance returns only after the phase shift of the atoms is included. `mixfit`: spectra as sums of standards; check: known shares return, and two standards that look alike give a large joint error. `burst`: Coulomb explosion; check: two single charges at 1.10 Å share 13.1 eV. `lensless`: image from diffraction intensity; check: recovery works when the pattern is sampled at least twice as finely as the object needs, up to shift and inversion.

**Recent research.** Photosystem II is the great case. Bhowmick and colleagues (*Nature*, 2023, with a correction) followed the last step of oxygen formation in crystals, Greife and colleagues (*Nature*, 2023) followed electrons and protons by infrared light, and Li and colleagues (*Nature*, 2024) added structures between the flashes. Which two oxygen atoms join, and when, is still argued. Schriber and colleagues (*Nature*, 2022) solved small-molecule structures from powders of microcrystals. Ajayi and colleagues (*Nature*, 2023) detected the X-ray signal of one atom with a sharp tip. Fragments now show more than a frozen shape: Boll and colleagues (*Nature Physics*, 2022) imaged a ring molecule by its explosion, and Richard and colleagues (*Science*, 2025) saw the shared quantum trembling of its atoms. Li and colleagues (*Science*, 2024) used attosecond X-ray pulses on liquid water, and Aidukas and colleagues (*Nature*, 2024) imaged a chip in three dimensions at 4 nm (with a correction). Open problems: damage at the metal before the atoms move, single proteins without a crystal, active sites that are a tiny part of a catalyst, and data that grow faster than anybody can store them.

**Sources.** Als-Nielsen and McMorrow, *Elements of Modern X-ray Physics* (2nd edition, 2011); Willmott, *An Introduction to Synchrotron Radiation* (2nd edition, 2019); Bunker, *Introduction to XAFS* (2010); van Bokhoven and Lamberti (editors), *X-Ray Absorption and X-Ray Emission Spectroscopy: Theory and Applications* (2016).

**Lean.** Lean can check the undulator wavelength from the geometry of the path to first order, the energy of a Coulomb explosion from conservation laws, the number of independent parameters that a finite range of data allows, and the uniqueness of phase retrieval in two dimensions for almost all objects as an algebraic theorem, which would be a large project. Multiple scattering amplitudes are inputs.

**Links.** Uses A6 and A8. P24 films reactions with many methods, T7 owns the catalysts, I4 the metal centres of proteins, B2 the light reactions of plants. T22 wants to copy photosystem II. Physics 3.0: physics3:E5 for the light of moving charges.

## Concept homes

Chapter numbers are those of this file. A home outside shelf A is named by its volume only.

| Concept | Home (volume, chapter) | Recalled in |
| --- | --- | --- |
| Sampling and the sampling plan | A1, 1 | A10, A16, A17 |
| Primary standard | A1, 3 | A11, F3 |
| Speciation diagram | A1, 4 | A11, E6, E8 |
| Titration curve | A1, 5 | A7, P2 |
| Ionic strength and Debye-Hückel in use | A1, 6 | A7, P11 |
| Conditional stability constant, EDTA | A1, 7 | I2, E6 |
| Beer-Lambert law | A1, 10 | A3, A9, P4, P5, B1 |
| Calibration line, standard additions | A1, 11 | A3, A7, A10, A11 |
| Uncertainty budget of an analysis (home F3, 5) | A1, 13 | A11, F3 |
| Rings and double bonds from a formula | A2, 1 | A5, F9 |
| Isotope pattern | A2, 3 | A5, A12, A17 |
| Fragment ions and the McLafferty rearrangement | A2, 4 | A5, O3 |
| Group frequencies | A2, 5 | A9, O1 |
| Chemical shift and coupling for structures | A2, 6 to 8 | O2, O4, P15 |
| Two-dimensional NMR for structures | A2, 10 | O10, B7, P15 |
| Signal, noise and averaging | A3, 2 | A8, A13, A14 |
| Detection limit | A1, 11 | A3, A10, A11, A17 |
| Grating, slit and resolution | A3, 4 | A9, A18 |
| Chromatography: retention and peaks | A3, 8 and 9 | A4, A5, O4 |
| Recovery | A1, 2 | A3, A10, B12 |
| Control chart and method validation | A1, 14 | A3, A10, A11, A15, B12 |
| Plate height, van Deemter equation | A4, 3 | A10, T2 |
| Resolution equation | A4, 4 | A5, A10, A12 |
| Peak capacity and overlap | A4, 5 | A12, A17 |
| Chiral separation | A4, 9 | O6, O9, X5 |
| Electrophoresis | A4, 10 | A15, B1, B3 |
| Electrospray and MALDI | A5, 3 | A12, A16 |
| Mass analysers | A5, 5 to 7 | A3, A11, A12, A17 |
| Peptide fragment ions b and y | A5, 11 | A12, B9 |
| Matrix effect of a calibration | A1, 11 | A3, A5, A10 |
| Ion suppression, labelled standards | A5, 13 | A10, A12, A16 |
| Bragg's law, reciprocal lattice | A6, 3 | A14, M2, P13 |
| Structure factor | A6, 4 | A14, A18, B7 |
| Phase problem | A6, 7 | A8, A14, A18 |
| Refinement and R factor | A6, 9 | A14, B7, I2 |
| Rietveld method | A6, 12 | M2, M10, M13 |
| Two buffers, the plot of Gran | A1, 12 | A7, P10 |
| Glass electrode, ion-selective membrane | A7, 1 and 2 | A1, A3, B1 |
| Enzyme electrode | A7, 8 | A15, B6 |
| Interaction volume and depth of a signal | A8, 2 | A16, M5, P13 |
| Contrast transfer | A8, 5 | A14 |
| Photoelectron spectroscopy for analysis | A8, 10 and 11 | P13, T7, M11 |
| Fourier transform spectrometer | A9, 3 | A3, A5, A16 |
| Line shape (Voigt) in use | A9, 5 and 6 | E5, E18, P16 |
| Surface-enhanced Raman scattering | A9, 10 | A13, A16, M5 |
| Likelihood ratio of evidence | A10, 12 | A17, F3 |
| Isotope dilution | A11, 10 | A10, A12, E10 |
| Traceability to the SI | A11, 12 | A1, F3 |
| Plasma mass spectrometry | A11, 3 and 4 | A16, E4, E10 |
| Target-decoy and entrapment | A12, 5 | A16, A17 |
| Digital (Poisson) counting | A13, 2 | A15, B3, P17 |
| Localisation of a single emitter | A13, 8 | A16, P19 |
| Projection-slice theorem in use | A14, 3 | A18 |
| Half-map test of resolution | A14, 6 | B7 |
| Predictive value of a test | A15, 8 | A10, F3, B13 |
| Lateral flow and the hook effect | A15, 5 and 6 | B13, B22 |
| Spectral unmixing | A16, 13 | A9, F8 |
| Confidence levels for an identification | A17, 8 | A12, E15 |
| X-ray absorption edge and fine structure | A18, 5 and 6 | I4, T7, M13 |
| Radiation dose and beam damage | A8, 13; A18, 13 for X-rays | A6, A14 |

## Proposed changes

None open. Two proposals are in the catalogue now: A12 requires F8 Chemometrics and Experimental Design, and A18 names physics3:E5 Classical Electrodynamics.
