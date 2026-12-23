# Citation

George T. Furukawa, Robert E. McCoskey and Gerard J. King, "Calorimetric Properties of Benzoic Acid from 0 to 410 K", *Journal of Research of the National Bureau of Standards* 47 (1951), number 4, 256 to 261, Research Paper 2251. The book reference is `furukawa1951`.

The scan is at https://nvlpubs.nist.gov/nistpubs/jres/47/jresv47n4p256_A1b.pdf, read on 2026-12-23.

## What it is

The three authors gave small, measured amounts of electric heat to 79 g of pure benzoic acid, from 13 K up to 410 K, and read how much warmer it got. From these measurements they made a smooth table of the heat capacity. The area under the heat capacity is the heat that the substance took in from 0 K, and the area under the heat capacity divided by the temperature is its entropy.

## Files

| File | What it holds |
| --- | --- |
| `extract/heat-capacity.csv` | Table 1 of page 258: 102 temperatures with the heat capacity, the enthalpy from 0 K and the entropy, for 1 mol. `state` is `solid` or `liquid` |

## Two typings

`extract/` was typed by rows from the page images. `typed-again/` was typed later by columns, from enlarged images of the same pages. The two are the same in each cell. One program made both, and it knew the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet.

## Uncertainty

- Below about 14 K nobody measured. The authors continued the curve to 0 K with a formula of Debye.
- They give 0.1 J/(mol K) for the entropy of the solid at 298.16 K, and a larger error of about 0.5 J/(mol K) above 395 K.
- The heat of melting is 18,000 J/mol, with an error of 100 J/mol.
- The temperatures are those of 1951. The scale of today differs by a few hundredths of a kelvin, and we did not change the numbers.
