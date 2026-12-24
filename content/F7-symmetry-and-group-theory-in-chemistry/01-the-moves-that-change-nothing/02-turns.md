---
title: Turns
---

A brick, a box of tea, a match box: take one of them into your hand and turn it, so that it looks the same again. It works in three ways and not in more. Where do you hold it each time?

## The axis and its order {#sec:kal-axis}

You hold it at the middles of two sides that lie opposite. The line between your two fingers is the *axis*. The brick has three axes, one through each pair of sides. About each of them it needs a half turn.

::: figure fig:kal-brick {fig=f7-01-brick-three-half-turns width=1}
A brick and its three axes. About each axis only a half turn fits. The small sign at the end of an axis is a lens, the sign for order two.
:::

The *order* of an axis says how many equal steps make a full round, if after each step the thing covers itself. For an axis of the order $n$ one step is $360°/n$, and we write the turn as $C_n$. A half turn is $C_2$, a turn by one third is $C_3$, a quarter turn is $C_4$. The letter comes from "cyclic".

::: figure fig:kal-order {fig=f7-01-turn-of-order-n width=1}
Axes of the order 2, 3, 4 and 6, from the side and from the top. The filled sign at the end of the axis has as many corners as the order, and for order 2 it is a lens.
:::

Which way round do we turn? Let the axis point at your eye. Then a turn goes *against the clock*. This is the way of @sec:vec-turn, and we keep it in the whole volume. For a list of all moves it does not matter much, since a third to the left and a third to the right are both in the list. It will matter when you do two moves one after the other.

::: figure fig:kal-ammonia-spin {fig=f7-01-spin-ammonia-by-thirds width=1 interactive=spin-ammonia-by-thirds}
Ammonia on its axis. At 120° and at 240° each hydrogen atom stands where another one stood. At any other angle the three do not cover the old places, which are drawn as rings.
:::

In ammonia the axis goes through the nitrogen atom and through the middle of the triangle of the three hydrogen atoms. The order is 3. You turned these atoms with numbers in @ex:vec-turn-ammonia, and each number of one hydrogen atom became the number of the next.

Water has an axis of order 2 that halves its angle. And what about carbon dioxide, which is straight? Turn it about the line through its three atoms, by any angle you like. No atom moves at all. Such an axis has no order. We write $C_\infty$ and mean "by every angle". It is the plate from the opening.

## One axis, several moves {#sec:kal-one-axis}

Now be careful with words. The axis of ammonia is *one* line. But two turns belong to it, by 120° and by 240°. They are two moves, since the marked hydrogen atom ends at two different places. The second one is the first one done twice, so we write $C_3^2$. Three times $C_3$ is $E$.

::: definition def:kal-element (The place of a move) {lean="none: a definition, with nothing to prove"}
The line about which a thing turns, the plane of a mirror, or the point through which everything goes is the **symmetry element** of the move. The move is what you *do*. The element is *where* you do it.
:::

::: figure fig:kal-element {fig=f7-01-element-and-move width=1}
One element and three moves. The axis is a thing that you can point at. The moves are what you do about it: nothing, one third, two thirds.
:::

An axis of order six shows how many moves can sit on one line. A star with six arms lands on itself after 60°, 120°, 180°, 240° and 300°. But 120° is one third of a round, and so the second turn has a shorter name: it is a $C_3$. The third one is a half turn, $C_2$. The fourth one is $C_3^2$. Only the first and the last need the number 6, and their names are $C_6$ and $C_6^5$.

::: figure fig:kal-six-turns {fig=f7-01-one-axis-many-moves width=0.85}
The turns of a six-fold axis on a clock. Two of them have the order six, two the order three and one the order two. "Do nothing" stands at the top.
:::

So if a thing has an axis of order six, it has an axis of order three and one of order two on the same line. You get them for nothing. Does it have an axis of order four there? No, because 90° is not among the steps of 60°.

::: pitfall pit:kal-count-moves (Count the moves and not the axes)
"Ammonia has one axis, so it has one turn." The axis is one, but the turns are two, and with $E$ they are three. If your number for a thing comes out too small, look first at the axes of order three and more. An axis of order $n$ brings $n - 1$ turns.
:::

## All turns of a cube {#sec:kal-cube}

Take a box that is nearly a cube, and hold it between two fingers. You can hold it in three different ways so that it covers itself after a turn.

::: figure fig:kal-cube-axes {fig=f7-01-axes-of-the-cube width=1 interactive=axes-of-the-cube}
The axes of a cube, one kind at a time: through the middles of two faces, through two corners, and through the middles of two edges.
:::

The way through the faces is the first that people find, and the way through two opposite corners is the one that they forget. Hold a box by two corners and look along the line from finger to finger. Three edges come together under each finger. So a turn by one third fits.

::: example ex:kal-cube-turns (Twenty-four turns)
Count by the places where your fingers are.

| Fingers on | Axes | Turns on each | Turns together |
| --- | --- | --- | --- |
| two faces | $6/2 = 3$ | 90°, 180°, 270° | 9 |
| two corners | $8/2 = 4$ | 120°, 240° | 8 |
| two edges | $12/2 = 6$ | 180° | 6 |

With "do nothing" the cube has $1 + 9 + 8 + 6 = 24$ turns.

*Count in a second way.* Put the box on the table. Any of its 6 faces can lie at the bottom, and for each of them there are 4 ways to turn it on the table. That makes $6 \times 4 = 24$. Both ways agree, so no axis was forgotten.
:::

The second way is good for more than cubes. Ask where one part can go, and in how many ways the rest can then follow. For the brick: any of 2 equal faces can lie at the bottom, and there are 2 ways to turn it on the table, so the brick has 4 turns. This is $E$ and three half turns, as in @fig:kal-brick.

::: figure fig:kal-which-order {fig=f7-01-check-which-order width=1 interactive=check-which-order}
For the check: boron trifluoride and phosphorus pentafluoride, first from the side and then along the axis.
:::

::: check chk:turns
1. Look at @fig:kal-which-order. Which order has the axis that points at you, in $\ce{BF3}$ and in $\ce{PF5}$?
2. Has $\ce{BF3}$ other axes? Where could you hold it for a half turn?
3. Which turns sit on an axis of order four? Give each its shortest name.
4. A pencil with six sides is not sharpened, and both ends look the same. How many turns has it?
:::

All these moves can be done with a hand. The next kind cannot.
