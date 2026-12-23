---
title: A curve from three numbers
---

**A lab on paper.** You need two tables, a calculator or a spreadsheet, and paper with powers of ten on both axes. The first table is short. It has two limits and one factor.

## The question

A group of experts put many measurements of one step into three numbers. What do the three numbers say about the curve in the middle? And can this curve explain a flask of 1930, in which nobody could see the step itself?

::: lab lab:alo-fall-off (Fall-off of N2O5, on paper) {kind=data data=fall-off-2004}

Do not make this substance. It is a strong oxidizer, and the brown gas that comes out of it damages the lungs. All the work here is with numbers.

**Table 1.** The opening $\ce{N2O5 + M -> NO2 + NO3 + M}$ with nitrogen as M, at 25 °C. Computed from the parameters of [@atkinson2004, page 1591].

| $k_0$ | $k_\infty$ | $F_\mathrm{c}$ |
| --- | --- | --- |
| $\qty{75.9}{L/(mol s)}$ | $\qty{0.0703}{1/s}$ | 0.35 |

These are *recommended* numbers and not raw ones. The group looked at the measurements of others, chose, and drew a curve of the form of @eq:alo-broad through them. It gives $k_0$ an uncertainty of ± 0.2 and $k_\infty$ one of ± 0.3, as logarithms to the base of ten.

**Table 2.** The *whole* decay of $\ce{N2O5}$ in the flask of 1930 at 40 °C [@ramsperger1930]. The pressure is the one at the start. The share is the constant divided by its value in dense gas, as the authors print it. The last column is their mean deviation, also as a share. The runs are in the order of the pressure.

| run | pressure, Pa | share | deviation |
| --- | --- | --- | --- |
| 1 | 6.27 | 0.947 | 0.17 |
| 2 | 5.75 | 0.973 | 0.05 |
| 3 | 1.89 | 0.871 | 0.09 |
| 4 | 1.29 | 0.875 | 0.09 |
| 5 | 1.13 | 0.682 | 0.07 |
| 6 | 0.97 | 0.606 | 0.04 |
| 7 | 0.75 | 0.708 | 0.09 |

**Your work.**

1. **Guess first.** Over which range of pressures does the opening go from 10 to 90 percent of its limit? Write down two pressures.
2. **The simple law.** Compute $[\mathrm{M}]$, $x = k_0[\mathrm{M}]/k_\infty$ and $x/(1+x)$ at 10, 100, 300, $10^3$, $3 \times 10^3$, $10^4$, $3 \times 10^4$ and $10^5$ Pa.
3. **The factor.** Compute $F$ at the same pressures with @eq:alo-broad, and then $k/k_\infty$. Draw both curves on @fig:alo-data-lab-falloff.
4. **Read.** Find the pressure of one half on each curve. Find the pressures of 10 and of 90 percent.
5. **The flask.** At 40 °C take $k_0 = \qty{386}{L/(mol s)}$ and $k_\infty = \qty{0.434}{1/s}$ for the opening in nitrogen, and 63 minutes for the wait of the whole in dense gas. Compute the share for the seven runs with @eq:alo-waits-again. Then multiply $k_0$ by a factor $\beta$ for the better partner. Which $\beta$ is best?

:::

::: figure fig:alo-data-lab-falloff {fig=p4-09-data-lab-falloff width=1}
A sheet for your two curves. The value of the simple law at 1000 Pa is drawn. Put in the others.
:::

## Compare

Do your own work first. These are our numbers. The number $N$ of @eq:alo-broad is $0.75 + 1.27 \times 0.456 = 1.33$.

| pressure, Pa | $x$ | simple law | $F$ | $k/k_\infty$ |
| --- | --- | --- | --- | --- |
| $10^5$ | 43.6 | 0.978 | 0.66 | 0.645 |
| $3 \times 10^4$ | 13.1 | 0.929 | 0.54 | 0.502 |
| $10^4$ | 4.35 | 0.813 | 0.43 | 0.347 |
| $3 \times 10^3$ | 1.31 | 0.566 | 0.35 | 0.200 |
| $10^3$ | 0.435 | 0.303 | 0.38 | 0.114 |
| 300 | 0.131 | 0.116 | 0.48 | 0.056 |
| 100 | 0.0435 | 0.042 | 0.60 | 0.025 |
| 10 | 0.00435 | 0.0043 | 0.78 | 0.0034 |

- **One half:** at $2.3 \times 10^3$ Pa for the simple law, and at $3.0 \times 10^4$ Pa for the recommended curve.
- **From 10 to 90 percent:** the simple law needs a factor of 81 in pressure, from 260 Pa to $2.1 \times 10^4$ Pa. The recommended curve goes from 780 Pa to about $2 \times 10^7$ Pa. That is a factor of nearly 30,000. Did you guess so much?
- **The flask:** with $\beta = 1$ the shares are 0.74, 0.72, 0.48, 0.39, 0.36, 0.32 and 0.27, all too low. With $\beta = 5$ they are 0.93, 0.92, 0.81, 0.75, 0.72, 0.69 and 0.64. The typical distance from the runs is then 0.08, about as large as the scatter of the runs. With 6 or 7 it is 0.07, and with 4 it is 0.10. So 5 to 7 fits, and 4 is not far away.

::: pitfall pit:alo-limit-from-the-air (A limit that nobody has seen)
At the pressure of the air this step is at 65 percent of its limit, and 90 percent needs 200 times the pressure of the air. So $k_\infty$ was not read off in a dense gas. It comes from a curve that was drawn on, with a theory that says how the curve goes. The uncertainty says it: ± 0.3 in the logarithm is a factor of two. When you see a limit in a table, ask how near anybody has been.
:::

**What the data rule out.** Table 2 rules out that the whole decay falls together with its first step. If it did, the share would be below 0.01 in all seven runs. It also rules out $\ce{N2O5}$ as a partner no better than nitrogen, *if* the mechanism with its three steps is right and the walls did nothing.

**What they cannot tell.** Table 1 cannot test the law of Lindemann, because it is already a curve and not a measurement. Table 2 cannot tell a good partner from a helpful wall. The authors tried a flask with more glass in it, and the gas fell apart faster there. So a part of our $\beta$ may be glass.
