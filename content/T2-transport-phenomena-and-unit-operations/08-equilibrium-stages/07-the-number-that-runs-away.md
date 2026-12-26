---
title: The number that runs away
---

This chapter lives on one number, $\alpha$. How well can you get it from a measurement? And when is one number not enough?

**Not yet tested by a person.** We have done the sums, but no reader has gone through the page for us yet.

::: lab lab:eqs-zawidzki (Three tables of 1900) {kind=data data=zawidzki-1900}

You need a calculator or a table program, and about 45 minutes. Nobody repeats these measurements at home, because the liquids are harmful.

**The numbers.** Volume T1 drew the lens of this work (@lab:fls-lens-of-1900). Here you ask it for $\alpha$. Jan von Zawidzki measured liquid and vapour in balance at one temperature [@zawidzki1900]. A is the substance that he put first. The whole tables are in the data of this book under the names `table-30` and `table-28`.

*Dibromopropane (A) and dibromoethane (B) at 85.05 °C. Pure A has 127.2 mmHg, pure B 172.6 mmHg.*

| $x_\mathrm{A}$, percent | $y_\mathrm{A}$, percent |
| ---: | ---: |
| 2.02 | 1.85 |
| 14.75 | 12.09 |
| 29.16 | 23.50 |
| 41.80 | 34.51 |
| 52.63 | 45.28 |
| 62.03 | 55.35 |
| 80.05 | 74.94 |
| 91.48 | 89.50 |
| 96.41 | 96.41 |
| 98.24 | 99.39 |

*Carbon disulfide (A) and acetone (B) at 35.17 °C.*

| $x_\mathrm{A}$, percent | $y_\mathrm{A}$, percent |
| ---: | ---: |
| 6.24 | 25.06 |
| 20.85 | 50.05 |
| 35.02 | 57.59 |
| 49.33 | 62.42 |
| 61.24 | 65.29 |
| 72.20 | 68.27 |
| 82.80 | 72.07 |
| 96.92 | 89.02 |

**Part 1. The twins.**

1. In the first table A is the *less* volatile one. So compute $\alpha$ of B against A for each row: the ratio B to A in the vapour, divided by the same ratio in the liquid.
2. What should come out if Raoult's law holds? Use the two pure pressures.
3. Now let $y_\mathrm{A}$ be wrong by 0.2 percent, up and down. Do the sum again for the rows with 2.02, 52.63 and 98.24 percent. What has become of $\alpha$ in each of them?
4. Which rows would you use for a mean, and which rows not? Say why before you compute it.

**Part 2. The strangers.**

5. Compute $\alpha$ of A against B for the second table. Between which two rows does it go through 1?
6. You start with a liquid with 35 percent of A and boil it again and again, each time from the first trace. Where does the staircase end?
7. You start with 97 percent of A. Which of the two is now the more volatile one?

:::

## What we found {#sec:eqs-zaw-answers}

Cover this part until you have your own numbers.

*Part 1.* The rows give 1.09, 1.26, 1.34, 1.36, 1.34, 1.32, 1.34, 1.26, 1.00 and 0.34. The pure pressures say $172.6/127.2 = 1.36$. So the middle of the table agrees with Raoult's law, and the ends run away.

An error of 0.2 percent in $y$ moves the middle row from 1.34 to 1.33 or 1.35. It moves the first row from 1.09 to 0.99 or 1.23. It moves the last row from 0.34 to 0.23 or 0.46. The reason is the division: near the end you divide by $1 - y$, which is only 0.006 there.

*But look again at the last row.* Even with this error it does not come near 1.36. For that $y$ would have to be 97.6 in place of 99.4 percent. So something else is wrong in this row, or in the way the smallest shares were found. We do not know what. An honest table keeps such a row, and an honest reader leaves it out of the mean and says so.

*Part 2.* The rows give 5.03, 3.80, 2.52, 1.71, 1.19, 0.83, 0.54 and 0.26. Between 61 and 72 percent the number goes through 1. The full table puts the place near 66 percent. There vapour and liquid are the same (@sec:mix-azeotrope). A staircase from 35 percent climbs to this place and ends there. Above it acetone is the more volatile one. So a chain that starts at 97 percent of carbon disulfide gives a vapour with *less* of it, and it goes to the same place from the other side.

One sentence to keep: **ask for $\alpha$ in the middle of the table, and ask whether it is one number at all.**

::: check chk:the-number-that-runs-away
1. Why does the same error in $y$ do so little in the middle and so much at the end?
2. A list gives one single $\alpha$ for carbon disulfide and acetone. Would you use it for a column?
:::
