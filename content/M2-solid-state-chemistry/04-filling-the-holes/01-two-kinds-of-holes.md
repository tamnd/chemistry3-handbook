---
title: Two kinds of holes
---

A quarter of a close packing is empty (see @eq:ccp-seventy-four). This empty space is not one large cave. It is cut into many small rooms, and there are only two sorts of them.

## Four balls or six {#sec:hol-four-or-six}

Lay a packed layer on the table. Put one ball of the next layer into a hollow. It rests on three others. Between these four balls is a small room (@fig:hol-small-hole-large-hole, middle).

Now look at a hollow that stays free. No ball lies over it. But three balls of the upper layer stand around it. Three below, three above, and the two triangles point in opposite directions. Between these six is a larger room.

::: figure fig:hol-small-hole-large-hole {fig=m2-04-small-hole-large-hole width=1 interactive=small-hole-large-hole}
Two packed layers from above, and the two rooms between them. The balls are drawn small so that you can look in. In the moving figure you choose a hole, lift the upper layer and turn the stack.
:::

Join the middles of the four balls. You get a body with four faces, a tetrahedron. Join the middles of the six. You get a body with eight faces, an octahedron. The holes take their names from these bodies.

::: definition def:hol-tetrahedral (Tetrahedral hole) {lean="none: a definition, with nothing to prove"}
A [[tetrahedral-hole]] of a close packing is the room between four balls that all touch each other. Its middle is equally far from the four middles, which are the corners of a *tetrahedron*.
:::

::: definition def:hol-octahedral (Octahedral hole) {lean="none: a definition, with nothing to prove"}
An [[octahedral-hole]] of a close packing is the room between six balls, three of one layer and three of the next. Its middle is equally far from the six middles, which are the corners of an *octahedron*.
:::

Be careful with the names. A **tetrahedral hole** has four walls of balls, and an **octahedral hole** has only six, not eight. The eight are the faces. Because the names are long, we also say *small hole* and *large hole*. In all figures of this chapter the small one is orange and the large one is green.

There is no third sort. Each hollow between two layers is either covered, and then the hole under it is small, or it is free, and then the hole is large.

## Two and one for each ball {#sec:hol-two-and-one}

How many holes are there? A crystal has more balls than anybody can count, and so with the holes. But the *ratio* has an answer.

::: derivation der:hol-two-and-one (Two small holes and one large hole for each ball) {lean="none: a count in a drawing; the numbers follow from the hollows of a packed layer"}
Take the floor between two packed layers. Let each layer have $n$ balls.

1. *Small holes under a ball.* Each ball of the upper layer lies on three balls of the lower one. This makes $n$ small holes.
2. *Small holes over a ball.* Turn the stack upside down. Now each ball of the lower layer lies on three of the upper one. This makes $n$ more.
3. *Large holes.* The lower layer has $2n$ hollows, two for each ball (@sec:ccp-hollows). The upper layer covers $n$ of them. Each of the other $n$ is a large hole.

So each floor has $2n$ small holes and $n$ large holes. The stack has one floor for each layer, and one layer has $n$ balls. For each ball there are two small holes and one large hole.
:::

Nothing in this used the third layer. So the numbers hold for the cubic stack, for the hexagonal one and for each stack between.

Can we give each ball its *own* holes? Yes. Take the small hole straight above a ball, the small hole straight below it, and the large hole beside it, half a floor higher (@fig:hol-two-and-one-for-each-ball). Go on with the next ball. No hole is taken twice, and none is left.

::: figure fig:hol-two-and-one-for-each-ball {fig=m2-04-two-and-one-for-each-ball width=1}
One ball with its three holes. Right: a stack from the side. The line round one ball and its holes can be moved to each other ball.
:::

This is the picture to keep. *The holes belong to the balls.* They do not belong to the cell. A cell is a box that we draw, and we could draw it larger or smaller.

## The holes in a cube {#sec:hol-in-a-cube}

Still, we count in cells, because records are written in cells. So where are the holes in the cube of copper?

::: figure fig:hol-holes-of-the-cube {fig=m2-04-holes-of-the-cube width=1}
The cubic stack with its cell. Left: the large holes, one in the middle of the cube and one in the middle of each edge. Right: the small holes, one in the middle of each eighth of the cube.
:::

Look at the middle of the cube in @fig:hol-holes-of-the-cube. The six middles of the faces stand around it at the distance $\frac12a$. These are six neighbours in an octahedron, so this is a large hole. The middle of an edge is the same place in another cell.

Now cut the cube into eight small cubes with the edge $\frac12a$. Each of them has balls at four of its eight corners, and no two of these four are joined by an edge. Its middle has four neighbours at the distance $\frac{\sqrt3}{4}a$. So it is a small hole.

::: example ex:hol-count (How many holes has a cell of copper?)
*Large holes.* One in the middle of the cube counts 1. There are twelve edges, and an edge belongs to four cells. The sum is $1 + 12\cdot\frac14 = 4$.

*Small holes.* All eight lie inside. The sum is 8.

*Check.* The cell has $8\cdot\frac18+6\cdot\frac12 = 4$ balls. So we need four large and eight small holes, by @der:hol-two-and-one. It fits.
:::

In coordinates: the large holes are at $(\frac12,\frac12,\frac12)$, $(\frac12,0,0)$, $(0,\frac12,0)$ and $(0,0,\frac12)$. In the small holes each coordinate is $\frac14$ or $\frac34$.

## Neighbours of a hole {#sec:hol-near-holes}

The two stacks have the same number of holes. Do the holes also lie in the same way? No, and this will matter.

Take the large holes first. In the hexagonal stack A B A B the free hollow is always over the letter C. So all large holes stand in one column, straight above each other. From one to the next is one layer, $\sqrt{2/3}\,d = 0.816\,d$. Here $d$ is the distance of two balls that touch. In the cubic stack the free letter changes from floor to floor. There the nearest large hole is at the distance $d$.

With the small holes the difference is larger. In the stack A B A take the middle layer. Straight above a ball B is a small hole, and straight below it is one too. In the cubic stack it is the same. But now look at the *hollow* of the layer B that has a ball A above and a ball A below. Each of these two balls makes a small hole with the same three balls B. The two holes share this triangle, and they are only $0.408\,d$ apart. In the cubic stack no two small holes are nearer than $0.707\,d$.

| Nearest holes of one kind, in units of $d$ | Cubic | Hexagonal |
| ----------------------------- | -----: | -----: |
| large to large | 1.000 | 0.816 |
| small to small | 0.707 | 0.408 |

Keep the last number. Two ions with the same charge at 0.408 of the distance of the balls? That sounds expensive. The next section shows a gap in the table of structures that has this reason.

::: figure fig:hol-check-find-the-hole {fig=m2-04-check-find-the-hole width=1}
For the check: four places in the cube of the cubic stack.
:::

::: check chk:two-kinds-of-holes
1. Which of the places P, Q, R and S in @fig:hol-check-find-the-hole are holes, and of which kind? Give their coordinates.
2. A friend counts 13 large holes in the cube of copper. What did she count, and what is the right number?
3. A stack has the letters A B A C. How many small and how many large holes are there for 1000 balls?
:::

You have the empty rooms and their number. Now let the guests come in.
