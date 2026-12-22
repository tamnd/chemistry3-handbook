---
title: Four wrong ideas about lines
---

Each of these ideas sounds sensible, and each gives a wrong number sooner or later. In each box, give your own answer to the question before you read on.

::: misconception mis:fit-good-r-means-line (A good r squared does not make a line)
You measure something at eleven temperatures, and the best line has $r^2 = 0.998$. May you write that it falls in a straight line?

These are real numbers. Roger Bates and Gladys Pinching measured the $\mathrm{p}K_\mathrm{a}$ of the ammonium ion, which says how easily the ion gives away a proton, from 0 to 50 °C [@bates1949, Table 3]. On the left of @fig:fit-ammonia-bow you would sign for the line. On the right you would not. The line is wrong by 0.039 at both ends, and each value is good to 0.001. The number $r^2$ compares the line with no line at all (@sec:what-r-squared-says). To compare it with a curve, you need the residuals.
:::

::: figure fig:fit-ammonia-bow {fig=f3-09-ammonia-bow width=1}
The ammonium ion from 0 to 50 °C. Left: the values and their best line, with $r^2 = 0.998$. Right: the residuals of the same line, in thousandths. Data: [@bates1949, Table 3].
:::

::: misconception mis:fit-must-start-at-zero (The line need not go through zero)
No sulfur dioxide, no glow. So must the line of the gas standards go through zero?

In one task of Casey's study, 8 of the 33 students made their line go through the corner of the graph, and two of them said that graphs start there [@casey2015]. A chemist has a better reason, and it can still go wrong. An instrument may show a little when nothing is there, and a line may bend on the long way down to zero, where no standard stands. The five standards of NIST give the constant $-0.0068 \pm 0.0022$. That is three uncertainties below zero, and with five points even this does not settle it. If you force the line through zero, the residuals run from $-20$ to $+14$ in units of $10^{-4}$, and the free line leaves only $-5$ to $+10$ (@fig:fit-forced-through-zero). For C05, in the middle, the forced line gives 49.51 and does no harm. For a ratio of 0.8 it gives 39.94 in place of 40.01, and that is nearly three times the uncertainty of the free line there (@sec:fit-trumpet).

If you know what the instrument shows with nothing in it, measure this and use it as one more point. Then the point can speak for itself.
:::

::: figure fig:fit-forced-through-zero {fig=f3-09-forced-through-zero width=1}
The residuals of the five gas standards, in ten-thousandths of the ratio. Left: the free line leaves no order. Right: the forced line is not steep enough, so its residuals rise from left to right. Dashed: the free line, seen from the forced one. Data: [@possolo2015, example E18].
:::

::: misconception mis:fit-hit-the-points (A good line may miss every point)
Two lines lie on the same five points. One hits two of them exactly, and the other hits none. Which one do you take?

You know the answer for the clock: the best line hits none, and it wins (@sec:fit-three-candidates). So how close should a line pass? Each point has a bar, one uncertainty to each side. If the bars are honest, the true line crosses about two bars in three, and the best line a few more, because it was made to fit these points. In @fig:fit-sulfur-dioxide-residuals it crosses four of five and passes one at twice its bar. That is what a good line looks like. A line that crosses every bar near its middle should worry you more: then the bars are too long, or somebody has chosen the points.
:::

::: figure fig:fit-sulfur-dioxide-residuals {fig=f3-09-sulfur-dioxide-residuals width=0.8}
How far the five gas standards miss their best line, in ten-thousandths of the ratio. Each bar is the standard deviation of ten runs, divided by $\sqrt{10}$. Data: [@possolo2015, example E18].
:::

::: misconception mis:fit-goes-on-for-ever (A line does not go on for ever)
A line fits the silver electrode from 0 to 45 °C, and no residual is larger than 1.0 mV. What does it say about 95 °C, and how far do you trust it?

@fig:fit-beyond-the-last-point has the answer. The line says 0.1778 V at 95 °C, and its formula gives this an uncertainty of 1.0 mV. The electrode shows 0.1651 V. The miss is 13 mV, nearly thirteen times the uncertainty. The formula is not to blame. It says what follows *if* the line goes on, and only a point out there can tell you that. Inside the points, the line is tested. Beyond the last one, it is a guess (@sec:fit-trumpet).
:::

::: figure fig:fit-beyond-the-last-point {fig=f3-09-beyond-the-last-point width=0.9}
A line through ten temperatures up to 45 °C, and what the electrode did after that. The band shows one uncertainty of the line to each side. Data: [@bates1954, Table 1].
:::

The four have one root. A best line answers one question: of all lines, which one leaves the smallest sum of squares? It does not answer the questions that we would like to ask with it. Is it a line? Does it start at zero? Does it go on? Those you have to ask one by one, and each of them needs a graph or one more point.
