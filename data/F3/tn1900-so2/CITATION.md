# Citation

A. Possolo, *Simple Guide for Evaluating and Expressing the Uncertainty of NIST Measurement Results*, NIST Technical Note 1900, 2015, <https://doi.org/10.6028/NIST.TN.1900>, example E18, Exhibits 28 and 29, page 60. The book reference is `possolo2015`.

## Files

| File | What it holds |
| --- | --- |
| `extract/standards.csv` | five standard mixtures of sulfur dioxide in nitrogen: the amount fraction in µmol/mol and its standard uncertainty |
| `extract/ratios.csv` | ten readings of each standard. A reading is a ratio: the signal of the mixture divided by the signal of one fixed cylinder that was read beside it |
| `extract/cylinder-c05.csv` | 21 readings of the cylinder C05 with the number of the day, 1 to 4 |

## Two typings

A program took the numbers from the text layer of the file. They were typed a second time from the picture of the page, and `typed-again/` has this second typing. The program and the reader of the picture did not see each other's numbers. All numbers are the same. No person has compared the table with the page yet.

## Uncertainty

- The standard uncertainty of each standard is 0.015 to 0.020 µmol/mol.
- The ratios of one standard scatter by 0.0015 to 0.0024 (one standard deviation).
- NIST gives 49.52 µmol/mol for C05, with a standard uncertainty of 0.20 µmol/mol. Most of it, 0.19, is for a slow change of the gas in the cylinder over the years, and no reading of this table shows it.
- NIST left out two of the 21 ratios as possible outliers. They stay in the extract.
