---
title: Summary
---

You began with an atom about which nothing can be foretold, and you ended with a clock that no fire disturbs. One sentence led from the first to the second: *each atom has the same chance in each second.*

::: figure fig:clk-summary {fig=p10-03-summary-one-chance width=1}
From one chance to a chain. Each step to the right uses the step before it and nothing new.
:::

- *One atom* has a chance and no age. Which atom goes next has no answer, and how many go has a good one (@sec:clk-random-or-not).
- *Many atoms* follow $N = N_0\,\mathrm{e}^{-\lambda t}$, in the mean (@law:clk-exponential).
- *Three times for one constant.* The half-life is $0.693/\lambda$, the mean life is $1/\lambda$, and on an axis with equal factors the constant is the slope (@sec:clk-half-again, @sec:clk-mean-life, @sec:clk-log-axis).
- *Activity* is $\lambda N$. Gram for gram, the short-lived nuclide has the most (@sec:clk-grams).
- *Two ways out* have two shares and one half-life. Of a hundred decays of potassium-40, 89 give calcium and 11 give argon (@sec:clk-potassium).
- *A daughter* rises and falls. At her top she is exactly as active as her mother (@sec:clk-top).
- *In the end* the slowest nuclide sets the pace (@sec:clk-pace).
- *A long chain keeps step* when its mother hardly changes: the same activity on each stair, and numbers of atoms that differ by powers of ten (@def:clk-secular-equilibrium). Radon is there to 99 percent after 25 days (@ex:clk-radon).
- *Nobody can hurry it.* The change that you saw here is 0.8 percent, for beryllium-7 and its own electrons (@sec:clk-beryllium).

## The formulas and their limits

| Formula | Where | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $N = N_0\,\mathrm{e}^{-\lambda t}$ | @eq:clk-exponential | one nuclide, nothing is added, and there are many atoms or one speaks of the mean |
| $t_{1/2} = \ln 2/\lambda$ | @eq:clk-half-life | always, for one nuclide |
| $\mathcal{A} = \lambda N$ | @eq:clk-activity | always, in the mean. For a mixture the activities add up |
| $\mathcal{A} = \ln 2\; m N_\mathrm{A}/(t_{1/2} M)$ | @eq:clk-grams | the mass is that of the nuclide itself, not of a salt or a rock |
| $N_2 = N_1(0)\,\frac{\lambda_1}{\lambda_2-\lambda_1}(\mathrm{e}^{-\lambda_1 t}-\mathrm{e}^{-\lambda_2 t})$ | @eq:clk-daughter | no daughter at the start, and the two constants are different |
| $\mathcal{A}_2 = \mathcal{A}_1(1-\mathrm{e}^{-\lambda_2 t})$ | @eq:clk-grows-in | the mother hardly changes in the time $t$ |

## What goes wrong, and what helps

| The slip | What helps |
| ------------------------------ | -------------------------------------------- |
| To mix up half-life and mean life | 50 percent are left after the first, 37 after the second |
| To take the mass of the salt for that of the nuclide | Go from grams to atoms in two written steps |
| To leave years in a formula for becquerels | Turn each half-life into seconds first |
| To read one half-life from a bent line | Begin at the end, subtract, and look again |
| To take equal activities for equal numbers | Multiply by the mean life |
| To think that the top of a daughter is where mother and daughter are equally *many* | Compare the streams, not the crowds |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $N$, $N_0$ | number of atoms, now and at the start | @law:clk-exponential |
| $\lambda$ | decay constant, 1/s | @def:clk-decay-constant |
| $t_{1/2}$ | half-life, s or any unit of time | @eq:clk-half-life |
| $\tau$ | mean life, $1/\lambda$ | @eq:clk-mean-life |
| $\mathcal{A}$ | activity of a sample, Bq | @def:clk-activity |
| $b_i$ | branching ratio of the way $i$ | @def:clk-branching |
| $N_1$, $N_2$ | number of mothers, number of daughters | @eq:clk-two-rules |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section behind it.

1. What does an atom that has waited for ten half-lives have in common with a new one? See @sec:clk-no-memory.
2. How do you get from a chance for one second to a half-life? See @sec:clk-half-again.
3. Two samples have the same activity, and one has a hundred times as many atoms. What do you know about the half-lives? See @sec:clk-few-or-many.
4. What is equal at the top of the daughter's curve? See @sec:clk-top.
5. After how long does a daughter keep step with a mother that hardly changes? See @sec:clk-how-long.
6. Why is beryllium-7 the nuclide on which chemistry can be seen? See @sec:clk-beryllium.
