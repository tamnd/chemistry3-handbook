---
title: Summary
---

Look at @fig:gue-summary. Can you tell the chapter with these four pictures and without a formula?

::: figure fig:gue-summary {fig=q1-07-summary-guess width=1}
A guess, its energy over a line, a knob that brings the energy down, and a table of areas that finds the best mixture.
:::

- *What a curve costs.* The energy of any curve in a box is the area under the square of its slope over the area under the square of its height (@eq:gue-steepness). Steep curves are expensive.
- *The bound.* The energy of a guess is an average of the true levels. So no guess lies below the lowest level (@law:gue-variational).
- *The square.* A wrong share $\epsilon$ in the curve costs only $\epsilon^2$ in the energy (@der:gue-square-of-the-error). This is why a poor guess can have a good energy.
- *One knob.* Compute the energy with a number left open, and go to the lowest place (@alg:gue-one-knob). One bell for hydrogen gives −0.424 $E_\mathrm{h}$, and the right value is −0.5 (@ex:gue-one-bell).
- *The family.* The method finds the best member of a family and never more. A bell has no tip, whatever its width (@sec:gue-bell-wrong).
- *Mixtures.* For a mixture of given functions you need no search. The best one is an eigenvector of a table of areas, and its energy is the eigenvalue (@der:gue-two-equations).
- *More functions.* One more function lowers the energy or leaves it (@thm:gue-more-functions). A bad function can be of great help, as the narrow bell is (@ex:gue-two-bells).
- *Overlap.* Functions with an overlap are axes that lean. You put the overlap into the equation, or you make the axes square first (@sec:gue-make-square).
- *What the energy hides.* A quantity from a place where the electron seldom is can still be wrong when the energy is good (@sec:gue-what-energy-hides).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $E[\phi] = \frac{\int\phi\hat H\phi\,\mathrm{d}\tau}{\int\phi^2\,\mathrm{d}\tau} \ge E_1$ | @eq:gue-variational | any guess that obeys the rules, with the right operator |
| $\frac{E}{E_1} = \frac{L^2}{\pi^2}\frac{\int\phi'^2\,\mathrm{d}x}{\int\phi^2\,\mathrm{d}x}$ | @eq:gue-steepness | flat box, and $\phi$ is zero at the walls |
| $E - E_1 = \frac{\epsilon^2}{1 + \epsilon^2}(E_j - E_1)$ | @eq:gue-square | one wrong state $j$ with the share $\epsilon$ |
| $\frac{E}{E_\mathrm{h}} = \frac32 g - 2\sqrt{\frac{2g}{\pi}}$ | @eq:gue-bell-energy | one bell at a proton, $g$ for lengths in bohr |
| $\mathsf{H}\mathbf{c} = E\,\mathbf{c}$ | @eq:gue-two-by-two | blocks that are normalized and have no overlap |
| $(H_{11} - E)(H_{22} - E) = (H_{12} - ES_{12})^2$ | @eq:gue-determinant | two normalized functions |
| $\mathsf{HC} = \mathsf{SCE}$ | @eq:gue-secular | any number of given functions |

Three numbers are worth knowing by heart: 1.3 percent for the parabola in a box, 15 percent for one bell in hydrogen, and 0.24 for the density of this bell at the nucleus.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\phi$ | a trial function | @sec:gue-cost-of-a-curve |
| $E[\phi]$ | average energy of $\phi$, J, eV or $E_\mathrm{h}$ | @eq:gue-average |
| $E_1, E_2, \ldots$ | the true levels, from below | @law:gue-variational |
| $c_1, c_2, \ldots$ | shares of the states or of the blocks | @eq:gue-mixture |
| $\epsilon$ | share of one wrong state | @eq:gue-square |
| $g$ | exponent of a bell, for lengths in bohr | @eq:gue-bell |
| $\zeta$ | exponent of $\mathrm{e}^{-\zeta r}$, for lengths in bohr | @ex:gue-right-family |
| $H_{ab}$, $\mathsf{H}$ | energy integral of the blocks $a$ and $b$, and their table | @eq:gue-element |
| $S_{ab}$, $\mathsf{S}$ | overlap of the blocks, no unit, and their table | @eq:gue-overlap |
| $\mathsf{C}$, $\mathsf{E}$ | the best mixtures as columns, and their energies | @law:gue-secular |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why can no guess lie below the lowest level? Say it with the marks of a class. (@sec:gue-average)
2. How can a curve that is wrong by a tenth have an energy that is wrong by a hundredth? When is it much worse? (@sec:gue-square)
3. What are the two costs of a bell around a proton, and which one wins for a narrow bell? (@sec:gue-bell)
4. How do you find the best mixture of two functions without a search? (@sec:gue-secular-two)
5. Two functions overlap. What changes in the equation, and how can you get rid of it? (@sec:gue-overlap)
6. Somebody shows you a function with an excellent energy. What do you ask? (@sec:gue-what-energy-hides)
