---
title: One Proton in the Vacuum
---

We have changed the solvent once, and the numbers moved by up to fourteen powers of ten. So how strong is an acid *by itself*? The only honest way to find out is to take all solvents away. One molecule, a good vacuum, and an instrument that can hold ions with electric and magnetic fields. That sounds like a thought experiment, but the tables of the NIST are full of such values [@linstrom2026].

## A price without a partner {#sec:sup-gas}

::: definition def:sup-gas-phase-acidity (Gas-phase acidity) {lean="none: a definition, with nothing to prove"}
The **gas-phase acidity** of an acid HA is the energy that is needed for
$$ \ce{HA} \longrightarrow \ce{H+} + \ce{A-} $$ {#eq:sup-gas}
when all three are single particles in a gas. As a heat at 298 K it is written $\Delta H_\mathrm{acid}$, and as a Gibbs energy $\Delta G_\mathrm{acid}$. A *large* value means a *weak* acid.
:::

In this equation the proton has no partner. In water it always has a partner (@sec:pro-never-alone). Here nobody takes it. So the price is high.

::: figure fig:sup-vacuum {fig=o3-04-proton-in-a-vacuum width=1}
What it costs to take a proton away, in water and in the gas, on one scale. The bars for water are the Gibbs energies that belong to the p$K_\mathrm{a}$. In the gas even hydrogen iodide pays 1315 kJ/mol.
:::

In water the proton of methanol costs $15.5 \times 5.71 = 88$ kJ/mol. In the gas it costs 1597 ± 8 kJ/mol. That is about four times as much as breaking the bond of HCl into two atoms. It is clear now why a gas of HCl is a gas of whole molecules and no acid at all. If you insisted on a p$K_\mathrm{a}$ for methanol in the vacuum, you would need the Gibbs energy of this step, 1573 kJ/mol (@sec:sup-cycle uses it), and it would be about 276. Nobody writes such numbers, and so the gas has a ladder in kJ/mol.

| Acid | $\Delta H_\mathrm{acid}$, kJ/mol | Acid | $\Delta H_\mathrm{acid}$, kJ/mol |
| ------------------------ | ------------ | ------------------------ | ------------ |
| benzoic acid | 1423 ± 9 | *tert*-butanol | 1568 ± 4 |
| benzenethiol | 1424 ± 9 | 2-propanol | 1569 ± 4 |
| acetic acid | 1457 ± 6 | ethanol | 1587 ± 4 |
| phenol | 1462 ± 10 | methanol | 1597 ± 8 |
| cyclopentadiene | 1481 ± 9 | toluene | 1600 ± 2 |
| 2,2,2-trifluoroethanol | 1513 ± 10 | water | 1635 |

The values are from the NIST [@linstrom2026], and that of water is from the tables of Reich [@reich2024].

::: figure fig:sup-gas-ladder {fig=o3-04-gas-ladder width=1}
Seven acids in the gas. The best acid stands at the bottom. Look for the three alcohols, and then look who stands next to methanol.
:::

## Three surprises {#sec:sup-surprises}

- *The alcohols stand in the other order.* *tert*-Butanol, 2-propanol, ethanol, methanol. The more carbon atoms, the better the acid.
- *Toluene is as good an acid as methanol.* The two values, 1600 ± 2 and 1597 ± 8, are equal within their errors. In water 25 powers of ten lie between them. You were asked to guess this at the start of the chapter. Did you?
- *Water is the poorest acid of the twelve.* In its own liquid it stands before methanol. In the gas even toluene gives its proton away more cheaply. A water molecule needs other water molecules to be the acid that you know.

What about the old reason, that methyl groups push electrons toward the oxygen atom and make the anion worse? It foretells the *same* order in the gas, since a push inside the molecule does not ask where the molecule is. The gas has the other order. So the data rule this reason out as the main one. This does not mean that methyl groups do nothing. It means that something else is stronger.

## Why the bigger one is better {#sec:sup-bigger}

An anion in a liquid can lean on its neighbours. In the gas it has only itself.

::: figure fig:sup-bigger {fig=o3-04-bigger-alkyl-spreads-charge width=1}
Methoxide and the anion of *tert*-butanol in the gas. The minus pushes the electron clouds of the C−H and C−C bonds a little away from itself. The more clouds are near, the more they give way together, and the lower lies the anion.
:::

The minus on the oxygen atom pushes at all the electron clouds around it. They give way a little, and their far sides become richer. In this way each group near the charge takes a part of the strain. How easily a cloud gives way is its polarizability (you meet the word again in Q1), and a big group has more of it than a small one (@fig:sup-bigger). A hydrogen atom has almost none. So the anion of *tert*-butanol, with three methyl groups, is better off than methoxide, and that of water, with one hydrogen atom, is worst off.

The minus on the anion of toluene sits on carbon, which is a bad place for it. But it spreads into the ring, and the ring is big and soft. Together this brings toluene level with methanol.

## How to weigh a proton with nobody around {#sec:sup-how-measured}

How does one measure 1597 kJ/mol without a flask? One does not measure it at once. One lets two acids fight for one proton.

::: figure fig:sup-build {fig=o3-04-how-the-gas-ladder-is-built width=1}
Two anions and one proton in a trap. In the end the mixture shows who holds the proton better, and by how much. Many such pairs make a chain, and one end of the chain is fastened to an acid whose value follows from other data.
:::

Put the anion $\ce{B-}$ and the acid AH into the trap. The proton goes over and comes back,
$$ \ce{AH + B- <=> BH + A-}, $$ {#eq:sup-compete}
and after some time the instrument counts the ions. Their ratio is a balance constant, and the constant gives $\Delta G$, the *difference* of the two acids. Most values of the table come from such differences [@linstrom2026]. One pair gives a rung, and many pairs give a ladder. But a ladder floats in the air until one rung is fastened to the ground. For this one takes an acid with a value from another kind of experiment, such as HCl (Section 4.4).

This has a useful result for the errors. If the fastened rung is off by 8 kJ/mol, all rungs are off by the same 8. The distance between two rungs of one paper does not care. For the four alcohols three papers have complete ladders, and from methanol down to *tert*-butanol they give 23, 29 and 26 kJ/mol. So the absolute values are known to within some 4 to 10 kJ/mol, and yet nobody doubts the order.

::: figure fig:sup-errors {fig=o3-04-error-bars-of-the-ladder width=1}
The ladder of the gas with its errors. Where two bars overlap, this table cannot say which acid is the stronger one.
:::

::: example ex:sup-phenol-and-acetic (Phenol and vinegar)
*In water acetic acid has 4.76 and phenol has 9.99. In the gas they have 1457 ± 6 and 1462 ± 10 kJ/mol. Which is the stronger acid?*

*Solution.* In water it is acetic acid, by 5.23 units. That is a factor of 170,000, or 29.9 kJ/mol. In the gas the difference is 5 kJ/mol. Its error is $\sqrt{6^2 + 10^2} = 12$ kJ/mol. A difference of 5 ± 12 has no sign that one could trust. The two acids are *equal within the errors*.

*What it means.* Acetate has its minus on two oxygen atoms, and phenoxide has it on one oxygen atom and a ring. By themselves the two are equally good. Water breaks the tie. It can hold two oxygen atoms with hydrogen bonds, and it can do little for the carbon atoms of a ring.
:::

::: figure fig:sup-check-gas {fig=o3-04-check-gas-or-water width=1}
Three ladders without labels, for @chk:sup-gas. One is water, one is DMSO, and one is the gas.
:::

::: check chk:sup-gas
1. Which of the ladders in @fig:sup-check-gas is which? How did you find out?
2. "$\Delta H_\mathrm{acid}$ of methane is 1744 kJ/mol, so methane is a strong acid." What went wrong?
3. Where on the ladder of the gas would you put 1-propanol? Give two numbers between which it should lie.
4. An invented case: two papers give 1451 ± 9 and 1462 ± 10 for two acids. A third paper has both acids in one trap, and there the first one is better by 11 ± 1. What do you know now that you did not know before?
:::
