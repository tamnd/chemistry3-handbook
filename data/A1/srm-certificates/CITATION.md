# Citation

National Institute of Standards and Technology, certificates of six reference materials. The references of the book are `srm1548b`, `srm3233`, `srm84l`, `srm136f`, `srm919b` and `srm186g`.

- SRM 1548b, Typical Diet, <https://tsapps.nist.gov/srmext/certificates/1548b.pdf>
- SRM 3233, Fortified Breakfast Cereal, <https://tsapps.nist.gov/srmext/certificates/3233.pdf>
- SRM 84L, Potassium Hydrogen Phthalate, <https://tsapps.nist.gov/srmext/certificates/84L.pdf>
- SRM 136f, Potassium Dichromate, <https://tsapps.nist.gov/srmext/certificates/136f.pdf>
- SRM 919b, Sodium Chloride, <https://tsapps.nist.gov/srmext/certificates/919b.pdf>
- SRM 186g, pH Standards, <https://tsapps.nist.gov/srmext/certificates/186g.pdf>

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/portions.csv` | page 2 of 1548b, page 3 of 3233, page 2 of 84L, 136f and 919b | ten masses of a portion, in g |
| `extract/values.csv` | page 1 of 1548b, 84L, 136f and 919b, page 2 of 186g | six certified values that the labs use |

The column `meaning` says what the number is. "smallest" is the least mass that the certificate allows for its values. "used" is the mass that NIST used for its own measurement, and the certificate of SRM 3233 sends the user to these masses. "more than" is a mass that a portion has to exceed. The row "many metals" of SRM 3233 is barium, calcium, copper, iron, magnesium, manganese, phosphorus, potassium, sodium, strontium and zinc by ICP-OES. Other rows of page 3 have other masses, for example 0.25 g for cobalt and 0.225 g for aluminium. "Vitamin E" is alpha-tocopheryl acetate.

## Two typings

The numbers were taken from the text layer of the files, and a second time from pictures of the pages; `typed-again/` has this second typing. The same reader did both. No person has compared the table with the pages yet.

## Uncertainty

The masses are nominal and have none. The numbers after the sign for plus and minus in `values.csv` are expanded uncertainties for about 95 percent. For SRM 84L the certificate gives the factor 2.04, for SRM 136f 2.00 and for SRM 919b 2. The value of SRM 186g is the pH of its solution with equal molalities of the two salts at 25 °C.
