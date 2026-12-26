---
title: Take the Mean
---

## Sixteen readings {#sec:noi-sixteen}

An instrument trembles by 4 units. You want to know the reading to 1 unit. A better instrument costs a year of your pay. What can you do this afternoon?

Read again, and again, sixteen times, and take the mean. @fig:noi-sixteen shows 16 times 16 readings and the 16 means. The means lie four times closer together.

::: figure fig:noi-sixteen {fig=a3-02-mean-of-sixteen width=1}
Left: 256 single readings with a standard deviation of 4. Right: the means of each sixteen in a row, on the same scale. Their standard deviation is 1. Simulated.
:::

You know the law for this from F3 (@law:sca-mean-of-many). Here it is once more, because the whole chapter hangs on its one condition.

::: derivation der:noi-mean (Two readings, then n) {lean="none: the same statement is checked in Volume F3 as der:sca-mean-of-many"}
One reading scatters by $s$. No reading knows of any other.

1. Add two readings. The squares of the scatters add (@eq:sca-squares-add), so the sum scatters by $\sqrt{s^2 + s^2} = \sqrt{2}\,s$.
2. The mean of the two is half of the sum. Its scatter is $\sqrt{2}\,s/2 = s/\sqrt{2}$.
3. Add $n$ readings. Each one brings another $s^2$. The sum scatters by $\sqrt{n}\,s$, and the mean by $\sqrt{n}\,s/n = s/\sqrt{n}$.
:::

::: law law:noi-mean (What repeats gain) {evidence=lab:noi-twenty-pictures lean="none: an empirical law for real readings; its mathematics is der:noi-mean"}
If the readings do not know of each other, then the mean of $n$ readings scatters by
$$ s_\mathrm{mean} = \frac{s}{\sqrt{n}}, $$ {#eq:noi-mean}
and the signal-to-noise ratio grows by $\sqrt{n}$.
:::

Why the root, and not $n$ itself? Toss a coin. For heads take one step to the right, and for tails one step to the left. After 100 tosses you are not 100 steps away, because most steps have undone each other. You are also not at home. Typically you are about ten steps away (@fig:noi-coin). The errors of 100 readings walk in the same way. Their sum is about ten errors large, and the mean divides this by a hundred.

::: figure fig:noi-coin {fig=a3-02-why-the-root width=1}
Forty walks of 100 steps by the toss of a coin. The two curves are the root of the number of steps, up and down. About two of three walks end between them. Simulated.
:::

## Scan upon scan {#sec:noi-scans}

Many instruments do not give one number but a whole curve, a spectrum. They run through it once, which one calls a scan, and then again and again. A program adds the scans and divides by their number. This is **averaging**, and it works at each point of the curve. The signal is at the same place in each scan, so it stays. The noise is somewhere else each time, so it shrinks (@fig:noi-scans).

::: figure fig:noi-scans {fig=a3-02-scans-add-up width=1 interactive=add-the-scans}
One weak peak after 1, 4, 16 and 64 scans. In the first line the height of the peak is as large as the noise of one point. On the web you choose the number of scans. Simulated.
:::

::: example ex:noi-sixteen (From three to twelve)
After one scan a peak has $S/N = 3$. What is it after 16 scans? And how many scans does it take to get to 30?

By @eq:noi-mean the ratio grows by $\sqrt{16} = 4$, so it is 12.

For 30 the ratio has to grow by $30/3 = 10$. This takes $10^2 = 100$ scans.

*What this means:* the first 16 scans bring the ratio from 3 to 12. The next 16 bring it only to 17. If a scan takes one minute, the way from 3 to 12 costs 15 more minutes, and the way from 12 to 30 costs 84.
:::

In general, if you have the ratio $r$ and you want the ratio $r_\mathrm{goal}$, you need

$$ n = \left(\frac{r_\mathrm{goal}}{r}\right)^{2} $$ {#eq:noi-scans}

times the scans that you had.

## The price of a digit {#sec:noi-price}

Now you can check your prediction from the first pages. The noise is to go from 5 to 0.5. That is a factor of 10, and it costs $10^2 = 100$ readings. Ten readings give 1.6, and fifty give 0.7.

One more digit always costs a factor of 100 (@fig:noi-price). If one digit takes a minute, the next one takes more than an hour and a half, and the one after it takes a week.

::: figure fig:noi-price {fig=a3-02-price-of-a-digit width=1}
What the noise of 5 becomes with more readings. Each step down by a factor of ten costs a hundred times as many. The times on the upper edge are for one reading each second. Computed.
:::

Stop for a moment and look at the last sentence with suspicion. A *week* of readings? What does a lamp do in a week? The law has a condition, and here it breaks.

## When readings know each other {#sec:noi-neighbours}

The law says "if the readings do not know of each other". When do they know each other?

- When they stand near each other in slow noise. A high reading has high neighbours. Ten of them in a row tell you hardly more than one.
- When a program has smoothed the record before you got it. Then each point has a part of its neighbours in it.
- When all of them share the same fault: the same badly washed cup, the same wrong wavelength, the same day.

In the last case the readings can lie as close together as you like. They are all wrong by the same amount, and their mean is too (@eq:sca-shared-push). F3 has the formula for readings in groups (@eq:sca-shared-part). It says that you should repeat *that* step which scatters most. If the days differ, use more days, and not more readings on the same day.

::: check chk:noi-days
You can pay for 100 readings of one water. Plan 1: four days with 25 readings each. Plan 2: 25 days with 4 readings each (@fig:noi-check-days). Single readings of one day scatter by 5. The means of the days scatter by 2, because each day the instrument is set up anew.

1. Which plan gives the steadier mean? Say it without a calculation first.
2. Compute both with $\sqrt{2^2/(\text{days}) + 5^2/100}$.
3. Why does Plan 1 not get better if you read 1,000 times on each of the four days?
:::

::: figure fig:noi-check-days {fig=a3-02-check-mean-of-means width=1}
For @chk:noi-days. One dot is one reading, and one box is one day.
:::
