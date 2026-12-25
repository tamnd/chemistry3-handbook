---
title: Problems
---

One star is a first step, two stars need two ideas, and three stars can take an evening. The solutions have a hint for each problem with three stars. Distances are in bohr and energies in hartree, unless the problem says something else.

## First steps

::: exercise exr:ion-three-overlaps {level=1 kind=computation}
Compute the overlap of two hydrogen atoms at 1, 3 and 5 bohr. By which factor does it fall from 1 to 3, and by which from 3 to 5? What would you expect at 20 bohr, without computing?
:::

::: exercise exr:ion-two-from-three {level=1 kind=computation}
At 1.5 bohr two unchanged hydrogen functions have $S$ = 0.7252, $\alpha$ = −0.4170 and $\beta$ = −0.4370.

1. Find $E_+$ and $E_-$.
2. By how much does each of them differ from $\alpha$? Compare the ratio with @rem:ion-antibonding.
3. Is an ion in the state $\psi_+$ bound at this distance?
:::

::: exercise exr:ion-lithium {level=1 kind=data}
@fig:ion-problem-lithium shows the lowest places of four curves: $\ce{H2}$, $\ce{H2+}$, $\ce{Li2}$ and $\ce{Li2^+}$ [@linstrom2026; @dunning2024].

1. Read the length and the depth of each.
2. For hydrogen, how much of the depth is left when one of the two bonding electrons goes?
3. Ask the same for lithium. Does it fit the sentence "two electrons make a stronger bond than one"?
4. *What does this number not say?* Somebody concludes from the depth of $\ce{Li2^+}$ that the bond in it is also shorter than in $\ce{Li2}$. What do you answer?
:::

::: figure fig:ion-problem-lithium {fig=q1-10-problem-lithium-dimer-ion width=0.95}
For @exr:ion-lithium: the lowest places of four curves. The energy is counted from the separate parts.
:::

::: exercise exr:ion-which-has-a-node {level=1 kind=computation views=true}
Take the two states of $\ce{H2+}$ and describe each of them in three views.

1. What does light do to an ion in the lower state, and what happens to an ion in the upper state?
2. Where is the electron, and where is it never found? Say it for a friend who cannot see the maps.
3. Write both functions, and find from the formula where $\psi_-$ is zero.
:::

## Two ideas at once

::: exercise exr:ion-make-it-one {level=2 kind=derivation}
Show that the area under $\psi_+^2$ in @eq:ion-two-functions is one, and do the same for $\psi_-^2$. Then somebody uses $1/\sqrt2$ for both. By how many percent is the area wrong at 2.5 bohr for the sum, and by how many for the difference?
:::

::: exercise exr:ion-density-in-the-middle {level=2 kind=computation}
*Before you compute:* do you expect the density in the middle, compared with half of each atom, to grow by a larger factor when the protons are near each other or when they are far apart? Write it down.

1. Show that this factor is $2/(1 + S)$ for the sum.
2. Compute it at 1, 2.5 and 6 bohr.
3. Compute the density of the sum in the middle at 2 and at 6 bohr. Now say in one sentence why a large factor does not mean a strong bond.
:::

::: exercise exr:ion-read-the-slope {level=2 kind=derivation}
Look at @fig:ion-two-costs and use only @eq:ion-virial.

1. The curve $E(R)$ falls when you come in from far away. Show that then the kinetic energy is smaller than $-E$.
2. At 4 bohr the exact energy is −0.5461, and the slope is 0.0270. Find both energies. Which of them is lower than in the free atom?
3. At 1.5 bohr the energy is −0.5823, and the slope is −0.1031. Do it again.
4. Is there a distance at which *both* energies are lower than in the free atom? Use the figure, and then the text of @sec:ion-two-costs.
:::

::: exercise exr:ion-helium-and-a-proton {level=2 kind=data views=true}
Put one electron near a helium nucleus and a proton. @fig:ion-problem-heh has the two lowest curves of $\ce{HeH^{2+}}$, exact.

1. The curves end on the right at −2 and at −0.5. What stands at each end? Check both numbers with the energy of an atom with one electron, $-Z^2/2$.
2. Is there a bond in the lowest state? At 8 bohr its energy is −1.875. Which old law gives this number?
3. Describe the lowest state in three views, and compare it with $\ce{H2+}$. Where is the electron?
4. The second curve has a shallow valley near 4 bohr. How deep is it in electronvolts, if the energy there is −0.5311? Would an ion in this valley stay there?
:::

::: figure fig:ion-problem-heh {fig=q1-10-problem-heh-two-plus width=0.95}
For @exr:ion-helium-and-a-proton: the two lowest curves of one electron with a helium nucleus and a proton.
:::

::: exercise exr:ion-three-weights {level=2 kind=data}
Use the table of @ex:ion-three-ions. A tritium nucleus weighs 5496.9 electrons, a deuteron 3670.5 and a proton 1836.2.

1. For two equal nuclei the reduced mass is half the mass of one. Show that the zero-point energies of $\ce{H2+}$ and $\ce{D2+}$ go nearly as one over its root.
2. Foretell the zero-point energy of $\ce{T2+}$ and the energy that breaks it.
3. The ratio in part 1 is not exactly the one of the roots. What does this say about the curve?
4. Why would the *best distance* of the curve not tell you which of the three ions you have?
:::

::: exercise exr:ion-jellyfish {level=2 kind=context}
A magazine prints a picture of $\ce{H2+}$: two red balls at the left and the right, and between them a glowing blue jellyfish that holds a ball with each arm. The line below says: "The electron sits exactly in the middle and glues the nuclei together. This releases the energy that is stored in the bond." (The picture and the line are invented.)

1. What is right in it?
2. Find three things that this chapter would say in another way. Give a number for each where you can.
3. Write a better line of at most 30 words.
:::

## An evening each

::: exercise exr:ion-more-up {level=3 kind=derivation}
1. Prove @rem:ion-antibonding from @eq:ion-lcao.
2. Two electrons are in $\psi_+$ and two in $\psi_-$, and they do not feel each other. Show that the sum of the four energies is $4\alpha - \dfrac{4S(\beta - \alpha S)}{1 - S^2}$.
3. What is the sign of the second term? What does it say about two helium atoms?
:::

::: exercise exr:ion-far-away {level=3 kind=derivation}
Far away the proton is a small charge for the atom. Chapter 9 finds that an atom in an electric field $F$ gains $\frac12\,\alpha_\mathrm{pol}F^2$, and for hydrogen $\alpha_\mathrm{pol} = 4.5$ in these units.

1. Show that the energy of the ion goes as $-0.5 - 2.25/R^4$ at long distance.
2. At 10 bohr the two exact energies are −0.500579 and −0.499901. Their mean has no $\beta$ in it. Compare it with your formula.
3. At the same distance, how large is the part of the bond that comes from sharing? Half of the gap between the two states is a good measure.
4. Which of the two parts wins at 15 bohr? There the energies are −0.5000489 and −0.5000421.
:::

::: exercise exr:ion-let-them-lean {level=3 kind=computation}
Give each atom of the pair, besides its function $\mathrm{e}^{-\zeta r}$, one p function along the line. By symmetry two functions are left, the sum of the round ones (1) and the pair of the p functions that lean inwards (2). At 2 bohr, with sizes that a program chose, the areas are
$$ H_{11} = -\qty{0.58651}{}, \quad H_{12} = -\qty{0.35751}{}, \quad H_{22} = \qty{0.34020}{}, \quad S_{12} = \qty{0.40549}{}, \quad S_{11} = S_{22} = 1. $$

1. Write down the 2×2 problem of Chapter 7 and find the lower energy.
2. How deep is the valley now, in electronvolts? How much came from leaning?
3. The function (2) has the energy *+0.34*, far above the free atom. How can it help?
4. How much of (2) is in the best mixture, compared with (1)?
:::

::: exercise exr:ion-three-protons {level=3 kind=derivation}
Three protons stand at the corners of a triangle with equal sides $R$, and one electron comes (@fig:ion-problem-triangle). Give each proton one function. All three have the same $\alpha_3$, and each pair has the same $\beta_3$ and $S$.

1. Show that the function $\phi_\mathrm{A} + \phi_\mathrm{B} + \phi_\mathrm{C}$ has the energy $E = \dfrac{\alpha_3 + 2\beta_3}{1 + 2S}$.
2. Show that $\phi_\mathrm{A} - \phi_\mathrm{B}$ has $\dfrac{\alpha_3 - \beta_3}{1 - S}$. Which other function has the same energy?
3. At 2.5 bohr $\alpha_3$ = −0.081, $\beta_3$ = −0.160 and $S$ = 0.458, with the push of all three protons. Compute the lowest energy. Compare it with $\ce{H2+}$ and a proton far away, −0.565 with the same functions.
4. Does one electron hold three protons? What changes with a second electron, and what does not?
:::

::: figure fig:ion-problem-triangle {fig=q1-10-problem-triangle-of-protons width=0.95}
For @exr:ion-three-protons: three protons with one electron and with two, and the levels that three functions make.
:::

::: exercise exr:ion-one-electron-of-carbon {level=3 kind=context}
You are asked to judge a report: "We have a crystal in which two carbon atoms are held by *one* electron."

1. X-rays give the distance of the two atoms. Which distances would speak against the claim, and why is a distance between 154 and 335 pm not yet a proof?
2. One electron without a partner can be seen with a magnet. What does that show, and what does it not show?
3. The two atoms swing against each other. What would the frequency tell you that the distance does not?
4. Name one more thing that could keep two atoms at 292 pm without any bond between them. How would you test it?
:::
