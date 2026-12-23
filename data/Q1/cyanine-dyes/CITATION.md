# Citation

1. Lakehead University, *CHEM 3451, Experiment 6: Absorption Spectra of Conjugated Dyes* (2013), Table 7.1, <https://www.lakeheadu.ca/sites/default/files/uploads/31/CHEM_3451_lab_manual_F2013_UV-Vis.pdf>. The reference of the book is `lakehead2013`. The manual takes its numbers from the article of D. M. Sturmer in the encyclopedia of Kirk and Othmer, and we did not see that article.
2. Hans Kuhn, "A Quantum-Mechanical Theory of Light Absorption of Organic Dyes and Similar Compounds", *The Journal of Chemical Physics* 17(12), 1198-1212 (1949), Table I, page 1208, <https://doi.org/10.1063/1.1747143>. The reference of the book is `kuhn1949`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/thiacyanines.csv` | 1, Table 7.1 | the wavelength of the strongest absorption of four thiacyanine dyes, in nm |
| `extract/polyenes.csv` | 2, Table I | the wavelength of the first absorption band of eight polyenes, measured and computed by Kuhn, in units of 0.1 nm |

The column `electrons` of the first file is not in the source. It is 6 and two more for each ethylene unit, the count of Kuhn for the same dyes. The polyenes were measured in hexane, and axerophtene in ethanol. Kuhn collected these values from other papers.

## Two typings

The files of the two sources are not in this folder. `SHA256SUMS` has their checksums, under the names `CHEM_3451_lab_manual_F2013_UV-Vis.pdf` (458,203 bytes) and `kuhn1949.pdf` (1,052,344 bytes).

The numbers were typed from pictures of the two pages and a second time later; `typed-again/` has this second typing. The same reader, a computer program, did both. No person has compared the tables with the pages yet.

There is one more test for the polyenes. Kuhn prints the formula behind his computed column, his equation (14) with 2.00 eV. `fetch.py` computes each value again from it.

## Uncertainty

Neither source gives one. The wavelengths are printed to 1 nm. The place of an absorption moves by some nanometres from one solvent to another, and the first source does not name the solvent in its table.
