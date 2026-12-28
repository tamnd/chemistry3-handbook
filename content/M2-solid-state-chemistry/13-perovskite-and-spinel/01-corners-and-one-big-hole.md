---
title: Corners and one big hole
---

You know a crystal that is nothing but a frame. In rhenium trioxide, $\ce{ReO3}$, each rhenium ion has six oxide ions around it, and each oxide ion belongs to two octahedra (@sec:hol-count-shares). Only corners are shared. Let us walk into it.

## A frame with rooms {#sec:pvk-frame}

Eight octahedra stand at the corners of a cube (@fig:pvk-corners-only). The edge of the cube is 373.4 pm [@cod1010031]. On each edge, in the middle, there is an oxide ion, half way between two rhenium ions. So the distance from rhenium to oxygen is 186.7 pm.

::: figure fig:pvk-corners-only {fig=m2-13-corners-only width=1}
Rhenium trioxide. Left: eight octahedra around one cell. Right: the same without the front, so that you can look into the room between them. The dashed ring marks the middle.
:::

And in the middle of the cube? Nothing. There is a room, and it is large. Its walls are the twelve oxide ions on the twelve edges, all equally far away.

::: example ex:pvk-room (How large is the room?)
*The question.* What is the radius of the largest ion that fits in the middle of the cube of ReO₃?

*The distance.* The middle of an edge lies $\frac12a$ to the side and $\frac12a$ up, seen from the middle of the cube:
$$ \sqrt{\left(\tfrac12a\right)^2+\left(\tfrac12a\right)^2} = \frac{a}{\sqrt2} = \frac{\qty{373.4}{pm}}{\qty{1.4142}{}} = \qty{264.0}{pm} . $$

*The room.* An oxide ion takes 140 pm of it. So $264.0-140 = 124$ pm are left.

*Compare.* The guest of a large hole in a stack of oxide ions gets only $0.414\cdot140 = 58$ pm. This room is more than twice as wide.
:::

An empty frame is a rare thing. Most solids would not leave a room of this size empty. Put an ion in!

## The big ion moves in {#sec:pvk-moves-in}

Which one? It must be large, and it brings a charge. So something else must give way. In ReO₃ rhenium has the charge +6, and three oxide ions balance it. If the guest brings +2, the ion in the octahedron may have only +4. Titanium has this charge, and strontium is large and has +2:

$$ 2+4+3\cdot(-2) = 0 . $$

This is strontium titanate, $\ce{SrTiO3}$. Its cube has the edge 390.53 pm [@cod9006864]. The strontium ion has twelve oxide ions at $390.53/\sqrt2 = 276.1$ pm (@fig:pvk-twelve-around-one), and titanium has six at 195.3 pm.

::: definition def:pvk-perovskite (Perovskite structure) {lean="none: a definition, with nothing to prove"}
A solid ABX₃ has the **perovskite structure** if its B ions sit in octahedra of X that share all their corners, each with one neighbour, and its A ions sit in the large rooms between eight octahedra. In the *ideal* form the cell is a cube, A has twelve neighbours at the same distance, and each link B-X-B is straight.
:::

Read the definition once more. It does not ask for a cube. It asks for the *frame*. You will need this in a minute.

::: figure fig:pvk-twelve-around-one {fig=m2-13-twelve-around-one width=1}
Around one strontium ion: four oxide ions above, four in the middle floor and four below. Together with the strontium ions they would make a cubic stack.
:::

Twelve neighbours: where have you met this number? In a stack of equal balls (@sec:ccp-cube-in-stack). Strontium and oxide together do make such a stack. One ball of four is a strontium ion, and it stands so that it never touches another strontium. Titanium sits in the large holes of the stack, but only in those that have *six oxide ions* around them. A hole with a strontium ion at its wall would bring two positive ions close to each other.

Count with the rules of Chapter 4. One A and three X are four balls, and four balls have four large holes. One of them is filled. So a perovskite is a cubic stack of AX₃ with a quarter of its large holes filled by B.

## Two ways to draw it {#sec:pvk-two-ways}

Open two books, and you may find two pictures that do not look alike (@fig:pvk-two-ways-to-draw-it). In one of them the big ion is in the middle of the cube, and the oxide ions are on the edges. In the other one the big ions are at the corners, the oxide ions in the faces and the small ion in the middle.

::: figure fig:pvk-two-ways-to-draw-it {fig=m2-13-two-ways-to-draw-it width=1 interactive=two-ways-to-draw-it}
One crystal, two cells. Left: B at the corners. Right: A at the corners. The step between them is half a cell along each of the three edges.
:::

Is one of them wrong? No. A cell is a box that we lay over the crystal, and we may lay it where we like (@def:cub-unit-cell). Push the box by half an edge in all three directions, and the first picture becomes the second one. No atom has moved.

The two pictures are good for different questions. The first shows the frame of octahedra. The second shows the octahedron itself, with the small ion in its middle. For the lean we take the first, and for the shift the second.

::: example ex:pvk-count (The formula and the density from both cells)
*B at the corners.* B: $8\cdot\frac18 = 1$. X: on 12 edges, $12\cdot\frac14 = 3$. A: 1.

*A at the corners.* A: $8\cdot\frac18 = 1$. X: in 6 faces, $6\cdot\frac12 = 3$. B: 1.

*The density.* One formula unit SrTiO₃ has 183.48 g/mol, and the cube has $(\qty{390.53}{pm})^3 = \qty{5.956e-23}{cm^3}$. So
$$ \rho = \frac{\qty{183.48}{g/mol}}{\qty{6.022e23}{mol^{-1}}\cdot\qty{5.956e-23}{cm^3}} = \qty{5.12}{g/cm^3} . $$

*What it says.* A cell with one formula unit is the smallest that is possible. If a perovskite has a cell with two, four or more units, then something in it has lost the simple repeat. Keep this in mind for the next section.
:::

::: figure fig:pvk-check-count-the-cell {fig=m2-13-check-count-the-cell width=1}
For the check: a cell with ions of three kinds. The numbers name three places.
:::

::: check chk:corners-and-one-big-hole
1. In @fig:pvk-check-count-the-cell the places 1, 2 and 3 hold three elements. How many ions of each belong to the cell? Which of them is A, which B and which X?
2. Take all A ions out of a perovskite. Which structure is left, and which charge must B have if X is oxide?
3. Why does B never sit in a hole of the stack that has an A ion at its wall?
:::
