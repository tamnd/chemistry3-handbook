# Citation

National Research Council, *International Critical Tables of Numerical Data, Physics, Chemistry and Technology*, volume VI, McGraw-Hill, 1929. Table 3, "Specific susceptibility (χ): pure inorganic compounds", pages 356 to 360. The book reference is `ict1929`. The numbers come from the scan at the Internet Archive, https://archive.org/details/international-critical-tables_1929_6, read on 2026-12-24.

## Files

- `extract/susceptibility.csv`: the numbers of 64 rows of the table, those that I2 Chapter 6 uses. The table has many more.
- `extract/formulas.csv`: the salt of each of these rows, in the same order. The names were typed one time only.
- `extract/salts.csv`: for each salt with single electrons the molar mass for one metal ion, the number of single electrons, and the correction for the closed shells. This file is our own work and not a copy of the page.

| Column | What it holds |
| --- | --- |
| `row` | the number of the row in `susceptibility.csv`, from 1 |
| `formula_in_the_table` | the formula in the order of 1929 |
| `celsius` | the temperature *t* in °C; empty if the table has none |
| `chi` | the susceptibility of one gram, in 10⁻⁶ cm³/g, in the units of 1929 (cgs) |
| `literature` | the number of the source in the list of the table; `M` is a mean value of several sources |
| `grams` | the mass in g of as much salt as holds one mole of the metal ion |
| `single` | the number of single electrons |
| `shells` | the share of all closed shells, in 10⁻⁶ cm³/mol |
| `from` | the salts without single electrons from which `shells` was added up |

## Two typings

`extract/susceptibility.csv` was typed from the page images. `typed-again/` was typed later, column by column, for pages 357 and 358 from cut pieces of the images. The two are the same in each cell. The same program made both, so this check is weaker than two separate readers. No person has compared the table with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Rows that do not fit

A salt whose ions do not notice one another has nearly the same moment at all temperatures. Two salts of this table have rows that break this rule. We copied them as they are printed.

- NiSO₄·7H₂O at −195.81 °C and at −103.5 °C has the moments 3.68 and 3.67; its other three rows have 3.11, 3.19 and 3.29. With 57.3 in place of 77.3, and 24.8 in place of 34.8, both rows would fit. This is a guess. We have not read the paper from which the table took the numbers.
- Gd(C₂H₅SO₄)₃·9H₂O at −253 °C has the moment 4.16; its other rows have 7.48 to 7.55. The value 154 would fit at −208 °C.

## Uncertainty

- The table gives no uncertainty. The table has no temperature for six of the salts; for copper sulfate and for the alum of chromium a moment can only be computed with an assumed temperature.
- The correction for the closed shells is a sum of values of the same table, for example ZnSO₄·7H₂O for the heptahydrates. It moves a moment at room temperature by less than 0.1.
