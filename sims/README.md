# Simulations

The simulations of Chemistry 3.0 are Go programs in this module, `github.com/tamnd/chemistry3-handbook/sims` (docs/plan/42-figures-and-code.md and 45-architecture.md). Each one is in `sims/<code>/<name>/` and has:

- `main.go`, a command that writes the data for the figures of the PDF (CSV and JSON) into an output folder;
- the model and the integrator, in the same package, or in `sims/<code>/<name>/model/` when a moving figure of the site runs it (below);
- a test file that checks the program against a known result: a conserved quantity (mass, charge, energy) to a stated tolerance, an exact solution, or a published number;
- a short `README.md`: what the program models, how to run it, what it writes and what the tests check.

The code uses the standard library and, when a program needs it, gonum. Run the checks from the root of the handbook:

```sh
cd sims
gofmt -l .
go vet ./...
go test ./...
```

`scripts/ci.sh` runs the same steps. A chapter names a simulation in a `simulation` block with `sim=<name>` (docs/content-format.md), and `chb check` (K003) checks that `sims/<code>/<name>/` has `main.go`, a test and a `README.md`. A figure program reads the output with `ph.read_table(path)` of the drawing kit of chb (docs/figures.md). Commit the output that a figure reads, and run the command again when the program changes, because the cache of the figures does not follow the data files.

When a simulation is merged, it gets a row in this table.

| Simulation | Chapter | Method | The tests check |
| --- | --- | --- | --- |
| `P1/battery-mole` | P1, counting | the Avogadro constant from a battery, a clock and a tube of hydrogen, in 10,000 virtual kitchens; its readings are simulated | the constant with no error, the vapour pressure of the table, the spread against the error budget, the shift when the vapour is forgotten |
| `P1/gas-box` | P1, gases | hard discs in a flat box with four walls, from hit to hit; one wall counts the hits and their push | the law of a gas within 1 percent for small discs, the theory of hard discs for large ones, the energy, the law of Maxwell and Boltzmann in two dimensions |
| `P1/alpha-scatter` | P1, what is inside? | alpha particles in the field of gold atoms, step by step, with the positive charge in a point or in a ball | Rutherford's table of 1911, the energy along a path, the counts against his formula, the formulas for a ball |
| `P1/isotope-pattern` | P1, what is inside? | the mass spectrum of a molecule from its formula and the isotopes of 23 elements, by exact convolution | the peaks of Cl2, a list of every choice of isotopes, the sum of the shares, the standard atomic weights |
| `P1/salt-sum` | P1, give, share or pool | the pull of all other ions on one ion of a crystal, added up in neutral cubes with cut outer ions and in balls; rock salt and the pattern of caesium chloride | the first cubes by hand, the endless crystal by the method of Ewald and by a fast series, the energy of salt |
| `P1/electron-pairs` | P1, shapes | points on a sphere that push each other with 1/r and move downhill until they rest; the first one can push harder | the energies of 2 to 6 points from the regular shapes, the icosahedron, 109.471 degrees, one strong point against a search over one angle |
| `P1/random-walk` | P1, who has seen an atom? | steps by coin on a line, and a column of heavy grains above a floor by the rule of Metropolis | the mean square against the number of steps within 2 percent, the binomial law, the column and its half height against the formula |
| `P1/hydrogen-orbitals` | P1, an electron is not a planet | the wave equation of one electron in the distance r, by the method of Numerov, and dots drawn from the density | −13.598 eV and the peak at 52.9 pm, the energies, mean distances and nodes up to n = 6, the order of the method, the levels of a spring |
| `P1/sticky-balls` | P1, gases and the pull between molecules | argon atoms that push and pull each other in a box, by chance (Metropolis): what the pushes add to pV/RT and what the pulls take away | the exact second virial coefficient and its zero, 30 atoms and the liquid and vapour of the NIST Lennard-Jones pages, measured argon at 1 and 100 bar with a fitted valley |
| `P1/shells` | P1, pull and shield | the clouds of all electrons of an atom or ion up to krypton, each in the pull of the nucleus and the mean push of the others (Kohn and Sham), and the price of an electron as a difference of two energies | the energies and levels of 18 atoms and ions from NIST to 2 millionths of a hartree, one electron alone, the measured first prices from H to Ca within 5 percent, the step at oxygen with and without spin |
| `P2/balance` | P2, equations; F1, balancing as algebra | a chemical equation as a linear system in whole numbers: the table, the row operations and the free numbers | 24 known equations and 505 flames, lists with two free numbers and with none, 2000 random tables |
| `P2/one-by-one` | P2, rates | the vitamin C clock as rate equations and as random events in a small box | the formula of the switch, the exact mean and variance of the switch time, the mean of many boxes against the curve |
| `P2/collide` | P2, rates | hard discs in a flat box, from hit to hit, that react when they meet with enough energy | energy and momentum, the law of Maxwell and Boltzmann, the number of hits, the orders, and Ea from the slope of ln k |
| `P2/vitamin-c-clock` | P2, rates | the vitamin C clock with peroxide, temperature and two laws for the slow step, and the plan of the home lab on paper; its readings are simulated | the formulas of two papers, the constant of the paper of 2019 from its nine mixtures, conservation, the analysis of the plan, the limits of the materials |
| `P2/arrhenius-1921` | P2, rates | fits of a line to the readings of Daniels and Johnston from 1921: the order, k at each temperature and Ea with its error | the values and the averages of the paper, k at 0 °C from the other five temperatures, made-up data with a known answer |
| `P2/two-blocks` | P2, why | two solids that share packets of energy: at each step a packet moves between two places taken at random | the numbers of ways by listing every arrangement, the number of packets, the split of many runs against the exact shares (chi^2), each arrangement as often as any other |
| `P2/coffee-cup` | P2, heat | the temperature in a cup with a reaction and a leak, by steps of the fourth order (Runge and Kutta), and the line drawn back to the time of mixing; its readings are simulated | the rise with no loss, energy in the cup and in the room to 1 in 10^6, the exact solution, the enthalpy from the line within 2 percent for a fast reaction |
| `P2/run-down` | P2, who takes the electron | a cell of two metals runs through a resistor until it is flat: the Nernst equation with steps of the fourth order (Runge and Kutta); its curve is simulated | Q = K and a voltage of zero at the end, the charge in the wire against the metal in the solution, the time against an integral over the charge, the order of the method |
| `P2/ph-solver` | P2, acids and bases | the pH and all species of any mix of weak acids, weak bases and strong ions, by halving the balance of the charges, with or without activities | known pH values, the cubic of one weak acid, the balance of 400 random mixes to 1e-15 mol/L, a phosphate mixture that the NBS measured |
| `P2/both-ways` | P2, how far | molecules that change from A to B and back, one by one, by the direct method of Gillespie; its output is simulated | the ratio kf/kb and the variance of the binomial law within four standard errors, as many changes one way as the other at rest |
| `P2/mixture` | P2, how far | the mixture at which reactions stop, from K and the amounts at the start, by bisection on the extent (`chem/eq`) | the part of N2O4 that splits to 1 part in 10⁹ from both sides, HI and ammonia against formulas, two reactions, a solid |
| `P2/busy-enzymes` | P2, the way over the hill | single enzymes that bind, let go and convert at random, by the direct method of Gillespie, and a reaction that can go back; its output is simulated | the saturation formula within 3 percent, the same end with and without enzymes for three values of K, the rate equations |
| `P2/titrate` | P2, the mixture that refuses to change | a base that runs into a mixture of acids: the pH from `ph-solver`, the buffer capacity, the steps and the indicator | pH = pKa half way, the capacity from the formula and from the slope to 1 part in 10⁴, the same pH from `chem/eq` |
| `P2/blood` | P2, the mixture that refuses to change | strong acid in a closed bottle and in blood that keeps its CO2: the pH and the buffer capacity from the balance of the charges | the numbers of the section, the short formulas, charge and carbon balance, the capacity against the slope of the curve |
| `P2/painted-ions` | P2, when does a stone dissolve | marked ions that go from a full solution into the outer layer of a crystal, taken at random, and the size of the layer from the marks that are left | the exact mean and scatter, the whole law for small borders, 4000 games against it, no ion lost |
| `P2/cave-drip` | P2, when does a stone dissolve | water that takes up CO2, dissolves limestone and leaves a part of it in a cave: the balance of the charges by bisection in pH | a published table of pH and calcium, the same mixture from `chem/eq`, charge and carbon balance |
| `P2/rust-drop` | P2, rust, silver and aluminium | a drop of salt water on iron: oxygen in radius and height, the voltage along the metal, two ions and the rust, with implicit steps | the Bessel function below a tight cover, the exact long drop and film, balances of current, iron and ions |
| `P2/glass-of-sea` | P2, one glass of sea water | the pH and all forms of the carbon in sea water from two measured numbers, by bisection | the check values of the guide, 339 cruises near Hawaii, 400 random waters |
| `F2/crystallize` | F2, solids from liquids | a solid with some dirt that is crystallized from hot water again and again: the yield and the dirt that is left | the numbers of the chapter, the books of 2000 random rounds, the tables of Seidell |
| `F2/hood` | F2, eyes, hands and air | molecules of a vapour that leave a ventilated box, well mixed or with a slow corner; no advice for a real spill | 1/e after one air change, the table of the section, small steps of the two balances, 100000 molecules for each of three boxes |
| `F2/pour` | F2, weighing and volume | ten pours with a tool that leans and a hand that slips, a thousand times: the scatter of the mean, and how often a test finds the fault of the tool | the numbers of the chapter for 1, 4, 10 and 100 pours and for ten strokes, the law of Student, 20000 tests for each of five cases |
| `F3/fitline` | F3, a line through points | one true line with new errors day after day: the crowd of best slopes, and how often u_B holds the true one | the points of the section by hand, 20000 days for each of four sets of places, and the certified line of the NIST set Norris when its file is at hand |
| `F3/scatter` | F3, scatter | many people with N readings each: the scatter of their means and how often their intervals hold the true value, with or without a push that the readings share | the law of Student and the table of t95, the coins of the section, 20000 people for each of seven cases |
| `F3/spread-of-s` | F3, scatter | many small samples from one bell and the standard deviation of each, beside the exact law | Table E.1 of the guide to uncertainty for 2 to 50 readings, the shares of the section, 40000 samples against the law |

## Shared packages

The packages in `sims/chem/` are for all the volumes. Use them before you write your own.

| Package | What it gives | The tests check |
| --- | --- | --- |
| `chem/kin` | A network of reactions from lines such as `2 A + B -> C`. `Solve` follows the rate equations with a stiff solver (Radau IIA, order 5). `NewCounts` follows single molecules with the direct method of Gillespie. | seven networks with an exact solution, the order of the method, the problem of Robertson; the mean, the variance and the whole law of the counts for five networks |
| `chem/discs` | A crowd of equal hard discs, from hit to hit, in a box that wraps around or in a box with four walls. `Next` gives each hit: the energy along the line of centres of two discs, or the push on a wall. | one hit by hand, the next hit against a search over all pairs, energy and momentum, the speeds |
| `chem/eq` | The mixture at which reactions stop, from their constants K: bisection on the extent, for gases at a fixed pressure or volume, solutes and pure solids. Several reactions go in turn, with steps of Newton for all together. For the pH of a solution use the model of `P2/ph-solver`. | formulas for one and two reactions, a solid that is used up, 3000 random mixes with Qr = K and the lowest Gibbs energy |
| `chem/stat` | Random numbers with a seed, the mean and its error, a weighted fit of a line, chi^2. | known answers |
| `chem/out` | CSV and JSON files, with the command that wrote them in the first line. | the text of the files |

In `chem/kin` a rate counts events: for `2 A -> B` with the constant k the rate is k[A]^2, and A falls by 2k[A]^2. Say this in the text when a source counts in the other way. Give a program its seed as a flag, and use one run number for each run, so that each run can be made again.

The compiler of Go may join a product and a sum into one step on some processors, and the last digit then differs. Write `float64(x*y) + z` where a model is chaotic, or round the output, so that the committed files are the same on each machine.

## WebAssembly

A moving figure of the site can run a simulation in the page (docs/plan/42-figures-and-code.md). The model of that simulation is a package of its own, `sims/<code>/<name>/model/`, with the tests of the model, and `main.go` is a thin command over it. `sims/web/<code>/` is the bundle of a volume: a command for GOOS=js GOARCH=wasm that puts one object for each simulation on `globalThis.chbSim`, with no fmt and no encoding/json. Its test builds the bundle as the site builds it, runs it in Node and checks each function against the model run natively, to 1e-12; the test is skipped with no `node` on PATH. The bundles are build output: chb builds them for the site, and git does not keep `*.wasm`.

A moving figure names its bundle with `sim: <code>` in its `figure.yaml`, and `chb check` runs the checks of the figure on the bundle in Node (docs/figures.md of chemistry3-agent).
