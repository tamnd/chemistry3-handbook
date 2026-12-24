---
title: Step through time
---

Nitrogen pentoxide falls apart at 55 °C, and in 1921 two chemists measured its pressure, drew a curve through their readings and worked out from it how much was left [@daniels1921]. Their numbers give a rate constant of 0.0900 per minute. So after ten minutes the share $\mathrm{e}^{-0.9} = 0.4066$ should be left. That is the formula of @sec:req-one-curve.

Now imagine that nobody had told you the formula. You know the rule, that the pentoxide disappears at the rate $0.0900\,y$ per minute when the share $y$ is left. You know the start, $y = 1$. A calculator can do the rest. This is worth learning on a reaction whose answer you know, because the next one may have twenty substances in it and no formula at all.

## One step, and what it misses {#sec:num-one-step}

The slope tells you how fast $y$ changes *at this moment*. Take a short piece of time $\Delta t$ and act as if the slope stayed the same for so long. Then
$$ y(t + \Delta t) \approx y(t) + \Delta t \times \text{slope at } t. $$ {#eq:num-euler}
You have met this walk in @sec:req-walk, with a ruler. It is the method of Euler. @fig:num-one-step shows one long step of it.

::: figure fig:num-one-step {fig=f1-13-one-step width=1}
One step of 5 minutes for the pentoxide. The arrow keeps the slope of the start, $-0.0900$ per minute, and lands at $1 - 5 \times 0.0900 = 0.55$. The curve bends away from it.
:::

The miss has a simple cause. The slope did not stay the same. It was steep at the start and less steep at the end, and the arrow noticed nothing. You can say how large the miss is before you know the curve.

::: derivation der:num-euler (Half the step, half the error) {lean="none: an estimate to the leading order in the step, with words for the rest"}
During the step the slope changes. It does so at the rate $y''$, which is the slope of the slope, the second derivative of @sec:flat-points-and-bends. After the time $\Delta t$ it has changed by about $y''\,\Delta t$. On the average over the step it was off by half of this. So one step misses by about
$$ \tfrac{1}{2}\,y''\,\Delta t^2. $$ {#eq:num-step-miss}
Half the step makes a quarter of this miss. But now you need twice as many steps for the same time, namely $T/\Delta t$ of them for a time $T$. All together they miss by about
$$ \frac{T}{\Delta t} \times \tfrac{1}{2}\,y''\,\Delta t^2 = \tfrac{1}{2}\,T\,y''\,\Delta t, $$ {#eq:num-euler-error}
with a mean value for $y''$. A quarter of the miss, twice as often, is half of the error.
:::

For the pentoxide the slope is $-0.0900\,y$, so $y'' = 0.0900^2\,y$. A first step of 2 minutes should miss by $\frac{1}{2} \times 0.0081 \times 4 = 0.016$. It lands at 0.820, and the formula says 0.835. The miss is 0.015.

::: example ex:num-euler (Ten minutes on foot)
Take five steps of 2 minutes. In each of them the share $2 \times 0.0900 = 0.18$ of what is there disappears, so the calculator has to multiply by 0.82 each time. After two steps you have
$$ 1 \to \qty{0.820}{} \to \qty{0.672}{}. $$
Do the last three steps yourself. You should end at 0.371.

Then do it all again with half the step. In 1 minute 0.09 disappears, and ten factors of 0.91 give 0.389. The table goes on.

| Steps | Length | Share left | Below 0.4066 by |
| --- | --- | --- | --- |
| 1 | 10 min | 0.1000 | 0.3066 |
| 2 | 5 min | 0.3025 | 0.1041 |
| 5 | 2 min | 0.3707 | 0.0358 |
| 10 | 1 min | 0.3894 | 0.0172 |
| 20 | 30 s | 0.3982 | 0.0084 |
| 40 | 15 s | 0.4024 | 0.0042 |
| 100 | 6 s | 0.4049 | 0.0017 |
:::

From five steps on, the last column keeps the promise: twice the steps, half the error. @fig:num-euler-steps shows two of the runs.

::: figure fig:num-euler-steps {fig=f1-13-euler-steps width=1 interactive=shorter-steps}
Ten minutes of the decay in five steps and in ten. Both chains lie below the curve, since each piece keeps a slope that is already out of date.
:::

## The error without the answer {#sec:num-error-without}

There is something odd in the table. To write its last column we needed the formula. If you have the formula, you do not need the steps. How do you know the error when there is nothing to compare with?

Compare the runs with each other. Five steps gave 0.3707, and ten gave 0.3894. The difference is 0.0187. The second run has half the error of the first, so the first half of the error is gone and the other half is still there. What is still there must be about as large as what has gone: 0.0187. The true error of the second run is 0.0172. That is near enough, and you did not look at the formula.

::: remark rem:num-two-runs (Two runs tell you the error)
Do the same sum twice, the second time with half the step. For the method of Euler the *difference* of the two answers is about the error that the better one still has. If you do only one run, you have a number. If you do two, you also know how good it is.
:::

You can go one step further and add the missing piece. $0.3894 + 0.0187 = 0.4081$. This is wrong only by 0.0015, more than ten times less than either run was. Twenty steps would not have done it, and forty would not either.

## Look twice before you step {#sec:num-heun}

A thousand times better with the method of Euler needs a thousand times more steps. There is a cleverer way. The miss came from a slope that was read at the start only. So read it at the end too.

But you do not know the end. That is why you go there first with a trial step. It does not land at the right place, yet near enough to read a slope there. Then go back and make the step in earnest, with the mean of the two slopes. @fig:num-heun shows the three moves.

::: figure fig:num-heun {fig=f1-13-heun width=1}
The same step of 5 minutes. The trial lands at 0.55, where the slope is $-0.0495$ per minute. With the mean of the two slopes, $-0.0698$, you land at 0.651. The curve is at 0.638.
:::

::: derivation der:num-midpoint (The mean of two slopes) {lean="none: a computation for one equation and an estimate"}
For the rule $\mathrm{d}y/\mathrm{d}t = -ky$ the first slope is $-ky$. The trial lands at $y - k\Delta t\,y$, and the slope there is $-k(1 - k\Delta t)\,y$. The mean of the two is $-k\,(1 - \frac{1}{2}k\Delta t)\,y$. A step with it lands at
$$ y - \Delta t\,k\,(1 - \tfrac{1}{2}k\Delta t)\,y = \left(1 - k\Delta t + \tfrac{1}{2}(k\Delta t)^2\right)y. $$ {#eq:num-heun}
With $k\Delta t = 0.18$ the factor is 0.8362. The method of Euler has 0.82, and the formula has $\mathrm{e}^{-0.18} = 0.8353$.
:::

This is the [method of Heun]{.idx}. Five steps give 0.4088, too much by 0.0023. You have read ten slopes for that. Ten steps of the method of Euler also need ten slopes, and they miss by 0.0172. The work is the same and the error is almost eight times smaller.

It gets better when you halve the step. Then the error of Heun falls to a *quarter*, because the largest part of the miss is already taken care of. One can go on in this way. A method with four slopes in each step, the [method of Runge and Kutta]{.idx}, divides its error by sixteen. With five steps it misses the formula by 0.000 004. @fig:num-error-and-step compares the three.

::: figure fig:num-error-and-step {fig=f1-13-error-and-step width=1}
How wrong the share after ten minutes is, for four lengths of the step. Both scales go in equal factors. Each time the step is halved, the error becomes 2, 4 or 16 times smaller.
:::

Most programs for rate equations use a relative of these methods. They also choose the step themselves, long when nothing happens and short when much does. How do they know? They do each step in two ways and look at the difference, as you did above.

## Two steps in a row, in steps {#sec:num-chain}

Now to a chain. In @sec:two-steps-in-a-row A turns into B, and B turns into C, with 0.10 and 0.15 per minute. There it took a trick to find the formula for B. In steps you need no trick. You need three boxes and a rule for what goes from one to the next.

::: example ex:num-chain (Three boxes)
Start with everything in A: 1, 0, 0. Take steps of 2 minutes. In each step the share $2 \times 0.10 = 0.20$ of A goes to B, and the share $2 \times 0.15 = 0.30$ of B goes to C. Both are read at the start of the step.

*First step.* 0.200 goes from A to B. In B there is nothing yet, so nothing goes on. Now you have 0.800, 0.200, 0.

*Second step.* 0.160 goes from A to B, and 0.060 goes from B to C. Now you have 0.640, 0.300, 0.060.

Go on for two more steps. You should find 0.512, 0.338, 0.150 and then 0.410, 0.339, 0.251.
:::

@fig:num-chain-in-steps compares the walk with the formula.

::: figure fig:num-chain-in-steps {fig=f1-13-chain-in-steps width=1}
The chain in steps of 2 minutes, as points, and the formula, as curves. The sum of the three is exactly 1 in every step.
:::

B is highest at the right time, near 8 minutes, but its top is 0.34 instead of 0.30. That is the price of the long step. With 1 minute the top is 0.316.

Look at the grey points. Whatever leaves A arrives in B, and whatever leaves B arrives in C. So the sum of the three stays 1, in each step, to the last digit. This is a good sign for the bookkeeping. It is no sign at all for the size of the step: the sum is perfect and B is too large by a seventh.

The walk does not care how many boxes there are, or how strange the rules are. Two molecules that must meet, a rate that changes with the temperature, a tap that is opened after five minutes: each time you read the rule, multiply by $\Delta t$ and add.

## Beside a real run {#sec:num-real-run}

How good must a computed number be? Better than the measured one, and there is no need for more. @fig:num-n2o5-steps puts our steps beside the run of 1921.

::: figure fig:num-n2o5-steps {fig=f1-13-n2o5-steps width=1}
Nitrogen pentoxide at 55 °C. Large points: from the measured curve, as a pressure in mmHg (mm of mercury, an old unit of pressure). Black: the formula. Small points: steps of 2 minutes from the large point at 4 minutes. Data: [@daniels1921], run 26.
:::

At 14 minutes 94.9 mmHg of pentoxide were left. The formula says 96.1 and the steps say 87.6. The two chemists read their pressure to about 1 mmHg. So the formula agrees with the experiment about as well as one can ask, and our steps of 2 minutes do not. If you did not know better, you might blame the experiment, or the rate law. The guilty one is the step.

::: check chk:step-through-time
1. $y$ starts at 100, and the rule is $\mathrm{d}y/\mathrm{d}t = -0.2\,y$ per second. Do three steps of 1 s with the method of Euler. Compare with $100\,\mathrm{e}^{-0.6} = 54.9$.
2. Do one step of 1 s for the same rule with the method of Heun, and compare with $100\,\mathrm{e}^{-0.2} = 81.9$.
3. One run gives 0.482 and a second one, with half the step, gives 0.490. Both use the method of Euler. How large is the error of the second one, about, and what is a better answer than either?
4. For something that grows with $\mathrm{d}y/\mathrm{d}t = +ky$, does the chain of Euler lie above or below the curve? Why?
5. In @ex:num-chain, somebody finds 0.640, 0.360, 0.060 after the second step. Which test shows that this is wrong, and what was forgotten?
:::

Shorter steps cost time and give digits. That sounds like a fair trade, and for the pentoxide it is one. But there are reactions where the step may not be long even when you want few digits. If you make it a little too long, the answer is not a little worse. It explodes.
