---
title: How far must the run go?
---

Let us go back to the two students. Here is their table, with times in minutes and concentrations in mol/L.

| $t$ | 0 | 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $c$ | 1.00 | 0.96 | 0.91 | 0.85 | 0.80 | 0.76 | 0.74 | 0.69 | 0.66 |

Each reading has an error of 0.01 mol/L, which is 1 percent of the first one. All numbers of this table are invented.

## Two lines, both straight {#sec:rfd-two-lines}

::: figure fig:rfd-try-first-order {fig=t6-02-try-first-order width=1}
The logarithm of $c$ against the time. A first-order reaction gives a straight line here. The first nine readings do. The five later ones do not.
:::

For order one you draw $\ln c$, for order two $1/c$. Volume P4 shows how each law gives its own line (@sec:fad-the-power). It also shows why it is better to fit the curve itself than the line, because the logarithm changes the size of the errors (@law:hon-weight-of-a-log). We draw the lines to look, and we fit the curves to count.

The fits of the first nine readings give these numbers.

| | First order | Second order |
| --- | --- | --- |
| Constant | $k = \qty{0.0175}{1/min}$ | $k_\mathrm{II}c_0 = \qty{0.0205}{1/min}$ |
| Mean miss of a reading, mol/L | 0.009 | 0.012 |
| Tube for 90 percent, $\tau$ in min | 132 | 439 |
| Stirred tank for 90 percent, $\tau$ in min | 514 | 4390 |

Look at the second line. The first-order law misses the readings by a little *less*! A computer that must choose will choose it. If you ask for the famous number $R^2$, it is 0.995 for the first law and 0.991 for the second.

Now look at the last line. The two tanks differ by a factor of 8.5.

::: example ex:rfd-two-tanks (Five cubic metres or forty-four)
The flow is 10 L/min, and 90 percent of A must react. Compute the volume of the tank from each of the two laws.

*Order one.* The balance @eq:rfd-tank with $r = kc$ gives $\tau = \dfrac{c_0 - c}{kc} = \dfrac{0.90}{0.0175 \times 0.10} = \qty{514}{min}$. The volume is $514 \times 10 = 5140$ L, so 5.1 cubic metres.

*Order two.* With $r = k_\mathrm{II}c^2$ it is $\tau = \dfrac{0.90}{0.0205 \times 0.10^2} = \qty{4390}{min}$, and the volume is 44 cubic metres.

*Look back.* At $c_0$ the two laws have nearly the same rate. At a tenth of $c_0$ the second law is ten times slower than at first sight, because the rate falls with the square. The tank lives at this low concentration, and the nine readings stop at 0.66.
:::

## Go further {#sec:rfd-which-one}

::: figure fig:rfd-try-second-order {fig=t6-02-try-second-order width=1}
The same fourteen readings as $1/c$ against the time. Now the line is straight to the end.
:::

The students go back and let the flask stand. At 50, 75, 100, 150 and 200 minutes they read 0.50, 0.40, 0.34, 0.24 and 0.20 mol/L.

Now there is no doubt. The best first-order curve misses the fourteen readings by 0.066 mol/L in the mean. That is nearly seven times the error of a reading. The second-order curve misses them by 0.010, and this is as good as the readings allow. The law is second-order. This is also the law with which we made the table.

What has changed? Not the care, and not the instrument. At the end of the first run a third of A had reacted. Now it is four fifths.

::: figure fig:rfd-how-far-to-run {fig=t6-02-how-far-to-run width=1}
We computed 20,000 tables of eight readings for each point, all with the second-order law and with 1 percent of error. The height is the share of the tables that the wrong, first-order law fits better.
:::

How far is far enough? You can ask a computer, and @fig:rfd-how-far-to-run shows its answer. Stop at 10 percent, and the wrong law wins in 46 of 100 tables. You could throw a coin instead. Stop at 30 percent, and it still wins in 18 of 100. At 40 percent these are 4, and at 50 percent it is one table in 500.

So with eight readings of 1 percent, half of the way is enough to tell order one from order two. With 3 percent of error the wrong law still wins 17 of 100 times there. You would have to go on to about 70 percent. Volume P4 gives the largest gap between the two curves in @ex:fad-how-far, and the reason why a short run hides its order in @sec:hon-too-short.

There is a second reason to go far, and it is the better one. *Go at least as far as the vessel will go.* If the tank is to reach 90 percent, then a table that ends at 66 percent of A asks you to believe in a law where nobody has looked.

## Look at what is left over {#sec:rfd-left-over}

::: figure fig:rfd-left-over {fig=t6-02-left-over width=1}
What the readings have more or less than the curve. Above for the first-order law, below for the second-order law. The grey bands are one error of a reading wide on each side.
:::

Take away the curve from each reading. What is left over is called the [residual]{.idx}. If the law is right, only the errors are left, and errors have no plan. They go up and down without order, and about two of three lie in the band.

In the upper part of @fig:rfd-left-over there is a plan. The early readings all lie below the curve, and the late ones all lie above it. The curve is too stiff for the points. Such a pattern says "wrong law" more loudly than any number.

The rule goes only in one direction. A pattern says no. *No* pattern does not say yes. It says: these readings have no quarrel with this law. The first nine readings had no quarrel with either.

::: check chk:rfd-pattern
::: figure fig:rfd-check-pattern {fig=t6-02-check-pattern width=1}
What is left over from three fits, each with twelve readings of the same error.
:::

Which of the three says no to its law? Which one says something about the error of the readings? What would you do next in each case?
:::

## Which vessel forgives? {#sec:rfd-which-vessel-forgives}

::: figure fig:rfd-choose-the-order {fig=t6-02-choose-the-order width=1 interactive=rfd-choose-the-order}
Slide the order of the law, and choose how many readings count. Below the curve stands what is left over, and at the right the tank for 90 percent.
:::

A small error in the *constant* does little harm. Take a first-order reaction in a tank with $X = k\tau/(1 + k\tau)$. Change $k$ by a small share, and look at $X$:
$$ \Delta X = X(1 - X)\,\frac{\Delta k}{k}. $$ {#eq:rfd-forgiven}
At $X = 0.90$ an error of 10 percent in $k$ moves the conversion by 0.009. The vessel forgives it.

An error in the *order* is not forgiven, if the vessel works far from the readings. Use the slider in @fig:rfd-choose-the-order with all fourteen readings. Orders from 1.9 to 2.1 fit almost equally well. Their tanks for 90 percent are 3700 and 5400 minutes. This is what an uncertain law costs, even when the data are good.

So the two errors play different games. The error of a constant is shared out and gets smaller. The error of a law grows with each step away from the readings.

::: pitfall pit:rfd-outside-the-range (The law ends where the readings end)
A rate law from a fit is a summary of the readings. Inside their range it is a good one. Outside it is a guess with a formula. Write the range next to the constant: "for $c$ from 0.2 to 1.0 mol/L".
:::
