# gas-box

A crowd of balls in a box with a piston, and a counter for the hits, for the chapter on gases of P1 (docs/plan/volumes/P1.md, Chapter 13). Nobody writes a law of a gas into this program. It has only straight flight and elastic hits, and the laws come out of the count.

The gas is made up:

- The balls are equal hard discs with the mass of a nitrogen molecule, 28.014 u, and the radius 0.1 nm. This is less than the size of a molecule, so that the crowd is close to an ideal gas.
- The walls are smooth. A ball leaves a wall with the same speed, and the energy of the crowd stays the same.
- The balls fly in the plane of the box only. The box is a slice of a gas, 3.45 nm deep. In a flat box the law is p A = N k_B T with a push on each unit of length, and with the depth of the slice this is p V = N k_B T.
- The push on a wall needs only the motion at right angles to that wall. So the number of hits, the push of a hit and the pressure are those of a gas in space. The speeds are not: they follow the law of Maxwell and Boltzmann in two dimensions.

The motion is that of `sims/chem/discs`, from one hit to the next, with no time step. The start gives all balls one speed in random directions, and each ball meets others 20 times before the clock starts.

The units are nm, ps and u. In them 1 u nm^2/ps^2 is 1 kJ/mol, and a push of 1 u nm/ps is 1.66054e-24 N s.

## Run

```sh
cd sims
go run ./P1/gas-box -out P1/gas-box/out
go run ./P1/gas-box -radius 0.2 -seed 7 -out /tmp/gas-box
```

Flags: `-ps` (the time of each run that measures, 20000 ps), `-radius` (0.1 nm), `-mass` (28.014 u), `-seed` (1662) and `-out` (the output folder).

## Output

The small box has 40 balls and is 24 nm long and 20 nm high, at 300 K. The runs that measure have a box ten times as high with 400 balls, and the counts are for the wall of the small box.

- `walls.csv`: the hits in 1 ns, the mean push of a hit and the pressure, each with its error, beside the law and the factor for the size of the balls. The kind is 0 for seven lengths at 300 K, 1 for five temperatures in one box, and 2 for five temperatures with the length that keeps the pressure.
- `sizes.csv`: the pressure over that of the law for radii from 0.05 to 1 nm, and the theory.
- `times.csv`: the pressure of the small box, 40 readings each of 10 ps, 100 ps, 1 ns and 10 ns.
- `speeds.csv`: the part of the balls in each step of the speed at 200, 300 and 1000 K, and the law.
- `tail.csv`: the part of the balls with more than some energies at 298.15 and 308.15 K, and exp(-E/RT).
- `summary.json`: the parameters.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Values

At 300 K the wall of the small box gets 200 hits in 1 ns, and the mean push is 21.0 u nm/ps. In half the length there are 410 hits with the same push. At 600 K and the same pressure there are 142 hits, and the mean push is 29.6 u nm/ps, 1.41 times as large.

The pressure is above the law because the balls have a size. The theory of hard discs (Henderson 1975, doi 10.1080/00268977500102511) and the strip at each wall where no centre can be give the factor 1.014 for the small box. At a radius of 1 nm the pressure is twice that of the law.

## Tests

- The pressure meets the law within 1 percent at three temperatures and three volumes, when the balls cover less than 0.1 percent of the box.
- For larger balls the pressure meets the theory of hard discs.
- The number of hits and the mean push meet the formulas for a gas in space, N/L sqrt(RT/(2 pi m)) and sqrt(2 pi m R T). At one pressure a gas that is twice as hot has 1/sqrt(2) of the hits, and each is sqrt(2) as strong.
- The speeds meet the law of Maxwell and Boltzmann in two dimensions (chi^2), and the part with more than 5 kJ/mol meets exp(-E/RT).
- `out/` is what the program writes now, byte for byte, and bad flags give an error.
- One hit, the order of the hits and the energy have their tests in `sims/chem/discs`.
