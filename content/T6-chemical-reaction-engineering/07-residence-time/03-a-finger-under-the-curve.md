---
title: The middle and the width
---

Cut the curve $E(t)$ out of stiff card. Now try to lay it level on the tip of one finger. Where does the finger belong? Most people put it under the highest point, and the card tips over to the right.

## The place where the card is level {#sec:rtd-balance-point}

The long thin tail on the right weighs little. But it is far away, and a small weight far out turns the card as strongly as a large weight close by. So the finger must stand to the right of the top (@fig:rtd-balance-point).

::: figure fig:rtd-balance-point {fig=t6-07-balance-point width=1}
The curve of the invented pulse as a piece of card. It is level when the finger stands at the mean, 3.35 minutes. The top is at 2 minutes.
:::

The place where it is level is the mean. Each strip of the card has a weight, its share $E\,\mathrm{d}t$, and a distance from the start, its time $t$. Multiply the two and add:
$$ \bar t = \int_0^\infty t\,E(t)\,\mathrm{d}t . $$ {#eq:rtd-mean}

The second number of the curve says how wide the crowd is. Take the distance of each molecule from the mean, square it, and take the mean of the squares. The root of this is the standard deviation $\sigma$, as for any row of numbers (@def:sca-standard-deviation):
$$ \sigma^2 = \int_0^\infty (t-\bar t\,)^2\,E(t)\,\mathrm{d}t = \int_0^\infty t^2E(t)\,\mathrm{d}t - \bar t^{\,2} . $$ {#eq:rtd-spread}

::: figure fig:rtd-width {fig=t6-07-width width=1}
Two vessels with the same mean of ten minutes. In the narrow one most molecules stay for 8 to 12 minutes. In the wide one some leave in the first minute, and some stay for half an hour.
:::

A width of 2 minutes is much for a mean of 3 minutes and little for a mean of 3 hours. So compare $\sigma$ with $\bar t$. The number $\sigma^2/\bar t^{\,2}$ has no unit. It is 0 for an ideal tube and 1 for an ideal tank, and we shall see in a moment why.

## Three columns {#sec:rtd-columns}

::: example ex:rtd-a-table-by-hand (Mean and spread of ten numbers)
*What we know.* The table of $c$ from @sec:rtd-colour-to-e. The steps are all one minute, and the curve starts and ends at zero. So each integral is a plain sum.

*What we do.* Put two columns beside $c$: the time multiplied by $c$, and the time squared multiplied by $c$ (@fig:rtd-columns). The sums are 40, 134 and 584.

*The mean* is $134/40 = \qty{3.35}{min}$.

*The spread.* $584/40 = 14.6$, and $14.6-3.35^2 = \qty{3.38}{min^2}$. The root is $\sigma = \qty{1.84}{min}$. Divided by the square of the mean this makes 0.30.

*Look back.* The mean lies to the right of the top, as the card on the finger told us. Half of the salt had left after 3.0 minutes, and this is before the mean, as in the museum. And look at the third column: the 4 g/L at 5 minutes make 100 in it, and the 10 g/L at 2 minutes make only 40. The width is made in the tail.
:::

::: figure fig:rtd-columns {fig=t6-07-columns width=1}
The whole sum on one page. Three columns and their sums give the area, the mean and the spread.
:::

When the times are not evenly spaced, each strip has its own width. Then multiply the mean of the two heights by this width before you add. In @sec:rtd-data-lab you do it with a real record.

## The two clocks must agree {#sec:rtd-mean-is-tau}

The tank of our example holds 7 L, and the pump sends 2 L in a minute. The clock of the pump says $\tau = \qty{3.5}{min}$. The crowd says 3.35 minutes. Must they be the same?

::: proposition prop:rtd-mean-is-space-time (The mean of the crowd is the space time) {lean="none: a count of the water that was in the vessel, the derivation says it in words"}
A vessel keeps its volume $V$, and the same volume flow $\dot V$ goes in and out. Water crosses the inlet only inwards and the outlet only outwards, and each part of the volume takes part in the flow. Then
$$ \bar t = \frac{V}{\dot V} = \tau , $$ {#eq:rtd-mean-is-tau}
however the water finds its way inside.
:::

::: derivation der:rtd-mean-is-space-time (Count the old water) {lean="none: two counts of the same water"}
The vessel is full of clear water. From time zero on the feed is coloured. *How much clear water comes out in the end?*

1. *The first count.* All of it. The clear water was the content of the vessel, and that is $V$.
2. *The second count.* At the time $t$ the share $F(t)$ of the outlet is coloured, and the share $1-F(t)$ is still clear. In a short time $\mathrm{d}t$ the amount $\dot V\,(1-F)\,\mathrm{d}t$ of clear water leaves. All together this is $\dot V\int_0^\infty(1-F)\,\mathrm{d}t$.
3. *The area above $F$ is the mean.* Take a hundred molecules and lay a hundred strips on top of each other, each a hundredth high and as long as the stay of its molecule, with the shortest at the bottom. The ends of the strips draw the curve $F(t)$. So the strips fill the area between $F(t)$ and the line at 1. This area is the mean length of a strip, and this is $\bar t$.
4. Both counts are equal: $V = \dot V\,\bar t$.
:::

This is the rule of the museum in @eq:rtd-inside, now with a proof. Read once more what it does *not* need. It does not ask for a stirrer or for a straight pipe. A tank, a tube, a teapot with a coin in it: as long as nothing leaks and nothing stands still, the mean is $V/\dot V$ (@fig:rtd-same-mean).

::: figure fig:rtd-same-mean {fig=t6-07-same-mean width=1}
Four vessels with one space time. The curves have nothing in common but the place at which they are level.
:::

So the mean cannot tell you which kind of vessel you have. All four have the same. It can tell you something better, if it is *not* the space time. Then a condition of the proposition is broken, or the test is. Which cases are there?

- *The mean is shorter than $\tau$.* A part of the volume stands still, or the record ended before the late molecules came, or the flow is larger than the meter says.
- *The mean is longer than $\tau$.* The flow is smaller than the meter says, the tracer sticks to the wall, or the probe does not go back to zero.

In our example 3.35 is 96 percent of 3.5. The steps of one minute are coarse, and nobody reads a level in a tank to four percent. We call the test a good one.

::: figure fig:rtd-cut-tail {fig=t6-07-cut-tail width=1 interactive=rtd-cut-tail}
A stirred tank and a record that ends after two space times. The probe has seen 86 percent of the pulse, and the mean of the record is a third too small.
:::

## The tail that nobody waited for {#sec:rtd-tail}

At the end of a test one gets bored. The colour is nearly gone, and it is time for lunch. @fig:rtd-cut-tail shows what the lunch costs. For a stirred tank and a record that ends at the time $x\tau$, the share that was seen is $1-\mathrm{e}^{-x}$, and the mean of the record is $1-x\,\mathrm{e}^{-x}/(1-\mathrm{e}^{-x})$ in units of $\tau$.

| The record ends at | Pulse that was seen | Mean of the record |
| :-- | --: | --: |
| $1\,\tau$ | 63 % | $0.42\,\tau$ |
| $2\,\tau$ | 86 % | $0.69\,\tau$ |
| $3\,\tau$ | 95 % | $0.84\,\tau$ |
| $5\,\tau$ | 99.3 % | $0.97\,\tau$ |

With 95 percent of the salt in the notebook, the mean is still 16 percent too small. The missing twentieth is just the part with the longest times. For the spread it is worse, because there the times are squared. So plan a test for five space times. And if you do cut the tail, write down where.

::: pitfall pit:rtd-zero-of-the-probe (A zero that is not zero)
A probe that shows a little salt in clear water adds a strip under the whole record. The strip is thin, but it is as long as the test, and its far end counts most. Measure clear water before *and* after the test. In a real record that we reckoned again, the choice of the zero moved the mean by a quarter (@sec:rtd-sheffield).
:::

::: figure fig:rtd-check-is-it-all-there {fig=t6-07-check-is-it-all-there width=1}
For the first question below. Two records of twenty minutes.
:::

::: check chk:a-finger-under-the-curve
1. Which record in @fig:rtd-check-is-it-all-there is complete? What would you do about the other one, and is its true mean longer or shorter than the mean of the record?
2. A vessel of 12 L gets 4 L/min. A test gives a mean of 2.2 min, and all the salt came out. What do you think of, and what do you look at first?
3. Somebody puts bricks into a tank. The pump stays as it is. What happens to the mean?
:::
