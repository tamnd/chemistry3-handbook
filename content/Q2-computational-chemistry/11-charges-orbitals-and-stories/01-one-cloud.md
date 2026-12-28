---
title: One cloud
---

A run has ended. At the bottom of the file stand an energy, a dipole moment, a list of levels, a list of charges and more. All of them have four digits after the point, and all look alike. Which of them could a person in a laboratory measure?

## What the program computes {#sec:chg-what-is-computed}

Hartree-Fock and B3LYP both end with a table $\mathsf P$ and with it a density: at each place of space it says how many electrons there are per volume. @fig:chg-cloud shows the density of methanol on planes at different heights above the heavy atoms. In the plane of the atoms you see sharp peaks at the nuclei. Higher up the peaks are gone, and what is left is a smooth hill.

::: figure fig:chg-cloud {fig=q2-11-cloud-of-methanol width=1 interactive=cloud-of-methanol}
The cloud of methanol (B3LYP/def2-TZVP) in planes at three heights. Neighbouring lines differ by a factor of two. Slide the plane up and down, and look for the place where carbon ends and oxygen begins.
:::

This cloud is no story. X-rays are scattered by electrons, so a crystal answers with a pattern that depends on the density, and from the pattern people work out maps of it. Our map is computed with one method and one set, and it has an error. But there is something in nature with which you can compare it.

Now walk along the line from carbon to oxygen, as in @fig:chg-bond. The density falls from the carbon nucleus, goes through a low place, and rises to the oxygen nucleus. Nothing on the way says "here is the border". The lowest place could be one, and some rules take a surface through such places. It is a choice, and other choices are as good.

::: figure fig:chg-bond {fig=q2-11-where-is-the-atom width=1}
The density of methanol along the line through carbon and oxygen (B3LYP/def2-TZVP). The scale goes in powers of ten. The marks are the two nuclei and the lowest place between them.
:::

@@bondtext@@

## The poles of a cloud {#sec:chg-poles}

From the density you can compute numbers that need no border. The first is the number of electrons. The next one is the dipole moment. P1 made it from two charges and a distance. Here there are point charges, the nuclei, and a cloud. So each nucleus adds its charge times its place, and each piece of the cloud takes its charge times its place away.

::: law law:chg-dipole (The dipole moment of a molecule) {evidence=lab:chg-dipole-by-three lean="none: a definition of physics, a sum over nuclei and an integral over the cloud"}
A molecule has nuclei with the charges $Z_\mathrm A$ at the places $\mathbf R_\mathrm A$, and electrons with the density $\rho$. In atomic units its dipole moment is
$$ \boldsymbol\mu = \sum_\mathrm A Z_\mathrm A\,\mathbf R_\mathrm A - \int\rho\,\mathbf r\,\mathrm dV. $$ {#eq:chg-dipole}
If the molecule has no charge as a whole, the zero point of the places does not matter.
:::

One atomic unit of a dipole moment is 2.5417 D. The formula has every electron in it and no atom, except for the nuclei, which are points. And the result can be measured: a gas in an electric field shows it, and so do the lines of turning molecules.

::: example ex:chg-measured-dipoles (Is our cloud good?)
*Compute the dipole moment from the cloud, and look up the measured one.* B3LYP/def2-TZVP gives @@dmeoh@@ D for methanol, @@dh2o@@ D for water and @@dh2co@@ D for formaldehyde. (The last one is a gas that is poisonous and can cause cancer [@nciformaldehyde2024]. We need it on paper.) The measured values are 1.67, 1.86 and 2.33 D [@cccbdbdipoles2022].

*Errors.* Computed minus measured: @@dmeohe@@, @@dh2oe@@ and @@dh2coe@@ D.

*What does this tell?* The cloud leans to the right side, and by nearly the right amount. It does not tell you that the cloud is right everywhere. A mistake near a nucleus, equal on all sides, does not change the dipole moment at all.
:::

## Two boxes {#sec:chg-two-boxes}

Now you can sort. @fig:chg-boxes has two boxes. The left box holds numbers that nature has too. You may subtract a measured value from them and call the difference an error. The right box holds numbers that need a rule made by people. Another rule gives another number, and no instrument can say which one is right.

::: figure fig:chg-boxes {fig=q2-11-two-boxes width=1}
Two boxes for the results of a program. Left: a measurement can judge them. Right: a rule must be named, and only the use can judge the rule.
:::

The right box is not a box of rubbish. Take the price of a flat for each square metre. Somebody had to decide whether the balcony counts, and in another town they decide otherwise. The number is still useful, as long as you know who counted and how. The trouble begins when the name of the rule gets lost.

Here is a case that many people sort wrongly. @fig:chg-difference shows where methanol has more density than its free atoms would have at the same places, and where it has less. It looks like a photograph of the bonds. But what is a "free atom at the same place"? We took atoms from Hartree-Fock and spread their electrons evenly over all directions. A free oxygen atom has a cloud that is not round, and it can stand in many ways. So the map has a choice in it, and it belongs in the right box.

::: figure fig:chg-difference {fig=q2-11-difference-cloud width=1}
The cloud of methanol minus the clouds of its free atoms, in the plane of the heavy atoms. Blue: more electrons than before. Orange: fewer. The molecule is computed with B3LYP and the free, round atoms with Hartree-Fock, both with def2-TZVP.
:::

@@difftext@@

::: check chk:chg-sort-ten
@fig:chg-check-sort has ten results of a program. Which of them can a measurement judge? For each of the others, say what has to be named beside the number.
:::

::: figure fig:chg-check-sort {fig=q2-11-check-sort-ten width=1}
Ten results for the same molecule. Sort them.
:::
