---
title: Summary
---

A fit walks downhill from the place where you put it. All the rest of the chapter follows from this one sentence. @fig:cur-summary has it on a card.

::: figure fig:cur-summary {fig=f5-05-summary-fitting width=1}
Six questions to a fit, and the section where each of them comes from.
:::

1. *One number for a whole plot.* The sum of squares $S$ says how far a curve misses its points. The best numbers of a model are at the lowest place of $S$ (@def:cur-sum-of-squares).
2. *A step is a share.* Each point votes with its miss, times what the curve can do about it. One step is $\sum J r/\sum J^2$, and then you look again (@der:cur-one-step). A step that leads uphill is made smaller (@alg:cur-fit).
3. *The start decides where the walk ends.* Read it from the plot. There are high plains without a slope and valleys that are not the lowest, and only other starts can show you that (@sec:cur-ten-starts).
4. *A good curve is no proof of a model.* A model with more free numbers always goes closer to the points. Look at what is left over, keep some points back, and say what the data cannot tell (@sec:cur-which-two).
5. *The ± of a program knows one set of points.* It does not know how one run differs from the next. Draw whole runs again, and you see it (@alg:cur-bootstrap).

These rules do not care whether the points come from a dye, a cup or a star. Wherever somebody lays a curve through points, you may ask the six questions.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $S = \sum_i r_i^2$ | how far a curve misses its points | when one point is much less exact than the others: then use weights |
| $\Delta = \sum_i J_i r_i/\sum_i J_i^2$ | one step for one unknown number | far from the lowest place, and where all $J_i$ are near zero |
| $k = \ln 2/t_{1/2}$ | a start for a decay, from its half-life | when you take half of the height above zero and the end is not zero |
| $1/\sqrt{1-\rho^2}$ | how much a tie makes an uncertainty larger | for ties among three numbers or more |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $r_i$ | miss of the point $i$: reading minus curve, in the unit of the signal | @sec:cur-one-number |
| $S$ | sum of squares, in the square of this unit | @sec:cur-one-number |
| $J_i$ | how fast the curve rises at the point $i$ when a number of the model grows | @sec:cur-one-step |
| $\Delta$ | a step, in the unit of the number | @sec:cur-one-step |
| $\rho$ | how strongly two numbers are tied, from −1 to 1, no unit | @sec:cur-tied |
| $K_\mathrm{M}$, $V$ | the two constants of an enzyme, µmol/L and µmol/(L s) | @sec:cur-eighteen-runs |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. When is a straight line through logarithms fair? (@sec:cur-equal-errors)
2. What do you need from each point to compute a step? (@sec:cur-one-step)
3. A program made no step and gives you your own guess back. Where does it stand? (@sec:cur-high-plain)
4. How do you find out that a valley is not the lowest one? (@sec:cur-ten-starts)
5. Why does $r^2$ climb with each free number, also with a useless one? (@sec:cur-ladder)
6. What goes into the bag: readings or runs? (@sec:cur-names-in-a-bag)
