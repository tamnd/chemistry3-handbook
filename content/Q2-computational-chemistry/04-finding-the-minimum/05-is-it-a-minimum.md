---
title: Is it a minimum?
---

The walker feels no slope any more. Is she in the village? She may have stopped too early, because the ground is nearly flat. Or she stands on a ridge, exactly on the line where the ground falls to both sides. In this section you learn to tell these three cases apart.

## When to stop {#sec:min-when-to-stop}

A slope is never exactly zero in a computer. So somebody has to say what counts as zero. Here is the walk of the bad water molecule from @fig:min-nine-numbers, by a real optimizer. All numbers are from Hartree-Fock with cc-pVDZ.

| Calculation | $\ce{O-H}$ in pm | Angle | $E$ in $E_\mathrm{h}$ | Above the end, kJ/mol | Largest slope, $E_\mathrm{h}$/bohr |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 120.00 | 90.0° | −75.94305 | 220.6 | 0.19558 |
| 2 | 104.49 | 92.7° | −76.00796 | 50.1 | 0.12752 |
| 3 | 81.84 | 114.3° | −75.97803 | 128.7 | 0.26459 |
| 4 | 92.80 | 113.0° | −76.02474 | 6.1 | 0.04180 |
| 5 | 94.10 | 99.4° | −76.02616 | 2.3 | 0.01368 |
| 6 | 94.31 | 104.9° | −76.02703 | 0.06 | 0.00483 |
| 7 | 94.53 | 104.7° | −76.02705 | 0.01 | 0.00140 |
| 8 | 94.63 | 104.6° | −76.02705 | 0.00 | 0.00001 |
| 9 | 94.63 | 104.6° | −76.02705 | 0.00 | 0.00000 |

Read it as a story. The second step was too long. The bonds went from too long to much too short, and the energy *rose* by 79 kJ/mol. The program compared this with its promise and made its circle of trust smaller. It had also learned a lot about the stiffness of the bond. From then on it goes fast.

Look at the last lines too. The energy is at rest first, then the length, then the angle. This is no accident. At the bottom of a valley the ground is flat, so an error of the place hardly shows in the height. An energy that has settled does not prove that the shape has.

::: definition def:min-convergence (Convergence criterion) {lean="none: a definition, with nothing to prove"}
A **convergence criterion** is a mark below which a number counts as zero. An optimization has settled when the slopes, the last step and the last change of the energy are all below their marks.
:::

The program that made this table asks for five marks at once: the change of the energy below 0.000001 $E_\mathrm{h}$, the largest slope below 0.00045 and the mean one below 0.0003 $E_\mathrm{h}$/bohr, the largest step of an atom below 0.18 pm and the mean one below 0.12 pm [@geometricdocs2026]. Many other programs have marks of the same size.

::: figure fig:min-when-to-stop {fig=q2-04-when-to-stop width=1}
The walk of water, calculation by calculation. The largest slope and the change of the energy fall below their marks, each at its own time.
:::

::: example ex:min-left-over (What is left over?)
*A walk stops with a slope $g$ along a direction of curvature $b$. How far away is the bottom, and how much lower is it?*

*From the step of Newton.* The bottom is at the distance $g/b$, and the energy above it is the area of a small triangle, $\tfrac{1}{2} g \times g/b$:
$$ \Delta x = \frac{g}{b}, \qquad \Delta E = \frac{g^2}{2b}. $$ {#eq:min-left-over}

*A stiff direction.* The $\ce{O-H}$ bond of water has a curvature near 0.62 $E_\mathrm{h}$/bohr². With the slope of the mark, 0.00045, the bottom is 0.0007 bohr away. That is 0.04 pm, and nobody will ever measure it.

*A soft direction.* Two molecules that lean on each other, or a long chain, have directions with a curvature of 0.001 or less. The same slope leaves you 0.45 bohr from the bottom, which is 24 pm. The energy is wrong by $0.00045^2/0.002 = 0.0001$ $E_\mathrm{h}$, or 0.3 kJ/mol.

*Compare.* The same mark is strict for a stiff bond and loose for a soft contact.
:::

So the marks of a program are good for small and stiff molecules. For a floppy one, make them ten times smaller and look if the shape moves. @fig:min-too-early shows what a loose mark can do.

::: figure fig:min-too-early {fig=q2-04-stopped-too-early width=1}
Ethanol walks in plain coordinates $x$, $y$ and $z$, HF/STO-3G, computed here. With marks for the slopes and the steps about six times as wide the walk would end after 9 calculations, 0.7 kJ/mol above the place that it reaches after 37.
:::

## A molecule on a ridge {#sec:min-straight-water}

At the start of the chapter you wrote down a letter. Here is what the program did with the straight molecule.

| Calculation | $\ce{O-H}$ in pm | Angle | $E$ in $E_\mathrm{h}$ | Largest slope, $E_\mathrm{h}$/bohr |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 95.00 | 180.0° | −75.96982 | 0.03057 |
| 2 | 92.20 | 180.0° | −75.97129 | 0.00383 |
| 3 | 92.51 | 180.0° | −75.97131 | 0.00034 |
| 4 | 92.48 | 180.0° | −75.97131 | 0.00000 |

Four calculations, all five marks passed, and the message at the end says that the walk has settled. The molecule is still straight. The answer is B. And its energy is −75.97131 $E_\mathrm{h}$, which is 146 kJ/mol *above* the bent molecule.

::: figure fig:min-straight-water {fig=q2-04-straight-water-stays width=1}
The start and the end of the straight molecule. No force points to the side. The two arrows show the motion that would lead down.
:::

Why did it not bend? Ask in which direction. A straight molecule can bend up or down, to the front or to the back, and all of these are equally good. No direction has a reason, so the force to the side is exactly zero. The molecule stands on the line of a ridge like a pencil on its tip. The program finds no slope, and the walk ends.

Here is the general trap. If the start has a symmetry, the forces have the same symmetry, and the walk keeps it to the end. A flat start of ammonia stays flat, a planar start of a ring stays planar. The gas ammonia burns skin and eyes and is toxic to breathe [@pubchemammonia2026], and here it is only a shape.

::: misconception mis:min-small-forces (Small forces prove a minimum)
"All forces are zero, so the molecule has found its shape." It sounds right, because a ball that lies still usually lies in a hollow. But the forces are also zero on a pass and on a top. The straight water of @sec:min-straight-water has forces below 0.00001 and is 146 kJ/mol too high. We expect this error from everybody who has seen only walks that ended well. We found no study about it.
:::

## All curvatures up {#sec:min-all-up}

The slope cannot tell a hollow from a ridge. The curvatures can (@fig:min-bowl-ridge-top). You know the rule for two directions from F1 (@thm:var-bowl-or-pass). For many directions it is the same, and the main directions of the Hessian do the work: along each of them the ground bends up or down, and none of them mixes with another.

::: figure fig:min-bowl-ridge-top {fig=q2-04-bowl-ridge-top width=1}
Three lands with slope zero in the middle. Left, all directions go up. In the middle, one goes down. Right, both go down.
:::

::: definition def:min-minimum (Minimum) {lean="none: a definition, with nothing to prove"}
A shape is a *minimum* of the energy if all slopes are zero and all curvatures along the main directions are above zero. Leave out the motions of the whole molecule: three shifts, and three turns, or two for a molecule on a straight line.
:::

Why leave them out? If the whole molecule flies or turns, its energy does not change at all. These directions are flat for ever and say nothing about the shape. So $N$ atoms have $3N - 6$ directions that count, and a straight molecule has $3N - 5$. For bent water these are three, for the straight one four.

Programs do not print the curvatures themselves. They divide them by the masses and give the result as the wavenumber of a vibration, because the spring and the mass together make the pace of a swing (@def:eig-mode). For the test only the sign counts. If the curvature is below zero, the root of it does not exist among the ordinary numbers. Programs then print the wavenumber with a minus sign, or with the letter i for "imaginary".

::: figure fig:min-list-of-waves {fig=q2-04-list-of-waves-as-a-test width=1}
The wavenumbers of three ends in cm⁻¹. HF/cc-pVDZ, computed here. Bent water has none below zero, flat ammonia has one, and straight water has two.
:::

::: example ex:min-test-of-water (Two lists)
*Both walks of water ended with forces near zero. Which end is a minimum?*

*The bent end.* The program lists 1776, 4113 and 4212 cm⁻¹. Three numbers for $3 \times 3 - 6 = 3$ directions, and all are above zero. It is a minimum.

*The straight end.* The list is −1769, −1769, 4285 and 4702 cm⁻¹. Four numbers for $3 \times 3 - 5 = 4$ directions, and two have a minus. It is no minimum. Along two directions the ground falls, and both are equally steep. They are the bend up and down and the bend to the front and to the back.

*Compare with a real molecule.* The spectrum of water has 1595, 3657 and 3756 cm⁻¹ [@cccbdb2022]. The list of the bent end is too high by 11 to 13 percent. Chapter 6 says why, and what one does about it.
:::

This check has a price. It needs all curvatures, and it often costs more than the whole walk. Do it anyway. A structure without it is a claim.

## Push it off {#sec:min-push}

What do you do with a molecule on a ridge? You push it, as you would push a pencil. Change the angle from 180° to 179° and begin again.

::: figure fig:min-push {fig=q2-04-push-it-off-the-ridge width=1 interactive=push-it-off-the-ridge}
The way down after a push of one degree. Angle and energy against the number of the calculation. On a screen you go through the walk and see the molecule at each step.
:::

One degree is enough. At first nearly nothing happens. The program is busy with the bonds, and the angle moves by one degree. Then the bend doubles with each step: 2, 4, 8, 16, 31 and 57 degrees away from the line. After thirteen calculations the molecule is the same as the one that began bent, to 0.001 kJ/mol. On a ridge the slope grows as you leave it, so each step can be about as long as the whole way before it.

In the list of a bad end the program also prints *how* the atoms move in the swing with the minus sign. That is the direction to push. So the repair can be written down.

::: algorithm alg:min-test (Prove the end)
1. Let the walk settle.
2. Compute the wavenumbers at the end, with the same method and the same set of functions.
3. Count them. There must be $3N - 6$, or $3N - 5$ on a straight line.
4. If all are above zero, write "minimum, no imaginary wavenumber" into your notes, and print the lowest one.
5. If one has a minus sign, move all atoms a little along its motion and begin again with rule 1.
:::

Rule 2 has a sharp edge. Curvatures belong to a flat place. If you compute them with another method, that place is not flat for the new method, and the list means little.

::: check chk:min-is-it
1. Which of the four lists in @fig:min-check-minimum belong to a minimum?
2. A walk has settled. The lowest wavenumber is −15 cm⁻¹, and all others are above 200. Give two possible reasons.
3. Why has a straight molecule one direction more than a bent one with the same number of atoms?
4. A colleague starts every molecule from a symmetric drawing "to save time". What do you tell him?
:::

::: figure fig:min-check-minimum {fig=q2-04-check-minimum-or-not width=1}
The ends of four walks and the list of wavenumbers in cm⁻¹ that was printed for each. The lists are invented.
:::
