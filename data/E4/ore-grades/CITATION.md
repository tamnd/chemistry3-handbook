# Citation

Three kinds of sources stand in this folder.

- Dennis P. Cox and Donald A. Singer (editors), *Mineral Deposit Models*, U.S. Geological Survey Bulletin 1693, 1986, Appendix B, *Summary statistics of grade-tonnage models*, by Donald A. Singer, pages 293 to 302, <https://pubs.usgs.gov/bul/1693/report.pdf>. In the references of the book it is `cox1986`.
- David A. John (editor), *Porphyry Copper Deposit Model*, U.S. Geological Survey Scientific Investigations Report 2010-5070-B, 2010, <https://pubs.usgs.gov/sir/2010/5070/b/pdf/SIR10-5070B.pdf>. It gives the grade of copper that the chapter uses, 0.44 percent, the mean of 422 deposits (compiled in 2008). In the references of the book it is `john2010`.
- U.S. Geological Survey, *Mineral Commodity Summaries*, the two pages on copper of the editions 2020 to 2026, as <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf>. In the references of the book they are `usgscopper2020` to `usgscopper2026`.

## Files

| File | What it holds |
| --- | --- |
| `extract/ore-types.csv` | 17 rows for 14 types of deposit: the metal, the mean grade with its spread and the number of deposits, the size with its spread, and the printed page |
| `extract/copper-reserves.csv` | The reserves of copper in the world by seven editions of the summaries, and the copper mined in seven years |

In `ore-types.csv` the columns `grade_mean` and `grade_sd` are as the report prints them. The column `grade_kind` says whether this is a percent, the logarithm to the base ten of a percent, or the logarithm of grams per tonne. The size is always the logarithm of tonnes. The column `metal_ppm` is ours: the grade as ppm of the *metal*. The report gives tungsten as $WO_3$ and chromium as $Cr_2O_3$.

In `in_the_table` stands `yes` for a row of the table in Chapter 12 of Volume E4, and `extra row` for the three rows of its last question. For porphyry copper the table takes the size from here and the grade from the report of 2010.

In `copper-reserves.csv` the edition of a year prints the reserves, an estimate for the year before, and the count for the year before that. We take the count when there is one. For 2025 there is only the estimate.

We typed the values by hand from the text of the pages. Then `fetch.py --check DIR` found them a second time in the text of the files. A program did both. No person has compared the tables with the reports yet.

## Uncertainty

- The spread is large. The standard deviation of the grade is 0.2 to 0.55 in the logarithm, which is a factor of 1.6 to 3.5. For the size it is 0.5 to 1.3, a factor of 3 to 20.
- The mean of logarithms is the typical deposit in the middle and not the total metal divided by the total rock.
- The numbers are from 1986 and before. For porphyry copper the mean was 0.54 percent then, 0.49 percent in 2002 and 0.44 percent in 2008.
- Only deposits that somebody measured are in the tables. Rock that did not pay is missing.
- The reserves of copper are rounded by the source to 10 million tonnes, and the copper mined to 0.1 million tonnes. The source gives no error.
