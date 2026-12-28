---
title: The reaction that warms itself
---

A liquid with a substance A flows into a vessel. It is at 300 K, about as warm as a summer day, and at this temperature nearly nothing happens. Two vessels are on offer. The tube needs 24 times the volume of the stirred tank. Yet Chapter 1 taught that a tube beats a tank for every reaction of first order, and this is one. What has changed?

## Up first, down later {#sec:wrm-up-and-down}

Follow the gas of the last section once more. This time watch the *rate* on its way along the line.

::: figure fig:wrm-rate-along-the-line {fig=t6-04-rate-along-the-line width=1}
The rate of the shift along the adiabatic line from 300 °C. The dashed line is the same gas, held at 300 °C all the way.
:::

The gas that is held at 300 °C gets slower from the first step on, as in Chapter 1. The gas that keeps its heat gets *faster*, although CO disappears. At $X = 0.55$ it is twice as fast as at the inlet. Then it slows down. The CO gets rare, the products pile up, and the way back opens. At 0.957 nothing moves any more.

Two things pull on the rate here. *Warmth lifts it, and scarcity lowers it.* At the start warmth wins. At the end scarcity always wins, because an empty mixture cannot react at any temperature.

## The valley {#sec:wrm-valley}

In @sec:tnk-two-areas we read the size of a vessel as an area under $1/r$. If $r$ goes up and then down, $1/r$ goes down and then up. It has a valley. You know this shape from @sec:tnk-valley. There a reaction made its own helper. Here the helper is heat.

For a clear picture we take an invented liquid in which A reacts all the way, with no road back: first order, activation energy 80 kJ/mol, feed at 300 K, adiabatic rise 100 K. Along its line the rate is
$$ \frac{r}{r_0} = (1 - X)\,\exp\!\left[\frac{E_\mathrm{a}}{R}\left(\frac{1}{T_0} - \frac{1}{T_0 + X\,\Delta T_\mathrm{ad}}\right)\right] , $$ {#eq:wrm-rate-on-the-line}
with $r_0$ for the rate at the inlet. The first factor is the scarcity, the second one the warmth.

| conversion $X$ | temperature in K | scarcity | warmth | $r/r_0$ | $r_0/r$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 300 | 1 | 1 | 1 | 1 |
| 0.2 | 320 | 0.8 | 7.4 | 5.9 | 0.17 |
| 0.4 | 340 | 0.6 | 43.5 | 26.1 | 0.038 |
| 0.6 | 360 | 0.4 | 210 | 83.9 | 0.0119 |
| 0.8 | 380 | 0.2 | 856 | 171 | 0.0058 |
| 0.9 | 390 | 0.1 | 1,638 | 164 | 0.0061 |
| 0.99 | 399 | 0.01 | 2,858 | 28.6 | 0.035 |

::: figure fig:wrm-valley-from-heat {fig=t6-04-valley-from-heat width=1}
The curve $1/r$ of the liquid that keeps its heat. Left: the areas of a tube and of a tank to $X = 0.8$. Right: the bottom of the valley, enlarged.
:::

::: proposition prop:wrm-tank-can-win-with-heat (A tank can win when heat stays) {lean="none: two areas under one curve, and Chapter 1 has the statement"}
Let a reaction of first order run without a way back, and let the vessel keep its heat. Between the inlet and $X$ the rate rises all the way. Then a stirred tank reaches $X$ in a smaller volume than a tube.
:::

The reason is short. A tank works at the rate of its outlet. If the outlet is the fastest place of the whole way, then the tank has the best place, and all of it is there. The tube has to pass all the slower ones first. The left part of @fig:wrm-valley-from-heat shows how much that costs. The tower at the left is the cold beginning, and the tube has to pay for it.

::: example ex:wrm-tank-wins (The tank and the tube of the first lines)
*The question.* How much larger is the tube, if both bring the liquid to $X = 0.8$?

*The tank.* Its area is a rectangle: $0.8\times0.00584 = 0.00467$.

*The tube.* Its area lies under the whole curve from 0 to 0.8. Cut it into strips and add them, or let a computer do it. The sum is 0.114.

*The ratio.* $0.114/0.00467 = 24$.

*Where does the tube lose its time?* The part from 0 to 0.2 by itself has the area 0.091. So the liquid spends 80 percent of its time on the first fifth of the reaction, because it is cold there.

*Look back.* A tank with 380 K inside has a feed of 300 K, and still nobody heats it. Each cold drop falls into a hot crowd and is warm at once. The price is the usual one: the tank must have been warm before. Who lights it, and whether it can go out again, is the subject of Chapter 5.
:::

## Where is the bottom? {#sec:wrm-bottom}

For a first tank you want the bottom of the valley. Where is it?

::: derivation der:wrm-bottom-of-the-valley (The place of the highest rate on the line) {lean="none: one derivative of a product"}
At the highest rate a small step along the line changes nothing: what warmth adds, scarcity takes away. Take a small step $\mathrm{d}X$.

*Scarcity.* The factor $1 - X$ falls by $\mathrm{d}X$. As a share of itself this is $\dfrac{\mathrm{d}X}{1 - X}$.

*Warmth.* The step makes the liquid warmer by $\Delta T_\mathrm{ad}\,\mathrm{d}X$. By the law of Arrhenius the rate constant grows by the share $\dfrac{E_\mathrm{a}}{RT^2}$ for each kelvin. Together that is $\dfrac{E_\mathrm{a}\,\Delta T_\mathrm{ad}}{RT^2}\,\mathrm{d}X$.

At the bottom both shares are the same:
$$ \frac{E_\mathrm{a}\,\Delta T_\mathrm{ad}}{R\,T^2} = \frac{1}{1 - X} , \qquad T = T_0 + X\,\Delta T_\mathrm{ad} . $$ {#eq:wrm-bottom}
:::

Try it for the liquid at $X = 0.846$. There $T = 384.6$ K. The left side is $80{,}000\times100/(8.314\times384.6^2) = 6.50$, and the right side is $1/0.154 = 6.49$. It fits.

The same equation answers another question. Does the rate rise at all? At the inlet $X = 0$, so the right side is 1. If the left side is larger, warmth wins the first step. For the liquid this needs a rise of only $RT_0^2/E_\mathrm{a} = 9.4$ K. That is not much. A mixture that can warm itself by ten degrees does not behave like the vessels of Chapter 1 any more.

## First a tank, then a tube {#sec:wrm-tank-then-tube}

To the bottom of the valley a tank is best. Beyond it the curve $1/r$ climbs, and there the tube is best, as in @sec:tnk-first-tank-then-tube. So you use both, in this order.

::: figure fig:wrm-tank-at-the-hot-end {fig=t6-04-tank-at-the-hot-end width=1}
The same line, used in two ways. The tube walks from the cold corner to the hot one. The tank is at the hot end from the start.
:::

For the liquid to $X = 0.95$, in the units of the table: a tube needs 0.115, a tank 0.0085. A tank to 0.846 and a tube behind it need $0.0047 + 0.0007 = 0.0054$.

One thing should make you careful. *Real beds of grains are tubes*, because you cannot stir a bed. How do they get over the cold beginning? They borrow the trick of the tank. The hot gas from the outlet warms the cold gas on its way in, through the wall of an exchanger. The heat runs back, although the gas does not. We will meet this road in the next section.

::: figure fig:wrm-check-first-tank {fig=t6-04-check-first-tank width=1}
For the first question below. A tank goes from 0 to the cut, and a tube goes from there to 0.95.
:::

::: check chk:the-reaction-that-warms-itself
1. At which of the three cuts in @fig:wrm-check-first-tank are the tank and the tube together smallest? Where would most of the volume be wasted at P, and where at R?
2. A reaction takes heat, and its vessel gets none from outside. Has its curve $1/r$ a valley?
3. Somebody cools the liquid so well that it stays at 300 K. Which vessel is smaller now?
:::
