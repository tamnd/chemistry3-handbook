---
title: The bands of 1958
---

**A lab on paper.** You need a pencil, a sheet with squares and a pocket calculator with a key for powers.

## The question {#sec:rpl-data-question}

In school books the bands of 1958 are perfect lines, one after one generation and two after two. The paper has more. It has samples at odd times, such as 0.3 or 1.9 generations. Do they fit the rule "one old strand, one new strand" as well? I expect that measured and computed shares differ by about ______ points.

::: lab lab:rpl-bands-of-1958 (The bands of 1958) {kind=data data=B3/bands-of-1958}

**Where the numbers come from.** The paper shows for each sample a curve, with one hill for each band. We measured the hills on a scan of the page, once with a program that lays two bells through the curve, and once by the heights of the two tops. The table has both. Take each number as good to 5 points.

| Generations | Bands | Counted band | Share, by the bells / % | Share, by the heights / % |
| ---: | --- | --- | ---: | ---: |
| 0.3 | half and heavy | heavy | 62 | 59 |
| 0.7 | half and heavy | heavy | 25 | 25 |
| 1.5 | light and half | half | 65 | 63 |
| 1.9 | light and half | half | 48 | 48 |
| 2.5 | light and half | half | 40 | 41 |
| 3.0 | light and half | half | 28 | 27 |
| 4.1 | light and half | half | 14 | 15 |

**Your work.**

1. **Look before you compute.** Which of the seven samples is nearest to the simple picture "two bands, equally strong"? What time does it have?
2. **The first two samples.** The share of the heavy band should be $2^{1-g} - 1$ after $g$ generations. Compute it for 0.3 and 0.7.
3. **The other five.** The share of the middle band should be $2^{1-g}$. Compute it for 1.5, 1.9, 2.5, 3.0 and 4.1.
4. **Draw.** Put the computed shares as a curve on paper with squares, and the measured ones as points.
5. **The time is not exact.** The paper gives the times with one digit after the point. By how much does the computed share change between 1.85 and 1.95 generations?
6. **Other plans.** For the plan *mixed*, how many bands would each sample have? Is there one sample that is enough to rule this plan out?
:::

## Compare {#sec:rpl-data-compare}

::: figure fig:rpl-data-bands {fig=b3-04-data-bands-again width=1}
Seven shares from the paper of 1958 beside the computed curves. Circles: by the bells. Crosses: by the heights.
:::

*Step 1.* The sample at 1.9 generations, with 48 percent.

*Step 2.* 62.5 and 23.1 percent. Measured: 62 or 59, and 25.

*Step 3.* 70.7, 53.6, 35.4, 25.0 and 11.7 percent.

*Step 4.* The shares by the bells lie within 6 points of the curve. By the heights one of them is 8 points away.

*Step 5.* $2^{-0.85} = 55.5$ and $2^{-0.95} = 51.8$ percent. That is almost 4 points from the rounding only, and as much as most of the differences.

*Step 6.* One band in each. So every sample with two bands after the first generation speaks against it. The five late ones all do.

Did you see a pattern in the differences? At 1.5 and 1.9 generations the measured share is too low, and at 2.5 to 4.1 it is too high. The first two belong to one experiment and the last three to another. Perhaps the time of a generation was a little off in one of them. Perhaps our reading is. *With seven points one can ask such a question, and one cannot answer it.*

## What these numbers cannot do {#sec:rpl-data-limits}

They are readings from a printed curve, not from the film. Nobody but us has read them, and a person with a ruler may get other values. They show that the old atoms stay together in one half of a helix. That this half is one *strand* is a further step. The authors took it with care, and wrote only of two "subunits" at first [@meselson1958].
