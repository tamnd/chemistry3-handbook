---
title: A row of argon
---

In Section 4 a program found the three numbers of argon. Now you find them, with a pocket calculator and some patience.

::: lab lab:vir-argon-row (Three numbers from nine) {kind=data data=P6/argon-second-virial}

All the work is with numbers. The nine values are ours. We took the volume of argon at five low pressures from the tables of [@nistgas2026] and went to zero pressure with a straight line. The volumes themselves come from an equation that was fitted to the measurements of many laboratories. So these are measured values, smoothed.

| $T$ in K | 100 | 150 | 200 | 273.15 | 300 | 400 | 500 | 600 | 700 |
| ------------- | -----: | ----: | ----: | -----: | ----: | ---: | ---: | ---: | ---: |
| $B(T)$ in cm³/mol | −182.7 | −86.3 | −48.0 | −21.2 | −15.2 | −0.8 | 7.0 | 11.9 | 15.1 |

1. *The hot end.* Use only 600 and 700 K, and the line of van der Waals, $B(T) = b - c/T$. Two points give two equations. Find $c$ and $b$.
2. *The zero.* Where does the sign change? Take 400 and 500 K and a straight line against $1/T$. This is your Boyle temperature.
3. *The cold end.* Write $s$ for $\lambda^3 - 1$. At 100 K the well says $s\,(\mathrm{e}^{\varepsilon/(kT)} - 1) = 1 - B/b$. At the Boyle temperature the same product is 1. Divide the first by the second. Now $s$ is gone, and only the depth is left.
4. Try 90, 100 and 110 K for $\varepsilon/k$. Which one is nearest? Then go in smaller steps.
5. Find $s$ from the zero, then $\lambda$, and $d$ from $b$.
6. *The test.* You have used five of the nine values. Compute $B(T)$ at 150, 200, 273.15 and 300 K, and compare.
7. Compare your three numbers with those of Section 4. Why are they different, though both fit?

:::

Finish your own work before you read on.

| Step | Result |
| :-------------------------------------------- | -----------: |
| $c$ | 13,440 K cm³/mol |
| $b$ | 34.3 cm³/mol |
| Boyle temperature | 408 K |
| the quotient of step 3 | 6.33 |
| $\varepsilon/k$ | 105 K |
| $\lambda$ | 1.64 |
| $d$ | 0.301 nm |

Table: The three numbers by hand.

**The test.** The four values are −84.2, −46.4, −20.5 and −14.7. The largest miss is 2.1. You have not used them, so this is a test and no circle. But it is a test of the *form*. A valley with straight walls can carry the row of argon from 100 to 700 K.

**The difference.** Your valley is deeper and narrower than the one of Section 4. You have seen why this can be (@ex:vir-two-wells-one-fit). The line of van der Waals in step 1 is not yet right at 600 K, so $b$ comes out a little too small. The other two numbers bend to make up for it.

## Leave one out {#sec:vir-leave-one-out}

Let somebody change one of the nine values by 10 cm³/mol, and not tell you which. Can you find it? Plot the row against $1/T$. The points lie on a smooth curve, and the wrong one stands beside it. @exr:vir-wrong-point has such a row.
