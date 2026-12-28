---
title: One Strong Line
---

Take one molecule of hydrogen chloride, $\ce{HCl}$. We use it all through the chapter, because its light hydrogen atom shakes widely and fast. It is a number and a drawing here. (The gas burns skin, eyes and lungs, and it is toxic to breathe [@pubchemhydrogenchloride2026].) What does this molecule do before any light has come?

## Never at rest {#sec:shk-never-at-rest}

It shakes. Many people think of a bond as a spring that hangs still until somebody touches it. A real spring on a hook does so. A bond cannot. Q1 gave the reason: a sharp place and a sharp momentum at the same time are not to be had, and so the lowest state has half a step of energy (@def:vib-zero-point-energy).

In this lowest state the molecule has no single length. It has a *cloud of lengths*, with a middle and a width (@fig:shk-never).

::: figure fig:shk-never {fig=p5-04-never-at-rest width=1}
The lowest state of hydrogen chloride in three views. Left, the molecule. Middle, the chance of each length, for a perfect spring. Right, the lowest level in its valley.
:::

::: example ex:shk-swing-in-picometres (How wide does the bond swing?)
The spread of the lengths in the lowest state is $\Delta R = \sqrt{\hbar/2m_\mathrm r\omega}$ (@eq:vib-spread). For $\ce{HCl}$ the reduced mass is 0.9796 u, which is $\qty{1.6267e-27}{kg}$. The line at 2885.98 cm⁻¹ gives $\omega = 2\pi c\tilde\nu = \qty{5.436e14}{1/s}$. So
$$ \Delta R = \sqrt{\frac{\qty{1.05457e-34}{J.s}}{2 \cdot \qty{1.6267e-27}{kg} \cdot \qty{5.436e14}{1/s}}} = \qty{7.7}{pm}. $$
The valley has its lowest point at 127.5 pm [@huberherzberg2026]. The spread is 6 % of this.

*Look back.* In carbon monoxide the atoms are heavier and the spring is stiffer. There the spread is 3.4 pm, on a bond of 112.8 pm. (Carbon monoxide is a poison that nobody can see or smell, and it kills. A detector belongs in each home that burns something, for heat or for cooking [@epaco2026].)
:::

So light does not wake a sleeping bond. The bond is moving all the time, and light lifts it from its smallest motion to the next larger one.

## One line and not a comb {#sec:shk-one-line}

A ladder has many rungs. One could expect many lines: from rung 0 to 1, from 1 to 2, from 0 to 2, and so on. Yet a thin gas of small molecules at room temperature shows *one* strong band for each bond. There are three reasons, and the first two are exact only for a perfect spring (@fig:shk-one-line).

::: figure fig:shk-one-line {fig=p5-04-one-line-from-a-ladder width=1}
The ladder of a perfect spring. All rungs have the same distance, so each arrow over one step has the same length, and all of them make one line. An arrow over two steps is closed.
:::

- *All steps are equal.* The step from 0 to 1 and the step from 5 to 6 take the same light.
- *Only one step is allowed.* The integral over the shapes says so (@prop:jmp-spring).
- *Nearly all molecules are on the lowest rung.* At 298 K one molecule of $\ce{HCl}$ in a million stands on the next one (@ex:vib-who-shakes).

::: law law:shk-fundamental (The strong line of a bond) {evidence=lab:shk-four-lines-one-valley lean="none: from the ladder of the spring and the rule of one step"}
A bond of two atoms has one strong shaking band. It belongs to the step from $v = 0$ to $v = 1$. For a perfect spring with the stiffness $k_\mathrm f$ and the reduced mass $m_\mathrm r$ it stands at
$$ \tilde\nu = \frac1{2\pi c}\sqrt{\frac{k_\mathrm f}{m_\mathrm r}} = \qty{130.28}{}\;\mathrm{cm^{-1}} \times \sqrt{\frac{k_\mathrm f/(\mathrm{N/m})}{m_\mathrm r/\mathrm u}}. $$ {#eq:shk-fundamental}
:::

This step from 0 to 1 is called the *fundamental*. (Seen from close by, the band is a crowd of fine lines, because the molecule also turns. Chapter 5 takes the crowd apart. Here we use its middle.)

## From a line to a stiffness {#sec:shk-stiffness}

Turn the formula round, and a line becomes a spring:
$$ k_\mathrm f = m_\mathrm r\,(2\pi c\tilde\nu)^2. $$ {#eq:shk-stiffness}

::: example ex:shk-stiffness-of-hcl (The spring in $\ce{HCl}$)
With the line at 2885.98 cm⁻¹ and $m_\mathrm r$ = 0.9796 u,
$$ k_\mathrm f = \qty{0.9796}{} \cdot \left(\frac{\qty{2885.98}{}}{\qty{130.28}{}}\right)^2 = \qty{481}{N/m}. $$
*Look back.* Hang a bag of 5 kg on such a spring, and it gets 10 cm longer. The bond is a spring as you can buy it in a shop. What makes it fast is the small mass.
:::

In @fig:shk-stiffness-and-mass you have both levers in your hand. A stiffer spring moves the line up. A heavier pair moves it down. Both go with the root: for twice the wavenumber you need four times the stiffness.

::: figure fig:shk-stiffness-and-mass {fig=p5-04-stiffness-and-mass width=1 interactive=stiffness-and-mass}
The place of the strong line against the stiffness, for three pairs of masses. The points are computed from the lines of three molecules. On the web page you move the stiffness and choose the pair.
:::

The table has four molecules from the earlier chapters. The numbers in the last column come from @eq:shk-stiffness.

| Molecule | First step, cm⁻¹ | Reduced mass, u | Stiffness, N/m |
| ------------ | ------------ | ------------ | ------------ |
| $\ce{HCl}$ | 2886 | 0.980 | 481 |
| $\ce{CO}$ | 2143 | 6.856 | 1856 |
| $\ce{N2}$ | 2330 | 7.002 | 2239 |
| $\ce{I2}$ | 213 | 63.45 | 170 |

$\ce{HCl}$ has the largest wavenumber of the four and a weak spring. A high line by itself does not mean a strong bond. It can also mean a light atom.

(The steps of nitrogen and iodine are from the tables [@huberherzberg2026]. Nitrogen has no infrared line of its own. Its step is known from other light. Iodine vapour is harmful to breathe [@pubchemiodine2026].)

## What one line does not say {#sec:shk-one-line-is-silent}

One number in, one number out. From one line you get one stiffness, *if* the bond is a perfect spring. The line itself does not tell you whether it is one. It says nothing about how far the atoms can move apart. It does not say what it costs to break the bond.

There is a first sign that something is missing. $\ce{HCl}$ and $\ce{DCl}$ have the same electrons and the same charges, so they must have the same spring. The line of $\ce{HCl}$ gives 481 N/m. The line of $\ce{DCl}$, at 2091 cm⁻¹, gives 491 N/m. Two answers for one spring is one too many. @sec:shk-shorter-steps settles it.

::: check chk:shk-three-bonds
@fig:shk-check-bonds shows three bonds between two carbon atoms, with three invented stiffnesses, and three lines.

1. Which line belongs to which bond?
2. The triple bond is three times as stiff as the single one. Why is its line not three times as high?
3. A bond of carbon and hydrogen with the stiffness of the *single* bond has its line near 3000 cm⁻¹. Why does it stand higher than the triple bond?
:::

::: figure fig:shk-check-bonds {fig=p5-04-check-single-double-triple width=1}
For the question. The stiffnesses are invented, and they have the usual size for such bonds.
:::
