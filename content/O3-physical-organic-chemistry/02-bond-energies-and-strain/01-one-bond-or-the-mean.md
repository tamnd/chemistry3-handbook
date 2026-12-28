---
title: One Bond, or the Mean of Four
---

A flame does not weigh a bond. It weighs a whole molecule, with all its bonds and all its troubles in one sum. From many such sums chemists have made tables with a number for "the" C−H bond and "the" C−C bond. Before we use them to find the price of a bent joint, we should know what these numbers are.

::: figure fig:str-three-views {fig=o3-02-three-views-strain width=1}
Three views of one gas. You see a flame, you draw a ring, and the calorimeter gives one heat for the whole molecule. Nothing on this page is a photograph.
:::

## Take methane apart {#sec:str-four-steps}

Start with a molecule that has nothing but C−H bonds, four of them and all alike. Pull off one hydrogen atom. Then the next, and the next, until a bare carbon atom is left.

$$ \ce{CH4 -> CH3 + H}, \quad \ce{CH3 -> CH2 + H}, \quad \ce{CH2 -> CH + H}, \quad \ce{CH -> C + H} $$

Four equal bonds, four equal prices? Say yes or no before you look at @fig:str-four-steps.

::: figure fig:str-four-steps {fig=o3-02-first-bond-and-mean-bond width=1}
The four steps of methane, computed from the heats of formation of methane, of its three pieces and of the two atoms [@linstrom2026]. The broken line is the mean. No step lies on it.
:::

The steps cost 438, 459, 426 and 341 kJ/mol. The last hydrogen atom comes off for a hundred less than the first. And look at the mean, 416 kJ/mol. It is the number in the tables of bond energies (@def:bon-bond-energy), and *not one* of the four steps has it.

How can that be? In methane the four bonds are alike, so any of them would cost 438 as the *first* one. But after the first step there is no methane any more. The next bond is broken in $\ce{CH3}$, a different particle: flat, with one single electron. What we call "the second C−H bond of methane" is the first one of something else.

So there are two different quantities, and they need two different names.

::: definition def:str-bond-dissociation-energy (Bond dissociation energy) {lean="none: a definition by a measured heat of one step"}
The **bond dissociation energy** of a bond is the enthalpy change when this one bond of this one molecule breaks in the gas, and each of the two atoms keeps one electron. Here it is given for 298 K.

The *mean* bond energy is the enthalpy to break all bonds of one kind in a molecule, divided by their number.
:::

Read the first sentence again: *this one bond of this one molecule*. It is the energy of a step, from one state to another. It is not a property that sits in the bond and waits.

::: figure fig:str-take-one {fig=o3-02-take-one-hydrogen width=1}
From a molecule to two pieces. The bond dissociation energy is the height between two levels. It needs the heats of three things: the molecule, the piece with the single electron, and the hydrogen atom.
:::

@fig:str-take-one shows how such a number is made in practice. In symbols, for a molecule $\ce{RH}$,

$$ D(\ce{R-H}) = \Delta_\text{f}H(\ce{R}) + \Delta_\text{f}H(\ce{H}) - \Delta_\text{f}H(\ce{RH}). $$

The heat of the molecule comes from a flame. The heat of the piece R is the hard part, because a radical is gone in a moment. It is found from fast reactions or from ions, with an error of a few kJ/mol. We print whole numbers, and for the last digit nobody would bet much.

## Which hydrogen goes first? {#sec:str-which-first}

Now a molecule with different places. 2-Methylbutane has twelve hydrogen atoms at four kinds of carbon atoms.

::: figure fig:str-which-hydrogen {fig=o3-02-which-hydrogen-goes-first width=1}
2-Methylbutane, with its three kinds of C−H bonds. The energies are those of the model molecules ethane, propane and 2-methylpropane. The weakest bond is at the carbon atom with three neighbours.
:::

You met the order in @sec:rad-weakest: the bond at a carbon atom with one neighbour is the strongest, then two, then three. There the numbers came from one review. Here is a second way to them. We take the heats of formation of four molecules and their radicals from the WebBook and put them into the formula above.

::: example ex:str-weakest (The weakest bond from three heats)
**One C−H bond of 2-methylpropane.** *The heats of formation are −134.2 kJ/mol for the molecule, 48.0 for the radical without the hydrogen atom in the middle, and 218.0 for a hydrogen atom [@linstrom2026]. What does this bond cost?*

*Solution.*
$$ D = \qty{48.0}{} + \qty{218.0}{} - (\qty{-134.2}{}) = \qty{400.2}{kJ/mol}. $$

*Check.* The review has 404 [@blanksby2003]. The two differ by 4 kJ/mol, about as much as the errors of the heats of radicals allow. Both lie well below the 440 of methane.
:::

::: figure fig:str-ladder {fig=o3-02-ladder-of-c-h width=1}
The first C−H bond of six molecules in two ways: full marks from the heats of the WebBook [@linstrom2026], open marks from a review [@blanksby2003]. The two ways never differ by more than 4 kJ/mol. The broken line is the mean of the four bonds of methane.
:::

The ladder of @fig:str-ladder goes from 375 kJ/mol to 474. The low end is toluene, a liquid that catches fire easily and may harm an unborn child [@pubchem2026]. Its hydrogen comes from the $\ce{CH3}$ group. The high end is benzene, a liquid that can cause cancer [@pubchem2026]. A single "energy of the C−H bond" would be wrong by up to 60 kJ/mol. For a rate at room temperature that is a factor of ten billion.

Why does it cost so little at the middle carbon atom of 2-methylpropane? The usual answer is that the bond is weak. But a bond energy is a difference of two levels, so there are always two answers. Perhaps the molecule stands high. Or the pieces stand low. When the hydrogen atom has left, the rest does not stay as it was: the carbon atom becomes nearly flat, and the electrons of its neighbours lend it a little density (@sec:rad-weakest). All that relaxing is in the number. It is paid out by the *pieces*, after the bond is gone.

::: remark rem:str-both-ends (A difference has two ends)
Whenever someone explains a difference by looking at one end only, ask about the other end. This chapter will need the question three more times: for the strain of a ring, for its choice of a reference, and for the speed with which it opens.
:::

## Which number does your question need? {#sec:str-which-number}

Two quantities, then. When do you take which?

Ask what happens in your question. If a reaction *begins* by breaking one bond, the first step counts, and it takes the weakest bond it can find. The mean says nothing about it. If you want the heat of a whole reaction, and all bonds of a molecule go into the sum, the mean is a fair start. All four steps of methane together are 1663 kJ/mol, and four times the mean is the same by definition.

And the mean from *other* molecules? A table with one number for C−H and one for C−C treats every molecule as a bag of bonds. Look what such a table does with two molecules of the formula $\ce{C6H14}$, hexane and 2,2-dimethylbutane. Both have five C−C bonds and fourteen C−H bonds, so for the table they are one and the same. The measured heats of formation are −167.2 and −185.6 kJ/mol. An error of 18 kJ/mol is fine for a first look at a flame. For our bent straws it is too much, because the *whole* price of some rings is not much larger.

::: figure fig:str-check-one-or-mean {fig=o3-02-check-one-or-mean width=1}
For @chk:str-one-or-mean. Four questions on the left. On the right two numbers for one kind of bond.
:::

::: check chk:str-one-or-mean
1. Connect each question of @fig:str-check-one-or-mean with the number that it needs. One question needs neither of them. Which one?
2. The steps of water are 499 kJ/mol for $\ce{H2O -> OH + H}$ and 428 for $\ce{OH -> O + H}$ [@linstrom2026]. What is the mean, and which number tells you which bond goes first in a mixture of water and methane?
3. A friend says: "The bond in toluene is weak, so toluene must have a high energy." What has she left out?
:::

We need something better than a bag of bonds. The heat of an alkane should come out right within two or three kJ/mol, before we can say that a ring is *too* expensive. It turns out that one small change does it. Do not count bonds. Count groups.
