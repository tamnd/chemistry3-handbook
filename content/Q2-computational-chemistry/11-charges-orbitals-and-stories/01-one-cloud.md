---
title: One cloud
---

A run has ended. At the bottom of the file stand an energy, a dipole moment, a list of levels, a list of charges and more. All of them have four digits after the point, and all look alike. Which of them could a person in a laboratory measure?

## What the program computes {#sec:chg-what-is-computed}

Hartree-Fock and B3LYP both end with a table $\mathsf P$ and with it a density: at each place of space it says how many electrons there are per volume. Go back to the map on the right of @fig:chg-three-views. It shows the density of water in the plane of its atoms. The lines crowd round the oxygen nucleus, for there the cloud has a sharp peak. Toward the hydrogen atoms they only bulge. Further out, each line goes round all three atoms together. Look for the place where oxygen ends and hydrogen begins. You find a slope and no fence.

This cloud is no story. X-rays are scattered by electrons, so a crystal answers with a pattern that depends on the density, and from the pattern people work out maps of it. Our map is computed with one method and one set, and it has an error. But there is something in nature with which you can compare it.

Now walk along the line from oxygen to one of the hydrogen atoms, as in @fig:chg-bond. The density falls steeply from the oxygen nucleus. Then it lies nearly flat for some tens of picometres, and behind the hydrogen nucleus it falls again. Nothing on the way says "here is the border". The flat part has a lowest place, and some rules take a surface through such places. It is a choice, and other choices are as good.

::: figure fig:chg-bond {fig=q2-11-where-is-the-atom width=1}
The density of water along the line through oxygen and one hydrogen atom, by Hartree-Fock/STO-3G. The scale goes in powers of ten. The marks are the two nuclei and the lowest place between them.
:::

The lowest place lies 73 pm from oxygen, with a density of 0.370 atomic units. The hump behind it reaches only 0.381. So a border at this place hangs on a difference of 0.01. And the set is small. The true cloud has a small peak at each hydrogen nucleus too, and the round functions of STO-3G are too smooth to show it.

::: remark rem:chg-to-come (Numbers that are still to come)
We planned 29 runs for this chapter, and three of them have a result here. Two are water with B3LYP in the sets STO-3G and 6-31G*. The third gives the orbitals of water by Hartree-Fock/STO-3G, from which we also drew the maps of the cloud. Still to come are water in two larger sets, seven more molecules, methanol and formaldehyde among them, and maps of the cloud in a large set. Until then you find no number of ours for them. We leave the places open and put nothing into them.
:::

## The poles of a cloud {#sec:chg-poles}

From the density you can compute numbers that need no border. The first is the number of electrons. The next one is the dipole moment. P1 made it from two charges and a distance. Here there are point charges, the nuclei, and a cloud. So each nucleus adds its charge times its place, and each piece of the cloud takes its charge times its place away.

::: law law:chg-dipole (The dipole moment of a molecule) {evidence=lab:chg-dipole-by-three lean="none: a definition of physics, a sum over nuclei and an integral over the cloud"}
A molecule has nuclei with the charges $Z_\mathrm A$ at the places $\mathbf R_\mathrm A$, and electrons with the density $\rho$. In atomic units its dipole moment is
$$ \boldsymbol\mu = \sum_\mathrm A Z_\mathrm A\,\mathbf R_\mathrm A - \int\rho\,\mathbf r\,\mathrm dV. $$ {#eq:chg-dipole}
If the molecule has no charge as a whole, the zero point of the places does not matter.
:::

One atomic unit of a dipole moment is 2.5417 D. The formula has every electron in it and no atom, except for the nuclei, which are points. And the result can be measured: a gas in an electric field shows it, and so do the lines of turning molecules.

::: example ex:chg-measured-dipoles (Is our cloud good?)
*Compute the dipole moment of water from the cloud, and look up the measured one.* B3LYP gives 1.66 D in the set STO-3G and 2.09 D in 6-31G*, both at the minimum of B3LYP/6-31G*. The measured value is 1.86 D [@cccbdbdipoles2022].

*Errors.* Computed minus measured: −0.19 and +0.23 D.

*What does this tell?* The cloud leans to the right side, and the amount is wrong by 10 to 13 %. So these two sets are too small for a good dipole moment, and you know it, because there is a measured value. The test does not tell you that the cloud is right everywhere. A mistake near a nucleus, equal on all sides, does not change the dipole moment at all.
:::

## Two boxes {#sec:chg-two-boxes}

Now you can sort. @fig:chg-boxes has two boxes. The left box holds numbers that nature has too. You may subtract a measured value from them and call the difference an error. The right box holds numbers that need a rule made by people. Another rule gives another number, and no instrument can say which one is right.

::: figure fig:chg-boxes {fig=q2-11-two-boxes width=1}
Two boxes for the results of a program. Left: a measurement can judge them. Right: a rule must be named, and only the use can judge the rule.
:::

The right box is not a box of rubbish. Take the price of a flat for each square metre. Somebody had to decide whether the balcony counts, and in another town they decide otherwise. The number is still useful, as long as you know who counted and how. The trouble begins when the name of the rule gets lost.

Here is a case that many people sort wrongly. Some papers print a map that shows where a molecule has more density than its free atoms would have at the same places, and where it has less. It looks like a photograph of the bonds. But what is a "free atom at the same place"? A free oxygen atom has a cloud that is not round, and it can stand in many ways. Somebody has to choose one of them, or a mean of all. So the map has a choice in it, and it belongs in the right box.

::: check chk:chg-sort-ten
@fig:chg-check-sort has ten results of a program. Which of them can a measurement judge? For each of the others, say what has to be named beside the number. (The molecule is methanol, a poison that can blind and kill [@pubchemmethanol2026]. Here it stays on paper.)
:::

::: figure fig:chg-check-sort {fig=q2-11-check-sort-ten width=1}
Ten results for a molecule of methanol. Sort them.
:::
