---
title: The table of waves
---

All steps but one need the waves. So this table is the heart of the output, and it deserves a careful look. Where does it come from, and why does no line of it agree with the measured band?

## From a curvature to a wave {#sec:ens-curvature}

Push one atom of a molecule at its minimum. A force pushes it back. For a small push the force grows with the push, and the constant between them is a second derivative of $E$, a *curvature*. The program computes one for each pair of the $3N$ directions of the atoms, in small steps or by a formula. The square table of them is the Hessian $\mathsf B$ of Chapter 4.

::: figure fig:ens-from-bend-to-wave {fig=q2-06-from-bend-to-wave width=1}
Three boxes from a curve to a wave, for the measured curve of $\ce{N2}$. The curvature at the bottom is 2295 N/m, the reduced mass is 7.00 u, and the square root of curvature over mass gives 2359 cm⁻¹ [@huberherzberg2026].
:::

For two atoms the rest is one line:
$$ \tilde\nu = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}, $$ {#eq:ens-wave}
with the curvature $k$ and the reduced mass $\mu$. For more atoms each curvature is divided by the root of the two masses, and a program finds the special directions of the table in which all atoms swing with one beat. P5 has done this by hand for water (@law:nmd-secular, @sec:nmd-computer).

Two lessons are in the square root. First, a curvature that is 4 % too large makes a wave only 2 % too large. Second, *masses come in only here*. The valley does not know them. If you want the waves of heavy water, you need no new calculation of electrons, only the old table and another mass. One problem uses this.

::: figure fig:ens-six-not-waves {fig=q2-06-six-that-are-not-waves width=1}
Six motions of a water molecule that are no vibrations: three flights and three turns of the whole body. No spring pulls it back, so their curvature is zero. A program must take them out of the table.
:::

In a real output these six are never exactly zero. They may stand there as 0.0 or 7 or even 15 cm⁻¹. This is the noise of the calculation, printed for free. *Look at it.* If the six numbers are small, the noise in your lowest true wave is small, too. If one of them has the size of your lowest wave, you do not know that wave.

::: figure fig:ens-check-count-the-modes {fig=q2-06-check-count-the-modes width=1}
Molecules and the number of their waves, for the first question.
:::

## The dance of water {#sec:ens-modes-of-water}

::: figure fig:ens-modes-of-water {fig=q2-06-modes-of-water width=1 interactive=modes-of-water}
@@caption modes-of-water@@
:::

@@text modes of water: names, numbers@@

## Two gaps, not one {#sec:ens-two-gaps}

Now compare. The computed waves of water lie above the measured bands, all three of them. Is the method bad? Partly. But a part of the gap has nothing to do with the method.

::: figure fig:ens-too-high-and-why {fig=q2-06-too-high-and-why width=1}
@@caption too-high-and-why@@
:::

*The first gap is the method.* Hartree-Fock makes bonds too stiff, and the waves come out much too high. A functional does better. To see this gap, you must compare like with like: the computed *harmonic* wave with the measured *harmonic* wave. The measured harmonic wave is the curvature at the bottom of the true curve, and people get it from many lines of a spectrum together.

*The second gap is the curve.* The formula puts a parabola into the valley. The true curve of a stretch is flatter on the far side, so its levels lie closer together. The band that you see in a spectrum is the step from the first to the second level, and it lies lower than the harmonic wave (@sec:shk-shorter-steps). For the stretches of water this gap is about 180 cm⁻¹, and for the bend it is 54 cm⁻¹ [@cccbdb2022; @cccbdbfundamentals2022]. *A perfect method would have it too.*

So a computed harmonic wave that hits the band exactly is no triumph. Two errors have cancelled there. Chapter 10 multiplies the computed waves by one factor to close both gaps in the mean, and it tells how good that is.

::: misconception mis:ens-wave-is-band (A good program gives the measured band)
**The idea.** The computed wavenumber should equal the band in the spectrum. If it does not, the calculation is bad.

**Why it feels right.** Both are called "frequency", both are in cm⁻¹, and they stand beside each other in many tables.

**What is wrong.** They are two different things. The program gives the curvature at one point, turned into a wave. The spectrum gives the distance of two levels in a curve that is no parabola. We found no study of learners about this. @sec:ens-two-gaps splits the difference in two.

**A test.** Look at the number of a book for $\ce{N2}$: 2359 and 2330 cm⁻¹ [@huberherzberg2026]. Which is the band and which is the curvature? If you can say why one is higher, you have it.
:::

Do these gaps spoil the thermochemistry? Look at the steps. The entropy of a stiff wave is nearly zero with or without an error. The zero-point energy feels it: a wave that is 180 cm⁻¹ too high adds 1.1 kJ/mol. In a reaction a part of it cancels, because both sides have too much. That is why the next section can hope for a good constant.

::: check chk:the-table-of-waves
1. Use @fig:ens-check-count-the-modes. How many waves has each molecule, and which rule did you use for the line of atoms?
2. The six numbers that should be zero are 3, 5, 6, 11, 14 and 22 cm⁻¹ in an output. Its lowest wave is 31 cm⁻¹. What do you think of this wave?
3. A computed harmonic wave lies *below* the measured band of a stretch. What does this say about the method?
:::
