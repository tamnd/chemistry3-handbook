---
title: The Chapter on One Page
---

::: figure fig:rfd-summary {fig=t6-02-summary-from-numbers-to-law width=1}
The way of this chapter. Measure, try a law, look at what is left over, plan the next run. The way goes round until you trust the law where the vessel works.
:::

- A batch gives a curve, a tank at rest gives a rate, and a long tube gives a sum (@sec:rfd-three-tools).
- A short run fits several laws, and they ask for different vessels. In our table it was a tank of 5 or of 44 cubic metres (@ex:rfd-two-tanks).
- With readings of 1 percent, a run to half of the conversion tells order one from order two. A run to 30 percent often does not (@sec:rfd-which-one).
- What is left over must have no pattern. A pattern says no. No pattern does not say yes (@sec:rfd-left-over).
- A short step gives the rate of a differential reactor without a law (@def:rfd-differential-reactor). Its noise grows as the step shrinks (@der:rfd-error-of-a-difference).
- Give the rate to the *mean* concentration, and you may take a step of 30 percent (@sec:rfd-too-much).
- A tank at rest gives the rate at its outlet, at any conversion (@prop:rfd-tank-gives-the-rate). Each point costs three tanks full of feed.
- The error of $E_\mathrm{a}$ falls with the distance of the temperatures (@der:rfd-error-of-ea). All constants must have the same order, and so the same unit.
- Spread the points, repeat whole runs, mix their order, and come back to the first run (@sec:rfd-mix-the-order).
- The best next reading is where the laws part, or where the vessel will work (@sec:rfd-where-laws-part).

## The formulas and their limits

| Formula | It holds when | It fails when |
| -------------- | -------------------- | -------------------- |
| $r = c_0X/\tau$ | a mixed tank is at rest, and the density stays the same | the outlet still moves, or the tank has dead corners |
| $\Delta r/r = \sqrt2\,a/X$ | both readings have the same error, and the errors are independent | the instrument drifts, or it has a zero that is wrong |
| $\Delta X = X(1 - X)\,\Delta k/k$ | the law is right, order one, in a tank | the order is wrong |
| $\Delta E_\mathrm{a} = \sqrt2\,R\,\rho/(1/T_1 - 1/T_2)$ | the temperatures are known much better than the constants | one bath is off by a kelvin, or the line bends |

## What goes wrong

- Believing a law because it fits (@mis:rfd-good-fit-proves).
- Taking a first rate for an amount at the end (@mis:rfd-higher-rate-more-product).
- Collecting points in one place (@mis:rfd-heap-is-as-good).
- Using a law outside the range of its readings (@pit:rfd-outside-the-range).
- Comparing constants with different units (@pit:rfd-one-law-for-all-temperatures).
- Counting the points of one run as if they were many runs (@ex:rfd-ninety-one).

## Symbols

| Sign | What it is | Unit |
| --- | --- | --- |
| $r$, $r'$ | rate for each volume, for each kilogram of catalyst | mol/(L min), mol/(kg min) |
| $k$, $k_\mathrm{II}$ | constant of order one, of order two | 1/min, L/(mol min) |
| $\tau$ | space time, volume over flow | min |
| $X$ | conversion | none |
| $a$ | error of a reading as a share of $c_0$ | none |
| $\rho$ | error of a constant as a share of it (here no density) | none |

## Six questions for tomorrow

1. Which vessel gives a rate without a slope and without a law?
2. Two readings of 1 percent, and 10 percent of conversion. How good is the rate?
3. Why does the short step look better when you give it to the mean concentration?
4. Two laws fit your table. Where do you take the next reading?
5. What do you see in the leftovers when the law is wrong?
6. What does a repeat need, so that it is one?
