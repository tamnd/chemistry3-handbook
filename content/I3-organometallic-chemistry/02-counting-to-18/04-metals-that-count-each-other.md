---
title: Metals that Count Each Other
---

Two manganese atoms share a pair. That was a guess from a sum. Does the crystal agree?

## A pair with nothing between {#sec:ctn-manganese-pair}

::: figure fig:ctn-pair {fig=i3-02-pair-of-manganese width=1 interactive=pair-of-manganese}
$\ce{Mn2(CO)10}$, drawn from a crystal [@cod2103865]. The two metal atoms are 290 pm apart, and no other atom stands between them. The four carbon monoxide of one half point into the gaps of the other half. On the screen you can turn it.
:::

It does. The two manganese atoms stand 290.3 pm apart, and there is no bridge. This is a long bond, nearly twice as long as the bond between two carbon atoms in a paraffin. But nothing else is there that could hold the two halves together. People have measured the cloud of electrons in this crystal with great care, and they found between the metals what they call a covalent bond [@cod2103865].

Turn the molecule in your mind and look along the bond. The carbon atoms of one half stand over the gaps of the other. In this way they stay out of each other's way. You see the crowd that vanadium could not have solved.

One detail for later. The carbon atom across from the other metal is nearer to its manganese (182 pm) than the four at the side (186 pm). The count treats all five alike, and the molecule does not. Chapter 3 has the reason.

## Three in a ring, four in a heap {#sec:ctn-triangle}

Now osmium, which stands two rows below iron, in group 8. With five molecules of carbon monoxide it would have 18. But a well-known carbonyl of osmium has the formula $\ce{Os3(CO)12}$. For each metal that is four molecules of carbon monoxide. So $8 + 8 = 16$, and two electrons are missing. One neighbour would bring one. Two neighbours bring two. Three atoms in which each has two neighbours: that is a triangle.

::: figure fig:ctn-triangle {fig=i3-02-triangle-and-tetrahedron width=1}
Left three osmium atoms, each with four carbon monoxide, from a crystal [@cod4343647]. Right the skeleton of $\ce{Rh4(CO)12}$, where each metal has three metals beside it. The carbon monoxide is left out on the right.
:::

With rhodium, group 9, and three carbon monoxide for each metal we have $9 + 6 = 15$. Three are missing. Four atoms in which each has three neighbours: that is a tetrahedron. The formula is $\ce{Rh4(CO)12}$.

Look at what happened. We did not know anything about the shape. The formula told us how many partners each metal has, and with a small number of atoms there is only one figure that does this.

## One sum for the whole heap {#sec:ctn-cluster-sum}

For a large molecule it is easier to count all metals at once. You know how, from P1. There each atom counted eight, and a shared pair was counted by both partners, and out came the number of shared pairs (@der:lew-bond-count). The same thought works with 18.

::: proposition prop:ctn-bonds-in-a-cluster (Bonds between metals) {lean="none: a counting rule that rests on two assumptions about the bonding, given in the text"}
A molecule has $n$ metal atoms. Let $e$ be the electrons of all metals plus the electrons that all neighbours bring, less the charge, without anything for the bonds between metals. If each metal counts 18, and if each bond between metals is one pair shared by two of them, then the number of these bonds is

$$b = \frac{18n - e}{2}.$$
:::

::: derivation der:ctn-bonds-in-a-cluster (Pairs that are counted twice) {lean="none: the sum is given in full"}
Add up the counts of all metals. By assumption this is $18n$. In this sum, an electron that belongs to a single metal stands once. The two electrons of a pair between metals stand twice, once for each partner. So the sum is larger than $e$ by 2 for each of the $b$ pairs:

$$18n = e + 2b.$$

Solve for $b$. The two assumptions stand in the first line and in the third, and if one of them fails, the result may be wrong.
:::

::: example ex:ctn-triangle (The triangle of osmium)
*The question.* How many bonds between metals has $\ce{Os3(CO)12}$?

*Electrons.* Three osmium bring $3 \times 8 = 24$, and twelve carbon monoxide bring 24. So $e = 48$.

*Bonds.* $(3 \times 18 - 48)/2 = (54 - 48)/2 = 3$.

*Is it so?* Three atoms with three bonds are a triangle. The crystal has three distances between osmium atoms, 287.4, 287.5 and 288.2 pm [@cod4343647]. They are equal within 1 pm.
:::

For $\ce{Mn2(CO)10}$ the sum is $(36 - 34)/2 = 1$, and for $\ce{Rh4(CO)12}$ it is $(72 - 60)/2 = 6$, the six edges of a tetrahedron.

::: figure fig:ctn-cluster-table {fig=i3-02-sum-for-a-cluster width=1}
Six molecules with two metal atoms or more. The electrons, the bonds that the sum foretells, and the pairs of metals that stand side by side in the molecule.
:::

A bridge of carbon monoxide between two metals brings one electron to each, two together. So it makes no difference for $e$ if a molecule of carbon monoxide sits at the end or in the middle. That is comfortable, and it is also a limit. $\ce{Fe2(CO)9}$ has three bridges, and the iron atoms are 246 pm apart [@cod1010480]. The sum gives one bond. Whether the pair really lies between the two iron atoms, or goes the way over the three bridges, the sum cannot know. It counts pairs and it sees no places.

## Where the sum fails {#sec:ctn-octahedron}

The last line of @fig:ctn-cluster-table does not fit.

::: figure fig:ctn-octahedron {fig=i3-02-octahedron-says-twelve width=1}
Six rhodium atoms stand at the corners of an octahedron. It has twelve edges. The sum gives eleven bonds.
:::

::: example ex:ctn-where-the-sum-fails (Six metals)
*The question.* How many bonds between metals has $\ce{Rh6(CO)16}$, and does it fit an octahedron?

*Electrons.* $6 \times 9 + 16 \times 2 = 54 + 32 = 86$.

*Bonds.* $(6 \times 18 - 86)/2 = (108 - 86)/2 = 11$.

*The octahedron* has 12 edges, and in the molecule all twelve pairs of neighbours stand side by side. So the sum gives one bond too few.

*What does it mean?* Nobody has taken away an edge. One of the two assumptions is wrong. In this cage the pairs do not lie between two metals each. They are spread over the whole cage, as six electrons are spread over the ring of benzene.
:::

There are cages of boron in which it is the same, and they have a sum of their own. It belongs to a later volume, I9. For us it is enough to see the border: up to a tetrahedron the sum with 18 works well, and from an octahedron on you should not trust it.

There is a story behind this molecule. For years its formula was given as $\ce{Rh4(CO)11}$. In 1963 a crystal showed six metal atoms and sixteen molecules of carbon monoxide [@coreydahlbeck1963]. How can a formula be so wrong? @exr:ctn-wrong-formulas lets you find out.

::: misconception mis:ctn-eleven-means-a-gap (Eleven bonds, so one edge is missing)
"The sum gives 11. So in $\ce{Rh6(CO)16}$ there must be one edge without a bond."

This trusts the sum more than the crystal. All twelve edges are there, and none of them is special (@sec:ctn-octahedron). When a rule and a measurement do not agree, the rule goes back to the workshop, and the first thing to look at are its assumptions.
:::
