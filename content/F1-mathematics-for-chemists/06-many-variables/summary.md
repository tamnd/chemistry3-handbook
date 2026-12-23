---
title: Summary
---

A steel bottle is full of water up to the cap and gets 10 kelvin warmer. The answer is 70 bar, and it came from two tables that know nothing of a closed bottle. One said how water grows in the open air. The other said how it gives way under pressure. To join them you had to say each time what was held. @fig:var-chapter-map has the four ideas that you need for it.

::: figure fig:var-chapter-map {fig=f1-06-chapter-map width=1}
The four ideas of the chapter, and what to ask in each of them.
:::

- *A slope with a small letter.* A quantity with two inputs is a surface. Hold one input, and you walk along a cut with an ordinary slope (@def:var-partial). The small letter says what you hold, and another letter means another slope.
- *Small steps add.* The total change is slope times step for each input, added up. A step ten times smaller has a tenth of the error in percent.
- *The third slope.* Two of the three slopes of a gas law give the third, with a minus sign that is easy to lose.
- *State and path.* A state function has one value in each state. Heat and work have none. They belong to the way.
- *The test.* A small step $a\,\mathrm{d}x + b\,\mathrm{d}y$ belongs to a function only if the slope of $a$ with $y$ equals the slope of $b$ with $x$.
- *Two heat capacities.* With the pressure held, part of the heat goes into lifting the piston. For an ideal gas this part is $nR$ for each kelvin.
- *Flat points.* At the lowest point inside the range all slopes are zero. Zeros by themselves can also mean a top or a pass, and the curvatures decide.
- *The best line.* The line of least squares is such a lowest point, with the constant and the slope of the line as the two inputs.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\mathrm{d}p = \left(\frac{\partial p}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial p}{\partial V}\right)_T \mathrm{d}V$ | @eq:var-total | in the limit of small steps, on a surface without edges |
| three slopes in a ring give $-1$ | @eq:var-cyclic | two of the three quantities decide the third |
| $\left(\frac{\partial p}{\partial T}\right)_V = \alpha_V/\kappa_T$ | @eq:var-bottle | for each pure substance; the numbers change with the state |
| the order of two slopes does not matter | @eq:var-schwarz | the second slopes have no jumps |
| the test of a small step | @eq:var-exact-test | everywhere on a map without holes |
| $C_p - C_V = nR$ | @eq:var-cp-cv | ideal gas |
| from one small letter to another | @eq:var-bridge | always, if the slopes exist |
| both slopes zero | @eq:var-flat-point | the point lies inside the range, not at an edge |
| $ac > b^2$: bowl | @thm:var-bowl-or-pass | $a > 0$, at a flat point |

Most of these lines hold for steel and for sea water, since no gas law is in them. The one line that needs an ideal gas says so.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\left(\frac{\partial f}{\partial x}\right)_y$ | slope of $f$ with $x$ while $y$ is held, unit of $f$ over unit of $x$ | @sec:a-surface-and-its-cuts |
| $\mathrm{d}f$ | total change of $f$ in a small step, unit of $f$ | @sec:a-small-total-change |
| $\alpha_V$ | share by which a volume grows for each kelvin, $\mathrm{K^{-1}}$ | @sec:var-alpha-kappa |
| $\kappa_T$ | share by which a volume shrinks for each bar, $\mathrm{bar^{-1}}$ | @sec:var-alpha-kappa |
| $C_V$, $C_p$ | heat capacity with the volume or the pressure held, J/K | @sec:what-is-held |
| $Q(A, B)$ | sum of squares of a line, unit of $y$ squared | @sec:var-best-line |
| $a$, $b$, $c$ | the three curvatures at a flat point | @sec:var-pass |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. "The pressure rises by 4 mbar for each kelvin." Which word is missing, and for which gas in which vessel could it be true? (@sec:a-surface-and-its-cuts)
2. Why may you add two steps although the gas makes them at the same time? (@sec:a-small-total-change)
3. A bottle full of water is much more dangerous in the sun than one with a bubble. Tell it with the two steps, and without a formula. (@sec:a-small-total-change)
4. How do you see from a small step that there is no function behind it? (@sec:state-or-path)
5. Why does a gas under a free piston need more heat for one kelvin? For which substances can you forget the difference? (@sec:what-is-held)
6. Your feet feel no slope in any direction. Name three places where you could be. (@sec:the-lowest-point)
