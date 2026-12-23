---
title: A slope from noisy points
---

How fast does the cup lose mass at second 30? The film has a number for each second. Here are the ones around it.

| Second | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Scale, g | 148.78 | 148.77 | 148.78 | 148.76 | 148.77 | 148.75 | 148.75 | 148.76 | 148.74 | 148.74 | 148.73 |

A slope is a difference divided by a time. "At second 30" means close to second 30, so you take the nearest points, 29 and 31. The scale falls by 0.02 g in 2 s: 10 mg/s. To be sure, somebody else takes the points 28 and 32. They are both 148.76. So the cup loses *nothing*.

Both sums are right. What went wrong?

## Near is noisy, far is wrong {#sec:rat-near-and-far}

Each number of the scale jumps a little, by about 0.0085 g in our record, and it is rounded to 0.01 g. Between second 29 and second 31 the true mass changes by 0.0095 g. The jump is as large as the thing that you want to see.

So go further out. Take the points 10 s before and 10 s after, and the mass has changed ten times as much, while the jumps are as before.

| Points at 30 s and | Slope from the film, mg/s | Uncertainty from the jumps, mg/s |
| --- | --- | --- |
| 1 s | 10.0 | 6.0 |
| 2 s | 0.0 | 3.0 |
| 5 s | 5.0 | 1.2 |
| 10 s | 5.0 | 0.6 |
| 20 s | 4.5 | 0.3 |
| 30 s | 4.5 | 0.2 |

The program that made the film knows the true slope: 4.76 mg/s. The first two lines are useless. The next ones are good. And the last ones? Their uncertainty is the smallest, and yet they are not closer to the truth. The curve bends, and a line across a bend has another slope than the curve in its middle.

::: figure fig:rat-near-and-far-points {fig=p4-01-near-and-far-points width=1}
The slope at second 30 from two points of the same film, at four distances. Near points give any slope. Far points give a quiet one that is a little wrong. Invented record.
:::

So there are two errors, and they pull in opposite directions. The first is random and gets smaller with the distance. The second is systematic and gets larger. How large is each?

::: derivation der:rat-two-errors (The two errors of a slope) {lean="none: a Taylor series, cut after the third term"}
Take the points at $t - h$ and $t + h$. The slope of the line through them is $\big(S(t+h) - S(t-h)\big)/2h$.

*The jumps.* Each reading has the uncertainty $u$, and the two do not know of each other. Their difference has $\sqrt{2}\,u$ (F3, Chapter 4). Divide by $2h$:
$$ u_\mathrm{jumps} = \frac{u}{\sqrt{2}\,h}. $$ {#eq:rat-noise-of-slope}

*The bend.* Write the curve near $t$ as a series, with the slope $S'$, the bend $S''$ and the third derivative $S'''$:
$$ S(t \pm h) = S \pm h\,S' + \tfrac{1}{2}h^2 S'' \pm \tfrac{1}{6}h^3 S''' + \dots $$
Subtract the two. The terms with $S$ and $S''$ go away, because they are the same on both sides. What stays, divided by $2h$, is $S' + \tfrac{1}{6}h^2 S'''$. So the slope is wrong by $\tfrac{1}{6}h^2 S'''$.
:::

It is good luck that the simple bend $S''$ goes away. It does so only because $t$ lies in the *middle*. Take a point and its neighbour on one side only, and the error of the bend is $\tfrac{1}{2}h\,S''$, which is much larger. That is why a slope belongs to the middle of its two points, and not to one of them. In the next section this will help us.

## Choose the distance {#sec:rat-choose-the-distance}

Now a case that you will meet often: a signal that loses the same part in each second, $S = S_0 e^{-kt}$. Its third derivative is $-k^3 S$ and its slope is $-kS$. So the bend makes the slope too steep by the part $(kh)^2/6$. The only thing that counts is the product $kh$, the distance measured in units of the reaction's own time.

::: example ex:rat-distance-of-points (Five distances)
The readings of a decay are uncertain by 0.5 percent of the value at this moment. How uncertain is the slope for $kh$ = 0.02, 0.05, 0.1, 0.2 and 0.5?

From the jumps the part is $\frac{0.005}{\sqrt{2}\,kh}$, and from the bend $\frac{(kh)^2}{6}$.

| $kh$ | from the jumps | from the bend |
| --- | --- | --- |
| 0.02 | 18 % | 0.007 % |
| 0.05 | 7.1 % | 0.04 % |
| 0.1 | 3.5 % | 0.17 % |
| 0.2 | 1.8 % | 0.67 % |
| 0.5 | 0.71 % | 4.2 % |

Readings with half a percent of scatter are good readings. Even so, close neighbours give a slope with 18 percent. The best place is where neither of the two is large, between 0.2 and 0.5.
:::

Where exactly? Let $a$ be the relative uncertainty of a reading. Add the two errors as squares, look for the smallest sum, and you get a short rule (@exr:rat-best-distance has the steps):
$$ (kh)_\mathrm{best} = \sqrt[3]{3a}. $$ {#eq:rat-best-distance}

For $a = 0.005$ this is 0.25 (@fig:rat-two-errors-cross), and the slope is then good to 1.8 percent. If the half-life is 10 minutes, $h$ is 3.6 minutes. So the two points are more than seven minutes apart. Most people would not dare to go so far.

::: figure fig:rat-two-errors-cross {fig=p4-01-two-errors-cross width=0.8}
The two errors against the distance, for readings with 0.5 percent, on logarithmic axes. One falls, one rises, and the best place is close to where they meet.
:::

::: figure fig:rat-choose-the-distance {fig=p4-01-choose-the-distance width=1 interactive=choose-the-distance}
Slide the distance. The two points move apart on the curve, and the two bars show what the jumps and the bend do to the slope.
:::

The cube root is good news. If you guess the scatter wrong by a factor of two, the distance changes by a quarter only. The valley in @fig:rat-two-errors-cross is wide.

## A line through many points {#sec:rat-many-points}

Two points use two readings. The film has one for each second. Can the others help?

Yes, by a line of least squares through all of them (F3, Chapter 9). For five points with equal steps $h$ and the same uncertainty $u$, the slope has
$$ u_\mathrm{slope} = \frac{u}{\sqrt{10}\,h} = \qty{0.316}{}\,\frac{u}{h}. $$ {#eq:rat-line-through-five}

And if you take only the first and the last of the five? Their distance is $4h$, so the slope has $\sqrt{2}\,u/4h = 0.354\,u/h$. The three points in the middle made it better by a tenth. That is not much. What makes a slope good is the *span*, and the points near the ends do nearly all of the work.

::: figure fig:rat-line-through-five {fig=p4-01-line-through-five width=0.8}
Five points of the film from second 10 to second 50, and the line through them: 4.6 mg/s, uncertain by 0.3. The light band shows the lines that would fit as well. Invented record.
:::

Many points do help when there are enough of them. All 41 readings from second 10 to second 50 give 4.5 mg/s, uncertain by 0.1. The span is the same, and the uncertainty is less than a half of that for five points. This is why you film the scale and do not write by hand.

Two warnings go with such a line. The points must be independent. A scale that averages over a second gives the same jump two times, and then 41 numbers count as fewer. And the line must be allowed: over 40 seconds the curve bends, and a line hides the bend. If you see that the points lie above the line at both ends and below it in the middle, fit a curve and take its slope.

::: check chk:a-slope-from-noisy-points
1. You double the distance $h$. What happens to the error from the jumps, and what to the error from the bend?
2. A person has readings each second and takes neighbours for all slopes. The plot of the slopes looks like a cloud. What would you change, without a new experiment?
3. A decay has $k = 0.010$ per second and readings with 1 percent. Which distance would you choose?
4. @fig:rat-check-distance shows one table with three choices of points. Which choice would you take, and what is wrong with the other two?
:::

::: figure fig:rat-check-distance {fig=p4-01-check-distance width=1}
For the check question 4. The same points three times, with three pairs of points for the slope at the arrow.
:::

You can take a slope now, anywhere on a curve. There is one place that chemists like more than all others.
