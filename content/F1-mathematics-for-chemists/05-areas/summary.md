---
title: Summary
---

How much heat does a cold block of ice take on its way to the melting point? One number of a table was not enough, because the number changes on the way. The answer is an area. @fig:are-chapter-map puts the ways to it on one page.

::: figure fig:are-chapter-map {fig=f1-05-chapter-map width=1}
Four ways to deal with an area, and what to ask in each of them.
:::

- *Strips.* Cut the range into strips in which nearly nothing changes. Height times width, and add. For a curve that only climbs, the low and the high sum hold the true area between them.
- *The integral.* The number to which the sums go when the strips get thinner (@def:are-integral). Its unit is the unit of the height times the unit of the width.
- *Slope and area.* The slope of an area is the height at its end. So the two operations undo each other, and a formula whose slope is the height gives the area from its two ends.
- *Below the axis.* Strips below the axis count with a minus. Ask first whether you want the balance or the whole traffic.
- *A small table.* A power goes up by one and is divided by the new power. For $1/x$ the area is a logarithm. An exponential stays, and is divided by its $k$.
- *Data.* Slanted tops are better than flat ones. Half the width leaves a quarter of the error, and two sums together tell you how large the error is.
- *Peaks.* The amount is in the area and not in the height. The baseline is a choice, and small peaks suffer from it most.
- *Endless ranges.* An area without an end can be finite, if the curve falls fast enough.
- *The mean.* The height of a rectangle with the same width and the same area. For a decay the mean life is $1/k$, longer than the half-life.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| area $= F(b) - F(a)$ | @eq:are-ends | the slope of $F$ is the height, everywhere from $a$ to $b$ |
| powers: $x^{n+1}/(n + 1)$ | @eq:are-power | $n$ is not $-1$ |
| exponentials: $\mathrm{e}^{kx}/k$ | @eq:are-exp | $k$ is a constant and not zero |
| slanted tops | @eq:are-trapezoid | always, for the sum; as an area it has the error of @eq:are-rule-error |
| the better value from two sums | @eq:are-better | half the width, and a smooth curve |
| bell: $1.064\,h\,w$ | @eq:are-half-width | the peak is a bell and has no tail |
| $\int_0^\infty \mathrm{e}^{-kt}\,\mathrm{d}t = 1/k$ | @eq:are-endless | $k$ is positive |
| $t_{1/2} = 0.693\,\tau$ | @eq:are-half-and-mean | the decay is exponential |

All these lines are mathematics. Chemistry comes in with the height. The work of a gas at one temperature, $-nRT\ln(V_2/V_1)$, is the area under $1/V$, and it is as good as the gas law and as slow as the piston.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\int_a^b f\,\mathrm{d}x$ | area under $f$ from $a$ to $b$, unit of $f$ times unit of $x$ | @sec:strips |
| $F$ | here a formula whose slope is $f$; elsewhere the Faraday constant | @sec:slope-and-area |
| $w$ | work done on the gas, J; in peaks the width at half height, s | @sec:a-small-table |
| $h$ | height of a peak, mV | @sec:area-from-data |
| $\sigma$ | how wide a bell is, s | @sec:area-from-data |
| $\bar f$ | mean of $f$ over a range, unit of $f$ | @sec:endless-ranges-and-means |
| $\tau$ | mean life, s or h | @sec:endless-ranges-and-means |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why do the low and the high sum hold the true area between them, and when do they not? (@sec:strips)
2. What is the slope of an area, and why? Draw the last strip. (@sec:slope-and-area)
3. Why does each doubling of the volume of a gas give the same work? (@sec:a-small-table)
4. You have one sum with 10 strips and one with 20. What do you learn from the two together? (@sec:area-from-data)
5. A peak is half as high and three times as wide as its neighbour. Which has the larger area? What must you know before you speak of amounts? (@sec:area-from-data)
6. Why is the mean life longer than the half-life? (@sec:endless-ranges-and-means)
