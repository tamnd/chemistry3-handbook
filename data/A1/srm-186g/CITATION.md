# Citation

National Institute of Standards and Technology, Certificate of Analysis, Standard Reference Material 186g, pH Standards (Potassium Dihydrogen Phosphate and Disodium Hydrogen Phosphate), issue of 14 August 2018, <https://tsapps.nist.gov/srmext/certificates/186g.pdf>. The reference of the book is `srm186g`.

## Files

`extract/ph.csv` has Tables 1 and 2 of the certificate, pages 2 and 3, with 11 rows each.

| Column | Meaning |
| --- | --- |
| `table` | the number of the table in the certificate |
| `mixture` | `equimolal`: 0.025 mol/kg of each of the two salts; `physiological`: 0.008695 and 0.03043 mol/kg |
| `t_C` | the temperature in °C |
| `pH` | the certified value pH(S) |
| `u_measurement` | the standard uncertainty of the measurement and of the material |
| `U` | the expanded uncertainty with the factor 2 (95 percent), with the convention for the activity of chloride in it |

The combined standard uncertainty, the factor and the reference values of the certificate are not here.

## Two typings

The numbers were taken from the text layer of the file by a program, and typed a second time from the same text; `typed-again/` has this second typing. The same reader did both. No person has compared the table with the page yet.

## Uncertainty

The certificate gives 0.010 at each temperature. Nearly all of it is the uncertainty of the convention, which is the same for all rows. Differences between two temperatures are known much better, to about 0.002. The certification was valid until 30 April 2023, so the numbers are good for learning, and not for a bottle of today.
