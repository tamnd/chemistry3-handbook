---
title: Planes with three numbers
---

A grain of salt has a top, a front and a side. A crystal of the size of your hand can have thirty faces, and each of them needs a name that everybody understands. Haüy's stairs gave the idea. A face lies along points of the lattice, and it can climb only by whole steps. So three whole numbers are enough, for every face of every crystal.

## Cut, turn over, clear {#sec:cub-cut-turn-clear}

A plane goes through a cell and cuts its three edges. Take the plane nearest to the corner where you count from, but not through this corner itself.

1. *Cut.* Note where the plane cuts the edges, in shares: say at $\tfrac12$ of $a$, at the full $b$, and never on $c$.
2. *Turn over.* Take one divided by each share: $2$, $1$ and $0$. A plane that runs along an edge cuts it "infinitely far away", and one divided by this is 0.
3. *Clear.* If there are fractions left, multiply all three by the same number until they are whole, with no common factor.

The plane has the name $(210)$, read "two one zero". There are no commas in it.

::: definition def:cub-miller (Miller indices) {lean="none: a definition, with nothing to prove"}
The **Miller indices** $(hkl)$ name a set of parallel planes with equal distances. One plane of the set goes through the corner of the cell, and the next one cuts the edges at $a/h$, $b/k$ and $c/l$. An index 0 means that the planes run along this edge. A negative index has a bar over it, as in $(\bar{1}00)$.
:::

Why turn the numbers over? Because this removes the infinity, and because of a second gift: the number tells you how many planes cross an edge. The planes $(200)$ cut the edge $a$ into two parts, and the planes $(300)$ into three. So $(100)$ and $(200)$ are parallel, but the second set is twice as dense. For the *face* of a grain this makes no difference, and we take the smallest numbers. For the *distance* between layers it makes all the difference. X-rays see distances.

::: figure fig:cub-three-cuts {fig=m2-01-three-cuts-of-an-edge width=1 interactive=three-cuts-of-an-edge}
A plane that cuts the three edges of a cube at $\tfrac12$, at 1 and at 1. One divided by the shares gives 2, 1 and 1, and the plane has the name $(211)$.
:::

Three more signs, and you can read every paper on crystals.

- $\{100\}$ with curly brackets means all planes that are alike by the symmetry. In a cube these are six faces: $(100)$, $(010)$, $(001)$ and the three with a bar. So *a grain of salt is a crystal with the faces $\{100\}$*, and this is the whole description of it.
- $[uvw]$ with square brackets is a *direction*: go $u$ edges along $a$, $v$ along $b$ and $w$ along $c$. The diagonal through the inside of a cube is $[111]$. Nothing is turned over here.
- In a cube, the direction $[hkl]$ stands at right angles to the plane $(hkl)$. In other cells this is in general not true.

::: figure fig:cub-planes {fig=m2-01-planes-100-110-111 width=1}
Three sets of planes in a cube. $(100)$ runs along two edges, $(110)$ along one, and $(111)$ along none. Below each stands the distance from one plane to the next, in shares of the edge.
:::

## How far from one plane to the next? {#sec:cub-how-far}

For a cube there is one formula for all sets,
$$ d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}. $$ {#eq:cub-distance}

You can see two cases of it with school geometry.

::: derivation der:cub-distance (Two distances from two triangles)
*The planes (110).* Look at the cube from above. The plane is a line that cuts off a corner of the square, with two sides of length $a$ and a long side of $\sqrt2\,a$. The distance $d$ that we want is the height of this triangle. Write its area in two ways: $\tfrac12 a \cdot a = \tfrac12 \sqrt2\,a \cdot d$. So
$$ d_{110} = \frac{a}{\sqrt{2}}. $$

*The planes (111).* Now the plane cuts a small pyramid off the corner of the cube. Three of its edges have the length $a$ and stand at right angles, so its volume is $\tfrac13 \cdot \tfrac12 a^2 \cdot a = \tfrac16 a^3$. Take the cut as the base instead. It is a triangle with three sides of $\sqrt2\,a$ and the area $\tfrac{\sqrt3}{4}\,(\sqrt2\,a)^2 = \tfrac{\sqrt3}{2}a^2$. The height over it is the distance $d$. The volume is the same, $\tfrac16 a^3 = \tfrac13 \cdot \tfrac{\sqrt3}{2}a^2 \cdot d$, and therefore
$$ d_{111} = \frac{a}{\sqrt{3}}. $$
:::

Both agree with @eq:cub-distance. For the other sets the same thought works with cuts at $a/h$, $a/k$ and $a/l$, and we state the result here without the steps. Notice the direction: large indices mean *small* distances. These planes lie close together and have few points on each.

::: example ex:cub-planes (Two distances in salt)
**Layers in salt.** *How far apart are the planes $(200)$ and the planes $(111)$ in salt?*

*Solution.* The edge is $a = \qty{564.01}{pm}$. For $(200)$ the root is $\sqrt4 = 2$:
$$ d_{200} = \frac{a}{2} = \qty{282.0}{pm}. $$
For $(111)$ the root is $\sqrt3$:
$$ d_{111} = \frac{a}{\sqrt3} = \qty{325.6}{pm}. $$

*Check.* 282.0 pm is also the distance from a sodium ion to the next chloride ion. It must be so, because each layer $(200)$ holds both kinds of ions, and the neighbour above a sodium ion is a chloride ion. It is the distance that the first X-ray picture of salt gave (@law:brg-bragg).
:::

## What sits on a plane? {#sec:cub-what-sits-on-a-plane}

Now the names pay off. Cut the crystal of salt along $(100)$, and look at the new face from above. You see a chessboard of sodium and chloride. Cut it along $(111)$, and you see only one kind of ion, in triangles. The next layer below has only the other kind.

::: figure fig:cub-face {fig=m2-01-ions-on-a-face width=1}
Two faces of salt from above, on the same scale. Left $(100)$, with both kinds of ions. Right $(111)$, with one kind only. The balls have about the sizes of the ions, to show the room. Record 9003308.
:::

Count the ions on the face $(100)$. A square with the edge $a$ has four chloride ions on its corners, with a quarter each, one in its middle, and four sodium ions on its sides, with a half each. That is two of each kind on an area of $a^2 = 0.318$ nm². So there are 12.6 ions on one square nanometre, half of them positive. On $(111)$ there are 7.3 ions of one sign only on the same area.

A large flat face of one sign holds a great pile of equal charges beside each other, and equal charges push. This is one good reason why salt grows and breaks with the faces $\{100\}$ and not with $\{111\}$. It is no full proof, for a real face can change its outermost layer. The handbook knows natural crystals of salt with the form of an octahedron, too [@handbookhalite], and an octahedron has the faces $\{111\}$.

In copper no charges disturb us, and one can ask a simple question: which plane is packed most? In the cube with the lattice F, one atom sits on each point.

| Plane of copper | Atoms on $a^2$ | Atoms on one nm² | Distance to the next layer, pm |
| ------------ | ------------ | ------------ | ------------ |
| $(111)$ | 2.31 | 17.7 | 208.7 |
| $(100)$ | 2.00 | 15.3 | 180.8 |
| $(110)$ | 1.41 | 10.8 | 127.8 |

The fullest planes lie farthest apart. It cannot be otherwise, for the atoms in one cubic nanometre are the same whichever way you cut it: the number on the layer divided by the distance is 84.7 for all three. The plane $(111)$ wins. In Chapter 3 you will build it from oranges, and in a bent copper wire it is along these planes that the layers slide.

::: check chk:planes-with-three-numbers
1. Which name has the plane in @fig:cub-check-plane? It cuts $a$ at one half, runs along $b$, and cuts $c$ at the full edge.
2. How many planes are in the set $\{111\}$ of a cube, if you count $(111)$ and $(\bar1\bar1\bar1)$ as two faces?
3. Put these distances in order, from the largest to the smallest: $d_{220}$, $d_{100}$, $d_{111}$, $d_{311}$.
4. What is the difference between $(110)$ and $[110]$?
:::

::: figure fig:cub-check-plane {fig=m2-01-check-name-the-plane width=1}
For the check question 1. The plane is shaded, and the corner from which you count is marked.
:::
