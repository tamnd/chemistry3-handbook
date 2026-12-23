---
title: One Ring, Two Groups
---

A chain has two ends, and to number it you start at one of them. A ring has no end. So where does the count begin, and who decides?

## A ring has no first place {#sec:rin-first}

Put one chlorine atom on benzene and draw the molecule. There are six corners to choose from, and @fig:rin-no-start has them all. Six drawings, and how many molecules? Turn the page by a sixth of a full turn, and one drawing becomes the next one.

::: figure fig:rin-no-start {fig=f4-10-hexagon-has-no-start width=1}
One molecule of chlorobenzene, drawn six times. The dot marks the top corner of the paper, which stays where it is while the ring turns.
:::

The paper has a top corner. The molecule has none. It tumbles about in its liquid, and no carbon in it is the upper one. So there is one chlorobenzene and one methylbenzene, and neither name needs a number. "1-methylbenzene" says no more than "methylbenzene", since every corner becomes number 1 as soon as you begin there.

This is the point where a hexagon on paper leads people astray. They give the top corner the number 1 because it is on top, then walk round, and get a different name for each drawing. Begin at a group instead. With a second group on the ring, numbers start to say something.

::: definition def:rin-lowest-in-a-ring (Numbers in a ring) {lean="none: a rule of naming; the count of the forms below is the part that can be proved"}
The places of a ring are numbered one after the other round the ring. The count may start at any corner and may go either way. If the name has a group as its ending, this group has the number 1. Then the way with the lowest set of numbers for the other groups is taken. If two ways are still equal, the lower number goes to the group that comes first in the alphabet.
:::

A ring of six can be numbered in $6 \times 2 = 12$ ways, six corners to start from and two directions. You need not try them all. Start at a group and go toward its nearest neighbour.

## Three ways for two groups {#sec:rin-two}

Now two methyl groups on one ring. This is xylene, and @fig:rin-three-of-two shows the liquids of the three bottles from the shop.

::: figure fig:rin-three-of-two {fig=f4-10-three-of-two width=1}
The three xylenes. Count the steps from one methyl group to the other along the ring, the short way: one, two or three.
:::

::: definition def:rin-ortho-meta-para (Ortho, meta and para) {lean="none: three words for three distances on a ring"}
The words **ortho, meta and para** give the distance of two groups on a benzene ring. *Ortho*: the groups are on neighbouring carbons, places 1 and 2. *Meta*: there is one carbon between them, 1 and 3. *Para*: they are opposite, 1 and 4. In names the words are cut to *o-*, *m-* and *p-*.
:::

So *o*-xylene is 1,2-dimethylbenzene, *m*-xylene is 1,3-dimethylbenzene and *p*-xylene is 1,4-dimethylbenzene. They boil within seven degrees of each other. When they freeze they are far apart, as the table shows [@pubchem2026]. The long straight *p*-xylene fits well into a crystal, and this is so for most rings with two groups: the para form melts highest [@wikipediaarene2026].

| Bottle | Systematic name | Melts at (°C) | Boils at (°C) |
| :------- | :------------------ | --------: | --------: |
| *o*-xylene | 1,2-dimethylbenzene | −25 | 144 |
| *m*-xylene | 1,3-dimethylbenzene | −48 | 139 |
| *p*-xylene | 1,4-dimethylbenzene | 13 | 138 |

But are there only three? And could two of the three be one molecule in two drawings? A walk through all pairs of corners settles both questions, and @fig:rin-fifteen-pairs has the result.

::: figure fig:rin-fifteen-pairs {fig=f4-10-fifteen-pairs width=1}
All 15 ways to put two equal groups on a hexagon, in three heaps. In a heap each drawing becomes each other one if you turn or flip the paper.
:::

::: derivation der:rin-three (Three forms, no more and no fewer)
Turn the ring until one of the two groups is at corner 1. The other group is then at 2, 3, 4, 5 or 6. Now flip the ring over the line through the corners 1 and 4. Corner 1 stays where it is, 2 changes places with 6, and 3 with 5. So 6 gives the same molecule as 2, and 5 the same as 3. What is left is 2, 3 and 4. *There are at most three forms.*

Next, count the steps between the two groups along the ring, the short way. For 2 it is one step, for 3 two and for 4 three. If you turn or flip a ring, the number of steps does not change. So none of the three can become another one, and *there are at least three*.

Nothing in this used that the two groups are equal. With chlorine at corner 1 and a methyl group somewhere else the count is three again.
:::

::: lean der:rin-three
**A computer checked this.** Lean checked that two drawings show the same molecule exactly when the two groups are the same number of steps apart, the short way. It checked that the groups can change places without a new molecule. On six corners there are three forms. The proof is written for a ring with any number of equal corners. That the six corners of benzene are equal went in as it is, and this is chemistry.
:::

If you predicted six, you may have counted the places on the paper. If you predicted two, you may have thought of neighbours and of opposite corners, and *meta* is easy to overlook.

::: example ex:rin-three-xylenes (Fifteen drawings, three bottles)
Two methyl groups on six corners can be placed in $6 \times 5 / 2 = 15$ ways: six choices for one, five for the other, and half of that because the two are alike. How do the 15 drawings share out over the three bottles?

*Ortho.* A pair of neighbours is a side of the hexagon, and there are 6 sides.

*Meta.* From each corner go two steps with the clock. This gives 6 pairs, and none of them twice.

*Para.* From each corner go three steps. This gives 6 pairs, but each one two times, because three steps more lead back to the start. So there are 3.

*Check.* $6 + 6 + 3 = 15$. No drawing is missing. The heaps of @fig:rin-fifteen-pairs have these sizes.
:::

The numbers of the heaps have a use in the laboratory too. Think of a machine that puts a second group on the ring blindly. It hits an *ortho* place twice as often as the *para* place, because there are two of the first kind and one of the other. Real reactions are not blind, and Volume O2 shows which places they prefer.

Before you go on, try your eye on @fig:rin-turn. One *meta* ring stands there in several positions, and in each of them you should find the same name.

::: figure fig:rin-turn {fig=f4-10-turn-the-ring width=1 interactive=turn-the-ring}
Turn the ring and read the name again at each step. The places on the paper change, and the name does not.
:::

You will meet the letters on bottles, on labels and in speech, and you have to read them. When you write, the numbers are safer. The letters have a past: Wilhelm Körner brought them to the benzene ring in 1867, and his *ortho* was our 1,4 and his *meta* our 1,2. Other chemists used them in other ways, and only in 1879 did the Chemical Society in London fix the use that we have today [@wikipediaarene2026]. An *o-* in a paper from 1868 can thus mean the substance that we call *para*. A pair of numbers cannot drift like that.

## The mothball {#sec:rin-mothball}

Two chlorine atoms at places 1 and 4 make 1,4-dichlorobenzene, or *p*-dichlorobenzene. It is a white solid that turns into vapour at room temperature without melting first, and the vapour keeps moths away. @fig:rin-mothball follows it from the wardrobe to the hexagon.

::: figure fig:rin-mothball {fig=f4-10-three-views-mothball width=1}
A mothball, its molecules and their formula. Each molecule is flat, and in the solid the flat molecules lie close together.
:::

Moths are not the only ones that the vapour can harm. The European Union has forbidden the substance in mothballs since 2008, because it may cause cancer [@wikipediadcb2026]. The small print on a packet says which substance is in it: this one, naphthalene (Section 10.4) or camphor, which comes in the same section. A packet stays closed while somebody reads it, and it belongs where no child can reach it. Mothballs are poisonous when they are swallowed, and small children take them for sweets. One of them can do serious harm to a small child [@npicmothballs].

The two other forms exist as well. 1,2- and 1,3-dichlorobenzene are liquids at room temperature. They melt at −17 °C and −25 °C, and the 1,4-form at 53 °C [@pubchem2026]. You could not make a ball of them. One step on the ring decides between a solid and a liquid.

## Three groups and more {#sec:rin-more}

With three groups the letters give up. *Ortho* to which of the other two? Numbers go on without trouble, and you choose among the ways to count. @fig:rin-number has one molecule with four of its twelve ways.

::: figure fig:rin-number {fig=f4-10-number-to-lowest width=1}
A ring with chlorine, bromine and a methyl group, numbered in four ways. The first set, 1,2,4, is the lowest, and the name is 2-bromo-1-chloro-4-methylbenzene.
:::

Compare the sets from the left. All begin with 1. Two of them go on with 2, so the others are out. Of these two one ends with 4 and one with 5, and 4 wins. The alphabet was not needed. It writes *bromo* before *chloro* in the name, but it did not choose the numbers.

::: example ex:rin-more-groups (How many forms with three groups?)
Take three groups on benzene. How many molecules can there be if all three are different, if two are alike, and if all are alike?

*All different, X, Y and Z.* Turn the ring until X is at corner 1. Y then has five corners and Z has four, which makes $5 \times 4 = 20$ drawings. The flip over the line through 1 and 4 makes pairs of them. Could a drawing be its own partner? Only if Y and Z both stay in place, and apart from corner 1, the flip leaves only corner 4 in its place. One corner cannot hold both. So the 20 drawings are 10 pairs, *and there are 10 molecules*.

*Two alike, X, Y and Y.* X is at corner 1 again. The two Y take two of the five other corners, and there are 10 such pairs. The flip leaves two of them as they are, 2,6 and 3,5. The other eight make 4 pairs. So there are $2 + 4 = 6$ molecules.

*All alike.* The sets of numbers can be written down: 1,2,3 for three in a row, 1,2,4, and 1,3,5 for every second corner. Every other choice of three corners can be turned or flipped into one of them. *There are 3 molecules.*

*In bottles.* With three methyl groups the substances are 1,2,3-, 1,2,4- and 1,3,5-trimethylbenzene, and all three are on record [@pubchem2026].
:::

With more groups the count rises fast, as @fig:rin-counts shows.

::: figure fig:rin-counts {fig=f4-10-counts-of-a-ring width=0.8}
How many molecules one benzene ring gives, by the groups on it. X, Y and Z are different groups.
:::

You can also let the drawings sort themselves. In @fig:rin-builder each new drawing is turned and flipped until it falls on the heap of its molecule, or it begins a heap. The paper lab at the end of the chapter does the same with scissors.

::: figure fig:rin-builder {fig=f4-10-two-groups-builder width=1 interactive=two-groups-builder}
Drawings of one molecule fall on one heap. With one group at corner 1 three drawings begin a heap each, and a flip brings the other two onto heaps that are there already.
:::

## Rings without double lines {#sec:rin-cyclohexane}

The rule for the numbers holds for every ring. Menthol, which gives peppermint its cool taste, is a ring of six with single bonds. A plain ring has the name of the chain with *cyclo* in front, so this one is a cyclohexane. It has an OH group, a methyl group and a propan-2-yl group. @fig:rin-menthol has the count.

::: figure fig:rin-menthol {fig=f4-10-cyclohexane-names width=1}
Menthol, numbered the right way and the wrong way round. The OH group has the ending *-ol*, so its carbon is number 1 in both.
:::

OH outranks the other two, so the count starts there. One way round, the branches are at 2 and 5. The other way they are at 3 and 6. The first set is lower at the first place where they differ, and the name is 5-methyl-2-(propan-2-yl)cyclohexan-1-ol. The brackets keep the inner 2 of propan-2-yl apart from the 2 of the ring.

Two warnings belong here. The words *ortho*, *meta* and *para* are for rings like benzene, so do not use them for the ring of menthol. And with single bonds a count such as "three forms" is too small, since a group on this ring can stand above it or below. Chapter 11 counts these forms.

## Is the ring the parent or a branch? {#sec:rin-parent}

Many molecules have a ring and a chain. Which of them gives the name? @fig:rin-parent has three cases.

::: figure fig:rin-parent {fig=f4-10-ring-or-chain-parent width=1}
Ring or chain? The group with the ending decides. If there is no such group, the ring wins.
:::

First look for the group that gets the ending. If it is on the ring, the ring is the parent. If it is on the chain, the chain is the parent and the ring is a branch, and a benzene ring as a branch is called *phenyl*. So $\ce{C6H5CH2CH2OH}$ is 2-phenylethan-1-ol. It is one of the substances that make roses smell [@wikipediaphenethyl2026]. Without a group for the ending, the ring wins over a chain of any length [@wikipediaorganicnames2026], so a ring with seven carbons in a row is heptylbenzene.

Beside *phenyl* there is a second word that looks much like it, and it means one carbon more. @fig:rin-phenyl has both.

::: figure fig:rin-phenyl {fig=f4-10-phenyl-or-benzyl width=1}
Phenyl is the ring and nothing else. Benzyl has a $\ce{CH2}$ between the ring and the rest.
:::

[Phenyl]{.idx} is $\ce{C6H5}$, the ring minus one hydrogen. [Benzyl]{.idx} is $\ce{C6H5CH2}$. People expect it the other way round, because "benzyl" sounds like "benzene", and the mistake is common enough that the encyclopedia warns of it [@wikipediabenzyl2026]. Compare two esters of acetic acid: phenyl acetate is $\ce{CH3COOC6H5}$, and benzyl acetate, which is one of the substances in jasmine flowers, is $\ce{CH3COOCH2C6H5}$ [@wikipediabenzylacetate2026].

::: pitfall
"The groups are at the left and at the right, so it must be para." Look at the corners, not at the sides of the paper. If a ring stands on its tip, left and right are corners 3 and 5 of a count that starts at the top, or 2 and 6, or 2 and 5. Only the last pair is opposite. Walk along the ring and count steps.
:::

::: check chk:rin-one
1. Give the systematic names of *m*-dichlorobenzene and *p*-xylene.
2. Somebody writes "1,5-dimethylbenzene". What is wrong, and which molecule is meant?
3. How many different molecules are there with one chlorine and one bromine on benzene?
4. Which way of counting is right for a ring with bromine and two methyl groups in a row, 1,2,3 or 1,2,6?
5. How many carbons does a benzyl group have, and how many a phenyl group?
:::
