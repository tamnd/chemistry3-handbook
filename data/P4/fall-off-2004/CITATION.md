# Citation

R. Atkinson, D. L. Baulch, R. A. Cox, J. N. Crowley, R. F. Hampson, R. G. Hynes, M. E. Jenkin, M. J. Rossi and J. Troe, "Evaluated kinetic and photochemical data for atmospheric chemistry: Volume I - gas phase reactions of Ox, HOx, NOx and SOx species", *Atmospheric Chemistry and Physics* **4**, 1461-1738 (2004). doi:[10.5194/acp-4-1461-2004](https://doi.org/10.5194/acp-4-1461-2004).

H. C. Ramsperger and R. C. Tolman, "The Rate of Decomposition of Nitrogen Pentoxide at Very Low Pressures", *Proceedings of the National Academy of Sciences* **16** (1), 6-13 (1930). doi:[10.1073/pnas.16.1.6](https://doi.org/10.1073/pnas.16.1.6).

The book references are `atkinson2004` and `ramsperger1930` in `refs/`.

## What it is

`opening.csv` and `joining.csv` are not measurements. A group of the IUPAC compared the published measurements of each step and recommends a thin limit k0, a dense limit k-infinity and a broadening factor Fc. We took the opening of N2O5 for the lab of P4, Chapter 9, and eight joining steps for its text and its problems.

`runs-1930.csv` is one series of measurements: the seven runs of Table 3 of the paper of 1930 that were made without glass tubes in the flask. Nobody should repeat this work.

## Units and symbols

- A limit is A (T/300 K)^n exp(-B/T). For the opening k0 is in cm³ per molecule and second, and k-infinity is per second. For the joining k0 is in cm⁶ per molecule squared and second, and k-infinity is in cm³ per molecule and second.
- The partner M is nitrogen in all rows of the two files of 2004.
- `heat_kJ_per_mol` is the enthalpy change of the joining at 298 K, as the data sheet prints it.
- The pressures of 1930 are in millimetres of mercury. One of them is 133.322 Pa.
- `run` is our order, from high to low pressure. `run_in_paper` is the number that the authors gave.

## Files

| File | What it holds |
| --- | --- |
| `extract/opening.csv` | The three parameters of N2O5 + M |
| `extract/joining.csv` | Both limits at 300 K of eight steps that make one bond |
| `extract/runs-1930.csv` | Seven runs of the whole decay of N2O5 near 40 °C |

## Uncertainty

- `dlog10_298` is the uncertainty of the logarithm (base 10) of the limit at 298 K. The group says that such numbers rest on the knowledge of the techniques and on judgment, and not on a statistical analysis.
- k-infinity of the opening is recommended from 200 to 300 K. The chapter uses it at 313 K for the flask of 1930, which is 13 K outside the range.
- k-infinity of H + O2 is the value at 298 K of the one study of the full curve that the data sheet names.
- `mean_deviation_per_s` is the mean deviation of the constants within one run. It does not hold an error that all the runs share.
