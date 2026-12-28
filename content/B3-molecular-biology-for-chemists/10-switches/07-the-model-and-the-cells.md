---
title: The model and the cells
---

**A lab on paper.** You need a pencil and a pocket calculator with a key for powers and one for logarithms.

## The question {#sec:swi-cells-question}

The bag of slips had to follow our rule, for we made it so. Living cells have no such duty. People have counted the repressors in cells and measured how far a gene was turned down, for three places that hold the repressor well, less well and badly. *Can one measured number foretell the next five?* I expect that the foretold shares are right within a factor of ______.

::: lab lab:swi-model-and-cells (The model and the cells) {kind=data data=B3/repressors-and-genes}

These numbers are measured [@razomejia2018]. The share is the product with the repressor divided by the product without it, and there is no sugar. "Hands" are pairs of protein chains. Each pair can hold one place, and a whole repressor has two of them. The scatter is that of the single runs.

| Hands in a cell | Place B: share | Scatter | Place C: share | Scatter |
| ---: | ---: | ---: | ---: | ---: |
| 22 | 0.166 | 0.017 | 0.933 | 0.081 |
| 60 | 0.043 | 0.008 | 0.854 | 0.066 |
| 124 | 0.027 | 0.004 | 0.785 | 0.072 |
| 260 | 0.015 | 0.003 | 0.624 | 0.079 |
| 1220 | 0.0065 | 0.0025 | 0.232 | 0.028 |
| 1740 | 0.0064 | 0.0028 | 0.181 | 0.023 |

Take $N = 4.6$ million wrong places, and the short form of @eq:swi-fold-change.

**Your work.**

1. **One number.** For place B take the first line and nothing else. Compute the weight from the share, and from it the weight of *one* pair of hands.
2. **The energy.** By how many $RT$ is place B better than a wrong place? Use @eq:swi-weight.
3. **Foretell.** Compute the share at place B for the other five lines. Cover the table while you do it.
4. **Compare.** Where is the model within two scatters of the measured value? Is it too high or too low elsewhere?
5. **The other place.** For place C take the *last* line and nothing else. Foretell the five lines above it.
6. **The gap.** By how many $RT$, and how many kJ/mol at 37 °C, is place C worse than place B?
:::

## Compare {#sec:swi-cells-compare}

::: figure fig:swi-data-fold-change {fig=b3-10-data-fold-change width=1}
The measured shares, and the lines of the model. Each line was fixed by one point, the one with a ring around it. The bars are the scatter of the runs. Measured [@razomejia2018]; the lines are ours.
:::

*Step 1.* $1/0.166 - 1 = 5.02$, and for one pair of hands $5.02/22 = 0.228$.

*Step 2.* $\ln(0.228 \times 4.6 \times 10^6) = 13.9$. Place B is better by $13.9\,RT$, or 36 kJ/mol.

*Step 3 and 4.*

| Hands | Foretold | Measured | |
| ---: | ---: | ---: | --- |
| 60 | 0.068 | 0.043 | too high by three scatters |
| 124 | 0.034 | 0.027 | within two |
| 260 | 0.017 | 0.015 | within one |
| 1220 | 0.0036 | 0.0065 | too low, within two |
| 1740 | 0.0025 | 0.0064 | too low, within two |

The first foretold number is seven hundredths, the last one a few thousandths, and the model stays within a factor of 2.6. *One number foretold how the others fall.*

*Step 5.* $1/0.181 - 1 = 4.52$, or 0.0026 for one pair. The foretold shares are 0.95, 0.87, 0.76, 0.60 and 0.24. Each of them agrees with the table within one scatter.

*Step 6.* The energy is $9.4\,RT$, so place C is worse by $4.5\,RT$. This is 12 kJ/mol. A few other letters on 20 make the difference between a gene that is nearly shut and one that is hardly touched.

## Is the model wrong at place B? {#sec:swi-cells-doubt}

Look at the two ends, for they have different reasons.

*At 60 hands the model is too high.* But how sure is the 60? The authors give 60 ± 20. With 80 hands the model says 0.052, and this is within two scatters. The first line has the same trouble, with 22 ± 4. When a line stands on one point, it carries the error of this point through the whole figure.

*At the right end the model is too low.* There the gene makes nearly nothing, and the light of the cells themselves has to be taken off. A mistake of three thousandths in this step is as large as the number that one looks for. A second group had measured the same place seven years before with another method [@garcia2011]. They found 0.0057 and 0.0046 at about the same numbers of hands. *This is less, and still more than the model says.* So perhaps something is left even when the place is taken. Our data cannot settle it.

And what would you do better? Do not trust one point. Fit all six at the same time, and give the sure ones more weight. The authors did this with the older data and found $13.9\,RT$ for place B and $9.7\,RT$ for place C. Then they fixed the two constants of the sugar with one kind of cell, and foretold the curves against the sugar for all the others.
