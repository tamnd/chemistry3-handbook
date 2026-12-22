# sticky-balls

At which temperature do the size and the pull of argon atoms cancel? The program is for Chapters 13 and 14 of P1 (docs/plan/volumes/P1.md, 5.13 and 5.14). `gas-box` has balls with a size and no pull. Here the atoms have both, from the valley of Section 14.2:

    E(r) = ε [(r0/r)^12 - 2 (r0/r)^6],   ε = 1.19 kJ/mol, r0 = 376 pm for argon

The moving figure `sticky-balls` runs the model in the page.

The atoms are in a cube that repeats itself on all sides, so there is no wall. In each round every atom may make one step at random. A step to a lower energy always counts, a step uphill by E only in the part e^(-E/RT) of the cases (Metropolis). After many rounds the places are those of a gas at the temperature T. The pressure comes from the forces between the atoms, not from hits on a wall:

    pV/RT = 1 + the mean over all pairs of -r dE/dr, over 3 N RT

The first term of E gives the pushes, which lift the pressure, and the second one the pulls, which lower it. The table has both parts. They are the parts of the forces of this formula. They are not the b and the a of van der Waals, although they play the same roles.

In a thin gas only pairs count, and then the number is exact: 1 + B(T)/V, with the second virial coefficient B as one integral. The last column has it. B is zero where pushes and pulls cancel, at RT = 3.418 ε. The last line of the output gives this temperature.

What it leaves out: the valley of the formula is not quite the valley of argon. It has the right depth and place, but its walls are not the measured ones, and three atoms together do not pull like three pairs. So the program says 489 K, and measured argon has its zero near 406 K. A valley of 0.990 kJ/mol at 381.5 pm, which we fitted to measured argon at 300 and 500 K and 1 bar, gives argon from 200 to 700 K. The atoms move by the rules of Newton in nature and by chance here; the mean pressure is the same.

## Run

```sh
cd sims
go run ./P1/sticky-balls
go run ./P1/sticky-balls -room 2
go run ./P1/sticky-balls -room 0.1
go run ./P1/sticky-balls -depth 0.990 -bottom 381.5
go run ./P1/sticky-balls -kelvin 300 -room 0.23835 -depth 0.990 -bottom 381.5
go run ./P1/sticky-balls -out /tmp/argon
```

Flags: `-depth` (kJ/mol) and `-bottom` (pm) of the valley, `-room` (L for a mole), `-kelvin` (up to 20 temperatures with commas), `-atoms`, `-rounds`, `-seed` and `-out` (the output folder).

With `-out` it writes `pressure.csv`: temperature, the pressure of the law and of the box, pV/RT with its error, the two parts, the value from pairs alone, and the energy for each mole of atoms.

The error behind +- is that of chance, from 20 parts of the run. Pairs beyond 1005 pm (3 times the distance at which E is zero), or beyond half of the box, count as an even crowd. Below about 190 K and with little room the atoms want to be a liquid and a vapour side by side. The box is too small for that, and the numbers there mean little.

## Tests

- B and its two parts against the exact series with the gamma function, and its zero at 3.417928 ε.
- 30 atoms at given places: the energy and the virial of the NIST Standard Reference Simulation Website (Lennard-Jones, cuboid cell, configuration 4) to all printed digits, for two cuts. The places are in `model/testdata`.
- Vapour and liquid at 0.85 and 1.1 ε: pressure and energy against the coexistence table of the same website. The page lets the number of atoms change, and here it is fixed at 256. In the denser vapour that alters the energy by 1 to 2 percent, and the test allows for that.
- The same vapour as the page has it: boxes with 0 to 74 atoms in its small cube, each with the weight that follows from the work to put one more atom in.
- Two atoms in a box against a sum over all places.
- Measured argon from the equation of state in the NIST Chemistry WebBook: at 1 bar from 200 to 700 K, and at 100 bar at 300, 400 and 600 K, with the fitted valley.
- The sums that the game keeps against a new count of all pairs.
