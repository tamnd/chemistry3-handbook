# Citation

*Chemistry 3.0, own calculation*: the ways of small pieces of ice. The program is `fetch.py` in this folder, <https://github.com/tamnd/chemistry3-handbook/tree/main/data/P6/ice-counts>, version of 2026-12-24. The files were written with Python 3.14.8 and no other package. Nothing was measured and nothing was fetched.

## What was counted

A way puts one hydrogen on each line between two neighbours, near to one of the two ends. It counts when each molecule has two hydrogens near. The edges or faces of each piece are joined: a line that leaves on the right comes in again on the left. The molecules are marked, so two ways that differ only by a shift of the whole piece are two ways.

## Files

| File | What it holds |
| --- | --- |
| `extract/sheets.csv` | Square sheets with 2 to 7 molecules on a side: the number of ways, counted row by row in whole numbers, and its N-th root |
| `extract/small-nets.csv` | Six small nets, counted way by way: two of the sheets again, eight molecules of cubic and of hexagonal ice, and two nets with other rules for problems of the chapter. The last column is the short count of Pauling for that net |
| `extract/two-by-two.csv` | All 18 ways of the smallest sheet. The columns are the eight lines, named after their two points: 1 and 2 stand above, 3 and 4 below. `line_12` is the line from 1 to 2 inside the sheet, `line_21` the one over the edge. 0 means that the hydrogen is near to the first point of the name, 1 near to the second |

## Checks

- Two programs with different plans agree: the count row by row and the count way by way both give 18 and 148.
- 18 for the smallest sheet can be found by hand (P6, Chapter 9).
- Elliott Lieb proved that the N-th root goes to (4/3)^(3/2) = 1.5396 when the sheet grows without end (`lieb1967`, abstract read). The six sheets come down towards it.
- The two pieces of real ice are so small that a ring of lines closes over the faces after two steps. Their roots are too large for this reason, and they say nothing exact about a crystal.

## Uncertainty

The numbers of ways are whole numbers and have none. The roots are rounded to five digits.
