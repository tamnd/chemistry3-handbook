---
title: Flashes in the dark
---

Squares of paper were made for this chapter. Atoms were not. In 1910 Ernest Rutherford and Hans Geiger counted flashes on a small screen, one for each particle that a weak source sent out. They wanted to know if the atoms fall apart by nothing but chance [@rutherford1910]. Volume F1 tells the story and shows their table (@xp:cha-rutherford-geiger). You now ask the table a sharper question.

::: lab lab:thr-flashes (Is it chance, and nothing else?) {kind=data data=F1/rutherford-geiger-1910}

All the work here is with numbers. There is no source, and none is needed.

If a flash comes by pure chance, how wide is the count? The atoms are many, and each has a tiny chance to fall apart in the next seconds. F1 found the rule for this case (@der:cha-rare): the variance, the square of the spread, is equal to the mean. So one single number tests the idea:
$$ \text{ratio} = \frac{\text{variance of the counts}}{\text{mean of the counts}}. $$

Pure chance gives 1. If the atoms took turns, as people at a counter do, the counts would be too even, and the ratio would be below 1. If one atom could set off its neighbours, the flashes would come in bursts, and the ratio would be above 1.

**The table.** In 2608 intervals of 7.5 seconds they counted 10,097 flashes. The paper gives the table in four parts, for four lengths of the paper tape.

| Part | Intervals | Flashes | Mean | Variance | Ratio |
| ---- | --------: | ------: | ---: | -------: | ----: |
| 1 | 792 | 3179 | 4.014 | 3.794 | |
| 2 | 596 | 2334 | 3.916 | 3.778 | |
| 3 | 632 | 2373 | 3.755 | 3.676 | |
| 4 | 588 | 2211 | 3.760 | 3.441 | |
| All | 2608 | 10,097 | 3.872 | 3.695 | |

1. Compute the five ratios.
2. A ratio from few intervals strays by itself. For $n$ intervals it strays by about $\sqrt{2/n}$ (the same reason as in @der:sca-s-of-s). Compute this for each part and for all.
3. Draw the ratios as points, and draw a bar of one spread to each side. How many bars touch the line at 1?
4. Is there a sign that the atoms take turns, or that they set each other off?

:::

Do it before you read on. @fig:thr-flashes-ratio has the drawing.

::: figure fig:thr-flashes-ratio {fig=p6-01-flashes-ratio width=1}
Variance divided by mean for the four parts and for all intervals. Points: from the counts of 1910. Bars: one spread, $\sqrt{2/n}$, to each side. The line at 1 is pure chance. Data: Rutherford and Geiger 1910, our calculation.
:::

::: example ex:thr-flashes (All 2608 intervals)
The mean is $m = 10{,}097/2608 = \qty{3.872}{}$, and the variance is $\sigma^2 = \qty{3.695}{}$. So the ratio is
$$ \frac{\sigma^2}{m} = \qty{0.954}{}, $$
and with $n = \qty{2608}{}$ intervals it may stray by
$$ \sqrt{\frac{2}{n}} = \qty{0.028}{}. $$
The gap to 1 is 0.046, or 1.7 spreads. A gap of this size or more comes by chance about once in ten times.

*Look back.* All five ratios are a little below 1. Only two of the five bars reach the line, those of parts 2 and 3. The four parts are independent, and with pure chance four of four fall on the low side once in 16 times. This is a hint and not a proof. There is a dull reason for such a hint: two flashes that come at almost the same moment look like one, so the largest counts are cut a little. The authors themselves speak of the flashes that an eye can miss.
:::

What did the test show? Not that the atoms obey a law of large numbers. They have none to obey. It showed that nothing else is going on: no turns, no bursts, and no memory. And it did so with counts of about four, where every single interval is unpredictable.

This is also how a chemist counts today. A detector for X-rays counts pulses, and the root of the count is its honest error. If the ratio of variance to mean is far above 1, look for a fault of the instrument before you look for new laws of atoms.
