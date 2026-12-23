---
title: Summary
---

The rod had 0.0678 ± 0.0003 percent of magnesium at the end of Chapter 3. Now it has 0.0678 ± 0.0011. The number did not move, and we took no new reading. We only looked at the old ones in the order in which they were made, and lost a comfort that we should never have had.

- *Two questions.* How close do the readings lie to each other? That is the precision, and $s$ answers it (@def:tru-precision). How close does their mean lie to the true value? That is the trueness, and the readings by themselves do not answer it (@def:tru-trueness).
- *The search.* A second group of readings can show a bias, if the bias counts differently in it: a known value, a blank, a known addition, two things and their sum, another method. Each test is blind to something. Three ways to take nitrogen from the air agree, and all three weigh the argon.
- *The order.* Write down the time. What you want to compare belongs in the same round. A, B, A takes a steady drift out, and shuffled cards turn any drift into scatter.
- *The signs.* If nothing changed, first and second result win equally often. 38 against 8 comes by chance once in 108,000 times.
- *The size of $s$.* It depends on what was allowed to change: nothing, the day, or the whole laboratory. So a report has to say it.

And when you have found a bias? @fig:tru-summary-map has the four ways, the best one first.

::: figure fig:tru-summary-map {fig=f3-04-summary-map width=1}
Four ways to deal with a bias, each with its case from this chapter. The dashed line is the true value, a dot is a result, and the bar is its uncertainty. The sizes are not to scale.
:::

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $b = \text{mean of a great many readings} - \text{true value}$ | @eq:tru-bias | always; it is a definition |
| $\sqrt{b^2 + \sigma^2/N}$ | @eq:tru-typical-error | the bias stays the same, and the readings do not depend on each other |
| $z = R_1 + R_2 - R_{12}$ | @eq:tru-hidden-offset | the zero stays the same for three weighings; a wrong factor does not show |
| $m_\mathrm{B} - m_\mathrm{A} = R_2 - \frac{R_1 + R_3}{2}$ | @eq:tru-drift | the drift is steady, and the weighings follow at equal distances |
| $m = D\,\frac{1 - \rho_\mathrm{air}/\rho_\mathrm{steel}}{1 - \rho_\mathrm{air}/\rho}$ | @eq:tru-air | the balance was set with steel weights, in the same air |
| $s = \sqrt{\frac{\sum d^2}{2N}}$ | @eq:tru-duplicates | no shift between the first and the second result, and both are real repeats |

The formula for the zero needs no known mass, and the one for the drift needs no thermometer. That is why they are so useful in a kitchen.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $b$ | bias, with its sign, same unit as the readings | @sec:four-targets |
| $x_\mathrm{true}$ | true value, same unit | @sec:four-targets |
| $\sigma$, $s$ | standard deviation of a single reading: of endless readings, and of yours | @sec:four-targets |
| $z$ | what a wrong zero adds to each display, g | @sec:how-to-find-a-bias |
| $c$ | wrong factor of a scale, no unit | @sec:tru-offset-or-factor |
| $R_1$, $R_2$, $R_{12}$ | displays for one thing, for another one, and for both together, g | @sec:how-to-find-a-bias |
| $g$ | step of a steady drift from one weighing to the next, g | @sec:tru-drift |
| $D$, $m$ | display of a balance, and the mass that is there, g | @sec:tru-air |
| $\rho$ | density, kg/m³ | @sec:tru-air |
| $d$, $N$ | difference of the two results of a pair, and the number of pairs | @sec:tru-duplicates |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Ten readings agree to the last digit. What do you know, and what not? (@sec:four-targets)
2. How do you find a wrong zero without a known mass, and which fault does this test miss? (@sec:how-to-find-a-bias)
3. Why does a blank show things that you have never thought of? (@sec:tru-blank)
4. Eight samples of two kinds wait for you, and the apparatus drifts. In which order do you work? (@sec:the-order-of-the-work)
5. When do you subtract a bias, and when do you widen the uncertainty? (@sec:correct-it-or-carry-it)
6. Which half sentence belongs behind every $s$? (@sec:the-same-again-or-another)
