# Citation

H. C. Dickinson, "Combustion Calorimetry and the Heats of Combustion of Cane Sugar, Benzoic Acid, and Naphthalene", *Bulletin of the Bureau of Standards* 11 (1915), 189 to 257, https://doi.org/10.6028/bulletin.252. The book reference is `dickinson1915`.

The scan is at https://nvlpubs.nist.gov/nistpubs/bulletin/11/nbsbulletinv11n2p189_A2b.pdf, read on 2026-12-23.

## What it is

Dickinson burned pure substances in a closed steel vessel that stood in 3094 g of water. A platinum wire was his thermometer: its electric resistance grows as it gets warmer. First he warmed the same water with an electric heater, to learn how much heat the whole apparatus takes for each degree. This folder has the full record of one such calibration, the full record of one burning, and the means of the paper.

## Files

| File | What it holds |
| --- | --- |
| `extract/electric.csv` | Table 2 of page 228: 31 readings of the calibration of 27 January 1913, with the time of the clock and the resistance in ohm |
| `extract/combustion.csv` | Table 13 of page 247: 18 readings of one burning of benzoic acid |
| `extract/sheets.csv` | the other numbers of the two pages that the book uses: the electric energy, the slopes, the corrected ends, the sample |
| `extract/means.csv` | the three means of pages 251 and 252 in calories of 20 degrees for 1 g weighed in air, and the joules of this calorie from page 237 |

`period` is `before`, `during` or `after` the heating. The page prints only the last digits of most readings, and the files have the whole number.

## Two typings

`extract/` was typed by rows from the page images. `typed-again/` was typed later by columns, from enlarged images of the same pages. The two are the same in each cell. One program made both, and it knew the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet.

## Uncertainty

- The paper gives 2 cal/g for each of its three means, which is about 3 parts in 10,000 for benzoic acid.
- The last digit of a reading is 0.00001 or 0.0001 ohm. That is 0.0001 K or 0.001 K.
- 72,985 J divided by 5.1023 K gives 14,304 J/K, and the page prints 14,306. The page does not say where the 2 J/K come from. The difference is 1 part in 7000. We typed what is printed.
- The page also prints a mean temperature of 32.1 degrees. We could not find it again from the resistances with the constants of the paper, so the book shows only the rise and not the temperature itself.
