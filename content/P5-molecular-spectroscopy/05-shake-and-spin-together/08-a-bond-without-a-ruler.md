---
title: A Bond Without a Ruler
---

**Not yet tested by a person.** The places of the lines are measured. Our own numbers at the end are computed. No reader has done this lab for us yet.

## The question

You get 38 numbers and two masses. No letters, no constants, no hint where the middle is. How long is the bond of hydrogen chloride, and how sure are you?

This is the milestone of the volume. It takes about two hours, and you may cut it in two after step 4. Write down first what you believe that you can reach: my length will be right to within ______ pm.

::: lab lab:hcl-one-hundred-twenty-seven (Thirty-eight numbers and one bond) {kind=data data=hcl-band-1960}

You need a pencil, squared paper, a ruler and a calculator, or a table on a computer. The numbers are the places of the lines in cm⁻¹, from the weakest photon to the strongest [@plyler1960]. All the work is done with them, and nobody needs the gas.

| | | | | | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2650.23 | 2651.98 | 2675.96 | 2677.74 | 2701.20 | 2703.02 | 2725.93 | 2727.79 |
| 2750.14 | 2752.05 | 2773.84 | 2775.77 | 2796.98 | 2798.95 | 2819.57 | 2821.58 |
| 2841.59 | 2843.63 | 2863.02 | 2865.10 | 2904.12 | 2906.25 | 2923.74 | 2925.91 |
| 2942.74 | 2944.92 | 2961.08 | 2963.30 | 2978.77 | 2981.02 | 2995.79 | 2998.07 |
| 3012.15 | 3014.44 | 3027.80 | 3030.10 | 3042.74 | 3045.07 | | |

The reduced masses are 0.979593 u for H³⁵Cl and 0.981077 u for H³⁷Cl.

1. **Pairs.** Find the twins. In each pair, which one belongs to ³⁵Cl? Make a list of the 19 lines of the light kind.
2. **The hole.** Compute the distance from each light line to the next. One distance is twice as large as the others. There is the middle.
3. **Letters.** Give each line its letter and its number. The first one to the right of the hole is R(0), the first one to the left is P(1).
4. **Differences.** Compute $\tilde\nu_\mathrm{R}(J-1) - \tilde\nu_\mathrm{P}(J+1)$ for $J$ = 1 to 9 and $\tilde\nu_\mathrm{R}(J) - \tilde\nu_\mathrm{P}(J)$ for $J$ = 1 to 8.
5. **Divide.** Take each difference and divide it by $4(J + \tfrac12)$. Every result is nearly the constant, and it falls slowly with $J$.
6. **Two lines.** Plot the results against $(J+\tfrac12)^2$, both sets on one sheet. Take 10.05 to 10.45 for the upright axis. Draw the best straight line through each set, and read where it starts, at zero. These are $\tilde B_0$ and $\tilde B_1$. On a computer, let the table do the fit.
7. **To the floor.** Compute $\tilde\alpha_\mathrm{e}$ and $\tilde B_\mathrm{e}$ with @eq:hcl-back-to-floor, and then $R_\mathrm{e}^2 = 168{,}576/(m_\mathrm{r}\tilde B_\mathrm{e})$.
8. **The middle and the stiffness.** R(0) stands $2\tilde B_1$ above the middle, and P(1) stands $2\tilde B_0$ below it. Compute the middle in both ways. Then compute $k$ as in @ex:hcl-stiffness.
9. **The twin as a judge.** Do steps 4 to 7 for two or three pairs of the heavy lines. If you have named all lines well, the length is the same.
10. **Your doubt.** Lay the ruler a little steeper and a little flatter, so that it still fits the points. How much does the start move, and how much does the length? Write *one sentence*: "The bond is ______ pm long, and I would be surprised if it were off by more than ______ pm."

:::

Write the sentence before you turn the page.

## What came out for us

::: figure fig:hcl-data-numbered {fig=p5-05-data-lines-numbered width=1}
The 38 lines with their names. The places are measured. The heights are calculated for 298 K and for the shares of the two isotopes.
:::

*Pairs and hole.* The twins stand 1.75 to 2.33 apart, and the light one is always on the right. The largest gap is 41.15 cm⁻¹, between 2865.10 and 2906.25. All others lie between 15 and 26.

| $J$ | Lower ladder | divided | Upper ladder | divided |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 62.62 | 10.437 | 60.81 | 10.135 |
| 2 | 104.33 | 10.433 | 101.29 | 10.129 |
| 3 | 145.97 | 10.426 | 141.72 | 10.123 |
| 4 | 187.53 | 10.418 | 182.07 | 10.115 |
| 5 | 228.97 | 10.408 | 222.30 | 10.105 |
| 6 | 270.28 | 10.395 | 262.39 | 10.092 |
| 7 | 311.42 | 10.381 | 302.31 | 10.077 |
| 8 | 352.36 | 10.364 | 342.05 | 10.060 |
| 9 | 393.09 | 10.344 | | |

The table of Huber and Herzberg gives the constants of the valley, and the numbers of the states follow from them [@huberherzberg2026].

| What you get | From your two lines | From the table |
| ------------------------------ | ---------------: | ---------------: |
| $\tilde B_0$ in cm⁻¹ | 10.439 | 10.440 |
| $\tilde B_1$ in cm⁻¹ | 10.136 | 10.133 |
| $\tilde B_\mathrm{e}$ in cm⁻¹ | 10.591 | 10.593 |
| $R_\mathrm{e}$ in pm | 127.47 | 127.46 |
| $\tilde\nu_0$ in cm⁻¹ | 2885.98 | 2885.3 |
| $k$ of the first step in N/m | 481 | 480 |

The largest difference is in the middle of the band. The table lists only two terms of the shaking, and a third one makes up for the rest (Chapter 4). In the length you should be within 0.1 pm with a computer. With a ruler on the printed band of @fig:hcl-opening, 1 pm is a good result.

::: figure fig:hcl-data-rest {fig=p5-05-data-fit-and-rest width=1}
What is left of each light line when one takes away the place from a fit with four constants. All rests are smaller than 0.007 cm⁻¹. The band is 393 cm⁻¹ wide, so in this scale it would need a sheet of paper nearly one kilometre high.
:::

**What the data say.** The bond at the floor of the valley is 127.47 pm long. The heavy twins give 127.47 as well.

**What the data do not say.** No molecule is ever at the floor. The length is the end of a chain of thinking (@sec:hcl-doubt), and "it is a stick that shakes a little" is one of its links.

**The trap of one number.** A computer can fit the one formula of @sec:hcl-places, with the stretching added, to any numbers $n$ that you give it. Take first the gap between 2843.63 and 2865.10 for the hole. Now the fit shouts: one line stands 18 cm⁻¹ away from its place. A second fault is quiet. Count the line at 2865.10 as the middle itself, $n$ = 0, the next one to the left as −1, and the first one to the right of the wide gap as +2. Every line has a number that is wrong by one. The fit is just as smooth as the right one, and no rest is larger than before. But the length is 125.7 pm. *A good fit does not prove good names.* The gap says that one number is missing. It does not say which one. That it is $n$ = 0 comes from the rule of @sec:hcl-hole: the molecule must change its turning, so the middle is empty.

**Change one thing.** Take away the five lines that are farthest to the right, and do the work again. How far does the length move? What does this tell you about long levers?
