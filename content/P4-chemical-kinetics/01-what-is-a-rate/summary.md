---
title: Summary
---

A tablet, a falling number, and four steps from the number to a rate. @fig:rat-summary-rate has the whole way on one page, with the trap beside each step.

::: figure fig:rat-summary-rate {fig=p4-01-summary-rate width=1}
Signal, amount, extent, rate. Between two layers stands what you must know, and beside it what goes wrong when you do not.
:::

- *Extent and rate.* The extent counts the turns of an equation. The rate is the speed of this counter for each litre (@def:rat-extent-and-rate). It belongs to one written equation.
- *Volume.* When the volume changes, a concentration changes without a reaction. Count amounts, or take the second term off (@der:rat-volume-term).
- *Signals.* A signal that is a sum runs in step with the extent, and you need not know the weights (@law:rat-linear-signal). A pair of molecules that counts as one breaks this, and a voltage does too.
- *The end.* A wrong $S_\infty$ spoils the late points most.
- *Slopes.* Near points are noisy, far points are wrong. The best distance goes with the cube root of the scatter. The span counts more than the number of points.
- *The start.* At the start you know everything that is in the flask. A chord from the start is too low. Give it to the middle, or use the whole curve.
- *Instruments.* Each sensor is late. It does not matter for a slow reaction, and for a fast one you see only the sensor. The record does not tell you which case you have. Another experiment does.
- *The labs.* Your film gives a slope with an honest uncertainty (@lab:rat-cup-on-the-scale). The gauge of 1921 gives the right constant only when you take the pairs out (@lab:rat-pressure-with-a-pair).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $r = \frac{1}{V}\frac{\mathrm{d}\xi}{\mathrm{d}t}$ | @eq:rat-rate | one equation, and a mixture that is the same everywhere |
| $\frac{\mathrm{d}c}{\mathrm{d}t} = \nu r - \frac{c}{V}\frac{\mathrm{d}V}{\mathrm{d}t}$ | @eq:rat-volume-term | nothing of the substance comes in with the liquid |
| $\frac{S_\infty - S}{S_\infty - S_0} = \frac{\xi_\infty - \xi}{\xi_\infty}$ | @eq:rat-linear-signal | the signal is a sum, one equation, a known end |
| $u = \frac{u_S}{\sqrt{2}\,h}$ | @eq:rat-noise-of-slope | two independent readings at the distance $h$ on each side |
| $(kh)_\mathrm{best} = \sqrt[3]{3a}$ | @eq:rat-best-distance | a decay of order one, two points, $a$ well below 1 |
| $\frac{\text{chord}}{r_0} = \frac{X}{-\ln(1-X)}$ | @eq:rat-chord | order one, chord from the start |
| $\frac{\mathrm{d}S}{\mathrm{d}t} = \frac{c - S}{\tau}$ | @eq:rat-late-sensor | a sensor with one response time |

The first line is a definition. The second to the sixth are mathematics: they are true when their conditions are. The last one is a model of an instrument, and only a test of your own sensor can tell how good it is.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\xi$ | extent of reaction, mol | @sec:one-reaction-one-rate |
| $r$, $r_0$ | rate of reaction, and its value at the start, mol/(L s) | @sec:one-reaction-one-rate, @sec:the-first-minutes |
| $\nu_\mathrm{J}$ | stoichiometric number of J, no unit | @sec:one-reaction-one-rate |
| $S$, $S_0$, $S_\infty$ | signal now, at the start, at the end; unit of the instrument | @sec:from-a-signal-to-an-amount |
| $h$ | distance in time from the middle to a point, s | @sec:a-slope-from-noisy-points |
| $u$, $a$ | uncertainty of a reading, and the same as a part of the reading | @sec:a-slope-from-noisy-points |
| $X$ | part that has reacted, no unit | @sec:the-first-minutes |
| $\tau$ | response time of a sensor, s | @sec:what-the-instrument-hides |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why does a rate have a volume in it, and why does it need an equation? (@sec:one-reaction-one-rate)
2. Which three things must be true before you may use $S_\infty - S$? (@sec:from-a-signal-to-an-amount)
3. Two people take the slope at the same second of the same film and get 10 mg/s and zero. What did they do? (@sec:a-slope-from-noisy-points)
4. A chord over 10 percent is too low by about how much, and what makes this error nearly vanish? (@sec:the-first-minutes)
5. How do you find out if a tail belongs to the sensor? (@sec:what-the-instrument-hides)
6. What did the gauge of 1921 count, and why was it not wrong? (@sec:the-pressure-of-1921)
