---
title: Two atoms, two functions
---

Far apart, we know the answer. The electron is at proton A and has the function of a hydrogen atom, or it is at proton B and has the same function there. In bohr and hartree the two are
$$ \phi_\mathrm{A} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_\mathrm{A}}, \qquad \phi_\mathrm{B} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_\mathrm{B}}, $$
where $r_\mathrm{A}$ and $r_\mathrm{B}$ are the distances of the electron from the two protons. Near each other, neither of the two can be right, for nothing singles out one of two equal protons. So we do what Chapter 7 did with two functions: we mix them.

## Add and subtract {#sec:ion-add-and-subtract}

The two protons are equal, so the cloud must be equal on both sides. Only two mixtures do that, the sum and the difference:
$$ \psi_+ = \frac{\phi_\mathrm{A} + \phi_\mathrm{B}}{\sqrt{2 + 2S}}, \qquad \psi_- = \frac{\phi_\mathrm{A} - \phi_\mathrm{B}}{\sqrt{2 - 2S}}. $$ {#eq:ion-two-functions}
A function of a molecule that is built as a sum of functions of its atoms is a *linear combination of atomic orbitals*. The letters LCAO on many pages stand for these words. The roots in the denominators make the area under the square one, as always. The number $S$ in them is the overlap, and it comes in a minute.

::: figure fig:ion-two-functions {fig=q1-10-two-atoms-two-functions width=1}
Along the line through both protons at 2.5 bohr: the two functions of the atoms, their sum and their difference. Blue is plus and orange is minus, the sign of the function and not a charge. The difference is zero in the middle.
:::

@fig:ion-two-functions has the picture that you know from Volume P1 (@sec:waves-add-or-cancel). There it was enough to look. Now we want an energy, and that takes three areas.

## Three areas {#sec:ion-three-areas}

The first one is the overlap $S = \int\phi_\mathrm{A}\phi_\mathrm{B}\,\mathrm{d}\tau$. Here is a way to it that needs no new coordinates, only an old fact about ellipses.

::: derivation der:ion-overlap (The overlap of two atoms)
*Step 1. Look at the product.* It is $\phi_\mathrm{A}\phi_\mathrm{B} = \frac1\pi\,\mathrm{e}^{-(r_\mathrm{A} + r_\mathrm{B})}$. So the product depends on one thing only, the sum of the two distances.

*Step 2. Where is this sum the same?* On an ellipse with the two protons as its foci, as every gardener knows who has drawn one with two pegs and a string. In space it is an ellipsoid. Call the sum $\lambda R$. The number $\lambda$ is 1 on the line between the protons and grows outwards.

*Step 3. The volume inside.* The ellipsoid has the long half axis $\lambda R/2$ and the short half axes $\frac R2\sqrt{\lambda^2 - 1}$. Its volume is $\frac{4\pi}{3}$ times all three:
$$ V(\lambda) = \frac{\pi R^3}{6}\,(\lambda^3 - \lambda). $$
A thin shell between $\lambda$ and $\lambda + \mathrm{d}\lambda$ has the volume $\mathrm{d}V = \frac{\pi R^3}{6}\,(3\lambda^2 - 1)\,\mathrm{d}\lambda$.

*Step 4. Add up the shells.*
$$ S = \int_1^\infty \frac1\pi\,\mathrm{e}^{-\lambda R}\,\frac{\pi R^3}{6}\,(3\lambda^2 - 1)\,\mathrm{d}\lambda = \frac{R^3}{6}\int_1^\infty (3\lambda^2 - 1)\,\mathrm{e}^{-\lambda R}\,\mathrm{d}\lambda. $$

*Step 5. Two areas under a falling curve.* From 1 outwards $\mathrm{e}^{-\lambda R}$ has the area $\mathrm{e}^{-R}/R$, and $\lambda^2\mathrm{e}^{-\lambda R}$ has $\mathrm{e}^{-R}\,(1/R + 2/R^2 + 2/R^3)$. Put them in:
$$ S = \mathrm{e}^{-R}\left(1 + R + \frac{R^2}{3}\right). $$ {#eq:ion-overlap}
:::

::: example ex:ion-overlap-at-two-bohr (How much two atoms have in common)
*At 2 bohr.* $\mathrm{e}^{-2} = 0.1353$, and the bracket is $1 + 2 + 1.333 = 4.333$. So $S = 0.586$. Two hydrogen atoms at this distance are more than half the same function.

*Does the formula make sense?* At $R = 0$ it gives 1, for then both are one function. At 6 bohr it gives 0.047. The overlap dies out as fast as the tail of one atom, times a growing bracket.
:::

The other two areas have the energy in them. Let $\hat H$ be the energy of the electron with both protons, and let the push $1/R$ be part of it. Then
$$ \alpha = \int\phi_\mathrm{A}\,\hat H\,\phi_\mathrm{A}\,\mathrm{d}\tau, \qquad \beta = \int\phi_\mathrm{A}\,\hat H\,\phi_\mathrm{B}\,\mathrm{d}\tau. $$ {#eq:ion-alpha-beta}
They look like twins, and they tell two different stories.

*The first, $\alpha$,* is the energy of an electron that stays at A as if nothing had happened, while a bare proton stands at the distance $R$. For $\mathrm{e}^{-r}$ it is
$$ \alpha = -\frac12 + \left(1 + \frac1R\right)\mathrm{e}^{-2R}. $$ {#eq:ion-alpha}
Look at the sign. The second term is *positive*. The proton A pushes proton B with its full charge. The cloud of A pulls it back only with the part that lies nearer to A than B does, and that is never the whole cloud. So an atom with an unchanged cloud repels the proton at every distance. With the laws of plus and minus and nothing else, this molecule would not exist.

*The second, $\beta$,* has no picture in the old physics. It is the energy that belongs to the product of the two functions, to the region where the electron is "at A and at B":
$$ \beta = S\left(\frac1R - \frac12\right) - (1 + R)\,\mathrm{e}^{-R}. $$ {#eq:ion-beta}
At 2 bohr the first term is zero and $\beta = -0.406$ $E_\mathrm{h}$. @fig:ion-three-areas has all three areas over the line through the protons.

::: figure fig:ion-three-areas {fig=q1-10-three-areas width=1}
Three areas, drawn along the line through the protons at 2 bohr. Top: the square of one function, 1 when you add it up over all space. Middle: the product, 0.586. Bottom: the product times the pull of both protons. In space each piece counts with the ring that it stands for, so the picture gives the shapes and not the sizes.
:::

## Two energies {#sec:ion-two-energies}

::: law law:ion-lcao (Two levels from two atoms) {evidence=lab:ion-the-true-curve lean="none: algebra with three numbers, shown in the text"}
Two equal functions at two equal nuclei give two energies:
$$ E_+ = \frac{\alpha + \beta}{1 + S}, \qquad E_- = \frac{\alpha - \beta}{1 - S}. $$ {#eq:ion-lcao}
The sum has $E_+$ and the difference has $E_-$.
:::

The proof is one line. Put $\psi_+$ into the average energy. The product $(\phi_\mathrm{A} + \phi_\mathrm{B})\hat H(\phi_\mathrm{A} + \phi_\mathrm{B})$ has four terms, two $\alpha$ and two $\beta$, and you divide by $2 + 2S$. For the difference both $\beta$ get a minus.

Volume P1 had the same two levels, with a coupling and no overlap in it (@der:mag-two-levels). Where does the overlap go? Take $\alpha$ away from both sides:
$$ E_+ - \alpha = \frac{\beta - \alpha S}{1 + S}, \qquad E_- - \alpha = -\frac{\beta - \alpha S}{1 - S}. $$ {#eq:ion-shift}
So the coupling that counts is $\beta - \alpha S$, and not $\beta$. This is no small matter. At 2 bohr $\beta$ is −0.406, and $\alpha S$ makes −0.277 of this. Only −0.129 is left to make a bond. A product of two functions always has some energy, even when nothing is shared: an overlap of 0.586 brings 0.586 of $\alpha$ with it (@fig:ion-why-lower).

::: figure fig:ion-why-lower {fig=q1-10-why-the-sum-is-lower width=1}
From three numbers to two levels, at 2 bohr. Left, the energy of one atom that keeps its cloud while the proton is near. Right, the two levels. The sum goes down by 0.081 and the difference goes up by 0.312 hartree.
:::

::: remark rem:ion-antibonding (Up more than down)
With overlap the difference rises by more than the sum falls. The ratio is $(1 + S)/(1 - S)$.
:::

This is the reason why two helium atoms do not make a molecule. Two electrons in the sum gain something, and the other two in the difference lose more.

::: example ex:ion-curve-by-hand (The curve by hand)
*Where is the best place, and how much is it worth?* Take five distances and work with @eq:ion-overlap, @eq:ion-alpha, @eq:ion-beta and @eq:ion-lcao.

| $R$, bohr | $S$ | $\alpha$, $E_\mathrm{h}$ | $\beta$, $E_\mathrm{h}$ | $E_+$, $E_\mathrm{h}$ |
| --: | --: | --: | --: | --: |
| 1.0 | 0.8584 | −0.2293 | −0.3066 | −0.2884 |
| 2.0 | 0.5865 | −0.4725 | −0.4060 | −0.5538 |
| 2.5 | 0.4583 | −0.4906 | −0.3331 | −0.5648 |
| 3.0 | 0.3485 | −0.4967 | −0.2572 | −0.5591 |
| 4.0 | 0.1893 | −0.4996 | −0.1389 | −0.5369 |

*Read it.* The best of the five is 2.5 bohr. Finer steps move it only to 2.493 bohr, which is 131.9 pm. The energy there is −0.56483. The separate parts have −0.5, so the depth is 0.0648 hartree, or 1.76 eV.

*Judge it.* The right curve has 105.7 pm and 2.79 eV. Our guess gets a bond, and it gets less than two thirds of the depth. By the rule of Chapter 7 it can only err upwards, and it does.
:::

No number was fitted, and nothing was measured. Two protons, one electron and a sum of two functions: that is all it takes to get a molecule out of the wave equation. @fig:ion-move-the-atoms lets you change the distance.

::: figure fig:ion-move-the-atoms {fig=q1-10-move-the-atoms width=1 interactive=move-the-atoms}
Move proton B. The two functions slide into each other, the shaded product grows, and the two points on the right follow the curves of the sum and the difference.
:::

::: figure fig:ion-check-overlap {fig=q1-10-check-overlap width=0.95}
For question 1 of the check. Four pairs of functions, all normalized.
:::

::: check chk:two-atoms-two-functions
1. Order the four pairs of @fig:ion-check-overlap by their overlap, from large to small. One of them has the overlap zero. Which one, and why?
2. At 4 bohr $S$ is 0.1893, $\alpha$ is −0.4996 and $\beta$ is −0.1389 hartree. Compute $E_+$ and $E_-$.
3. Somebody forgets the overlap in the denominators. Is the energy of the sum then too low or too high at 2 bohr? Why does this not break the rule that a guess lies above the right energy?
4. What would $E_+$ and $E_-$ be if $\beta$ were exactly $\alpha S$?
:::

We have the energy, and the energy keeps quiet about the reason. To find it we first look at where the electron is.
