---
title: What the Ruler Needs
---

A ruler of wood has its marks burnt in. Our ruler has only one mark, the distance $R_0$, and nobody sees it. Where does it come from?

Four things decide it. The giver must be able to swing. The two must swing in the same beat. Their arrows must not stand across each other. And the stuff between them weakens the field. One formula holds all four:

$$ R_0 = \qty{0.0211}{}\ \mathrm{nm} \times \left(\kappa^2\,\Phi_\mathrm{f}\,n^{-4}\,J_\mathrm{ov}\right)^{1/6} . $$ {#eq:rul-r0}

We take this formula from the books [@mathur2023]. $\Phi_\mathrm{f}$ is the yield of the giver's glow without a taker, and $n$ is the refractive index of the surroundings. $J_\mathrm{ov}$ stands for the beat and $\kappa^2$ for the arrows. The factor in front fits only when $J_\mathrm{ov}$ has the unit L nm⁴/(mol cm), as below. Let us go through the four, beginning with the beat.

## The same beat {#sec:rul-overlap}

The giver can only hand over energy that it could also have given as light. This is its glow. The taker can only take energy that it could also have taken from light. This is its band. So hold the two spectra over each other. Where they overlap, a jump is possible. The energy that one loses is there the same as the energy that the other gains.

::: figure fig:rul-overlap {fig=p9-07-overlap-of-two-proteins width=1}
The glow of the giver mTurquoise2 and the light that the taker mVenus takes, each with its top set to one. The shaded region is where both have something. From open data [@fpbasespectra2026].
:::

The overlap is made into a number in this way. Cut the wavelengths into narrow columns. In each column take the share of the giver's glow, multiply it with the coefficient $\epsilon$ of the taker there, and multiply with $\lambda^4$. Then add all the columns:

$$ J_\mathrm{ov} = \frac{\sum F_\lambda\,\epsilon_\lambda\,\lambda^4}{\sum F_\lambda} . $$ {#eq:rul-overlap}

$F_\lambda$ is the glow in the column. We divide by the sum of the glow, so it does not matter how bright the giver was in the instrument. The coefficient $\epsilon$ is *not* divided by anything. A strong taker is a better taker. The factor $\lambda^4$ belongs to the formula, and it helps pairs that work with red light.

::: example ex:rul-two-proteins (The reach of two proteins)
*The question.* What is $R_0$ for mTurquoise2 and mVenus? The giver has the yield 0.93 [@fpbasemturquoise2026], and the taker has $\epsilon$ = 104,000 L/(mol cm) at its top [@fpbasemvenus2026]. Both turn freely, so $\kappa^2 = 2/3$. (This number is explained below.)

*The overlap.* A program adds up @eq:rul-overlap for each nanometre from 441 to 579 nm: $J_\mathrm{ov} = 2.30 \times 10^{15}\ \mathrm{L\,nm^4/(mol\,cm)}$.

*In water,* with $n = 1.33$, we have $n^{-4} = 0.320$. The bracket is
$$ \tfrac23 \times \qty{0.93}{} \times \qty{0.320}{} \times \qty{2.30}{} \times 10^{15} = \qty{4.55}{} \times 10^{14} . $$
Its sixth root is 277, and $0.0211 \times 277 = 5.85$ nm.

*In a protein,* with $n = 1.40$, the factor $n^{-4}$ is 0.260. The result is 5.65 nm.

*Look back.* The two values differ by 3 percent. Nobody can see which one is right, because between two dyes on a protein there is a bit of water and a bit of protein. And yet the author of a paper has to choose. Look for the $n$ when you read one.
:::

Turn the pair round. Can mVenus give and mTurquoise2 take? The glow of mVenus begins where the band of mTurquoise2 has already ended. The overlap is 250,000 times smaller, and $R_0$ comes out as 0.7 nm. That is less than the proteins are wide, so the energy cannot go back. *Energy jumps downhill.* The taker loses a little of it as heat at once (@sec:jab-stairs), and then the way back is closed.

And two equal molecules? The glow of a dye overlaps a little with its own band. So equal molecules can hand energy to each other as well. For EGFP with EGFP the same sum gives 4.6 nm. No colour changes in such a jump, and no lifetime either, for the energy is still in a molecule of the same kind.

::: figure fig:rul-slide {fig=p9-07-slide-the-taker width=1 interactive=slide-the-taker}
What the overlap does to the reach. The band of mVenus is moved to the left and to the right, and all else stays as it is. Dots: the Förster distance for each step of 10 nm with $n$ = 1.33, computed from open spectra [@fpbasespectra2026]. On the web page you move the band.
:::

Move the band by 60 nm to the left, or by 100 nm to the right. In both cases the overlap shrinks to about a sixth. But the reach falls only from 5.9 to 4.4 nm. The sixth root is a kind friend. It forgives large mistakes in everything that stands under it. If the overlap is wrong by 10 percent, the reach is wrong by less than 2 percent.

::: experiment xp:rul-tuned-overlap (The same distance, forty overlaps)
How can one test the overlap without changing the distance? In 1969 R. P. Haugland, J. Yguerabide and L. Stryer tied a giver and a taker to the two ends of a stiff steroid, 1.02 nm apart. The spectra of this pair move when the solvent is changed. So by changing the solvent they changed the overlap by a factor of 40, and the distance stayed. The rate of the jump grew in proportion to the overlap. They called such pairs a *spectroscopic ruler* [@haugland1969].
:::

## Two arrows {#sec:rul-directions}

A transition dipole has a direction. If the field of the giver pushes the taker along its arrow, the taker swings. If it pushes across, nothing happens. The factor for this is $\kappa^2$.

::: figure fig:rul-arrows {fig=p9-07-arrows-and-directions width=1 interactive=arrows-and-directions}
Two arrows at the same distance in three positions. In one line $\kappa^2$ is 4, side by side it is 1, and with one arrow across it is 0. On the web page you turn both arrows.
:::

Let $\theta_\mathrm{G}$ and $\theta_\mathrm{T}$ be the angles of the two arrows against the line that joins the molecules. When both arrows lie in one plane,

$$ \kappa = \sin\theta_\mathrm{G}\sin\theta_\mathrm{T} - 2\cos\theta_\mathrm{G}\cos\theta_\mathrm{T} . $$ {#eq:rul-kappa}

We always need its square, because the rate goes with the square. So a minus sign does no harm, and $\kappa^2$ lies between 0 and 4.

In a liquid most small dyes tumble. When both have turned into all directions many times before the energy jumps, the mean counts. The mean of $\kappa^2$ is 2/3. Here is why. First hold the giver at the angle $\theta_\mathrm{G}$. Its field at the place of the taker has the square $1 + 3\cos^2\theta_\mathrm{G}$, and the mean of $\cos^2$ over all directions is one third (@sec:jmp-direction). This makes $1 + 1 = 2$. The taker catches only the part of the field along its own arrow, and here comes another third. Together it is $2 \times \tfrac13 = \tfrac23$.

But this 2/3 is an *assumption*. It fits a dye on a long loose arm. It does not fit a dye that sticks to the DNA or sits stiffly inside a protein. How bad can it be? If $\kappa^2$ were 4, the reach would grow by the factor $6^{1/6} = 1.35$. If it were 1, by 1.07. But for arrows that cross it can fall to zero, and then nothing jumps at any distance.

::: figure fig:rul-reach {fig=p9-07-reach-of-four-pairs width=1}
Förster distances with a source. Open squares: two critical distances from the paper of 1948 for molecules of one kind [@forster1948]. Dots: four pairs of dyes from the test of twenty laboratories [@hellenkamp2017preprint]. Rings: two pairs of proteins, computed by us with $n$ = 1.40.
:::

All eight values lie between 4.9 and 8 nm. The pairs are different kinds of molecules, measured by different people at different times. The sixth root pulls them all together. So "about 6 nm" is a fair first guess for the reach of a good pair.

::: figure fig:rul-check-pair {fig=p9-07-check-better-pair width=1}
For @chk:rul-pair. The glow of one giver and the bands of three takers, drawn with their coefficients. Invented curves.
:::

::: check chk:rul-pair
1. In @fig:rul-check-pair, which taker has the longest reach with this giver? Which one has none?
2. Taker B is twice as strong as taker A at the top. Why can A still be the better one?
3. You halve the overlap by choosing another taker. By how many percent does $R_0$ fall?
:::
