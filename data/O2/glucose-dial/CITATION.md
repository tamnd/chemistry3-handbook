# Citation

H. S. Isbell and W. W. Pigman, "Bromine oxidation and mutarotation measurements of the alpha- and beta-aldoses", *Journal of Research of the National Bureau of Standards* 18 (1937), number 2, pages 141 to 194, https://doi.org/10.6028/jres.018.005, https://nvlpubs.nist.gov/nistpubs/jres/18/jresv18n2p141_A1b.pdf. The book reference is `isbell1937`. We read Table 3 (page 158) and Table 10 (page 179) on 2026-12-24.

## Files

- `extract/readings.csv`: Table 10, the reading of the instrument against the time, for a fresh solution of each of the two crystals of glucose, at 20 °C and at 0.2 °C.
- `extract/lines.csv`: the four lines that the authors print above the readings.
- `extract/rates.csv`: the last column of Table 10, the rate that the authors worked out for each reading.
- `extract/rotations.csv`: three rows of Table 3, joined to one row for each sugar.
- `extract/shares-and-half-lives.csv`: ours. The turn at the start and at the end follows from a line, and the half-life is log 2 divided by its rate. `fetch.py --check` works them out again.

| Column | What it holds |
| --- | --- |
| `page`, `table` | the place in the paper |
| `form` | the crystal that went into the water, `alpha` or `beta` |
| `minutes` | time since the crystals met the water; `end` is the last reading, when nothing changed any more |
| `reading_degree_s` | the reading in degrees of the sugar scale (°S), and not in degrees of an angle |
| `end_reading`, `start_minus_end`, `decimal_rate_per_minute` | reading = end_reading + start_minus_end × 10^(−decimal_rate_per_minute × minutes) |
| `degrees_per_reading` | the reading times this factor is the specific rotation |
| `alpha_start`, `beta_start`, `end` | specific rotation of the fresh solution of each form, and at the end |

The solutions had 3.9 g of glucose in 100 mL, and the tube was 4 dm long.

## Two typings, and a better check

`extract/` and `typed-again/` were typed from two pictures of the page, the second one larger. The two are the same in each cell. One program made both. The better check comes from the authors: each reading and the first one give a rate, and it is printed beside the reading. `fetch.py --check` works out all 55 rates from the typed readings. Each fits the printed rate within the rounding. No person has compared the tables with the pages yet.

## Uncertainty

- The readings have two decimals. In the first minutes the solution was still being mixed, and the authors put the first rates in brackets.
- Lines through the readings of the first and of the second crystal end at +52.70 and +52.58, so an error of a tenth of a degree is likely.
- The two sugars were weighed as pure crystals. If one crystal has a little of the other form in it, its start is wrong, and the readings cannot show it.
