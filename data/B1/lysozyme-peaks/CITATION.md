# Citation

**Simulated.** No instrument measured these six peaks. `fetch.py` computes them from the real sequence of the lysozyme of the hen, entry P00698 of UniProt, <https://rest.uniprot.org/uniprotkb/P00698.txt>, and gives each peak a small random error with a fixed seed. The reference of the book is `uniprotlysozyme2026`. Cite the set as "simulated numbers, Chemistry 3.0, data set lysozyme-peaks". Do not use it as evidence about an instrument.

## Files

| File | What is in it |
| --- | --- |
| `extract/peaks.csv` | the name of each peak, its place m/z and its height, for the lab `lab:wgh-lysozyme-peaks` in Chapter 13 of B1 |
| `fetch.py` | the sequence, the mean masses of the atoms, the seed, and the check of the numbers of the lab |

## Uncertainty

The error of a place has a spread of 0.04, chosen by us as that of a good instrument for whole proteins. The heights follow one smooth hill and have no scatter. The six masses have the mean 14,304.87 and the spread 0.43. The mass from the sequence with four closed bridges is 14,305.12.
