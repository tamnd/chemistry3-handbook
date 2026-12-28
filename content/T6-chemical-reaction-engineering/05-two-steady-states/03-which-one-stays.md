---
title: Which crossing stays
---

The graph has three circles, but the book beside the tank knows only two numbers, 301 and 419. In all the years nobody has ever written down 343 K. Why?

## A small push {#sec:hys-a-small-push}

A real tank never stands perfectly still. The feed has a warm moment, or a bubble goes through. So ask of each circle: *when the tank gets one degree too warm, does it come back?*

The graph tells you. At any temperature, look which line lies higher. If the heat *made* is higher, the tank gets warmer. If the heat *removed* is higher, it gets cooler. Draw an arrow to the right in the first case, and to the left in the second.

::: figure fig:hys-push-to-the-right {fig=t6-05-push-to-the-right width=1}
Which way the tank goes. Red arrows: more heat is made than removed. Blue arrows: more is removed. At two circles the arrows point inwards, at the middle one they point away.
:::

::: example ex:hys-one-degree (One degree too much)
*The question.* The tank stands on the middle crossing, 342.5 K. A warm moment brings it to 343.5 K. What happens?

*The two heats.* The S has 44.7 K there, and the line has 43.5 K.

*The answer.* More is made than removed. The tank gets warmer, and then the surplus is larger still. It does not come back. It climbs until it meets the next circle, at 419 K.

*And one degree too little?* At 341.5 K the S has 40.2 K and the line 41.5 K. More is removed than made. The tank cools down to the first circle, at 301 K.

*The same at 418.7 K.* One degree more brings the S 0.07 K and the line 1 K. The line wins, and the tank comes back.
:::

A steady state that a small push cannot throw out is called [stable]{.idx}. The other kind is [unstable]{.idx}. Our tank has two stable states and an unstable one between them.

::: figure fig:hys-ball-on-hills {fig=t6-05-ball-on-hills width=1}
A ball can lie still in each valley, and also on top of the ridge. On the ridge the smallest push decides on which side it ends.
:::

Think of a ball on hilly ground (@fig:hys-ball-on-hills). In a valley it comes back after a push. On the ridge it could lie still, too, if nobody ever breathed. So the middle state is a true solution of the equations, and it is *steady*. It does not *last*. These are two different words, and the chapter turns on them.

The picture has a limit. A ball has a height, and it falls because of its weight. A tank has nothing like this. We use the hills only to remember which way the arrows point.

## The slope test {#sec:hys-the-slope-test}

You do not need all the arrows. The slopes at the circle are enough. If the S climbs *less* steeply than the line, the line is above the S to the right of the circle, and it pulls the tank back.

::: proposition prop:hys-slope-test (The slope test) {lean="none: a statement on the signs near one point, from the balances of heat and matter"}
At a steady state, let the heat removed grow more slowly with the temperature than the heat made. Then the state cannot last: a small push drives the tank away from it.

So for a state that lasts, the heat removed must grow at least as fast as the heat made.
:::

For the reaction of first order the slope of the S has a formula. We take it from @eq:hys-made. The conversion changes with $k$, and $k$ changes with $T$:
$$ \text{slope of the heat made} = \Delta T_\mathrm{ad}\,X(1-X)\,\frac{E_\mathrm{a}}{RT^2} . $$ {#eq:hys-slope-made}

::: derivation der:hys-slope-of-the-s (The slope of the S) {lean="none: two derivatives, one after the other"}
Start with $X = k\tau/(1 + k\tau)$. When $k\tau$ grows by a small share $s$, how much does $X$ grow?
$$ \frac{\mathrm{d}X}{\mathrm{d}(k\tau)} = \frac{1}{(1+k\tau)^2}, \qquad\text{so}\qquad \mathrm{d}X = \frac{k\tau}{(1+k\tau)^2}\,s = X(1-X)\,s . $$
For the last step use $1 - X = 1/(1 + k\tau)$.

The law of Arrhenius gives the share. For a small step $\mathrm{d}T$ the constant $k$ grows by the share $s = E_\mathrm{a}\,\mathrm{d}T/(RT^2)$.

Put it in, and multiply by $\Delta T_\mathrm{ad}$. This is @eq:hys-slope-made.
:::

The factor $X(1-X)$ is the S in one line. It is small when nothing reacts, small when all has reacted, and largest in between.

::: example ex:hys-slopes (The three slopes)
*The question.* Which states of our tank fail the test?

*The hardest one.* In the middle, $X(1-X) = 0.354\times0.646 = 0.229$. With $T = 342.5$ K,
$$ \frac{E_\mathrm{a}}{RT^2} = \frac{80{,}000}{8.314\times342.5^2} = \qty{0.0820}{K^{-1}} . $$
The slope is $120\times0.229\times0.0820 = 2.25$.

*All three.* The line has the slope 1 everywhere.

| state | slope of the heat made | slope of the heat removed | |
| :-- | --: | --: | :-- |
| cold, 301.4 K | 0.15 | 1 | comes back |
| middle, 342.5 K | 2.25 | 1 | falls |
| hot, 418.7 K | 0.07 | 1 | comes back |

*Look back.* Both ends of the S are flat, and there a state is safe. The dangerous place is the steep part.
:::

::: check chk:hys-which-falls
1. @fig:hys-check-which-falls shows one crossing of another tank, enlarged. Which way does the tank go after a push to the right?
2. Is this state steady? Does it last?
3. An S and a line cross five times. How many of the five states can last, if the line lies above the S far out on the right?
:::

::: figure fig:hys-check-which-falls {fig=t6-05-check-which-falls width=1}
One crossing, enlarged. The red line is the heat made, the blue wavy line the heat removed.
:::

## The test is not enough {#sec:hys-not-enough}

The slope test can say *no*. Can it also say *yes*?

::: remark rem:hys-slope-is-not-all (The slope is not all)
The test looks only at the temperature. But the tank has a second quantity, its stock of A. For a tank that keeps its heat, the test is enough. For a tank with a cooled wall it is not. Such a tank can pass the test and still find no rest: its temperature goes up and down for ever.
:::

How can that be? Suppose that a cooled tank gets a little too warm. The reaction speeds up and eats the stock of A. Now there is less to burn, the reaction gets slower, and the cooling wins. The tank gets too cold. In the cold the stock of A fills up again, and with a full stock the reaction can run away from the cooling once more. Each push comes back too late.

You will see such a tank in @sec:hys-a-ring. For its own feed it is one more kind of answer: a state that never stands still, and yet repeats itself. In Volume P4 a chemical clock did the same (@def:osc-limit-cycle).
