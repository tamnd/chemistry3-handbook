---
title: Summary
---

A glass of juice and a glass of tap water have hydrogen of two different weights, and both measurements are right. We began with this, and it took the constant out of the periodic table and put a mean in its place. A mean depends on who votes.

- *The mean.* An atomic weight is the balance point of the isotopes. Their masses are fixed, and their shares are not (@def:awt-isotopic-abundance).
- *The delta.* Nobody counts 158 atoms in a million directly. We compare with a standard in the same machine, and the unknown factor cancels (@def:awt-delta).
- *The interval.* For 14 elements the table prints two ends. It says that normal materials differ, and not that somebody measured badly (@def:awt-standard).
- *The digits.* One isotope means no count, so gold has nine digits. Lead gets new atoms from uranium and thorium, so its weight depends on the mine.
- *The molar mass.* Its doubt is mostly hidden behind the burette and the balance. It comes forward with lead, argon, lithium and zinc.
- *The gift.* Rain becomes lighter on its way, and so a river carries its place in the fifth decimal.

If you know something about your sample, use it. @fig:awt-summary-map shows how much this is worth.

::: figure fig:awt-summary-map {fig=f3-12-summary-map width=1}
Two ways to an atomic weight of hydrogen. A measurement of the sample gives a value that is 300 times as sure as the table can give.
:::

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\overline{m} = x_1 m_1 + x_2 m_2$ | @eq:awt-weight | always; more isotopes bring more terms |
| $x_2 = \frac{\overline{m} - m_1}{m_2 - m_1}$ | @eq:awt-share | there are only two isotopes |
| $\delta = \frac{R}{R_\mathrm{std}} - 1$ | @eq:awt-delta | always; it is a definition |
| $1.57\times 10^{-7}$ for each per mill | @eq:awt-step | hydrogen near the standard water; the bend is far below any measurement |
| $u = \frac{b - a}{\sqrt{12}}$ | @eq:awt-interval | you know nothing about the sample except that it is normal |
| $m = u_m\,\frac{M}{u(M)}$ | @eq:awt-crossover | the uncertainty of the balance is the same for all masses |
| $\frac{R'}{R} = \frac{1}{f + (1-f)/0.9}$ | @eq:awt-rain | the cloud keeps one temperature and takes up no water |

The third line has a use far beyond hydrogen. Wherever a machine has an unknown factor, a ratio to a standard is safer than a value.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $A_\mathrm{r}$ | atomic weight, no unit | @sec:a-mean-with-weights |
| $\overline{m}$, $m_1$, $m_2$ | mean mass of the atoms, masses of the two isotopes, u | @sec:a-mean-with-weights |
| $x_1$, $x_2$ | shares of the isotopes, no unit | @sec:a-mean-with-weights |
| $R$, $R_\mathrm{std}$ | heavy atoms for each light atom, in the sample and in the standard, no unit | @sec:the-delta |
| $\delta$ | isotope delta, in ‰ | @sec:the-delta |
| $a$, $b$ | lower and upper end of an interval | @sec:awt-one-number |
| $M$, $u(M)$ | molar mass and its uncertainty, g/mol | @sec:a-molar-mass-with-a-doubt |
| $u_m$ | uncertainty of a weighing, g | @sec:awt-when-it-matters |
| $f$ | part of the water of a cloud that stays as vapour, no unit | @sec:awt-rain-out |

## Six questions for tomorrow

Try them a day from now, without the book. The brackets say where to look afterwards.

1. No chlorine atom has a mass of 35.45 u. What does the number tell you then? (@sec:a-mean-with-weights)
2. A machine shows all ratios 9 percent too high. How can its delta still be right? (@sec:the-delta)
3. What does [1.00784, 1.00811] promise about your bottle, and what does it not? (@sec:why-an-interval)
4. Why does gold have nine digits and lead only four? (@sec:the-sure-and-the-unsure)
5. In a titration, which lines of the budget are larger than the molar mass? When is it the other way round? (@sec:a-molar-mass-with-a-doubt)
6. Which of two rivers has the lighter water, one near a warm coast or one behind high mountains, and why? (@sec:water-tells-where-it-fell)
