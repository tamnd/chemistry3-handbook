---
title: Summary
---

An electrode is a wall that compares, with a meter that takes nearly nothing and a scale that you make yourself. @fig:sen-summary-wall-meter-scale shows what each of the three can spoil.

::: figure fig:sen-summary-wall-meter-scale {fig=a3-11-summary-wall-meter-scale width=1}
The wall, the meter and the scale, and one fault of each. Two buffers find the second. The third needs one more buffer outside the two. Only a sample with the rival in it finds the first.
:::

- *A membrane compares two sides.* It answers to the ratio of the activities, with 59.16 mV for a factor of ten at 25 °C and one charge (@def:sen-ion-selective and @law:sen-slope).
- *There are two electrodes*, because a voltage needs a floor. What moves the floor moves the number (@sec:sen-floor).
- *The sample is its own source.* The selector is the membrane, and the detector is a voltmeter (@sec:sen-five-boxes).
- *Two buffers give zero and slope.* The error is smallest between them and grows outside. A third buffer can say no (@sec:sen-width-of-the-line).
- *One millivolt is 4 percent* of the amount for one charge and 8 percent for two, at every amount (@der:sen-four-percent).
- *The glass has about a hundred million ohms.* The meter needs ten thousand times more, or it loses a part of the voltage (@sec:sen-divider).
- *A rival is added.* Its share is the selectivity coefficient, and the sample decides if this matters (@def:sen-selectivity-coefficient and @law:sen-other-ion).
- *The floor of an electrode* is found in a sample with the rival and without the ion (@sec:sen-if-not-there).
- *A sensor of current counts what arrives.* One percent stays one percent, and it has a zero. It uses up a little of the sample, and its film gets old (@sec:sen-volts-or-amperes).

## The formulas

| Formula | Meaning | Where |
| ------------------------------- | ------------------------------------------ | ---------------- |
| $E = K + \frac{RT\ln 10}{zF}\log_{10} a$ | voltage and activity | @law:sen-slope |
| $u(\text{pH}) = \frac{u}{S}\sqrt{1 + (1-t)^2 + t^2}$ | error of a pH from two buffers | @eq:sen-width |
| $\delta a/a = zF\,\delta E/RT$ | relative error of an amount | @der:sen-four-percent |
| $E_\text{read} = E\,R_\mathrm{m}/(R_\mathrm{m} + R_\mathrm{g})$ | what a meter with a resistance reads | @eq:sen-divider |
| $a_i + K_{ij}\,a_j^{\,z_i/z_j}$ | what the electrode feels with a rival | @law:sen-other-ion |

## Five questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What does a glass bulb compare, and why does it say nothing about the number of ions? (@sec:sen-two-faces)
2. A cup has pH 9. Which two buffers do you take, and why? (@sec:sen-width-of-the-line)
3. A drawer meter shows a tenth of the voltage of a pH stick. Where are the other nine tenths? (@sec:sen-divider)
4. In which kind of solution does a pH stick read too low, and why always too low? (@sec:sen-wrong-guest)
5. Why does an oxygen sensor need moving water, and a pH stick not? (@sec:sen-eats)
