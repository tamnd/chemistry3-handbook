# Citation

N. S. Osborne, E. C. McKelvy and H. W. Bearce, "Density and thermal expansion of ethyl alcohol and of its mixtures with water", *Bulletin of the Bureau of Standards* **9**, 327-474 (1913). doi:[10.6028/bulletin.215](https://doi.org/10.6028/bulletin.215).

The book reference is `osborne1913` in `refs/osborne1913.yaml`.

## What was measured

The authors dried and distilled ethanol, weighed it with water into mixtures, and measured the density of 24 compositions at 25 °C: near 2, 5, 6, 10, 15, 20 and so on to 95, 98, 99 and 100 percent by weight (Table XLVIII). They also measured how the mixtures expand. From this they computed a table with a row for each percent and a column for each of several temperatures, partly with graphs and partly with formulas (Table XLIX). The density is relative to water at 4 °C and has the same number in g/mL. The liquids were saturated with air. The temperatures are those of the International Hydrogen Scale.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-49.csv` | 424 and 425 | Table XLIX, only the column of 20 °C: grams of ethanol in 100 g of the mixture, density at 20 °C |

## Two typings

A program took the first typing from the text layer of the scan. The rows of 4 and 98 percent have marks over the digits there, and were set after a look at the page. The second typing, in `typed-again/`, was read from pictures of the pages, and the two are the same. An earlier reading by a program, for the plan of the chapter, gave 0.80549 at 93 percent. That is the number of the next column, for 25 °C. The column of 20 °C has 0.80983, and the neighbours agree with it. No person has compared the files with the paper yet. `fetch.py --check` computes the volume of 500 mL of water with 500 mL of ethanol from the file.

## Uncertainty

- The authors find it "difficult to account for any error greater than .00004" (page 428).
- Rows between the 24 measured compositions are interpolated. An error in a measured composition moves its neighbours too, so the rows are not independent.
