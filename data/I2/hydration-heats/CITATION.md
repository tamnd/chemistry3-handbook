# Citation

*Selected Values of Chemical Thermodynamic Properties*, National Bureau of Standards Technical Note 270, Washington, D.C. The parts were read on 2026-12-24.

- Part 3, D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3). In this book `wagman1968`.
- Part 4, the same authors, May 1969. doi:[10.6028/NBS.TN.270-4](https://doi.org/10.6028/NBS.TN.270-4). In this book `wagman1969`.
- Part 5, the same authors and K. L. Churney, March 1971. doi:[10.6028/NBS.TN.270-5](https://doi.org/10.6028/NBS.TN.270-5). In this book `wagman1971`.
- Part 6, V. B. Parker, D. D. Wagman and W. H. Evans, November 1971. doi:[10.6028/NBS.TN.270-6](https://doi.org/10.6028/NBS.TN.270-6). In this book `parker1971`.

## Files

`extract/heats.csv` has 31 heats of formation at 298.15 K: eleven ions M²⁺ in the gas, nine of them in water, the chloride ion in the gas, and ten solid chlorides.

| Column | What it holds |
| --- | --- |
| `part` | the part of Technical Note 270 |
| `page` | the page as it is printed on the leaf |
| `species` | g is a gas, aq is the ion in water in the standard state m = 1, cr is a crystal (the source writes c) |
| `dfH_kcal` | the heat of formation in kcal/mol, with the decimals of the source |

The pages of titanium and vanadium have the ion M²⁺ in the gas and none in water. That is why nine metals have a heat in water and ten have a lattice enthalpy.

## Two typings

The numbers were typed from the page images. `typed-again/` was typed a second time, and the images were looked at again afterwards. The two are the same. The same program made both, so this check is weaker than two separate readers. No person has compared the table with the pages yet.

The lists of errors that parts 4 and 5 print for the earlier parts were read, and none of these 31 values is in them. For errors in part 5 and part 6 we have no list.

## Uncertainty

- The source gives no uncertainty for a single value. It says that in general the uncertainty is between 2 and 20 units of the last figure. For iron in water, -21.3 kcal/mol, that is between 0.8 and 8 kJ/mol.
- The heat of an ion in water is counted from H⁺ in water, which has zero by agreement. The change M²⁺(g) to M²⁺(aq) has therefore a free part that is the same for all ions with the charge +2. Differences between two metals do not have it, and the distances from a line do not have it either.
- With the values of the edition of 1982 the five distances from the lines change by at most 3 kJ/mol.
