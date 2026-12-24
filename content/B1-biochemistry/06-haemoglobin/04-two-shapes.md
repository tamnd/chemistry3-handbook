---
title: Two shapes
---

The iron moves by a third of an ångström. The next iron in the same molecule is 24 Å or more away. How can one seat change another one over such a distance? Two haems never touch. The news must travel through the protein.

## One half turns against the other {#sec:hbn-halves}

Put the crystal of haemoglobin without oxygen beside the one with oxygen. The four chains form two pairs. In each pair an α chain and a β chain lie firmly together, and the pair hardly changes. What changes is how the two *pairs* lie against each other. When you lay the first pairs of both crystals on top of each other, the second pair has turned by 14 degrees (computed from 2DN2 and 2DN1).

::: figure fig:hbn-switch {fig=b1-06-two-shapes-switch width=1 interactive=two-shapes-of-blood}
All residues of haemoglobin as small balls, without oxygen and with it, from 2DN2 and 2DN1. The α chains are pale and the β chains dark. The four haems have their iron marked. The gap between the two β chains is wide in the first shape and narrow in the second. On the web page you can change from one to the other.
:::

The first shape is called *T*, for tense, and the second *R*, for relaxed. The names are old, and they are easy to learn with the hold: T holds oxygen loosely, R holds it firmly.

::: example ex:hbn-gap (The gap in the middle)
In the crystals the irons of the two β chains are 39.5 Å apart without oxygen and 34.9 Å with it. Those of the two α chains are 34.1 Å apart in both. Which gap changes more? Compare the change with the step of the iron in its ring.

*Solution.* The β irons come nearer by $39.5 - 34.9 = 4.6$ Å, and the distance of the α irons does not change. So the whole change is between the β chains. The step of one iron is 0.33 Å. The change at the far side is $4.6/0.33 = 14$ times as large.

*Check.* A small step at one place and a large one far away is what a lever does. The whole molecule is about 60 Å wide, so 4.6 Å are not even a tenth of it. The chains stay folded. They only lie in another way.
:::

::: figure fig:hbn-iron-distances {fig=b1-06-iron-distances width=1}
The four irons and their distances in ångström, without oxygen and with it. The longest line, from β to β, shrinks most. You look along the axis of the molecule. The two diagonals are to scale. The other lines also run into the depth, so they look too short.
:::

## How the news travels {#sec:hbn-news}

Max Perutz worked on this molecule for most of his life. In 1970 he had both shapes on his table and wrote down the way of the news [@perutz1970; @wikipediaperutz2026]. You can follow it with the distances of the two crystals. Take a β chain.

1. *The iron* steps into the ring, by about 0.4 Å. (The mean over all four chains was 0.33 Å in @ex:hbn-iron-moves. In the β chains it is a little more.)
2. *The histidine* is bound to the iron, so it is pulled along. Its nitrogen atom moves by 0.5 Å.
3. *The helix* that carries this histidine moves with it. Seen from the ring, its backbone shifts by about 1.5 Å at the histidine itself. How one lays the two rings on each other changes this by 0.1 or 0.2 Å.
4. *The corner* behind the helix moves most, by 2 to 3 Å. It lies at the border to the other pair of chains.
5. *At the border* a side chain of this corner fits into a groove of the α chain opposite. There are two good fits and nothing between them. So the border jumps from one to the other.

::: figure fig:hbn-news {fig=b1-06-how-the-news-travels width=1}
The way from the iron to the border, in one β chain. The numbers are the moves from the shape without oxygen to the shape with it, seen from the ring (computed from 2DN2 and 2DN1).
:::

The jump breaks old contacts and makes new ones. One pair shows it well. In the T shape the acid side chain of Asp 99 in the β chain lies 2.5 Å from the OH group of Tyr 42 in the α chain opposite, and that is a hydrogen bond. In the R shape the two are 8.0 Å apart. Another pair does the opposite: Asp 94 of the α chain and Asn 102 of the β chain are 5.7 Å apart in T. In R they are only 2.8 Å apart, and there *this* is a hydrogen bond.

At the ends of the chains the T shape has contacts of plus and minus that the R shape does not have. The acid end of the β chain lies 2.6 Å from the positive side chain of a lysine in the α chain opposite. In the R shape it is 17.5 Å away. Such pairs are the *clamps* of the T shape. They hold it so well that the first oxygen molecule has to work against them, and this is why its seat is a bad one. When some seats are taken, the clamps no longer balance the firmer hold of R, and they open. From then on the other seats hold firmly.

::: definition def:hbn-allosteric (Allosteric effect) {lean="none: a definition, with nothing to prove"}
In an **allosteric effect** a guest that sits at one place of a protein changes, by a change of the shape, what happens at another place of the same protein.
:::

The word comes from the Greek for "other" and "place". The guest can be of the same kind, as here, where oxygen changes the seats of oxygen. It can also be a different molecule. The next section has three of them.

## Two pictures of the same data {#sec:hbn-two-models}

Does the molecule change as a whole, or one chain after the other? In the 1960s two groups gave two answers.

*All at once.* Jacques Monod, Jeffries Wyman and Jean-Pierre Changeux let the molecule have only two states [@monod1965]. All four chains are T, or all four are R. The two are in balance, and each guest moves the balance towards R.

*One after another.* Daniel Koshland and two colleagues let each chain change when its own guest arrives [@koshland1966]. A changed chain then makes it easier for its neighbours.

::: figure fig:hbn-two-models {fig=b1-06-two-models width=1}
Two models. Above, the four chains change together, and a guest only moves the balance. Below, each chain changes with its own guest and makes the next step easier.
:::

Both give an S curve, and both can be fitted to the curve of blood. So *the curve cannot decide between them*. For that one needs other measurements, such as pictures of molecules that are half full. For haemoglobin the first picture comes nearer to what the crystals show: two shapes of the whole molecule, and not five. It is not the full truth, for a T molecule can also bind some oxygen without changing.

This is a good example of what a model can do and what it cannot do. Two different mechanisms can lead to one and the same curve. A fit that is good does not prove a mechanism.

::: check chk:hbn-two-shapes
1. Why is the first molecule of oxygen held less firmly than the last one?
2. The irons of an α chain and a β chain of the *same* pair are 36.4 Å apart in one shape and 34.8 Å in the other. The irons of the two β chains change by 4.6 Å. Where does the molecule move more, inside a pair or between the pairs?
3. Suppose that a haemoglobin always stays in the R shape. What does its binding curve look like?
4. Can the shape of a binding curve show which of the two models is right?
:::
