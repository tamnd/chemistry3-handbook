# Citation

Theodore William Richards and Roger Clark Wells, *A Revision of the Atomic Weights of Sodium and Chlorine*, Carnegie Institution of Washington, Publication 28, April 1905. <https://archive.org/details/revisionofatomic00richuoft>. The reference of the book is `richards1905`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/ratios.csv` | page 65, the table of the final results | ten experiments: the mass of silver in g, the mass of the silver chloride from it in g, and the chloride from 100 parts of silver as the authors print it |

The column `exp` is the number of the experiment in the book. The column `way` says how the chloride was weighed: "filter" is a crucible that holds the solid back, "dish" is a dish of quartz that the solid never left. The masses are corrected for the lift of the air.

## Two typings

The numbers were taken from the text layer of the scan, and a second time from the picture of page 65; `typed-again/` has this second typing. The same reader did both. No person has compared the table with the page yet. The sums of the two columns agree with the totals that the authors print, 82.66887 g and 109.83951 g.

## Uncertainty

The authors give a "probable error" of about 0.0005 for the mean of the last column, and they add that it gives no clue to constant errors. The scatter of the ten values is computed by `fetch.py`.
