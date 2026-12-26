---
title: Fifty-Seven Lines of a Certificate
---

## A real curve {#sec:avg-real-curve}

This is the page where the 57 lines become yours. The table was measured at the National Bureau of Standards about 1970, with a gel column, for a bottle of polyethylene that is known as SRM 1475 [@nbs1475] [@ross1972]. It is a measured table. Nothing in it is simulated.

One question leads you: *can you get the two numbers of the label out of the curve, and which of the two do you trust more?*

You need paper, a ruler and a calculator. A spreadsheet helps for step 3. You do not need any polymer. Dissolving polyethylene for such a measurement takes a hot organic solvent and is a matter for a trained laboratory.

::: lab lab:avg-a-real-curve (Two averages from one curve) {kind=data data=srm-1475}

In each pair of columns the left one is $\log M$, with $M$ in g/mol. The right one is the percentage of the *mass* in chains below this $M$.

| log M | % below | log M | % below | log M | % below |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2.800 | 0.0 | 3.957 | 12.7 | 4.967 | 86.7 |
| 2.865 | 0.005 | 4.014 | 15.2 | 5.016 | 88.9 |
| 2.929 | 0.020 | 4.070 | 18.1 | 5.065 | 90.7 |
| 2.992 | 0.052 | 4.126 | 21.5 | 5.113 | 92.2 |
| 3.056 | 0.105 | 4.182 | 25.2 | 5.161 | 93.7 |
| 3.119 | 0.185 | 4.237 | 29.3 | 5.209 | 94.8 |
| 3.181 | 0.343 | 4.292 | 33.7 | 5.256 | 95.8 |
| 3.243 | 0.475 | 4.346 | 38.5 | 5.303 | 96.6 |
| 3.305 | 0.706 | 4.400 | 43.4 | 5.349 | 97.3 |
| 3.366 | 0.999 | 4.454 | 48.5 | 5.395 | 97.9 |
| 3.427 | 1.38 | 4.507 | 53.5 | 5.440 | 98.4 |
| 3.488 | 1.88 | 4.560 | 58.3 | 5.485 | 98.7 |
| 3.548 | 2.51 | 4.612 | 62.9 | 5.530 | 99.1 |
| 3.607 | 3.30 | 4.664 | 67.3 | 5.574 | 99.3 |
| 3.667 | 4.28 | 4.715 | 71.4 | 5.618 | 99.5 |
| 3.725 | 5.46 | 4.766 | 75.1 | 5.662 | 99.7 |
| 3.784 | 6.87 | 4.817 | 78.5 | 5.705 | 99.8 |
| 3.842 | 8.56 | 4.868 | 81.6 | 5.789 | 99.9 |
| 3.900 | 10.50 | 4.918 | 84.4 | 5.87 | 100.0 |

1. *Draw the climb.* Draw the curve on the axes of @fig:avg-lab-axes. Where is it steepest? Which molar mass belongs to this place? Is one of the averages of the label there?
2. *Eight strips.* Cut the curve at $\log M =$ 2.800, 3.427, 3.725, 4.014, 4.292, 4.560, 4.868, 5.161 and 5.87. For each strip write down the share $w$ of the mass, the molar mass $M$ in the middle of $\log M$, then $w/M$ and $wM$. Sum the last two columns. What are $M_\mathrm{n}$ and $M_\mathrm{w}$?
3. *All strips.* Do the same with all 56 strips. (The table is in the data folder of the book as a file for a spreadsheet.) How far are you from the label now?
4. *The edge.* Take the upper edge of each strip in place of its middle, and sum again.
5. *The short foot.* Leave out all chains below $\log M = 3.243$, and divide by the mass that is left. By how much does each average move?
6. *Judge.* Which of your two numbers would you defend before a buyer? Write two sentences.

:::

::: figure fig:avg-lab-axes {fig=m1-03-datalab-axes width=1}
Axes for step 1. The first three and the last three points are drawn for you. Data from [@nbs1475].
:::

## Compare {#sec:avg-real-curve-compare}

**The climb.** The steepest step goes from 4.400 to 4.454, near 26,700 g/mol, and the next step is nearly as steep. Neither average is there. The number average lies to the left, the mass average to the right.

**Eight strips.** Your table should look like that of @fig:avg-eight-strips. The sums give $M_\mathrm{n} = 15{,}900$ g/mol and $M_\mathrm{w} = 55{,}300$ g/mol. The first is 13 percent below the label and the second 4 percent above it. If your sums differ in the third digit, this comes from rounding, and it does not matter.

**All strips.** Now you have 16,800 and 50,000 g/mol. These are 8 and 6 percent below the label. So the mass average got *worse*? No. With eight strips it was too high because the last strip was so wide, and it came near the label by luck. Two errors can shake hands. With 56 strips the errors of the wide strips are gone, and what is left is something else.

**The edge.** With the upper edge you get 17,900 and 53,000 g/mol. These are 2 percent and 0.2 percent below the label. The authors printed 17,900 and 52,900 for the sum over their own table. So the choice between the middle and the edge is worth as much as the whole gap. Neither choice is a crime. But you have to say which one you took.

**The short foot.** You have thrown away less than half a percent of the mass. The number average jumps from 16,800 to 17,800. The mass average goes from 50,000 to 50,200, and nobody would see it.

**Judge.** Most people defend the mass average here. The gel found nearly the same as the light, and the foot of the hill cannot hurt it. But this holds for *this* curve. A little dust of giant chains would hurt the mass average and not the other one. We would write: "$M_\mathrm{w}$ is about 50,000 to 53,000 g/mol, and $M_\mathrm{n}$ is about 17,000 to 18,000 g/mol. Both come from the gel curve. The second hangs on where the curve was cut off at the short end."

**What stays open.** The masses on the axis come from the calibration, and nobody can check this with the table by itself. If the calibration is wrong by 5 percent, your sums are wrong by 5 percent, and all your care with the strips does not notice.

## Change one thing {#sec:avg-real-curve-change}

Suppose that the bottle stood in the sun for some years. Suppose that each chain above $\log M = 5.161$ broke once, just in its middle, and that nothing else happened. Take your table with eight strips. Which entries change? Guess first: which average will notice?

Do the sum before you read on. Only the last strip changes. Its mass stays 6.3 percent, and its molar mass is halved, from 328,000 to 164,000 g/mol. So its $wM$ falls from 20,600 to 10,300, and $M_\mathrm{w}$ falls from 55,300 to 45,000 g/mol, by nearly a fifth. The number average goes from 15,950 to 15,900, and nobody could measure this. There were so few of these chains that even twice as many are nothing in the count. A method that counts chains would say that the bottle is as good as new.
