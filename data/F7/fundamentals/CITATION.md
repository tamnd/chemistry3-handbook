# Citation

National Institute of Standards and Technology, *Computational Chemistry Comparison and Benchmark Database*, NIST Standard Reference Database 101, Release 22, edited by R. D. Johnson III, May 2022, <https://doi.org/10.18434/T47C7Z>. The pages of twenty molecules were read on 2026-12-24. The book reference is `cccbdbfundamentals2022` in `refs/`.

The database collects the values from the literature, and each of its pages names the paper or the handbook for each value.

## Files

| File | What it holds |
| --- | --- |
| `extract/fundamentals.csv` | `molecule`: the formula. `group`: its point group. `row`: the row of the character table that the database gives. For the straight molecules S, P stand for the Greek letters Σ, Π, and g, u for the small letters of the page. `wavenumber_cm-1`: the measured wavenumber of the fundamental in cm⁻¹, without decimals, as on the page |
| `extract/strengths.csv` | The measured strength of the infrared bands of six molecules, `strength_km_mol-1`, in kilometres per mole: the light that the gas takes, added over the whole band. For water, ammonia, methane, CO₂, N₂O and HCl |

## How the numbers were taken

The list was typed. `fetch.py` then read the twenty saved pages and compared: all 118 rows and numbers agree, and so do the 15 strengths. `fetch.py --check` compares each list with the count of Chapters 8 and 9 of Volume F7, without the network.

## Uncertainty

- The database gives no error for the wavenumbers. They have no decimals. For some strengths it gives an uncertainty: 0.8, 6.0, 0.7 and 0.5 for ammonia in the order of its page, 18.5, 2.9 and 0.4 for N₂O, 3.0 for HCl, 2.1 and 1.0 for methane.
- The 1333 cm⁻¹ of CO₂ is a value that was computed from two measured lines, because two vibrations share the place (Volume F1, Chapter 9).
- The values hold for the molecules in a gas.
