---
title: Your own scale
---

## The question {#sec:ipr-your-own-scale}

Can you make a scale for solvents from one table, and then use it to look into the pass of another molecule? You need paper with squares, a pencil, a ruler and a calculator that knows logarithms.

::: lab lab:ipr-y-by-hand (Your own $Y$, and two slopes) {kind=data data=O1/solvent-1948 materials="none"}

**The data.** All constants are for the reaction with the solvent, in $10^{-5}$ per second. *tert*-Butyl chloride and bromide are at 25 °C, and 2-bromopropane is at 55 °C. The chloride is from Circular 510 [@nbs1951], and the bromides are from a paper of 1948 [@cooper1948].

| Ethanol by volume | *tert*-Butyl chloride | *tert*-Butyl bromide | 2-Bromopropane |
| --- | --- | --- | --- |
| 100 % | 0.00970 | 0.45 | 0.0173 |
| 90 % | 0.173 | | |
| 80 % | 0.924 | 37.0 | 0.236 |
| 70 % | 4.07 | | |
| 60 % | 12.7 | | 0.667 |
| 50 % | 36.7 | | |
| 40 % | 129 | | |

**The steps.**

1. Before you compute: which of the two bromides will have the steeper line? Write it down, with a reason.
2. Compute $Y = \lg(k/k_{80})$ for the seven liquids from the column of the chloride.
3. Compute $\lg(k/k_{80})$ for the two bromides in the same way, each with its own constant in 80 % ethanol.
4. Draw both bromides against $Y$, and add the line with the slope 1.
5. Read the slopes. For 2-bromopropane read two slopes, one on each side of zero.
6. Foretell the constant of *tert*-butyl bromide in 60 % ethanol, and say how far you trust it.

:::

## What comes out

::: figure fig:ipr-data-lab-y-by-hand {fig=o3-11-data-lab-y-by-hand width=1}
The answer of the data lab. Open rings are the two bromides, and the thin line has the slope 1.
:::

Draw your own graph before you look at @fig:ipr-data-lab-y-by-hand. You should have found $Y$ of −1.98, −0.73, 0, 0.64, 1.14, 1.60 and 2.14. The slope of *tert*-butyl bromide is 0.97, and 2-bromopropane has 0.57 and then 0.40.

For step 6 the line gives $\lg k/k_{80} = 0.97 \times 1.14 = 1.10$, so the constant is $37.0 \times 12.7 = 470$, in $10^{-5}$ per second. How far can you trust it? The slope comes from two points on *one* side of zero, and you go to the other side. An error of 0.05 in the slope is 0.06 in the logarithm, so about 14 % in the constant. That the line goes on straight is an assumption, and 2-bromopropane shows that it can fail.

**What the graph does not say.** The bromides differ in their temperature as well. A slope at 55 °C is a little smaller than the same slope at 25 °C, because a difference of energies counts less at a higher temperature. For *tert*-butyl bromide the same paper has two constants at 55 °C, and they give 0.92 in place of 0.97. So temperature explains a small part of the difference between the bromides, and by far not all of it.
