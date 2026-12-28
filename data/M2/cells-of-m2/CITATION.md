# Citation

Nineteen records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, read on 2026-12-28. Each record names the paper that it comes from. Cite the paper and the record together.

| Record | Solid | Paper |
| --- | --- | --- |
| [9003308](https://www.crystallography.net/cod/9003308.html) | sodium chloride | D. Walker and co-workers, American Mineralogist 89, 2004, pages 204 to 210 |
| [9003112](https://www.crystallography.net/cod/9003112.html) | potassium chloride | D. Walker and co-workers, American Mineralogist 89, 2004, pages 204 to 210 |
| [9008789](https://www.crystallography.net/cod/9008789.html) | caesium chloride | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [2300449](https://www.crystallography.net/cod/2300449.html) | fluorite | M. Schreyer, L. Guo and S. Thirunahari, Journal of Applied Crystallography 47, 2014, pages 659 to 667 |
| [9000107](https://www.crystallography.net/cod/9000107.html) | sphalerite | B. J. Skinner, American Mineralogist 46, 1961, pages 1399 to 1411 |
| [9004141](https://www.crystallography.net/cod/9004141.html) | rutile | E. P. Meagher and G. A. Lager, The Canadian Mineralogist 17, 1979, pages 77 to 85 |
| [5000216](https://www.crystallography.net/cod/5000216.html) | copper | H. E. Swanson and E. Tatge, National Bureau of Standards Circular 359, 1953 |
| [9008459](https://www.crystallography.net/cod/9008459.html) | silver | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 7 to 83 |
| [9008463](https://www.crystallography.net/cod/9008463.html) | gold | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 7 to 83 |
| [9011998](https://www.crystallography.net/cod/9011998.html) | silicon | T. Hom, W. Kiszenick and B. Post, Journal of Applied Crystallography 8, 1975, pages 457 and 458, at 25 degrees Celsius |
| [9011997](https://www.crystallography.net/cod/9011997.html) | diamond | T. Hom, W. Kiszenick and B. Post, Journal of Applied Crystallography 8, 1975, pages 457 and 458, at 25 degrees Celsius |
| [9007457](https://www.crystallography.net/cod/9007457.html) | sodium fluoride | V. T. Deshpande, Acta Crystallographica 14, 1961, page 794 |
| [1011282](https://www.crystallography.net/cod/1011282.html) | sodium fluoride | W. L. Bragg, Nature 105, 1920, pages 646 to 648 |
| [9007497](https://www.crystallography.net/cod/9007497.html) | copper(I) oxide | A. Kirfel and K. Eichhorn, Acta Crystallographica A46, 1990, pages 271 to 284 |
| [9008597](https://www.crystallography.net/cod/9008597.html) | silver chloride | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [5000115](https://www.crystallography.net/cod/5000115.html) | pyrite | G. Brostigen and A. Kjekshus, Acta Chemica Scandinavica 23, 1969, pages 2186 to 2188 |
| [9000926](https://www.crystallography.net/cod/9000926.html) | magnetite | B. A. Wechsler, D. H. Lindsley and C. T. Prewitt, American Mineralogist 69, 1984, pages 754 to 770 |
| [9008694](https://www.crystallography.net/cod/9008694.html) | galena | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [3500015](https://www.crystallography.net/cod/3500015.html) | sucrose | L. Russo, S. Gražulis and G. Bagdziunas, personal communication to the database, 2013 |

The book references are `cod` and the number of the record, as in `refs/cod9003308.yaml`.

The measured densities are from the Handbook of Mineralogy, <https://www.handbookofmineralogy.org/>, one page for each mineral. The column `source` of `extract/measured.csv` has the name of the page: `handbookrutile` is <https://www.handbookofmineralogy.org/pdfs/rutile.pdf>. The masses of the atoms are the short values of IUPAC.

## What was measured

The authors of the papers measured the edges of the cell with X-rays, on a powder or on one crystal. Other people measured the density of other samples, with a balance. We computed the volume, the mass of the content and the density of each cell.

## Files

| File | What it holds |
| --- | --- |
| `extract/cells.csv` | 19 cells: formula, formula units, edges in pm, the slanted angle, volume in nm³, molar mass in g/mol, density in g/cm³ |
| `extract/measured.csv` | 13 measured densities in g/cm³, the words of the page, and `yes` for the ten solids of the data lab |

`fetch.py` loads the records and computes `cells.csv`. The file `measured.csv` was typed by hand from the pages.

## Uncertainty

- Most records give no error for the edge. Pyrite has 541.79(11) pm, and this is 2 parts in ten thousand. In the density it is 6 parts in ten thousand.
- The records were not all measured at the same temperature. Where a record names one, it lies between 293 and 303 K.
- The handbook gives an error for two of the densities: rutile 4.23(2) and sylvite 1.993(5).

## Misprints and misfits

- Record 9008597 of silver chloride has the edge 547 pm. Its density is 5.816 g/cm³, and the handbook has a measured one of 5.556. The page of the handbook has a cell of 5.554 Å, which fits the measured density. The record stays in the table as it is, because the data lab asks for it.
- Record 1011282 of sodium fluoride has 478 pm and is from 1920. The later record 9007457 has 463.40 pm.
- The page of silver gives 10.1 to 11.1 for natural pieces and 10.5 for the pure metal. The table has 10.5.
