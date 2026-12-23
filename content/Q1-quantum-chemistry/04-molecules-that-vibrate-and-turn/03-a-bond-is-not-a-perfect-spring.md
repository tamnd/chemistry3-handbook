---
title: A bond is not a perfect spring
---

A spring that is twice as far out pulls back twice as hard. Two atoms do the same at first, when they move apart. But farther out the pull gets weaker, and at some distance it is gone. The molecule is broken. A perfect spring can never break. So the parabola is right only near the bottom.

## The steps get smaller {#sec:vib-steps-shrink}

Look at the real valley of $\ce{H2}$. On the inner side it is steeper than a parabola, because the nuclei push each other away. On the outer side it is flatter, and in the end it is level (@fig:vib-spring-and-real-curve). A level that sits high up has more room than the parabola would give it. More room means a longer wave and a smaller step. So the rungs crowd together toward the top.

::: figure fig:vib-spring-and-real-curve {fig=q1-04-spring-and-real-curve width=0.95}
The energy of two H atoms against their distance. The curve is a calculation to more than ten digits [@pachucki2010]. The parabola has the same bend at the bottom. The dotted curve is a formula with one number more, by Philip Morse [@wikipediamorse2026].
:::

This departure from the equal steps is the **anharmonicity** of the bond. For $\ce{H2}$ we solved the wave equation in the exact valley, with a table of 900 places in the computer. The valley holds 15 levels, from $v = 0$ to 14. The first step is 4,163 cm⁻¹ and the last one 619 (@fig:vib-steps-get-smaller). The constants that others took from measured lines give 4,159 cm⁻¹ for the first step [@huberherzberg2026]. So the calculation is sound.

::: figure fig:vib-steps-get-smaller {fig=q1-04-steps-get-smaller width=0.95}
All 15 levels of $\ce{H2}$ in its real valley, and beside them the ladder of a perfect spring with the same bottom. Computed for this book from the curve of the figure before.
:::

## One number more {#sec:vib-first-correction}

Nobody wants to carry a table of 15 levels for each molecule. The lower half of the ladder has a shorter description, with a second number.

::: law law:vib-anharmonic (Levels of a real bond, near the bottom) {evidence=lab:vib-co-and-its-lines lean="none: a fit to measured lines, and no law of nature"}
The energies, as wavenumbers, are close to
$$ \frac{E_v}{hc} = \tilde\omega_\mathrm{e}\left(v + \tfrac12\right) - \tilde\omega_\mathrm{e}x_\mathrm{e}\left(v + \tfrac12\right)^2 . $$ {#eq:vib-anharmonic}
The first constant belongs to the bend at the lowest point of the valley. The second one is small, one or two percent of the first in most bonds.
:::

This is a *fit*. Somebody measured lines, and this formula has room for them. It is good where it was fitted, and you will see it fail.

Take two neighbours in @eq:vib-anharmonic and subtract. The step from $v$ to $v + 1$ is
$$ \frac{E_{v+1} - E_v}{hc} = \tilde\omega_\mathrm{e} - 2\,\tilde\omega_\mathrm{e}x_\mathrm{e}\,(v + 1) . $$ {#eq:vib-step}
So each step is shorter than the one before by the same amount, $2\,\tilde\omega_\mathrm{e}x_\mathrm{e}$. The first line of a molecule does not give $\tilde\omega_\mathrm{e}$. It lies below it, by this same amount.

## A second line repairs the first {#sec:vib-second-line}

A perfect spring takes in light one step at a time. A real bond can also take two steps at once, with one photon. Such a line is weak, and it lies near twice the first one.

::: example ex:vib-two-lines (The spring in $\ce{HCl}$, once more)
$\ce{HCl}$ has its strong line at 2886 cm⁻¹ and a weak one at 5668 cm⁻¹, both from the measured constants [@huberherzberg2026]. Two equal steps would be 5772. The second step is shorter than the first by $2\,\tilde\omega_\mathrm{e}x_\mathrm{e}$:
$$ \tilde\omega_\mathrm{e}x_\mathrm{e} = \frac{2 \times 2886 - 5668}{2} = \qty{52}{} \text{ cm⁻¹}. $$
So $\tilde\omega_\mathrm{e} = 2886 + 2 \times 52 = \qty{2990}{}$ cm⁻¹. The spring at the bottom of the valley is stiffer than we thought, by the square of $2990/2886$:
$$ k_\mathrm{f} = 481 \times \left(\frac{2990}{2886}\right)^2 = \qty{516}{} \text{ N/m}. $$
:::

Do the same for $\ce{DCl}$, and you get 516 N/m again. This is the test that the first line failed. With the first lines only, $\ce{HCl}$ has 481 N/m and $\ce{DCl}$ 491, two springs for one valley. With the correction there is one spring.

## Where does the ladder end? {#sec:vib-last-rung}

@eq:vib-step invites you to go on. If each step is shorter by the same amount, there is a rung where the step is zero. There the molecule falls apart, and the sum of all steps is the energy that breaks it. Two lines of a spectrum would give the strength of a bond!

Try it with $\ce{H2}$, with 4401 and 121.3 cm⁻¹. The steps reach zero at $v + 1 = 4401/242.7 = 18.1$, so there should be about 18 levels. The end of the ladder lies at $\tilde\omega_\mathrm{e}^2/(4\,\tilde\omega_\mathrm{e}x_\mathrm{e})$, about 39,900 cm⁻¹ or 477 kJ/mol above the bottom. The true numbers are 15 levels and 458 kJ/mol.

::: figure fig:vib-last-rung {fig=q1-04-last-rung width=0.95}
The size of each step in $\ce{H2}$ against its number. The two constants give the straight line. For eleven steps it is within 3 percent. Then the real steps fall away from it, and the line hits zero too late.
:::

Is that good or bad? The energy is 4 percent too high, from two numbers that were measured near the bottom. For a guess it is good. As a measurement it is no use, and @fig:vib-last-rung shows why. The formula knows the valley only from its lowest part. Near the top the pull between the two atoms fades in its own way. The last three steps are far shorter than the line says. For other molecules the error can be larger, up or down.

::: check chk:vib-anharmonic
1. A bond has $\tilde\omega_\mathrm{e} = 1{,}000$ and $\tilde\omega_\mathrm{e}x_\mathrm{e} = 10$ cm⁻¹. Where are its first three steps?
2. Why is the line of $\ce{DCl}$ closer to its $\tilde\omega_\mathrm{e}$ than the line of $\ce{HCl}$, in percent?
3. Does the average distance of the two nuclei get longer, shorter, or stay, when a real bond goes up the ladder? Look at @fig:vib-spring-and-real-curve.
:::
