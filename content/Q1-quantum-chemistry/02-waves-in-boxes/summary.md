---
title: Summary
---

Look at @fig:box-summary-box. Can you tell the chapter with these four pictures and without a formula?

::: figure fig:box-summary-box {fig=q1-02-summary-box width=1}
The equation as a bend, the levels of a box, the tail in a wall, and the ring with its pairs.
:::

- *The equation.* The bend of a wave, divided by its height, tells the energy of motion at one place (@law:box-wave-equation). Where $E$ is above $V$, the function turns back to the axis. Where it is below, the function turns away (@sec:box-bend-away).
- *Levels.* For each energy the equation has a curve. Nearly all of them run away. The few that fit at both ends are the levels (@sec:box-too-low-too-high).
- *The flat box.* The energies grow with $j^2$ and fall with $1/L^2$ (@law:box-levels). The function number $j$ has $j - 1$ nodes (@der:box-nodes).
- *Chance.* The area under $\psi^2$ is one, and the area over a piece is the chance of this piece (@def:box-normalized). A level is not a place (@sec:box-level-is-not-a-place).
- *Dyes.* Count the electrons and the bonds, and the box gives the colour to about one fifth. A longer chain takes redder light (@ex:box-four-dyes). An extra length at the ends mends most of the error, and not all (@lab:box-the-dyes-of-kuhn).
- *Soft walls.* The wave leaks into the wall, and each level gets lower. Above the wall every energy is allowed (@sec:box-soft-levels).
- *Tunnelling.* In a wall the function falls exponentially, over about the size of an atom. Behind a thin wall the electron has the same energy as before, and only the chance is smaller (@law:box-decay).
- *Two wells.* A shared electron has one level below and one above the level of a single well (@sec:box-two-wells).
- *Ring and square.* What a turn leaves unchanged has levels in pairs (@sec:box-degenerate).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $-\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V\psi = E\psi$ | @eq:box-wave-equation | one electron, one direction, fixed energy |
| $E_j = \frac{j^2h^2}{8m_\mathrm{e}L^2}$ | @eq:box-levels | flat floor, hard walls |
| $\psi_j = \sqrt{\frac 2L}\,\sin\frac{j\pi x}{L}$ | @eq:box-height | the same, normalized |
| $\Delta E = \frac{h^2}{8m_\mathrm{e}L^2}(N + 1)$ | @eq:box-gap | $N$ electrons, two in each level, no push between them |
| $\kappa = \sqrt{2m_\mathrm{e}(V - E)}/\hbar$ | @eq:box-decay | a flat wall with $V$ above $E$ |
| $E_j = \frac{j^2h^2}{2m_\mathrm{e}L^2}$ | @eq:box-ring | flat ring, $j = 0, \pm1, \pm2, \ldots$ |

Three numbers are worth knowing by heart: $h^2/8m_\mathrm{e} = 0.376$ eV nm², $hc = 1240$ eV nm, and a tail of about 0.1 nm in a wall of 4 eV.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\psi$ | the wave function, on a line in 1/√nm | @law:box-wave-equation |
| $E$, $V$ | total energy and potential energy of the electron, eV | @law:box-wave-equation |
| $\hbar$ | $h/2\pi$, J s | @eq:box-motion |
| $\lambda$ | wavelength, of the electron or of the light, nm | @eq:box-bend-of-sine |
| $L$ | length of the box or of the ring, nm | @law:box-levels |
| $j$ | number of the level | @law:box-levels |
| $P$ | chance to find the electron in a piece | @eq:box-chance |
| $N$ | number of electrons in the box | @eq:box-dye-length |
| $s$ | width of one step of the pencil, nm | @sec:box-one-step |
| $\kappa$ | how fast the function falls in a wall, 1/nm | @eq:box-decay |
| $d$ | thickness of a wall, or an extra length of a box, nm | @sec:box-far-side |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What does the bend of a wave tell you, and why is the wavelength not enough? (@sec:box-bend)
2. Why are only some energies allowed? (@sec:box-too-low-too-high)
3. A box gets twice as long. What happens to its levels, and what to the picture of $\psi^2$? (@sec:box-length)
4. Why does the box give all four dyes too short a wavelength? (@sec:box-fails)
5. What does an electron lose when it goes through a wall? (@sec:box-far-side)
6. When do two states have to have the same energy? (@sec:box-degenerate)
