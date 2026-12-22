---
title: Summary
---

One rod gave 100 results, and none of them is the right one. @fig:sca-summary-map has the whole way in one picture, from the readings to the line on the label.

::: figure fig:sca-summary-map {fig=f3-03-summary-map width=1}
The label for the rod, at last. (a) The readings make a crowd with the width $s$. You see 99 of the 100, because the lone 0.082 is off the scale. (b) The mean of all of them has a crowd of its own, $\sqrt{N}$ times narrower. (c) A push that all readings share is in neither of the two, and more readings do not show it. Numbers: [@youden1984, Table 6].
:::

- *The histogram.* Many readings make a shape, and the shape is steadier than any reading. The bins are your choice, so try two or three widths (@def:sca-histogram).
- *The standard deviation.* It is a typical distance from the mean. The squares make the sign go away, and they add when scatters come together. The sum is divided by $N - 1$, because the mean was taken from the same readings (@def:sca-standard-deviation).
- *The bell.* When many small causes add up, the readings follow one curve. Two thirds lie within one $s$ of the mean, and 19 of 20 within two (@mod:sca-bell). Many real crowds are only near to it, and some are not.
- *The mean of many.* It scatters by $s/\sqrt{N}$. Four times the work halves the scatter, and one more digit costs a hundred times the work (@law:sca-mean-of-many).
- *The uncertainty of $s$.* From three readings $s$ is uncertain by half, and from fifty by a tenth. Old readings of the same method help.
- *What repeating cannot do.* An error that all readings share stays in the mean, whole. The packages of coins differ by three and a half times what the law foretells.

And the label? The mean is 0.0678 percent of magnesium, and $s/\sqrt{100}$ is 0.0003 percent. That is all that the scatter can tell us. It is not the last word, because it says nothing about a shared push. Chapter 4 looks for one.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\bar{x} = \frac{x_1 + \dots + x_N}{N}$ | @eq:sca-mean | always; it is a definition |
| $s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{N-1}}$ | @eq:sca-standard-deviation | always, for two readings or more; it is a definition |
| $s_\mathrm{sum}^2 = s_1^2 + s_2^2$ | @eq:sca-squares-add | the two readings do not depend on each other |
| $u(\bar{x}) = \frac{s}{\sqrt{N}}$ | @eq:sca-mean-of-many | no reading depends on another; a shared error is not in it |
| $\frac{u(s)}{s} \approx \frac{1}{\sqrt{2(N-1)}}$ | @eq:sca-s-of-s | readings from a bell, and $N$ not too small |
| $s_\mathrm{means}^2 = s_g^2 + \frac{s^2}{N}$ | @eq:sca-shared-part | groups of $N$ readings, each group with one push of its own |

The first two are definitions, and no measurement can show them wrong. The others rest on assumptions about the readings. When a foretold scatter and a found one do not fit, one of the assumptions is wrong, and that is worth knowing.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | number of readings, no unit | @sec:a-typical-distance |
| $x_i$ | reading number $i$, with its unit | @sec:a-typical-distance |
| $\bar{x}$ | mean of the readings, same unit | @sec:a-typical-distance |
| $s$ | standard deviation of the readings, same unit | @sec:a-typical-distance |
| $\sigma$ | the standard deviation that endless readings would give, same unit | @sec:how-well-do-you-know-s |
| $e_1$, $e_2$ | distances of two readings from their true means, same unit | @sec:the-mean-of-many |
| $u(\bar{x})$ | standard uncertainty of the mean, here $s/\sqrt{N}$, same unit | @sec:the-mean-of-many |
| $s_g$ | scatter of the pushes that whole groups share, same unit | @sec:what-repeating-cannot-do |
| $b$ | a push that is the same for all readings, same unit | @sec:what-repeating-cannot-do |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. You draw the same readings with two widths of bins and see one hill, then two. What do you believe? (@sec:one-hundred-analyses)
2. Why does a sum of squares about the mean of the sample come out too small? (@sec:a-typical-distance)
3. Where does a bell come from, and how can you get a crowd that is no bell? (@sec:where-the-bell-comes-from)
4. Which number falls when you take more readings, $s$ or $s/\sqrt{N}$, and what does each of them say? (@sec:the-mean-of-many)
5. Three readings agree to the last digit. What do you know about the scatter? (@sec:how-well-do-you-know-s)
6. What do you change, if you want to find an error that all your readings share? (@sec:what-repeating-cannot-do)
