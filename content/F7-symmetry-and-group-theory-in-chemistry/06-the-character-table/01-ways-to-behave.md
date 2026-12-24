---
title: Ways to behave
---

A drum, a swing and a cloud have nothing to do with each other. Think of each of them in front of a mirror, and ask only one question: *what does it look like now, compared with before?* A round drum looks the same. A swing that was at the left is at the right. A cloud that is dark at the lower left and light everywhere else is dark at the lower right. That is neither the same nor the opposite, but something else. The question is so poor that three things of different kinds can give the same answer. That is what makes it useful.

::: figure fig:chr-ways {fig=f7-06-ways-to-behave width=1}
Three things in one mirror, and three ways to answer: "I am as before", "I am the opposite", and "I have become something else". For the third answer you need a partner.
:::

## Three things that sit in ammonia {#sec:chr-three-things}

Stand the molecule up, with the nitrogen atom over the three hydrogen atoms and the axis $z$ upright. Put three things into it.

*An arrow on the axis.* It points from the hydrogen atoms toward the nitrogen atom. Turn the molecule by 120°: the arrow stands as before. Mirror it: the mirror holds the axis, and the arrow lies in it. As before. Each of the six moves gives the arrow the number 1.

*A small wheel on the axis.* It lies flat and turns against the clock when you look from above. A turn of the molecule carries the wheel round, and it still turns against the clock. So the turns give the number 1. And the mirror?

::: figure fig:chr-wheel {fig=f7-06-wheel-in-a-mirror width=1}
Think of a clock that lies on a table, with an upright mirror behind it. In the mirror the hands run backward. If the mirror lies under the clock, or if the clock looks into the mirror, the sense of the turn does not change in the room.
:::

You can see it with a finger in the air. Stir a cup that is not there, in front of the mirror on the wall of a bathroom. In the mirror another finger stirs the other way round. So each of the three mirrors of ammonia gives the wheel the number −1. The wheel is never at rest and never leaves its place. It knows two answers only.

*A pair of arrows across.* These are $x$ and $y$ from Chapter 5. A turn by 120° makes a mixture of both from each of them. So the pair has no number for a single arrow. It has a square of four numbers, and you know its sums of the diagonal: 2, −1 and 0.

::: figure fig:chr-three {fig=f7-06-arrow-wheel-and-pair width=1 interactive=arrow-wheel-and-pair}
The arrow, the wheel and the pair in ammonia, after a move. The faint lines show how they stood before.
:::

::: pitfall pit:chr-wheel (A turn is not an arrow)
Books draw a turn as an arrow along the axis, with the rule of the right hand. This is a drawing. A mirror that holds the axis leaves a real arrow on the axis as it is, but it reverses the turn. So $z$ and a turn about $z$ belong to different rows. Books write $R_z$ for the turn about $z$, and $R_x$ and $R_y$ for the two others.

If you do not trust your eye: for a turn of the molecule, the wheel does what the arrow does. For a mirror, the inversion and an improper turn it does what the arrow does, times −1. This is the sign of the volume from @sec:mtx-hand.
:::

## A row {#sec:chr-row}

Put the numbers of the three things under each other, and you have three rows.

::: figure fig:chr-numbers {fig=f7-06-numbers-of-the-three width=0.85}
Three rows, won by looking. For the pair the sum of the diagonal stands in each box.
:::

In Chapter 5 you took a set of matrices for three atoms and turned your directions until it fell apart into two smaller ones. The smaller ones could not be cut any further. Sets of this last kind are the small change of the whole subject: everything else is made of them. They need a name.

::: definition def:chr-row (Row) {lean="none: a definition, with nothing to prove"}
A set of matrices for the moves of a group is an **irreducible representation** if no choice of directions makes it fall apart into blocks. In this book we call it a *row*, because its sums of the diagonal, one for each class, are printed as one row. Two such sets that differ only in the choice of directions are the same row.
:::

The long name says the same in Latin: a representation that cannot be led back to smaller ones. You will meet it in each book and on many web pages. "Row" is shorter, and it tells you where to look.

A set with one number for each move cannot be cut, because there is nothing to cut. So the arrow and the wheel each give a row. For the pair you have looked for a cut yourself, in @fig:mtx-cut, and there was none.

::: definition def:chr-table (Character table) {lean="none: a definition, with nothing to prove"}
The **character table** of a group has a line for each of its rows and a column for each class of moves. In each box stands the character, which is the sum of the diagonal, of this row for a move of this class.
:::

A column therefore says: "you do *this* with the molecule". A row says: "you are *this kind* of thing". The number says what happens then. 1 means "as before", and −1 means "the opposite". In a row with two directions, 2 means that both are as before, 0 that they balance out, and −1 that together they are half turned round.

## It is not about ammonia {#sec:chr-not-ammonia}

Look at the three rows again. Which of the nine numbers has something to do with nitrogen? None. We used the six moves and nothing else. The same table holds for each thing that has the same six moves: for chloroform, for phosphorus trichloride, for a stool with three equal legs. And it holds for whatever you put into the shape: a push, a sound, a swing of the legs, an orbital. A sound that fills a room with three equal corners must take one of the three rows, or be a mixture of them.

::: misconception mis:chr-own-table (Each molecule has its own table)
**The idea:** "This is the table of ammonia. Now I need the table of chloroform."

**What is true:** A table belongs to a *group* of moves. All molecules in the box $\mathrm{C_{3v}}$ share one (@sec:chr-not-ammonia). There are thousands of molecules and only a few dozen boxes, and this is why the tables fit on some pages at the end of a book.

We know of no study that counted this slip. It is easy to make, because each chapter shows its table next to one molecule.
:::

::: figure fig:chr-error-own {fig=f7-06-error-table-is-about-the-molecule width=1}
Three things and one table. What they share is the six moves.
:::

::: figure fig:chr-give {fig=f7-06-check-give-the-number width=0.85}
For the check: a pattern of plus and minus signs on a triangle, and a mirror.
:::

::: check chk:chr-ways
1. In @fig:chr-give the mirror acts on the pattern. Which number does it give: 1, −1, or none of the two?
2. A turn by 120° acts on the same pattern. Which number does it give? Which of the three rows is this?
3. A wheel stands on edge, with its axis along $x$, in front of an upright mirror that holds the axis $x$. Does its image turn the same way or the other way?
4. Somebody says: "The row 2, −1, 0 means that a mirror destroys the pair, because the number is zero." What does the zero mean?
:::
