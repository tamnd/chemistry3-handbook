---
title: A surface that is full
---

A hot wire in a gas is a helper too. Molecules land on it, sit on places, react and leave. The wire is still there. And a place on a surface is much like a pocket: it is empty, or it has one guest.

## How full is it? {#sec:hel-how-full}

Let $\theta$ be the share of the places that are taken. (The letter is a Greek theta.) Molecules land on the empty places, and the more there are in the gas, the more land. Molecules leave from the full places, whatever the gas does. When both are equal, $k_\mathrm{on}\,p\,(1-\theta) = k_\mathrm{off}\,\theta$. Solve it for $\theta$.

::: law law:hel-filled-surface (A surface that fills) {lean="none: a balance of landing and leaving, derived with its limits in P8"}
On a surface with places that are all alike, one guest for each place, and guests that do not feel each other, the share of the full places is
$$ \theta = \frac{Kp}{1 + Kp}, \qquad K = \frac{k_\mathrm{on}}{k_\mathrm{off}}. $$ {#eq:hel-theta}
If only the guests react, and slowly, the rate of the reaction is $r = k\theta$.
:::

Irving Langmuir made this law. P8 will take it apart in its Chapter 5, and say how good its three assumptions are. Here we use it. The product $Kp$ has no unit, and it says all there is: at $Kp$ = 0.1 nine percent of the places are full, at 1 a half, at 10 ninety-one percent (@fig:hel-places-on-a-surface).

::: figure fig:hel-places-on-a-surface {fig=p4-11-places-on-a-surface width=1}
The same piece of a surface at three pressures. Four, 22 and 40 of its 44 places are taken. From the first to the last picture the pressure grew a hundredfold, and the guests only tenfold.
:::

You have seen this formula twenty minutes ago. Write $p$ for $[\mathrm{S}]$ and $1/K$ for $K_\mathrm{M}$, and it is the law of the enzyme (@fig:hel-enzyme-and-surface). *One thought serves both.* The time of one turn of a place is its wait for a guest plus the time of the work, and the order is the share of the wait:
$$ \text{order in the gas} = 1 - \theta = \text{share of the empty places}. $$ {#eq:hel-surface-order}

::: figure fig:hel-enzyme-and-surface {fig=p4-11-enzyme-and-surface width=1}
The pocket and the place side by side. Read each row from left to right. The last row is the difference: you can count enzymes by weighing, but the places of a surface you must measure.
:::

## Three gases on a metal {#sec:hel-tungsten}

In the 1920s people measured many such reactions. A tungsten or a gold wire hangs in a glass bulb, a current heats it, and a pressure gauge follows the gas. C. N. Hinshelwood collected the results in his book of 1929 [@hinshelwood1929]. Here are three of them, and they are the whole law in three pictures (@fig:hel-from-one-to-zero).

::: figure fig:hel-from-one-to-zero {fig=p4-11-from-one-to-zero width=1}
Three gases that fall apart on a metal. Left: nitrous oxide on gold, half gone after the same time each time. Middle: stibine on antimony, in between. Right: ammonia on tungsten, a straight line down. Points from [@hinshelwood1929], pages 201 to 205. Lines computed.
:::

**Nitrous oxide on gold, 900 °C.** The first half goes in 53 minutes when you start with 200 mm of mercury, and in 52 minutes when you start with 400. The half-life does not care, so the order is one (@eq:fad-order-from-halves). The gold is nearly empty. Each molecule that lands finds a place.

**Ammonia on tungsten, 856 °C.** In 500 seconds 59 mm are gone, and in 1,000 seconds 112. It is nearly a straight line down. The half-lives at 50, 100 and 200 mm are as 1 to 1.9 to 3.5. For the order zero they would be as 1 to 2 to 4. The tungsten is nearly full, and the gas above it is only a queue.

**Stibine on antimony, 25 °C.** Stibine is a poisonous gas of antimony and hydrogen, and nobody should want to repeat this one. In 1907 Alfred Stock and Max Bodenstein followed it for 26 minutes. It begins about two thirds full and ends nearly empty, so its order changes *while you look*.

::: example ex:hel-surface (How full was the gold?)
Hydrogen iodide falls apart on gold. When the pressure goes from 100 to 400 mm, the rate goes up by only 45 percent. What does the law say about the places?

*The mean order.* $\ln 1.45/\ln 4$ = 0.27. So on average about 27 percent of the places were empty.

*The constant.* Let $x = Kp$ at 100 mm. The rate goes as $\theta$, so
$$ \frac{4x/(1+4x)}{x/(1+x)} = \frac{4(1+x)}{1+4x} = \qty{1.45}{}. $$
This gives $4 + 4x = 1.45 + 5.8x$, and $x = 1.42$.

*The places.* At 100 mm $\theta = 1.42/2.42$ = 0.59. At 400 mm $\theta = 5.67/6.67$ = 0.85. The empty share falls from 0.41 to 0.15, and 0.27 lies between them, as it must.

*A doubt.* Two points and one constant always fit. A third pressure is needed before you believe it.
:::

## Two laws that nobody can tell apart {#sec:hel-power-or-places}

Look at the middle picture once more. In the book, the stibine is described by a *power*, $r = k\,p^{0.6}$. The law of the places says something else, with $1+Kp$ under the line. Which one is right?

We fitted both to the 27 readings. The power law misses them by at most 0.4 percent of the start, and the law of the places by at most 0.8. Order one misses by 6 percent, and order zero by 11. So the simple orders are out. But between the other two these data hardly decide. Hinshelwood saw it: over a small range the two laws are nearly the same.

This is a common thing, and it is useful to know. *A broken order like 0.6 is often no law of nature. It is a piece of a curve, seen through a small window.* Go on to a hundred times lower pressure on paper. The power law keeps its 0.6, and the law of the places goes to one. So a run at low pressure can decide what 27 close readings cannot. In @fig:hel-surface-fill-dial you can move the window.

::: figure fig:hel-surface-fill-dial {fig=p4-11-surface-fill-dial width=1 interactive=surface-fill-dial}
The share of the full places, both axes in powers of ten. The slope at each point is the order. In the reader you move the pressure over four powers of ten and read the order.
:::

And a last word on heat. A guest sits because this lowers the energy, so a hotter wire holds fewer guests. The order moves toward one when it gets hot. The measured activation energy then has two parts in it, the barrier of the reaction and the heat of sitting down. Chapter 5 warned that a slope is not always a hill, and this is one more case.

::: check chk:a-surface-that-is-full
1. A gas has $K$ = 0.10 per kPa on some metal. What share of the places is taken at 1 kPa, at 10 kPa and at 100 kPa?
2. What is the order in the gas at these three pressures?
3. The half-life of a gas on a wire doubles when you double the pressure of the start. Is the wire full or empty?
4. @fig:hel-check-surface-order has the rate of two gases against the pressure. Which one holds on to the metal more strongly? What is its order at the left end and at the right end?
:::

::: figure fig:hel-check-surface-order {fig=p4-11-check-surface-order width=0.8}
For check question 4. Two invented gases on the same metal.
:::
