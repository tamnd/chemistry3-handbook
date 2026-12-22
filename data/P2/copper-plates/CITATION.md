# Citation

**Simulated.** Nobody weighed these plates. `fetch.py` makes the masses with the random numbers of Python, described at <https://docs.python.org/3/library/random.html>. Cite the set as "simulated readings, Chemistry 3.0, data set copper-plates". Do not use it as evidence about a real bath.

We looked at one open paper with real masses, and they were too coarse for this lab. We have not made a full search. A class that has done `lab:cor-copper-plates` can replace this set with its own numbers.

## What it is

Five runs with two copper plates in a bath of copper sulfate, for the supervised lab `lab:cor-copper-plates` in Chapter 12 of P2. `extract/runs.csv` has what the ammeter shows, the time, the gain of the cathode and the loss of the anode.

What the program puts in:

| Quantity | Value |
| --- | --- |
| Law | Faraday's law with 96,485.33212 C/mol, two electrons for each atom and 63.546 g/mol |
| Current that flows | 1.02 times what the ammeter shows |
| Standard deviation of one weighing | 1.0 mg; each mass is the difference of two, rounded to 1 mg |
| Run 4 | a flake of 13 mg falls off the cathode |

The currents and the times are chosen. So is the note in the table of the book, which is not in the file.

## The seed

The seed is 12. We selected it: of the seeds 0 to 19 it shows the error of the ammeter most clearly. With it the nine good masses give a Faraday constant 7.2 standard errors below the fixed value. The other seeds give between 1.7 and 6.9. The scatter of the set is therefore not a fair sample of the program.

## Uncertainty

The nine good masses give 94,330 ± 300 C/mol, and all ten give 96,240 ± 1,310 C/mol. The program leaves out that copper dissolves a little in acid with air, that some current can make hydrogen, and that a plate can keep some water. The lab names the first of these.
