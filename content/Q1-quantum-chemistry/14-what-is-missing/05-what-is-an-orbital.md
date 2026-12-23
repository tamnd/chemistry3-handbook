---
title: What is an orbital?
---

You have reached the end of the volume with one electron, two electrons and many. Two things are left to do. The first is a map of the next steps. The second is a question that has waited since P1: what *is* an orbital?

## Three ways on {#sec:mis-three-ways}

All configurations are too many. One determinant is too little. Between the two there are several roads, and each of the next volumes takes one.

::: figure fig:mis-ladder-to-the-next-volumes {fig=q1-14-ladder-to-the-next-volumes width=1}
Three ways on from the best determinant. Q2 asks how good it can get and at which price. Q3 adds configurations in a clever order. Q4 leaves the wave function and works with the density.
:::

- *Stay with one determinant and use it well.* Which set of functions, how to find a shape, how to compute a vibration, which errors fall out? This is Volume Q2.
- *Add configurations, but not all.* First the pairs, then what the pairs do to each other. The coupled clusters of @ex:mis-four-bonds belong here, and so do the methods for bonds that break. This is Volume Q3.
- *Change the question.* The energy can also be found from the density of the electrons, one hill in three directions in place of a function of all electrons. In principle nothing is missing then. In practice one term has to be guessed, and it is the rest of this chapter in new clothes. This is Volume Q4.

::: rule rule:mis-which-volume (Which volume for which question) {lean="none: advice, not a theorem"}
Ask two things. *Are pairs broken?* If not, a length, a shape or a vibration can come from one determinant (Q2) or from the density (Q4). If yes, you need the rest, and Q3 or Q4 has it. *Do electrons have to decide?* If so, begin with more than one determinant (Q3).
:::

There is one reason why the configurations come in such numbers, and you have seen it in helium. Put one electron at a place and let the other one pass by. The exact function has a sharp point downward where they meet, a kink (@sec:hli-distance). Orbitals are smooth there. To build a kink from smooth curves you need very many of them (@fig:mis-cusp-of-two-electrons).

::: figure fig:mis-cusp-of-two-electrons {fig=q1-14-cusp-of-two-electrons width=1}
The function of helium when both electrons are 0.5 bohr from the nucleus, against the angle between them. Four sets with more and more kinds of functions, from s alone to s, p, d, f and g. They come nearer to a kink at 0° and never reach it. Computed.
:::

It is like a corner that you want to build from round stones. Smaller and smaller stones make it better, and no number of them makes it sharp. The cure is old: put the distance $r_{12}$ into the function itself, as Hylleraas did for helium (Chapter 8). Volume Q3 does it for molecules.

## Two sets of orbitals, one molecule {#sec:mis-same-density}

Ethene has a double bond. In Volume P1 it was made of two different orbitals: a $\sigma$ in the plane of the atoms, and a $\pi$ above and below it. The program finds the same. But you can turn the two into each other:
$$ \psi_\mathrm{a} = \frac{\psi_\sigma + \psi_\pi}{\sqrt2}, \qquad \psi_\mathrm{b} = \frac{\psi_\sigma - \psi_\pi}{\sqrt2} . $$ {#eq:mis-bent}
What comes out are two equal orbitals, one bent upward and one bent downward, like two bananas (@fig:mis-same-density-other-orbitals). Which of the two pictures is right?

::: figure fig:mis-same-density-other-orbitals {fig=q1-14-same-density-other-orbitals width=1}
The double bond of ethene, cut upright through the two carbon atoms. Above, σ and π. Below, the two bent orbitals. On the right the density of the four electrons, which is the same for both. Computed with one determinant and the set cc-pVTZ.
:::

::: derivation der:mis-turn (Nothing changes)
*Step 1. The determinant.* Take two electrons of equal spin in $\psi_\sigma$ and $\psi_\pi$. Their determinant has two columns. Put $\psi_\mathrm{a}$ and $\psi_\mathrm{b}$ into the columns in their place. By the rules of @sec:spi-three-rows you may add one column to another, and the value stays the same. The two new columns are such sums, with factors in front.

*Step 2. The factor.* For two rows, write it out:
$$ \begin{vmatrix} \psi_\mathrm{a}(1) & \psi_\mathrm{b}(1) \\ \psi_\mathrm{a}(2) & \psi_\mathrm{b}(2) \end{vmatrix} = \frac12\bigl[(\sigma_1 + \pi_1)(\sigma_2 - \pi_2) - (\sigma_1 - \pi_1)(\sigma_2 + \pi_2)\bigr] = -(\sigma_1\pi_2 - \pi_1\sigma_2) . $$
It is the old determinant with the other sign.

*Step 3. Read it.* The sign of a wave function cannot be measured. So the two sets of orbitals describe *one and the same state*. The energy, the density, the dipole and every other number are equal.
:::

For the density you can see it with one line: $\psi_\mathrm{a}^2 + \psi_\mathrm{b}^2 = \psi_\sigma^2 + \psi_\pi^2$, because the mixed terms cancel. It works for any angle, not only for 45°. Turn the pair yourself in @fig:mis-turn-the-orbitals.

::: figure fig:mis-turn-the-orbitals {fig=q1-14-turn-the-orbitals width=1 interactive=turn-the-orbitals}
You turn a pair of orbitals, an s and a p of one atom. Each of the two changes its form. Their two densities together stay the same at every point. The printed page shows 0° and 45°.
:::

So the question "which orbitals are the right ones?" has no answer, as long as you ask about the whole molecule. There are *useful* ones. The $\sigma$ and $\pi$ belong to the levels, and when light takes one electron away, they tell you its price (@law:scf-koopmans). The bent ones belong to the drawing with two lines between the atoms. P1 uses both, and now you see why it may.

## An honest answer {#sec:mis-honest}

In 2004 a paper had the title "Tomographic imaging of molecular orbitals" [@itatani2004]. Nitrogen molecules were turned into one direction and hit with very short flashes of light. From the light that came back, the authors computed a picture that looks like the highest orbital of nitrogen, with its hills and its nodes. Was an orbital photographed?

The measurement is real, and so is the picture. But think of what was measured. An electron left the molecule and came back. Such an experiment compares *two states*: the molecule with 14 electrons, and the ion with 13. The function that connects the two has the form of one orbital, nearly. It has a name of its own, and it exists for the exact states also, where no determinant is left. Truhlar and four other authors say it plainly: what is seen in such experiments are not the orbitals of a determinant, but these functions between two states [@truhlar2019]. Krylov has written a whole article on how useful they are [@krylov2020].

::: figure fig:mis-what-pictures-show {fig=q1-14-what-pictures-show width=1}
What an experiment compares when somebody shows a picture of an orbital: the molecule before, and the ion after. The difference has the form of one orbital, nearly.
:::

So here is our answer, in three sentences.

- An orbital is a function of *one* electron, and we make it so that we can build the function of many electrons from it.
- For the hydrogen atom it is the state itself. For all others it is a building stone, and other stones can build the same house.
- The best stones say something true about what happens when *one* electron leaves or comes, and this is why chemists can see them in their measurements.

This is less than some books promise. It is still a lot. With one determinant of good orbitals you have more than 99 percent of the energy of nearly any molecule, its shape, and a word for each of its bonds.

::: check chk:mis-orbital
1. Which of the three sentences in @fig:mis-check-orbital are right?
2. Somebody turns the two orbitals of the σ bond and the π bond of ethene by 30° and not by 45°. What happens to the energy of the determinant?
3. Could you turn a filled orbital into an *empty* one in the same way, and nothing would change?
4. For which question do you need Q4 and for which Q3: the shape of a drug with 60 atoms; the energy to pull $\ce{F2}$ apart?
:::

::: figure fig:mis-check-orbital {fig=q1-14-check-orbital width=0.95}
For question 1. Three sentences about orbitals.
:::
