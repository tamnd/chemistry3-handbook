# Citation

**Simulated.** Nobody measured these readings. `fetch.py` makes them with the random numbers of Python, described at <https://docs.python.org/3/library/random.html>. Cite the set as "simulated readings, Chemistry 3.0, data set vinegar-titration". Do not use it as evidence about a real vinegar.

We have not made a full search for real titres with an open licence. A class that has done `lab:sol-vinegar` can replace this set with its own numbers.

## What it is

Five titrations of diluted vinegar with sodium hydroxide, for the supervised lab `lab:sol-vinegar` in Chapter 2 of P2. `extract/readings.csv` has the start and the end of each one on the scale of the burette, in mL.

What the program puts in:

| Quantity | Value |
| --- | --- |
| Ethanoic acid in the bottle | 0.834 mol/L |
| Dilution | 10.00 mL to 100.0 mL, and 25.00 mL of this for each titration |
| Sodium hydroxide | 0.1000 mol/L, with no error |
| Standard deviation of one filling of the pipette | 0.03 mL |
| The end point | anywhere in one drop of 0.05 mL |
| Standard deviation of one reading | 0.02 mL, then rounded to 0.05 mL |

The start readings are chosen, not simulated. So are the trial titration and the note in the table of the book, which are not in the file.

## The seed

The seed is 1. It is the first number from 0 that gives one titre at least 0.10 mL from the middle one, with the other four within 0.05 mL of it. We selected it in this way because one task of the lab asks about a titre that lies apart. The scatter of the set is therefore not a fair sample of the program.

## Uncertainty

The program puts in only errors that change from one titration to the next. An error that is the same in all five, such as a wrong concentration of the sodium hydroxide or a wrong flask, is not in the readings. The lab asks the reader to add these.
