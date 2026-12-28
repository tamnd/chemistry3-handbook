---
title: The bend in a line
---

**Not yet tested by a person.** This lab needs a pencil, a ruler and a calculator. We think that it takes 40 minutes.

::: lab lab:hop-two-slopes (The bend in a line) {kind=activity materials="paper 1 piece" kit=kitchen}

**The question.** Nine numbers tell how well a crystal of sodium chloride conducts. How high is the hill for its ions, and how dirty is the crystal? I expect a hill of ______ eV and ______ foreign ions in a million.

You need a print of @fig:hop-lab-sheet. The points are invented. A program computed them for this crystal and then added small errors, as a real instrument would.

| $T$ in K | $\kappa$ in S/m | $T$ in K | $\kappa$ in S/m |
| --- | --- | --- | --- |
| 1050 | $4.4 \times 10^{-2}$ | 720 | $1.1 \times 10^{-4}$ |
| 1000 | $1.8 \times 10^{-2}$ | 650 | $3.5 \times 10^{-5}$ |
| 950 | $6.1 \times 10^{-3}$ | 600 | $1.1 \times 10^{-5}$ |
| 900 | $2.4 \times 10^{-3}$ | 550 | $2.8 \times 10^{-6}$ |
| 800 | $3.9 \times 10^{-4}$ | | |

1. Compute $1000/T$ for each temperature.
2. Multiply each $\kappa$ by its $T$, and take the logarithm to the base ten. Draw the points.
3. Lay the ruler along the five points of the cold side, and draw a line. How much does the logarithm fall when $1000/T$ grows by 1?
4. Multiply this number by 0.198, and you have the energy in eV.
5. Do the same with the three hottest points.
6. Which of the two energies is the hill? What is in the other one?
7. Let both lines go on until they cross. Read $1000/T$ there, and compute the temperature.
8. At the crossing the heat makes about as many empty places as the foreign ions bring. Compute their share with $22.2 \times \mathrm{e}^{-12300/T}$, as in @lab:vac-dirt-or-heat. This is your answer for the foreign ions.
:::

::: figure fig:hop-lab-sheet {fig=m2-11-lab-two-slopes width=1}
The sheet for the lab. The first and the last point are there already.
:::

## Compare {#sec:hop-sheet-compare}

*The points.* From hot to cold the logarithms are 1.66, 1.26, 0.76, 0.33, −0.51, −1.10, −1.64, −2.18 and −2.81.

*Why 0.198?* The energy is the slope times $1000\,k_\mathrm{B}\ln 10$, and this is 0.198 eV.

*The cold side.* The line falls by 4.02, and this gives 0.80 eV. Here the foreign ions fix the number of empty places. So the slope is the hill and nothing else.

*The hot side.* The line falls by about 9.0, which is 1.79 eV. It holds the hill and half the cost of a pair of empty places. The program had used 1.86 eV. Your number should be lower than this too, for the third point is already near the bend.

*The crossing.* It lies at 1.15, or 870 K. The share is $1.6 \times 10^{-5}$, so 16 foreign ions in a million. The program had 20. If you read 1.13 or 1.17, you get 21 or 12. An answer within a factor of two is a good one here.

So a ruler and nine numbers tell you how clean a crystal is, to a few parts in a million. A balance would never see them.

## What this lab leaves out {#sec:hop-sheet-out}

*Salt at 1050 K is close to its end.* It melts at 1074 K. A tenth point would belong to a liquid.

*In the cold the foreign ions hold the empty places.* Then fewer of them are free to walk, and a real line becomes steeper again at the right side (@sec:vac-two-slopes). Somebody who takes this part for the hill finds too much.

*Chloride ions hop too.* When it is hot they carry a part of the current. The program knew only sodium.
