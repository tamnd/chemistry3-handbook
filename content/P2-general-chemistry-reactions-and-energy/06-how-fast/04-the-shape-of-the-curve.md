---
title: The shape of the curve
---

Go back to the gas of 1921. At 55 °C and after 3 minutes, 258.4 mmHg of $\ce{N2O5}$ were left. About 7.5 minutes later it was half of that. How long did it take until this half was halved again: less than 7.5 minutes, the same, or more? Write down your guess and a reason.

You can argue for each. Only half as much gas has to go, so it could take half the time. But the reaction gets slower, so it could also take longer. The curve decides, and it tells us the order at the same time. First we look at how somebody could measure such a curve at all.

## How to watch a gas in a closed vessel {#sec:fas-gauge}

The vessel must stay closed, because opening it would end the run. And the gas would attack a common gauge of metal. In the apparatus of @fig:fas-gauge it touches only glass and platinum. The top of the vessel is a thin glass wall that bends when the pressure inside differs from the pressure of the air outside. A film of platinum on it touches a knob and closes an electric circuit. You change the pressure of the air until the contact is about to open. Then the air has the pressure of the gas, and an ordinary manometer with mercury measures the air.

::: figure fig:fas-gauge {fig=p2-06-gauge-1921 width=1}
The apparatus of [@daniels1921], drawn again and simplified after their Fig. 1. Not to scale. The gas touches only glass and platinum. The contact shows when the air has the same pressure as the gas, and the manometer measures the air.
:::

The gauge shows the pressure of everything in the vessel together. We want only the $\ce{N2O5}$. The equation $\ce{N2O5 -> 2NO2 + 1/2 O2}$ connects them: for each molecule that goes, two and a half appear. The authors give 331.3 mmHg for the start. From this you expect $2.5 \times 331.3 = 828$ mmHg at the end.

The gauge stopped at 674. Where is the rest? Two molecules of $\ce{NO2}$ can join to one $\ce{N2O4}$, and then they count as one. Each pair takes one molecule out of the count, so 154 mmHg of such pairs are in the vessel at the end. The authors corrected each pressure for the pairs. Only then did they know how much $\ce{N2O5}$ was left. @fig:fas-what-the-gauge-shows takes four pressures apart.

Two of these numbers belong together. Nobody read the 331.3. Some of the gas had reacted before anybody could read a pressure, so the authors computed the start from the 674 at the end, with a balance of the pairs from older work. So the 154 mmHg of pairs are no new measurement. They follow from that balance.

::: figure fig:fas-what-the-gauge-shows {fig=p2-06-what-the-gauge-shows width=0.8}
Run 26 at 55 °C. The gauge shows the whole bar, and the equation gives the parts. $\ce{NO2}$ and $\ce{N2O4}$ stay together because the gauge cannot tell them apart. Each number is rounded by itself, so a sum can differ by 1.
:::

## Three halves {#sec:fas-halves}

Now to your guess. The table in @lab:fas-n2o5 has all 16 points.

::: example ex:fas-half-lives (Three halves from a table)
At 3 min there are 258.4 mmHg. The half of it is 129.2 mmHg. The points beside it are 135.6 at 10 min and 113.5 at 12 min. The curve between them passes 129.2 at 10.5 min. So the first half took 7.5 minutes.

The half of 129.2 is 64.6. The points are 65.4 at 18 min and 45.6 at 22 min, and the curve passes 64.6 at 18.1 min. This half took 7.6 minutes.

The next half goes down to 32.3, a little before the point 32.0 at 26 min. It ends at 25.9 min and took 7.8 minutes.
:::

The three times are nearly equal, as @fig:fas-halves shows. So the answer to the question is "the same". It does not matter that less and less gas is left.

::: figure fig:fas-halves {fig=p2-06-halves width=0.8}
Run 26 at 55 °C [@daniels1921]. Each step has half the height of the step before it and nearly the same width: 7.5, 7.6 and 7.8 minutes, read between the points.
:::

::: definition def:fas-half-life (Half-life) {lean="none: a definition, with nothing to prove"}
The **half-life** $t_{1/2}$ is the time in which the concentration of a substance falls to one half.
:::

What do the molecules do? Think of 1000 dice. Every minute you throw all of them and take away each six. After the first throw about 833 are left, after the second about 694. Each throw takes away fewer dice, but always about the same part. After four throws a little more than half are gone, and after four more a little more than half of the rest.

The gas behaves like the dice. In each minute, about 9 percent of the $\ce{N2O5}$ molecules that are left fall apart. A molecule that has survived for half an hour is no weaker than on its first minute. It has the same chance in the next minute as all the others. (Why does a molecule fall apart in this minute and not in another? The next section asks that.)

## The curve of order one {#sec:fas-first-order}

"The same part in each minute" is a rate law. If the rate is always the same part of what is left, it is proportional to what is left. That is order one: $r = kc$. Here $c$ is the concentration of $\ce{N2O5}$. Each time the reaction happens, one molecule goes, so
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = -k\,c. $$ {#eq:fas-first-order-rate}

This equation gives the slope at each moment. Which curve has these slopes?

We need two facts from math3:N1, Chapter 16. The derivative of $e^{kt}$ is $k\,e^{kt}$. And the natural logarithm $\ln$ undoes the exponential function: $\ln e^x = x$.

::: derivation der:fas-first-order (How a first-order reaction runs down)
Let $c$ obey @eq:fas-first-order-rate, with $c = c_0$ at $t = 0$. Look at the product $u = c\,e^{kt}$. By the product rule its derivative is
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = \frac{\mathrm{d}c}{\mathrm{d}t}\,e^{kt} + c\,k\,e^{kt} = -k\,c\,e^{kt} + k\,c\,e^{kt} = 0. $$
A quantity whose derivative is always zero does not change. So $u$ keeps the value that it has at $t = 0$, which is $c_0$. From $c\,e^{kt} = c_0$ follows
$$ c = c_0\,e^{-kt}. $$ {#eq:fas-first-order}
We did not guess a solution and test it. We started from any $c$ that obeys the law. So this is the only one.
:::

Many books find the same curve in another way. They write $\mathrm{d}c/c = -k\,\mathrm{d}t$ and integrate both sides, which gives $\ln c - \ln c_0 = -kt$. This is quick, and it needs $c$ to stay above zero.

::: lean der:fas-first-order
**A computer checked this.** If $c$ changes at the rate $-k\,c$ at each time, and $c = c_0$ at the start, then $c = c_0\,e^{-kt}$. Lean checked that this curve obeys the law, and that no other curve does. It also checked @der:fas-half-life, for $k$ above zero, and the curves of @der:fas-second-order and @der:fas-zero-order. The straight line of @der:fas-first-order-line is checked in both directions. Lean did not check that your reaction has the order one. Only your data can say that.
:::

The equal halves are now no accident.

::: derivation der:fas-half-life (The half-life of order one)
Ask when @eq:fas-first-order gives $c = c_0/2$. The $c_0$ cancels, and $e^{-kt} = \frac{1}{2}$ is left. The logarithm of both sides is $-kt = -\ln 2$. So
$$ t_{1/2} = \frac{\ln 2}{k}. $$ {#eq:fas-half-life}
There is no $c_0$ in it. You can start to count at any moment, and half of what is left then is gone after the same time.
:::

After two half-lives a quarter is left, after three an eighth, and after ten less than a thousandth. No moment comes at which the curve touches zero. (Molecules are counted in whole numbers, so in a real vessel a last one goes. But a vessel holds so many that you will not wait for it.)

::: example ex:fas-half-life-by-temperature (From minutes to days)
The authors measured $k$ at six temperatures [@daniels1921, Table VI]. At 55 °C it is \qty{1.500e-3}{1/s}. The half-life is
$$ \frac{\ln 2}{\qty{1.500e-3}{1/s}} = \qty{462}{s}, $$
or 7.7 minutes, as in run 26. The others follow in the same way.

| Temperature, °C | 65 | 55 | 45 | 35 | 25 | 0 |
| --- | --- | --- | --- | --- | --- | --- |
| $k$, $10^{-5}$ 1/s | 486.7 | 150.0 | 49.83 | 13.47 | 3.383 | 0.07867 |
| Half-life | 2.4 min | 7.7 min | 23 min | 86 min | 5.7 h | 10 days |
:::

## Make it straight {#sec:fas-make-it-straight}

Your eye judges a straight line well and a curve badly. Many curves fall and flatten out, and they look alike. So we turn the curve of order one into a line.

::: derivation der:fas-first-order-line (The straight line of order one)
Let $c$ stay above zero. Take the logarithm of @eq:fas-first-order. The logarithm of a product is a sum, and $\ln e^{-kt} = -kt$:
$$ \ln c = \ln c_0 - k\,t. $$ {#eq:fas-first-order-line}
It works in the other direction too. If the logarithm of $c$ falls on this line, then $c = e^{\ln c_0 - kt} = c_0\,e^{-kt}$. By @der:fas-first-order this is the course of order one and of no other order.
:::

Divide each $c$ by its unit first, and plot the logarithm against the time. If the order is one, the points lie on a straight line, and its slope is $-k$. If they do not, the order is not one. In a closed vessel at one temperature the pressure $p$ of the $\ce{N2O5}$ is proportional to $c$, so $\ln p$ has the same slope.

@fig:fas-ln-line shows run 26. The 16 points lie on the line. The best line, found as in @der:fas-slope-error, gives $k = 0.0900 \pm 0.0003$ per minute.

::: figure fig:fas-ln-line {fig=p2-06-ln-line width=0.8}
The logarithms of the 16 points of run 26 lie on one line. The slope is −0.0900 ± 0.0003 per minute, and no residual is larger than 0.031 [@daniels1921].
:::

The lower panel shows the [residuals]{.idx}, the distances of the points from the line. The last one is the largest, and it has a plain reason. The authors read the pressure to about 1 mmHg. At 3 minutes this is less than half a percent of what is left. At 38 minutes only 11.3 mmHg are left, and 1 mmHg is 9 percent. A late point in such a graph can be far off by a small mistake, so do not trust it like the others.

## The curve of order two {#sec:fas-second-order}

Would we have noticed if the order were two? A test is only worth something if it can fail. So we work out what order two would look like. The law is now
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = -k_2\,c^2, $$ {#eq:fas-second-order-rate}
with a constant $k_2$ in L/(mol s).

::: derivation der:fas-second-order (How a second-order reaction runs down)
Let $c$ obey @eq:fas-second-order-rate and stay above zero. By the chain rule
$$ \frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{1}{c}\right) = -\frac{1}{c^2}\,\frac{\mathrm{d}c}{\mathrm{d}t} = k_2. $$
So $1/c$ grows by the same amount in each second:
$$ \frac{1}{c} = \frac{1}{c_0} + k_2\,t. $$ {#eq:fas-second-order}
Half is left when $1/c = 2/c_0$. This takes the time
$$ t_{1/2} = \frac{1}{k_2\,c_0}. $$ {#eq:fas-second-half-life}
For the next half, $c_0/2$ stands in the place of $c_0$. So the next half-life is twice as long, and the one after it is four times as long as the first.
:::

Here the particles must meet. When half of them are gone, each one meets a partner half as often. So each new half takes longer. In @fig:fas-first-or-second both reactions have the same start and the same first half-life. After it they part. At first the difference is small: a run that stops at the first half-life can hardly tell you the order.

::: figure fig:fas-first-or-second {fig=p2-06-first-or-second width=1 interactive=first-or-second}
Two reactions with the same first half-life of 7.7 min, computed. The second half of the reaction of order 2 takes twice as long.
:::

For order two the straight graph is $1/c$ against the time. @fig:fas-one-over-bends does this with run 26. The points form a curve. The best line passes above them in the middle and below them at both ends, and on the left it goes below zero, which no pressure can do. One run is enough to say that this reaction does not have the order two.

::: figure fig:fas-one-over-bends {fig=p2-06-one-over-bends width=0.8}
The same points as one over the pressure. The best line misses them, and the residuals form a curve, so this run rules out order two [@daniels1921].
:::

Where do we meet order two? In the clock, by the law of 2019. After the switch no vitamin C brings the iodide back, so it falls. Each step of @rxn:fas-slow-step takes two iodide ions, so the iodide $a$ obeys $\mathrm{d}a/\mathrm{d}t = -2k_\mathrm{s}\,a^2$. This is @eq:fas-second-order-rate with $k_2 = 2k_\mathrm{s}$. For the third mixture the half-life is $1/(2k_\mathrm{s}\,m_0) = 128$ s, with the constant 0.57 of the authors. @fig:fas-iodine-after-the-switch shows the calculated curve. Nobody measured it. The glass is dark blue by then, and it hides what goes on.

::: figure fig:fas-iodine-after-the-switch {fig=p2-06-iodine-after-the-switch width=1}
Calculated with the model of [@kerr2019] for the third mixture. After the switch the iodide falls, and one half is gone after 128 s. The graph of $1/a$ is a straight line, the sign of order 2.
:::

## Three fingerprints {#sec:fas-fingerprints}

There is one more order that you have already seen. Before the switch the vitamin C falls on a straight line. Its rate does not depend on how much is left, so the order in vitamin C is zero.

::: derivation der:fas-zero-order (How a zero-order reaction runs down)
The slope is the same at each moment, $\mathrm{d}c/\mathrm{d}t = -k$, as long as something is left. A curve with one slope everywhere is a straight line, and it starts at $c_0$:
$$ c = c_0 - k\,t. $$ {#eq:fas-zero-order}
It reaches zero at $t = c_0/k$, and there the law ends. Half is gone when $kt = c_0/2$, so
$$ t_{1/2} = \frac{c_0}{2k}. $$ {#eq:fas-zero-half-life}
That is half of the whole time.
:::

The next halving, down to a quarter, takes only half of this time, because the amount is half as large and the rate is the same.

| Order | Rate | Straight graph | First half-life | The next half-life is |
| --- | --- | --- | --- | --- |
| 0 | $k$ | $c$ against $t$ | $c_0/(2k)$ | half as long |
| 1 | $k\,c$ | $\ln c$ against $t$ | $\ln 2/k$ | as long |
| 2 | $k\,c^2$ | $1/c$ against $t$ | $1/(k\,c_0)$ | twice as long |

In this table $k$ is the constant for the change of $c$. If the equation of the reaction uses two of the substance, $k$ is two times the constant of the reaction.

The fourth column gives a second test, in @fig:fas-half-life-against-start. Start once more with twice as much. For order zero the half-life doubles, for order one it stays, and for order two it falls to one half.

::: figure fig:fas-half-life-against-start {fig=p2-06-half-life-against-start width=0.8}
Double the start: the half-life doubles for order 0, stays for order 1, and is one half for order 2. From the formulas.
:::

This second test is worth the work. One curve shows how the rate falls as the substance goes away. But the products pile up at the same time, and they may slow the reaction or speed it up. A new start with another amount keeps the two effects apart. The authors did this at 65 °C. A run with 319.5 mmHg at the start gave 0.290 per minute, and a run with 696.0 mmHg gave 0.293 [@daniels1921, Table II]. These are half-lives of 2.39 and 2.37 minutes. Twice the gas, the same half-life: the order is one.

A third run, with only 32.6 mmHg, gave 0.345 per minute. That is 19 percent more than the first one. With order two it would have been about ten times less. The authors left this run out of their average. In a run with so little gas, a small mistake in the pressure counts ten times as much.

::: check chk:the-shape-of-the-curve
1. What part of a first-order substance is left after three half-lives? After how many half-lives is less than one percent left?
2. A vessel holds twice as much $\ce{N2O5}$ as another one at the same temperature. Which one loses more gas in the first minute? Which one has the longer half-life?
3. A curve needs 5 minutes for the first half and 10 for the next. Which order fits? How long will the third half take?
4. A friend plots $\ln c$ and gets points that bend upward, away from the line. Is the order more or less than one?
:::

At 65 °C the half-life of this gas is 2.4 minutes, and at 0 °C it is 10 days. The molecules are the same. What does warmth do to them?
