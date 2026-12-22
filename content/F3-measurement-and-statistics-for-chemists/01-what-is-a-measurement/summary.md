---
title: Summary
---

How much of 0.0775 mm do you believe? We needed five questions to answer that. @fig:val-summary-map puts them in a row, with what each of them gave for the paper of B. G.

::: figure fig:val-summary-map {fig=f3-01-summary-map width=1}
From a question to a result, with the paper of B. G. as the example. Each step can spoil the result, and none of them can be seen in the digits. Data: [@youden1984, Table 1].
:::

- *A number times a unit.* A measurement asks how many times a unit goes into a thing. With another unit you get another number, and the quantity stays (@def:val-quantity-value). A temperature in °C and a grade in school have no true zero, so twice the number is not twice the thing.
- *The measurand.* Before the first reading, say which thing, which property and which conditions (@def:val-measurand). Water at 18 °C and water at 25 °C have two densities, and a better instrument does not help a question that leaves the temperature out.
- *The step.* A display that rounds hides up to half a step on each side. Its standard uncertainty is $d/\sqrt{12}$, which is 0.29 of a step (@der:val-step). When the readings spread over many steps, the step is not your problem.
- *The zero and the factor.* The difference of two displays loses a wrong zero, and a quotient of two differences also loses a wrong factor (@der:val-offset). This holds only as long as the zero does not walk between the two weighings.
- *The range.* An error is the distance to the true value, and you do not know it. The uncertainty says how large it typically is. A mistake is a slip, and no uncertainty covers it (@def:val-error).

So here is the answer. One sheet of this book, pressed by hand, is 0.0770 mm thick, with a standard uncertainty of 0.0006 mm. You may believe the first 7. The second one is good to about one unit. The digit behind it is only a hint. Youden came to the same for the whole class. The mean of its 95 results is 0.07709 mm, and he lets a mathematician say that "we cannot be sure that the second seven in 0.07709 is correct" [@youden1984, page 31].

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\text{quantity} = \text{number} \times \text{unit}$ | @eq:val-number-times-unit | zero means "nothing there"; for °C it holds only for differences |
| $u = \frac{d}{\sqrt{12}}$ | @eq:val-step | the display rounds, and nothing is known about the place within the step |
| $R = c\,m + z$ | @eq:val-display | the two faults of the scale are the same for each mass |
| $R_2 - R_1 = c\,m$ | @eq:val-difference | zero and factor are the same in both weighings |

The first is a definition. The third is a model of a scale, and a real one can be worse: some scales show too much in the middle of their range and too little at the end.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $d$ | step of a display, with the unit of the reading | @sec:reading-a-scale |
| $R$ | reading, what the display shows | @sec:reading-a-scale |
| $u$ | standard uncertainty, same unit as the result | @sec:reading-a-scale |
| $K$ | number of pieces into which a step is cut, no unit | @sec:reading-a-scale |
| $m$, $m_\mathrm{c}$ | mass of the thing on the pan, and of its container, g | @sec:zero-and-difference |
| $c$ | factor of a scale, no unit; it is 1 for a good one | @sec:zero-and-difference |
| $z$ | zero of a scale, the display of the empty pan, g | @sec:zero-and-difference |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. A result changes from 0.0775 to 77.5. Did anything get better? (@sec:a-number-times-a-unit)
2. Two good laboratories disagree about the thickness of a paper. Name a reason that is not an error. (@sec:what-exactly-do-you-mean)
3. Forty equal readings: what do they tell you, and what do they hide? (@sec:reading-a-scale)
4. Why do chemists weigh the empty container, when its mass interests nobody? (@sec:zero-and-difference)
5. Why can nobody write the error of a measurement beside the result? (@sec:a-result-is-a-range)
6. What does a second scale with more digits promise, and what does it not promise? (@sec:wrong-about-measurements)
