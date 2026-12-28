---
title: Ten Columns and a Sixth Root
---

Two real spectra, ten columns, and a sum that a program did before you. You need a pencil and a pocket calculator with a root key, or a lot of patience.

## The question {#sec:rul-columns-question}

*How good is a Förster distance that somebody has computed by hand?*

The giver is mTurquoise2, and the taker is mVenus. The numbers are the heights of the open curves at every fifteenth nanometre [@fpbasespectra2026]. $F$ is the glow of the giver with its top at one. $a$ is the band of the taker with its top at one. The last row saves you the fourth power: it is $(\lambda/100\ \mathrm{nm})^4$.

| $\lambda$ in nm | 435 | 450 | 465 | 480 | 495 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $F$ | 0.00 | 0.04 | 0.63 | 0.92 | 0.76 |
| $a$ | 0.03 | 0.05 | 0.12 | 0.29 | 0.40 |
| $(\lambda/100)^4$ | 358 | 410 | 468 | 531 | 600 |

Table: The two proteins, first half.

| $\lambda$ in nm | 510 | 525 | 540 | 555 | 570 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $F$ | 0.70 | 0.42 | 0.29 | 0.19 | 0.11 |
| $a$ | 0.86 | 0.48 | 0.03 | 0.00 | 0.00 |
| $(\lambda/100)^4$ | 677 | 760 | 850 | 949 | 1056 |

Table: The two proteins, second half.

No person has done this lab with the chapter in hand yet. A program has gone through all the steps.

::: lab lab:rul-overlap-by-hand (The overlap by hand) {kind=data data=glowing-spectra}

1. *Guess.* Look at the two rows $F$ and $a$. Which column will give the most to the overlap? Write it down.
2. *Multiply.* In each column compute $F \times a \times (\lambda/100)^4$. Three figures are enough.
3. *Add.* Add the ten products. Add also the ten numbers $F$. Divide the first sum by the second.
4. *Units.* Multiply with the coefficient of the taker, 104,000 L/(mol cm), and with $10^8$, because $(100\ \mathrm{nm})^4 = 10^8\ \mathrm{nm^4}$. This is $J_\mathrm{ov}$.
5. *Root.* Put it into @eq:rul-r0 with $\kappa^2 = 2/3$, $\Phi_\mathrm{f} = 0.93$ and $n = 1.33$. The product of the three factors in front of $J_\mathrm{ov}$ is 0.198. Take the sixth root, for example as the cube root of the square root.
6. *Spoil it.* Make $J_\mathrm{ov}$ larger by a tenth, and compute $R_0$ once more.

:::

## Compare {#sec:rul-columns-compare}

*Step 1.* The largest product stands at 510 nm. The giver has its top at 474 nm and the taker at 515 nm. The overlap lives between them, nearer to the taker.

*Step 3.* The products are 0, 0.8, 35.4, 141.7, 182.4, 407.6, 153.2, 7.4, 0 and 0. Their sum is 928. The sum of $F$ is 4.06, and the ratio is 229.

*Step 4.* $J_\mathrm{ov} = 229 \times 104{,}000 \times 10^8 = 2.38 \times 10^{15}\ \mathrm{L\,nm^4/(mol\,cm)}$. The program with a column for each nanometre found $2.30 \times 10^{15}$. You are 3 percent above it.

*Step 5.* $0.198 \times 2.38 \times 10^{15} = 4.71 \times 10^{14}$. The square root is $2.17 \times 10^7$, the cube root of this is 279, and $0.0211 \times 279 = 5.89$ nm. The program has 5.85 nm.

*Step 6.* The reach grows from 5.89 to 5.98 nm, by 1.6 percent.

So ten columns and a pencil give a ruler that is as good as anybody's. The error of your sum is far smaller than the doubt that comes from the arrows.

## Change one thing {#sec:rul-columns-change}

Take only the five columns 435, 465, 495, 525 and 555 nm. Then take only the other five. How far do the two overlaps lie apart, and how far the two distances? The overlaps are $1.93$ and $2.81 \times 10^{15}$. One is 16 percent too small and the other 22 percent too large. The distances are 5.68 and 6.05 nm. Which part of the calculation has saved you?
