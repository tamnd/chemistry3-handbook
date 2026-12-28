---
title: One link more
---

**Not yet tested by a person.** This lab needs a pencil, a ruler and a calculator. We think that it takes 40 minutes. A program has done the sums, and no reader has.

## The question

Somebody made five sulfates with tails of 8, 10, 12, 14 and 16 carbons and measured where the balls begin. Nobody at your table has the one with 13. Can you say what its cmc is, *and how far you may be wrong*?

A number is quickly made. The second half of the question is the lab.

Write down a guess first: ______ mmol/L, and I would be surprised if it were below ______ or above ______.

::: lab lab:mcl-one-link-more (A line, a guess and a band) {kind=data data=E1/sds-cmc materials=none}

**The table.** Sodium sulfates with straight tails in water at 40 °C [@mukerjee1971].

| Carbons in the tail, $n_\mathrm C$ | 8 | 10 | 12 | 14 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: |
| cmc, mmol/L | 136 | 33.2 | 8.60 | 2.21 | 0.52 |

**Part 1. The line.**

1. Compute $\log_{10}$ of the cmc *in mol/L* for each tail. The first one is $\log_{10} 0.136 = -0.866$.
2. Draw the five points: carbons to the right from 7 to 17, the logarithm upwards from −4 to 0. Lay a ruler along them.
3. Read the slope. By which factor does the cmc fall for one carbon?

**Part 2. The best line without a program.**

4. The five tails are evenly spaced, so the best slope is short to compute. With $y_8$ to $y_{16}$ for your five logarithms it is
$$ -B = \frac{-4y_8 - 2y_{10} + 2y_{14} + 4y_{16}}{40} . $$
5. The best line goes through the mean of all points, at 12 carbons. Find $L_0$ in @eq:mcl-chain.

**Part 3. The guess and its band.**

6. Compute how far each point is from the line. Square the five distances, add them, divide by 3 and take the root. This is the scatter $s$. (You divide by 3 and not by 5, because the line has already used up two of the five.)
7. Compute the logarithm of the cmc for 13 carbons from the line, and then the cmc.
8. A new measurement would scatter as the old ones do, and the line itself is not exact. With so few points a careful band is $3.5\,s$ to each side, a little more than three times the scatter. Go up and down by this much *in the logarithm*, and turn the two ends into mmol/L.

**Part 4. A test.**

9. The same collection has two more tails, measured at 21 °C and not at 40: 9 carbons with 64.6 and 11 carbons with 16.0 mmol/L. Compute both from your line. Do they lie in the band?

:::

## Compare {#sec:mcl-link-compare}

Do your own sums first.

| Carbons | 8 | 10 | 12 | 14 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: |
| logarithm | −0.866 | −1.479 | −2.066 | −2.656 | −3.284 |
| on the line | −0.868 | −1.469 | −2.070 | −2.671 | −3.273 |
| distance | +0.002 | −0.010 | +0.005 | +0.016 | −0.011 |

**The line.** The slope is −0.3006, and $L_0 = -2.070 + 12 \times 0.3006 = 1.537$. One carbon more divides the cmc by $10^{0.3006} = 2.00$.

**The scatter** is $s = 0.013$. As a factor that is $10^{0.013} = 1.03$, so three percent. This is about as good as such a measurement can be.

**One point was chosen.** For 16 carbons the same page has a second value, 0.58 mmol/L, from another laboratory. With it the slope is −0.296, one carbon divides the cmc by 1.98, and the guess below goes from 4.26 to 4.40 mmol/L. That is inside the band. *Say which points you used, and why.*

**The guess.** For 13 carbons the logarithm is $1.537 - 3.908 = -2.371$, and the cmc is 4.26 mmol/L. With 0.045 to each side the band goes from 3.8 to 4.7 mmol/L.

**The test.** For 9 carbons the line says 68, and the band goes from 61 to 75. Measured is 64.6. For 11 it says 17.0 with a band from 15.3 to 18.8, and measured is 16.0. Both lie inside, and both lie *below* the line, by 5 and 6 percent. Two of two on the same side is no proof of anything. But these two were measured at another temperature, and that is where one would look first.

**Why the band is not the same upwards and downwards.** 4.26 less 0.42 and 4.26 plus 0.47. The band is even in the logarithm, and there a step up is a factor.

**What this line may not do.** Do not use it for a tail of 4 or of 30. With 4 carbons it says 2 mol/L, and there the molecules hardly make balls at all. With 30 it says 0.03 µmol/L, and long before that the soap stays a solid in water (@sec:mcl-cold). *A line knows only the piece on which it was made.*

**If your numbers are far away.** Your $L_0$ is 4.54: you took the logarithm of the numbers in mmol/L, and three is the difference. Both ways are right if you stay with one. Your scatter is 0.010: you divided by 5.
