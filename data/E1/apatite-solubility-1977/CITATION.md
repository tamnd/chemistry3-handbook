# Citation

H. McDowell, T. M. Gregory and W. E. Brown, "Solubility of Ca5(PO4)3OH in the System Ca(OH)2-H3PO4-H2O at 5, 15, 25, and 37 °C", *Journal of Research of the National Bureau of Standards A* 81 (1977), 273-281, Table 8 on page 276, <https://doi.org/10.6028/jres.081a.017>. The book reference is `mcdowell1977`.

## Files

| File | What it holds |
| --- | --- |
| `extract/table8.csv` | nine solutions in water that are saturated with hydroxylapatite at 37 °C: the pH, the calcium and the phosphorus in mmol/L, each with the standard error of the source |

Three columns of the table are left out: the acid at the start, the ionic strength, and the solubility product, which is 2.35 times ten to the power of minus 59 in each row.

## Two typings

`typed-again/` was typed column by column from the picture of the page, in the order of the page. `extract/` has the rows from the text layer of the file, in the order of the pH. The two agree. `fetch.py` also computes the solubility product of each row with a model of its own and finds nearly the same number nine times, so a wrong digit would show. No person has compared the table with the page yet.

## Uncertainty

- The table has "adjusted quantities": the authors moved each reading a little, inside its error, so that all nine give the same solubility product. The readings before this step are in Table 4 of the paper.
- The mineral was pure and made in the laboratory. The mineral of a tooth has carbonate and other ions in it and dissolves more easily.
- The solutions had at least 7 days with the solid. In a mouth no drink has that time.
