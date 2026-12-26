---
title: A Bond That Is Flat
---

Take a thread of wool between two fingers and pull. It gives a little, it holds, and it comes back when you let go. Wool is a protein. So are the hair on your head, the white of an egg and a good part of a bean. In @fig:ser-three-views you go from the thread down to the molecule.

::: figure fig:ser-three-views {fig=o2-14-three-views-peptide width=1}
A thread of wool in three views. In the middle field, long chains lie side by side. In the right field is a short piece of one chain, as a chemist draws it. The same three atoms, N, C and C, come back again and again, and the side chains stand to both sides.
:::

Look for the C=O groups in the right field. Beside each of them stands a nitrogen atom. That is an amide, the most patient step but one on the ladder of Chapter 5. A protein is a long row of amides, and in this section you learn to read such a row.

## Units, links and two ends {#sec:ser-ends}

Each unit of the chain comes from an [[amino-acid>|amino acid]]. It has an amine end, an acid end, and one carbon atom between them. On this carbon atom hangs the *side chain*, which we write as R. In glycine it is a hydrogen atom, in alanine a methyl group, and in serine a carbon atom with an OH group. Living things build their proteins from twenty common amino acids, so twenty side chains are enough for beans, wool and eggs.

The acid end of one unit is joined to the amine end of the next one. On paper a water molecule goes away for each link. The link has a name of its own, although it is a plain amide: the [[peptide-bond>|peptide bond]]. A short row of units is called a *peptide*. A long one that folds into a shape is a [[protein>]].

Now count in @fig:ser-one-link. Three units have two links. A chain of ten units has nine, because the last unit has nobody to hold on to.

::: figure fig:ser-one-link {fig=o2-14-one-link-two-ends width=1}
Three units in a row: glycine, alanine and serine. The two links are marked. At the left end an amine group is free, and at the right end an acid group. At pH 7 the first one carries a proton and the second one has lost its proton.
:::

The two ends of the chain are different, and this is the most useful thing that you can know about it. At one end there is a free amine group. It is the *N end*, and we write it on the left. At the other end there is a free acid group, the *C end*, and we write it on the right. Each amino acid has a short name of three letters, so our chain is Gly-Ala-Ser.

Turn the name round, and you have Ser-Ala-Gly. Is that the same molecule, seen from behind? Try it with a train. A train with an engine, a dining car and a sleeping car stays the same train when you walk round it. Its engine is still coupled to the dining car, and it still has a front. But Ser-Ala-Gly has *serine* at the N end. It is another train. The next section lives from this difference.

One more thing has a front and a back here. The carbon atom that holds the side chain has four different neighbours, apart from glycine, so it is a stereocentre (@def:mir-stereocentre). In the proteins of living things all of them have the same hand. That is why a mixture of both hands is not good enough for anybody who makes a chain.

## Why the link is flat {#sec:ser-flat}

You met the amide in Chapter 5. The pair of its nitrogen atom is not at home only on nitrogen. It is shared with the C=O next door. @fig:ser-flat shows the two drawings that say so.

::: figure fig:ser-flat {fig=o2-14-why-it-is-flat width=1}
One link in two drawings, with a double-headed arrow between them. The six atoms in the coloured plate lie in one plane: the C=O, the nitrogen atom, its hydrogen atom, and the two carbon atoms where the side chains hang.
:::

The second drawing has a double bond between carbon and nitrogen. The molecule is not this drawing, and it is not the first one either. It is one thing between them. If this is right, you can foretell three things, and each of them can be looked at.

*The bond should be shorter than a single bond.* In crystals of ethanamide it has been measured, and it is 132.5 pm long [@wikipediaamide2026]. For a comparison we took a file with the places of all atoms in the hormone insulin [@pdb3i40]. In this file a plain single bond between nitrogen and carbon, the one to the carbon atom with the side chain, has a mean length of 145.8 pm. The links have 132.8 pm.

*The six atoms should lie in a plane.* We computed it for the 49 links of the same file. A link that is perfectly flat has a turn of 0° in it. Half of the 49 are flatter than 4°, and 48 of them are flatter than 10°.

*The bond should not turn easily.* It costs about 80 kJ/mol to turn it [@wikipediapeptide2026]. With the rule from height to clock (@eq:hil-from-height-to-k) this is a half-life of 12 seconds at 25 °C. For a molecule that is an age. A plain single bond turns thousands of millions of times while this one waits.

(Be careful with the second and the third number of the insulin file. Who makes such a file gives the computer lengths and planes that are known from small crystals, as a help. So the file agrees with the small molecules, but it is not an independent witness. The crystal of ethanamide is one.)

## What turns and what does not {#sec:ser-turns}

So a chain is not a rope, and it is not a stick. Think of a row of playing cards that are joined at their corners. Each card is stiff. At each corner two cards can turn against each other. The cards are the links, and the corners are the carbon atoms with the side chains.

::: figure fig:ser-flat-plate {fig=o2-14-flat-plate-turn width=1 interactive=flat-plate-turn}
Two stiff plates with one carbon atom between them. You turn two bonds, the one on the left and the one on the right of this atom, and the plates stay flat. Look for a setting where the two C=O groups point the same way, and for one where the atoms run into each other.
:::

Count the bonds in the middle row of the chain. From one unit to the next there are three: from N to C, from C to C=O, and from C=O to N. The first two turn, and the third one does not. One bond in three is stiff. This makes it possible for a chain to fold into one shape and to keep it. A chain in which every bond turns freely would find a new shape in each moment.

The plate can lie in two ways, by the way. The two carbon atoms with the side chains can stand on opposite sides of the link, or on the same side. On the same side the side chains come close. In a free chain about one link in a thousand does this [@wikipediapeptide2026]. All 49 links of the insulin file have the common form. In a larger enzyme that you will meet in @sec:ser-lactamase, one link of 262 has the other form [@pdb1fqg], and it stands in front of a proline. In this unit the side chain is bound back to the nitrogen atom, so both sides are nearly equally crowded.

## The first map {#sec:ser-sanger}

Does a protein have one fixed order of units? Today every schoolbook says so. In 1940 it was an open question. Many people took a protein for something like a dough, with a mean composition and no exact order.

Frederick Sanger in Cambridge took insulin from cattle. It could be bought at the chemist's, and it was fairly pure [@wikipediasanger2026]. He hung a yellow mark on the free N ends, broke the chains into pieces, spread the pieces on paper, and looked which piece had the mark. Then he broke the chains in another way and laid the pieces over each other. One chain was read in 1951, the second one in 1952, and the bridges between them in 1955. In 1958 he had the Nobel Prize (@fig:ser-sanger).

::: figure fig:ser-insulin-map {fig=o2-14-insulin-as-a-map width=1}
Insulin from cattle as a map. It has 51 units in two chains, 21 and 30. Two bridges of two sulfur atoms hold the chains together, and a third one makes a loop in the short chain. The order is taken from a protein library.
:::

Follow the long chain of @fig:ser-insulin-map with a finger, from F at the N end to A at the C end [@uniprotinsulin2026]. Each letter is one unit. Nobody can guess this order, and there is no rule in it that a chemist could see. But it is the same in every molecule. A protein is a substance with a formula, like ethanol. That was the news.

::: figure fig:ser-sanger {fig=o2-14-sanger-1955 width=1}
From a dough to a map. The story in four stations, from a hormone in a bottle to the order of its units.
:::

In the paper lab of this chapter you do a part of this work yourself, with the long chain of insulin and a pencil (@sec:ser-lab-order).

::: check chk:ser-links
@fig:ser-check-links shows a small chain of three units, V, S and A: valine, serine and alanine.

1. Mark the peptide bonds. How many are there? How many atoms lie in one plane at the first one? Name them.
2. Find the N end and the C end. The serine carries an OH group. Is it a part of the chain or of a side chain?
3. Suppose that the acid group at the C end has been changed into an ester. Now the chain has amides and one ester. Which of them opens more easily in water, and which rule of Chapter 5 says so?
4. How many peptide bonds has insulin? (Two chains, 21 and 30 units. A bridge between sulfur atoms is not a peptide bond.)
:::

::: figure fig:ser-check-links {fig=o2-14-check-mark-the-links width=1}
For questions 1 to 3. The chain V-S-A at pH 7. The side chains are drawn in full.
:::
