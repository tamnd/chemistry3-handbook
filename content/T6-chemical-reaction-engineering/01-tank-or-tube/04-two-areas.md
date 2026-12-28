---
title: Two areas
---

On your table lies one curve. With a ruler and a pencil you can read from it how large a tank must be and how large a tube, for any conversion and any order. You need no formula for it. What must be drawn on the axes?

## Turn the rate upside down {#sec:tnk-upside-down}

A fast reaction needs a small vessel and a slow one needs a large vessel. So the size goes with $1/r$. Better still, take $c_0/r$. It is a time: how long it would take to use up all the A of the feed if the rate stayed as it is just now.

::: figure fig:tnk-inverse-rate {fig=t6-01-inverse-rate width=1}
The time $c_0/r$ against the conversion, for first order. When half of the A is gone, each step takes twice as long as at the start. At 90 percent it takes ten times as long.
:::

Read the axis from left to right as the way of the reaction. At the left end the mixture is the feed. At the right end nothing is left, and there the curve goes up without a limit. The curve belongs to the reaction and not to a vessel. It can be measured in a flask, and nobody has to know what sort of vessel will be built.

## A block and a hill {#sec:tnk-two-areas}

Now read the two equations with a pencil in your hand. In the tank, $\tau = X\cdot(c_0/r)$, with the rate at the end. This is a width times a height. It is a rectangle that goes from 0 to $X$ and up to the point of the curve at $X$. In the tube, $\tau$ is the sum of all thin strips $(c_0/r)\,\mathrm{d}X$. This is the area under the curve.

::: figure fig:tnk-two-areas {fig=t6-01-two-areas width=1 interactive=tnk-two-areas}
Two areas on one curve, for 80 percent. The rectangle is the space time of the tank, 4.0. The part of it under the curve is the space time of the tube, 1.61. The rest is what the tank wastes.
:::

The picture says at once who needs more. As long as the curve goes up, the rectangle covers the area and something above it. This holds for each reaction of this kind, and nobody has to compute anything.

::: proposition prop:tnk-tube-needs-less (A falling rate asks for a tube) {lean="none: a comparison of two areas, the derivation says it in words"}
If the rate falls all the way from the feed to the conversion $X$, then a tube needs less volume for $X$ than one stirred tank does. If the rate stays the same, both need the same.
:::

::: derivation der:tnk-tube-needs-less (Why the rectangle is larger) {lean="none: each strip is lower than the last one"}
Take any place $x$ on the way, before the end. The rate there is not smaller than at the end, so $1/r(x)$ is not larger than $1/r(X)$. Each strip of the tube is at most as high as the rectangle. So the sum of the strips is at most the rectangle. If the rate falls, all strips but the last one are lower, and then the tube needs less.
:::

The proposition has a condition, and it is not there for ornament. Some rates do not fall all the way. They wait in @sec:tnk-valley.

## Ninety-nine percent {#sec:tnk-ninety-nine}

::: example ex:tnk-ninety-nine (What do the last percent cost?)
*What we know.* A reaction of first order. We want the number of chances $k\tau$ for a tank, $X/(1-X)$, and for a tube, $\ln\bigl(1/(1-X)\bigr)$.

| Conversion | Tank | Tube | Tank divided by tube |
| --: | --: | --: | --: |
| 0.5 | 1.00 | 0.69 | 1.4 |
| 0.8 | 4.00 | 1.61 | 2.5 |
| 0.9 | 9.00 | 2.30 | 3.9 |
| 0.99 | 99.0 | 4.61 | 21 |
| 0.999 | 999 | 6.91 | 145 |

*From 90 to 99 percent* the tank must be 11 times as large, and the tube twice as large.

*Look back.* Why just twice? The tube goes from 100 to 10 molecules with 2.30 chances, and from 10 to 1 with the same number again. It pays for each factor of ten once. The tank has no factor to count. It must sit in a mixture that is ten times thinner.
:::

This is the solution of the question at the start of the chapter: the tank eleven times, the tube twice. If your guess was "both twice", you thought of the tube. If it was "both eleven times", you thought of the tank.

::: figure fig:tnk-how-much-larger {fig=t6-01-how-much-larger width=1}
How many times larger the tank is, against what may be left over. Both axes go in steps of ten. The purer you want it, the more the shape of the vessel counts.
:::

At 50 percent the two vessels hardly differ, and other things decide: which one is easier to clean, or to cool, or to pay for. At 99.9 percent nobody builds one tank.

## Second order is stricter {#sec:tnk-second-order}

::: example ex:tnk-second-order (Two molecules must find each other)
*What we know.* For second order the rate is $r = kc_0^2(1-X)^2$. The number that counts is $\mathrm{Da} = kc_0\tau$.

*The tank.* From @eq:tnk-tank, $kc_0\tau = X/(1-X)^2$.

*The tube.* The sum in @eq:tnk-tube gives $kc_0\tau = X/(1-X)$.

| Conversion | Tank | Tube |
| --: | --: | --: |
| 0.5 | 2 | 1 |
| 0.8 | 20 | 4 |
| 0.9 | 90 | 9 |
| 0.99 | 9900 | 99 |

*Look back.* The tank is $1/(1-X)$ times larger than the tube: 10 times at 90 percent and 100 times at 99. In a thin mixture an A does not only wait. It must also find a partner, and the partners are few. The tube of second order needs just what the tank of first order needs.
:::

The concentration of the feed is in the Damköhler number now. If the feed is twice as rich, a reaction of second order needs half the volume. For first order it makes no difference. This is a test for the order that needs no flask: change the feed and look at the outlet.

::: figure fig:tnk-check-equal-areas {fig=t6-01-check-equal-areas width=1}
For the first question below. Three curves without numbers.
:::

::: check chk:two-areas
1. For which curve of @fig:tnk-check-equal-areas do a tank and a tube need the same volume? For which one is the tank smaller?
2. Read from @fig:tnk-inverse-rate how many chances a tank needs for 50 percent, by drawing the rectangle.
3. Somebody says: "Our tank reaches 99 percent, so with a tank ten times as large we get 99.9." Is this right for a reaction of first order?
:::
