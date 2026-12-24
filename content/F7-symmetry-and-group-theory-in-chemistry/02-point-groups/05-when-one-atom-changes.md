---
title: When one atom changes
---

Chemists change molecules all day long. They replace one atom, they put a molecule into a crystal, they add a group at one end. Each time the list of moves changes, too. It would be tiresome to start from the first question every time. Often you can take the old list and strike out lines.

## Replace the hydrogen atoms of methane {#sec:knd-replace}

Take the model of methane and its 24 moves. Now paint one hydrogen atom green and call it chlorine. A move that carried a white ball to the green place is no move any more. Only those moves are left that leave the green ball where it is. From @prop:knd-count you know how many: 6. They are the moves of ammonia, so chloromethane lies in the box $\mathrm{C_{3v}}$.

Paint a second ball. Now a move may exchange the two green balls or leave both. Go through the 24. What is left is $E$; the half turn about the line between the two green balls; the mirror that contains both; and the mirror between them. That makes 4 moves, and the box of water, $\mathrm{C_{2v}}$.

With three green balls you can look at the one white ball that is left. A move must leave it where it is. So we are back at 6, in the box of chloromethane. And with four green balls all are alike again: 24.

::: figure fig:knd-chlorine {fig=f7-02-one-chlorine-two-chlorine width=1 interactive=one-chlorine-two-chlorine}
Methane with 0, 1, 2, 3 and 4 chlorine atoms, and the axes and mirrors that are left. For the two outer ones only the axes of order three are drawn. In the middle the number is lowest.
:::

So the order from the start of this chapter is: $\ce{CCl4}$ with 24, then $\ce{CH3Cl}$ and $\ce{CHCl3}$ with 6 each, and $\ce{CH2Cl2}$ with 4. More chlorine does not mean less symmetry. What counts is how the *different* atoms are spread.

::: proposition prop:knd-replace (Painting can only strike out moves) {lean="none: a statement on lists of moves, shown in the text that follows"}
Let all atoms of a thing be alike at first. If you mark some of them and leave all places as they are, then each move of the marked thing is a move of the unmarked thing.
:::

The reason is short. A move of the marked thing brings green to green and white to white. If you then forget the colours, it still brings balls to balls. So it was on the old list already. By marks you can lose moves, and you cannot win one.

::: figure fig:knd-lost {fig=f7-02-moves-that-are-lost width=1}
A stair from methane down. Each step names the moves that are still there. The steps for one and for two chlorine atoms both start from methane, and neither of them lies on the other.
:::

::: pitfall
"$\ce{CH2Cl2}$ comes from $\ce{CH3Cl}$, so its 4 moves are among the 6." No. Dichloromethane has a half turn, and chloromethane has none. The two lists share only $E$ and one mirror. In $\ce{CH3Cl}$ the colours were there before, and the step to $\ce{CH2Cl2}$ paints over an old colour. The rule compares a marked thing with the *unmarked* one, here with methane. This is also why four green balls bring back all 24.
:::

One doubt remains. In a true molecule the places do not stay. The angle H-C-H is 109.5° in methane, and near a chlorine atom it changes a little. Does that destroy more moves? It need not. All that the green ball does to its three neighbours, it does to all three alike. So the tripod can open or close and still have its 6 moves. A table of measured shapes gives $\mathrm{C_{3v}}$ for chloromethane [@cccbdb2022].

## The forty in their boxes

Now we can put the drawer in order.

::: figure fig:knd-forty {fig=f7-02-forty-in-their-boxes width=1}
The forty molecules of the drawer in their boxes. The number under each name is the number of moves. The grey numbers are those from the drawer in @fig:knd-drawer.
:::

What do you see? Ten of the forty lie in the box of water, although they have between three and five atoms and five different shapes. Seven lie in the box of ammonia, and two of these are cut out of methane. Boron trifluoride and phosphorus pentafluoride are together. Only two molecules, methanol and ethanol, have a single mirror, and only hydrogen peroxide has a half turn and nothing else. None of the forty has the empty list $\mathrm{C_1}$. The forty are small, and small molecules with few kinds of atoms are rich in moves.

The boxes cut across the shapes that you know from the rule of the pairs. A shape name says how the bonds stand. A box says which atoms can change places. Bent water and seesaw $\ce{SF4}$ are two shapes in one box. And two tetrahedra, $\ce{CH4}$ and $\ce{CH3Cl}$, lie in two boxes.

## Near is not exact {#sec:knd-near}

All shapes so far were models, with lengths that are exactly equal. How good is that in a true solid? A sulfate ion, $\ce{SO4^2-}$, should be like methane: four oxygen atoms around a sulfur atom, 24 moves. Look at one that sits in a crystal of gypsum, between calcium ions and water. X-rays have measured its places [@cod9013164].

::: figure fig:knd-near {fig=f7-02-near-is-not-exact width=1}
A sulfate ion in gypsum. Left: the six distances between its oxygen atoms. In a regular tetrahedron all six would be equal. Right: how many moves fit, if you forgive a given error in the places.
:::

The four S-O bonds agree to about 0.001 Å. But the six distances between oxygen atoms run from 2.357 to 2.435 Å. If you ask for exact moves, only two are left, $E$ and one half turn, because the neighbours in the crystal keep no more. If you forgive an error of 0.01 Å, you find 8 moves. And if you forgive 0.08 Å, all 24 are back.

So the box is a statement about a model, and you choose how exact it must be. That is no weakness. For many questions the 24 moves are the right start, and the small deviation is a small correction. For others, such as the splitting of a band in the spectrum of this crystal, the deviation is the whole story. Chapters 12 and 13 use both. When you give a box, say whose box it is: that of the free ion, or that of the ion in this crystal.

The same holds for motion. A molecule vibrates, and at a given moment its atoms are never exactly at the places of the model. The box belongs to the places in the mean, or to the arrangement of lowest energy.

::: check chk:one-atom
1. Start from benzene and replace one hydrogen atom by chlorine. Which moves are left, and what is the box?
2. In $\ce{SF6}$ you replace one fluorine atom by chlorine. How many moves are left? Do not list them: use @prop:knd-count.
3. Which arrangement of two chlorine atoms on $\ce{SF6}$ keeps more moves, neighbours or opposite places?
4. Somebody says: "The sulfate ion in gypsum has no $C_3$, so the book is wrong about sulfate." What is your answer?
:::
