# Citation

R. Atkinson, D. L. Baulch, R. A. Cox, J. N. Crowley, R. F. Hampson, R. G. Hynes, M. E. Jenkin, M. J. Rossi and J. Troe, "Evaluated kinetic and photochemical data for atmospheric chemistry: Volume I - gas phase reactions of Ox, HOx, NOx and SOx species", *Atmospheric Chemistry and Physics* **4**, 1461-1738 (2004). doi:[10.5194/acp-4-1461-2004](https://doi.org/10.5194/acp-4-1461-2004).

The book reference is `atkinson2004` in `refs/atkinson2004.yaml`.

## What it is

These numbers are not one measurement. A group of the IUPAC compared all published measurements of each reaction and recommends one law, k = A exp(-B/T), for a range of temperatures. We took seven reactions of two partners for the lab of P4, Chapter 7, and two more for its text and its problems.

This is a data set to analyse, and nobody should repeat the work.

## Units and symbols

- A and k at 298 K are in cm³ per molecule and second. For 2 NO + O₂ they are in cm⁶ per molecule squared and second.
- B is the activation energy divided by the gas constant, in kelvin. It is negative for 2 NO + O₂.
- The range of temperatures is the one that the evaluation gives.
- The molar masses are not from the paper. They come from the standard atomic weights.

## Files

| File | What it holds |
| --- | --- |
| `extract/seven-pairs.csv` | The seven reactions of the lab, with the page of the data sheet of each one |
| `extract/two-more.csv` | HS + O₃ and 2 NO + O₂ |

The same numbers stand in Table 1 of the paper, pages 1462 to 1465. `fetch.py` finds each row there in the text of the PDF.

## Uncertainty

- `dlog10k_298` is the uncertainty of the logarithm (base 10) of k at 298 K, and `dB_K` is the one of B. The paper calls them expanded uncertainties for about 95 percent confidence (page 1471). It also says that they rest on the knowledge of the techniques and on judgment, and not on a statistical analysis.
- The uncertainty of A is not given. In the chapter it follows from the two others: ln A = ln k(298 K) + B/298 K.
- A and B of one reaction belong together. An error in B moves A too.
