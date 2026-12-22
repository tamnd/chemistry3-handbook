---
title: Summary
---

One value among 24 moved the mean of a flour out of its own heap. @fig:odd-summary-map has the way back in one picture.

::: figure fig:odd-summary-map {fig=f3-10-summary-map width=1}
The copper in the flour in three steps. (a) The dots show a heap, and the mean does not lie in it. The 28.95 is off the scale. (b) The far value lies beyond the limit of the test and close to the ceiling. (c) The report gives the result without it and with it. Data: [@possolo2015, example E22].
:::

- *The word.* An outlier lies far from most of its set (@def:odd-outlier). The word says where a value is and not what it is.
- *The cause comes first.* A slip, a mishap, a wrong sample and a cold instrument leave traces. Look in the notebook, and measure what is left of the sample once more. A reason is a good one if you would also have used it for a value in the middle.
- *The middle and the width.* The median and the MAD hold as long as less than half of the readings are bad (@def:odd-median, @def:odd-mad). They cost something: for honest readings the median scatters about a fifth more than the mean.
- *How far.* In a large set some honest reading must lie far out. So the limit of the test of Grubbs grows with the number of readings. At 5 percent it marks a good reading in 5 of 100 honest sets.
- *What the test cannot see.* Two far values can hide each other. In a small set no value can lie farther than the ceiling (@der:odd-ceiling), and with three readings the test is nearly blind.
- *The best two of three.* They scatter by 0.80 where all three give 0.58, and they look better than they are (@ex:odd-best-two). When you distrust one of three, take a fourth reading or report the middle one.
- *The report.* Each value stays in the table. The reader learns what you left out, by which rule, and what the result would be with it.
- *Between all and nothing.* A limited vote lets a far value pull only up to a limit (@lab:odd-flour). It gives 3.21 µg/g for the flour and no result is struck out.
- *Two heaps.* Several far values with one cause are a second heap, and no rule for one middle can describe both (@lab:odd-coins).
- *When the far value is the answer.* The median describes the others. Ask what the number is for before you choose.

And the 28.95? We do not know what happened to it. Without it the flour has 3.21 µg/g of copper with the uncertainty 0.14, and with it 4.28 with 1.08. The first is our result. The second stands beside it, for the reader who does not agree.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\mathrm{MAD} = \text{median of } \lvert x_i - \text{median}\rvert$ | @eq:odd-mad | always; it is a definition |
| $s \approx 1.4826\,\mathrm{MAD}$ | @eq:odd-robust-s | the heap looks like a bell, and less than half of the readings are bad |
| $G = \frac{\lvert x_\text{far} - \bar{x}\rvert}{s}$ | @eq:odd-grubbs | always, if the readings are not all equal; $s$ is made from the same readings |
| $G_\text{limit} = \frac{N-1}{\sqrt{N}}\sqrt{\frac{t^2}{N-2+t^2}}$ | @eq:odd-grubbs-limit | the readings come from one bell, and at most one of them is a stranger |
| $G \le \frac{N-1}{\sqrt{N}}$ | @eq:odd-ceiling | always |

No formula of the table can say *why* a value is far out.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | number of readings | @sec:the-value-in-the-middle |
| $\bar{x}$, $s$ | mean and standard deviation of all readings, unit of $x$ | @sec:look-for-the-cause |
| MAD | median of the distances from the median, unit of $x$ | @sec:odd-mad |
| $x_\text{far}$ | the reading that lies farthest from the mean | @sec:odd-farthest |
| $G$ | its distance from the mean in units of $s$, no unit | @sec:odd-farthest |
| $t$ | factor of Student for $N-2$ degrees of freedom and the chance $0.05/N$ on both sides together | @sec:odd-grubbs-test |
| $d$ | distance of the far reading from the mean, unit of $x$ | @sec:odd-ceiling |
| $g$, $L$ | gap of a pair, and distance of the third reading from its middle | @sec:odd-three |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Name four causes of a far value and the trace that each of them leaves. (@sec:look-for-the-cause)
2. How do you test if your reason to strike out a reading is a good one? (@sec:look-for-the-cause)
3. Why can one far reading not pull the median away, and what can? (@sec:the-value-in-the-middle)
4. Why does the limit for $G$ grow with the number of readings? (@sec:how-far-is-too-far)
5. Why can no reading of ten lie more than three standard deviations from the mean? (@sec:a-ceiling-for-every-test)
6. Two of three readings agree. Why is their mean a worse answer than the mean of all three? (@sec:the-price-of-throwing-away)
