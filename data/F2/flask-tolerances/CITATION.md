# Citation

J. C. Hughes, *Testing of Glass Volumetric Apparatus*, NBS Circular 602, U.S. Department of Commerce, 1959, <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular602.pdf>. The book reference is `hughes1959`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/flasks.csv` | Table 9, page 7 | the limit of error of volumetric flasks from 1 to 2000 mL, to contain and to deliver |
| `extract/pipettes.csv` | Table 10, page 8 | the limit of error of transfer pipettes from 2 to 200 mL |
| `extract/burettes.csv` | Table 11, page 8 | the limit of error of burettes and of measuring pipettes, for the whole and for each part of the scale |
| `extract/cylinders.csv` | Table 12, page 8, metric units | the greatest width in mm and the limit of error of cylinders from 5 to 2000 mL, to contain and to deliver |

A size stands for all sizes "less than and including" it, down to the size before. An empty place is a line of dots in the source. Left out are the flasks above 2000 mL (1 part in 4000 to contain, 1 part in 2000 to deliver) and the cylinders in American units.

## Two typings

The numbers were typed from the picture of the page, and `typed-again/` has this typing. The text layer of the file is a second reading of the page, made by another program. Our program looked in it for each row and found all of them, and `extract/` has the rows as they stand there. In the last row of the cylinders the text layer puts the width of 80 mm on the next line. No person has compared the tables with the page yet.

## Uncertainty

- The numbers are limits that glass had to keep to get the stamp of the Bureau in 1959. They are not measured errors, and most of the glass was better than its limit.
- They are no present class of glass. The limits of a flask in a shop of today stand on the flask or in its standard.
- The millilitre of 1959 was 1.000028 cm³. The difference to the millilitre of today is far below each limit.
