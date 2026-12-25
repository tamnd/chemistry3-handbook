---
title: A pocket with a shape
---

How large is the part of an enzyme that does the work? Guess a share before you read on. Is it most of the protein, half of it, or a tenth?

## Count the neighbours {#sec:enz-count}

You can answer this with a measured structure. *Lysozyme* from the white of an egg cuts the long sugar chains in the walls of bacteria. You know its 129 amino acids from Chapter 3 of this volume. In the file 1HEW of the Protein Data Bank a piece of such a chain sits in the enzyme [@cheetham1992]. The piece has three sugar units, all of one kind, called GlcNAc. It is a ring of glucose with an extra group, $\ce{-NH-CO-CH3}$, on one of its carbon atoms.

Take each of the 129 amino acids and ask: is any of its atoms closer than \qty{4}{Å} to an atom of the sugar? (From here on we measure in Å, as people do with bonds. $\qty{1}{nm} = \qty{10}{Å}$, and a C-C bond is \qty{1.5}{Å} long.) A program did the count. The answer is *eleven*. With all that comes within \qty{5}{Å} it is fifteen. So nine tenths of the chain never touch the substrate. They hold the other tenth in its place.

::: figure fig:enz-pocket {fig=b1-07-contacts-in-a-pocket width=1 interactive=pocket-of-lysozyme}
The first sugar unit in the pocket of lysozyme, on paper, with the distances in Å from 1HEW. Dotted lines are hydrogen bonds. The brown arc is the flat ring of Trp 108, which lies against the $\ce{CH3}$. In the reader you turn the pocket itself, with all three units.
:::

The eleven are not neighbours in the chain. Their numbers are 56 to 59, 62, 63, 73, 101, 103, 107 and 108. In the unfolded chain they are up to 52 places apart. *The fold brings them together.* This is why an enzyme that unfolds stops working, although not one bond is cut.

::: definition def:enz-active-site (Active site) {lean="none: a definition"}
The **active site** of an enzyme is the pocket where the substrate sits and changes, with the groups of the protein that hold the substrate and that take part in the reaction. It is a small part of the enzyme.
:::

## What holds the sugar? {#sec:enz-what-holds}

Now look at the contacts one by one (@fig:enz-pocket). They are old friends. There is nothing in this pocket that you have not met in this volume.

- *Hydrogen bonds.* The N-H of the extra group points to an O of the backbone at place 107, and the distance from N to O is \qty{2.80}{Å}. The C=O of the same group takes a hydrogen bond from the N-H of the backbone at place 59, at \qty{2.84}{Å}. Two OH groups of the ring lie at \qty{2.91}{Å} from the N-H of Trp 62 and of Trp 63.
- *An oily wall.* The $\ce{CH3}$ of the extra group lies in a corner that is lined by the flat ring of Trp 108. No atom there gives it a hydrogen bond. It sits there because water does not have to surround it any more.
- *Charges* can hold a substrate too, a plus in the pocket opposite a minus on the guest. This sugar has no charge, so its pocket makes no use of them for the holding.

Each contact is weak. A hydrogen bond in water is worth a small part of its 6 to \qty{30}{kJ/mol}, because the sugar had partners in water before it came. But there are many contacts, and they lie *in the right places at the same time*. A molecule with another shape finds one or two of them and leaves again.

What had to go away? Water. It filled the pocket before, and it lay around the sugar. The file still shows 103 water molecules on this one protein, and three of them touch the sugar at the open side.

::: example ex:enz-lysozyme-site (Far from the scissors)
Two side chains of lysozyme do the cutting, Glu 35 and Asp 52 [@wikipedialysozyme2026]. In 1HEW the nearest atom of the sugar is \qty{5.9}{Å} from the side chain of Glu 35 and \qty{4.0}{Å} from Asp 52. Can they do their work on this piece of sugar?

*Solution.* A proton jumps along a hydrogen bond, and that means about \qty{2.8}{Å} from atom to atom. Both distances are larger. So neither of the two touches the piece, and *nothing gets cut*. This is why the structure could be measured at all: an enzyme with its real substrate would have finished before the X-rays came. The three units sit beside the place where the cut happens. The enzyme holds a guest that stays.

*Check.* A real chain in the wall is longer. It would go on past the first unit, between Asp 52 and Glu 35, which are \qty{6.3}{Å} apart. The link that is cut lies there, with one of the two on each side.
:::

This is a good habit for every picture of an active site. *Ask who is in the pocket.* It is nearly always something that does not react, because otherwise there would be no picture.

## One hand and not the other {#sec:enz-one-hand}

In Chapter 3 you saw that proteins are built from one hand only. Now you see what follows from it. A pocket has a floor, and a guest comes in from one side only. A molecule and its mirror image can agree in *two* contacts always. In a third one they part (@fig:enz-glove).

::: figure fig:enz-glove {fig=b1-07-hand-in-a-glove width=1}
A pocket with three places, and two molecules that are mirror images. The left one meets all three. The right one meets any two of them, and then its third group is on the wrong side. Drawn, not measured.
:::

How large is the misfit in a real pocket? We took the sugar of 1HEW and made its mirror image in the computer. Four of its atoms have a partner for a hydrogen bond. We laid three of them exactly on their places. Then the fourth one was wrong by at least \qty{3.7}{Å}, whichever three we took. That is more than the length of a hydrogen bond. A real molecule can bend a little, so do not take the number as the last word. But it cannot bend by that much.

Why the fourth here, and not the third? In the computer there is no floor. The mirror image may come from behind, and from there it reaches any three points. A fourth point stops it. In a pocket the floor does this work, and three places are enough.

So an enzyme can pick one hand out of a mixture of both, and it can make one hand from a substrate that has none. A bottle cannot, because everything in it is as good for the left hand as for the right one. You know the reason from Volume O1: to tell two hands apart, you need a hand (@sec:mir-image).

## A lock, or a glove? {#sec:enz-glove}

In 1894 Emil Fischer compared the enzyme and its substrate with a lock and a key [@wikipediaenzyme2026]. The picture explains why one key opens one door. For sixty years it was all there was. Then people found cases that do not fit it. Why does an enzyme that moves a group to a sugar not move it to water, which is much smaller and is everywhere? Water should fit into any lock for sugar.

Daniel Koshland gave the answer in 1958 [@koshland1958]. The pocket is not finished before the guest comes. It is soft, and it closes *around* the right guest (@fig:enz-closes). Only the closed pocket has its working groups in their places. Water is too small to close it.

::: definition def:enz-induced-fit (Induced fit) {lean="none: a definition"}
In **induced fit** the active site changes its shape when the substrate comes in. The groups that hold it and the groups that work on it take their places only then.
:::

::: figure fig:enz-closes {fig=b1-07-pocket-closes width=1}
Three moments. The pocket is open and full of water. The substrate comes in, and most of the water goes out. The two halves close, and the working groups (stars) come to the link that will open. Drawn, not to scale.
:::

A good example is *hexokinase*, which hangs a phosphate group on glucose. Its two halves close over the sugar like a hand over a coin [@wikipediaenzyme2026]. Lysozyme moves much less. All enzymes lie somewhere between a lock and a glove, and a glove that already has nearly the right shape is a lock.

Do not ask too much of this idea. A closed pocket says *which* molecule reacts. It does not yet say *why it reacts fast*. A purse closes well around a coin, and the coin stays a coin. What is missing? The next section has it.

::: check chk:a-pocket-with-a-shape
1. @fig:enz-check-fits has a pocket with an oily corner, a place that gives a hydrogen bond, and a minus charge. Which of the four molecules meets all three?
2. The amino acids 35 and 52 of lysozyme both work on the same link. How can they, with sixteen others between them in the chain?
3. Two molecules are mirror images. A guest can come into the pocket from one side only. How many contacts must the pocket have at least to tell the two apart?
4. In a structure you see an enzyme with a molecule in its pocket. Why is this molecule probably *not* the real substrate?
:::

::: figure fig:enz-check-fits {fig=b1-07-check-which-fits width=1}
For check question 1. One pocket and four molecules, *a* to *d*, at pH 7.4.
:::
