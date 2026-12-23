---
title: Look at What Is Left
---

Volume F3 told you to draw the residuals before you believe a line (F3, @sec:fit-four-shapes). Here you do it for a living. You have to decide whether you may use the line, and what you do when you may not.

## Forty points and an arch {#sec:cal-arch}

A load cell is a piece of metal that bends a little under a weight. An electric circuit on it turns the bending into a number. Scales in shops have one inside. The largest ones measure the force of a rocket engine, and they have to be calibrated like every other instrument.

At the national institute of standards of the United States, Paul Pontius put known loads on such a cell, 20 different ones, from 150,000 to 3,000,000 units. Then he did it all again. The institute has published the forty points as a test for computer programs [@nistloadcell2012]. On the left of @fig:cal-arch you see them with their best line.

::: figure fig:cal-arch {fig=a1-11-line-and-its-arch width=1}
The load cell of Pontius. Left: the forty points and their best line. Right: the same forty points after the line was taken away, drawn 200 times as tall. Data: [@nistloadcell2012].
:::

You can look for a long time, and with a ruler, and you will not find a fault on the left. The number $r^2$ is 0.99999. On the right side there is an arch. The ends lie low, the middle lies high, and hardly a point is out of place.

What does the arch cost? You find out when you use the line backwards.

::: example ex:cal-pontius (A line that is wrong by thousands)
The line through the forty points is $y = 0.00615 + 0.72210\,L$, with the load $L$ in millions of units. The best curve with a square is $y = 0.00067 + 0.73206\,L - 0.00316\,L^2$. The cell shows 1.09146, and we know that the load was 1,500,000. What do the two say?

The line gives
$$ L = \frac{1.09146 - 0.00615}{0.72210} = 1.50299 . $$
This is 1,502,990 units, and it is 2,990 too many. The curve gives 1,499,740 units, and it is wrong by 260.

*Is it sensible?* The points scatter around the curve with $2.05 \times 10^{-4}$, and divided by the slope this is 284 units. So an error of 260 is what one reading of this cell does. An error of 2,990 is ten times as much. At the small end it is worse: for the load of 150,000 the line says 144,080, and that is 4 percent less.
:::

Ten times more error, and it is a gift: the arch is not in the cell. It is in the line that somebody laid through the points.

## Is an arch large or small? {#sec:cal-lack-of-fit}

The arch on the right looks dramatic because we drew it 200 times as tall. If you magnify enough, every line has some shape. So you need something to compare it with, and Pontius had it, because he put each load on *twice*.

Two readings of the same load do not agree. Their difference has nothing to do with lines or curves, since the load is the same. From the 20 pairs you get the scatter of one reading, 0.000215. This is the noise of the cell itself. Now compare.

- The points lie around the *line* with a scatter of 0.00217. That is ten times the noise. So the line is wrong.
- The points lie around the *curve* with 0.000205. That is the noise and nothing else. So the curve is good enough, and no other curve can be better with these data.

Statisticians call the difference between the two a *lack of fit*. The rule behind it is easy to keep: **repeat some of your standards, and the instrument tells you itself how large a residual may be.** Make a repeat from the stock again, all the way. If you only read the same glass twice, you learn the noise of the reading and nothing about your pipette.

You can see the test in motion in @fig:cal-take-away.

::: figure fig:cal-take-away {fig=a1-11-take-the-line-away interactive=take-the-line-away width=1}
The line is taken away step by step, and what is left is drawn taller and taller. In print you see three steps. In the web edition you move the slider and choose the line or the curve.
:::

## The shape tells you the cause {#sec:cal-shape-and-cause}

An arch is one of three patterns that you will meet all the time. @fig:cal-three-patterns has them side by side, and the axis below them matters as much as the points.

::: figure fig:cal-three-patterns {fig=a1-11-three-patterns width=1}
Three patterns. The arch and the funnel show themselves along the concentration. The drift shows itself only along the time. Simulated.
:::

**The arch.** The ends lie on one side and the middle on the other. The signal is not proportional to the amount. In a cell with coloured liquid this comes from light that goes around the dye. Near the top of its range nearly every instrument does it.

**The funnel.** The points lie well around the line, but at the high end they jump much more than at the low end. The line is not wrong, and the scatter $s$ is. One number cannot be right for both ends. This happens when each reading has an error in *percent*, for example from a pipette. We come back to it in @sec:cal-three-ways-out.

**The drift.** Along the concentration you see a cloud. Then you draw the same residuals in the *order in which you read them*, and they climb. Now you see what the mixed order of @sec:cal-order was for. It made the drift visible, and the list of the order lets you find it. So write the time next to each reading.

And there is a fourth case: one point lies far away and all others are fine. Then somebody made a mistake with this one glass, or there is something that you did not know. Look into the notebook before you do anything, and make the glass again. Do not throw a point away because it is ugly.

Can the number $r^2$ not do this work for you? Look at @fig:cal-same-r2. We made four calibrations with the same line, the same scatter $s$ and the same $r^2$, to the last digit.

::: figure fig:cal-same-r2 {fig=a1-11-same-r2-four-sets width=1}
Four sets with eight points. All have the same best line, the same $s$ and $r^2 = 0.990$. Below each stands what is left. Constructed.
:::

In A you may use the line. In B you need a curve. In C you must look for a glass. In D the small amounts are much better than the line admits. There are four different things to do and one number for all of them. The number counts how much the signal climbs from the first glass to the last, compared with the scatter. It says *that* there is a connection between signal and amount. You knew that already, or you would not have bought the instrument.

## Three ways out {#sec:cal-three-ways-out}

The line has an arch. What now?

**Take a curve.** One more term, $A = A_0 + B c + C c^2$, and a spreadsheet finds the three numbers. @fig:cal-line-or-square shows what it does with the load cell. The price is that you need more standards, at least six or seven, because a curve needs points in the middle that hold it. And stop at the square. A curve with five terms can pass through six points *exactly*, and between the points it swings about as it likes. Then nothing is left over, and there is nothing left that could warn you.

::: figure fig:cal-line-or-square {fig=a1-11-line-or-square width=1}
What is left of the load cell after a line, and after a curve with a square. The scale is the same. Data: [@nistloadcell2012].
:::

**Take a shorter range.** Every curve looks straight if you take a piece that is short enough. With the loads up to 1,050,000 only, the largest error of the line falls from 5,600 units to about 600. If your samples all lie in this piece, you have no reason to calibrate the rest. The arch has not gone away, it has become smaller than you care about.

**Let the points speak with different voices.** This is the way out of the funnel. The point with 100 mg/L jumps ten times as far as the point with 10 mg/L, so it should have less to say. The rule comes from Volume F3: each squared residual is divided by the variance of its point (@eq:fit-weights). When all points have the same error in percent, the weight is $1/c^2$. This makes a large difference at the low end, and @exr:cal-funnel lets you find out how large.

Which one do you take? Ask how good the answer must be. If somebody needs the load to 1 percent, then the straight line of Pontius does the work above 600,000 units, arch or no arch, and nobody should calibrate the cell again for the sake of beauty. If somebody needs it to 0.1 percent, the line fails nearly everywhere. A residual is not good or bad. It is smaller or larger than what you need.

::: check chk:cal-which-pattern
@fig:cal-check-pattern shows what is left of four calibrations.

1. Name each pattern, and give the most likely cause.
2. In which case does it help to read each glass three times?
3. In which case may you still use the best line for a sample in the middle of the range, if you write a larger uncertainty?
:::

::: figure fig:cal-check-pattern {fig=a1-11-check-which-pattern width=1}
For the check. What is left of four calibrations. Look at the words under the axes.
:::

Now you have a line that you may use. Next you read it the wrong way round.
