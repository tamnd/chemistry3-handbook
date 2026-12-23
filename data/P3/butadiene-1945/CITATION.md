# Citation

Russell B. Scott, Cyril H. Meyers, Robert D. Rands Jr., Ferdinand G. Brickwedde and Norman Bekkedahl, "Thermodynamic Properties of 1,3-Butadiene in the Solid, Liquid, and Vapor States", *Journal of Research of the National Bureau of Standards* 35 (1945), 39 to 85, Research Paper 1661. The book reference is `scott1945`.

The scan is at https://nvlpubs.nist.gov/nistpubs/jres/35/jresv35n1p39_A1b.pdf, read on 2026-12-23.

## What it is

Butadiene is a gas from which factories make rubber. In the war years the Bureau of Standards measured it from the solid at 15 K to the hot vapour. The tables give the heat capacity and the entropy of the solid and of the liquid, and the step from liquid to vapour.

## Files

| File | What it holds |
| --- | --- |
| `extract/heat-capacity.csv` | Table 12 of page 79: 64 temperatures with the heat capacity, the entropy and the area under the heat capacity. `state` is `solid` or `liquid`. The fifth and the sixth column of the page, a small correction for the pressure, are left out |
| `extract/boiling.csv` | Table 13 of pages 80 and 81, the rows of -10 and 0 degrees Celsius: the logarithm to base 10 of the pressure in millimetres of mercury, the heat of evaporation, and three entropies |

All amounts are for 1 g and in international joules. One international joule is 1.000165 J. For 1 mol the numbers are multiplied by 54.0904 g/mol and by 1.000165.

## Two typings

`extract/` was typed by rows from the page images. `typed-again/` was typed later by columns, from enlarged images of the same pages. The two are the same in each cell. One program made both, and it knew the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet.

## Uncertainty

- The coldest measurement was at about 15 K. The numbers for 5 and 10 K come from a formula of Debye.
- The last digit of the table is smaller than the error of the measurement. The book uses three or four digits.
- The temperatures are those of 1945, and we did not change them.
