---
title: Summary
---

@fig:spr-summary has the chapter in four boxes. Cover three of them and say what stands in each.

::: figure fig:spr-summary {fig=q2-09-summary-balls-and-springs width=1}
What the energy is made of, how one step goes, what the model never does, and how you test a run.
:::

- *A formula in place of the electrons.* A force field gives an energy for the places of the atoms (@def:spr-force-field). For butane it was about a million times cheaper than a density functional.
- *A sum of small curves.* Springs for bonds and angles, cosines for twists, and a rule for far pairs (@law:spr-terms). A part of the sum is not a property of the molecule (@sec:spr-left).
- *What it never does.* No bond breaks, no charge moves, no new kind of atom comes in (@sec:spr-no-break).
- *One step at a time.* Places give forces, and forces give new places. The better rule takes the mean of the old and the new force (@law:spr-verlet).
- *The step.* Half the step makes the error of the total energy a quarter (@ex:spr-half-the-step). A first guess is a tenth of the fastest period (@alg:spr-shortest-wave).
- *A box without walls.* It is surrounded by copies of itself, and each ball meets the nearest copy of each other ball (@def:spr-periodic).
- *The test.* The box of 108 balls has the two shells of liquid argon, 2 to 3 % too far out (@sec:spr-beside). A longer run does not repair this.

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $E = \sum k_r(r-r_0)^2 + \ldots$ | @eq:spr-terms | near the shapes of the fit, with the same bonds |
| $\tfrac12V_1(1+\cos\varphi) + \ldots$ | @eq:spr-twist | the anti shape has the zero |
| $u = 4\varepsilon_\mathrm{LJ}[(\sigma_\mathrm{LJ}/r)^{12} - (\sigma_\mathrm{LJ}/r)^6]$ | @eq:spr-pair | the pair shares no bond, and no other atom changes it |
| $x_\mathrm{new} = x + v\Delta t + F\Delta t^2/(2m)$ | @eq:spr-verlet | the force changes little during the step |
| $v^2 + (1-\tfrac14h^2)x^2$ stays | @eq:spr-kept | one ball in a round valley |
| $\sum\tfrac12mv^2 = \tfrac32(N-1)k_\mathrm{B}T$ | @eq:spr-temperature | the box as a whole stands still |

Numbers worth knowing by heart. An OH bond swings in 9 fs, so a step for a molecule with hydrogen is below 1 fs. A box of 108 balls has 5778 pairs. Argon has a depth of 1 kJ/mol and its lowest point at 0.39 nm.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $k_r$, $r_0$ | stiffness of a bond, kJ/(mol pm²), and its length at rest, pm | @eq:spr-terms |
| $k_\theta$, $\theta_0$ | stiffness of an angle, kJ/(mol degree²), and the angle at rest | @eq:spr-terms |
| $V_1$, $V_2$, $V_3$ | heights of the three cosines, kJ/mol | @eq:spr-twist |
| $\varphi$ | angle of a twist, degree | @eq:spr-twist |
| $\sigma_\mathrm{LJ}$, $\varepsilon_\mathrm{LJ}$ | size, nm, and depth, kJ/mol, of a pair | @law:spr-pair |
| $\Delta t$ | time step, ps or fs | @def:spr-time-step |
| $F$ | force on a ball, kJ/(mol nm) | @eq:spr-verlet |
| $h$ | step in units of the swing, no unit | @der:spr-second-order |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Which questions survive when the electrons are gone? (@sec:spr-survive)
2. Why may you not take the twist of one force field and the pairs of another? (@sec:spr-left)
3. What does a spring do at twice the length of a bond, and what does the bond do? (@sec:spr-no-break)
4. Why does the simple rule heat a box, and the rule of Verlet does not? (@sec:spr-mean)
5. How do you show that a time step is short enough? (@sec:spr-step)
6. Name three reasons why the run of 108 balls is no measurement of argon. (@sec:spr-reasons)
