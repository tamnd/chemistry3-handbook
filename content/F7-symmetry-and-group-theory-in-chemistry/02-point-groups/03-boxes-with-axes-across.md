---
title: Boxes with axes across
---

Question 4 is the one that decides the capital letter, and it is the one that goes wrong most often. In a study with 17 students the axes across the main axis were among the elements that were missed most on paper [@markut2023]. The reason is easy to understand. Such an axis can run through empty space, where no line of the drawing shows it.

## Start with a flat molecule {#sec:knd-across}

Boron trifluoride is flat, with three fluorine atoms at 120° around the boron atom. The main axis has order 3 and stands on the plane. Now take the model between two fingers: one finger on a fluorine atom, the other on the opposite side, between the two other fluorine atoms. Turn by 180°. The fluorine atom under your finger stays, and the two others change places. The model looks as before.

So there is a half-turn axis at a right angle to the main axis. Do you have to look for more? No. The other two fluorine atoms give one each, and a rule says that this must be so.

::: figure fig:knd-axes-across-bf3 {fig=f7-02-axes-across-bf3 width=1 interactive=axes-across-bf3}
Boron trifluoride with its main axis and its three half-turn axes across. Each of the three goes in at a fluorine atom and comes out between the two others.
:::

::: proposition prop:knd-axes-across (One axis across gives n of them) {lean="none: a statement on turns, shown in the text that follows"}
If there is a half-turn axis at a right angle to an axis of order $n$, then there are $n$ of them. Neighbours stand at an angle of $180°/n$.
:::

Look at the molecule from the top, along the main axis. A half turn about a line in the paper does two things. It carries the points on one side of the line to the other side, as a mirror line does. And it exchanges top and bottom, which you cannot see from there. Two such half turns, one after the other, exchange top and bottom twice, so this part is gone. What is left is the hinge again: two mirror lines at an angle $\alpha$ make a turn by $2\alpha$ about the main axis (@sec:kal-hinge). Read it backwards, as in @prop:knd-mirrors-along. A half turn across, and then the main turn by $360°/n$, are a half turn about a line that stands $180°/n$ further. There is room for $n$ such lines.

Count lines, and not ends. In $\ce{BF3}$ the three lines have six ends, one every 60°. Three ends are at fluorine atoms and three between them, and the two ends of one line look different.

::: example ex:knd-boron-trifluoride (The twelve moves of boron trifluoride)
*Given.* The flat molecule $\ce{BF3}$, three equal atoms at 120°.

*Find.* The box and all moves.

*The six questions.* A line? No. A cube? No, there is only one axis of order 3. The main axis has order 3. Axes across? Yes, one through each fluorine atom. A mirror across? Yes, the plane of the molecule. We can stop here: the box is $\mathrm{D_{3h}}$.

*The moves.* We go through the kinds and point at each one.

| Kind | Where | How many |
|---|---|---|
| $E$ | | 1 |
| $C_3$ | main axis, by 120° and by 240° | 2 |
| $C_2$ | one through each fluorine atom | 3 |
| $\sigma_\mathrm{h}$ | plane of the molecule | 1 |
| $S_3$ | main axis, by 120° and by 240°, each with the mirror | 2 |
| $\sigma_\mathrm{v}$ | through one fluorine atom, standing on the plane | 3 |

*Result.* $1 + 2 + 3 + 1 + 2 + 3 = 12$ moves.

*Check.* A fluorine atom can go to 3 places. Four moves leave it where it is: $E$, the half turn through it, the plane of the molecule and the mirror that stands on the plane. And $3 \times 4 = 12$. The next section shows why this check works.
:::

Phosphorus pentafluoride has the same list. It has two more fluorine atoms, on the main axis, one at the top and one at the bottom. Each half turn across exchanges them, and so does the mirror. None of the twelve moves is lost, and none is new.

## The two axes that hide {#sec:knd-allene}

Allene is the molecule on which most people fail. Hold the model with the three carbon atoms upright. The upper $\ce{CH2}$ group stands from left to right, the lower one from front to back. You see a half-turn axis along the carbon atoms, and two mirrors that contain it. If you stop now, you write $\mathrm{C_{2v}}$, the box of water. But you have left out question 4.

Look from the top. The upper hydrogen atoms lie at 0° and 180°, the lower ones at 90° and 270°. Now think of a line at 45°, through the middle carbon atom. It touches no hydrogen atom and no bond. A half turn about it carries the hydrogen atom at 0° to 90° and exchanges top and bottom. So an upper hydrogen atom comes to the place of a lower one. The same is true for the three others. The line at 45° is an axis, and by the rule there is a second one, at 135°.

::: figure fig:knd-axes-across-hidden {fig=f7-02-axes-across-hidden width=1 interactive=axes-across-hidden}
Allene and its two hidden axes. They run through the middle carbon atom and halfway between the planes of the two ends.
:::

::: example ex:knd-allene (Allene and its eight moves)
*Given.* $\ce{H2C=C=CH2}$, with the two ends crosswise.

*Find.* The box and all moves.

*The six questions.* A line? No, the hydrogen atoms are outside. A cube? No axis has an order of 3 or more. The main axis is the line of the carbon atoms, with order 2. Axes across? Yes, two, at 45° and 135°. A mirror across? No: it would put the upper hydrogen atoms straight over their old places, where the lower end has none. A mirror along? Yes. The box is $\mathrm{D_{2d}}$.

*The moves.* $E$; the half turn $C_2$ about the main axis; two half turns across; two mirrors, each with one $\ce{CH2}$ group in it; and two improper turns $S_4$, by 90° and by 270°, about the main axis.

*Result.* $1 + 1 + 2 + 2 + 2 = 8$ moves, twice as many as water has.

*Check.* A hydrogen atom can go to 4 places. Two moves leave it where it is, $E$ and one mirror. And $4 \times 2 = 8$.
:::

There is a trick that shows such axes on paper. Draw the molecule *as it looks along the main axis*. Use filled dots for atoms at the front and open rings for atoms at the back. An axis across is then a line that carries each dot onto a ring of the same kind.

::: figure fig:knd-look-along {fig=f7-02-look-along-the-axis width=1}
Allene and ethane, seen along the main axis. Filled dots are hydrogen atoms at the front, rings are those at the back. The dashed lines are the axes across. Each lies halfway between a dot and a ring.
:::

This gives a rule for the eye. Look for the line *halfway between one atom at the front and one at the back*. If the molecule has axes across at all, one of them is there.

## Ethane in three positions {#sec:knd-ethane}

Ethane, $\ce{C2H6}$, has two $\ce{CH3}$ groups on one C-C bond. The bond allows them to turn against each other. We look along it and ask how far the back group is turned against the front group. At 0° each back hydrogen atom hides behind a front one. This position is called *eclipsed*. At 60° each back atom stands in the middle of a gap, and this one is called *staggered* (@sec:dep-staggered). After 120° everything is as at 0°.

::: figure fig:knd-ethane-turned {fig=f7-02-ethane-turned-by-degrees width=1 interactive=ethane-turned-by-degrees}
Ethane with the back group turned by 0°, by 30° and by 60°. The three axes across are there in all three. Mirrors exist only at the two ends.
:::

::: example ex:knd-ethane-three-ways (Ethane in three positions)
*Given.* Two equal $\ce{CH3}$ groups on one line, turned against each other by 0°, 30° or 60°.

*Find.* The three boxes.

*Main axis.* The C-C line has order 3 in each position, and it is the only such axis.

*Axes across.* A hydrogen atom at the front stands at some angle, and its nearest neighbour at the back stands 0°, 30° or 60° further. Halfway between them there is an axis across, at 0°, 15° or 30° from the front atom. This works for *every* angle. By the rule there are three. So the capital letter is always D, and the turns are always the same number: $1 + 2 + 3 = 6$.

*Mirrors.* At 0° the plane across the middle of the bond is a mirror, and the box is $\mathrm{D_{3h}}$ with 12 moves, the box of $\ce{BF3}$. At 60° this plane is no mirror. But three planes contain the main axis, each through one hydrogen atom at the front and one at the back, on opposite sides. The box is $\mathrm{D_{3d}}$, also with 12 moves. At 30° there is no mirror at all, and the box is $\mathrm{D_3}$ with 6 moves.

*Result.* $\mathrm{D_{3h}}$, $\mathrm{D_3}$ and $\mathrm{D_{3d}}$, with 12, 6 and 12 moves.

*Check.* A hydrogen atom can go to all 6 places in each position. At 30° only $E$ leaves it where it is, so $6 \times 1 = 6$. At 0° and at 60° one mirror leaves it, too, so $6 \times 2 = 12$.
:::

Turn the slider from 0° to 60° and think of the list as you go. At 1° six of the twelve moves are gone at once. They do not fade. At 60° six moves come back, but not the same ones: the first list has a mirror across, and the last has a centre.

Which box is *the* box of ethane? A free molecule at rest is staggered, so tables say $\mathrm{D_{3d}}$. Whoever gives a box for a molecule that can turn inside must say in which position it is.

## The letters h and d {#sec:knd-names}

Two prisms show the difference better than molecules do. Put a paper triangle on the table and a second one some way over it, with corners over corners. You have the shape of eclipsed ethane, and the plane halfway between them is a mirror: $\mathrm{D_{3h}}$. Now turn the upper triangle by 60°, so that each corner stands over the middle of an edge. The mirror across is gone, and the mirrors along are still there: $\mathrm{D_{3d}}$.

::: figure fig:knd-n-h-or-n-d {fig=f7-02-n-h-or-n-d width=1}
A straight pair and a turned pair, for three and for four corners. The straight pair has a mirror across. In the turned pair the mirrors stand halfway between two axes across.
:::

In a box $\mathrm{D}_{n\mathrm d}$ each mirror along stands halfway between two axes across, and this is what the d says. In a box $\mathrm{D}_{n\mathrm h}$ the axes across lie *in* the mirrors along. So question 5 comes before question 6. Every $\mathrm{D}_{n\mathrm h}$ has mirrors along, too, and whoever asks for them first will write a d in the wrong place.

::: proposition prop:knd-what-the-name-says (What a name says) {lean="none: the numbers follow from the counting in this chapter"}
- The capital letter: C for a main axis with nothing across, D for a main axis with half-turn axes across, S for an improper axis and no mirror.
- The number: the order of the main axis.
- The small letter: h for a mirror across the main axis, v for mirrors along it, d for mirrors along it that stand between the axes across, and no letter for no mirror.

| Box | Number of moves | | Box | Number of moves |
|---|---|---|---|---|
| $\mathrm{C_1}$ | 1 | | $\mathrm{D}_n$ | $2n$ |
| $\mathrm{C_s}$, $\mathrm{C_i}$ | 2 | | $\mathrm{D}_{n\mathrm h}$ | $4n$ |
| $\mathrm{C}_n$ | $n$ | | $\mathrm{D}_{n\mathrm d}$ | $4n$ |
| $\mathrm{C}_{n\mathrm v}$, $\mathrm{C}_{n\mathrm h}$ | $2n$ | | $\mathrm{T_d}$ | 24 |
| $\mathrm{S}_{2n}$ | $2n$ | | $\mathrm{O_h}$, $\mathrm{I_h}$ | 48, 120 |
:::

The table is worth a look for its pattern. An axis gives $n$. Axes across double it. A mirror doubles it once more, and nothing more can be had around one main axis. So a name tells you how many moves you must find. If you have written $\mathrm{D_{4h}}$ and your list has 12 lines, go back: 4 moves are missing.

::: pitfall
The number in $\mathrm{S_4}$ or $\mathrm{S_6}$ is already the order of the improper axis, and it is also the number of moves. The number in $\mathrm{D_{2d}}$ is that of the main turn. Allene has an $S_4$, but nobody calls its box "$\mathrm{D_{4d}}$".
:::

::: figure fig:knd-check-across {fig=f7-02-check-axes-across width=1 interactive=check-axes-across}
For the check: xenon tetrafluoride and staggered ethane. How many axes stand across the main axis?
:::

::: check chk:axes-across
1. How many half-turn axes stand across the main axis in each molecule of @fig:knd-check-across? Where do they run?
2. Name the box of $\ce{XeF4}$ and give the number of moves before you list them.
3. Benzene has the box $\mathrm{D_{6h}}$. How many axes stand across? Into which two sorts do they fall?
4. You turn the back group of ethane by 100°. What is the box?
:::
