# Citation

*Chemistry 3.0, own calculation*: small grids of dark and light squares. The program is `fetch.py` in this folder, <https://github.com/tamnd/chemistry3-handbook/tree/main/data/P6/small-grids>, version of 2026-12-24. The files were written with Python 3.14 and numpy 2.5. Nothing was measured and nothing was fetched.

## What was counted

Each square of a grid is dark (+1) or light (-1). Two neighbours that agree have the energy -1, and two that differ have +1, in units of the price of a neighbour. The edges are joined: a square at the right edge is a neighbour of the first square of its row, and the same holds for the columns. The temperature is kT divided by the price. The mean mark of a grid is the sum of all marks without its sign, divided by the number of squares, and then the mean over all ways with their Boltzmann factors.

## Files

| File | What it holds |
| --- | --- |
| `extract/ways.csv` | A ring of 4, a grid of 3 x 3 and a grid of 4 x 4, counted way by way (16, 512 and 65,536 ways): how many ways have a given energy and a given sum of the marks |
| `extract/four-by-four.csv` | The grid of 4 x 4 at 41 temperatures: energy for each square, mean mark, heat capacity for each square in units of k, share of the two ways in which all squares agree |
| `extract/mean-mark-by-size.csv` | The mean mark of square grids with 2, 3, 4, 6 and 8 squares on a side, counted square by square and with no chance in it. The last column is the formula for the grid without end |
| `extract/heat-by-size.csv` | The heat capacity for each square, in units of k, of grids with 4, 8, 16 and 32 squares on a side, from the closed formula for the sum over all ways of a sheet with joined edges |
| `extract/three-large-grids.csv` | Three grids of 100 x 100 squares after many rounds of the rule of Metropolis, with random numbers of a fixed start (13, 14, 15). `#` is dark and `.` is light. Rounds: 2000 at 2.0 (start all dark), 20,000 at 2.27 and 2000 at 3.5 (start by chance) |

## Checks

- `fetch.py --check` needs no other package. It counts all of `ways.csv`, `four-by-four.csv` and `heat-by-size.csv` again, and the sides 2, 3 and 4 and the sheet without end of `mean-mark-by-size.csv`. The sides 6 and 8 and the three large grids are only counted again by `fetch.py --all`, which needs numpy and some minutes.
- The count square by square and the count way by way give the same mean mark for 4 x 4, to all five digits.
- The heat capacity from the closed formula and from the count way by way agree for 4 x 4.
- The mean mark of the three large grids is 0.909, 0.416 and 0.018. The formula for the grid without end gives 0.911 at 2.0 and 0 at 3.5.

## Uncertainty

The counts have none beyond the rounding of the last digit. In a grid of 2 x 2 the two neighbours to the left and to the right are the same square, so each pair counts twice. The three large grids are one sample each, and another start gives another picture.
