---
title: Summary
---

Four people, one sheet, four constants. Each fit answered the question that it was asked. @fig:hon-summary-fit has the six questions that *you* should ask of each fit, also of your own.

::: figure fig:hon-summary-fit {fig=p4-03-summary-fit width=1}
Six questions to a fit, with the answer of run 26 beside each.
:::

- *Logarithms.* A logarithm turns an equal error into an unequal one. A point with little left has a large error and a long lever. Give it the weight $c^2/u^2$ (@law:hon-weight-of-a-log).
- *Curves.* The best curve makes the sum of squares as small as it can be (@def:hon-sum-of-squares). You find it on a grid or with a program. The program needs a start, and you need a plot.
- *Residuals.* Noise is good news. A bow means a wrong shape, a step means an event, a trend at the end means a wrong end or a drift. A fan means wrong weights.
- *Room.* A wrong law fits a short run. Order one and order two need about three quarters of the reaction to part.
- *The end.* A wrong end moves the constant (@der:hon-end-moves-k). If you do not know it, let it go free and follow the run for five times $1/k$.
- *Tied numbers.* The constant and the end hang together. Use the correlation when you compute with both (@law:hon-tied-numbers).
- *Runs.* The scatter between runs is often much larger than the ± of one fit. Take the larger of the two.
- *The lab.* Statistics makes 2.5 percent of the spread between the notes. A mistake in the chemistry makes 6.5 percent, and no fit repairs it (@lab:hon-one-table-three-answers).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $u(\ln c) = u/c$ | @eq:hon-error-of-a-log | $u$ is small beside $c$ |
| $w = c^2/u^2$ | @eq:hon-weight-of-a-log | the same, and independent points |
| $Q = \sum (c_i - f(t_i))^2$ | @eq:hon-sum-of-squares | equal errors; otherwise with weights |
| $\frac{\delta k}{\delta} = -\sum \frac{v_i}{c_i}$ | @eq:hon-end-moves-k | a line of logarithms with equal votes, a small $\delta$ |
| $x(t) = E - A\,\mathrm{e}^{-kt}$ | @eq:hon-free-end | order one, a signal that is a sum |
| $u_z^2 = \alpha^2 u_a^2 + \beta^2 u_b^2 + 2\alpha\beta\,r\,u_a u_b$ | @eq:hon-tied-numbers | fixed factors $\alpha$ and $\beta$ |
| $x(t+T) = q\,x(t) + (1-q)E$ | @eq:hon-one-step-later | order one, one fixed step $T$ |
| $u = s/\sqrt{N}$ | @eq:hon-mean-of-runs | $N$ independent runs, no common error |

None of these is a law of chemistry. They are mathematics, and they are true when their conditions are. The conditions are statements about your instrument, and only you can test them.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $c$, $c_0$ | what is left, now and at the time zero, here in mmHg | @sec:what-a-logarithm-does |
| $x$, $E$ | what has reacted, and its value at the end, here in mmHg | @sec:an-end-that-nobody-knows |
| $u$, $u(k)$ | standard uncertainty, with the unit of its number | @sec:what-a-logarithm-does |
| $w$ | weight of a point | @sec:what-a-logarithm-does |
| $Q$ | sum of the squares, here in mmHg² | @sec:fit-the-curve-itself |
| $r$ | correlation of two numbers from a fit, no unit | @sec:hon-tied |
| $r^2$ | coefficient of determination of F3, no unit | @sec:hon-three-orders |
| $q$, $T$ | factor of one step $\mathrm{e}^{-kT}$, and the step in min | @sec:hon-hidden-end |
| $s$, $N$ | standard deviation between runs, and their number | @sec:one-constant-from-many-runs |

Note that the $r$ of tied numbers is not a rate, as it is in Chapters 1 and 2.

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why do the last points of a decay shout in a line of logarithms? (@sec:what-a-logarithm-does)
2. What does a program do when it fits a curve, and what does it need from you? (@sec:fit-the-curve-itself)
3. Which law gets a better $r^2$ when the run is shorter? (@sec:what-is-left-over)
4. An end is too large. What happens to $k$, and why? (@sec:an-end-that-nobody-knows)
5. How long do you follow a decay when you do not know its end? (@sec:hon-how-long)
6. Three runs with 100 points each: how many independent tries do you have? (@sec:one-constant-from-many-runs)
