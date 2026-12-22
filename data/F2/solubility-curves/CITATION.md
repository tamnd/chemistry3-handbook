# Citation

Atherton Seidell, *Solubilities of Inorganic and Organic Substances*, second edition, D. Van Nostrand Company, New York, 1919, <https://archive.org/details/2ndsolubilitieso00seiduoft>. The book reference is `seidell1919`.

## Files

| File | Page | Measured by | What it holds |
| --- | --- | --- | --- |
| `extract/sucrose.csv` | 693 | Herzfeld 1892 | sugar, 0 to 100 °C, in 100 g of solution and in 100 g of water |
| `extract/sodium-chloride.csv` | 640 | Mulder and de Coppet; Andrae to 80 °C, Berkeley at 90 and 100 °C | table salt, two columns for 100 g of water, and one for 100 g of solution |
| `extract/magnesium-sulfate.csv` | 396 | several, as Landolt and Börnstein 1912 have them | grams of MgSO4 in 100 g of solution, and how many molecules of water each MgSO4 has in the solid |
| `extract/benzoic-acid.csv` | 133 | Bourgoin 1878 | benzoic acid, 0 to 100 °C |
| `extract/salicylic-acid.csv` | 588 | Savorro 1914 | salicylic acid, 0 to 100 °C, in 1000 g of solution |

All values are grams of the solid without water of the crystal. Left out are the rows of table salt above 100 °C, and those of magnesium sulfate with ice and above 100 °C.

## Two typings

The numbers were typed two times from the pictures of the pages, and `typed-again/` has the second typing. Both were made by one writer, a program, so a wrong reading of one figure could stand in both. The check of `fetch.py` works against that: where the source gives grams in water and grams in solution, one is computed from the other. The text layer of the scan, made by another program, is a third reading. It has all of the numbers, apart from marks and letters that it takes for digits, and it differs in one place: it reads 38.54 for table salt at 90 °C, where the picture shows 38.52 and the third column gives 38.50. No person has compared the tables with the pages yet.

## Uncertainty

- The source gives no uncertainty. The measurements are from 1878 to 1914.
- The newer values that we found on the pages of PubChem (`pubchemsolubility2026`) lie within 2 percent for sugar, table salt and benzoic acid at 25 °C and for magnesium sulfate at 20 °C. For salicylic acid the value of 1914 at 25 °C is about a tenth higher.
- For table salt the two columns differ by up to 2 percent.
- The rows of magnesium sulfate come from different hands. The curve has small steps between 25 and 30 °C and between 80 and 83 °C.
