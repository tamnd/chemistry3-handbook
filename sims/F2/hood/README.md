# hood

How does a vapour leave a ventilated box, once nothing more evaporates? The program is for Section 3.3 of F2 (docs/plan/volumes/F2.md, Chapter 3). It follows the molecules one after the other and compares the part that is left with the exact curve.

**The program gives no advice for a real spill.** It does not know the substance, the puddle, the heat, the fan or the people. It says nothing about when a room is safe or when somebody may go back into it. After a real spill people leave, and those who are trained for it decide.

The molecules are simulated, with a seed. No measurement is in them.

The box has A air changes in an hour: in one hour as much fresh air comes in as the box holds A times. In a well mixed box each molecule has the same chance to leave in each moment, and the part that is left is

    c/c0 = exp(-A t),

so 1/e after the time 1/A of one air change.

With `-corner f` the part f of the box is a corner, for example the space behind a cupboard. The fan draws only from the rest. The corner changes its own air with the rest k times in an hour (`-slow k`). The two concentrations, x in the rest and y in the corner, follow

    (1 - f) dx/dt = -A x + k f (y - x),    dy/dt = k (x - y),

and the exact curve is a sum of two falling exponentials.

What it leaves out: the puddle, which has far more vapour over it than the mean of the room; the weight of the vapour and the draughts; vapour that sticks to walls and clothes. A real room is not two well mixed parts, and the numbers for the corner are chosen, not measured.

## Run

```sh
cd sims
go run ./F2/hood
go run ./F2/hood -n 20
go run ./F2/hood -corner 0.1 -slow 1 -out /tmp/hood
```

Flags: `-changes` (A, 0.1 to 1000), `-n` (1 to 1000000 molecules), `-corner` (0 to 0.9), `-slow` (0.001 to 1000), `-seed` and `-out` (the output folder).

The command prints the part that is left after 0 to 6 air changes, found and exact, and with a corner also the concentration there as a part of the first one. With `-out` it writes `left.csv` in steps of a tenth of an air change.

The error is that of counting. A part p of n molecules is uncertain by sqrt(p(1 - p)/n), so 0.015 for 0.37 of 1000 molecules.

## Tests

- 1/e after one air change, the table of `ex:eha-after-a-spill` for 6, 8 and 12 air changes, and the steps of one tenth in the section.
- The box with a corner against 200000 small steps of the two equations, for four boxes. What is left and what has gone to the fan add up to the start.
- A corner that changes its air very fast makes no difference.
- 100000 molecules for each of three boxes against the exact curve at five times, within four times the error of counting.
