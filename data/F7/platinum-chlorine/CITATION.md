# Citation

- A. Regiec, J. Wietrzyk, M. Milczarek, A. Kochel, H. Mastalarz, "Studies on the Complexation of Platinum(II) by Some 4-Nitroisothiazoles and the Cytotoxic Activity of the Resulting Complexes", *Molecules* **2025**, 31, 34, <https://doi.org/10.3390/molecules31010034>. The book reference is `regiec2025`.
- E. S. H. Gwee, Z. L. Seeger, D. R. T. Appadoo, B. R. Wood, E. I. Izgorodina, "Influence of DFT Functionals and Solvation Models on the Prediction of Far-Infrared Spectra of Pt-Based Anticancer Drugs", *ACS Omega* **2019**, 4, 5254-5269, <https://doi.org/10.1021/acsomega.8b03455>. The book reference is `gwee2019`.

Both were read in parts on 2026-12-24, in the open copies of Europe PMC.

## Files

| File | What it holds |
| --- | --- |
| `extract/bands.csv` | `list`: the number of the list in the lab. `complex`: the name in the paper. `source`: the book reference. `bands_cm-1`: the measured places of the stretches of the platinum-chlorine bonds in cm⁻¹, the higher one first. `form`: cis or trans, as the paper says. `decided_by`: what this word rests on in the paper |

## How the numbers were taken

They were typed. `fetch.py` then read the text of the first paper, took the numbers after "Far-IR-ATR" for the five complexes and compared: all seven agree. In the second paper it looks for the sentence with the one stretch at 323.

## Uncertainty

- The first paper gives whole numbers, from an instrument with a resolution of 1 cm⁻¹. It names no error.
- Only for the complex C4 does an X-ray structure decide the form. For C1 and C5 the two bands themselves are a reason for the word "cis", so these two lists are no independent test of the count. The page of the lab says so.
- The powder of cisplatin has one broad band. Its two stretches were not seen apart.
