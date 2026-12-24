---
title: The test with light
---

Now to the empty row. When an electron falls from a higher level to a lower one, a photon takes the difference along (@eq:lin-jump in P1). The visible lines end on the level $n = 2$ (@fig:hat-three-views-hydrogen-line). So the red line has the energy
$$ E_3 - E_2 = \qty{13.606}{eV}\times\left(\frac14 - \frac19\right) = \qty{1.8897}{eV}, $$
and its wavelength is $1239.84/1.8897 = 656.11$ nm. The measured one is 656.46 nm.

::: figure fig:hat-three-views-hydrogen-line {fig=q1-05-three-views-hydrogen-line width=1}
The red line three times. What you see, the state of the electron before and after, and the two levels with the photon between them. The clouds are drawn on one scale, the state 3p on the left and 2s on the right.
:::

That is near. Is it good? The difference is 0.35 nm, one part in 1900. A grating sees this with ease. And the theory was exact: we made no approximation in the equation. So something in the *problem* was wrong. What was it?

## Both of them move {#sec:hat-both-move}

We held the nucleus fast. Nothing holds it. When a child and an adult take each other by the hands and spin, both go around, the child on a large circle and the adult on a small one. The proton is the adult here, 1836 times as heavy as its partner (@fig:hat-both-partners-move).

::: figure fig:hat-both-partners-move {fig=q1-05-both-partners-move width=0.85}
Two bodies that go around their common centre, here with the masses 1 and 4 so that you can see it. The open circles are their places a moment earlier. For the electron and the proton the small circle would be 1836 times smaller than the large one.
:::

::: derivation der:hat-reduced-mass (Two moving bodies are one) {lean="none: a sum of two energies"}
The atom as a whole is at rest. Then the two momenta are equal and opposite, and both have the same size $p$. The energy of motion is
$$ \frac{p^2}{2m_\mathrm{e}} + \frac{p^2}{2m_\mathrm{N}} = \frac{p^2}{2}\left(\frac1{m_\mathrm{e}} + \frac1{m_\mathrm{N}}\right), $$
where $m_\mathrm{N}$ is the mass of the nucleus. It looks like the energy of *one* body with the mass $m_\mathrm{r}$, for which $1/m_\mathrm{r} = 1/m_\mathrm{e} + 1/m_\mathrm{N}$. The pull depends only on the distance of the two. So all that we did in this chapter stays true, with $r$ as the distance from one to the other and $m_\mathrm{r}$ in the place of $m_\mathrm{e}$.
:::

::: definition def:hat-reduced-mass (Reduced mass) {lean="none: a definition"}
The **reduced mass** of two bodies with the masses $m_1$ and $m_2$ is
$$ m_\mathrm{r} = \frac{m_1m_2}{m_1 + m_2}. $$ {#eq:hat-reduced-mass}
It is always smaller than the smaller one of the two masses.
:::

The energy in @eq:hat-levels has the factor $m_\mathrm{e}$. So each level, and with it each line, is multiplied by
$$ \frac{m_\mathrm{r}}{m_\mathrm{e}} = \frac{1}{1 + m_\mathrm{e}/m_\mathrm{p}} = \frac{1}{1 + 1/\qty{1836.153}{}} = \qty{0.999456}{} . $$ {#eq:hat-mass-factor}
The levels come up a little. In place of 13.6057 eV hydrogen has 13.5983 eV, and the measured price of its electron is 13.5984 eV. The question of @sec:hat-test-one-s is answered, too.

## The row is full {#sec:hat-row-is-full}

::: example ex:hat-four-lines (Four lines with no lamp)
Each line has the energy $13.59829\ \mathrm{eV}\times\left(\frac14 - \frac1{n^2}\right)$ and the wavelength $1239.8420\ \mathrm{eV\,nm}/E$.

| $n$ | $\frac14 - \frac1{n^2}$ | Energy, eV | Computed, nm | Measured, nm | Difference, nm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 5/36 | 1.88865 | 656.470 | 656.463 | 0.007 |
| 4 | 3/16 | 2.54968 | 486.274 | 486.269 | 0.005 |
| 5 | 21/100 | 2.85564 | 434.173 | 434.169 | 0.004 |
| 6 | 2/9 | 3.02184 | 410.294 | 410.290 | 0.004 |

The measured values are for empty space [@kramida2024]. All four lines agree to 1 part in 100,000.
:::

::: figure fig:hat-computed-over-measured {fig=q1-05-computed-over-measured width=1}
The empty row of the opening is full. Above, the measured lines. Below, the lines computed from the charge and the mass of the electron, the mass of the proton and $\hbar$. On this scale no eye can tell them apart.
:::

Stop here for a moment. You put four constants into one equation, and out came the colours of a lamp, with five correct digits. The constants were measured with other things than light from hydrogen, or could have been: with coils, with crystals, with ions that fly in circles. This is what physicists mean when they say that they trust an equation.

The same formula gives lines that no eye sees. Jumps that end on $n = 1$ lie in the ultraviolet, and those that end on $n = 3$ in the infrared (@fig:hat-series-of-hydrogen). It is the formula of Balmer and Rydberg (@eq:lin-rydberg), and its constant is no longer a gift. It is $R_\mathrm{H} = 13.5983\ \mathrm{eV}/hc = \qty{1.09678e7}{1/m}$.

::: figure fig:hat-series-of-hydrogen {fig=q1-05-series-of-hydrogen width=1}
Three series of hydrogen, computed. Each one crowds toward a limit, where the electron comes from the edge of the atom: 91.2, 364.7 and 820.6 nm.
:::

::: pitfall pit:hat-air (Air or empty space?)
P1 has 656.28 nm for the same red line. That is no error. In air light is slower, and its waves are shorter by 3 parts in 10,000. A calculation gives the wavelength in empty space. For the red line the step from empty space to air is 0.18 nm. Forget it, and you will "find" a shift that is as large as the one of the next section.
:::

## A heavier brother {#sec:hat-heavier-brother}

The factor in @eq:hat-mass-factor has the mass of the nucleus in it. So a hydrogen atom with a heavier nucleus must have other lines, a tiny step toward the blue.

Niels Bohr saw this in 1913, in the first months of his theory. In Cambridge a strange particle of mass 3 had turned up, and he asked whether it was a heavy hydrogen. He computed the shift, 3.6 parts in 10,000, and he looked for it. He found nothing, and it seems that this is why he did not print the idea [@kragh2023]. In 1931 Harold Urey and his colleagues looked for a nucleus of mass 2, at the places that had been computed before, and there the weak lines were. I1 tells that story (@sec:hyd-urey).

::: example ex:hat-heavy-hydrogen (The red line of deuterium)
The nucleus of deuterium has 3670.483 times the mass of the electron [@codata2022]. The factor is $1/(1 + 1/3670.483) = 0.999\,727\,6$. So
$$ E = \qty{13.605693}{} \times \qty{0.9997276}{} \times \frac5{36} = \qty{1.889165}{eV}, \qquad \lambda = \qty{656.291}{nm}. $$
Hydrogen has 656.470 nm in the same calculation. The heavy line is 0.179 nm shorter, and the measured step is 0.181 nm.
:::

::: figure fig:hat-deuterium-beside-hydrogen {fig=q1-05-deuterium-beside-hydrogen width=0.95}
The red line of hydrogen and of deuterium, side by side. The scale is stretched so far that the whole figure is less than 1 nm wide. The width of the lines is drawn by hand and is no measurement.
:::

Think about what has happened. The electron never touches the nucleus in the way of a collision, and a nucleus is a hundred thousand times smaller than the atom. Yet the colour of the light tells its mass. In @lab:hat-the-heavy-line you will weigh a nucleus with eight wavelengths.

## What is left over {#sec:hat-left-over}

Look again at the last column of the table in @ex:hat-four-lines. All four differences are positive. An error by chance would have both signs. The computed lines are too long by 9 to 10 parts in a million (@fig:hat-rest-that-is-left), and those of deuterium by 11 to 13. The equation is not finished. (That the two atoms differ is not physics. Each line has several fine parts, and the database takes their average for hydrogen in another way than for deuterium. For one fine part by itself both atoms have the same rest, as @lab:hat-the-heavy-line shows.)

::: figure fig:hat-rest-that-is-left {fig=q1-05-rest-that-is-left width=0.9}
Computed minus measured wavelength for four lines of hydrogen and of deuterium, in parts in a million. The points do not scatter around zero.
:::

What is missing? The equation of Schrödinger does not know the theory of relativity. The electron of 1s moves with about 1/137 of the speed of light. Effects of relativity go with the square of this, which is 53 parts in a million, and a level gets some fraction of it. That is the right size. The electron also has a spin, and this moves the levels by a similar amount. Q6 repairs both. For chemistry with light atoms, a hundred thousandth is good enough. For gold it is not, and there the colour of the metal comes from it.

::: check chk:hat-light
1. In @fig:hat-check-lines there are four jumps, a to d. Which one gives the red line? Which one gives the light with the shortest wavelength?
2. A muon is a particle like the electron, only 207 times as heavy. What is roughly the radius of the 1s state of a muon and a proton?
3. Does the reduced mass matter more for hydrogen or for $\ce{U^{91+}}$?
4. All four differences in the table have the same sign. Why does this tell you more than their size?
:::

::: figure fig:hat-check-lines {fig=q1-05-check-lines width=0.8}
For the first question. Four jumps between the levels of hydrogen.
:::
