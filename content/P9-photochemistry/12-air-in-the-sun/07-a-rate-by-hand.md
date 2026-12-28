---
title: A Rate by Hand
---

**Not yet tested by a person.** This lab, too, was done by a program and by nobody else.

::: lab lab:chp-a-rate-by-hand (A rate by hand) {kind=data data=E2/ozone-light materials=none}

*The question.* Which photons make the excited oxygen atoms near the ground? And what happens to them when the ozone gets less, or the Sun goes down?

*Before you start.* Of six strips of colour between 294 and 322 nm, which one wins? My guess: ______. When a tenth of the ozone is gone, the rate at the ground grows by ______ percent.

| Strip in nm | Photons above the air, for each cm² and second | Shadow in cm² | Yield at 298 K |
| :--- | ---: | ---: | ---: |
| 294.1 to 298.5 | $3.40\times 10^{14}$ | $6.24\times 10^{-19}$ | 0.95 |
| 298.5 to 303.0 | $3.22\times 10^{14}$ | $3.43\times 10^{-19}$ | 0.95 |
| 303.0 to 307.7 | $4.23\times 10^{14}$ | $1.85\times 10^{-19}$ | 0.93 |
| 307.7 to 312.5 | $4.95\times 10^{14}$ | $9.80\times 10^{-20}$ | 0.47 |
| 312.5 to 317.5 | $5.44\times 10^{14}$ | $5.01\times 10^{-20}$ | 0.27 |
| 317.5 to 322.5 | $5.93\times 10^{14}$ | $2.49\times 10^{-20}$ | 0.10 |

: Sunlight and shadows from the report of 1985 [@wmo1985], yields from the one of 1997 [@demore1997].

*What you do.*

1. Let $N = 9.34\times 10^{18}$ molecules for each cm² and the Sun stand straight above. For each strip compute $\sigma N$ and the share $\mathrm{e}^{-\sigma N}$.
2. Multiply the photons above the air by the share. These are the photons at the ground.
3. Multiply by the shadow and by the yield. This is the part of $J$ that comes from the strip.
4. Add the six parts.
5. Do it once more for $0.9\,N$, and once more for the Sun at 60°, where $N/\cos\theta = 2N$. When three people work together, each takes one case.
6. Draw the three rows of parts as blocks, one row above the other, with one scale.

*Questions.*

- *(a)* What is $J$ in the three cases?
- *(b)* Which strip wins in each case?
- *(c)* Which strip grows by the largest *factor* when a tenth of the ozone goes away? Which one brings the most of the growth?
- *(d)* Without any ozone, which strip would win?

*What we found with a program.* The parts are in units of $10^{-5}$ s⁻¹.

| Strip in nm | $N$ | $0.9\,N$ | $2N$ |
| :--- | ---: | ---: | ---: |
| 294.1 to 298.5 | 0.06 | 0.11 | 0.00 |
| 298.5 to 303.0 | 0.43 | 0.59 | 0.02 |
| 303.0 to 307.7 | 1.29 | 1.54 | 0.23 |
| 307.7 to 312.5 | 0.91 | 1.00 | 0.37 |
| 312.5 to 317.5 | 0.46 | 0.48 | 0.29 |
| 317.5 to 322.5 | 0.12 | 0.12 | 0.09 |
| Sum | 3.27 | 3.83 | 0.99 |

*(a)* The sums are $3.3$, $3.8$ and $1.0\times 10^{-5}$ s⁻¹. A tenth less ozone gives 17 percent more. A Sun at 60° leaves less than a third. *(b)* With the Sun straight above the strip near 305 nm wins, also with less ozone. With the low Sun the one near 310 nm wins. The hill moves to longer waves. *(c)* The first strip grows by the largest factor, 1.8, and it brings hardly anything. The third brings the most, 0.25 of 0.56. *(d)* Then the first one would win. Its product of photons, shadow and yield is $20\times 10^{-5}$ s⁻¹, more than any other.

*What it does not show.* We took one yield for a whole strip and one shadow, too. Real strips are not that even. The two reports are from 1985 and 1997, and we did not compare them with newer ones. The light of the blue sky is missing.
:::
