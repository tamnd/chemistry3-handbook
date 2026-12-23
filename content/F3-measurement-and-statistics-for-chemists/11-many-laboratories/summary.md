---
title: Summary
---

Eleven good laboratories gave eleven answers for one powder. @fig:man-summary-map has the three things that you can do about it.

::: figure fig:man-summary-map {fig=f3-11-summary-map width=1}
The chapter in three pictures. (a) Split the scatter of a trial into the part inside the laboratories and the part between them. (b) Foretell from the amount how far laboratories will differ. (c) Test a laboratory with a sample whose value is known from elsewhere. Panels (a) and (b): data of [@phillips2016] and [@barber2020].
:::

- *Two parts.* In an interlaboratory trial each result has an error of the house and an error of the repeat, and their squares add (@def:man-trial, @der:man-two-parts). For the iodine the part between the laboratories is much the larger one.
- *Repeats do not see the house.* A small $s$ inside one laboratory says that the steps were repeated well. The error of the house is in every repeat.
- *Two reports.* Results from two laboratories may lie $2.8\,s_\mathrm{R}$ apart, and nothing is wrong yet (@der:man-limit). For two results from the same laboratory it is $2.8\,s_\mathrm{r}$.
- *Less is harder.* By the rule of Horwitz the scatter doubles each time the amount falls by a factor of 100, from 2 percent for a pure substance (@mod:man-horwitz). It is a first guess, and the chocolate trial was three times better.
- *A common value.* The median does not follow one far laboratory. Votes of $1/u^2$ are the best only when each $u$ is honest (@def:man-weighted-mean). The Birge ratio tells you when the bars are too short (@def:man-birge). Then an extra scatter goes into every bar.
- *A known sample.* A reference material shows you your own error, which no repeat can show. With its value you find out if you keep your promise, and a score says if the promise is good enough.
- *The house or the method.* The mean of many laboratories makes the errors of the houses small. An error of the method stays in it.

And the question at the start: whom would you believe, L118 with its three results that agree so well, or nobody, or the ones in the middle? With the repeats you could not decide. The certified value decided, and it came from two methods that have little in common.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $s_\mathrm{L}^2 = s_\mathrm{means}^2 - \frac{s_\mathrm{r}^2}{N}$ | @eq:man-between | all laboratories repeat about equally well, each with $N$ results |
| $s_\mathrm{R}^2 = s_\mathrm{L}^2 + s_\mathrm{r}^2$ | @eq:man-both | the two errors do not depend on each other |
| $2.8\,s$ | @eq:man-limit | two results, errors from a bell, 95 cases in 100 |
| $u = \sqrt{s_\mathrm{L}^2 + \frac{s_\mathrm{r}^2}{N}}$ | @eq:man-one-report | the laboratory works like those of the trial |
| $2^{\,1-0.5\log_{10} C}$ percent | @eq:man-horwitz | a first guess for a trial in which all follow one method |
| $\overline{x} = \frac{\sum w_ix_i}{\sum w_i},\ w_i = \frac{1}{u_i^2}$ | @eq:man-weighted-mean | each $u_i$ is honest, and no error is shared |
| $R_\mathrm{B} = \sqrt{\frac{\chi^2}{N-1}}$ | @eq:man-birge | always; it is about 1 when the $u_i$ are honest |
| $\lvert x-x_0\rvert \le 2\sqrt{u^2+u_0^2}$ | @eq:man-known-bottle | $u$ is honest; whoever claims little passes easily |
| $z = \frac{x-x_0}{\sigma}$ | @eq:man-score | $\sigma$ was fixed before the trial |

None of the formulas can see an error that all laboratories share.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $s_\mathrm{r}$ | repeatability standard deviation, scatter inside a laboratory; unit of the result | @sec:inside-and-between |
| $s_\mathrm{L}$ | scatter between the laboratories, without the part of the repeats | @sec:inside-and-between |
| $s_\mathrm{R}$ | reproducibility standard deviation, both together | @sec:inside-and-between |
| $s_\mathrm{means}$ | standard deviation of the means of the laboratories | @sec:inside-and-between |
| $N$ | number of results of one laboratory, or number of values | @sec:inside-and-between |
| $C$ | mass fraction as a pure number | @sec:the-trumpet |
| $w_i$ | weight of value $i$ | @sec:one-value-from-many |
| $\overline{x}$ | common value | @sec:one-value-from-many |
| $\chi^2$, $R_\mathrm{B}$ | chi squared and Birge ratio, no unit | @sec:one-value-from-many |
| $x_0$, $u_0$ | known value and its standard uncertainty | @sec:a-sample-that-knows-itself |
| $z$, $\sigma$ | score, no unit, and the width that is allowed | @sec:a-sample-that-knows-itself |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Why is the scatter of the means not yet the scatter between the laboratories? (@sec:inside-and-between)
2. Two reports about the same tablets lie 18 mg/kg apart. Which number do you need before you say that they disagree? (@sec:two-numbers-for-a-method)
3. How do you get the rule of Horwitz from one number and one sentence? (@sec:the-trumpet)
4. When are unequal votes the best, and when are they the worst thing that you can do? (@sec:one-value-from-many)
5. Six values have a Birge ratio of 3.7. What do you do? (@sec:one-value-from-many)
6. How do you find out if an error belongs to the house or to the method? (@sec:a-sample-that-knows-itself)
