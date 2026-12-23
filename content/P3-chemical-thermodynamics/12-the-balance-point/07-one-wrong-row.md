---
title: One wrong row
---

**A lab on paper.** You need the two tables below and a calculator, or better a spreadsheet. A program took the newer numbers from the text files of the JANAF tables. The numbers of 1945 were typed twice from the picture of the page, both times by a program. No person has compared them with the paper yet.

## The question

Two groups computed one constant with 53 years between them. Do they agree? You have read our answer in @sec:ext-two-tables. Here you get the numbers behind it, and you can go further than we did there. The paper of 1945 has *two* misprints that touch this reaction. How do you find a misprint in a column of numbers that you cannot measure again?

::: lab lab:ext-water-gas (Two tables and two slips) {kind=data data=water-gas}

The reaction is $\ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}$. The first three columns have $\Delta_\mathrm{f}G^\circ$ in kJ/mol [@janaf1998]. The last column has the constant as Table 11 of the older paper prints it [@wagman1945]. Its first row belongs to 298.16 K, and you need not mind.

| $T$ in K | $\ce{CO}$ | $\ce{H2O}$ | $\ce{CO2}$ | $K$ of 1945 |
| ------ | -------- | -------- | -------- | -------- |
| 298.15 | −137.163 | −228.582 | −394.389 | 9.926 × 10⁴ |
| 400 | −146.338 | −223.901 | −394.675 | 1479 |
| 500 | −155.414 | −219.051 | −394.939 | 126.0 |
| 600 | −164.486 | −214.007 | −395.182 | 27.08 |
| 800 | −182.497 | −203.496 | −395.586 | 4.038 |
| 1000 | −200.275 | −192.590 | −395.886 | 1.374 |
| 1200 | −217.819 | −181.425 | −396.098 | 0.6966 |
| 1400 | −235.149 | −170.089 | −396.240 | 0.4406 |

1. **The newer constant.** Compute $\Delta G^\circ$ and $K$ for the eight rows, with $R = \qty{8.3145}{J/(K mol)}$. @fig:ext-lab-water-gas-rows has one row as a model.
2. **Where is $K$ equal to 1?** Your $\Delta G^\circ$ changes its sign between two rows. Find the temperature with a straight line between them.
3. **Look first.** Plot $\log_{10}K$ of both tables against $T$ in one picture. Can you see a difference?
4. **Now the ratio.** Divide the newer $K$ by the older one, row by row, and plot this. Which row does not fit?
5. **Another witness.** Table 8 of the same paper has the logarithms of the constants of formation. Compute $\log_{10}K$ of the reaction from it for each row, and compare with the logarithm of the last column above.

| $T$ in K | $\ce{H2O}$ | $\ce{CO}$ | $\ce{CO2}$ |
| ------ | -------- | -------- | -------- |
| 400 | 29.23972 | 19.12672 | 51.53648 |
| 500 | 22.88551 | 16.25283 | 41.25820 |
| 600 | 18.63228 | 14.33621 | 34.40107 |
| 800 | 13.22846 | 11.93193 | 25.82664 |
| 1000 | 10.06104 | 10.47772 | 20.67675 |

6. **The judge.** In two rows the witnesses disagree. For each of the two, say which table has the slip. You have a third witness: the JANAF tables have $\log_{10}K_\mathrm{f}$ of steam as 22.884 at 500 K and as 13.287 at 800 K.
:::

::: figure fig:ext-lab-water-gas-rows {fig=p3-12-lab-water-gas-rows width=1}
One row of the lab, 600 K, from the three numbers of the tables to the constant and the ratio.
:::

## Compare

Do your own work first.

| $T$ in K | $\Delta G^\circ$, kJ/mol | $K$ | ratio | $\log_{10}K$ from Table 8 | $\log_{10}K$ of the last column |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 298.15 | −28.644 | 1.043 × 10⁵ | 1.051 | | |
| 400 | −24.436 | 1552 | 1.049 | 3.1700 | 3.1700 |
| 500 | −20.474 | 137.7 | 1.093 | 2.1199 | 2.1004 |
| 600 | −16.689 | 28.37 | 1.048 | 1.4326 | 1.4326 |
| 800 | −9.593 | 4.230 | 1.048 | 0.6662 | 0.6062 |
| 1000 | −3.021 | 1.438 | 1.047 | 0.1380 | 0.1380 |
| 1200 | +3.146 | 0.7296 | 1.047 | | |
| 1400 | +8.998 | 0.4616 | 1.048 | | |

**$K = 1$.** Between 1000 and 1200 K the straight line gives $1000 + 200 \times 3.021/6.167 = \qty{1098}{K}$. With the row for 1100 K, which has +0.107 kJ/mol, you get 1097 K.

**Look first.** In the plot of $\log_{10}K$ the two curves lie on each other. A difference of 5 percent is 0.02 in the logarithm, on an axis that runs over 5. Nobody sees it, and nobody sees the odd row either. The ratio shows both at once.

**The judge.** At 500 K the older ratio is off, and Table 8 fits both the neighbours and the newer value for steam. So the slip is in Table 11. At 800 K it is the other way round. The ratio there is 1.048 like all others, so Table 11 is right, and 13.22846 in Table 8 should be 13.28846, a 2 in the place of an 8. The paper confirms this itself. A few lines lower it prints the constant for steam at 800 K as $1.943 \times 10^{13}$, and the logarithm of that is 13.2885.

**What did the check cost?** Nothing but a second form of the same numbers. A table that prints its results twice, in two ways, gives you a tool to find its slips. We know of no correction by the authors, and these two readings are ours.

## Change one thing

- The new and the old logarithms for one substance can be compared too. Take $\ce{CO}$: the JANAF tables have 19.110 at 400 K, 14.320 at 600 K and 10.461 at 1000 K. By how much do they differ from Table 8, and does the difference depend on the temperature?
- Give each $\Delta G^\circ$ of your table an error of 0.22 kJ/mol. At which temperatures does the older constant lie outside the error?

**Our answers.** The older logarithms for $\ce{CO}$ are larger by 0.017, 0.016 and 0.017, so the difference does not change with the temperature. (The older paper has its gases at 1 atm and not at 1 bar, and this makes its numbers for $\ce{CO}$ smaller by 0.003. At the same pressure the difference is 0.020.) The error of 0.22 kJ/mol is a factor of 1.09 at 298 K, 1.045 at 600 K and 1.027 at 1000 K. The ratio is close to 1.05 everywhere. So the older constant lies inside the error at 298, 400 and 500 K, if you take the repaired 131.8. From 600 K on it lies outside.
