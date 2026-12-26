---
title: A Hill by Hand
---

**Not yet tested by a person.** We planned this lab on paper. All numbers in it are computed, and no reader has done it for us yet.

## The question

A formula for a crowd is easy to believe and hard to feel. So make the crowd yourself. In which turning state are most of the carbon monoxide molecules at 100 K? That is −173 °C.

Write two predictions before you start. The top of the hill lies at $J$ = ______. In the lowest state, $J$ = 0, are ______ percent of the molecules.

::: lab lab:rgd-hill-by-hand (Fourteen rows and a hill) {kind=activity materials=none}

You need a pencil, squared paper and a calculator with the key $\mathrm{e}^x$. The work takes about 40 minutes. It is work with numbers only, and the poisonous gas has no part in it. @fig:rgd-lab-table is the table with its first two rows.

::: figure fig:rgd-lab-table {fig=p5-03-lab-table-of-the-crowd width=1}
The table of the lab. Two rows are filled in, and twelve wait for you.
:::

1. **Copy the table.** It has 14 rows, for $J$ = 0 to 13.
2. **Directions.** Write $2J + 1$ into the second column.
3. **Height.** Write $J(J+1)$ into the third column.
4. **Energy factor.** Compute $\mathrm{e}^{-0.02766\,J(J+1)}$. The number in it is 2.766 K divided by 100 K. Keep three digits.
5. **Crowd.** Multiply the second column by the fourth.
6. **All together.** Add up the fifth column. This is the sum over states.
7. **Percent.** Divide each number of the fifth column by the sum.
8. **The hill.** Draw the percent against $J$, one bar for each row.
9. **A warmer gas.** Now draw with a dashed line, *without* a new table, what you expect at 200 K. Then compute only three points of it: $J$ = 0, the top that you expect, and $J$ = 13.

:::

## Compare

Do your own work first. @fig:rgd-lab-hill shows our hill.

::: figure fig:rgd-lab-hill {fig=p5-03-lab-hill-by-hand width=1}
The hill of the table at 100 K, and the points at 200 K as rings. All are computed.
:::

| $J$ | Crowd, 100 K | Percent | $J$ | Crowd, 100 K | Percent |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1.000 | 2.8 | 7 | 3.187 | 8.8 |
| 1 | 2.839 | 7.8 | 8 | 2.320 | 6.4 |
| 2 | 4.235 | 11.7 | 9 | 1.576 | 4.3 |
| 3 | 5.023 | 13.8 | 10 | 1.002 | 2.8 |
| 4 | 5.176 | 14.2 | 11 | 0.597 | 1.6 |
| 5 | 4.798 | 13.2 | 12 | 0.334 | 0.9 |
| 6 | 4.068 | 11.2 | 13 | 0.176 | 0.5 |

The 14 numbers add up to 36.3, and the sum over all levels is 36.5. So your table has caught 99.6 percent of the molecules. The percents above are divided by the sum of the table, as yours are. With the full sum, some of them are smaller by 0.1.

*The top* is at $J$ = 4. Our forecast before the sum was "4 or lower", and @eq:rgd-top-of-crowd gives 3.75.

*At 200 K* the sum over states is 72.6, twice as large. The lowest state has 1.4 percent, half as much as before. The top lies at $J$ = 5 or 6, where two bars are equal with 10.0 percent. At $J$ = 13 there are 3.0 percent, six times as many as at 100 K.

**What the numbers say.** When a gas gets warmer, its molecules spread over more states. Each state near the bottom loses molecules, and those far up win. The top moves slowly, but the far foot of the hill rises fast. So a line from high $J$ is the best thermometer.

**If your numbers differ.** If each percent is wrong by the same factor, the sum is wrong. If only high rows are wrong, look at the exponent: it needs $J(J+1)$ and not $J^2$. If your percents do not fall at the end, you have forgotten the minus sign.

**Change one thing.** Do rows 0 to 5 for hydrogen chloride at 298 K. Its number in the exponent is $15.02/298 = 0.0504$. Which $J$ leads? (@exr:rgd-hill-of-hcl)
