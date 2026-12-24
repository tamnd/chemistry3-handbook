---
title: Exercises
---

Keep the triangle of @lab:mtb-triangle-table beside you. In all problems $QR$ means: first $R$, then $Q$. The column of a table is done first.

## First steps

::: exercise exr:mtb-water-table {level=1 kind=computation}
Water has $E$, a half turn $C_2$ about the $z$ axis, and two upright mirrors. The mirror $\sigma$ stands in the plane of $x$ and $z$, and the mirror $\sigma'$ in the plane of $y$ and $z$.

(a) What does each move do to a point $(x, y, z)$?

(b) Fill the sixteen boxes.

(c) Give each move of the mattress a partner among the moves of water, so that the two tables agree. In how many ways can you do this?
:::

::: exercise exr:mtb-way-back-s4 {level=1 kind=computation}
Take the improper turn $S_4$ of methane: a quarter turn and a mirror across the axis.

(a) Which move is $S_4$ done twice, three times, four times?

(b) What is its order, and what is its way back?

(c) A friend says: "The way back of a mirror is the mirror, and the way back of $C_4$ is $C_4^3$. So the way back of $S_4$ is $C_4^3$." Where is the mistake?
:::

::: exercise exr:mtb-one-sided-mattress {level=1 kind=context}
Many mattresses have a soft side for the sleeper and a hard side for the bed. Only the soft side may be up.

(a) Which of the four moves are left?

(b) Write their table. Is this a subgroup of the four?

(c) Is there now one move that you can repeat for ever and that shows all positions?

(d) A shop advises: "Turn it by a quarter each season." The mattress is 90 cm wide and 200 cm long. What do you say?
:::

::: exercise exr:mtb-say-it-before {level=1 kind=context views=true}
*Say it before you turn it.* A box of tea has a square bottom and is taller than it is wide. It stands in front of you, and you put a small sticker on its upper corner at the front on the right.

The move $R$ is a quarter turn about the upright axis, against the clock when you look from above. The move $Q$ is a half turn about the axis that points from the middle of the box at you.

(a) First $R$, then $Q$. Say where the sticker is after each step: front or back, left or right, up or down. Only then take a box and do it.

(b) Now first $Q$, then $R$.

(c) Draw the box at the start and at the end of (a), once from the front and once from above. Draw the sticker as a dot when you see it and as an empty ring when it is hidden.

(d) What is the order of $QR$?
:::

::: exercise exr:mtb-find-the-error {level=1 kind=data}
Somebody filled this table for a molecule with six moves and gave them letters. One box is wrong.

| | E | P | Q | X | Y | Z |
| --- | --- | --- | --- | --- | --- | --- |
| **E** | E | P | Q | X | Y | Z |
| **P** | P | Q | E | Z | X | Y |
| **Q** | Q | E | P | Y | Z | X |
| **X** | X | Y | Z | E | P | Q |
| **Y** | Y | X | X | Q | E | P |
| **Z** | Z | X | Y | P | Q | E |

(a) Find the wrong box without knowing the molecule. What should it hold?

(b) Give the order of each move.

(c) In how many boxes does the order not count, after the repair? How many classes does this make?
:::

## With more thought

::: exercise exr:mtb-three-empty {level=2 kind=derivation}
A group has four moves, $E$, $A$, $B$ and $C$.

(a) You know only that $AA = B$. Fill the table. Use "each move once" and nothing else.

(b) Now you know that $A$, $B$ and $C$ are all their own way back. Fill the table again.

(c) Why are these two the only tables with four moves, up to the names? Use what you know about the order of a move.
:::

::: exercise exr:mtb-d3-and-c3v {level=2 kind=derivation}
In the lab you did a mirror by turning the card over. In space this is another move: a half turn about a line that lies in the table.

(a) Look at the letters on the places 1, 2, 3. Why do the three half turns and the two turns with $E$ give the same table as ammonia?

(b) Which classes do these six moves have?

(c) Where do the two groups differ, if not in the table? Look at the dot in the middle of the front.

(d) Boron trifluoride has these six moves and the six of ammonia as well. How many different moves are this, and which ones are still missing from its twelve?
:::

::: exercise exr:mtb-square-card {level=2 kind=derivation views=true}
A square card lies on the table. As a flat drawing it has eight moves: four turns and four mirrors. Two mirror lines go through corners, and two go through the middles of sides.

(a) Draw the square from above with its four lines. To which line does a quarter turn carry each of them? And a mirror?

(b) Show that a mirror through corners and a mirror through sides are never in one class.

(c) Find all classes. Check that each size divides 8.

(d) You do the mirror through two corners by turning the card over. Hold it at the height of your eyes and at arm's length, because its corners pass in front of your face. Draw what you see from the front before, in the middle of the motion and after it. Compare with the mirror through the middles of the sides.

(e) You have filled only the columns of $C_4$ and of one mirror. How do you find each other column without the card?
:::

::: exercise exr:mtb-boxes-of-sf6 {level=2 kind=estimation}
Sulfur hexafluoride has 48 moves.

(a) How many boxes has its table? How long do you need if you fill two boxes in a minute?

(b) Somebody has filled the column of $R$ and the column of $S$. Show how to read the column of $RS$ from these two.

(c) There are two moves of this molecule, an $S_6$ and a $C_4$, that make all 48. How many boxes must you fill by hand? Which part of the table is this, and how long does it take?

(d) Why can a single column never be enough?
:::

::: exercise exr:mtb-three-moves-make-methane {level=2 kind=data}
The hydrogen atoms of methane have the numbers 1, 2, 3, 4 on their places. A mirror that contains two of them exchanges the other two. Take these three mirrors:

| Mirror | It exchanges | It holds |
| ------ | ------------ | -------- |
| $\sigma_a$ | 2 and 3 | 1 and 4 |
| $\sigma_b$ | 3 and 4 | 1 and 2 |
| $\sigma_c$ | 1 and 4 | 2 and 3 |

(a) First $\sigma_b$, then $\sigma_a$: where does each atom go? Which kind of move is it?

(b) Do $\sigma_c$ after these two. Which kind of move is this?

(c) Conclude from the orders of these two moves that the three mirrors make at least 12 moves. Then use @fig:mtb-tree-methane to show that they make all 24.

(d) Take the mirrors that exchange 1 and 2, 2 and 3, and 1 and 3. How many moves do these make? What do they all hold in place?
:::

::: exercise exr:mtb-four-cups {level=2 kind=context}
Four paper cups stand in a row, and each stands upright or upside down. In one step you must take two neighbours and turn both over.

(a) There are three steps: $A$ for the cups 1 and 2, $B$ for 2 and 3, $C$ for 3 and 4. What is the order of each? Do they change places with each other?

(b) How many different moves can you make from them, with $E$?

(c) At the start only cup 4 is upside down. Can you bring all cups upright? Give a reason that needs no trying.

(d) A new step is allowed: turn over the cups 1, 2 and 3 together. How many moves do you have now? Use @der:mtb-lagrange and not a list.
:::

::: figure fig:mtb-dancers {fig=f7-04-problem-dancers width=1}
For the problem: four dancers on four places, seen from above, and two figures of the dance.
:::

::: exercise exr:mtb-dancers {level=2 kind=context}
Four dancers stand on the corners of a square. The dance has two figures (@fig:mtb-dancers). In *ring* each dancer goes on by one place against the clock. In *cross* the dancers on the places 1 and 3 change places through the middle, and the other two wait.

(a) What are the orders of ring and of cross?

(b) In how many ways can four dancers stand on four places? How many of them can be reached with ring and cross?

(c) Is "the dancers on 2 and 4 change places" among the moves that you can make? Write it with ring and cross.

(d) The teacher adds a third figure: the dancers on the places 1 and 2 change. How many ways can now be reached?
:::

## Harder

::: exercise exr:mtb-own-way-back {level=3 kind=derivation}
In a group each move is its own way back: $RR = E$ for each $R$.

(a) Show that in this group no pair has an order that counts.

(b) Show that the number of moves is 1, 2, or can be divided by 4.

(c) Which molecules or things in this chapter have such a group? Is the reverse of (a) true: if no order counts, is each move its own way back?
:::

::: exercise exr:mtb-two-groups-of-eight {level=3 kind=data}
Two things have eight moves each. Somebody says: "Then they have the same table, up to the names."

(a) Find two things with eight moves whose tables differ, and prove that they differ with one number for each.

(b) Find a third thing with eight moves whose table differs from both.

(c) Which of the three have a table that does not change when you fold it?
:::

::: exercise exr:mtb-classes-do-not-overlap {level=3 kind=derivation}
A class was defined by "$S = QRQ^{-1}$ for some move $Q$ of the group". Prove that the classes share out the group: each move is in exactly one class.

(a) Show that each move belongs together with itself.

(b) Show: if $S$ belongs together with $R$, then $R$ belongs together with $S$.

(c) Show: if $S$ belongs together with $R$, and $T$ with $S$, then $T$ belongs together with $R$.

(d) Conclude that two classes that share one move are equal. Where in your proof did you use that the group is closed, and where that each move has its way back?
:::
