---
title: Exercises
---

A turn goes against the clock when its axis points at you. In each sum over a table, count the moves and not the classes.

## First steps

::: exercise exr:chr-c2h-boxes {level=1 kind=computation}
Two boxes of this table of $\mathrm{C_{2h}}$ are empty.

| | $E$ | $C_2$ | $i$ | $\sigma_\mathrm{h}$ |
| ---- | ---- | ---- | ---- | ---- |
| $\mathrm{A_g}$ | 1 | 1 | 1 | 1 |
| $\mathrm{B_g}$ | 1 | −1 | ? | −1 |
| $\mathrm{A_u}$ | 1 | ? | −1 | −1 |
| $\mathrm{B_u}$ | 1 | −1 | −1 | 1 |

(a) Fill them with the rule that a row of signs multiplies as the moves do. Which product of moves do you use?

(b) Fill them again with right angles only.

(c) Can you also read them from the names of the rows?
:::

::: exercise exr:chr-g-and-u {level=1 kind=context}
The small letters g and u are found in some tables and not in others.

(a) Which of these molecules have g and u in their tables: water, trans-1,2-dichloroethene, methane, benzene, ammonia, xenon tetrafluoride, carbon dioxide?

(b) In a molecule with a centre, are the arrows $x$, $y$ and $z$ in g rows or in u rows? Does this depend on the molecule?

(c) And the turns $R_x$, $R_y$ and $R_z$?

(d) Put numbers on the two chlorine atoms of trans-1,2-dichloroethene: first 1 and 1, then 1 and −1. To which rows of @ex:chr-c2h-from-c2 do the two patterns belong?
:::

::: figure fig:chr-card {fig=f7-06-problem-table-of-a-card width=1}
For the problem: a card with four fields, its four moves in the plane of the drawing, and five patterns.
:::

::: exercise exr:chr-card-of-four {level=1 kind=data views=true}
A rectangle has four equal fields (@fig:chr-card). Its drawing has four moves: $E$, the half turn $C_2$ about the middle, the mirror $m_1$ with an upright line, and the mirror $m_2$ with a flat line.

(a) For the patterns A, B, C and D, write the four signs. Compare with the table of water.

(b) Pattern F has a single plus in the upper left field and three zeros. Which number does each move give? What is the mean of F over the four moves?

(c) Show with a drawing that F is one quarter of A + B + C + D.

(d) The card is painted on glass. Draw the patterns B, C and D as a friend sees them who stands *behind* the glass. Which of them have changed, and by which number?
:::

::: exercise exr:chr-say-before {level=1 kind=context views=true}
*Say it before you see it.* Think of a mirror that hangs on a wall, as in a bathroom, and of your finger in front of it. For each question write your answer first. If you pass such a mirror later, you can look.

(a) The finger stirs the air: flat circles, *with* the clock as you see them from above. Which way round does the finger in the mirror go, seen from above?

(b) Now the finger draws upright circles in the air, as flat as the glass of the mirror and close to it, again with the clock as you see them. Which way does the image go?

(c) The finger points straight up, and then straight at the mirror. What does the image do in each case?

(d) Fill a small table with 1 and −1: an arrow and a wheel on the same axis, for a mirror that holds the axis and for a mirror across the axis.

(e) Draw case (a) twice: from above, with the finger, the mirror and the image, and from the side.
:::

## With more thought

::: exercise exr:chr-c2-and-ci {level=2 kind=derivation}
The group $\mathrm{C_2}$ has $E$ and a half turn. The group $\mathrm{C_i}$ has $E$ and the inversion, and $\mathrm{C_s}$ has $E$ and a mirror.

(a) Call the second move $M$. What is $M$ done twice? Which numbers can stand for $M$ in a row with one direction?

(b) Write the three tables, with the names of the rows.

(c) Can there be a row with two directions? Show it without the rule of the squares: take any arrow $\mathbf{v}$, and look at $\mathbf{v} + \mathsf{D}(M)\mathbf{v}$ and $\mathbf{v} - \mathsf{D}(M)\mathbf{v}$.

(d) Where do $x$, $y$ and $z$ stand in the three tables, with the axis and the mirror as usual?
:::

::: exercise exr:chr-d2h-right-angles {level=2 kind=computation}
Use the table of $\mathrm{D_{2h}}$ in @fig:chr-d2h.

(a) Show that $\mathrm{B_{1u}}$ and $\mathrm{B_{2u}}$ stand at a right angle.

(b) Multiply the two rows box by box. Which row do you get?

(c) Show without a sum of eight numbers that each g row stands at a right angle to each u row.

(d) In a printed table the last number of $\mathrm{B_{3u}}$ is 1 in place of −1. Which of the tests of @sec:chr-right-angles find this misprint, and which one does not?
:::

::: exercise exr:chr-first-numbers {level=2 kind=derivation}
The first column of a table holds whole numbers. There are as many as classes, one of them is 1, and their squares add up to the number of moves.

(a) A group has 8 moves in 5 classes. Find the first column.

(b) The same for 12 moves in 6 classes.

(c) The same for 24 moves in 5 classes. Show that there is only one solution. Which molecule of this volume has it?

(d) Somebody has found a group with 6 moves in 4 classes. Show that he has made a mistake.
:::

::: exercise exr:chr-mean-test {level=2 kind=computation}
Somebody has computed sums of the diagonal for four sets, class by class. For ammonia the classes are $E$, $2C_3$, $3\sigma_\mathrm{v}$, and for water $E$, $C_2$, $\sigma(xz)$, $\sigma(yz)$.

| Set | Group | Sums |
| ---- | ------ | ---------- |
| K | ammonia | 12, 0, 2 |
| L | ammonia | 5, 2, 1 |
| M | ammonia | 3, 1, 0 |
| N | water | 9, −1, 1, 3 |

(a) Compute the mean over all moves for each set.

(b) One of the four cannot be right. Which one, and how do you know?

(c) What does the mean count? For the set K, which belongs to the arrows on the four atoms of ammonia, name one pattern that is counted.

(d) What would you have found for K if you had forgotten the sizes of the classes?
:::

::: exercise exr:chr-thirty-six {level=2 kind=computation}
Take the six lists of @ex:chr-all-thirty-six.

(a) Write the lists "12" and "21" from the matrices in @fig:mtx-ammonia-six. Show that they stand at a right angle, and find their squared lengths.

(b) Add the lists "11" and "22", number by number. Which list do you get? What is its squared length, and why is it 6 without a new sum?

(c) Now take "11" minus "22". Show that this list stands at a right angle to the lists of all three rows of the table of ammonia.

(d) The table of ammonia has three rows. The lists of six numbers need six arrows. What distinguishes the lists that you can build from the rows of the table?
:::

::: exercise exr:chr-other-book {level=2 kind=data}
In an old book you find this table of $\mathrm{C_{4v}}$. The rows have Greek names, and one number is a misprint.

| | $E$ | $2C_4$ | $C_2$ | $2\sigma_\mathrm{v}$ | $2\sigma_\mathrm{d}$ |
| ---- | ---- | ---- | ---- | ---- | ---- |
| $\Gamma_1$ | 1 | 1 | 1 | 1 | 1 |
| $\Gamma_2$ | 1 | 1 | 1 | −1 | −1 |
| $\Gamma_3$ | 1 | −1 | 1 | 1 | −1 |
| $\Gamma_4$ | 1 | −1 | 1 | −1 | 1 |
| $\Gamma_5$ | 2 | 0 | 2 | 0 | 0 |

(a) Find the misprint and correct it. Which sum showed it to you?

(b) Give the five rows their usual names.

(c) In which rows are the arrows $x$, $y$ and $z$?

(d) A second book exchanges the names $\sigma_\mathrm{v}$ and $\sigma_\mathrm{d}$. Which of your names in (b) change there?
:::

::: exercise exr:chr-oh-sums {level=2 kind=estimation}
You want to check the table of the octahedron by hand. It has ten rows and ten columns.

(a) How many sums do you need, with the squared lengths? How many products of three numbers are in them?

(b) Compare with the table of ammonia. You need two or three seconds for a product. How long do you sit over each of the two tables?

(c) The group has a centre, so its table consists of a small table with five rows and one more sign. How many products do you need if you use this?

(d) What does such a check find, and what can it not tell you?
:::

::: exercise exr:chr-xef4-names {level=2 kind=data}
Xenon tetrafluoride is a flat square with xenon in the middle. A database lists its vibrations, with their rows and wavenumbers [@cccbdbxef42022]:

| Row | Wavenumber in $\mathrm{cm^{-1}}$ | Note in the list |
| ------ | ---------- | ---------- |
| $\mathrm{A_{1g}}$ | 554 | |
| $\mathrm{A_{2u}}$ | 291 | |
| $\mathrm{B_{1g}}$ | 524 | the name was $\mathrm{B_{2g}}$ |
| $\mathrm{B_{2g}}$ | 218 | the name was $\mathrm{B_{1g}}$ |
| $\mathrm{B_{2u}}$ | 216 | the name was $\mathrm{B_{1u}}$ |
| $\mathrm{E_u}$ | 586 | |
| $\mathrm{E_u}$ | 161 | |

(a) Five atoms have 15 arrows. Six of them belong to travel and to turning. Do the rows of the list account for all others?

(b) At 524 two fluorine atoms that stand opposite go outward, while the two others go inward. Give each atom a plus or a minus. What does a half turn about a line through two fluorine atoms do to this pattern? And a half turn about a line between them?

(c) The row $\mathrm{B_{1g}}$ has 1 for $C_2'$ and −1 for $C_2''$. Where does the axis $C_2'$ lie in the new names, and where did it lie in the old ones?

(d) Why did the names of the other four not change?
:::

## Harder

::: exercise exr:chr-c3-needs-pairs {level=3 kind=derivation}
The group $\mathrm{C_3}$ has the moves $E$, $C_3$ and $C_3^2$. The order never counts in it.

(a) How many classes has it? What does the rule of the squares say about its first column?

(b) A row with one direction has one number $n$ for $C_3$. Which equation must $n$ satisfy? Which real numbers can do it?

(c) So the rule asks for three rows, and with real numbers there is one. Show that the pair $x$, $y$ cannot be cut with real arrows. What are its characters, and what is its squared length?

(d) If you know complex numbers: find the two missing rows. For right angles, one of the two factors in each product must be taken as its conjugate. Show that the two rows together give the characters of the pair.
:::

::: exercise exr:chr-order-never-counts {level=3 kind=derivation}
In a group the order of two moves never counts.

(a) Show that each move is a class of its own.

(b) What follows for the number of rows and for the first column?

(c) Now the other way round. A table has only the number 1 in its first column. Show that the order never counts in this group.

(d) The rules that you used in (b) and (c) are only stated in this chapter. For water and for the brick, show without them that each set of matrices can be cut into pieces of one direction. In these groups each move done twice is $E$.
:::

::: exercise exr:chr-wheel-in-d3h {level=3 kind=computation}
Boron trifluoride, $\ce{BF3}$, is flat and has the group $\mathrm{D_{3h}}$ with the classes $E$, $2C_3$, $3C_2$, $\sigma_\mathrm{h}$, $2S_3$, $3\sigma_\mathrm{v}$. The axis $z$ stands at a right angle to the molecule.

(a) Find the six numbers of the arrow $z$ and those of the turn $R_z$.

(b) Give both rows their names.

(c) Find the characters of the pair $x$, $y$ and of the pair $R_x$, $R_y$. Which one has one prime, and which one has two?

(d) In ammonia $x$, $y$ and $R_x$, $R_y$ share one row. In boron trifluoride they do not. Which move makes the difference?
:::
