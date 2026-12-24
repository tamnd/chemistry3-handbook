---
title: Solutions
---

## Check yourself

::: answer chk:what-a-logarithm-does
1. 1/50 = 0.02, and 1/5 = 0.2. The same error in the signal, ten times as large in the logarithm.
2. The one with twice the $c$ has four times the weight.
3. A plain line of logarithms with equal votes. Each logarithm has the same uncertainty of 0.03.
4. B. The sizes must shrink with $c^2$. In A all points have equal votes, and in C the last points have the most.
:::

::: answer chk:fit-the-curve-itself
1. A gap can be positive or negative, and in a plain sum they would cancel. The square also makes one large gap cost more than several small ones.
2. Those of the second friend. The scatter is $\sqrt{40/10} = 2.0$ for the first and $\sqrt{150/58} = 1.6$ for the second.
3. Plot the curve with the points. The program has lost its way. Give it a better start, from the slope of a line of logarithms, and run it again.
4. About $k$ = 0.12 and $c_0$ = 60. With $k$ = 0.11 follow the valley: the best $c_0$ is then about 58.5.
:::

::: answer chk:what-is-left-over
1. An order lower than one. The data are first below the curve, then above it, then below again, so they are less bent than an exponential. Look also at the start: a slow beginning, as in a bulb that is still cold, leaves such signs too.
2. The residuals against the time. Ask also how much had reacted at the last point.
3. "The data do not decide between order one and order two." Then give the constant for each, or follow the next run longer.
4. Something else. The points jump to both sides of zero, so the law is good. They jump more and more towards the end, so the errors of the logarithms are not equal, and equal votes were wrong.
:::

::: answer chk:an-end-that-nobody-knows
1. Too large. With an end that is too small, there seems to be less left than there is, above all near the end of the run. The amount seems to run out faster.
2. The sum is certain, with 0. When one is too large, the other is too small by the same amount. The difference has 6.
3. About five times $1/k$, which is 250 s.
4. The right run: let the end go free, because the points show it. The left run cannot find its end: all three curves pass through its points. Measure the end by another way, or follow the reaction longer.
:::

::: answer chk:one-constant-from-many-runs
1. By a few percent, not by 0.1. The two values differ by 4 percent, so their mean is uncertain by about 2 percent, and with only two runs even this is a rough number.
2. $5/\sqrt{6} = 2.0$ percent. For 1 percent you need 25 runs.
3. The program takes each point as an independent try. An error that is the same in a whole run is then counted as if it cancelled, and the uncertainty comes out far too small.
4. The number of runs, the temperature with its uncertainty, the law, the way to the end, and what the ± contains. Seven digits do not replace them.
:::

## Problems

::: answer exr:hon-error-of-a-log
0.01, 0.04 and 0.4. It is not the same in both directions: +0.34 upwards and −0.51 downwards for the reading 5.
:::

::: solution exr:hon-error-of-a-log
$u(\ln c) = u/c$ gives $2/200 = 0.01$, $2/50 = 0.04$ and $2/5 = 0.4$. Now the real steps: $\ln 5 = 1.609$, $\ln 7 = 1.946$ and $\ln 3 = 1.099$. Upwards it is 0.337, and downwards 0.511. The rule $u/c$ takes the logarithm for a straight line near the reading. That is a good picture when $u$ is small beside $c$, and at 5 ± 2 it is not.
:::

::: answer exr:hon-weights-for-five
1, 0.263, 0.056, 0.019 and 0.0006. The colleague's constant comes out well, but the reason is wrong.
:::

::: solution exr:hon-weights-for-five
The weights are $(c/80)^2$: 1, 0.263, 0.056, 0.019 and 0.0006. The three lines give $k$ = 0.087 per minute for equal votes, 0.069 for earned votes, and 0.067 for the first four with equal votes. The invented reaction has 0.070.

The last logarithm has an uncertainty of $2/2 = 1$. So the point is not wrong. It lies about where a reading with this error may lie. With its earned weight it does no harm, and you need no judge who decides which points look right. If you throw out points by their looks, you will one day throw out the one that had something to say.
:::

::: answer exr:hon-read-ellipse
$k$ = 0.0764 per minute, with an uncertainty of 0.0017.
:::

::: solution exr:hon-read-ellipse
The box goes from 0.076 to 0.084 and from 38 to 42. The ellipse touches all four sides, and it leans to the left, because $r$ is negative. @fig:hon-answer-ellipse shows it.

The slant has the slope $r\,u_k/u_E = -0.9 \times 0.004/2 = -0.0018$ per unit of the end. The end moves up by 2, so $k$ falls by 0.0036 to 0.0764. The uncertainty shrinks to $0.004\,\sqrt{1-0.81} = 0.0017$. This is right if the friend's end is exact. If it has an uncertainty itself, a part of it comes back through the slope.

::: figure fig:hon-answer-ellipse {fig=p4-03-answer-ellipse width=0.8}
The box, the ellipse and the slant for @exr:hon-read-ellipse. At the end 42 the slant is at 0.0764.
:::
:::

::: answer exr:hon-write-a-report
$k$ = 0.0122 ± 0.0003 s⁻¹ at 30.0 ± 0.1 °C, from three runs. Several things are missing, and the solution names them.
:::

::: solution exr:hon-write-a-report
One way to write it: "The dye loses its colour with an order of one and $k$ = 0.0122 ± 0.0003 s⁻¹ at 30.0 ± 0.1 °C. This is the mean of three runs with 25 readings each, followed until 99 percent had reacted. To each run we fitted an exponential curve with equal weights and a free end. The ± is the standard uncertainty of the mean, from the scatter between the runs ($s$ = 0.0005 s⁻¹), and no error that all runs share is in it."

The ±0.0001 of the program does not appear, because the runs differ by much more. What is missing in the notebook: the equation of the reaction and what else is in the solution, the error of the signal, the ends that the fits found, the residuals, and the place where the readings are kept. The 0.1 °C of the bath needs a word too. Without the activation energy nobody can say what it does to $k$.
:::

::: answer exr:hon-r-squared-of-the-wrong-order
Order one, with 0.9999 against 0.9991 for order zero and 0.9973 for order two. The residuals decide more than these numbers do, and one late reading decides best.
:::

::: solution exr:hon-r-squared-of-the-wrong-order
The line of $c$ has $r^2$ = 0.9991, that of $\ln c$ 0.9999, and that of $1/c$ 0.9973. All three look fine. The differences are in the third digit and nobody should bet on them.

Now fit the three curves to $c$ itself and look at what is left over, in mmHg. Order zero leaves 0.7, −0.6, −0.8, 0.7. Order one leaves −0.3, 0.4, 0.2, −0.3. Order two leaves −1.0, 1.5, 0.9, −1.4. A gauge that is read to 1 mmHg cannot rule out order zero with these four points. Order two is less likely, but you should not swear to it either.

The laws part later. At 12 minutes order zero promises 71 mmHg, order one 113 and order two 134. One reading there is enough, and the run has 113.5. At 38 minutes order one and order two are at 10 and 56 mmHg, and 11.3 were left. So take the reading late, and not between the others.
:::

::: answer exr:hon-end-from-three
The end is at 329.8 mmHg, and $k$ = 0.094 per minute. With the last number larger by 1 they are 333.7 and 0.083.
:::

::: solution exr:hon-end-from-three
The two gains are $309.0 - 285.7 = 23.3$ and $320.0 - 309.0 = 11.0$. Their ratio is $q = 0.472$, and $k = -\ln(0.472)/8 = 0.0938$ per minute. All later gains are $q, q^2, \dots$ of the last one, and together they are $11.0\,q/(1-q) = 9.8$. The end is $320.0 + 9.8 = 329.8$ mmHg.

With 321.0 in the last place the ratio is 0.515, $k$ = 0.0829 and the end 333.7. With 319.0 it would be 326.5 and 0.106. An error of 1 mmHg in one reading moves the end by about 4 and the constant by 12 percent. Bet little. Three points near the end are a good first guess for a program, and not a result.
:::

::: answer exr:hon-one-step-apart
$x(t+T) - x(t) = A\,(1-\mathrm{e}^{-kT})\,\mathrm{e}^{-kt}$. The two gains of run 26 give $k$ = 0.0928 per minute.
:::

::: solution exr:hon-one-step-apart
Subtract, and the end $E$ drops out:
$$ x(t+T) - x(t) = -A\,\mathrm{e}^{-k(t+T)} + A\,\mathrm{e}^{-kt} = A\,(1-\mathrm{e}^{-kT})\,\mathrm{e}^{-kt}. $$
The factor $A(1-\mathrm{e}^{-kT})$ is the same for all points. So the logarithm of the gain is a constant minus $kt$.

For run 26 the time between the two gains is 26 minutes, and $\ln(122.8/11.0) = 2.413$. This gives $k = 2.413/26 = 0.0928$ per minute. With all eight gains that the table allows, 122.8, 101.2, 84.2, 70.2, 49.3, 33.4, 23.3 and 11.0, it is 0.0923 with the weight of the square for each, and 0.0925 with equal weights.

If $T$ is small, the two readings are nearly equal. The gain is then a small difference of two large numbers, and it has the errors of both. Then you take the logarithm of a number that is mostly noise, and the whole of @sec:what-a-logarithm-does comes back.
:::

::: answer exr:hon-six-runs
Weighted mean 4.93 ± 0.01, ratio of Birge 6.9, plain mean 5.04 ± 0.09. Print the last one: $k$ = (5.04 ± 0.09) × 10⁻³ s⁻¹.
:::

::: solution exr:hon-six-runs
The weights $1/u^2$ are 1111, 2500, 625, 1111, 400 and 2500. They give the mean 4.933 with the uncertainty $1/\sqrt{\sum w} = 0.011$. The sum of $w\,(k_i - \bar{k})^2$ is 237 for 5 differences. The ratio of Birge is $\sqrt{237/5} = 6.9$. The runs lie seven times as far apart as their bars allow, so the bars do not hold the whole error.

The plain mean is 5.04, the standard deviation is 0.215, and $0.215/\sqrt{6} = 0.088$. The weighted mean follows two runs with small bars, 4.86 and 4.78. We have no reason to trust these two more than the others, because the scatter that counts is the one between the runs, and each run has the same share of it.
:::

::: answer exr:hon-error-in-percent
$w = c^2/(u_0^2 + a^2c^2)$. It is $1/a^2$ for a large $c$ and $c^2/u_0^2$ for a small one. The two errors are equal at $c$ = 50.
:::

::: solution exr:hon-error-in-percent
The uncertainty of the logarithm is $u/c$, so
$$ w = \frac{1}{(u/c)^2} = \frac{c^2}{u_0^2 + a^2c^2}. $$
When $c$ is large, $a^2c^2$ is much larger than $u_0^2$, and $w$ goes to $1/a^2$: all points count the same, and the plain line is right. When $c$ is small, $u_0^2$ wins and $w = c^2/u_0^2$, as for the gauge. The two parts are equal where $u_0 = a\,c$, at $c = 1/0.02 = 50$. A run from 1000 down to 200 may use the plain line. A run that goes on to 5 may not.
:::

::: answer exr:hon-one-bad-point
The line. It moves by 0.0097 and the curve by 0.0007. Plot the residuals of the curve: one point sticks out by 10 mmHg.
:::

::: solution exr:hon-one-bad-point
In the plain line the last point has the longest lever and the same vote as the others, and 10 mmHg are half of what is left there: 21.3 in place of 11.3. The logarithm jumps by 0.63. The constant falls from 0.0900 to 0.0803. The curve sees a gap of 10 mmHg in a run of 331, at a time when the curve is nearly flat and says little about $k$. It moves from 0.0914 to 0.0907.

The curve also shows you the slip. Its residuals are +10.5 for the last point and at most 1.1 for all the others. In the line of logarithms the fault is smeared over its neighbours.

Our rule: a point may go when you know a cause that has nothing to do with its value, such as a slip in the copy, a note in the book or a leak. Go back to the source first. If you find no cause, keep it, or give both results, with it and without it. And always write down that you did it.
:::

::: answer exr:hon-how-long
To about 8 to 10 percent. For 3 percent about 52 minutes are needed.
:::

::: solution exr:hon-how-long
A half-life of 12 minutes means $k = 0.693/12 = 0.058$ per minute, so $kT = 1.16$ after 20 minutes. The table has the factor 10 for $kT = 1$ and 4.2 for $kT = 2$ with a free end. With an error of 1 percent that is somewhat less than 10 percent. (The full computation gives 8.2.) For 3 percent you need the factor 3.0, which belongs to $kT = 3$, or $3/0.058 = 52$ minutes.

In your drawing both ellipses lean to the left, because a higher end goes with a smaller constant. The one of the short run is long and thin, with a correlation of −0.99. The one of the long run is nearly three times narrower in $k$ and more than five times in the end. It leans less, with −0.91.
:::

::: answer exr:hon-limit-of-the-end
$\delta k/k = -4\,\delta/c_0$ and $\delta c_0 = 0$.
:::

::: hint exr:hon-limit-of-the-end
With the end too large by $\delta$, the fit gets the readings $c + \delta$. Ask which small changes of $c_0$ and $k$ copy the constant $\delta$ best. Near the true values the curve changes by $\delta c_0\,\mathrm{e}^{-kt} - c_0\,\delta k\,t\,\mathrm{e}^{-kt}$. Replace the sums over the readings by integrals from zero to infinity.
:::

::: solution exr:hon-limit-of-the-end
Write $a = \delta c_0$ and $b = -c_0\,\delta k$. We look for the $a$ and $b$ that make
$$ \int_0^\infty \big(\delta - a\,\mathrm{e}^{-kt} - b\,t\,\mathrm{e}^{-kt}\big)^2\,\mathrm{d}t $$
as small as possible. (The integral of $\delta^2$ by itself has no limit, but it does not depend on $a$ and $b$. Take a long time in place of infinity, and nothing changes in what follows.) The slopes with respect to $a$ and $b$ must be zero:
$$ \frac{a}{2k} + \frac{b}{4k^2} = \frac{\delta}{k}, \qquad \frac{a}{4k^2} + \frac{b}{4k^3} = \frac{\delta}{k^2}. $$
Multiply the first by $2k$ and the second by $4k^2$. Then $a + b/2k = 2\delta$ and $a + b/k = 4\delta$. The difference gives $b = 4k\delta$, and so $a = 0$. With $b = -c_0\,\delta k$ this is $\delta k/k = -4\,\delta/c_0$.

A shorter run gives less. By computer, with many readings and for 1 percent in the end, $k$ moves by 1.6 percent when $kT = 1$, by 2.9 percent when $kT = 3$, and by 3.7 percent when $kT = 5$. The plain line has 1.7, 5.6 and 22 percent for the same runs. It has no limit, because in @eq:hon-end-moves-k each point pulls with $1/c_i$, and this grows without end when $c_i$ goes to zero. The longer you wait, the worse it becomes.
:::

::: answer exr:hon-drifting-baseline
A bow with a slope at the end: the zero of the instrument drifts down. With a drift as a fourth number $k$ = 0.098 ± 0.002 per minute. We made the run with 0.100.
:::

::: hint exr:hon-drifting-baseline
A reaction of order one cannot rise to 93 and then fall. What else can change slowly in an hour? Add a straight line in the time to the law, with one more free number, or use only the part of the run in which the drift is small.
:::

::: solution exr:hon-drifting-baseline
The residuals go plus, minus, plus, minus, and the last three fall. The readings themselves fall after minute 45. The law of order one has no way to do this. So either there is a second reaction, or the zero of the instrument moves.

Take the second as an assumption, and write $x = E - A\,\mathrm{e}^{-kt} + gt$. The fit gives $k$ = 0.098 ± 0.002 per minute, $E$ = 100.5 ± 1.2 and $g$ = −0.158 ± 0.024 per minute. The scatter falls from 1.12 to 0.46. By hand, try some values of the drift, add it back to the readings and fit each time. The sum of squares is 12.5 without a drift, 3.2 with −0.10, 1.9 with −0.15 and 2.5 with −0.20.

Another way is to use the first 30 minutes only. This gives 0.104 ± 0.003. It is closer to the truth than 0.111 and needs no law for the drift, but the drift is still in it.

The number $r^2$ compares with a level line, and any curve that rises to 90 and stays there is far better than a level line. So 0.999 says that something reacted. It does not say that the constant is right, and here it is wrong by 11 percent, almost four times the printed ±. What we had to assume: that the drift is straight in time, and that no second reaction makes it. A run with the instrument and no reaction would test it.
:::

::: answer exr:hon-grid-by-hand
$k$ = 0.0913 per minute, with $c_0$ = 340 mmHg. All 16 points give 0.0914.
:::

::: hint exr:hon-grid-by-hand
Call $e_i = \mathrm{e}^{-kt_i}$. For a line $c = c_0 e$ through zero the best slope is $c_0 = \sum c_i e_i / \sum e_i^2$. For a parabola through three points at equal steps $h$, with the values $Q_1$, $Q_2$ and $Q_3$, the lowest place is $h\,(Q_1 - Q_3)/\big(2\,(Q_1 - 2Q_2 + Q_3)\big)$ away from the middle one.
:::

::: solution exr:hon-grid-by-hand
For $k$ = 0.090 you get $c_0$ = 337.34 and $Q$ = 2.53. For 0.091 it is 339.44 and 0.58, and for 0.092 it is 341.55 and 1.10, all in mmHg and mmHg². Keep five digits on the way, because $Q$ is made of small differences.

The parabola has its lowest place at
$$ \qty{0.091}{} + \frac{\qty{0.001}{}\,(\qty{2.53}{} - \qty{1.10}{})}{2\,(\qty{2.53}{} - \qty{1.16}{} + \qty{1.10}{})} = \qty{0.0913}{}. $$
A program finds 0.09128, with $c_0$ = 340.0 and $Q$ = 0.48. Four points and a calculator give the constant of 16 points to 0.1 percent. That is luck in part, because the ± from four points is wider.
:::

::: answer exr:hon-plan-for-one-percent
About 1000 minutes for each run, 20 readings, 11 runs, and a bath that is good to a few hundredths of a kelvin. Do not buy the instrument.
:::

::: hint exr:hon-plan-for-one-percent
The table of @sec:hon-how-long gives the error of one run. Join it with the 3 percent between runs, as squares. Then use @eq:hon-mean-of-runs to find $N$.
:::

::: solution exr:hon-plan-for-one-percent
*The run.* The end is not known, so follow for $kT = 5$. That is $5/0.005 = 1000$ minutes, about 17 hours. With 20 readings the factor is 2.5, and $u/c_0 = 1/200 = 0.005$. One run then gives $k$ to 1.25 percent.

*The runs.* Together with the 3 percent between runs one result is uncertain by $\sqrt{3^2 + 1.25^2} = 3.25$ percent. For 1 percent you need $N = 3.25^2 = 10.6$, so 11 runs.

*The bath.* One kelvin is worth 11.5 percent. An error of the thermometer is the same in all runs, and no mean removes it. For 1 percent the bath may be off by 0.09 K at the most, and then there is no room for anything else. Ask for 0.03 K, which is 0.35 percent.

*The instrument.* Four times as many readings halve the error of a run, from 1.25 to about 0.6 percent. The result of a run is then uncertain by $\sqrt{3^2 + 0.6^2} = 3.06$ percent, and you need 10 runs in place of 11. Save the money, and find out why the runs differ by 3 percent.
:::
