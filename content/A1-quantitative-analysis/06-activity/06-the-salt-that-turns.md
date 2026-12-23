---
title: The Salt That Turns
---

## The question {#sec:act-turns-question}

A rule is only as good as the solutions for which somebody has tested it. In this lab you test two rules with the numbers of other people. You need paper with squares, a pencil and a calculator. The question is: *up to which salt content may you trust each rule, if you can bear an error of 1, 5 or 20 percent?*

Write down a guess for each rule before you begin.

::: lab lab:act-salt-that-turns (The salt that turns) {kind=data data=hamer-wu-nacl}

These are 18 of the 30 values for table salt at 25 °C from the table of Hamer and Wu [@hamer1972]. The amounts are in mol for each kilogram of water. All thirty are in the data folder of this book.

| $m$ in mol/kg | $\gamma_\pm$ | $m$ in mol/kg | $\gamma_\pm$ | $m$ in mol/kg | $\gamma_\pm$ |
| --- | --- | --- | --- | --- | --- |
| 0.001 | 0.965 | 0.2 | 0.734 | 1.4 | 0.656 |
| 0.005 | 0.928 | 0.3 | 0.709 | 2.0 | 0.668 |
| 0.01 | 0.903 | 0.5 | 0.681 | 3.0 | 0.714 |
| 0.02 | 0.872 | 0.7 | 0.667 | 4.0 | 0.783 |
| 0.05 | 0.822 | 1.0 | 0.657 | 5.0 | 0.874 |
| 0.1 | 0.779 | 1.2 | 0.655 | 6.0 | 0.986 |

1. Make a table like @fig:act-lab-table. For each row compute $\sqrt m$, then $\gamma$ from the limiting law (@eq:act-limiting) and from the rule of Davies (@eq:act-davies). Take $I = m$.
2. Draw the measured values against $\sqrt m$. Why is the root a better axis than $m$? Lay the two rules on the points as lines.
3. Compute the error of each rule in percent: the rule minus the measured value, divided by the measured value.
4. Between which two rows does each error pass 1, 5 and 20 percent? Estimate the place between them.
5. Read the lowest point of the measured curve. How sure are you of its place on the axis, and how sure of its height?

:::

::: figure fig:act-lab-table {fig=a1-06-data-lab-table width=1}
The table to fill in, with two rows done.
:::

## Compare {#sec:act-turns-compare}

If you worked with care, you have these places, in mol/kg. The limiting law passes 1, 5 and 20 percent near 0.006, 0.04 and 0.21. Davies passes them near 0.15, 0.38 and 0.98. Your 1 percent may be another one. The table has three digits, and one unit in the last digit is already 0.15 percent. So the place where a slow curve passes 1 percent is known to about a tenth of itself. The 20 percent are easy.

The sign of the error is worth a look, too. The limiting law is always too low. Davies is too high from 0.1 on. If you had taken the mean of the two rules at 0.3 mol/kg, you would get 0.63 against 0.709. So a mean of two wrong rules is no better rule.

The lowest point is at 0.655, and you know this height to 0.001. But the place on the axis is soft: from 1.0 to 1.6 mol/kg the curve moves by only 0.003. A smooth curve through all points has its lowest place at 1.24. When a curve is flat, its height is easy to read, and its place is not.

And one fault is hidden in step 1. The rules speak of mol for each *litre*, and the table of mol for each *kilogram of water*. For thin solutions the two are nearly the same. In a strong brine they are not, because the salt takes up room of its own. This is no excuse for the rules: at 6 mol/kg the limiting law is wrong by 94 percent, and no change of the unit repairs that.

## Change one thing {#sec:act-turns-change}

The data folder has hydrochloric acid and potassium nitrate as well. Take potassium nitrate: 0.1 mol/kg 0.735, 0.5 mol/kg 0.546, 1.0 mol/kg 0.444, 2.0 mol/kg 0.332. Where is Davies wrong by 5 percent now? And does this curve have a lowest point? Before you compute, say which of the two rules will do better at 0.5 mol/kg.

For control: Davies passes 5 percent near 0.08 mol/kg already, and the curve only falls. At 0.5 mol/kg Davies is 34 percent too high, and the limiting law is 20 percent too low. So here the simpler rule comes nearer, by chance. A rule that is right by chance at one point is still no rule for this salt.
