---
title: Exercises
---

In all problems the thing moves and the axes stay in the room. A turn goes against the clock when its axis points at you. In a product the right factor is done first.

## First steps

::: exercise exr:mtx-ask-the-arrows {level=1 kind=computation}
Write the matrix for the arrows $x$, $y$ and $z$. Ask each arrow where it goes, and do not look at a formula first.

(a) A quarter turn $C_4$ about $z$.

(b) A quarter turn $C_4$ about $x$. Look from the tip of $x$ toward the middle: the turn from $y$ to $z$ is against the clock.

(c) The improper turn $S_3$ about $z$.

(d) Test (a) and (b) with the point (1, 2, 3). In each case, which of the three numbers must stay, and why?
:::

::: exercise exr:mtx-ten-sums {level=1 kind=computation}
Here the matrices act on the three arrows $x$, $y$ and $z$.

(a) Find the sums of the diagonal for $C_5$, for $C_5$ done twice, for $C_8$, $S_5$, $S_8$ and $S_{12}$. Give three decimals.

(b) Somebody measures only two things of a matrix, its sum and the sign of the volume. Name the kind of move: sum 0 and plus; sum 1 and minus; sum −1 and minus; sum 2.414 and plus.

(c) A program gives the sum 2.5 and the sign plus for a move of a molecule. Why is there something wrong?
:::

::: exercise exr:mtx-ethene-stays {level=1 kind=data views=true}
Ethene, $\ce{C2H4}$, is flat. It lies in the plane of $y$ and $z$, with both carbon atoms on the axis $z$ and the middle between them at the origin. It has eight moves: $E$, three half turns about $x$, $y$ and $z$, the inversion, and three mirrors.

(a) Draw the molecule twice: once as you see it from the tip of $x$, and once as you see it from the tip of $z$. In the second drawing, which atoms hide other atoms?

(b) For each of the eight moves, how many atoms stay in their places? Mark in your drawings the element on which they lie.

(c) Write the sums of the diagonal for the arrows on all atoms.
:::

::: exercise exr:mtx-three-fingers {level=1 kind=context views=true}
*Say it before you turn it.* Hold up your right hand. The thumb points to the right ($x$), the forefinger up ($y$), and the middle finger at your own face ($z$).

The move $R$ is a quarter turn about the line that points at your face, against the clock as you see it. The move $Q$ is a quarter turn about the line from left to right in the room. It carries "up" to "toward your face".

(a) First $R$, then $Q$. Say where each finger points at the end. Only then do it with your hand, slowly, and stop before it hurts. An arm does not turn as far as a molecule. If it does not reach, turn your whole body, or draw three arrows.

(b) Now first $Q$, then $R$.

(c) Write the matrix for (a) and for (b), column by column.

(d) Draw the three arrows at the end of (a) twice: as you see them, and as a friend sees them who stands on your right.

(e) Which single move is (b)? Use the sum of the diagonal, and then find a line that stays.
:::

## With more thought

::: exercise exr:mtx-two-mirrors {level=2 kind=derivation}
Two mirror lines go through the middle. The first is at the angle $\alpha$, the second at the angle $\beta$.

(a) Multiply their matrices with @eq:mtx-mirror. The mirror at $\alpha$ is done first.

(b) Show that the result is a turn. By which angle, and which way round?

(c) What changes if you exchange the two mirrors?

(d) Use (b) to find $\sigma_1\sigma_2$ of ammonia without the card.
:::

::: exercise exr:mtx-methane-atoms {level=2 kind=data}
The hydrogen atoms of methane lie at the corners 1 (1, 1, 1), 2 (1, −1, −1), 3 (−1, 1, −1) and 4 (−1, −1, 1) of a cube, with the carbon atom in the middle. Here is one move of each class, told by where a point $(x, y, z)$ goes:

| Move | $(x, y, z)$ goes to |
| ------ | ---------- |
| $C_3$ | $(z, x, y)$ |
| $C_2$ | $(-x, -y, z)$ |
| $S_4$ | $(-y, x, -z)$ |
| $\sigma_\mathrm{d}$ | $(y, x, z)$ |

(a) For each move, where does each of the four hydrogen atoms go?

(b) Write the four matrices for the atoms, with 0 and 1.

(c) Compute the sums of their diagonals. Add $E$.

(d) Compute the sums for the arrows $x$, $y$, $z$ too, and compare. What does this tell you about the set of the four atoms?
:::

::: exercise exr:mtx-sf6-arrows {level=2 kind=computation}
Sulfur hexafluoride has seven atoms: sulfur in the middle, and six fluorine atoms on the axes $x$, $y$ and $z$, two on each. Its 48 moves lie in ten classes:

$E$, $8C_3$, $6C_2'$, $6C_4$, $3C_2$, $i$, $8S_6$, $6\sigma_\mathrm{d}$, $6S_4$, $3\sigma_\mathrm{h}$.

The axes $C_4$, $C_2$ and $S_4$ go through two fluorine atoms. The axes $C_2'$ go between two of them. Each mirror $\sigma_\mathrm{h}$ holds two of the axes $x$, $y$, $z$, and each mirror $\sigma_\mathrm{d}$ holds one of them.

(a) How many rows has the matrix for three arrows on each atom?

(b) Find the ten sums.

(c) Add the sums of all 48 moves, and divide by 48. Do not forget how many moves are in each class. Is the result a whole number? Chapter 6 will tell you why this is no accident.
:::

::: exercise exr:mtx-benzene-numbers {level=2 kind=estimation}
Benzene has twelve atoms and 24 moves in twelve classes. Take three arrows on each atom.

(a) How many numbers has one matrix, and how many has the whole set?

(b) You write one number in a second. How long do you need?

(c) Most of these numbers are zero. How many can be different from zero at most? Use the picture of the small squares.

(d) How many numbers do you need if only the sums of the diagonals matter, and one for each class? Compare with (a).
:::

::: exercise exr:mtx-phone {level=2 kind=context}
You held your phone at a slant. The horizon on the photograph is too high on the right: everything is turned by 8° against the clock. The photograph is 4000 points wide and 3000 points high. The origin is in the middle.

(a) Which four numbers bring the horizon back? Give four decimals.

(b) Where does the upper right corner (2000, 1500) go? By how much does it stick out over the old frame, or fall short of it, to the right and at the top?

(c) A programmer wants to save space and writes only two decimals. What becomes of the length of an arrow? By how many points does the corner miss its place?

(d) The phone now cuts out the largest upright picture of the same shape. Why does it look a little nearer than before? If you like a longer computation, find what part of the points is left.
:::

::: figure fig:mtx-pixels {fig=f7-05-problem-game-of-pixels width=1}
For the problem: a small picture of 5 by 5 points, before and after a quarter turn. The program counts columns from the left and rows from the top, both from 0.
:::

::: exercise exr:mtx-pixels {level=2 kind=context}
In a game a piece is a picture of 5 by 5 points (@fig:mtx-pixels). The program counts the columns $c$ from the left and the rows $r$ from the *top*. For a quarter turn against the clock it writes: the point $(c, r)$ goes to $(r,\ 4 - c)$.

(a) Test the rule with the points (4, 0) and (1, 3). Which point stays?

(b) Write the rule as a matrix that acts on $c$ and $r$, and two numbers that are added afterwards. Your matrix looks like a turn *with* the clock. Why?

(c) Do the rule twice. Which rule do you get for the half turn?

(d) How does the rule read for a picture of $N$ by $N$ points? How do you turn a point *back*?
:::

::: exercise exr:mtx-whole-numbers {level=2 kind=data}
In a file about a crystal you find the turn $C_3$ as whole numbers, with the rows (0, −1) and (1, −1). No root of three is there. The file does not use arrows at a right angle. Its two arrows $a$ and $b$ are equally long, and the angle from $a$ to $b$ is 120°. They are steps from one atom to the next equal one.

(a) Draw $a$, $b$ and $-a-b$. Show that $C_3$ carries $a$ to $b$ and $b$ to $-a-b$, and that this gives the matrix of the file.

(b) Compute the sum of the diagonal and compare it with the $C_3$ in @fig:mtx-ammonia-six. Was this to be expected?

(c) Find the matrix of $C_6$ in the same arrows. Multiply it by itself.

(d) In a crystal each move carries a step from atom to atom to another such step. So all numbers in such a matrix are whole. Which turns can a crystal have? Use the sum of the diagonal, and look at $C_5$.
:::

## Harder

::: exercise exr:mtx-trace-product {level=3 kind=derivation}
@der:mtx-trace-stays used squares with two rows. Now let $\mathsf{A}$ and $\mathsf{B}$ have $n$ rows each. Write $a_{ij}$ for the number in the row $i$ and the column $j$ of $\mathsf{A}$, and $b_{ij}$ in the same way.

(a) Write the $i$-th number on the diagonal of $\mathsf{A}\mathsf{B}$ as a sum. Then add up over $i$.

(b) Show that $\operatorname{tr}(\mathsf{A}\mathsf{B}) = \operatorname{tr}(\mathsf{B}\mathsf{A})$.

(c) Three matrices: show that $\operatorname{tr}(\mathsf{A}\mathsf{B}\mathsf{C}) = \operatorname{tr}(\mathsf{B}\mathsf{C}\mathsf{A})$. Then show with moves of ammonia that you may not exchange any two of three: $\operatorname{tr}(\mathsf{A}\mathsf{B}\mathsf{C})$ and $\operatorname{tr}(\mathsf{B}\mathsf{A}\mathsf{C})$ can be different.

(d) For turns and mirrors the matrix of the way back is the old one with rows and columns exchanged. What follows for the sum of a move and of its way back?
:::

::: exercise exr:mtx-square-set {level=3 kind=derivation}
A square lies on the table. Its flat drawing has eight moves: $E$, $C_4$, $C_2$, $C_4^3$, and the mirrors $m_1$, $m_2$, $m_3$, $m_4$ whose lines stand at 0°, 45°, 90° and 135°.

(a) Write the eight matrices for $x$ and $y$.

(b) Compute $m_2m_1$ and $m_1C_4$ with them. Which moves are these?

(c) Compute the eight sums. Which classes could you not tell apart by these sums?

(d) Can this set be cut into two blocks? Take away as few moves as you can, so that what is left is a group and its set can be cut.
:::

::: exercise exr:mtx-one-by-one {level=3 kind=derivation}
A set of matrices may have one row and one column. Then each move $R$ has a single number $n(R)$, and $n(Q)\,n(R) = n(QR)$ for all pairs. Take only real numbers.

(a) Show that $n(R)$ is never zero, and that $n = 1$ or $n = -1$ for each mirror.

(b) Show for ammonia that all three mirrors have the same number and both turns have the number 1. How many sets of this kind are there?

(c) How many are there for water?

(d) Is such a poor set good for anything? Take the 2 × 2 set of ammonia, and multiply each matrix by the sign of its move, so that the three mirrors get a minus. Show that this is again a set for the group. What are its sums? Do you get anything new?
:::
