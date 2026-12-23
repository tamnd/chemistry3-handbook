---
title: Summary
---

Two masses were known to 0.002 and 0.02 percent, and their difference only to 5. You know now that no instrument did this. The grams stayed, and the number under them became 200 times smaller. You also know the way out: do not measure two large things when you want the small gap between them.

- *Two moneys.* In a sum and in a difference you pay in units, and in a product and a quotient in percent. The squares add in both (@law:prp-squares). A power multiplies the percent.
- *One step.* For any other formula, move one input by its uncertainty, and look how far the result moves, as in @eq:prp-step. A sheet with one column for each input does all of it.
- *One cause, one cell.* The squares need separate causes. What two inputs share gets a cell of its own. In a sum it hurts more than you think, and in a difference it can disappear.
- *Four sentences to doubt.* "The percent stay", "a division cancels", "three readings are three doubts" and "adding all is safe" each hold in one case only.
- *A bent curve.* If a step up and a step down differ much, give both ends. If several inputs matter, let a crowd of ten thousand go through the formula.

@fig:prp-summary-map has the questions in the order in which they come up at the desk.

::: figure fig:prp-summary-map {fig=f3-06-summary-map width=1}
From a budget to the uncertainty of the result, with an example of this chapter for each stop.
:::

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $u(x \pm y)^2 = u(x)^2 + u(y)^2$ | @eq:prp-squares | the causes are separate; for any shape of the doubt |
| $\left(\frac{u(z)}{z}\right)^2 = \left(\frac{u(x)}{x}\right)^2 + \left(\frac{u(y)}{y}\right)^2$ | @eq:prp-relative | $z$ is $xy$ or $x/y$, the causes are separate, and the percent are small |
| $\frac{u(d^n)}{d^n} = \lvert n\rvert\,\frac{u(d)}{d}$ | @eq:prp-power | the percent are small; $n$ may be a fraction |
| $u^2 = (c_1 u_1)^2 + (c_2 u_2)^2 + \dots$ | @eq:prp-general | the curve is nearly straight over each step, and the causes are separate |
| $c_1 u_1 = f(x_1 + u_1, \dots) - f(x_1, \dots)$ | @eq:prp-step | the step down has nearly the same size |
| $u(x + y) = 2u(x)$, $u(x - y) = 0$ | @eq:prp-shared | one error is in both inputs, with the same size and sign |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $u(x)$ | standard uncertainty of $x$, same unit as $x$ | @sec:prp-four-boxes |
| $u(x)/x$ | relative uncertainty, no unit, often in percent | @sec:prp-relative |
| $e_x$ | the error of $x$, which nobody knows | @sec:prp-four-boxes |
| $c_1$ | slope of the result against the first input, unit of the result divided by that of the input | @sec:prp-one-at-a-time |
| $X$ | share of the molecules that are argon, no unit | @sec:prp-argon |
| $E_\mathrm{a}$ | energy in the exponent of a rate, kJ/mol | @sec:prp-arrhenius |
| $q$ | factor of a scale, near 1, no unit | @sec:prp-one-cell |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Why does a minus sign not make the doubt smaller? (@sec:prp-four-boxes)
2. How does a chemist measure a small difference well? (@sec:prp-measure-the-gap)
3. Why has the volume of a ball 3 percent and not 1.7, if its diameter has 1? (@sec:prp-powers)
4. What do you write into each column of the sheet? (@sec:prp-sheet)
5. Which three questions find a shared cause? (@sec:prp-one-cell)
6. When do you write two ends and no ±? (@sec:prp-bend)
