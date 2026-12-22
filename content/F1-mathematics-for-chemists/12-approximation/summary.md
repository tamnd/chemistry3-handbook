---
title: Summary
---

When is the polonium gone? A straight line said "after 200 days", and 37 percent was still there. The line was a good tool that somebody had carried out of its range. @fig:apx-chapter-map has the four ideas of the chapter, and for each of them the question that finds the range.

::: figure fig:apx-chapter-map {fig=f1-12-chapter-map width=1}
Four ways to make a calculation shorter or safer, how the error of each one behaves, and what to ask before you trust it.
:::

- *The tangent.* Near a point a curve is nearly its tangent. A height, a slope and a step give every value close by (@def:apx-linear).
- *The gap.* It grows like the square of the step. Twice as far from the point means four times as wrong.
- *One more term.* Give the stand-in the same bend as the curve, and the gap grows like the cube. For small steps the first term that you leave out tells you the size of the error.
- *Between two sums.* When the signs of the terms change in turn and the terms get smaller, the true value lies between one sum and the next.
- *The spring.* At the bottom of a valley the slope is zero, so the first term that counts is a square. This is why nearly every bond is a spring for a small stretch, and why it stops being one.
- *Drop and test.* A term is small only beside another term of the same sum. Leave it out, solve, and then compute the term that you dropped with the answer.
- *Put it back.* When the test fails, put the answer into the full equation and solve again. Each round makes the error smaller by a factor that you can compute. When this factor is near one, take the quadratic formula.
- *Lost digits.* The difference of two nearly equal numbers has few good digits. Another form of the same formula, or a series, saves them.
- *Enough is enough.* The largest error decides how many digits you may write. Find it first.

## The formulas and their limits

| Formula | Number | How wrong it is |
| ------------------------ | ------------ | ------------------------------ |
| $f(x_0 + \Delta x) \approx f(x_0) + f'\,\Delta x$ | @eq:apx-tangent | half the bend times $(\Delta x)^2$, for a small step |
| $\mathrm{e}^{-kt} \approx 1 - kt$ | @eq:apx-gap | too low, by less than $(kt)^2/2$ |
| $1 - u + u^2/2$ for $\mathrm{e}^{-u}$ | @eq:apx-three | too high, by less than $u^3/6$ |
| spring for a bond | @eq:apx-spring | about the part $ax$ of the energy, too high on a stretch |
| $h \approx \sqrt{K_\mathrm{a}c}$ | @eq:apx-half | too high by about half of the share $f$ that has split |
| steps for a weak acid | @eq:apx-factor | each step multiplies the error by $-f/(2(1 - f))$ |
| $a - b$ for nearly equal numbers | @eq:apx-lost | the shares of the errors grow by $a/(a - b)$ |

The first three lines and the last one are mathematics. In the line of the spring, $a$ says how narrow the well of the bond is, and the curve itself comes from a simple model of a bond (@eq:apx-well). The lines about the acid leave out the water and the forces between the ions.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $x_0$, $\Delta x$ | the point of the tangent, and the step away from it | @sec:the-tangent-stands-in |
| $u$ | here the pure number $kt$ | @sec:one-more-term |
| $k_\mathrm{s}$ | stiffness of a spring, N/m | @sec:one-more-term |
| $h$ | number of the $\ce{H3O+}$ in mol/L | @sec:which-term-may-go |
| $s$ | number of the short formula, $\sqrt{K_\mathrm{a}c}$ | @sec:which-term-may-go |
| $f$ | share of an acid that has split; elsewhere any function | @sec:which-term-may-go |
| $\delta$ | uncertainty of a number, as a share of it | @sec:digits-that-die |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. A tangent is wrong by 0.5 percent one hour after the start. How wrong will it be after three hours, about? (@sec:the-tangent-stands-in)
2. Which two numbers of a curve must a tangent have? What does the next term add? (@sec:one-more-term)
3. Why does a bond behave like a spring, although nobody has put a spring into it? (@sec:one-more-term)
4. "$x$ is small, so I leave it out." Which question do you ask, and how do you test the answer? (@sec:which-term-may-go)
5. In which glass is the short formula for ethanoic acid better, the concentrated or the dilute one? Why? (@sec:which-term-may-go)
6. Why can two formulas that are equal on paper give different numbers on one calculator? (@sec:digits-that-die)
