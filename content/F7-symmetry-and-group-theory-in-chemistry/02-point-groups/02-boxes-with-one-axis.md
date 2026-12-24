---
title: Boxes with one axis
---

Most of the forty molecules in the drawer are no line and no cube. They have one main axis, or a single mirror, or no move but $E$. We begin with those that have least.

## Three poor boxes {#sec:knd-poor}

A molecule leaves the path at question 3 if it has no axis at all. Then only three things can be left.

- *Nothing but "do nothing".* In $\ce{CHBrClF}$ four different atoms stand around the carbon atom. Nothing can change places with anything. The box is $\mathrm{C_1}$, and it has 1 move.
- *One mirror.* Methanol has a mirror through carbon, oxygen, the hydrogen atom at the oxygen and one hydrogen atom of the $\ce{CH3}$ group. The other two hydrogen atoms change places. The box is $\mathrm{C_s}$, with 2 moves. The s stands for the German word "Spiegel".
- *A centre.* Take a chain of two carbon atoms, each with one hydrogen, one fluorine and one chlorine atom, turned so that equal atoms are opposite. The inversion is a move, and nothing else is. The box is $\mathrm{C_i}$, with 2 moves.

::: figure fig:knd-poor {fig=f7-02-box-poor width=1 interactive=box-poor}
Three molecules without an axis: one with nothing, one with a mirror, and one with a centre. The third is drawn from the lengths in smaller molecules.
:::

Poor is not rare. Most large molecules have no move except $E$. The small ones in the first books are rich, because chemists chose them for that, and because equal atoms around one centre often spread evenly.

## An axis and nothing else {#sec:knd-c-n}

Hydrogen peroxide, $\ce{H2O2}$, is a chain H-O-O-H that is not flat. Look along the O-O bond: one O-H bond points up to the left, the other one up to the right. Between them, across the middle of the O-O bond, runs a half-turn axis. It exchanges the two oxygen atoms and the two hydrogen atoms. There is no mirror, although many readers see one at once.

::: figure fig:knd-c-n {fig=f7-02-box-c-n width=1 interactive=box-c-n}
Hydrogen peroxide with its one axis. The half turn exchanges the two halves. On the right the same molecule along the O-O bond.
:::

The box is $\mathrm{C_2}$, with 2 moves. In general $\mathrm{C}_n$ holds only the turns of one axis of order $n$, so it has $n$ moves. A windmill with $n$ bent blades on a stick is a good picture of it.

Mark the two kinds of letter. The *move* $C_2$ is a half turn, and it has a slanted letter. The *group* $\mathrm{C_2}$ is a list of two moves, $E$ and $C_2$, and it has an upright letter. The history of the names made this trap, and it is too late to change it.

## Mirrors along the axis {#sec:knd-c-n-v}

Now a rich family. In water, ammonia and bromine pentafluoride the mirrors contain the axis. They stand around it like the pages of an open book.

::: figure fig:knd-c-n-v {fig=f7-02-box-c-n-v width=1 interactive=box-c-n-v}
Water, ammonia and bromine pentafluoride with their mirrors. An axis of order 2, 3 or 4 has two, three or four of them.
:::

How many are there? If you have found *one* mirror along the axis, you know the rest.

::: proposition prop:knd-mirrors-along (One mirror along gives n of them) {lean="none: a statement on mirrors and turns, shown in the text that follows"}
If a mirror contains an axis of order $n$, then there are $n$ mirrors that contain it. Neighbours stand at an angle of $180°/n$.
:::

The reason is the hinge of @sec:kal-hinge. Two mirrors at an angle $\alpha$ make a turn by $2\alpha$. Read this backwards. A mirror first, and then the turn by $360°/n$: together they are a mirror again, at half that angle from the first. So the turns of the axis produce a mirror every $180°/n$, and in a half circle there is room for $n$ of them.

The box is $\mathrm{C}_{n\mathrm v}$. The v stands for "vertical", because the main axis is drawn upright. It has $n$ turns with $E$ and $n$ mirrors, together $2n$ moves: 4 for water, 6 for ammonia and 8 for $\ce{BrF5}$.

With an even $n$ the mirrors fall into two sorts. In $\ce{BrF5}$ two mirrors go through four of the fluorine atoms, and two go between them. No turn of the molecule carries one sort into the other. We write $\sigma_\mathrm{v}$ for those through atoms and $\sigma_\mathrm{d}$ for those between, and the d comes from "diagonal". With $n = 3$ there is only one sort. The third letter is $\sigma_\mathrm{h}$, for "horizontal": a mirror across the main axis.

::: figure fig:knd-v-h-d {fig=f7-02-v-h-and-d width=1}
Three kinds of mirrors around one upright axis, for four atoms in a square. From the top, v and d are lines. The mirror h is the sheet of paper itself.
:::

## A mirror across the axis {#sec:knd-c-n-h}

In one form of 1,2-dichloroethene the two chlorine atoms stand on opposite sides of the double bond. The half-turn axis comes out of the plane of the molecule, through the middle of the C=C bond. The plane of the molecule is a mirror, and it lies across this axis.

::: figure fig:knd-c-n-h {fig=f7-02-box-c-n-h width=1 interactive=box-c-n-h}
The form of 1,2-dichloroethene with the chlorine atoms on opposite sides. The axis stands on the plane of the molecule, and the plane is a mirror. The purple ring is the centre that comes with them.
:::

Do the half turn, and then the mirror. The turn changes the signs of $x$ and $y$, and the mirror changes the sign of $z$. All three signs have changed. This is the inversion (@eq:kal-inversion), so the molecule has a centre as well, although no question asked for it. The box is $\mathrm{C_{2h}}$, and its 4 moves are $E$, $C_2$, $i$ and $\sigma_\mathrm{h}$.

In general $\mathrm{C}_{n\mathrm h}$ has $n$ turns with $E$, and each of them once more with the mirror. That makes $2n$ moves. For $n > 2$ improper turns are among them.

Compare with water. Both boxes have 4 moves, and both have a half turn. Still they are two boxes, because water has two mirrors and no centre, and this molecule has one mirror and a centre. The number by itself does not name the box.

::: pitfall
The h asks for a mirror across the *main axis*, and not for the plane of the paper. Water is flat, and its plane is a mirror. But this plane *contains* the axis, so it is a v. In $\ce{BF3}$ the plane of the molecule stands across the main axis, and it is the h.
:::

One more box belongs to this family. A thing can have an improper axis and no mirror at all, as the paper with four flaps in @sec:kal-s4. It has an $S_4$, and its half turn is part of that. The boxes $\mathrm{S_4}$, $\mathrm{S_6}$ and so on are for such things. They stand at the end of the path: no axes across, no mirror across, no mirror along. Before you write $\mathrm{C}_n$ there, look for an improper turn of the order $2n$. Molecules of this kind are rare, and Chapter 3 needs one of them.

::: figure fig:knd-one-axis {fig=f7-02-check-one-axis width=1}
For the check: five molecules. None of them has an axis across its main axis.
:::

::: check chk:one-axis
1. Name the boxes of the five molecules in @fig:knd-one-axis.
2. How many moves has the box $\mathrm{C_{5v}}$, and how many of them are mirrors? What angle do neighbours make?
3. Replace one hydrogen atom of water by its heavy twin, deuterium. Which moves are left, if you can tell the two apart? What is the box?
4. Why does $\mathrm{C_{3h}}$ have no centre, although $\mathrm{C_{2h}}$ has one? Use a point $(x, y, z)$.
:::
