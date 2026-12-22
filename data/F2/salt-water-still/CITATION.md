# Citation

**Simulated.** Nobody boiled this flask. `fetch.py` makes the temperatures with the random numbers of Python, described at <https://docs.python.org/3/library/random.html>. Cite the set as "simulated readings, Chemistry 3.0, data set salt-water-still". Do not use it as evidence about a real still.

A laboratory that has done `lab:dis-coloured-water` can replace this set with its own numbers.

## What it is

A flask with 10.0 g of sodium chloride in 190.0 g of water is distilled until 140 g have come over, for the supervised lab `lab:dis-coloured-water` in Chapter 8 of F2. `extract/temperatures.csv` has the grams in the receivers and the temperatures of the liquid and of the vapour at the arm, in °C.

What the program puts in:

| Quantity | Value |
| --- | --- |
| Boiling point of water at the pressure of that day | 100.0 °C |
| What one mole of particles in 1 kg of water adds | 0.513 K |
| Particles from one unit of salt | 2, times 0.95 because the ions pull at each other |
| One reading | a standard deviation of 0.05 K, then rounded to 0.1 °C |

## The seed

The seed is 1. The seeds 2 and 3 give the same picture: the liquid climbs, and the arm stands still.

## Uncertainty

The factor 0.95 changes a little with the strength of the salt water, and the program keeps it the same. So the last readings can be wrong by some tenths of a degree. The program leaves out drops that jump over, a change of the pressure during the day, and vapour that is hotter than its liquid.
