---
title: Exercises
---

All problems can be done with a pencil and a calculator. Where a program was needed, its output is printed. The numbers are invented if nothing else is said.

## First steps

::: exercise exr:cur-three-points {level=1 kind=computation}
A dye fades with $\mathrm{e}^{-kt}$. After 1, 2 and 3 minutes the readings are 0.5, 0.3 and 0.1. You start at $k = 0.5$ per minute.

(a) Fill the table of @sec:cur-two-steps for these three points, and compute the step.

(b) Where do you stand after it? Compute $S$ before and after.

(c) The next step is +0.024. What does this tell you about the walk?
:::

::: exercise exr:cur-start-from-a-table {level=1 kind=estimation}
A product is formed, and its signal rises to an end.

| $t$ in min | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 | 15 |
| -- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| signal | 0.05 | 0.23 | 0.35 | 0.44 | 0.50 | 0.58 | 0.61 | 0.63 | 0.64 | 0.65 |

(a) Read the start, the end and the height of the rise.

(b) At which time is half of the way done? Give a starting value for $k$.

(c) Write the model with three free numbers.
:::

::: exercise exr:cur-read-the-rest {level=1 kind=context views=true}
Here are the signs of what is left over in four fits, from the first point to the last.

- *A.* + − + + − − + − − + + −
- *B.* + + + − − − − − − + + +
- *C.* − − − − − − + + + + + +
- *D.* + + − − + + − − + + − −

(a) Which of the fits would you accept?

(b) What may be wrong in each of the others?

(c) In C the first six readings were made before lunch and the last six after it. What could have happened to the lamp, or to the glass with the sample? Draw what a detector sees.
:::

::: exercise exr:cur-largest-r2 {level=1 kind=context}
Four models were fitted to the same 12 points. The error of a reading is 0.010.

| model | free numbers | $r^2$ | typical miss |
| ---------------- | --: | --: | --: |
| straight line | 2 | 0.971 | 0.052 |
| $A\,\mathrm{e}^{-kt}$ | 2 | 0.9989 | 0.010 |
| $A\,\mathrm{e}^{-kt} + B$ | 3 | 0.9990 | 0.010 |
| polynomial of degree 9 | 10 | 0.9998 | 0.004 |

(a) Which model has the largest $r^2$? Why would you not use it?

(b) Is a typical miss of 0.004 good news, if the error of a reading is 0.010?

(c) What do the second and the third row say about $B$?
:::

## One more idea

::: exercise exr:cur-step-for-other-models {level=2 kind=derivation}
@der:cur-one-step holds for any model with one unknown number.

(a) Find the slopes $J$ for the model $A\,g(t)$, in which $g$ is known and only the height $A$ is free. Show that one step leads home from any start.

(b) Find $J$ for the model $1/(1+kt)$ of a reaction of the second order.

(c) At $k = 0$ the slopes of $\mathrm{e}^{-kt}$ and of $1/(1+kt)$ are the same. What does this say about short runs?
:::

::: exercise exr:cur-three-false-valleys {level=2 kind=estimation}
Look at @fig:cur-many-valleys and at the output in @ex:cur-false-valleys.

(a) The run is made twice as long, 40 seconds. Where do you expect the nearest false valley now?

(b) How close to 0.5 must a start be to find the wave for sure, for 20 seconds and for 40 seconds? Give a rough number.

(c) Somebody knows the frequency to ±10 percent from an old book. For which of the two runs is this enough?
:::

::: exercise exr:cur-how-many-points {level=2 kind=estimation}
For a decay with a known end and 21 readings up to $kt = 2$, an error of 1 percent for each reading gives $k$ to 1.0 percent. The uncertainty of $k$ grows in proportion to the error of a reading, and it shrinks with the root of the number of readings.

(a) How many readings do you need for 0.5 percent?

(b) Your instrument has an error of 3 percent. How many readings do you need for 1 percent?

(c) A detector takes 10,000 readings in one run, and the program prints ± 0.05 percent. Give a reason not to believe it.
:::

::: exercise exr:cur-known-or-free-end {level=2 kind=data}
Run 26 of Daniels and Johnston was fitted again, with the end free, and always with only a part of the readings [@daniels1921].

| readings used | last time | $k$ in 1/min | end in mmHg |
| -- | --: | --: | --: |
| first 4 | 6 min | 0.067 ± 0.005 | 414 ± 24 |
| first 8 | 10 min | 0.088 ± 0.003 | 341 ± 6 |
| first 12 | 18 min | 0.0930 ± 0.0009 | 329.1 ± 1.4 |
| all 16 | 38 min | 0.0923 ± 0.0003 | 330.2 ± 0.3 |

(a) The paper has 331.3 mmHg for the end. Which rows agree with it inside twice their ±?

(b) In the first row $k$ is too small and the end too large. Why do the two faults come together?

(c) With the end held at 331.3 mmHg, the first eight readings give $k = 0.0922 \pm 0.0003$. How much was the knowledge of the end worth?

(d) At 6 minutes, how far has the reaction come? Compare with @ex:cur-how-long.
:::

::: figure fig:cur-problem-free-end {fig=f5-05-problem-free-end width=1}
For @exr:cur-known-or-free-end. Three curves with a free end, fitted to the first 4, the first 8 and all 16 readings. Data: Daniels and Johnston 1921 [@daniels1921].
:::

::: exercise exr:cur-bag-with-a-die {level=2 kind=computation}
Take the five runs of @sec:cur-names-in-a-bag with $V$ = 0.582, 0.497, 0.528, 0.522 and 0.584. A die gave these throws, and each 6 was left out:

2 5 2 4 4 · 1 3 3 5 1 · 4 2 2 3 4 · 5 5 1 3 2 · 3 4 1 4 2 · 1 1 5 2 5

(a) Compute the mean of $V$ for each of the six bags.

(b) Compute the standard deviation of the six means.

(c) The standard deviation of the five values is 0.039. F3 gives $0.039/\sqrt5$ for the uncertainty of their mean. Compare.

(d) Go on with your own die, if you like. How many different bags are there, if the order of the draws counts?
:::

::: exercise exr:cur-units {level=2 kind=derivation}
A pressure in mmHg falls with time in minutes. The model is $p_0\,\mathrm{e}^{-kt}$.

(a) Which units have the misses, $S$, the slopes for $p_0$ and the slopes for $k$?

(b) Show that both steps, for $p_0$ and for $k$, get the right units from $\sum Jr/\sum J^2$.

(c) Somebody measures the pressure in kPa instead. Which of these change: $k$, its ±, $S$, $r^2$?

(d) A program stops when $S$ falls by less than 0.0001. Why is this a bad rule?
:::

## One step further

::: exercise exr:cur-weights {level=3 kind=derivation views=true}
Use the four points of @sec:cur-one-number: 1.0, 0.6, 0.4, 0.2 after 0, 1, 2, 3 minutes. The start is held at 1. So the line of logarithms goes through zero, and its slope is $k = \sum t_i\ell_i/\sum t_i^2$ with $\ell_i = -\ln y_i$.

(a) Compute this $k$. The curve gave 0.497.

(b) Give each logarithm the weight $y_i^2$. Then $k = \sum y_i^2 t_i \ell_i/\sum y_i^2 t_i^2$. Compute it again.

(c) At $k = 0.5$ the logarithms miss their line by 0, −0.011, 0.084, −0.109. Multiply each one by its $y$, and compare with the misses of the curve, 0, −0.007, 0.032, −0.023. What do you find, and why?

(d) A detector counts single flashes of light. In which part of the curve does it count only a few? Draw what arrives there in one minute and in the next. Which of the two papers treats this part too seriously?
:::

::: figure fig:cur-problem-log-weights {fig=f5-05-problem-log-weights width=1}
For @exr:cur-weights. The same four points on two kinds of paper, with the curve for 0.497 and the line for the plain logarithms.
:::

::: exercise exr:cur-two-or-one {level=3 kind=data}
Six readings of a fading signal, each with an error of 0.005:

| $t$ in min | 0 | 2 | 4 | 6 | 8 | 10 |
| -- | --: | --: | --: | --: | --: | --: |
| signal | 0.90 | 0.62 | 0.45 | 0.34 | 0.28 | 0.24 |

A program fits $A\,\mathrm{e}^{-kt}$ and finds $A = 0.87$, $k = 0.150 \pm 0.011$, $r^2 = 0.985$. The misses are +0.027, −0.027, −0.029, −0.015, +0.017, +0.045. Then it fits $A\,\mathrm{e}^{-kt} + B$ and finds $A = 0.72$, $k = 0.245 \pm 0.003$, $B = 0.178 \pm 0.004$, $r^2 = 0.99995$. The largest miss is 0.003.

(a) What do the misses of the first model say?

(b) The two constants differ by 64 percent. Which of the two ± warned you?

(c) Could the signal also be the sum of two decays without an end? How would you find out with one more reading, and when would you take it?
:::

::: exercise exr:cur-stopped-at-once {level=3 kind=context}
A colleague shows you three outputs, all for the same 21 points of a decay.

- *A.* height 1.0000, $k$ 300.0000, ± 1.9 × 10²⁶, steps 0
- *B.* height 0.9998, $k$ 1.0003 ± 0.0012, steps 0
- *C.* after 200 steps the walk still goes down; the numbers are now [0.0021 −0.8]

(a) Say for each one what has happened. Which one needs no repair?

(b) A and B both made no step. How do you tell them apart without a plot?

(c) Write one line for a program that would warn a person in the case A.
:::

::: exercise exr:cur-ten-readings {level=3 kind=estimation}
You may take only ten readings of a decay, and you know $k$ to about 20 percent. Each reading has the error $u$, and the signal ends at zero. A program computed the uncertainty of $k$ for four plans. It is given as a multiple of $u$ times $k$ over the height.

| plan | height known | height free |
| ------------------------------ | --: | --: |
| ten times between $kt$ = 0.1 and 0.5 | 1.42 | 3.36 |
| ten times between 0 and 4 | 1.34 | 1.60 |
| all ten at $kt = 1$ | 0.86 | no answer |
| five at 0 and five at $kt = 1.28$ | 1.26 | 1.30 |

(a) Why does the third plan have no answer, when the height is free?

(b) Find the time at which a single reading says most about $k$, if the height is known. Use the slope $-t\,\mathrm{e}^{-kt}$.

(c) The fourth plan is the best one for a free height. Why would you still not take it for a new reaction?
:::

::: exercise exr:cur-tied-with-099 {level=3 kind=derivation}
Two numbers $a$ and $b$ of a model are tied with $\rho = 0.99$.

(a) How much larger is each ± than it would be if the other number were known? Do the same for 0.95.

(b) You make four times as many readings of the same kind. Does this break the tie? What happens to each ±?

(c) The slopes of the two numbers are the lists $u$ and $v$, both of length 1. Show that the part of $u$ that is left when $v$ is taken out has the length $\sqrt{1-\rho^2}$, where $\rho$ is the sum $\sum_i u_i v_i$, up to its sign.

(d) Name two ways to get rid of a tie. For one of them you need no new readings of this kind.
:::

::: exercise exr:cur-three-faults {level=3 kind=data}
From an invented report: "We followed the dye for 6 minutes with 700 readings and fitted $A\,\mathrm{e}^{-kt} + B$ with a program. The end $B$ was not reached. We found $k = 0.041372 \pm 0.0002$ per minute. Since $r^2 = 0.9993$, the reaction is of the first order."

(a) Find three faults, or more.

(b) How large is $kt$ at the end of the run? What does the last table of @ex:cur-how-long say about it?

(c) Write the last two sentences again, so that they say what the data can carry. Which experiment would you ask for?
:::
