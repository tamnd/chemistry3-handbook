---
title: Summary
---

A walk to the best shape has three parts: a start, which you choose, a walk, which the program does, and a test, which nobody may leave out (@fig:min-summary).

::: figure fig:min-summary {fig=q2-04-summary-start-walk-test width=1}
The chapter on one page: start, walk, stop, test, and the name of the method.
:::

- *The lamp.* A program knows one height and $3N$ slopes at a time (@def:min-gradient). All slopes together cost about as much as a few energies.
- *The plain walk.* Go against the slope (@law:min-steepest). The stiffest direction limits the step, and the softest one needs a long one. So the walk is slow in a narrow valley.
- *The walk that learns.* Two slopes give a curvature. From the notes of its own steps the program builds a table of curvatures and jumps to the bottom of the guessed bowl (@law:min-learned).
- *The language.* Lengths, angles and twists tell stiff from soft before the walk begins (@def:min-internal).
- *The stop.* Slope, step and change of energy lie below their marks. In a soft direction the marks may be too wide (@ex:min-left-over).
- *The test.* All curvatures must be above zero (@def:min-minimum). A symmetric start can end on a ridge, with forces of zero.
- *Two owners.* The end belongs to the start (@law:min-near) and to the method. Write "the minimum of HF/def2-TZVP from this start".

## The formulas and their limits

| Formula | Number | It holds when |
| --- | --- | --- |
| $\mathbf s = -t\,\mathbf g$ | @eq:min-steepest | always downhill for a small $t$; settles if $t < 2/b$ for the largest curvature $b$ |
| $b = (g' - g)/s$ | @eq:min-two-slopes | the bend is about the same along the whole step |
| $\mathbf s = -\mathsf B^{-1}\mathbf g$ | @eq:min-newton | the land is a bowl; on a ridge it leads up |
| $\mathsf B\,\mathbf s = \Delta\mathbf g$ | @eq:min-secant | a demand on a guess, for the last step only |
| $\Delta x = g/b$, $\Delta E = g^2/2b$ | @eq:min-left-over | near the bottom, along one main direction |

## Symbols

| Symbol | Meaning and unit | Where |
| --- | --- | --- |
| $\mathbf x$ | the list of all coordinates, bohr | @sec:min-lamp |
| $\mathbf g$ | gradient, the slopes, $E_\mathrm{h}$/bohr | @def:min-gradient |
| $\mathbf F$ | force, $-\mathbf g$, $E_\mathrm{h}$/bohr | @def:min-gradient |
| $\mathbf s$ | the step, bohr | @law:min-steepest |
| $t$ | factor of the step, bohr²/$E_\mathrm{h}$ | @law:min-steepest |
| $b$, $\mathsf B$ | curvature and the table of curvatures, $E_\mathrm{h}$/bohr² | @def:min-hessian |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What does a program know about the surface at one structure, and what not? (@sec:min-lamp)
2. Which direction sets the longest step, and which one sets the number of steps? (@sec:min-how-long)
3. How can a walker learn a curvature without paying for it? (@sec:min-learned)
4. Why is a twist a bad thing in $x$, $y$ and $z$? (@sec:min-names)
5. A walk has settled. Which further calculation do you need, and what must come out? (@sec:min-all-up)
6. Name the two owners of a minimum. (@sec:min-of-a-method)
