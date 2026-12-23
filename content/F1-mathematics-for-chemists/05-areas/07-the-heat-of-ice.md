---
title: The heat of ice, by hand
---

**A lab on paper.** You need this page, a calculator, and half an hour. Nothing is warmed and nothing gets wet. In @sec:strips a sum of 25 strips gave the heat of the ice, and you had to trust our adding. Now you make the sums yourself. You will also find out how good they are, without looking up the answer.

## Guess first {#sec:are-lab-guess}

Suppose that somebody has lost most of the table. Six lines are left, one for every 50 kelvin. By how much will the sum from these six lines miss the sum from all 26 lines up to 270 K? Write down a guess in percent. Then write down a second guess, for the entropy, where each height is divided by its temperature first.

::: lab lab:are-ice (The heat and the entropy of ice) {kind=data data=iapws-ice-water}

**The numbers.** $C_p$ is the heat capacity of one mole of ice in J/K, and the temperature $T$ is in K. The six lines at 20, 70, 120, 170, 220 and 270 K are the ones that are left after the loss.

| $T$ | $C_p$ | $T$ | $C_p$ | $T$ | $C_p$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 2.01 | 110 | 17.10 | 200 | 28.25 |
| 30 | 4.16 | 120 | 18.40 | 210 | 29.52 |
| 40 | 6.09 | 130 | 19.65 | 220 | 30.81 |
| 50 | 7.88 | 140 | 20.88 | 230 | 32.10 |
| 60 | 9.59 | 150 | 22.09 | 240 | 33.40 |
| 70 | 11.24 | 160 | 23.30 | 250 | 34.71 |
| 80 | 12.82 | 170 | 24.52 | 260 | 36.03 |
| 90 | 14.32 | 180 | 25.75 | 270 | 37.35 |
| 100 | 15.75 | 190 | 27.00 | 273.15 | 37.77 |

A program computed them from a formula [@iapws2009], which was fitted to the measurements of several laboratories. So they have no scatter. The formula itself can be wrong by about 2 percent.

**Your work.**

1. **Five wide strips.** Use the six lines. Add the heights, but take only half of the first and of the last one. Multiply by 50 K. This is @eq:are-trapezoid.
2. **Twenty-five strips.** Do the same with all lines from 20 K to 270 K, and multiply by 10 K.
3. **The error, from inside.** Your two sums are $S'$ and $S$. The strips of $S$ are five times thinner, so by @der:are-trapezoid its error is 25 times smaller. Then $S' - S$ is 24 times the error of $S$. How large is it? Take it away.
4. **The last piece.** Add the narrow strip from 270 K to 273.15 K.
5. **What limits you?** The formula can be wrong by 2 percent. How many joules is that? Compare it with the errors of your sums.
6. **The second curve.** Divide each height by its temperature. For 20 K this is $2.01/20 = 0.1005$, in J/K for each kelvin. The area under *this* curve is the entropy that the ice gains (@sec:measuring-entropy). Do steps 1 to 4 again.
7. **The corner.** The table begins at 20 K. For a crystal that is cold enough, $C_p$ falls as $T^3$. Show with @eq:are-power that the area under $C_p/T$ from 0 K up to 20 K is then a third of the $C_p$ at 20 K. Add it.

:::

Stop here until your page is full.

## Compare {#sec:are-lab-compare}

**The heat.** Five strips give 5232.5 J and 25 strips give 5250.4 J. So the loss of twenty lines costs 0.3 percent. @fig:are-lab-strips shows why. The curve is nearly straight in each strip, and only the first one leaves a gap that you can see.

::: figure fig:are-lab-strips {fig=f1-05-ice-strips width=0.85}
The heat of the ice from six lines of the table. The slanted tops run a little under the curve, and the gap is widest on the left.
:::

**The error.** The difference is 17.9 J, and the 24th part of it is 0.7 J. The curve bulges upward, so the sum is too small, and the better value is 5251.1 J. We can look behind the curtain here, because the program knows the area under the formula itself: it is 5251.2 J. You had only the table, and you came within 0.1 J.

With the last strip of 118.3 J the heat up to the melting point is 5369 J.

**The limit.** Two percent of 5369 J is 107 J. The five wide strips miss by 19 J. So six lines of the table are good enough for this question. Nothing is won by more strips when the heights themselves are not better known. This holds for most areas in a laboratory: first ask what the readings are worth, then choose the rule.

**The entropy.** The second curve gives 35.88 J/K with five strips and 36.75 J/K with 25, and the better value is 36.78 J/K. Now the wide strips miss by 2.5 percent, about seven times as much as before, with the same six lines of the same table. @fig:are-lab-over-t shows the reason. This curve climbs steeply to a top near 70 K, and one straight line has to do for the whole climb.

::: figure fig:are-lab-over-t {fig=f1-05-ice-over-t width=0.85}
The heat capacity divided by the temperature. The area is the entropy that the ice gains. The slanted top of the first wide strip cuts off the brown piece. The dashed corner below 20 K is not in the table.
:::

So the question "how many strips?" has no answer for a table. It has an answer for a *curve*. Look where the slope changes most, and put your readings there. @fig:are-lab-every-fifth has the errors of both sums, strip by strip.

::: figure fig:are-lab-every-fifth {fig=f1-05-ice-every-fifth width=0.85}
What each of the five wide strips misses against the 25 narrow ones, in percent of the whole area. In the last three strips the bars are close to zero. Some lie below zero, and there the wide strip gives a little too much. For the heat it is little everywhere. For the entropy nearly everything is lost in the first strip.
:::

**The corner.** With $C_p = a\,T^3$ the height is $C_p/T = a\,T^2$, and the area up to $T$ is $a\,T^3/3 = C_p/3$. At 20 K this is 0.67 J/K. All together you have 36.75 + 0.44 + 0.67 = 37.86 J/K, or 37.89 with the better value for the strips.

Volume P2 does this sum too, and it prints 37.95 J/K (@lab:why-ice-entropy). Who is right? P2 begins at 0 K and has one more line, at 10 K. The formula itself gives 37.95. We lost 0.05 in the corner, because ice at 20 K is already too warm for the law $T^3$. The other 0.05 is what 25 slanted tops miss under a curve with a steep start. This is a tenth of a unit in 38, and here you can say where it went.

## If you want more {#sec:are-lab-more}

Leave out every second line of the table and not four of five. Predict the new error of the heat before you add: the strips are 2.5 times thinner than the wide ones, which missed by 19 J. The strips do not end at 270 K then, so give the last piece a strip of its own width. (You should lose about 3 J.)
