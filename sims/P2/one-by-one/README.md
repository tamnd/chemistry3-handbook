# one-by-one

The vitamin C clock with single molecules, for the chapter on rates of P2 (docs/plan/roadmap/P-physical.md). The same two reactions run in two ways: as smooth rate equations, for a glass with very many molecules, and as random events, for a box with 5 to 1280 molecules of vitamin C.

The model has two steps, as in Kerr, Thomson and Smith (2019, doi 10.1098/rsos.181367):

- slow: 2 I- -> I2, with the rate k0 [I-]^2. The peroxide makes the iodine. It is in large excess, so it is part of k0.
- fast: I2 + C -> 2 I- + D, with the rate k1 [I2][C]. C is vitamin C and D is dehydroascorbic acid.

While vitamin C is left, it takes each new molecule of iodine, and the liquid stays clear. Then the iodine stays, and the starch turns blue. The clock switches when there is as much iodine as vitamin C. When the fast step has no delay, that moment is c0/(k0 m0^2), where c0 is the vitamin C at the start and m0 is all the iodine atoms.

The model has no starch, no triiodide, no change of temperature and no peroxide that runs out. It does not say where the molecules are: each pair can meet at each moment, as in a stirred liquid. The paper says that k1 is much larger than k0 but gives no value. The ratio 10000 is a choice of this program.

The solver for the curve is `sims/chem/kin.Solve` (Radau IIA, order 5) and the random events are `sims/chem/kin.Counts` (the direct method of Gillespie).

## Run

```sh
cd sims
go run ./P2/one-by-one -out P2/one-by-one/out
go run ./P2/one-by-one -n 100 -seed 7 -out /tmp/one-by-one
```

Flags: `-c0` (vitamin C at the start, 3.263 mmol/L), `-m0` (iodine atoms, 6.8718 mmol/L), `-k0` (0.57 L/(mol s)), `-ratio` (k1/k0, 10000), `-n` (molecules of vitamin C in the box, 20), `-runs` (runs for each line of `spread.csv`, 2000), `-end` (300 s), `-seed` (2019) and `-out` (the output folder). The start values are the third row of Table 1 of the paper with its fitted k0.

## Output

- `curve.csv`: the time in s, and the iodide, the iodine and the vitamin C in mmol/L from the rate equations.
- `boxes.csv`: five boxes, each with its own random numbers: the molecules of iodine and of vitamin C at the same times.
- `spread.csv`: for 5, 20, 80, 320 and 1280 molecules of vitamin C, the mean time of the switch with its standard error, the standard deviation, and the exact mean and standard deviation for a fast step with no delay.
- `summary.json`: the parameters, the time of the switch and the formula.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Values

The smooth clock switches at 121.65 s and the formula gives 121.23 s. In the paper this mixture took 116.86 s and 122.34 s. With 20 molecules of vitamin C the switch of one box comes at 125 s with a spread of 28 s; with 1280 the spread is 3.4 s. The spread falls as one over the square root of the number of molecules.

## Tests

- The switch of the curve comes closer to c0/(k0 m0^2) with each larger k1/k0, and is within 1 percent of it from 10000 up (the values: 0.34 percent at 10000 and 0.04 percent at 100000).
- The curve keeps the iodine atoms and the vitamin C to 1e-11 mmol/L. Before the switch the iodine has its steady value k0 [I-]^2/(k1 [C]) to 1 percent, and after it 1/[I-] rises by 2 k0 each second, as the slow step alone gives.
- The slow steps of a box come one after the other, so with a fast step that has no delay the time of the switch is a sum of n exponential times. The mean and the variance of 4000 runs meet the exact ones within four standard errors, for 1, 5, 20 and 80 molecules.
- The mean of many boxes comes closer to the curve as the boxes grow, and is within 0.03 mmol/L of it at 1000 molecules.
- `out/` is what the program writes now, byte for byte, and bad flags give an error.

The figure `interactive/clock-one-by-one` runs the same model in the page (`sims/web/P2`).
