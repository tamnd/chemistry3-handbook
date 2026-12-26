---
title: Summary
---

The report says "not detected". It does not say that there is nothing. It says how far somebody could see, and a good report says it with a number. @fig:trc-summary has the whole road on one page.

::: figure fig:trc-summary {fig=e2-13-summary-trace width=1}
From the field to the sentence. For each stop the error that it can make, and what shows it. Read it from the left when you plan, and from the right when you read a report. A drawing.
:::

- *Blanks* are bottles with nothing in them. The bench blank, the trip blank and the field blank each go a different part of the road (@sec:trc-blanks).
- *A blank is a witness* and not a number to subtract. Dirt falls in grains, and not the same into each bottle (@sec:trc-blanks).
- *The detection limit* comes from the scatter of the blanks and not from their mean: $c_\mathrm{L} = 3s/\text{slope}$ (@ex:trc-limit).
- *The reporting limit* lies higher. From there on the laboratory writes a number (@sec:trc-two-lines).
- *When the limit falls*, more is found, even if the water stays the same. Compare two years with one ruler (@sec:trc-limit-moves).
- *The sample* is often the largest error. A trace sits in a few grains, and a spoon can miss them all with the chance $\mathrm{e}^{-n}$ (@sec:trc-one-gram).
- *A plan* fits one question. One day in six is good for the mean of the year and bad for the worst day (@sec:trc-days).
- *A value below the limit* is a result and no number (@def:trc-censored). Zero, half the limit and the limit are three inventions.
- *What you may say:* a range for the mean, the median, a share above a line, the highest value (@sec:trc-allowed).
- *Many sensors* mend the scatter and never the shift (@law:trc-mean). For the shift you need a neighbour that is right.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $c_\mathrm{L} = 3s/\text{slope}$ | @eq:trc-limit | $s$ comes from blanks that went the whole way, and there are enough of them |
| $P_0 = \mathrm{e}^{-n}$ | @ex:trc-one-grain | the grains lie about by chance, and the spoon is a small part of the bag |
| $E = \sqrt{b^2 + s^2/n}$ | @eq:trc-mean | all have the same shift, and their scatters know nothing of each other |
| $c = 0.524\,c_\text{box} - 0.0862\,H + 5.75$ | @eq:trc-correction | for this make of box, for daily means, for dust like that of the test |

## What goes wrong, and what helps

| You read or do | The trap | What helps |
| --- | --- | --- |
| "Not detected." | it is read as zero | ask: below which number? |
| "Found in 785 works, and before in 115." | two rulers | count both with the worse limit |
| "The mean is 0.62." | somebody typed zeros | compute it twice, and give the range |
| "1.4372 µg/L" | digits are taken for truth | look for the blank and the uncertainty |
| "We subtracted the blank." | dirt is taken for a fixed amount | ask how far the blanks scatter |
| "Three samples, all clean." | the spoon is taken for the field | ask how large a spot could have been missed |
| "Forty boxes say the same." | agreement is taken for truth | ask what they have in common |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $c_\mathrm{L}$ | detection limit as a concentration, µg/L or ng/L | @eq:trc-limit |
| $s$ | standard deviation of the blanks, or of single readings, in the unit of the reading | @ex:trc-limit, @eq:trc-mean |
| $n$ | number of rare grains that you expect, or number of readings | @sec:trc-one-gram, @eq:trc-mean |
| $P_0$ | chance to have none of the rare grains in the spoon | @ex:trc-one-grain |
| $b$ | shift that all readings share, µg/m³ | @eq:trc-mean |
| $E$ | typical error of the mean, µg/m³ | @eq:trc-mean |
| $H$ | relative humidity in the box, percent | @eq:trc-correction |
| < 4 ng/L | a value below the limit of 4 ng/L | @def:trc-censored |

## Six questions for tomorrow

Close the book and answer them a day from now. The section in brackets has the answer.

1. What does a field blank catch that a trip blank does not? (@sec:trc-blanks)
2. The blanks are high, but they are all the same. Is the detection limit good or bad? (@sec:trc-hills)
3. One laboratory says 0.8, and one says "below 1". Who made the mistake? (@sec:trc-two-lines)
4. You expect one flake in your spoon. How often do you miss it? (@sec:trc-one-gram)
5. Ten values, five of them below 1. What is the mean? (@sec:trc-gaps)
6. A hundred cheap sensors show 24, and one good station shows 13. Whom do you believe, and what do you do next? (@sec:trc-hundred)
