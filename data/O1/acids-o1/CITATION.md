# Citation

J. W. Zheng and O. Lafontant-Joseph, *IUPAC Digitized pKa Dataset*, version 2.4a, International Union of Pure and Applied Chemistry, 2026. doi:[10.5281/zenodo.7236452](https://doi.org/10.5281/zenodo.7236452). Read as the file `iupac_high-confidence_v2_4.csv` at <https://github.com/IUPAC/Dissociation-Constants>. The book reference is `iupac2026`.

The table has the constants of three printed collections: E. P. Serjeant and B. Dempsey, *Ionisation Constants of Organic Acids in Aqueous Solution*, 1979, and D. D. Perrin, *Dissociation Constants of Organic Bases in Aqueous Solution*, 1965, with its supplement of 1972.

## What the numbers are

The constants of 35 steps of 33 acids in water at 25 °C, the constants of 21 more acids for the problems, and the constants of two of these acids at other temperatures. Each row has the number of its record, so that a reader finds the method and the remarks in the source.

## Files

| File | What it holds |
| --- | --- |
| `extract/acids.csv` | The name in this book, the formula, the halogen and how many atoms of it, the value, the record, the constant of the record, the assessment of the source and the mark of the paper in the source |
| `extract/problems.csv` | The same columns for 21 acids that only the problems use, among them five groups at two corners of phenol |
| `extract/warm.csv` | The value of ethanoic acid and of chloroethanoic acid at other temperatures |

## Uncertainty

- The source calls a value *reliable* when its error is about 0.005 or less, *approximate* up to about 0.04, and *uncertain* above this. A row with `none` has no word in the source.
- For most acids the source has several values. We took the one with the best word, at low concentration of salt, and for the row of the chlorine and fluorine acids the values of one paper (`K69`) where it has them.
- The values of fluoroethanoic, bromoethanoic and iodoethanoic acid from the paper `S88` stand under the remark "Based on pK=5.28 for acetic acid in D2O". The remark belongs to the row above them. The source has separate values in heavy water for these three acids, 3.13, 3.46 and 3.61, and separate rounder values in water, 2.72, 2.92 and 3.19. So we take 2.584, 2.901 and 3.174 as values in water. For fluorine the two values in water are 0.14 apart.
- The value of difluoroethanoic acid was measured in a solution with 1 mol/L of potassium chloride. A second value there is 1.13.
- The values of dibromoethanoic, tribromoethanoic, 3-chlorobutanoic, 4-chloropentanoic and pentanoic acid and of the three simple alcohols are uncertain.
- The source has no value for diiodoethanoic and triiodoethanoic acid.
- The two bromopropanoic acids are concentration constants with 0.1 mol/L of potassium chloride, both from the paper `S1`. The nitro groups at the two corners of phenol are in `acids.csv`.
- Trimethylammonioethanoic acid is the acid that betaine makes when it takes a proton. Its paper gives 1.830 at 0 °C and 1.843 at 18 °C as well. For 4-hydroxybenzaldehyde the values of four papers at low concentration of salt lie between 7.60 and 7.62. The source has no value for 3-hydroxybenzaldehyde.
