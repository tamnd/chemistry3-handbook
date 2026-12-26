# Citation

Frederick E. Fowle (editor), *Smithsonian Physical Tables*, seventh revised edition, Smithsonian Institution, Washington, 1920. The scan is at <https://archive.org/details/smithsonianphys00fowlgoog>.

The book reference is `fowle1920` in `refs/fowle1920.yaml`.

## What it is

Table 422 has the conductance of salts, acids and bases that Arthur Noyes and his group measured from 18 to 306 °C (*J. Am. Chem. Soc.* 1908, 30, 335). Table 424 has the conductance of the single ions, from John Johnston (*J. Am. Chem. Soc.* 1909, 31, 1010); the table prints his name as "Johnson". We read the tables and not the two papers.

The equivalent conductance of the book is the molar conductivity divided by the charge number. Its unit is 10⁻⁴ S m²/mol.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-424.csv` | 352 | `ion`, its `charge`, and the equivalent conductance at 0, 18, 25, 50, 75 and 100 °C. Lanthanum, oxalate, citrate and ferrocyanide are left out, and so are 128 and 156 °C |
| `extract/table-422.csv` | 349, 350 | `substance`, `c_mmol_L` in milli-equivalents for each litre, and the equivalent conductance at 18 °C. A concentration of 0 is the limit that the authors computed. Ten of the substances |

In the book the limits of acetic acid and of ammonia stand in brackets, because nobody can measure them. It calls ammonia in water "ammonium hydroxide".

## Two readings

Table 424 was read two times from the image of the page, and the two readings are the same. Table 422 was read once, and the checks of `fetch.py` test it. All readings were made by a program that reads images. No person has compared the tables with the book yet. At 18 °C the image has a small raised 2 behind the values of barium, calcium, sulfate and oxalate, and the page does not say what it means.

## Uncertainty

- The book gives no uncertainty. At 18 °C the sums of two ions meet the limits of ten substances within 1.6. The largest gap is that of acetic acid, 348.6 and 347.0.
- The values are more than a hundred years old and not evaluated again. For hydrochloric acid at 25 °C the sum of the ions is 425.5, and the report of 1970 has 426.06.
