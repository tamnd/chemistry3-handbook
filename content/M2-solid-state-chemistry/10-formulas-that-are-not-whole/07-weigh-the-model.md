---
title: Weigh the model
---

**Not yet tested by a person.** A program computed the numbers in "Compare". This lab needs a pencil, squared paper, a ruler and a calculator. We think that it takes 45 minutes.

::: lab lab:fex-weigh-the-model (Weigh the model) {kind=data data=M2/wustite-cells}

**The question.** Six crystals of wüstite were weighed and measured in 1933 [@jette1933]. Are places for iron empty in them, or was oxygen added? I expect that the measured densities are on average ______ g/cm³ away from the right model.

You need @fig:fex-lab-weigh on paper. The molar masses are 55.845 g/mol for iron and 15.999 g/mol for oxygen.

1. Compute $x$ for each of the six samples, and fill the fourth column.
2. Compute the volume of the cell in cm³. An edge of 429.97 pm is $4.2997 \times 10^{-8}$ cm. Keep five digits.
3. Compute the density with empty places for iron (@eq:fex-empty). Two samples are enough by hand. For all six a table on a computer is faster.
4. Divide by $1 - x$, and you have the density with added oxygen (@eq:fex-added).
5. Take "measured minus computed" for both models, and write the mean into the last line. Which model stays?
6. Draw the edge against $x$ on squared paper. Lay the ruler through the points. By how many picometres does the edge fall when $x$ grows by 0.01?
7. Follow your line to $x = 0$. Which edge do you read there? How far away is the nearest sample?
:::

::: figure fig:fex-lab-weigh {fig=m2-10-lab-weigh-the-model width=1}
The sheet for the lab, with the numbers of the six records [@jette1933].
:::

## Compare {#sec:fex-weigh-compare}

Finish your own table before you read on.

| $x$ | Measured | Places for iron empty | Oxygen added |
| ---: | ---: | ---: | ---: |
| 0.056 | 5.72 | 5.74 | 6.08 |
| 0.056 | 5.73 | 5.74 | 6.08 |
| 0.068 | 5.66 | 5.72 | 6.14 |
| 0.071 | 5.64 | 5.71 | 6.14 |
| 0.082 | 5.62 | 5.68 | 6.19 |
| 0.089 | 5.61 | 5.66 | 6.21 |

*The decision.* With empty places the mean difference is $-0.04$ g/cm³, and with added oxygen it is $-0.48$. The first model stays. And look down the columns: the measured density *falls* with $x$, as in the first model, and in the second one it would have to rise. So the trend decides too, and it needs no exact scale.

*The rest.* All six measured values are a little too low, by 0.1 to 1.2 percent. Pores would do this. We do not know whether it was pores.

*The edge.* It falls by about 0.57 pm for each 0.01 in $x$. At $x = 0$ the line gives 433 pm. The nearest sample is at 0.056, so this value is a guess with a ruler.

## What this lab leaves out {#sec:fex-weigh-out}

*An old unit.* In 1933 the lengths from X-rays were given in a unit that was later found to be about 0.2 percent off. We do not know whether the database has corrected it. If not, all densities of the models are about 0.6 percent too high. Then the first model fits even better, and the second one still fails.

*Clusters.* Both models are too simple. In real wüstite some iron ions sit in small holes (@sec:fex-clusters). They are part of the count of iron, and so the density does not see them.
