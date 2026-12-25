# Citation

National Institute of Standards and Technology, *Computational Chemistry Comparison and Benchmark Database*, NIST Standard Reference Database 101, Release 22, edited by R. D. Johnson III, May 2022, <https://doi.org/10.18434/T47C7Z>. The page of chloromethane was read on 2026-12-24. The book reference is `cccbdbchloromethane2022` in `refs/`.

The database takes the values from the literature and names its source on the page.

## Files

| File | What it holds |
| --- | --- |
| `extract/bands.csv` | `molecule`: the formula. `group`: its point group. `row`: the row of the character table that the database gives. `wavenumber_cm-1`: the measured wavenumber in cm⁻¹. `motion`: the short name of the motion on the page |

## How the numbers were taken

The list was typed. `fetch.py` then read the saved page and compared: all six rows, numbers and names agree. `fetch.py --check` compares the list with the count of Chapter 12 of Volume F7, without the network.

## Uncertainty

- The database gives no error for these values. They have no decimals.
- The names of the motions are short names. Vibrations of the same row share their motions, so no name holds for one motion without a part of the others.
- The values hold for the molecule in a gas.
