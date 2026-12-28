---
title: Which Patterns Can Repeat
---

::: figure fig:rpt-opening-a-short-symbol {fig=m2-02-opening-a-short-symbol width=1}
Left: a few lines from the record of table sugar in an open database [@cod3500015]. It lists 45 atoms, the atoms of one molecule. Right: the cell of the crystal, which holds two molecules. Only one of them is in the list.
:::

Open the record of table sugar in a database of crystals. It has the edges of the cell, the angles, and then a list with one line for each atom. Count the lines. There are 45, and they are the atoms of one molecule of sucrose, $\mathrm{C_{12}H_{22}O_{11}}$.

Now weigh the cell with the density of sugar. It holds two molecules, so 90 atoms (@fig:rpt-opening-a-short-symbol).

Who told the computer where the other 45 are?

Nobody forgot them. Above the list stands a short line: `P 1 21 1`. It looks like the number of a shelf. A crystallographer reads it as a sentence: *turn everything by half a round, climb by half an edge, and you find the same again.* Whoever has the first molecule and this sentence has the second molecule too, and the ones in all other cells.

This chapter teaches you to read that line. On the way you will find out why the patterns of crystals are not endless in number, although the crystals are.

::: figure fig:rpt-three-views-a-sugar-crystal {fig=m2-02-three-views-a-sugar-crystal width=1}
Sugar in three views. What you see: a clear grain with flat faces. The particles: molecules in rows, each second one turned over. The symbols: one short name for the whole pattern.
:::

Look at the middle of @fig:rpt-three-views-a-sugar-crystal. The molecules do not all look the same way. Each second one is turned over. And still nothing is left to chance: if you know one, you know all.

Learn to ask one question of each picture in this chapter: *which move brings this pattern onto itself?* A move is a thing that you do to the whole crystal at once. If nobody can see afterwards that you did it, the crystal has this symmetry.

## Goals

After this chapter you can:

- say why the turns of a crystal are only those of order 2, 3, 4 and 6, and why a wall of pentagons has gaps;
- find the system of a crystal from its axes, and not from the look of its cell;
- follow an atom along a screw axis and across a glide plane;
- read a symbol such as $P2_1/c$ or $Fm\bar 3m$ in three steps;
- count the atoms in a cell from a short list, and check the count with the density.

## Are you ready?

1. A letter N lies on the table. Turn it by half a round. What do you see? Now hold it to a mirror.
2. The point $(x, y, z)$ goes through the origin to the other side and ends as far away as before. What are its new numbers?
3. The edge of the cell of salt is 564.0 pm. How many cells stand in a row of one millimetre?
4. An atom sits at $(1.2, 0.5, -0.3)$, counted in edges of the cell. Which place in the first cell is the same one?

The answers: the same N, and in the mirror a letter И. It is $(-x,-y,-z)$. About 1.8 million. $(0.2, 0.5, 0.7)$. If one of them did not come, read its box.

> **A turn, a mirror, an inversion.** A turn of order 3 is a third of a round. A mirror changes left into right. An inversion sends each point through one centre to the other side. After a mirror or an inversion a left hand has become a right hand, and after a turn it has not (@sec:kal-inversion).

> **The lattice is not the crystal.** The [[unit-cell>]] is the box. The *lattice* is the set of points that says where the boxes begin. An atom may sit on such a point, and it need not (@prop:wlp-lattice-is-not-the-crystal).

> **Places are parts of an edge.** The place $(0.2, 0.1, 0.3)$ means: go 0.2 of the edge $a$, then 0.1 of $b$, then 0.3 of $c$. A whole number more or less leads to the same place in another cell. So you may add or take away 1 whenever you like.

> **Density from a cell.** Mass of what is in the cell, divided by its volume. A mole of cells of 1 cubic picometre each would fill $6.022\times 10^{-7}$ cubic centimetres. This one number is enough for the whole chapter.

## Predict

How many kinds of patterns can repeat in space, if you count the moves and do not care what is in the cell?

- 14
- 32
- 230
- as many as you like

Write down one of the four, and one sentence that says why. @sec:rpt-two-hundred-and-thirty has the number, and three of the four answers count something.
