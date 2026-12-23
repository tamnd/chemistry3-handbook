---
title: A Hydrogen That Jumps
---

So far each tall peak came from a cut. You draw a line through a bond, and you have two pieces. Here is a peak that no cut can make.

## A peak that no cut can make {#sec:frg-jump}

::: example ex:frg-butanal (Butanal and its 44)
Butanal is $\ce{CH3CH2CH2-CHO}$, mass 72. Its base peak is at 44, and other peaks stand at 72 (73), 43 (79), 29 (54) and 57 (26) [@linstrom2026]. What is the ion at 44?

*Try all cuts.* Between carbon 1 and 2 the pieces are 29 and 43. Between carbon 2 and 3 they are 43 and 29 once more. Between carbon 3 and 4 they are 57 and 15. No cut gives 44.

*Look at the number.* 44 is even. So a whole molecule left (@sec:frg-even-odd), and its mass is $72 - 44 = 28$. Carbon monoxide or ethene?

*Do the sum for both.* If $\ce{CO}$ leaves, $\ce{C3H8}$ stays. If $\ce{C2H4}$ leaves, $\ce{C2H4O}$ stays. Butanal labelled with heavy atoms could decide, and so could an exact mass, 44.0621 against 44.0257. We have only whole numbers. So look at the relatives.

*Look at the relatives.* Hexanal has two carbon atoms more. Its base peak is 44 again, and it lost 56, which is $\ce{C4H8}$. If $\ce{CO}$ left, hexanal would give 72 as its tallest peak, and it has 17 there. Hexan-2-one has a $\ce{CH3}$ group beside its $\ce{C=O}$. It gives 58 (67), 14 more. So the ion at 44 carries the $\ce{C=O}$ and what hangs beside it, and the *far* end of the chain leaves as an alkene.

The ion at 44 is $\ce{C2H4O+}$, an oxygen, two carbon atoms and *four* hydrogen atoms. A piece $\ce{CH2-CHO}$ has only three. From somewhere came one hydrogen atom more.
:::

One hydrogen atom moved from the piece that leaves to the piece that stays. How does it get there? It jumps while the two pieces are still one molecule.

## Six atoms in a ring {#sec:frg-six}

Count from the $\ce{C=O}$ as carbon 1. The chain of butanal can fold back, until a hydrogen atom of carbon 4 comes close to the oxygen atom. Now six atoms stand in a ring: oxygen, carbon 1, 2, 3 and 4, and this hydrogen atom.

::: figure fig:frg-six {fig=a2-04-six-atoms-in-a-ring width=1 interactive=mclafferty-in-space}
The jump in two steps, for butanal. First the hydrogen atom crosses to oxygen, and the single electron stays behind on carbon 4. Then the bond between carbon 2 and 3 breaks, and ethene leaves. Half arrows move one electron each. In the moving figure you turn the ring in space.
:::

Follow the electrons in @fig:frg-six.

*First step.* The oxygen atom has a plus charge and a single electron. The hydrogen atom comes over with one electron of its bond. The new O-H bond is finished. The other electron of the old bond stays on carbon 4. Nothing has left yet. The mass is still 72, and no peak shows this step.

*Second step.* Now there is a single electron on carbon 4. One bond further, between carbon 2 and carbon 3, a bond opens evenly. One of its electrons makes a double bond between carbon 3 and 4, and the other stays with carbon 2. The far half is now ethene, a complete molecule, and it leaves.

What stays is the ion of ethenol, $\ce{CH2=CH-OH}$, with the mass 44. Ethenol in a bottle would turn into ethanal at once (O1 has more about such pairs). In the vacuum of the instrument nobody helps it to do this, and as an *ion* the form with O-H is even the cheaper of the two [@stamm2023].

::: definition def:frg-mclafferty (McLafferty rearrangement) {lean="none: a definition, with nothing to prove"}
In a **McLafferty rearrangement** the ion of a carbonyl compound moves a hydrogen atom from carbon 4 to its oxygen atom, over a ring of six atoms. Then the bond between carbon 2 and carbon 3 breaks, and an alkene leaves. The carbon atom of the $\ce{C=O}$ is carbon 1.
:::

Many books count with Greek letters from the neighbour of the $\ce{C=O}$, alpha, beta, gamma. Then our carbon 4 is the gamma carbon, and the hydrogen is a "gamma hydrogen". It is the same place.

How fast is this? In 2023 a group in Michigan started the reaction with one short flash of light and asked with a second flash how far it was. In pentan-2-one the hydrogen needed about 0.1 picoseconds. The bond needed about 16 picoseconds, more than a hundred times as long [@stamm2023]. So these are two steps and not one, and the slow one is the bond. They made the ions with light and not with fast electrons, so the times in our instrument may be others.

::: remark rem:frg-why-six (Why six?)
With five atoms in the ring the hydrogen atom would come from carbon 3, and the ring would be bent so much that O and H do not point at each other. With seven or more the chain must be in one of a few shapes to bring the two ends together. You met the same reason in O1, where rings of six close most easily. We give no number for the ion here, because we have no source for one.
:::

## Move the peak {#sec:frg-move}

The strength of the method is that the piece that stays is *small*, and it does not depend on the length of the chain.

::: figure fig:frg-builder {fig=a2-04-mclafferty-builder width=1 interactive=mclafferty-builder}
Which part leaves and which part stays, for four carbonyl compounds. What is written beside the $\ce{C=O}$ goes into the number of the peak. What lies behind the cut goes away with the alkene.
:::

| Beside the $\ce{C=O}$ | The ion that stays | Its number | An example |
| --- | --- | --- | --- |
| $\ce{H}$, an aldehyde | $\ce{CH2=CH-OH+}$ | 44 | hexanal, 44 (100) |
| $\ce{CH3}$, a methyl ketone | $\ce{CH2=C(OH)-CH3+}$ | 58 | hexan-2-one, 58 (67) |
| $\ce{OCH3}$, a methyl ester | $\ce{CH2=C(OH)-OCH3+}$ | 74 | methyl butanoate, 74 (77) |

Each of these ions also has one single electron, which we do not write in the table. The heights are from the WebBook [@linstrom2026].

Now you can also read the third line of the last check. The even peak at 74 of methyl butanoate is a hydrogen that jumped, and the 28 that left were ethene.

A group on carbon 2 stays with the ion. If a $\ce{CH3}$ group hangs there, all numbers of the table go up by 14. A group on carbon 3 or 4 leaves with the alkene, and the peak does not move. So this peak tells you which groups sit *near* the $\ce{C=O}$, and it is silent about the far end.

::: pitfall pit:frg-alkene-side (Sometimes the alkene keeps the charge)
In hexanal there is a second tall and even peak, 56 (82). It is the other piece, the butene $\ce{C4H8}$. After the jump both pieces are whole molecules, and either can keep the charge. The rule of Stevenson still helps. An electron out of ethenol costs 9.33 eV and out of but-1-ene 9.55 eV [@linstrom2026]. That is nearly the same, so you see both. In butanal the alkene is ethene with 10.51 eV. There the charge stays with ethenol, and 28 has only 15.
:::

## No hydrogen, no peak {#sec:frg-no-hydrogen}

The jump needs a carbon 4, and it needs a hydrogen atom on it. This makes the peak a good clue, because *many carbonyl compounds do not have one*.

::: figure fig:frg-no-hydrogen {fig=a2-04-no-hydrogen-no-peak width=1}
Four carbonyl compounds with five or six carbon atoms. Count the atoms of the chain from the $\ce{C=O}$. Two of them have a hydrogen atom on carbon 4, and two have no carbon 4 at all.
:::

Look at @fig:frg-no-hydrogen. Hexanal and hexan-2-one have a long chain, and their peaks are there, 44 and 58. Pentan-3-one has two short chains. Each ends at carbon 3, so nothing can jump. In 2,2-dimethylpropanal the chain is wide and short, and ends at carbon 3 too. Neither of the two spectra has a tall even peak: pentan-3-one has 58 with 3 percent, where the isotopes of 57 stand as well, and 2,2-dimethylpropanal has 44 with less than 1 [@linstrom2026].

So here is a clue with two edges. If the even peak is there, all suspects without a hydrogen atom on carbon 4 are struck out. If it is missing, be more careful. A small peak may be hidden, and the way over the ring may be shut for another reason. Missing peaks are weaker clues than peaks.

::: check chk:frg-jump
Answer without a pencil if you can.

1. Butanal, 2-methylbutanal, 3-methylbutanal. Which of them have a hydrogen atom on carbon 4?
2. At which even number do you expect the ion of each?
3. A ketone $\ce{C6H12O}$ has 43 (100) and a tall 58. Another one has 57 and a tall 72. Which groups can stand beside the $\ce{C=O}$ in each?
4. What left in both cases?
:::
