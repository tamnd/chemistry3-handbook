---
title: Turn and mirror in one
---

You need a box that is nearly a cube, and a pencil. Mark four corners with a thick dot, so that no two marked corners share an edge. These dots are the hydrogen atoms of methane, and the carbon atom is in the middle of the box. Put the box on the table.

## Two steps that fail {#sec:kal-s4}

*First step.* Turn the box by a quarter, 90°, about the upright axis. The box covers itself. Do the dots cover themselves? No. Where a dot was, there is now an empty corner, and where a corner was empty, there is a dot. So the quarter turn is a move of the box, and it is no move of methane.

*Second step.* Imagine a mirror that lies flat through the middle of the box. It exchanges the upper corners with the lower ones. A dot at the top goes straight down, to the corner under it. Look at your turned box: under each upper dot there is an empty corner, and over each lower dot too. After the mirror every dot sits where no dot was. But before this step all dots were wrong. Now they are right!

Compare with the start. All four dots stand on corners that were marked at the beginning. *Together* the two steps are a move of methane, although neither of them is one.

::: figure fig:kal-s4 {fig=f7-01-s4-in-two-steps width=1 interactive=s4-in-two-steps}
The improper turn of methane. At the start four corners of the cube are taken. After a turn by 90° the other four are taken, and the molecule does not cover itself. After the mirror across the axis it does.
:::

::: example ex:kal-s4-numbers (The same with numbers)
Put the carbon atom at the zero and the axis upright, along $z$. The four corners with hydrogen are
$$ (1, 1, 1), \quad (1, -1, -1), \quad (-1, 1, -1), \quad (-1, -1, 1). $$

*The turn* by 90° sends $(x, y, z)$ to $(-y, x, z)$. So (1, 1, 1) goes to (−1, 1, 1). This place is not in the list.

*The mirror* sends $z$ to $-z$. We come to (−1, 1, −1), and this is the third place of the list.

Do the same with the others. (1, −1, −1) goes to (1, 1, −1) and then to (1, 1, 1). (−1, 1, −1) goes to (−1, −1, −1) and then to (−1, −1, 1). (−1, −1, 1) goes to (1, −1, 1) and then to (1, −1, −1). After the first step not one place is in the list. After the second step all four are.
:::

::: definition def:kal-improper (The improper turn) {lean="none: a definition, with nothing to prove"}
An improper turn $S_n$ is one move with two parts: a turn by $360°/n$ about an axis, and a mirror in the plane that stands across this axis at the centre. The thing must cover itself at the *end*. In between it may not. The long name is **improper rotation**.
:::

The order of the two parts does not matter here. Mirror first and turn then, and you come to the same place: the turn changes only $x$ and $y$, and the mirror changes only $z$.

What do you get if you do $S_4$ twice? Two quarter turns make a half turn. Two mirrors in the same plane cancel. So $S_4$ twice is the turn $C_2$, and this one is a move of methane that you can do with your hand. Three times is an improper turn again, with the turn the other way round. Four times is $E$.

::: example ex:kal-methane-s4 (Six improper turns)
In the box the axis can go through the middles of the top and the bottom, of the left and the right, or of the front and the back. That makes three axes.

On each axis we have $S_4$, then $S_4$ twice, which is $C_2$, then $S_4$ three times, and then $E$. Two of these are improper turns of the order 4, the first and the third.

So methane has $3 \times 2 = 6$ moves $S_4$.
:::

Methane has 24 moves in all. You have now met three kinds of them, and the others are in @exr:kal-methane-all.

A piece of paper has the same move. Think of a square with a narrow flap on each side. Each flap sits at the right end of its side, as you look at it from outside. Fold the flaps by turns up and down: up, down, up, down.

::: figure fig:kal-flaps {fig=f7-01-paper-with-four-flaps width=1}
A square of paper with four flaps, two up and two down. A quarter turn brings each flap that points up to the place of one that points down. The mirror in the plane of the paper then sets it right.
:::

This thing has an $S_4$, and it has no mirror and no inversion at all. Its moves are $E$, $S_4$, $C_2$ and $S_4$ three times: four moves. In Chapter 3 you build it and hold it before a real mirror. There it will show something that you may not believe yet.

## The other orders {#sec:kal-sn}

What is $S_1$? A turn by 360° does nothing, and the mirror remains. So $S_1$ is a mirror, and it needs no name of its own.

And $S_2$? A half turn changes the signs of $x$ and $y$, and the mirror changes the sign of $z$. All three signs change. We have seen this in @eq:kal-inversion.

::: proposition prop:kal-s-one-two (Two old friends) {lean="none: read from the signs of three coordinates"}
$S_1$ is the mirror $\sigma$, and $S_2$ is the inversion $i$.
:::

So $S_n$ is one family, and the mirror and the inversion are its first two members. From $n = 3$ on the improper turn is a move with a name of its own.

::: figure fig:kal-sn-table {fig=f7-01-s1-s2-s3 width=1}
The improper turns of the orders 1, 2, 3, 4 and 6, with what sits on the same axis and a molecule for each.
:::

In the table the order 3 is different from the orders 4 and 6. Take $\ce{BF3}$, a flat molecule with an axis of order 3 across its plane. Here the turn by 120° is a move by itself, and the mirror in the plane is one too. No wonder that both together are a move. With $S_3$ it is always so. Do it three times: the turns add up to 360°, and three mirrors leave one mirror. So the mirror is on the list. Do it four times: 480° are 120°, and four mirrors cancel. So the turn is on the list too.

With an even order this does not follow, as methane shows. Ethane is the second example. In its most stable form the front three hydrogen atoms stand in the gaps of the back three. Look along the bond between the two carbon atoms: six hydrogen atoms at 60° from one another, front, back, front, back.

::: figure fig:kal-s6 {fig=f7-01-s6-of-ethane width=1 interactive=s6-of-ethane}
Ethane along its C-C bond and from the side. A turn by 60° brings the front three over the gaps, where only back atoms belong. The mirror across the bond exchanges front and back.
:::

A turn by 60° is no move of ethane. The mirror across the bond is no move either. Together they are $S_6$. Do it three times: $3 \times 60°$ is a half turn, and one mirror is left. That is the inversion. So ethane has a centre, in the middle of the bond. You may have found it already in @fig:kal-has-centre.

## The five kinds {#sec:kal-five}

Here is the whole list. It fits on a page, and this page is the key to all figures of the volume.

::: figure fig:kal-five {fig=f7-01-five-kinds-page width=1}
The five kinds of moves with their signs. A turn is blue with a filled sign, a mirror orange with a broken line, the inversion purple with an open ring, an improper turn green with an open sign, and "do nothing" is grey.
:::

Is there a sixth kind? For a thing that ends somewhere, as a molecule does, there is none. Each of its moves leaves the middle of the thing in place, and a move that keeps one point is a turn or a turn with a mirror. We only state this here. In a pattern that goes on without an end there are more, for example one step to the side. Chapter 13 has them.

::: check chk:turn-and-mirror-in-one
1. Turn the marked box by a quarter about an axis through the left and the right side, and then use the mirror across this axis. Does each dot find a marked place?
2. A molecule has an $S_6$. Which other moves must be on the same axis?
3. In your box, mark all eight corners. Is $S_4$ still a move? Is the quarter turn?
4. A friend writes: "Methane has no four-fold axis, so it has no $S_4$." Which word is missing?
:::
