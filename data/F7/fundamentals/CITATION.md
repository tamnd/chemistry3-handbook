# Citation

National Institute of Standards and Technology, *Computational Chemistry Comparison and Benchmark Database*, NIST Standard Reference Database 101, Release 22, edited by R. D. Johnson III, May 2022, <https://doi.org/10.18434/T47C7Z>. The pages of twelve molecules were read on 2026-12-24. The book reference is `cccbdbfundamentals2022` in `refs/`.

The database collects the values from the literature, and each of its pages names the paper or the handbook for each value.

## Files

| File | What it holds |
| --- | --- |
| `extract/fundamentals.csv` | `molecule`: the formula. `group`: its point group. `row`: the row of the character table that the database gives. For the straight molecules S, P stand for the Greek letters Σ, Π, and g, u for the small letters of the page. `wavenumber_cm-1`: the measured wavenumber of the fundamental in cm⁻¹, without decimals, as on the page |

## How the numbers were taken

The list was typed. `fetch.py` then read the twelve saved pages and compared: all 64 rows and numbers agree. `fetch.py --check` compares each list with the count of Chapter 8 of Volume F7, without the network.

## Uncertainty

- The database gives no error for these values. They have no decimals.
- The 1333 cm⁻¹ of CO₂ is a value that was computed from two measured lines, because two vibrations share the place (Volume F1, Chapter 9).
- The values hold for the molecules in a gas.
