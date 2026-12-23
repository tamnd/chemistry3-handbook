---
title: Improve the Larger One
---

A laboratory has some money left at the end of the year. The old instrument scatters by 1 percent, and a new one would scatter by 0.1 percent. The samples scatter by 5 percent, as they always did. Should they buy it?

## A square corner again {#sec:qst-square}

The luck of the spoon does not know about the noise of the detector. The two causes are separate, so they stand at right angles, as in @fig:qst-two-scatters.

::: figure fig:qst-two-scatters {fig=a1-01-two-scatters-one-square width=1}
The scatter of the sampling lies flat, the scatter of the method stands on its end, and the long side is what you see in your results. Left with 5 percent and 1 percent, right with 5 percent and 0.1 percent.
:::

::: law law:qst-two-scatters (Two scatters) {evidence=lab:qst-two-colours lean="none: a measured statement about samples and methods; its mathematics is law:prp-squares of Volume F3"}
If the luck of the sampling and the errors of the method are separate, the squares of their standard deviations add:
$$ s^2 = s_\text{samp}^2 + s_\text{meth}^2 . $$ {#eq:qst-two-scatters}
:::

With the old instrument $s = \sqrt{5^2 + 1^2} = 5.10$ percent. With the new one $s = \sqrt{5^2 + 0.1^2} = 5.00$ percent. The new instrument is ten times better, and the result is better by one fiftieth. @fig:qst-better-instrument puts it beside two other ways to spend the money.

::: figure fig:qst-better-instrument {fig=a1-01-better-instrument-no-help width=1}
What helps? Three ways to spend the money, and the scatter that is left. The first bar is today, with 5 percent from the sampling and 1 percent from the method.
:::

If they take four samples and not one, the 5 percent becomes 2.5 percent, and $s = \sqrt{2.5^2 + 1^2} = 2.69$ percent. This costs a longer walk and three more bags. @fig:qst-improve shows how the long side follows.

::: figure fig:qst-improve {fig=a1-01-improve-slider interactive=improve-slider width=1}
The triangle for the numbers of your choice. In print, the sampling falls from 5 to 2.5 and to 1 percent while the method stays at 1. In the web edition you move both sides.
:::

Play with @fig:qst-improve until you have a feeling for it. As long as one side is more than three times the other, the short one hardly counts: $\sqrt{3^2+1^2} = 3.16$. You may forget it. When the sides are about equal, it is time to think about both.

## How to tell them apart {#sec:qst-apart}

You see only the long side. To find the two short ones you need two kinds of repeats, and they are often confused.

In the first kind, *one* sample is analysed again and again: one bag is ground to a fine powder and mixed, and ten portions of it are measured. All that differs is the method, so you get $s_\text{meth}$. In the second kind, *ten samples* come from the field, and each is measured once. Now both causes are at work, and you get $s$. The rest is a subtraction, in squares.

::: example ex:qst-split (What the field adds)
Ten portions of one well mixed soil sample scatter by 1.0 mg/kg. Ten samples from ten places in the field, each measured once, scatter by 2.6 mg/kg. (The numbers are invented.) How large is the scatter of the sampling?

$$ s_\text{samp} = \sqrt{\qty{2.6}{}^2 - \qty{1.0}{}^2} = \sqrt{\qty{5.76}{}} = \qty{2.4}{} \text{ mg/kg.} $$

It is not 1.6. If you take 1.0 from 2.6, you forget the square corner, and you think that the field is more even than it is.
:::

A report that says "measured five times" does not tell you which of the two repeats it was. If all five came from the same flask, the small scatter is praise for the flask.

## Back to the ship {#sec:qst-back}

Now you can read @fig:qst-shares again. The three parts of the maize are $214.0$, $56.3$ and $4.6$, in (µg/kg)². The second part, called dividing here, holds the grinding and the choice of the 50 g. The numbers are already squares, so you may add them, and you may change one and see what happens.

| What they could do | Sampling | Dividing | Analysis | $s$ in µg/kg |
| --- | --- | --- | --- | --- |
| today, one sample of 1.13 kg | 214.0 | 56.3 | 4.6 | 16.6 |
| a perfect instrument | 214.0 | 56.3 | 0 | 16.4 |
| four samples of 1.13 kg, ground together | 53.5 | 56.3 | 4.6 | 10.7 |
| one sample of 20 kg | 12.1 | 56.3 | 4.6 | 8.5 |

The perfect instrument, which nobody can buy, takes off one percent. The larger bag halves the scatter. And after this, look which part is the largest now: the grinding. So the next money goes to a better mill, or to a larger portion of the meal. The work goes on in this way, always at the longest side, and you stop when the number is good enough for the question.

In real life, $8.5$ µg/kg is still a large doubt for a limit of 20. This is why the makers of rules do not only set a limit. They also write down how many places the probe must visit and how many kilograms must come together. The rule about the bag is a part of the limit.

## One pot from four samples {#sec:qst-pool}

Four samples cost four walks. Must they also cost four analyses? No. One can grind the four together and analyse the mixture once, and the pot has the mean of the four (@fig:qst-pool). For $n$ samples in one pot

$$ s^2 = \frac{s_\text{samp}^2}{n} + s_\text{meth}^2 . $$ {#eq:qst-pool}

::: figure fig:qst-pool {fig=a1-01-pool-of-four width=1}
Four samples, analysed one by one or from one pot. The mean is the same. The pot costs one analysis, and it tells nothing about how different the four were.
:::

If the method is much better than the sampling, this is nearly as good as four analyses, for a quarter of the price. But look at what you lose in the picture. One of the four samples has 70 mg/kg, and the limit is 50. The pot says 28, and everybody sleeps well. The mean was the right answer to "How much is in the field?" and the wrong one to "Is there a bad corner?".

You see where this ends: at the first verb. Whether you may mix samples depends on the question that somebody has asked.

::: check chk:qst-where-to-spend
@fig:qst-check-spend has three triangles from three laboratories.

1. Which of the three should buy a better instrument?
2. Which one should take more samples?
3. For the third, both sides are 3 percent. What does the total become if you halve one of them? If you halve both?
:::

::: figure fig:qst-check-spend {fig=a1-01-check-where-to-spend width=1}
For the check. The flat side is the sampling, the standing side is the method, both in percent.
:::
