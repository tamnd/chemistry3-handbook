---
title: Reading a printed table
---

You can make a table. In daily work you will look it up, because the large ones take an hour, and somebody has made them already. A printed table has more on it than your nine numbers. In this section you learn to read the rest: the names of the rows, and the columns at the right side.

## The names of the rows {#sec:chr-names}

The names look like a secret code, $\mathrm{B_{2u}}$ or $\mathrm{A_1''}$. Each sign answers one question, and you can read them from left to right.

::: figure fig:chr-names {fig=f7-06-names-of-rows width=1}
One name, taken apart. The letter comes first, then the small number, then g or u, or one or two primes.
:::

::: proposition prop:chr-names (How rows are named) {lean="none: a rule for names, with nothing to prove"}
- *The letter* says how many directions the row has. $\mathrm A$ and $\mathrm B$ have one, $\mathrm E$ has two, and $\mathrm T$ has three (some books write $\mathrm F$). $\mathrm A$ has 1 for a step about the main axis, and $\mathrm B$ has −1.
- *A small 1 or 2* is a second sign. In rows with one direction 1 says "stays" and 2 says "turns round", for a half turn across the main axis. If there is none, a mirror that holds the axis is asked.
- *g or u* is the answer to the centre $i$: g for +, u for −.
- *One prime or two* is the answer to the mirror $\sigma_\mathrm{h}$: one for +, two for −. Primes are used when there is no centre.
:::

This is a custom and no law of nature. For most tables it leaves no doubt. For $\mathrm E$ and $\mathrm T$ the small numbers are only a counter: the recommendation of IUPAC says itself that the use of 1 or 2 for the rows with three directions is arbitrary [@schutte1997]. The first row, the row of ones, always has the plainest name of its table: $\mathrm{A_1}$, $\mathrm{A_g}$, $\mathrm{A_{1g}}$ or $\mathrm{A_1'}$.

::: figure fig:chr-g-and-u {fig=f7-06-g-and-u width=1 interactive=g-and-u}
Two patterns on a flat molecule with a centre. Go from an atom through the centre to the other side. In the g pattern you find the same sign, in the u pattern the opposite one.
:::

## The columns at the right {#sec:chr-right-columns}

::: figure fig:chr-printed {fig=f7-06-columns-of-a-printed-table width=1}
The table of ammonia as a book prints it, with its five parts.
:::

At the upper left stands the name of the group. Then come the classes with their sizes, the names of the rows, and the numbers. At the right there are two more columns. They do not belong to the table itself. They tell you who lives in which row, for the things that chemists ask about most.

*The first one has $x$, $y$, $z$ and $R_x$, $R_y$, $R_z$.* You have placed $z$ and $R_z$ yourself. Brackets say that two things mix: $(x, y)$ means that you may not take $x$ out of its pair.

*The second one has squares and products*, such as $z^2$ and $xy$. They stand for clouds of this shape, and for the way in which a molecule scatters light. Ask them as you ask an arrow: where does the move carry you?

::: figure fig:chr-squares {fig=f7-06-squares-in-a-table width=1}
The sum $x^2 + y^2$ is the square of the distance from the axis: a ring, and each move leaves it as it is. The patterns $x^2 - y^2$ and $xy$ have four fields each, and a turn mixes them.
:::

The sum $x^2 + y^2$ is the square of the distance from the axis. No move of ammonia changes this distance. So it belongs to $\mathrm{A_1}$, together with $z^2$. The pattern of $x^2 - y^2$ has two plus fields and two minus fields. Turn it by 45°, and you get the pattern of $xy$. So a turn of the molecule by 45° does to this pair what a turn by 90° does to two arrows: the angle is doubled. Turn by 120°, and the pair turns by 240°. Its sum of the diagonal is $2\cos 240° = -1$. A mirror leaves one and reverses the other, if you choose the pair well: sum 0. The numbers are 2, −1 and 0. The pair lives in the row $\mathrm{E}$, side by side with the arrows $x$ and $y$.

Two pairs in one row have the same numbers. A push across the axis and such a cloud have nothing else in common. That is enough for them to meet, and in Chapter 9 you will see what comes of it.

## Eight rows {#sec:chr-d2h}

A brick has three half turns, about $x$, $y$ and $z$. It has a centre and three mirrors. With $E$ this makes eight moves, and the group is $\mathrm{D_{2h}}$. Ethene has this shape. No move mixes anything, so there are eight rows of signs.

::: figure fig:chr-d2h {fig=f7-06-d2h-eight-rows width=1}
The table of a brick. The upper left quarter has the three half turns, and the sign of the centre does the rest.
:::

Do not learn it. Read the upper left quarter: $1, 1, 1, 1$ and then three rows with a single plus among the half turns. For $\mathrm{B_1}$ it stands at the turn about $z$, for $\mathrm{B_2}$ at $y$, and for $\mathrm{B_3}$ at $x$. All three axes are equal here, so none of them is "the main axis", and the letter $\mathrm A$ needs 1 for all three. Then add g and u as before.

Our program has made all pairs of this table. There are 28, and each gives zero. The eight lengths give 8. *Checked.*

Ethene lives there with full right. Carbon dioxide does not. A straight molecule has endlessly many turns about its axis, and its own table has endlessly many rows (Chapter 2). Many programs for molecules cannot use endless groups. They put the straight molecule into the brick.

::: figure fig:chr-linear {fig=f7-06-linear-molecule-in-d2h width=1}
Carbon dioxide in the table of a brick. It can bend up and down or to the front and back. The brick gives these two motions two names, and the molecule knows no difference between them.
:::

The bend in the direction $x$ is then printed as $\mathrm{B_{3u}}$, and the bend in the direction $y$ as $\mathrm{B_{2u}}$. For a real brick these are two different motions with different frequencies. For carbon dioxide a turn by 90° carries one into the other, so they must have the same frequency. When a program prints the two names with the same number, this is no accident and no error. The table was too small for the molecule.

## Axes first {#sec:chr-axes-first}

::: example ex:chr-water-in-two-books (One motion, two names)
*The case.* The two O–H bonds of water can stretch in turn: one becomes longer while the other one becomes shorter. One book says that this motion belongs to $\mathrm{B_2}$. Another one says $\mathrm{B_1}$. Which one has the misprint?

*Look at the axes.* In the first book the molecule lies in the plane $yz$. The motion is carried along by the mirror of the molecule and reversed by the mirror across it. The mirror across is $\sigma(xz)$ there, so the numbers are 1, −1, −1, 1. This is $\mathrm{B_2}$.

*The other book* has the molecule in the plane $xz$. Now the mirror of the molecule is $\sigma(xz)$, and the numbers are 1, −1, 1, −1. This is $\mathrm{B_1}$.

*Result.* None of them has a misprint. The molecule does the same in both. The names $\mathrm{B_1}$ and $\mathrm{B_2}$ have changed places, together with $x$ and $y$. The rows $\mathrm{A_1}$ and $\mathrm{A_2}$ are the same in both books, because they do not ask which mirror is which.
:::

::: figure fig:chr-two-books {fig=f7-06-two-books-two-axes width=1}
Water in two books. The molecule is the same, and the names $x$ and $y$ are exchanged. With them two rows change their names.
:::

::: proposition prop:chr-axes-first (Axes before names) {lean="none: a rule for work, with nothing to prove"}
Before you compare the name of a row in two books, compare their axes. For a flat molecule of $\mathrm{C_{2v}}$ or $\mathrm{D_{2h}}$ the recommendation of IUPAC is: the axis $x$ stands at a right angle to the plane of the molecule [@schutte1997].
:::

This book follows the recommendation. Not each book and not each program does. The same thing happens in a square molecule. In xenon tetrafluoride, $\ce{XeF4}$, one drawing puts the half turns $C_2'$ through the fluorine atoms, and another one puts them between. Then $\mathrm{B_{1g}}$ and $\mathrm{B_{2g}}$ change their names. In the database of NIST you can see the traces of it. Beside some vibrations of this molecule stands a note that the name "was" another one before [@cccbdbxef42022].

::: check chk:chr-printed
1. Read the names aloud as sentences: $\mathrm{B_g}$, $\mathrm{A_2''}$, $\mathrm{T_{2g}}$, $\mathrm{E_u}$.
2. Can a table have the rows $\mathrm{A_{1g}}$ and $\mathrm{A_1'}$ at the same time?
3. In a table you find $(R_x, R_y)$ in the row $\mathrm E$. What do the brackets say?
4. A program prints for ethyne, a straight molecule, two bends as $\mathrm{B_{2g}}$ and $\mathrm{B_{3g}}$, both with the same frequency. What do you think?
:::
