---
title: Two curves and three crossings
---

Two answers can be tested, one after the other. But how do you know that there is not a third one, or a tenth? You need a picture that shows all of them at once.

## Heat that leaves {#sec:hys-heat-removed}

Choose a temperature $T$ for the tank, any one, and ask: how much heat does the stream carry away? The feed comes in with $T_0$ and leaves with $T$. For each mole of A that flows in, this takes $C_\mathrm{A}(T - T_0)$ (@law:wrm-heat-balance). Divide by $C_\mathrm{A}$, and you count heat in *degrees*. Then the heat removed is
$$ T - T_0 . $$ {#eq:hys-removed}

::: figure fig:hys-heat-removed {fig=t6-05-heat-removed width=1}
Heat that the stream carries away, for a feed of 300 K. It is a straight line, and it starts at the temperature of the feed.
:::

@fig:hys-heat-removed shows a straight line. It begins at the feed and climbs by 1 K for each kelvin. A tank as cold as its feed loses nothing. The hotter it is, the more the stream takes along.

## Heat that is made {#sec:hys-heat-made}

Now the other side. At the temperature $T$ the clock allows the conversion $X = k\tau/(1 + k\tau)$. In degrees, the heat made is
$$ \Delta T_\mathrm{ad}\,\frac{k\tau}{1 + k\tau} . $$ {#eq:hys-made}

::: figure fig:hys-heat-made {fig=t6-05-heat-made width=1}
Heat that the reaction makes in the tank, against its temperature: a long S. The right axis has the conversion.
:::

This curve is an S (@fig:hys-heat-made). It lies nearly flat, climbs steeply around 350 K, and lies flat again. You read it from two sides (@fig:hys-why-an-s).

*At the left the law of Arrhenius rules.* The tank is full of A, but the molecules are too cold. Each ten degrees make $k$ about two or three times as large, and the curve climbs faster and faster.

*At the right the feed rules.* The reaction is so fast that nearly every A reacts. More speed brings nothing more, because there is no more A. The curve comes close to 120 K and never passes it.

::: figure fig:hys-why-an-s {fig=t6-05-why-an-s width=1}
Why it is an S. The thin line is the heat with a tank that is always full of A. The dashed line is the most that the feed can give.
:::

Here is the heat made at each temperature, in kelvin. You need them again for the lab.

<!-- chb:allow H003 one series: the points of one curve, for the pencil -->
| $T$ in K | 300 | 310 | 320 | 330 | 340 | 350 | 360 | 370 | 380 | 390 | 400 | 420 | 440 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| made | 1.2 | 3.4 | 8.5 | 19 | 37 | 60 | 82 | 98 | 108 | 113 | 116 | 119 | 120 |

::: example ex:hys-one-point-of-the-s (One point of the S)
*The question.* The table says 37 K at 340 K. Where does this come from?

*The constant.* From 350 to 340 K, $k$ changes by the factor
$$ \exp\left[-\frac{80{,}000}{8.314}\left(\frac{1}{340} - \frac{1}{350}\right)\right] = 0.445 . $$
So $k = \qty{0.00445}{s^{-1}}$ and $k\tau = 0.445$.

*The clock.* $X = 0.445/1.445 = 0.308$.

*In degrees.* $0.308\times120 = 37$ K.

*Look back.* At 350 K we have $k\tau = 1$, so exactly half of A reacts and the S has 60 K. That is why we chose the numbers this way.
:::

## Both in one graph {#sec:hys-three-crossings}

The tank stands still when both heats are equal. Lay the line over the S.

::: figure fig:hys-three-crossings {fig=t6-05-three-crossings width=1 interactive=hys-warm-the-feed}
Heat made and heat removed for a feed of 300 K. At each circle as much heat leaves as is made. Our tank can stand at 301, at 343 and at 419 K.
:::

A straight line and an S can meet three times (@fig:hys-three-crossings). They do it here. At 300 K the line starts below the S. Behind the first circle it runs above the S, behind the second one below it, and behind the third one above it again.

::: example ex:hys-three-states (The three states of our tank)
*The question.* At which temperatures can the tank stand, when the feed has 300 K?

*From the picture.* The circles lie a little above 300 K, between 340 and 345 K, and just below 420 K.

*Closer.* Try 342 K. The S gives 41.3 K, and the line gives 42.0 K. Try 343 K. The S gives 43.6 K, and the line gives 43.0 K. The crossing lies between the two. A computer says 342.5 K.

*All three.*

| state | $T$ | $X$ | heat made = heat removed |
| :-- | --: | --: | --: |
| cold | 301.4 K | 0.012 | 1.4 K |
| middle | 342.5 K | 0.354 | 42.5 K |
| hot | 418.7 K | 0.989 | 118.7 K |

*Look back.* For each state the last column is $T - 300$. That is a good test for a reading: the point must lie on the line of the feed.
:::

::: check chk:hys-how-many
1. @fig:hys-check-how-many has the S and three lines, P, Q and R. How many steady states does the tank have with each of them?
2. For which of the three is the tank cold, whatever its past was?
3. Which of the three lines belongs to the warmest feed?
:::

::: figure fig:hys-check-how-many {fig=t6-05-check-how-many width=1}
One tank and three feeds.
:::

## When there is only one {#sec:hys-only-one}

Not every tank can choose. Three things make the S steep: a large rise, a high barrier, and temperatures that are not too high. If the S is nowhere steeper than the line, they can meet only once.

Our S has its steepest place at about 348 K. There it climbs by 2.4 K for each degree, against 1 for the line. Take a mixture that is thinner, with a rise of 50 K instead of 120. The S shrinks to the same part, and its steepest place has 0.99. Now the line is steeper everywhere, and there is one state for each feed. The tank then follows its feed without a jump.

One of the problems turns this into a rule (@exr:hys-one-state-for-any-feed). For now remember the direction: *much A in little solvent makes a tank that can jump, and more solvent makes it tame.*
