---
title: An end that nobody knows
---

To say what is left you must know where the run ends. In notes 1 and 2 the end came from the paper: 331.3 mmHg of $\ce{N2O5}$ in all. The authors did not read this number. They computed it from the last pressure, which they read to about 1 mmHg, and from a constant of the pairs that they took from others (@sec:the-pressure-of-1921). An error of 1 mmHg in the last pressure makes an error of 0.54 mmHg in this end.

That sounds harmless. Let us find out.

## Five ends {#sec:hon-five-ends}

::: example ex:hon-wrong-end (An end that is wrong by a little)
We take run 26 again and spoil only the end. Everything else stays. The table has $k$ per minute.

| Error of the end, mmHg | −2 | −1 | 0 | +1 | +2 |
| --- | --- | --- | --- | --- | --- |
| Line of logarithms, equal votes | 0.0943 | 0.0921 | 0.0900 | 0.0881 | 0.0863 |
| Curve, end held fast | 0.0930 | 0.0922 | 0.0914 | 0.0905 | 0.0897 |

One millimetre in 331 is 0.3 percent. It moves the line by 2.2 percent and the curve by 0.9.
:::

::: figure fig:hon-end-moves-the-line {fig=p4-03-end-moves-the-line width=1}
The logarithm of what is left in run 26, with five ends. At the start the five sets of points lie on top of each other. The last point runs from 2.23 to 2.59 on this axis, and it takes the line with it.
:::

::: derivation der:hon-end-moves-k (How the end moves the constant) {lean="none: the votes of the slope, and one derivative"}
What is left is $c_i = E - x_i$, with the end $E$ and what has reacted, $x_i$. Let $E$ be too large by a small $\delta$. Then each $c_i$ is too large by $\delta$, and each $\ln c_i$ by $\delta/c_i$. The slope of a line is $\sum v_i \ln c_i$ with the votes $v_i = (t_i - \bar{t})/S_{tt}$ (@eq:fit-votes), and here $S_{tt}$ is the sum of all $(t_i-\bar{t})^2$. The slope is $-k$, so
$$ \frac{\delta k}{\delta} = -\sum_i \frac{v_i}{c_i}. $$ {#eq:hon-end-moves-k}
The late points have a large positive vote and a small $c$. They decide the sum, and it is positive. So an end that is too large makes $k$ too small.
:::

For run 26 the sum is 0.00198 per minute for each mmHg. Two thirds of it come from the last point. Here you see the two troubles of this chapter join hands. The late points have the least to say about $k$, and they are the ones that a wrong end spoils most.

Now compare this with the bars. The program printed ±0.0003 for note 1. An error of 0.54 mmHg in the end, which nobody could have avoided, moves the constant by 0.0011. The program did not lie. It was told that the end is 331.3, and it believed it.

## Let the end go free {#sec:hon-free-end}

If we do not know the end, why do we tell the program that we do? Make it a number that the fit must find. The law for what has reacted is
$$ x(t) = E - A\,\mathrm{e}^{-kt}, $$ {#eq:hon-free-end}
with three free numbers. The sum of squares has a lowest place in three directions now, and the program finds it as before: $k$ = 0.0923 ± 0.0003 per minute, $E$ = 330.2 ± 0.3 mmHg, $A$ = 339.6 ± 0.4 mmHg. This is note 3. The scatter is 0.34 mmHg, a little less than the 0.45 of note 2.

The end is 1.1 mmHg lower than that of the paper. Is this a contradiction? The free end is uncertain by 0.34 and that of the paper by 0.54. Together that makes 0.64, and the difference is 1.8 times as large. It happens. The paper and the curve agree well enough, and none of them is proved wrong.

But the uncertainty of $k$ has grown from 0.0002 to 0.0003. We asked the same 16 points for one more number, and this has a price.

::: figure fig:hon-free-the-end {fig=p4-03-free-the-end width=1 interactive=free-the-end}
Set the end free or hold it, and choose how long you follow the run. For a long run it hardly matters. For a short one the interval of a free end is many times wider, and the narrow one of a held end hangs on a number from outside.
:::

## Two numbers that are tied {#sec:hon-tied}

Look at @fig:hon-tied-numbers. It shows which pairs of $k$ and $E$ the points allow. The region is long and thin and lies at a slant. A lower end goes with a larger constant, and a higher end with a smaller one. Along the slant the curve hardly changes between 3 and 38 minutes.

::: figure fig:hon-tied-numbers {fig=p4-03-tied-numbers width=0.8}
Run 26 with a free end. The ellipse holds the pairs that raise the sum of squares by no more than one part of its scatter. Its shadow on each axis is as wide as the ± to both sides. The cross is the fit, and the square is the end of the paper with the constant that belongs to it.
:::

A program prints a number for this slant, the correlation $r$. It lies between −1 and +1, and it is 0 when the two are not tied at all. Here it is −0.88. You need it when you compute with both numbers.

::: law law:hon-tied-numbers (Errors of numbers that are tied) {evidence=lab:hon-one-table-three-answers lean="none: the square of a sum, and a mean"}
Two numbers $a$ and $b$ from one fit have the uncertainties $u_a$ and $u_b$ and the correlation $r$. Then the sum $z = \alpha a + \beta b$, with fixed factors $\alpha$ and $\beta$, has the uncertainty
$$ u_z^2 = \alpha^2 u_a^2 + \beta^2 u_b^2 + 2\,\alpha\,\beta\,r\,u_a\,u_b. $$ {#eq:hon-tied-numbers}
:::

::: derivation der:hon-tied-numbers (Where the third term comes from) {lean="none: the square of a sum, and a mean"}
Let the error of $a$ be $\delta_a$ and that of $b$ be $\delta_b$. The error of $z$ is $\alpha\delta_a + \beta\delta_b$. Its square is $\alpha^2\delta_a^2 + \beta^2\delta_b^2 + 2\alpha\beta\,\delta_a\delta_b$. Now take the mean over many repetitions. The first two means are $u_a^2$ and $u_b^2$. The mean of $\delta_a\delta_b$ is zero when the two know nothing of each other. When they are tied it is not, and we call it $r\,u_a u_b$. This is what the correlation is.
:::

With $r = 0$ you have the rule of F3, where squares add. With a tie the rule of F3 can be wrong in both directions, and the sign of $r$ tells you in which.

A tie is also good for something. Suppose that somebody finds the true end by another way. Then you may slide along the slant to that end, and there the uncertainty of $k$ is smaller by the factor $\sqrt{1-r^2}$.

::: example ex:hon-slide-along (From note 3 to note 2 without a new fit)
The slant goes through the fit with the slope $r\,u_k/u_E$. We slide from the free end 330.17 mmHg to the 331.3 of the paper:
$$ \Delta k = \frac{r\,u_k}{u_E}\,\Delta E = \qty{-9.5e-4}{1/min}, $$
with $r = -0.877$, $u_k = \qty{3.22e-4}{1/min}$, $u_E = \qty{0.337}{mmHg}$ and $\Delta E = \qty{1.13}{mmHg}$. The constant 0.0923 becomes 0.0914. That is note 2.
:::

So the notes 2 and 3 are two places on one slant. They differ in what they believe about the end.

## An interval that you can draw {#sec:hon-cut}

Where does a ± come from? There is a way to see it without any formula of a program. Hold $k$ at some value, let the other numbers find their best place, and write down $Q$. Do this for many values of $k$. You get a bowl.

::: figure fig:hon-interval-by-a-cut {fig=p4-03-interval-by-a-cut width=0.8}
The smallest $Q$ that you can reach with each value of $k$, for run 26 with a free end. The cut lies higher than the floor by one part in 13, because 16 points minus 3 free numbers leaves 13. The values of $k$ under the cut are the interval.
:::

The floor of the bowl is at 1.50 mmHg². One point has the scatter $s$ with $s^2 = 1.50/13$. When $k$ moves away by one standard uncertainty, $Q$ rises by $s^2$. So make a cut at $1.50\,(1 + 1/13) = 1.62$. Below it lie the values from 0.0920 to 0.0926, and that is 0.0923 ± 0.0003 again.

For a long run you have gained nothing but a picture. For a short run or a difficult law the bowl can be lopsided, and then the ± of the program is wrong and the cut is still fair.

## The same run a hundred times {#sec:hon-made-again}

There is a third way, and it asks for no theory at all. Take the best curve. Throw random errors of 0.34 mmHg on it, at the same 16 times. Fit the invented run. Do it again, a hundred times.

::: figure fig:hon-data-made-again {fig=p4-03-data-made-again width=1}
A hundred invented copies of run 26, each fitted with a free end. Left, their constants. They run from 0.0914 to 0.0932, with a standard deviation of 0.0003. Right, each constant against its own end: the slant appears without any theory.
:::

The three ways agree, and you may take the one that you understand best. The last one works for any law, also for one that no textbook has a formula for.

All three have the same blind spot. They take the scatter around the curve for the whole error. They cannot know that the points came from a drawn curve, or that the gauge stood 1 mmHg too high all day.

## Go home early, pay later {#sec:hon-how-long}

::: example ex:hon-too-short (A free end and a short run)
We use only the first part of run 26 and let the end free.

| Followed for | Reacted | $k$ per minute | End, mmHg |
| --- | --- | --- | --- |
| 8 min | 51 % | 0.088 ± 0.0055 | 341 ± 14 |
| 10 min | 59 % | 0.088 ± 0.0025 | 341 ± 6 |
| 16 min | 76 % | 0.0941 ± 0.0011 | 327.1 ± 1.7 |
| 38 min | 97 % | 0.0923 ± 0.0003 | 330.2 ± 0.3 |

At the half-way mark the constant is uncertain by 6 percent and the end by 14 mmHg. With the end held at 331.3 the first 8 minutes give 0.0918 ± 0.0003, and this looks far better. It is only as good as the end.
:::

::: figure fig:hon-too-short-with-free-end {fig=p4-03-too-short-with-free-end width=1}
The constant of run 26 with a free end, against the time when somebody stopped the watch. The bars shrink from 0.0055 to 0.0003. The line is the value of the whole run.
:::

How long should you stay? Let $T$ be the time that you follow the run. We computed the uncertainty for 20 readings with equal steps, for any decay of order one. It is a number times $u/c_0$.

| $kT$ | Left at the end | End known: $u(k)/k$ is $u/c_0$ times | End free: times |
| --- | --- | --- | --- |
| 1 | 37 % | 1.3 | 10 |
| 2 | 14 % | 1.1 | 4.2 |
| 3 | 5 % | 1.3 | 3.0 |
| 5 | 0.7 % | 1.6 | 2.5 |
| 7 | 0.1 % | 2.1 | 2.6 |

With a known end two times $1/k$ is best. With a free end stay for about five times $1/k$, which is seven half-lives. After that you only collect flat points.

## The trick that hides the end {#sec:hon-hidden-end}

Before there were computers, people had a fine idea. Read the signal at $t$ and again one fixed step $T$ later, and never ask for the end.

Put $t + T$ into @eq:hon-free-end. The exponential gets a factor $q = \mathrm{e}^{-kT}$, the same for each pair. So
$$ x(t+T) = q\,x(t) + (1-q)\,E. $$ {#eq:hon-one-step-later}
Plot the later reading against the earlier one, and the points of an order one fall on a line. Its slope is $q$, and this gives $k$. And where is the end? When nothing changes any more, the later reading is equal to the earlier one. So the line crosses the diagonal at $E$.

::: figure fig:hon-line-that-hides-the-end {fig=p4-03-line-that-hides-the-end width=0.8}
Run 26, each reading against the one 8 minutes later. The slope is 0.480, so $k$ = 0.0919 ± 0.0004 per minute. The line meets the diagonal at 330.3 mmHg.
:::

From one table we have the constant and the end, with a ruler. But do not think that the end is no longer a problem. It is hidden, and the tie is still there. When the run is short, the pairs stay far from the diagonal. You must draw a long line to reach it, and a small turn of the line moves the crossing far away.

Names go with such plots, and @exr:hon-one-step-apart has a second one of the family. The notes say what we know about their history.

## What do we write for run 26? {#sec:hon-write-run-26}

Two things that we know are missing in all four notes. The gauge was read to 1 mmHg, and the smooth table hides this. And the end of the paper is itself a kind of reading, with an uncertainty of 0.54 mmHg.

So give each of the 16 points an uncertainty of 1 mmHg. Take the 331.3 as a seventeenth reading, with its 0.54. Leave the end free, and let all seventeen pull at it. The fit gives $k$ = 0.0916 ± 0.0006 per minute with the end at 331.0 mmHg. This is the grey band in @fig:hon-four-answers. Notes 2 and 3 are inside or at its edge, note 1 is a little outside, and note 4 is far away, where a mistake in the chemistry belongs.

The uncertainty is two to three times what the programs printed, and it is the first one in this chapter that we would sign for this *run*.

::: check chk:an-end-that-nobody-knows
1. Somebody takes an end that is too small. Is $k$ too large or too small? Say it without a formula.
2. Two numbers from a fit have $u$ = 3 each and $r$ = −1. What is the uncertainty of their sum? And of their difference?
3. A decay has $k$ about 0.02 per second. You cannot measure the end by other means. How long do you follow it?
4. @fig:hon-check-end shows two runs of the same reaction. For each one say whether you would let the end free, and what you would do with the other run.
:::

::: figure fig:hon-check-end {fig=p4-03-check-end width=1}
For the check question 4. Twelve readings on each side: one run was stopped early and one late. The three curves have the ends 34, 40 and 50. Invented.
:::

One run has now an honest number. Then somebody repeats it.
