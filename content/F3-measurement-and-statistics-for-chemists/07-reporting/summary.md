---
title: Summary
---

Three chemists had the same four weighings and handed in 2.3001 ± 0.0018 g, ± 0.0009 g and ± 0.0029 g. You can now tell which of them is which, and you know what each of them forgot. They left out three or four words.

- *The digits.* Give the standard uncertainty one digit, or two if it begins with a 1 or a 2. The value ends in the same decimal place (@sec:rep-where-the-value-ends). A value that is rounded there loses almost nothing.
- *The sign.* A ± can be the scatter of single readings, the uncertainty of a mean, a range for 95 in 100, or the limit of a maker. Before you compute with it, take it back to one standard uncertainty (@sec:rep-back-to-u).
- *Few readings.* Two standard uncertainties hold the mean in 95 of 100 cases only when $u$ is well known. With two readings it is 70. The factor $t_{95}$ repairs this, and for three readings it is already 4.30 (@law:rep-few-readings). It repairs nothing if the method is wrong.
- *What the 95 belongs to.* It is the share of hits of the recipe. It does not tell you if your own range is one of the hits, and it does not say where the next reading will lie.
- *Rounding.* Round once, at the end, and carry two spare digits until then.
- *Tables and graphs.* The unit stands in the head of the column, an empty field says why it is empty, and each bar has its meaning in the caption. A difference gets a bar of its own before you call it clear.
- *Close to zero.* −0.2 ± 0.3 mg/L is a result. Whoever writes "zero" or "not found" in its place gives everybody who takes a mean later a bias that no further reading can remove.

@fig:rep-summary-map follows Rayleigh's four numbers from the balance to the report.

::: figure fig:rep-summary-map {fig=f3-07-summary-map width=1}
From four readings to a report, in five steps. Only the fourth step throws digits away.
:::

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $u_\mathrm{total} = u\,\sqrt{1 + \frac{1}{12}\left(\frac{d}{u}\right)^2}$ | @eq:rep-rounding | the step $d$ is not much larger than $u$, so that any place in a step is equally likely |
| $U = k\,u$ | @eq:rep-coverage | always; but $k = 2$ means 95 in 100 only for a bell with a well-known $u$ |
| $1 - 2^{1-N}$ | @eq:rep-bracket | the readings do not depend on each other and are as likely too high as too low; no bell is needed |
| $\bar{x} \pm t_{95}\,\frac{s}{\sqrt{N}}$ | @eq:rep-few-readings | the readings follow a bell and do not depend on each other |
| $\bar{x} \pm t_{95}\,s\,\sqrt{1 + \frac{1}{N}}$ | @eq:rep-one-more | the same, and the next reading comes from the same crowd |
| $D > 2.83\,u$ | @eq:rep-clear | two means with the same well-known $u$ |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $u$, $u(\bar{x})$ | standard uncertainty, and that of a mean, same unit as the value | @sec:rep-digits-of-the-doubt |
| $d$ | step to which a number is rounded, same unit | @sec:rep-where-the-value-ends |
| $U$ | half width of a wide range, same unit | @sec:rep-one-sign |
| $k$ | the factor between $U$ and $u$, no unit | @sec:rep-one-sign |
| $a$ | limit of a maker, same unit as the value | @sec:rep-back-to-u |
| $s$, $N$ | standard deviation of single readings, and their number | @sec:rep-one-sign |
| $t_{95}$ | the factor for 95 in 100 with few readings, no unit | @sec:rep-wider-factor |
| $D$ | distance of two means, same unit | @sec:rep-overlap |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. The mean is 14.2368 g, and $u$ is 0.0312 g. What do you write, and why does the value end there? (@sec:rep-where-the-value-ends)
2. A flask is marked ± 0.10 mL. Why do you not divide by two? (@sec:rep-back-to-u)
3. Why is the range from two readings so often too narrow? (@sec:rep-two-readings)
4. What does the 95 promise, and to whom? (@sec:rep-what-95-promises)
5. Two bars overlap. What do you compute before you say anything? (@sec:rep-overlap)
6. An analysis of pure water gives −0.1 mg/L. What goes into the table, and who would be harmed by a zero? (@sec:rep-mean-of-hidden)
