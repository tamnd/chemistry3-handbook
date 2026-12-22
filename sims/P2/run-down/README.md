# run-down

A cell of two metals runs through a resistor until it is flat (P2, Chapter 11, Section 11.6). **All its output is simulated. Nobody built this cell.**

On the left a metal gives electrons and goes into the solution as ions. On the right ions of a second metal take the electrons and settle on the strip. The voltage follows the Nernst equation,

E = E° - (RT/zF) ln Qr,

and the current is I = E/R, with one resistance R for the whole circuit. The charge that has passed changes the two concentrations. The three rates (the charge, the ion on the left, the logarithm of the ion on the right) are integrated with the Runge-Kutta method of order four. The logarithm is there because the last ions fall through 37 powers of ten. A step is 1/50 of the time in which the fastest thing changes by a factor of e, so it gets shorter and shorter near the end. The run stops when the voltage is under 1e-10 V.

The standard potentials come from the Gibbs energies of formation in `thermo/nbs270.yaml`.

## What is left out

- The strips never run out of metal, and the volumes do not change.
- Each solution is stirred: the concentration at the metal is that of the beaker. In a real cell the ions near the metal run low first, and the voltage drops earlier.
- A concentration stands for an activity. At 1 mol/L this is an error of some tens of millivolts.
- The bridge brings no ions that react, and no copper ion wanders to the zinc.
- Below about 1e-20 mol/L there is no ion left in the beaker. The concentration there is a number of the formula and not of the solution.

## Run

```sh
cd sims
go run ./P2/run-down -out P2/run-down/out
go run ./P2/run-down -left Cu -right Ag -cl 0.1 -cr 0.5 -r 50 -out /tmp/silver
```

Flags: `-left` and `-right` (Mg, Al, Zn, Fe, Pb, Cu or Ag; Zn and Cu), `-cl` and `-cr` (the ions at the start in mol/L; 1 and 1), `-vl` and `-vr` (the volumes in mL; 50 and 50), `-r` (all the resistance in ohm; 110, the lamp of Section 11.3), `-t` (25 °C), `-cut` (a voltage in V; the program says when the cell falls below it; 0.9) and `-out` (the output folder).

## Output

- `curve.csv`: the time in h, the charge in C, the voltage in V, the current in mA, the two concentrations in mol/L and log Qr. There is a row for each 200th of the charge and for each 10 mV.
- `summary.json`: the parameters, E° and log K, and the end: the time, the charge, the concentrations and log Qr.

The first line of the CSV file says `simulated by` and the command. `out/` has the output of the first command above.

## Values

The cell of zinc and copper starts with 1.1015 V and 10.0 mA. It is flat after 272 h, or 11.3 days, and 9649 C. When 99 percent of the copper ions are gone, it still has 1.034 V. It falls below 0.9 V only when 3e-7 mol/L are left.

## Tests

- At the end Qr = K to 1e-7 in the logarithm and E = 0 to 1e-9 V, for five cells with one, two and three electrons for each ion.
- The charge in the wire is F times the electrons of the metal that went into the solution, to 1e-10, and of the metal that came out, to 1e-6.
- A cell with copper on both sides stops when both concentrations are the same.
- The time until half of the ions are gone agrees to 1e-8 with an integral over the charge that knows nothing of the steps.
- Half the step gives a sixteenth of the error.
- Twice the resistance doubles the time and leaves the charge as it is.
- The Gibbs energies are those of the table, `out/` is what the program writes now, and bad flags give an error.
