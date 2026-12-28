---
title: Summary
---

One molecule has many valleys, and a measured number is a mean over them. @fig:cnf-summary has the four steps of the work.

::: figure fig:cnf-summary {fig=q2-07-summary-funnel width=1}
Count, search, sort, weigh: from a formula to a number that can be compared with a measurement.
:::

- *Count.* A chain with $n$ bonds that turn has at most $3^n$ shapes (@law:cnf-count). Pentane has nine choices and four different shapes, and one of them has a bump.
- *One start, one valley.* An optimizer goes downhill from its start. One hundred starts of alanine ended in six valleys, and the best two of the force field were not among them (@sec:cnf-one-start).
- *Search.* By rule nothing on your list is forgotten, but the number explodes. By chance you can stop at any time, and you can say how probable it is that a shape was missed (@law:cnf-missed). Use two ways that differ.
- *Sort.* First a cheap method, then a good one. The window must be wider than the error of the cheap method. What it throws away never comes back (@sec:cnf-funnel).
- *Weigh.* The share of a shape has its number of copies and its Gibbs energy (@law:cnf-share). Butane with 2.76 kJ/mol is 60 percent anti at 298 K.
- *An error of 1 kJ/mol* moves this share by about 10 of 100. Two shapes that differ by less than the error of the method have no known order (@sec:cnf-one-kilojoule).
- *The mixture* lies lower in Gibbs energy than its best shape, by 1.25 kJ/mol for butane. The reason is the entropy of the shapes (@def:cnf-entropy).
- *Alanine.* Twelve valleys were computed, and two shapes were seen. Four are too high. Six slide over low passes into the two that are left (@sec:cnf-went).

## The formulas and their limits

| Formula | Number | It holds when |
| --- | --- | --- |
| $N = 3^n$ | @eq:cnf-count | an upper limit for bonds with three valleys each |
| $P = (1 - p)^n$ | @eq:cnf-missed | tries that do not depend on each other |
| $w_i = g_i\,\mathrm e^{-G_i/RT}/Z$ | @eq:cnf-share | equilibrium at one temperature |
| $G = -RT\ln Z$ | @eq:cnf-mixture | the same |
| $\langle A\rangle = \sum_i w_iA_i$ | @eq:cnf-mean | the shapes change faster than you measure |

Here $Z = \sum_j g_j\,\mathrm e^{-G_j/RT}$.
