---
title: Summary
---

One reaction ended in a storm on the screen, and the glass was calm. The equations were right and the program was right. The step was too long. @fig:mny-summary has the way of this chapter in five cards.

::: figure fig:mny-summary {fig=f5-08-summary-many width=1}
From a list of steps to a run that you can test.
:::

1. *The list writes the equations.* The left side of a step gives its rate, and both sides give the changes. Four lines of rules do it for any list (@alg:mny-network).
2. *The fastest part rules the step.* A step that looks only at its beginning may not be longer than $2/\lambda$ (@der:mny-longest-step), even if the fast part has long been over.
3. *Look from the end.* A step with the slope at its end has an equation to solve, and it stays calm (@der:mny-implicit). Calm is not exact.
4. *Let the program choose.* One long step and two halves show the error, and the error chooses the next length (@alg:mny-step-control). The tolerance is for one step and not for the answer.
5. *Test with sums, and know what they cannot see.* Each balanced step keeps its atoms, whatever the constants are (@law:mny-atoms-stay). A wrong constant, a step that is too long and a missing step all pass this test.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $\dfrac{\mathrm{d}c_i}{\mathrm{d}t} = \sum_j \nu_{ij} r_j$ | from a list of steps to the slope of each substance | when a line of the list is no single step, but a sum of several |
| $h < \dfrac{2}{\lambda}$ | the longest safe step from the beginning, for the largest speed $\lambda$ | it promises calm, and not a small error |
| $y_{n+1} = \dfrac{y_n}{1 + kh}$ | one step from the end, for a decay | too high for long steps |
| $h_{\text{new}} = \dfrac{0.9\,h}{\sqrt{m}}$ | the next length, when the error was $m$ times what you allow | only for a method whose error of one step grows with $h^2$ |
| best $= 2 \times$ (two halves) − (one step) | a better answer without more work | when the step is so long that $h^2$ no longer rules |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $\nu_{ij}$ | change of substance $i$ in step $j$, without a unit | @sec:mny-left-side |
| $r_j$ | rate of step $j$; here shares per second, for the air particles in 1 cm³ per second | @sec:mny-left-side |
| $h$ | length of a step in time, in s | @sec:mny-nine-seconds |
| $\lambda$ | speed with which a small push dies out, in 1/s | @sec:mny-two-speeds |
| $m$ | error of a step, in units of what you allow, without a unit | @sec:mny-tolerance |
| $x$ in @eq:mny-sun | height of the sun, from 0 at the horizon to 1 overhead | @sec:mny-air-day |
| `[][]float64` | a slice of slices: a table with rows and columns | @sec:mny-in-go |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Which side of a step gives the rate, and what do you need both sides for? (@sec:mny-left-side)
2. A speed of 1000 per second: how long may a step from the beginning be? (@sec:mny-longest)
3. Why does the sum of all amounts stay right in a storm? (@sec:mny-why-so-late)
4. Why can a decay never go below zero, if you look from the end? (@sec:mny-from-the-end)
5. How does a program notice that a step was too long, without the right answer? (@sec:mny-two-halves)
6. Which fault does no test find? (@sec:mny-air-blind)
