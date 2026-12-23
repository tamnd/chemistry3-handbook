---
title: Read It Backwards
---

To make the line you went from the amount to the signal. In the work of each day you go the other way. The instrument says 0.231, and you want to know how much is in the glass. That is easy to compute, and we did it in @sec:cal-five-and-blank: 4.60 mg/L. But how many of these digits can you stand behind?

## Down from a line with a width {#sec:cal-read-down}

Two things are uncertain here, and neither knows of the other. The reading of the sample scatters. And the line is not exactly where you drew it, because the six points under it scattered too. So you do not go across from a height to a line. You go from a strip to a strip, and what comes down on the axis is a piece of the axis and not a point (@fig:cal-read-back).

::: figure fig:cal-read-back {fig=a1-11-read-back width=1}
From the signal to the amount. The strip of the reading meets the strip of the line, and the shadow on the axis below is the answer. The scatter is drawn 40 times as large as in the example. The bar is a little narrower than the crossing of the two strips, because two bad lucks rarely come together.
:::

::: example ex:cal-read-back (A yellow drink, thinned)
Somebody thins a yellow drink with water, ten times. The glass with the thin drink is read once and gives $A = 0.231$. How much dye is in the drink?

*The value.* In the thin drink it is $c = (0.231 - 0.0010)/0.0500 = 4.60$ mg/L.

*The bar.* @eq:cal-read-back has $s/B = 0.0012/0.0500 = 0.024$ mg/L in front. Under the root stand $1/M = 1$, $1/N = 0.167$ and $(4.60 - 5)^2/70 = 0.002$. The root of 1.169 is 1.081, so $u = 0.026$ mg/L.

*Back to the drink.* Times ten, the drink has $46.0 \pm 0.3$ mg/L.

*Is it sensible?* Look at which term is large. It is the 1, the single reading of the sample. The line itself brings only 0.010 mg/L. And if the thinning was good to 0.5 percent, it adds 0.2 mg/L of its own to the bar of the drink. The formula does not know this, so you have to remember it.
:::

Do you want to compute the bar from the uncertainties of $A_0$ and $B$, which every spreadsheet prints? Many people do, and here it gives 0.032 in place of 0.026. The mistake is subtle. The two errors are not separate. If the points happen to tilt the line up a little, the slope comes out too large *and* the constant too small. In the middle of the range the two nearly cancel. @eq:cal-read-back takes care of this, because it starts from the middle of the points and not from zero.

## The best place depends on the question {#sec:cal-waist}

The width of the answer is smallest at the mean of the standards and grows to both sides. Volume F3 drew this as a trumpet (F3, @sec:fit-trumpet). With one reading the waist is hardly to be seen: 0.026 mg/L in the middle and 0.030 at the ends. With many readings of the sample the 1 goes away, and the waist comes out (@fig:cal-waist, left).

::: figure fig:cal-waist {fig=a1-11-bar-with-a-waist width=1}
The bar of the answer along the range of the example. Left in mg/L, right in percent of the amount. The best place on the left is the middle, and on the right it is the upper end.
:::

But now ask a different question. How large is the bar *in percent of the result*? Then you must divide by $c$, and the picture changes (@fig:cal-waist, right). At 1 mg/L the bar is 2.8 percent of the amount. At 5 mg/L it is 0.5 percent, and at 10 mg/L it is 0.3 percent. If somebody asks "how many percent of the dye is still there?", the upper end of your line is a better place than the middle.

So thin a strong sample so that it comes to the upper half of the range, and not farther. Someone who thins it a hundred times "to be on the safe side" lands at the lower end, where the same 0.0012 is a big part of a small number.

## More readings or more glasses? {#sec:cal-more}

You have a quarter of an hour left. Do you read the sample again, or do you make more standards? Look at the two terms, $1/M$ and $1/N$. The larger one is worth your time. For the sample at 4.60 mg/L:

| Readings $M$ of the sample | 1 | 2 | 3 | 5 | 10 | no end |
| --- | --: | --: | --: | --: | --: | --: |
| $u$ in mg/L, 6 glasses in the line | 0.026 | 0.020 | 0.017 | 0.015 | 0.012 | 0.010 |
| $u$ in mg/L, 12 glasses in the line | 0.025 | 0.018 | 0.016 | 0.013 | 0.010 | 0.007 |

The first two extra readings bring much. After that you pay more and more for less and less, and below 0.010 you do not come at all. This last bit belongs to the line, and no reading of the sample can touch it (@fig:cal-more).

::: figure fig:cal-more {fig=a1-11-more-points-or-more-readings width=1}
The bar at 4.60 mg/L against the number of readings of the sample, for a line of 6 and a line of 12 glasses. Each curve comes down to its own floor.
:::

For one sample the rule is simple. When $M$ equals $N$, the two terms are the same size, and then stop. For forty samples it is different. Now each extra reading costs you forty readings, and the line is made only once. With many samples, a better line is the cheaper way. @fig:cal-bar-numbers names the three terms, and beside each one what you can do about it.

::: figure fig:cal-bar-numbers {fig=a1-11-numbers-of-the-bar width=1}
The three terms under the root, for the sample of the example. Each one asks for something else from you.
:::

And what is a repeat? If you read one and the same glass three times, you average the noise of the instrument. If you thin the drink three times and read each glass once, you average the noise of the instrument *and* your pipette. The second costs a little more time and says much more. A result whose bar comes from three readings of one glass has a bar that is too short, and you will not notice.

## The error that they share {#sec:cal-shared}

Here is a case where the formula is too careful. Two drinks are read on the same line, each five times. They give 4.60 and 4.66 mg/L, and each has $u = 0.015$. Are they different?

Your first idea is to add the squares: $\sqrt{0.015^2 + 0.015^2} = 0.021$. The difference is 0.06, a little less than three times as much. But think of the line. If it lies too high, *both* results are too small, and by the same amount. In the difference this part goes away. What stays are the two sets of five readings:
$$ u(c_1 - c_2) = \frac{s}{B}\sqrt{\frac{1}{5} + \frac{1}{5}} = 0.024 \times 0.632 = 0.015\ \mathrm{mg/L} . $$
The difference is four times its uncertainty, and that is a real difference.

This is worth knowing before you plan. If you want to compare two samples, read them on the same day and on the same line, close to each other. Then the ruler may even be a little wrong. If you want to compare your result with the one from another laboratory, you have no such gift. There, the whole bar counts, and the error of the stock comes on top.

::: check chk:cal-read-back
@fig:cal-check-read-back has a line with five standards. The points scatter around it with $s = 0.004$.

1. Read the slope and the constant from the drawing.
2. The sample gives $A = 0.170$. What is its concentration?
3. How large is the bar if you read the sample once? And four times?
4. Another sample gives $A = 0.52$. What do you do?
:::

::: figure fig:cal-check-read-back {fig=a1-11-check-read-back width=1}
For the check. Five standards, their best line and the height of one sample.
:::

All this holds if the dye in the drink gives the same signal as the dye in your glasses of water. Does it?
