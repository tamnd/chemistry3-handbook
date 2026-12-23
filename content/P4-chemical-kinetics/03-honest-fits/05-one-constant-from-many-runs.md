---
title: One constant from many runs
---

Daniels and Johnston did not stop after one bulb. At 45 °C they have three runs: 0.0309, 0.0293 and 0.0294 per minute (page 70). Each is the constant of the paper: the mean of the constants from one reading to the next, with the start of the paper. One run is good to about 0.3 percent, if you believe the scatter around its curve. The first and the second differ by 5 percent.

That is not bad work. It is what repetition is for. A second bulb has another filling, another day, another hand on the stopwatch, and all that was constant *within* the first run and wrong there is now free to differ.

::: figure fig:hon-within-and-between {fig=p4-03-within-and-between width=1}
Thirteen runs at five temperatures, each as its distance from the mean of its group [@daniels1921]. The small bars are 0.3 percent, the scatter inside run 26 that a program prints. We put them on every run to compare. The runs differ by far more than their bars.
:::

Two things about this table must be said. The paper has a fourteenth run, number 25 at 65 °C, with only 32.6 mmHg at the start. Its constant is 0.345 per minute, 18 percent above the mean of the other two. The authors left it out of their mean, and we do too, so our scatter is that of the thirteen runs in their means. And one run at 25 °C stands as 0.00801 in the table on page 70 and as 0.00201 in the full table before it. Only the second one gives the printed mean, so we use it.

## Two kinds of scatter {#sec:hon-two-kinds}

F3 has the names for this (Chapter 8). There is a scatter $s_\mathrm{r}$ within a run and a scatter $s_\mathrm{L}$ between runs, and one single run is uncertain by both (@eq:man-both). When you have $N$ runs, the uncertainty of their mean is
$$ u = \sqrt{\frac{s_\mathrm{L}^2 + s_\mathrm{r}^2}{N}} = \frac{s}{\sqrt{N}}, $$ {#eq:hon-mean-of-runs}
and $s$ is the standard deviation of the results, one from each run. It has both kinds in it already. You need not take them apart.

::: example ex:hon-three-runs (Three runs at 45 °C)
The mean of the three is
$$ k = \frac{k_1 + k_2 + k_3}{3} = \qty{0.0299}{1/min}, $$
with $k_1 = \qty{0.0309}{1/min}$, $k_2 = \qty{0.0293}{1/min}$ and $k_3 = \qty{0.0294}{1/min}$. Their standard deviation is $s = \qty{0.00090}{1/min}$, and with $N = 3$
$$ u = \frac{s}{\sqrt{N}} = \qty{0.00052}{1/min}, $$
or 1.7 percent. If you had joined the three with bars of 0.3 percent, you would have written 0.00005. That is ten times too good.
:::

This is the answer to the oldest trap of a fit. Put all the points of all runs into one file and fit them together, and the program counts 48 points. It divides by $\sqrt{48}$. But the number of *independent* tries is three. Fit each run on its own, and then take the mean of the constants.

::: figure fig:hon-one-value {fig=p4-03-one-value width=1}
Three runs and one value. Left, joined with the bars of the program: the band is thin, and no run lies in it. Right, joined with the scatter between the runs: the band is honest. Runs at 45 °C, the bars as in the last figure.
:::

What about weights? Runs with small bars get more weight when the bars tell the truth (@eq:man-weighted-mean). When the scatter between the runs is much larger than each bar, the true uncertainty is nearly the same for all of them, and the plain mean is right. The test is the ratio of Birge (@eq:man-birge). If it is far above 1, your bars are too small.

## When there are only two {#sec:hon-only-two}

At 55 °C there are two runs, 0.0909 and 0.0892. They differ by 1.9 percent. So $u$ is 0.9 percent, or 0.0008 per minute. Do you believe it?

Two runs can agree by luck. Look at the whole figure: at 65 °C the two runs are 1 percent apart, and at 35 °C there are three with a scatter of 8 percent. If the same people with the same bulbs have one kind of scatter in percent, then all five groups measure it together. Joined, they give 5.1 percent for one run, from 8 independent differences. For the mean of two runs it is 3.6 percent, four times what the two runs say about themselves.

We take the larger one. It is a choice, and we say that it is one. Somebody can object that slow runs at low temperature are harder than fast ones, so that 5 percent is too much at 55 °C. This may be true. Two runs cannot show it.

So here is the last line of our story. From run 26 we have 0.0916 ± 0.0006 per minute. For the *constant at 55 °C*, the thing that somebody in another town would measure, we write 0.090 ± 0.003 per minute, from two runs, with the scatter of all five temperatures. It is the mean of the two constants of the paper, 0.0909 and 0.0892, because we have fitted only one of these runs ourselves. So line 4 of the report in @fig:hon-report-of-a-constant must name the method of the paper, and not our curve. The four notes said 0.0003 and 0.0002. The truth about the world was ten times wider, and it was never on that sheet of paper.

Where do the 5 percent come from? We do not know. The bath cannot be the cause, if it was as good as the authors say: 0.03 °C (page 65) changes this constant by 0.35 percent. Perhaps it is the filling, or the end pressure, or the hand that drew the curve.

## A report that somebody can use {#sec:hon-report}

A constant without its story is of little use. Someone will want to repeat it, or to join it with another one, or to find your mistake. Here is what they need.

::: algorithm alg:hon-report (What a report of a constant has in it)
1. *The number, its uncertainty and its unit*, with two digits in the uncertainty at the most.
2. *What was measured*: the reaction as an equation, the temperature and its uncertainty, the law with its order.
3. *The data*: how many runs, how many points in each, from which part of the reaction to which.
4. *The fit*: the curve or the line, the weights, and how you got the end.
5. *What the uncertainty contains.* Scatter within a run, or between runs? The end? Name what is missing too.
6. *A place where the readings can be found.*
:::

::: figure fig:hon-report-of-a-constant {fig=p4-03-report-of-a-constant width=1}
Two reports of one constant. The left one has more digits. The right one can be used, tested and corrected.
:::

The six lines cost you five minutes. The paper of 1921 has nearly all of them, and that is why we could take it apart a hundred years later.

::: check chk:one-constant-from-many-runs
1. A run of 500 points gives $k$ with ±0.1 percent. The second run gives a value 4 percent away. How uncertain is your constant, about?
2. You have six runs with a standard deviation of 5 percent. How uncertain is the mean? How many runs do you need for 1 percent?
3. Why is it wrong to put the points of all runs into one fit?
4. @fig:hon-check-report is a sentence from an invented paper. What is missing in it?
:::

::: figure fig:hon-check-report {fig=p4-03-check-report width=0.8}
For the check question 4. An invented report.
:::

Now take the sheet of 1921 yourself, and write a fifth note.
