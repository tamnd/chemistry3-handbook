# Citation

Three sources, one for each place.

- **Water:** J. W. Zheng and O. Lafontant-Joseph, *IUPAC Digitized pKa Dataset*, version 2.4a, International Union of Pure and Applied Chemistry, 2026, doi:[10.5281/zenodo.7236452](https://doi.org/10.5281/zenodo.7236452). The book reference is `iupac2026`. The rows with the word `reich` are from page 9 of the next source.
- **Dimethyl sulfoxide:** H. J. Reich, *Equilibrium pKa Table (DMSO Solvent and Reference)*, tables of the values of F. G. Bordwell and others, ACS Division of Organic Chemistry, 26 July 2024, <https://organicchemistrydata.org/hansreich/resources/pka/pka_data/pka-compilation-reich-bordwell.pdf>. The book reference is `reich2024`.
- **Gas:** P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>, the pages "Reaction thermochemistry data" of single substances. The compiler of the acidities is J. E. Bartmess. The book reference is `linstrom2026`. The value for water is from page 10 of the tables of Reich, 390.8 kcal/mol.

All of them were read on 2026-12-24.

## What the numbers are

The same acids in three places: $pK_a$ in water at 25 °C, $pK_a$ in dimethyl sulfoxide at 25 °C, and in the gas the heat that is needed to pull the proton off, in kJ/mol at 298 K. A large number means a weak acid in each of them.

## Files

| File | What it holds |
| --- | --- |
| `extract/water.csv` | The acid, its formula, the value, the word `measured`, `uncertain` or `approximate`, and the record. `approximate` is the word of Reich for his values outside the boxes. The value of the last row is for benzoic acid that has taken up a proton |
| `extract/dmso.csv` | The acid, the value and the page of the tables. The tables have small raised numbers for the references; they are left out. The values of ammonia, toluene and methane stand in brackets in the source: they are estimates |
| `extract/gas.csv` | The acid, the number of its page in the WebBook, the value, its error, the paper, and the values of other papers on the same page |
| `extract/ladders.csv` | Four alcohols in one paper each, as a heat and as a Gibbs energy |
| `extract/halides.csv` | For HF, HCl, HBr and HI: heats of formation of the gas and of the atom (CODATA), the electron affinity of the atom, the heat and the Gibbs energy of the acid in the gas, and Reich's value in water |
| `extract/waters.csv` | The heat that the first, second, third molecule of water sets free when it comes to an ion in the gas |
| `typed-again/dmso.csv` | The second typing of the table in dimethyl sulfoxide |

## Two typings

The numbers in dimethyl sulfoxide were typed from the pictures of the pages, because in the text of the file the references run into the values. They were read a second time from the same pictures. The two typings are the same in each cell. The same program made both, and it had seen the first one, so this check is weaker than two separate readers. No person has compared them yet. `fetch.py DIR` compares the numbers for the gas with the pages of the WebBook.

## Uncertainty

- The values of methanol, ethanol and 2-methylpropan-2-ol in water have the word *uncertain* in the source, and those of the last two are from one paper.
- Values below 0 and above 14 in water cannot be measured in pure water. They come from mixtures, from rates or from cycles. For HCl, HBr and HI other tables differ by a unit or more.
- In the gas the error of a single value is 4 to 10 kJ/mol, but the differences inside one paper are better known than this, since the acids were compared with each other. `ladders.csv` is for such differences.
- For acetic acid one paper has 1435.9 and four have 1456 to 1459. We took the middle of the four.
- The mean value for the first water at chloride has the error 20, because the papers do not agree well.
