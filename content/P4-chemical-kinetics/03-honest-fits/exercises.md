---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table in a sheet. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. Everything here takes place on paper.

## First steps

::: exercise exr:hon-error-of-a-log {level=1 kind=computation}
A signal has an uncertainty of 2 at all times. You read 200, 50 and 5. What is the uncertainty of the three logarithms? For the reading 5, compute $\ln 3$ and $\ln 7$ too. Is the ± of a logarithm the same upwards and downwards?
:::

::: exercise exr:hon-weights-for-five {level=1 kind=computation}
Five readings of a decay are 80, 41, 19, 11 and 2, at 0, 10, 20, 30 and 40 minutes. Each is uncertain by 2. Compute the weight of each point in a line of logarithms, as a part of the weight of the first. @fig:hon-problem-noisy-tail shows three lines. A colleague throws away the last point, because it "looks wrong". Do you agree?
:::

::: figure fig:hon-problem-noisy-tail {fig=p4-03-problem-noisy-tail width=0.8}
For @exr:hon-weights-for-five. The five logarithms with their uncertainties, and three lines: equal votes for all five, earned votes for all five, equal votes for the first four. Invented readings.
:::

::: exercise exr:hon-read-ellipse {level=1 kind=data views=true}
A fit gives $k$ = 0.080 ± 0.004 per minute, an end of 40 ± 2, and the correlation −0.9 between them. Draw the ellipse by hand: first its box, then its slant. Then a friend finds out that the end is 42. Read the new $k$ from your drawing, and compute it.
:::

::: exercise exr:hon-write-a-report {level=1 kind=context}
A notebook says: "Decay of a dye, 30.0 °C, bath good to 0.1 °C. Three runs, 25 readings each, followed until 99 percent had gone. Curve of order one, equal weights, end free. $k$ = 0.0121, 0.0127 and 0.0118 per second. The program says ±0.0001 for each." Write the report of this constant in at most four sentences. What is missing in the notebook?
:::

## Two ideas at once

::: exercise exr:hon-r-squared-of-the-wrong-order {level=2 kind=data}
You have only the first four points of run 26. At 3, 4, 5 and 6 minutes 258.4, 236.3, 215.4 and 196.1 mmHg are left. Draw $c$, $\ln c$ and $1/c$ against the time, and compute $r^2$ for the three lines. Which order wins, and by how much? The points come from a gauge that is read to 1 mmHg. May you say that the order is one? @fig:hon-problem-two-laws shows what two of the laws say about later times. When would you take one more reading?
:::

::: figure fig:hon-problem-two-laws {fig=p4-03-problem-two-laws width=0.8}
For @exr:hon-r-squared-of-the-wrong-order. The first four points of run 26, and order one and order two through them.
:::

::: exercise exr:hon-end-from-three {level=2 kind=estimation}
The last readings of run 26 that lie eight minutes apart are 285.7, 309.0 and 320.0 mmHg, at 22, 30 and 38 minutes. In an order of one each step of eight minutes takes the same part of what is still to come. Find the end and $k$ from these three numbers. Then make the last number larger by 1, and do it again. How much would you bet on this end?
:::

::: exercise exr:hon-one-step-apart {level=2 kind=derivation}
Start from $x(t) = E - A\,\mathrm{e}^{-kt}$. Show that the logarithm of the *gain* in one step, $x(t+T) - x(t)$, falls on a line with the slope $-k$, whatever the end is. Check it with the gains of run 26 for a step of 8 minutes: 122.8 mmHg from minute 4 on, and 11.0 mmHg from minute 30 on. What goes wrong if you choose a small step $T$?
:::

::: exercise exr:hon-six-runs {level=2 kind=data}
Six runs give $10^3 k$ in s⁻¹, each with the ± of its own fit: 5.12 ± 0.03, 4.86 ± 0.02, 5.31 ± 0.04, 4.93 ± 0.03, 5.24 ± 0.05 and 4.78 ± 0.02. Compute the weighted mean with its uncertainty, the ratio of Birge (@eq:man-birge), and the plain mean with the uncertainty from the scatter. Which one do you print?
:::

::: exercise exr:hon-error-in-percent {level=2 kind=derivation}
A photometer has a noise $u_0$ that is always there and a second error that is a fixed part $a$ of the signal, so $u^2 = u_0^2 + a^2c^2$. Derive the weight of a point in a line of logarithms. What does it become for a large $c$, and for a small one? For $u_0$ = 1 and $a$ = 0.02, where does one kind of error hand over to the other?
:::

::: exercise exr:hon-one-bad-point {level=2 kind=context}
Somebody copies the table of run 26 and types 310.0 in place of 320.0 for the last point. The plain line of logarithms now gives 0.0803 ± 0.0035, and the curve gives 0.0907 ± 0.0013. Before the slip they gave 0.0900 and 0.0914. Which of the two fits is harmed more, and why? How would you find the slip, if you did not know of it? Write a rule for yourself: when may a point be left out?
:::

::: exercise exr:hon-how-long {level=2 kind=estimation views=true}
A decay has a half-life of about 12 minutes. Its end is not known. A friend takes 20 readings in 20 minutes, each good to 1 percent of the start. Use the table of @sec:hon-how-long to estimate how well $k$ will be known. How long must the friend stay for 3 percent? Sketch the ellipse of $k$ and the end for the short run and for the long one, in one drawing.
:::

## A long evening

::: exercise exr:hon-limit-of-the-end {level=3 kind=derivation}
A decay is followed to its end with many readings at equal steps, all with the same error. Somebody fits the curve and holds the end at a value that is too large by a small $\delta$. Show that $k$ comes out too small by the part $4\delta/c_0$, and that $c_0$ does not change. So an end that is wrong by 1 percent never costs the curve more than about 4 percent. Why has the plain line of logarithms no such limit?
:::

::: exercise exr:hon-drifting-baseline {level=3 kind=data}
An instrument follows a reaction for an hour, one reading each five minutes from the start: 0.6, 37.8, 61.8, 75.3, 83.3, 88.0, 89.9, 91.7, 91.9, 93.1, 91.9, 91.2 and 90.7. A curve of order one with a free end gives $k$ = 0.111 ± 0.003 per minute. Look at its residuals: 0.7, −1.5, −0.2, 0.2, 0.7, 1.1, 0.5, 0.9, 0.3, 1.0, −0.5, −1.3, −1.9. What does the pattern say? Find a better constant, and tell what you had to assume. Why is $r^2$ = 0.999 no comfort?
:::

::: exercise exr:hon-grid-by-hand {level=3 kind=computation}
Take four points of run 26: 236.3, 163.3, 79.1 and 22.3 mmHg are left at 4, 8, 16 and 30 minutes. Fit $c = c_0\,\mathrm{e}^{-kt}$ with a calculator. For a fixed $k$ the law is a straight line through zero in $\mathrm{e}^{-kt}$, so the best $c_0$ has a formula. Use it, compute $Q$ for $k$ = 0.090, 0.091 and 0.092, and find the lowest place with a parabola. Compare with the fit of all 16 points.
:::

::: exercise exr:hon-plan-for-one-percent {level=3 kind=context}
You are asked for a rate constant that is good to 1 percent. The reaction has $k$ about 0.005 per minute and a signal of 200 units, and each reading is good to 1 unit. You do not know the end. From older work you know that runs differ by 3 percent. Plan the work: how long is a run, how many readings, how many runs, and how good must the bath be, if one kelvin changes $k$ by 11.5 percent? A colleague offers an instrument that takes four times as many readings. Do you buy it?
:::
