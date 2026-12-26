---
title: The table of ammonia by hand
---

Take a sheet of paper and draw an empty table. Over the columns write $E$, $2C_3$ and $3\sigma_\mathrm{v}$. Leave the rows open, because you do not know yet how many there are. Now cover the page of @fig:chr-opening again. You have four tools, and three of them you know already.

## Four tools {#sec:chr-four-tools}

::: example ex:chr-table-of-c3v (The table, row by row)
*Tool 1: ones and signs.* "Nothing changes" is always a possible behavior. So the first row is 1, 1, 1. Then ask for a sign that multiplies as the moves do. The sign of the volume is one: a turn keeps a right hand, a mirror does not. This gives 1, 1, −1. Are there more? In Chapter 4 a turn was a product of two mirrors, and all three mirrors are in one class. So they have the same sign, and two of them make plus. There is no third row of signs.

*Tool 2: ask $x$, $y$ and $z$.* The arrow $z$ gives the row of ones again. The arrows $x$ and $y$ give 2, −1, 0, and this pair cannot be cut (@sec:mtx-cut). A new row.

*Tool 3: a row times a row of signs is again a row.* Multiply 2, −1, 0 by 1, 1, −1, box by box. You get 2, −1, 0. In this table the tool brings nothing new. In larger tables it saves half of the work.

*Tool 4: what is left.* Is a row missing? Here the squares of the first numbers help. They must add up to the number of moves: $1^2 + 1^2 + 2^2 = 6$. The six is full, and the table is complete.
:::

::: figure fig:chr-grow {fig=f7-06-first-row-second-row width=1}
The table grows. The first two rows need only 1 and −1. The question marks are for the row that comes from $x$ and $y$.
:::

::: figure fig:chr-third {fig=f7-06-third-row-from-xy width=1}
The third row from the matrices of Chapter 5: one move of each class, and the sum of its diagonal.
:::

Take the hand away. The nine numbers of the book are yours: 1, 1, 1, then 1, 1, −1, then 2, −1, 0. Chemists call the rows $\mathrm{A_1}$, $\mathrm{A_2}$ and $\mathrm{E}$. The letters are explained in @sec:chr-names. Mind the third one. The *row* $\mathrm{E}$ is upright, and the *move* $E$ is slanted. They have nothing to do with each other, and it is a pity that both have this letter. We write "the row $\mathrm{E}$" and "the move $E$".

Two things in this example were said and not shown: the rule of the squares in tool 4, and that there is no further row. We come to both. First a test, because a table that you have made with your own hands may have a slip in it.

## Right angles, by hand {#sec:chr-right-angles}

Two arrows stand at a right angle when their scalar product is zero. A row of a table is a list of numbers, and so is an arrow. Take the scalar product of two rows, *over the moves*. The classes have 1, 2 and 3 members, so these numbers stand in front.

$$ \mathrm{A_1} \text{ with } \mathrm{A_2}: \quad 1\cdot(1)(1) + 2\cdot(1)(1) + 3\cdot(1)(-1) = 1 + 2 - 3 = 0 $$
$$ \mathrm{A_1} \text{ with } \mathrm{E}: \quad 1\cdot(1)(2) + 2\cdot(1)(-1) + 3\cdot(1)(0) = 2 - 2 + 0 = 0 $$
$$ \mathrm{A_2} \text{ with } \mathrm{E}: \quad 1\cdot(1)(2) + 2\cdot(1)(-1) + 3\cdot(-1)(0) = 2 - 2 + 0 = 0 $$

All three are zero. The rows stand at right angles to each other. Now take each row with itself, and you get the square of its length:

$$ \mathrm{A_1}: \ 1 + 2 + 3 = 6, \qquad \mathrm{A_2}: \ 1 + 2 + 3 = 6, \qquad \mathrm{E}: \ 1\cdot 4 + 2\cdot 1 + 3\cdot 0 = 6 . $$

Each time it is six, the number of moves.

::: figure fig:chr-sums {fig=f7-06-right-angle-sums width=1}
The six sums of the table of ammonia. Do them once with your own pencil.
:::

::: proposition prop:chr-right-angles (Rows stand at right angles) {lean="none: checked here for one table; the proof is on the optional page"}
Take the sum over all moves of the product of two characters. For two different rows it is zero. For a row with itself it is $h$, the number of moves. This holds for the fifteen tables of this volume. A few groups, such as $\mathrm{C_3}$ with nothing but turns, need complex numbers for it (@sec:chr-optional).
:::

*This is checked for the table of ammonia.* A check is no proof for other groups. It would be easy to say "so it is in general" and to go on. We do not say it. The proof is on the optional page, @sec:chr-optional, and that page also says what complex numbers have to do with it. You need the lemma of the mean for it, and nothing in the rest of the volume needs the proof. In the rest of this volume each new table is checked in the same way when we build it.

::: figure fig:chr-arrows {fig=f7-06-rows-as-arrows width=1 interactive=rows-as-arrows}
The three rows as three arrows in space. Each class is an axis. An arrow goes along it by the character times the root of the size of the class, and so the sizes are taken into account. All arrows are $\sqrt6$ long.
:::

What is the test good for? It finds errors. Change one number of the table, for instance the 0 into a 1, and one of the sums is no longer zero. Two errors at once could hide each other, but one cannot. A misprint in a book is caught in half a minute.

## Is a row missing? {#sec:chr-no-more}

Look at @fig:chr-arrows. The space has three axes because ammonia has three classes. Three arrows stand in it at right angles to each other. Where would you put a fourth one, at a right angle to all three? There is no place. So as soon as the rule of the right angles holds, *a table cannot have more rows than classes*.

::: figure fig:chr-no-fourth {fig=f7-06-no-fourth-row width=1}
A corner of a room has three edges at right angles. For a fourth stick there is no direction left.
:::

Can it have fewer? No. A table always has as many rows as columns. This we only state. It is true for each finite group, if complex numbers are allowed in the rows. The proof is in Math 3.0 (math3:A8), and our program has checked it for the fifteen tables of this volume.

The second rule is about the first column. For the move $E$ the sum of the diagonal is the number of directions of the row: 1, 1 and 2 for ammonia.

::: proposition prop:chr-squares-add-to-h (The squares add up to the number of moves) {lean="none: stated; checked for fifteen tables"}
A table has as many rows as classes. The squares of the numbers in its first column add up to $h$. This too holds for the fifteen tables of this volume, and for groups such as $\mathrm{C_3}$ only with complex numbers.
:::

*This is stated and checked, not proved.* It is a strong tool all the same. You know the number of moves and the number of classes, so you know the first column before you begin. Four classes and four moves, as in water? Four squares that add up to four can only be 1, 1, 1 and 1.

::: figure fig:chr-six {fig=f7-06-six-is-one-one-four width=0.85}
Six moves, three rows: a field of six boxes takes a square of one, another one, and a square of four.
:::

## Thirty-six places {#sec:chr-thirty-six}

The sum of the diagonal throws numbers away. The pair has four numbers for each move, and we kept only the sum of two. What do the others do? Let us look at all of them.

::: example ex:chr-all-thirty-six (Six lists of six numbers)
*The lists.* Take the matrices of $x$ and $y$ from @fig:mtx-ammonia-six. Go through the six moves, and write down the number at the upper left each time. This is the list "11", for the first row and the first column. Do the same for the three other places. Add the list of ones and the list of signs. You have six lists with six numbers each.

*One pair by hand.* Take "11" and "22":
$$ (1)(1) + (-\tfrac12)(-\tfrac12) + (-\tfrac12)(-\tfrac12) + (1)(-1) + (-\tfrac12)(\tfrac12) + (-\tfrac12)(\tfrac12) = 1 + \tfrac14 + \tfrac14 - 1 - \tfrac14 - \tfrac14 = 0 . $$

*And the length.* "11" with itself: $1 + \tfrac14 + \tfrac14 + 1 + \tfrac14 + \tfrac14 = 3$. This is $6/2$, the number of moves divided by the number of directions.

*All pairs.* The program has done the fifteen pairs and the six lengths. All pairs give zero. The two lists with one direction have the squared length $6$, and the four lists of the pair have 3.
:::

::: figure fig:chr-places {fig=f7-06-thirty-six-places width=1}
Six moves, six lists, thirty-six numbers. Any two of the lists stand at a right angle.
:::

Six lists at right angles in a space of six moves: this space is full, too. And here you see where the squares come from. A row with two directions brings $2 \times 2$ lists, a row with one direction brings one. $1 + 1 + 4 = 6$.

Books call this the *great orthogonality theorem*. *We have checked it for ammonia only.* The step to all groups is again on the optional page.

::: figure fig:chr-marks {fig=f7-06-proved-or-checked width=1}
What this chapter proves, what it checks, and what it only states.
:::

## Who found the numbers {#sec:chr-frobenius}

The numbers were found in Berlin in 1896, and not for molecules. Georg Frobenius worked on groups for their own sake. In a letter to Richard Dedekind of 26 April 1896 he gave the characters for some groups of exchanges [@mactutorfrobenius2026]. One of them is the group of all 24 ways to exchange four things. It has the same table of moves as methane, whose moves exchange four hydrogen atoms. So the table of methane was on paper before anybody asked for it.

On 16 July 1896 his paper on characters was presented to the Academy in Berlin. It does not speak of representations, the sets of matrices of @def:mtx-representation. Only in the next year he showed that his numbers are the sums of their diagonals [@mactutorfrobenius2026]. The way of this chapter, first the matrices and then the sums, is the easier one that he did not have.

::: misconception mis:chr-by-heart (Character tables must be learned by heart)
**The idea:** "Nine numbers for ammonia, a hundred for the octahedron. I will never keep them in my head."

**What is true:** Nobody has to. You can make the small tables in a few minutes, and for the large ones you know where they are printed. What you should keep are the four tools of @sec:chr-four-tools and the test of @sec:chr-right-angles. With them you can also say *why* a number stands where it stands.

We know of no study that counted how many learners do this. It is a slip that a printed page invites.
:::

::: figure fig:chr-error-heart {fig=f7-06-error-characters-by-heart width=1}
Two ways to know a table: a sheet with all numbers, or four tools and a pencil.
:::

::: figure fig:chr-missing {fig=f7-06-check-missing-number width=0.85}
For the check: the table of another group with six moves. One number is hidden.
:::

::: check chk:chr-by-hand
1. Find the hidden number in @fig:chr-missing. Which sum gave it to you? Test it with a second sum.
2. In the table of ammonia somebody has written 2, 1, 0 for the row $\mathrm{E}$. Which sums fail?
3. A group has eight moves in five classes. What is its first column?
4. Which of these sentences is proved in this chapter for each group? (a) The mean over all moves is left as it is by each move. (b) There are as many rows as classes. (c) The rows of ammonia stand at right angles.
:::
