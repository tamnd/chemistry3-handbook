# Citation

**Simulated.** Nobody made these solutions. `fetch.py` makes the masses with the random numbers of Python, described at <https://docs.python.org/3/library/random.html>. Cite the set as "simulated readings, Chemistry 3.0, data set salt-standards". Do not use it as evidence about real glass or real hands.

A class that has done `lab:mak-standard` can replace this set with its own numbers.

## What it is

Six flasks of 250 mL with a solution of sodium chloride, all meant to have 1.000 mol/L, for the supervised lab `lab:mak-standard` in Chapter 5 of F2. `extract/weighings.csv` has the mass of salt in the notebook, and the masses of two portions of 25 mL, the first one from the top of the flask. The first row is water from the same pipette.

What the program puts in:

| Quantity | Value |
| --- | --- |
| Density of the solution at 20 °C | 1.0386 g/mL at 1.000 mol/L, and 0.0393 g/mL more for 1 mol/L more, from Table A-4 of Rogers and Pitzer (book reference `rogers1982`) |
| The pipette | delivers 24.985 mL on the average, with a standard deviation of 0.006 mL |
| Flask C | turned over only once: the first portion has 0.94 and the second one 1.03 of the mean strength |
| Flask D | 14.16 g of salt and not 14.61 g |
| Flask E | filled 3 mm over a ring in a neck of 15 mm |
| Flask F | 1 percent of the salt stayed in the beaker |

The slips and their sizes are chosen.

## The seed

The seed is 4. We looked at the seeds 1 to 8. Each of them shows the slips of flasks C and D, and in none of them can one tell flask E from a good one.

## Uncertainty

One concentration from one portion has a standard deviation of about 0.009 mol/L, from the two deliveries of the pipette. The program leaves out that a pipette can be wet, that the temperature can change, and that a person learns.
