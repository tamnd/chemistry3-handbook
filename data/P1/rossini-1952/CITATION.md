# Citation

F. D. Rossini, D. D. Wagman, W. H. Evans, S. Levine and I. Jaffe, *Selected Values of Chemical Thermodynamic Properties*, Circular of the National Bureau of Standards 500 (1952). doi:[10.6028/NBS.CIRC.500](https://doi.org/10.6028/NBS.CIRC.500). Series II, pages 539 to 649. The book reference is `rossini1952`.

F. D. Rossini, K. S. Pitzer, W. J. Taylor, J. P. Ebert, J. E. Kilpatrick, C. W. Beckett, M. G. Williams and H. G. Werner, *Selected Values of Properties of Hydrocarbons*, Circular of the National Bureau of Standards 461 (1947). doi:[10.6028/NBS.CIRC.461](https://doi.org/10.6028/NBS.CIRC.461). Tables 1m to 4m, pages 132 to 135. The book reference is `rossini1947`.

## What the numbers are

Boiling points at 760 mmHg, and the heat that one mole needs to boil there. The editors compared the measurements that were known in about 1950 and chose one value for each substance.

## Files

| File | What it holds |
| --- | --- |
| `extract/boiling-points.csv` | The formula, the name, the boiling point in kelvin and in degrees Celsius, the heat of boiling in kcal/mol (1 kcal is 4.184 kJ), the number of the circular and the page |
| `extract/entropies.csv` | The boiling points of 23 rows, typed a second time, and the entropy of boiling that the book prints beside them. The other 21 rows were typed once |

## Uncertainty

- The books give no uncertainty for each value. Circular 500 warns that the number of digits in a value does not show how accurate it is.
- The two scales differ by 273.16 in these books. Today the zero of the Celsius scale is 273.15 K, so the kelvin values are about 0.01 K too high. In the rows from Circular 461 the kelvin value is our sum.
- The heat of boiling of hydrogen fluoride, 1.8 kcal/mol, is low because many of its molecules stay joined in the vapour.
- The value of stibane has no digit behind the point, and its heat of boiling is missing in the book.
- The values were chosen in about 1950. Newer measurements exist, and they may differ in the last digits.
