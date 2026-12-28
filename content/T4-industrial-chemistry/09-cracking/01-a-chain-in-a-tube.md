---
title: A chain in a tube
---

Ethane is a dull molecule. It has two carbon atoms and six hydrogen atoms, and no part of it invites anybody to react. No catalyst helps in a steam cracker, and there is no air in the tube. There is only heat. What can heat do to a molecule that has nobody to talk to?

## Which bond gives way first? {#sec:crk-weak-bond}

It can shake it until a bond breaks. Ethane has two kinds of bonds, and they do not cost the same.

| Bond | Energy to break it evenly, in kJ/mol |
| --- | ---: |
| $\ce{H3C-CH3}$ in ethane | 377 |
| $\ce{C2H5-H}$ in ethane | 423 |
| $\ce{CH3-H}$ in methane | 439 |
| $\ce{H-H}$ in hydrogen | 436 |

The numbers are for 25 °C [@blanksby2003]. The cheapest one in ethane is the bond between the two carbon atoms. So the molecule does *not* begin by losing hydrogen, although the equation of the plant looks like it. It breaks in the middle (@fig:crk-ethane-breaks).

::: figure fig:crk-ethane-breaks {fig=t4-09-ethane-breaks width=1}
The start. The bond of 377 kJ/mol breaks evenly, and each carbon atom keeps one electron of the pair. The two half-arrows show the two electrons.
:::

Two methyl radicals fly apart. That is an even break, as in Volume O1 (@def:rad-homolysis), only that there the light did it and here the heat does.

377 kJ/mol is a high price. At 25 °C practically no molecule can pay it. At 850 °C a few can, now and then, and a few are enough. The next step shows why.

## One turn, one ethene {#sec:crk-chain}

A methyl radical has one electron too few, and ethane is all around it. So it takes a hydrogen atom from the next ethane. It leaves as methane, and an ethyl radical stays behind:

$$\ce{CH3^. + C2H6 -> CH4 + C2H5^.}$$

This happens once for each methyl radical. The ethyl radical now begins the part that counts (@fig:crk-chain-of-ethane).

::: figure fig:crk-chain-of-ethane {fig=t4-09-chain-of-ethane width=1 interactive=chain-step-by-step}
The two steps that repeat. In step 1 the ethyl radical breaks a bond *beside* the carbon atom with the single electron, and ethene is ready. In step 2 the hydrogen atom takes a hydrogen from a fresh ethane, and the ethyl radical is back.
:::

*Step 1.* The ethyl radical lets go of a hydrogen atom. It does not lose it from the carbon atom with the single electron. It loses it from the neighbour:

$$\ce{C2H5^. -> C2H4 + H^.}$$

One electron of the C−H bond pairs up with the single electron, and this makes the second bond of ethene. The other electron leaves with the hydrogen atom. Look at the three half-arrows in the figure, and check that you find all three electrons again on the right.

*Step 2.* The hydrogen atom is small and fast, and it has no partner. It takes a hydrogen from the next ethane:

$$\ce{H^. + C2H6 -> H2 + C2H5^.}$$

Now there is an ethyl radical again. Add the two steps, and cross out what stands on both sides. What is left is the equation of the plant: one ethane has become one ethene and one hydrogen. No bond between two *carbon* atoms broke in this turn. That happened once, at the start.

> **Break beside, not at.** A carbon radical cuts the bond that is one place away from its single electron. It gives a double bond and a smaller radical. This one rule explains most products of a cracker.

::: example ex:crk-the-hills (What does each step cost?)
*The question.* The table of bonds gives the energy of each step. Which step is the hard one? Do the steps add up to the heat of the reaction, 136.9 kJ/mol?

*The plan.* The energy of a step is what it breaks minus what it makes.

*Step 2.* It breaks a C−H bond of ethane and makes an H−H bond: $423 - 436 = -13$ kJ/mol. This goes easily.

*The methyl radical.* It breaks the same C−H bond and makes one in methane: $423 - 439 = -16$ kJ/mol. This goes easily too.

*Step 1.* We have no bond energy for the hydrogen that leaves an *ethyl radical*. But the whole turn has to give 137, whichever way it goes. So step 1 costs $137 - (-13) = 150$ kJ/mol.

*Look back.* The start costs 377, and the hard step of the wheel only 150. The hydrogen of ethane costs 423, and the one of the ethyl radical 150, although both are C−H bonds. The difference is the second bond of ethene, which is made in the same moment. All these numbers are for 25 °C.
:::

So the chain is a way *around* a hill. To pull ethane apart in one piece you would have to pay for whole bonds. The chain pays 377 once, and then 150 for each ethene.

> **The word for the whole thing.** Heavy or light hydrocarbons, a little steam, great heat, a short time and no catalyst: this is steam cracking.

::: definition def:crk-steam-cracking (Steam cracking) {lean="none: a definition"}
**Steam cracking** is the breaking of hydrocarbons into smaller molecules with double bonds, by heat without a catalyst, in a gas that is made thin with steam. The gas goes through tubes in a furnace at about 750 to 900 °C, and it is cooled again after a part of a second. The steps are radical chains.
:::

## Two radicals meet {#sec:crk-ends}

A chain runs until two radicals meet. Then their two single electrons make a pair. @fig:crk-ways-to-end has the three meetings that matter most.

::: figure fig:crk-ways-to-end {fig=t4-09-ways-to-end width=1}
Three ways to end. Two ethyl radicals join to butane. A methyl and an ethyl radical join to propane. Or one ethyl radical takes a hydrogen atom from the other, and both become normal molecules.
:::

The third way has a twist. Nothing joins there. One radical takes from the other what it needs, and out come ethane and ethene. For the chain it is all the same: two radicals are gone.

How often does a chain turn before it ends? A table of products gives a hint.

::: example ex:crk-turns-for-a-start (How many ethenes for one start?)
*The question.* Of 100 g of ethane a plant gets 76 g of ethene and 6 g of methane in the end [@doeethylene2000]. What does this say about the length of the chain?

*The plan.* Each start makes two methyl radicals, and most of these leave as methane. So the methane counts the starts, and the ethene counts the turns.

*The numbers.* 76 g of ethene are $76/28.05 = 2.71$ mol. 6 g of methane are $6/16.04 = 0.37$ mol. If all the methane came from starts, there were $0.37/2 = 0.19$ mol of starts.

*The answer.* $2.71/0.19 = 14$. For each start there were at least about 14 turns.

*Look back.* Why "at least"? Larger molecules in the gas crack too, and they give methane without a start of this kind. Then fewer starts made more turns, and the chain was longer. Volume P4 calls this number the *chain length* (@def:whl-chain-length).
:::

The same thought explains the first surprise of the table: why does ethane give any methane at all? Methane is what is left of the *starts*. It is the receipt for the bonds between carbon atoms that broke.

::: figure fig:crk-check-which-bond {fig=t4-09-check-which-bond width=0.92}
For question 3. Butane with its three bonds between carbon atoms.
:::

::: check chk:a-chain-in-a-tube
1. In which step is the ethene made, and what else comes out of this step?
2. Somebody says: "Ethane loses two hydrogen atoms, so a C−H bond breaks first." What is wrong?
3. Butane gets hot (@fig:crk-check-which-bond). Will a C−C or a C−H bond break first? Which two radicals do you get from the bond in the middle, and which two from a bond at the end?
4. A propyl radical has its single electron on the *end* carbon: $\ce{CH3-CH2-CH2^.}$. Which bond is one place away from it, and what are the two products when it breaks?
:::
