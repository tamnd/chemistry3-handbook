---
title: Nine constants of 1899
---

Now do the work of @sec:hydrogen-iodide-again yourself, with the numbers of the paper. You need a pencil, a calculator and an hour. Everything here is arithmetic. The gases stay in the paper of 1899.

::: lab lab:top-bodenstein-counted (A top from nine numbers) {kind=data data=P4/hydrogen-iodide-1899}

The table has the constant $k$ for $\ce{2HI -> H2 + I2}$, as Bodenstein *measured* it [@bodenstein1899]. His unit of concentration is 1/22.414 mol/L and his unit of time is the minute. His constant counts the molecules of HI that are lost.

| $t$, °C | $T$, K | $k$, his unit | $1000/T$ |
| ---: | ---: | ---: | ---: |
| 508 | 781 | 0.1059 | 1.280 |
| 443 | 716 | 0.00670 | 1.397 |
| 427 | 700 | 0.00310 | 1.429 |
| 410 | 683 | 0.00137 | 1.464 |
| 393 | 666 | 0.000588 | 1.502 |
| 374 | 647 | 0.000230 | 1.546 |
| 356 | 629 | 0.0000809 | 1.590 |
| 302 | 575 | 0.00000326 | 1.739 |
| 283 | 556 | 0.000000942 | 1.799 |

1. *Guess first.* A stiff top of four atoms, or a loose one? Write down which factor $A$ you expect, compared with balls: the same, a tenth, or a thousandth.
2. *The unit.* Show that his number times $22.414/60$ is in L/(mol s), and that half of it counts turns of the equation. Do it for 700 K.
3. *Two points.* Take the rows 443 °C and 356 °C. Find the slope $E_\mathrm{a}$ and the factor $A$ from these two.
4. *All points.* Draw $\ln k_\mathrm{r}$ against $1000/T$ on the sheet of @fig:top-factor-sheet. Lay a ruler through the nine points. Read the slope and go on to $1000/T = 0$.
5. *Balls.* Compute @eq:top-hard-balls for $d$ = 0.30, 0.35 and 0.40 nm at 700 K, with $\mu = 63.96$ u. Do not forget the ½ and the $\mathrm{e}^{1/2}$.
6. *The ratio.* Divide. Then write one sentence that your numbers allow, and one that they do not.

:::

::: figure fig:top-factor-sheet {fig=p6-14-lab-factor-sheet width=1}
The sheet for the lab. To the right $1000/T$, from zero on. The nine points lie far away from the axis on which $A$ is read.
:::

Finish your own work before you read on.

## What a program found {#sec:top-lab-found}

No person has tried this lab. A program did the steps.

**The unit.** $0.00310\times22.414/60 = 1.158\times10^{-3}$ L/(mol s), and half of this is $5.79\times10^{-4}$.

**Two points.** The quotient of the constants is $0.00670/0.0000809 = 82.8$, and its logarithm is 4.417. The two values of $1000/T$ differ by 0.1932. So $E_\mathrm{a} = 8.3145\times4.417/(0.1932\times10^{-3}) = 190$ kJ/mol. This gives $A = 9.3\times10^{10}$ L/(mol s), twice the value of the full line. Another pair of rows, 427 °C and 302 °C, gives 184 kJ/mol.

**All points.** $E_\mathrm{a} = 185.7\pm1.8$ kJ/mol and $A = 4.4\times10^{10}$ L/(mol s), with a factor of 1.4 to each side. The points stray from the line by 10 %. The hottest one lies 19 % above it, and the coldest one 12 %. The points in the middle lie a little below. So the true curve may be bent, or the oven was not everywhere as hot as the thermometer. We cannot tell from nine numbers.

**Balls and ratio.**

| $d$, nm | $A_\text{balls}$, L/(mol s) | $A/A_\text{balls}$ |
| ---: | ---: | ---: |
| 0.30 | $6.8\times10^{10}$ | 0.65 |
| 0.35 | $9.2\times10^{10}$ | 0.48 |
| 0.40 | $1.20\times10^{11}$ | 0.37 |

**What the numbers allow.** "The top is not stiff: a stiff one would make $A$ a hundred times smaller." This stands for each $d$ in the table and for each pair of rows.

**What they do not allow.** "48 % of the touches have the right direction." The second digit is not known, and even the first one depends on a $d$ that we chose. Nor may you say which atoms leave first. A factor counts states. It does not draw them.

## One step more {#sec:top-lab-more}

The step from the points to the axis is long: from 1.28 to zero, while the points themselves cover only 0.52. This is the long lever of P4 (@sec:war-long-lever). Lay your ruler once a little steeper and once a little flatter, so that it still touches most of the points. By how much does $A$ move? Compare your answer with the factor of 1.4.
