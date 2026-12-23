---
title: Eight Pressures
---

**A lab on paper.** You need a pencil, a ruler and a pocket calculator with $\ln$. The pressures come from the tables of the WebBook, and a program took them from there [@nistvapour2026]. No person has done the lab yet.

## The question

One heat of vaporization is hidden in a table of pressures. You find it with a ruler on the paper of @fig:ice-lab-paper. Then you ask your line something that it cannot know.

Before you start, write down a guess. At 372 °C the straight line will be wrong by about ______ percent.

::: lab lab:ice-vapour-line (A heat from eight pressures) {kind=data data=P3/vapour-lines materials=none}

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $T$, K | 293.15 | 313.15 | 333.15 | 353.15 | 373.15 | 423.15 | 485.00 | 645.00 |
| $p^*$, bar | 0.02339 | 0.07385 | 0.19946 | 0.47414 | 1.0142 | 4.7616 | 19.792 | 215.15 |

::: figure fig:ice-lab-paper {fig=p3-09-lab-vapour-page width=1}
Paper for the plot. Upward: $\ln(p^*/\mathrm{bar})$. To the right: $1000\,\mathrm{K}/T$. The first point is in its place already.
:::

**Your work.**

1. Compute $1000\,\mathrm{K}/T$ and $\ln(p^*/\mathrm{bar})$ for each column. Draw the points into @fig:ice-lab-paper.
2. Lay the ruler through points 1 to 5 and draw the line. Take its slope from two places on the line that are far apart.
3. Turn the slope into $\Delta_\mathrm{vap}H$.
4. Make the line longer, to 645 K. Which pressure does it give there? By how many percent is it wrong?
5. Take the slope between neighbours: points 1 and 2, points 4 and 5, points 7 and 8. Which heat does each pair give?
6. The table of enthalpies has 43.8 kJ/mol at 30 °C, 41.1 at 90 °C, and values from 34 down to 6 between points 7 and 8. Which of your three values agree?

:::

## Compare

- **Step 1.** The upper row is 3.4112, 3.1934, 3.0017, 2.8317, 2.6799, 2.3632, 2.0619, 1.5504. The lower row is −3.755, −2.606, −1.612, −0.746, 0.014, 1.561, 2.985, 5.371.
- **Step 2.** From point 1 to point 5: $(0.014 + 3.755)/(2.6799 - 3.4112) = -5.154$. The axis has 1000 K in it, so the slope is −5154 K.
- **Step 3.** $5154 \times 8.314 = 42.9$ kJ/mol. This is a mean over 20 to 100 °C. A ruler gives you something between 42 and 44.
- **Step 4.** The line gives $\ln p = 0.014 + 5.154 \times (2.6799 - 1.5504) = 5.84$, so 342 bar. The table has 215 bar. The line is 59 percent too high. On the paper the gap is only half a unit, and it looks small.
- **Step 5.** 43.9, 41.7 and 38.8 kJ/mol.
- **Step 6.** The first two agree within 2 percent. The third one does not agree at all: the true heat there is far below 38.8.

The third value is not an error of yours. Near the critical point the vapour is dense, and the slope is $\Delta_\mathrm{vap}H/Z$ and not $\Delta_\mathrm{vap}H$ (@eq:ice-true-slope). The quotient stays near 39 while the heat falls to zero. So a slope from high pressures is not a heat. Below 1 bar $Z$ is larger than 0.98, and you may trust it.

## Change one thing

- Read each pressure in torr, and not in bar. 1 bar is 750.06 torr. What happens to the points, to the slope and to the heat?
- Someone uses $t$ in °C on the horizontal axis and draws $\ln p$ against $1/t$. What does the picture look like, and why is it nonsense near 0 °C?

The answers. All points go up by $\ln 750.06 = 6.62$, and the slope and the heat stay. In the second picture the points do not lie on a line. At 0 °C the value $1/t$ has no end, although nothing special happens to the water there.
