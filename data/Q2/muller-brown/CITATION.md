# Citation

- **The surface.** K. Müller and L. D. Brown, "Location of saddle points and minimum energy paths by a constrained simplex optimization procedure", *Theoretica Chimica Acta* 1979, 53, 75 to 93, <https://doi.org/10.1007/bf00547608>. We have not read this paper. The constants are typed from Section 3.1 of A. Pal, "Estimating Reaction Barriers with Deep Reinforcement Learning", <https://arxiv.org/abs/2407.12453>, read on 28 December 2026. The lowest valley and the high pass that are given there, −146.7 and −40.665, agree with ours.
- **All other numbers** were computed for Chemistry 3.0 by the program `fetch.py` in this folder.

The surface is no molecule. It is a sum of four terms of two coordinates, and its heights have no unit.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/constants.csv` | The four terms $A\,\mathrm{e}^{a(x-x_0)^2 + b(x-x_0)(y-y_0) + c(y-y_0)^2}$ |
| `extract/places.csv` | The three valleys and the two passes: place, height and the two curvatures |
| `extract/walks.csv` | Five starts and three rules: the number of steps and the end |
| `extract/paths.csv` | Each step of these fifteen walks |
| `extract/factors.csv` | One start and eight factors of the fixed step |
| `extract/guesses.csv` | The curvatures that the learned walk from (−1.0, 0.8) guesses before each step |
| `extract/basins.csv` | 2475 starts on a grid. The first line has $x$, the first column has $y$, and the letter names the valley where the learned walk ends: L left, M middle, R right |
| `extract/lab-fields.csv` | The sheet of the paper lab: 400 fields with height and slopes, and where a careful walker from each field ends. Columns A to T go with $y$ from −0.10 to 1.80, rows 1 to 20 with $x$ from −1.45 to 0.925 |

The three rules are: `fixed`, a step of 0.0002 times the slope; `search`, a length that is halved until the height falls enough; `learned`, the rule of Broyden, Fletcher, Goldfarb and Shanno with no step longer than 0.2. A walk stops when the slope is below 0.001.

## Uncertainty

- The heights and places are exact to the digits that are printed.
- The number of steps and the map of the ends belong to these rules. Another rule for the length of a step, or another first guess of the curvature, gives other numbers and another map, with the same valleys.
