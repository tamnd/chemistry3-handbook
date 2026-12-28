---
title: One crystal, many cells
---

A map of a city has squares A1, A2, B1. You find a street with them, and nobody looks for the lines on the ground. The cell of a crystal is such a square of the map. It must fulfil a rule, or the map does not work. Within this rule you are free.

## The rule for a cell {#sec:cub-the-rule}

::: definition def:cub-unit-cell (Unit cell) {lean="none: a definition, with nothing to prove"}
Take three steps of the lattice that do not lie in one plane. The box with these three steps as its edges is a **unit cell** of the crystal. Copies of it, moved by the three steps, fill space without a gap and without an overlap.

Its edges have the lengths $a$, $b$ and $c$. The angles between them are $\alpha$ (between $b$ and $c$), $\beta$ (between $a$ and $c$) and $\gamma$ (between $a$ and $b$).
:::

These six numbers are all that a record needs to tell the size and the form of the box. For salt they are 564.01 pm three times and 90° three times, so one number does it. For sugar they are 778.9, 874.3 and 1088.3 pm with 90°, 102.76° and 90° [@cod3500015]. There is the slanted angle that you saw through the lens. It is 103° in the grain because it is 103° in the cell.

::: figure fig:cub-many-cells {fig=m2-01-many-cells-one-layer width=1}
Six boxes on one flat lattice. A to E have points at all their corners, and copies of each of them cover the page. F fails: two of its corners lie between the points, so a copy of F beside it finds another surrounding.
:::

A, B and C in @fig:cub-many-cells look different, and all of them have the same area. No accident: each holds one point. D and E hold more.

## How many points in a cell? {#sec:cub-how-many-points}

You know the count by shares: a corner is worth one eighth, a face one half (@ex:brg-count-the-cell). There is a second way, which works for every slanted box. *Push the box a little, in any direction, so that no point lies on its wall any more. Then count the points inside.* The edges of the box have moved, its contents have changed places, and the number is the same.

::: definition def:cub-primitive (Primitive and centred cells) {lean="none: a definition, with nothing to prove"}
A cell with one lattice point is a **primitive cell**. It has the smallest volume that a cell of this lattice can have. A cell with two or more lattice points is called *centred*. Its volume is that number of times as large.
:::

::: figure fig:cub-three-lattices {fig=m2-01-three-cubic-lattices width=1}
The three cubic lattices: P with points at the corners only, I with one more in the centre, F with one more on each face. Below each stands the number of points in the cube. The dark and the orange marks are points of the lattice, and no atoms.
:::

The letters are P for primitive, I for the German *innenzentriert*, with a point inside, and F for face-centred. F7 found that space has fourteen lattices in all (@sec:wlp-fourteen). Three of them are cubic, and these three carry most of the solids in this chapter. Salt and copper have F. Caesium chloride has P, and iron at room temperature has I.

## The small box inside the cube of salt {#sec:cub-small-box}

The lattice of salt is F, so its cube holds four points. There must be a primitive cell with a quarter of the volume. Where is it?

::: figure fig:cub-small-cell {fig=m2-01-cube-and-small-cell width=1 interactive=cube-and-small-cell}
The cube of salt and a primitive cell in it. The small cell begins at a corner of the cube, and its three edges end in the middle of three faces. Around it runs the same crystal. Balls are small, to show places. Record 9003308.
:::

::: example ex:cub-small-cell (The cell with one pair)
**A quarter of the cube.** *Take the three steps from a corner of the cube of salt to the middles of the three faces that meet there. How long are they, which angle do they make, and what does the cell hold?*

*Solution.* A step to the middle of a face goes half an edge in one direction and half an edge in another. With $a = \qty{564.01}{pm}$ its length is
$$ p = \sqrt{\left(\frac{a}{2}\right)^2 + \left(\frac{a}{2}\right)^2} = \frac{a}{\sqrt{2}} = \qty{398.8}{pm}. $$
The ends of two such steps, as $(\tfrac12, \tfrac12, 0)$ and $(\tfrac12, 0, \tfrac12)$, are apart by half an edge up and half an edge across. This is again $a/\sqrt{2}$. So the three points form a triangle with three equal sides, and the angle is 60°.

The cube has four lattice points and the volume $a^3$. A cell with one point has a quarter of it,
$$ V_\mathrm{p} = \frac{a^3}{4} = \qty{0.04485}{nm^3}. $$
On its one point sits one pair, NaCl.

*Check.* The mass is a quarter as well, so the density is the same. It must be. A map does not change the city.
:::

So a small, honest cell of salt holds one formula unit, and yet nobody uses it in a drawing. Turn @fig:cub-small-cell and you see why. The small box is squeezed and hides what the eye wants to see: that salt has three directions at right angles, that they are all alike, and that the grain is a cube. In the cube distances come from Pythagoras. In the small box they need the cosine of 60° each time.

**We choose the smallest cell that still shows the symmetry.** This is a habit and no law of nature. When a computer looks for the energies of the electrons in salt, it takes the small cell, for it has four times fewer ions to count. The chain of Chapter 7 goes one step further: its repeat holds a single atom.

::: pitfall pit:cub-smallest (Is the unit cell the smallest unit?)
Many books say that the unit cell is the smallest part that shows the whole pattern. For salt this is false: the usual cell is four times as large as the smallest one. The words that are always right are these: a unit cell is a box that repeats, and a primitive cell is a smallest one.
:::

::: check chk:one-crystal-many-cells
1. Count the lattice points of the cells D and E in @fig:cub-many-cells. Do it by shares and by a push.
2. A friend draws the cell of salt with its corner in the middle of a sodium ion. What changes, and what does not?
3. A cubic cell of a metal has the lattice I and one atom on each point. How many atoms has a primitive cell of it, and which share of the volume of the cube?
:::
