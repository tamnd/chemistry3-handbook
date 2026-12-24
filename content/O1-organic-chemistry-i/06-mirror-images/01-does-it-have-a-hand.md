---
title: Does It Have a Hand?
---

A child of three can put a left shoe on a right foot. It goes in, but it does not fit, and no turn of the shoe repairs that. With a sock there is no such trouble. What has the sock that the shoe has not?

## A thing and its image {#sec:mir-image}

Think of the image of a thing in a mirror as a second thing that you could take in your hand. Can you turn this second thing until it looks like the first in every detail? With a spoon it works. With a shoe it does not.

::: definition def:mir-chirality (Chirality) {lean="none: a definition in words about turns of a thing in space"}
A thing is *chiral*, or has a *hand*, if no turn brings its mirror image onto it. This property is called **chirality**. A thing that can be brought onto its mirror image is *achiral*.
:::

The word comes from the Greek word for hand. You met it in F4, with gloves and screws. @fig:mir-shells has two things from nature. Both are shells of land snails of the same species, and one is wound to the right and the other to the left. Lay one on the other in your mind: the openings never come to the same side.

::: figure fig:mir-shells {fig=o1-06-two-shells width=0.85}
Two shells of the snail *Limicolaria martensiana*. Follow the opening: in one shell it is at the left of the axis, in the other at the right. Photograph by Jxd, CC BY-SA 4.0, unchanged.
:::

::: definition def:mir-enantiomers (Enantiomers) {lean="none: a definition in words"}
Two molecules are **enantiomers** if each is the mirror image of the other and no turn brings one onto the other.
:::

A chiral molecule has exactly one enantiomer, because the mirror image of the mirror image is the molecule itself. This book also says *the other hand* for it.

## A plane decides quickly {#sec:mir-plane}

To compare a thing with its image you have to build the image and turn it many times. There is a shorter way. Look at the things in @fig:mir-hands-and-not. Through the spoon and the cup you can lay a flat sheet so that what is on one side is the mirror image of what is on the other. Through the glove, the screw and the scissors you cannot.

::: figure fig:mir-hands-and-not {fig=o1-06-hands-and-not width=1}
Five things. A broken line shows a plane that cuts a thing into two halves which are mirror images. The three things without such a line have a hand.
:::

A plane like this is a *mirror plane* of the thing. Why does it settle the question?

::: derivation der:mir-plane (A mirror plane takes the hand away)
Let a thing have a mirror plane $M$. A mirror that stands in $M$ sends the left half onto the right half and the right half onto the left. So the image in *this* mirror is the thing itself, and no turn is needed.

Now put the mirror in any other place $N$. You get the image in $N$ from the image in $M$ in two steps: go back through $M$, then go through $N$. These are two reflections, one after the other. Two reflections together never change a left glove into a right one. They only move the thing: they turn it, or they shift it.

So the image in $N$ is the thing itself in another position. Turn it back, and it matches. A thing with a mirror plane is achiral.
:::

::: lean der:mir-plane
**A computer checked this.** Lean checked it for any molecule in a fixed shape, with one set of points in space for each kind of atom. If the mirror in one plane brings the thing onto itself, then turns and shifts bring it onto its image in any other plane through the same point, each atom onto a place of its own kind. Lean did not need the plane itself. Any movement that changes the hand and brings the thing onto itself takes the hand away too.
:::

With molecules it goes in the same way. @fig:mir-plane-molecule has propan-2-ol, the alcohol of many hand gels. The plane goes through the middle carbon atom, its hydrogen atom and the whole OH group. One $\ce{CH3}$ is on the left and the other on the right. Propan-2-ol has no hand.

::: figure fig:mir-plane-molecule {fig=o1-06-plane-through-a-molecule width=0.85}
Propan-2-ol and a mirror plane. The middle carbon atom, its H, and the whole OH group lie in the plane.
:::

Every flat molecule has a mirror plane for free: the sheet of paper in which it lies. Benzene, ethene and caffeine are flat or nearly flat, and they need no longer test.

## Four different neighbours {#sec:mir-four}

The plane helps when it is there. When you do not find one, you may have looked badly. So we need a second test, one that finds the hand itself. @fig:mir-four-different sets two molecules side by side that differ by one $\ce{CH2}$.

::: figure fig:mir-four-different {fig=o1-06-four-different width=1}
2-Bromopropane and 2-bromobutane. At the carbon atom with the mark, the first has two equal neighbours and the second has none.
:::

In 2-bromopropane the marked carbon atom has $\ce{Br}$, $\ce{H}$, $\ce{CH3}$ and again $\ce{CH3}$. Exchange the two $\ce{CH3}$ groups. That is one exchange, so it must give the mirror image, and yet nobody can see a difference. The mirror image is the molecule itself.

In 2-bromobutane the four neighbours are $\ce{Br}$, $\ce{H}$, $\ce{CH3}$ and $\ce{CH2CH3}$. Each exchange of two of them gives a different molecule. There are two of them, (*R*)-2-bromobutane and (*S*)-2-bromobutane.

::: definition def:mir-stereocentre (Stereocentre) {lean="none: a definition in words"}
An atom is a **stereocentre** if an exchange of two of its groups gives a molecule that no turn brings back onto the first one. In this chapter it is nearly always a carbon atom with four single bonds and four different groups, and we say *centre* for short.
:::

You can try both molecules in @fig:mir-onto-itself. The large balls are the molecule and the small ones its mirror image. The number tells how far apart like atoms are on average. For 2-bromopropane one turn brings it to zero. For 2-bromobutane it never gets there.

::: figure fig:mir-onto-itself {fig=o1-06-mirror-onto-itself width=0.95 interactive=mirror-onto-itself}
A molecule with its mirror image laid on it, as well as a turn allows. Left: 2-bromopropane, where the two match. Right: 2-bromobutane, where they do not. The hydrogen atoms are left out.
:::

::: example ex:mir-test-three (Three molecules, two tests)
*Butan-2-ol, $\ce{CH3-CH(OH)-CH2-CH3}$.* The second carbon atom has $\ce{OH}$, $\ce{H}$, $\ce{CH3}$ and $\ce{CH2CH3}$. That is one centre. The molecule has a hand.

*3-Methylpentane, $\ce{CH3CH2-CH(CH3)-CH2CH3}$.* The third carbon atom has $\ce{H}$, $\ce{CH3}$ and two equal groups $\ce{CH2CH3}$. There is no centre, and the plane through $\ce{C-H}$ and $\ce{C-CH3}$ makes one $\ce{CH2CH3}$ the mirror image of the other. It has no hand.

*3-Methylhexane, $\ce{CH3CH2-CH(CH3)-CH2CH2CH3}$.* One more $\ce{CH2}$, and the two chains are not equal any more. The third carbon atom is a centre. This is one of the two smallest alkanes with a hand. The other one is an exercise.
:::

## Where each test fails {#sec:mir-fails}

One centre always gives a hand. Is it then safe to say "centre" and mean "hand"? The two molecules of @fig:mir-test-fails say no, each in its own way.

::: figure fig:mir-test-fails {fig=o1-06-where-the-test-fails width=1}
Above, a molecule with two centres and no hand. Below, a molecule with no centre and with a hand, next to its mirror image.
:::

*Two centres and no hand.* This form of 2,3-dibromobutane has two centres, but one half is the mirror image of the other. The broken line is the mirror plane. In F4 you met tartaric acid with the same property, and the name: a meso form (@def:han-meso).

*No centre and a hand.* In penta-2,3-diene the middle carbon atom has two double bonds, one to each side. The groups at the two ends do not lie in one plane. At the left end $\ce{CH3}$ and $\ce{H}$ stand upright, and at the right end they lie level, as two crossed sheets of card do. Lay a plane through the left end, and it cuts the right end badly: it makes $\ce{CH3}$ the image of $\ce{H}$. There is no mirror plane, and the molecule and its image do not match. No atom has four neighbours. The hand belongs to the shape as a whole, as with a screw.

So the two tests help each other. The table shows which answers are safe.

| You find | Then the molecule | Why |
| --- | --- | --- |
| a mirror plane | has no hand | @der:mir-plane |
| one centre and no other | has a hand | an exchange at the centre gives the mirror image, and it is another molecule |
| two centres or more | may have a hand | look for a mirror plane, or compare the two ends |
| no centre and no plane | has a hand in rare cases | build the model and its image |

"No plane" is a sign and not yet a proof. There is a second and rarer way to be without a hand: a point in the middle, through which each atom has a partner on the other side. So if you find no plane, compare the molecule with its image.

The last line is rare in this volume. When you see a carbon atom between two double bonds, or a crowded molecule that is wound like a screw, build it from clay and toothpicks, as in @lab:han-mirror-models.

## A molecule that bends has many shapes {#sec:mir-bends}

Hold on. Chapter 5 is about molecules that turn about their single bonds. Butane has a bent shape in which its chain is wound a little to the right, and another one in which it is wound to the left. These two shapes are mirror images, and they do not match. Does butane have a hand after all?

For a short time a single molecule does. But at room temperature it turns from one shape into the other billions of times in a second. In a bottle there are as many of one as of the other at each moment, and nobody can keep them apart. So we agree on this: a *substance* has a hand if its molecules cannot get from one hand to the other by turns about single bonds only. For this question you may put the molecule into any shape that it can reach. If one of these shapes has a mirror plane, the substance has no hand.

With 2-bromobutane no turn about a bond helps. To make (*S*) from (*R*) you must break a bond at the centre. That is why the bottle keeps its hand for years, and why it can tell us in Chapter 8 which bond was broken, and from which side.

::: pitfall
"I see no mirror plane in the drawing, so the molecule has a hand." A drawing shows one shape only, and often the skeleton is drawn as a zigzag that hides the plane. Turn the bonds in your mind first, or look for a centre.
:::

::: figure fig:mir-check-hand {fig=o1-06-check-hand-or-not width=1}
Eight skeletons for the check question. No wedges are drawn, because the question is whether they are needed.
:::

::: check chk:mir-hand
1. Which of the eight molecules in @fig:mir-check-hand have a hand?
2. Which of these have a hand: a fork, a corkscrew, a door key, a page of this book with its print?
3. A classmate finds no centre in a molecule and writes "so it has no hand". For which kind of molecule is this wrong?
:::
