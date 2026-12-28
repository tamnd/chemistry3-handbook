---
title: Twelve real curves
---

**A lab on paper.** You need a pencil, a ruler and a pocket calculator with keys for powers and logarithms.

## The question {#sec:pcr-curves-question}

Two ways lead to the yield. One compares *glasses*, and the other one follows *one curve*. Do both give the same number? I expect ______ from the ladder and ______ from the curve.

::: lab lab:pcr-real-curves (Twelve real curves) {kind=data data=B3/real-curves}

Gregory Boggy and Peter Woolf let twelve glasses run for forty cycles and published every reading [@boggy2010]. The text in the glasses is a random one that they made up. It belongs to no person and to nothing that lives. The glasses are six pairs of twins.

**Table 1. The ladder.** The cycle in which the light above the ground crosses 0.1, as the authors found it.

| Copies at the start | First twin | Second twin |
| ---: | ---: | ---: |
| 5000 | 26.42 | 26.59 |
| 50,000 | 22.80 | 22.53 |
| 500,000 | 18.95 | 18.76 |
| 5,000,000 | 15.99 | 15.93 |
| 50,000,000 | 12.22 | 12.26 |
| 500,000,000 | 8.90 | 8.63 |

**Table 2. One curve.** The light of the first twin with 5,000,000 copies. Its ground is 0.1915.

| Cycle | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Light | 0.2051 | 0.2192 | 0.2460 | 0.2933 | 0.3743 | 0.5008 | 0.6504 |

**Your work.**

1. **Means.** Take the mean of each pair of twins. How far apart are two twins at most?
2. **The ladder.** Take the first and the last mean. By how many cycles does one factor of ten move the crossing point? Which yield is this?
3. **Step by step.** Now write down the five steps between neighbours. With the best yield of all, $y = 1$, a tenfold step is 3.32 cycles. Is one of your steps not possible?
4. **The curve.** Subtract the ground from each reading in Table 2. Divide each result by the one before.
5. **Compare.** What does the curve say about the yield, and where on the curve?
6. **A doubt.** Suppose that the steps of the ladder were ninefold and not tenfold. Which yield follows from the slope of step 2?
:::

## Compare {#sec:pcr-curves-compare}

::: figure fig:pcr-real-curves {fig=b3-12-data-real-curves width=1}
All twelve curves above their ground, on a log scale, with the line at 0.1. Twins have the same colour [@boggy2010].
:::

*Step 1.* The means are 26.51, 22.67, 18.86, 15.96, 12.24 and 8.77. Twins differ by 0.27 cycles at most.

*Step 2.* $(26.51 - 8.77)/5 = 3.55$ cycles for a factor of ten. So $1 + y = 10^{1/3.55} = 1.91$, and the yield is 0.91. The best straight line through all twelve points gives 3.51 and 0.93.

*Step 3.* The steps are 3.84, 3.81, 2.90, 3.72 and 3.47 cycles. The third one is *too short*. In 2.90 cycles nothing can grow by more than $2^{2.90} = 7.5$. So between 500,000 and 5,000,000 copies there was no factor of ten, in both twins. Most likely the glasses with "500,000" had more than that, for they cross 0.4 cycles earlier than the straight line asks, and the step before them is long. Nobody sees this in the curves. You found it with one subtraction.

*Step 4.* Above the ground stand 0.0136, 0.0277, 0.0545, 0.1018, 0.1828, 0.3093 and 0.4589. The factors are 2.04, 1.97, 1.87, 1.80, 1.69 and 1.48.

*Step 5.* There is no single yield in this curve. The factor falls from cycle to cycle, and at the line of 0.1 it is about 1.8. The first factor is above two, and this is not possible either. It comes from the ground: an error of 0.001 in it changes the smallest number by seven percent and the largest by a quarter of a percent.

*Step 6.* $9^{1/3.55} = 1.86$. A ladder with ninefold steps turns a yield of 0.86 into a false 0.91.

So why do the two ways differ? They ask different questions. The ladder asks how much one glass is ahead of the other *in all the cycles before* the line. The curve asks how fast it grows *at* the line, and there the growth is already getting slower. And each way has its own weak spot. For the ladder it is the person or the robot who made the steps. For the curve it is the ground. When two ways with different mistakes give 0.93 and 0.8 to 0.9, the honest result is "about 0.9".

## What these numbers cannot do {#sec:pcr-curves-limits}

They come from one instrument, one mixture and one text. The next text has another yield. And the numbers of copies at the start are what the authors *meant* to put in. Step 3 shows that this is not always what was in it.
