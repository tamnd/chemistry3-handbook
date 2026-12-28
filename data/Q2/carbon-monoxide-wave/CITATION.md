# Citation

- **The waves** are from the Computational Chemistry Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101, Release 22, May 2022, editor Russell D. Johnson III, <https://cccbdb.nist.gov/>. We asked the page "vibrational frequencies" for carbon monoxide on 28 December 2026.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/waves.csv` | The wave of carbon monoxide by HF, PBE, B3LYP and CCSD(T) in the set cc-pVTZ, in waves per centimetre |

## Uncertainty

- The waves are harmonic, without a scale factor, and rounded to one wave per centimetre. Each belongs to the bond length that the method found itself.
- They are computed numbers in one set of functions. A larger set moves them: with cc-pVQZ the source has 2427, 2130, 2214 and 2165.
- The program checks the distance of each wave from the two measured numbers of `data/Q1/diatomic-constants`.
