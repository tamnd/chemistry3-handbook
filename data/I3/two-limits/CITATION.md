# Citation

No source for the runs: they are computed, and nobody measured them. `fetch.py` makes them from a rate law with chosen constants and adds small errors. Anybody can run the program again: <https://github.com/tamnd/chemistry3-handbook/blob/main/data/I3/two-limits/fetch.py>.

## Files

| File | What it holds |
| --- | --- |
| `extract/runs.csv` | two sets of six runs: the concentration of the partner L, the value of the rate law, the error that was added, and the value with the error. The set `lab` belongs to the data lab of Chapter 8 of I3, the set `problem` to an exercise of the same chapter |

## Uncertainty

- The constants are chosen for the lesson. In the set `lab` the ceiling is 10.0 × 10⁻⁴ s⁻¹, and half of it is reached at 0.20 mol/L. In the set `problem` it is 6.0 × 10⁻⁴ s⁻¹ and 0.050 mol/L. No complex has been found with these numbers.
- Each value has an error from a normal distribution with a spread of 3 percent. The chance numbers have a fixed start, so that the program gives the same file each time. The column `error_percent` lists the errors.
- Real runs have other faults too: a temperature that drifts, a partner that is used up, a side reaction. None of them is in this file.
- The program computes the constant twice, with the steady state and without it. The two values agree within 0.1 percent.
