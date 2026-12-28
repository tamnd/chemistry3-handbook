# Citation

- B. Hellenkamp, S. Schmid and others, "Precision and accuracy of single-molecule FRET measurements: a multi-laboratory benchmark study", *Nature Methods* 15, 669-676 (2018), doi:10.1038/s41592-018-0085-0. The main text was read in the archive Europe PMC on 2026-12-28.
- The same authors, the earlier form of the paper: arXiv 1710.03807, <https://arxiv.org/abs/1710.03807>, read on 2026-12-28. Its Tables 3 and 4 are the source of all rows.

## Files

| File | What it holds |
| --- | --- |
| `extract/strings.csv` | eight strings of DNA with two dyes: number of values, mean share of the transfer, spread between the values, distance and its spread, and the distance of a model of the string |
| `extract/pairs.csv` | the four pairs of dyes with their reach, and for two of them the parts from which the reach was computed |

## What to know before you use it

- The tables are those of the earlier form of the paper. The supplement of the printed paper has a newer table, which we could not open. The two reaches of 6.26 and 6.80 nm stand in the printed text too.
- The paper calls the strings with 15 base pairs "hi" in the earlier form and "mid" in the printed form.
- The 19 values for pairs 1 and 2 come from 16 laboratories, because some of them measured with two methods.
- The distances in the table are means of the distances of each laboratory. They are not the distance that belongs to the mean share. For pair 3 with 23 base pairs the two differ by 0.6 nm.
- The overlap is in nm⁴ L/(mol cm), and the coefficient of the taker is in L/(mol cm).
- The reaches of pairs 3 and 4 were taken from the literature by the authors.

## Uncertainty

The spreads are standard deviations between the values. They hold the scatter between the laboratories and not the doubt of the reach, which the paper gives as 7 percent for pairs 1 and 2. Only 4 to 7 values stand behind pairs 3 and 4. The model distances have their own doubts, also in the table.
