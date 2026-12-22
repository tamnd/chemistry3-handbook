# Citation

**Invented.** Nobody did these four recrystallizations. `fetch.py` makes the masses, and we chose the melting ranges. The solubility of benzoic acid in the program is from the data set `solubility-curves` (Seidell 1919, <https://archive.org/details/2ndsolubilitieso00seiduoft>). Cite the set as "invented readings, Chemistry 3.0, data set benzoic-plates". Do not use it as evidence about real crystals.

## What it is

Four groups clean the same raw benzoic acid, for the supervised lab `lab:cry-benzoic` in Chapter 7 of F2. `extract/plates.csv` has the mass on each plate on the first and on the third day, in percent of the raw solid, and the temperatures at which the melting begins and ends. The first row is the raw solid. An empty place means that nobody weighed.

What the program puts in:

| Quantity | Value |
| --- | --- |
| Raw solid | 90 percent benzoic acid, and 10 percent of a dirt that dissolves well in water |
| Lost on the way | 3 percent of the raw solid in each group |
| Group B | four times the water of the others |
| Group C | goes straight into ice, and half of the dirt is shut in the crystals |
| Group D | weighed wet |

## Uncertainty

The set has no scatter. A real class would find masses that differ by some percent between two equal groups. The melting ranges are the least certain part: we chose them so that more dirt begins to melt earlier.
