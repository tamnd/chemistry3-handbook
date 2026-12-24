---
title: Blocks
---

In ammonia the axis $z$ goes through the nitrogen atom, and three hydrogen atoms stand round it. Whatever move you do, the arrow $z$ never becomes a bit of $x$ or $y$. The arrows $x$ and $y$ do become bits of each other: after the turn by 120° the arrow $x$ is one half of $-x$ and some of $y$. So the three arrows are not one family. They are two.

## Two families {#sec:mtx-z-alone}

::: figure fig:mtx-z-by-itself {fig=f7-05-z-stays-by-itself width=1}
The six matrices of ammonia for $x$, $y$ and $z$. In all six the same places are empty. The number for $z$ stands by itself.
:::

In each of the six squares the third row and the third column are empty, up to the last number. It is enough to look at one of them to guess it, but it must hold for all six at once. Then you can cut the squares apart. The upper left pieces are the 2 × 2 set that you know. The lower right pieces are six numbers, all of them 1. Each family multiplies by itself, and nothing of the one ever gets into the other.

::: definition def:mtx-block (Block) {lean="none: a definition, with nothing to prove"}
A set of matrices *falls apart into blocks* if all its matrices have numbers only in the same small squares along the diagonal, and zeros in all other places. Each small square is a [block]{.idx}. The blocks of one place are again a set of matrices for the group.
:::

The sum of the diagonal takes this easily: *the sum of a set is the sum of its blocks*. For $C_3$ it is $-1$ from $x$ and $y$ and 1 from $z$, together 0. For a mirror it is $0 + 1 = 1$.

In water each of the three arrows is a family of its own. This is what @fig:mtx-water-four shows: three blocks with one number each. For the arrow $x$ the numbers are 1, −1, 1, −1 for $E$, $C_2$, $\sigma(xz)$ and $\sigma(yz)$. For $y$ they are 1, −1, −1, 1, and for $z$ 1, 1, 1, 1. Three different answers to the question "do you turn round?". You will see these rows again in Chapter 6.

## The atoms apart {#sec:mtx-atoms-apart}

Now take the set of the three hydrogen atoms. Its matrix for $C_3$ has a 1 in three corners that have nothing to do with a small square on the diagonal. No block in sight. Does this set hold together?

Do not look at one atom. Look at a *pattern* on all three. Give each atom a number, for instance how high it is lifted out of the plane or how much charge it carries. A move carries the numbers along with the atoms. Is there a pattern that no move changes?

::: figure fig:mtx-pattern-one {fig=f7-05-pattern-one-one-one width=1}
Three equal numbers on three atoms. Turn the picture or mirror it: you cannot tell that anything was done.
:::

There is, and it is almost too simple. If all three numbers are equal, no exchange can be seen. So the pattern (1, 1, 1) is a family of its own. What is left are the patterns that stand at a right angle to it, which means that their three numbers have the sum zero. Two of them are enough to make all the others: (2, −1, −1), with one atom up and two half as far down, and (0, 1, −1), with one atom at rest and two in opposite directions.

::: figure fig:mtx-two-mix {fig=f7-05-two-patterns-that-mix width=1}
Two patterns whose numbers add up to zero. A turn makes a mixture of the two from each of them, and the sum stays zero.
:::

Turn the pattern (2, −1, −1) by one third. The 2 goes to place 2, and you get (−1, 2, −1). Can you make this from the two old patterns? Yes: take $-\tfrac12$ of the first and $\tfrac32$ of the second. The two mix, as $x$ and $y$ do. And they mix in the *same* way, as soon as you give all patterns the same length.

::: example ex:mtx-pattern-that-stays (The set of the atoms, taken apart)
*Three patterns of length 1.* Divide each pattern by its length:
$$ \mathbf{p}_1 = \tfrac{1}{\sqrt3}(1, 1, 1), \qquad \mathbf{p}_2 = \tfrac{1}{\sqrt6}(2, -1, -1), \qquad \mathbf{p}_3 = \tfrac{1}{\sqrt2}(0, 1, -1) . $$

*Where do they go under $C_3$?* The first stays. The second becomes $\tfrac{1}{\sqrt6}(-1, 2, -1)$. This is $-\tfrac12\,\mathbf{p}_2 + \tfrac{\sqrt3}{2}\,\mathbf{p}_3$. Test the first place: $-\tfrac12 \times \tfrac{2}{\sqrt6} = -\tfrac{1}{\sqrt6}$, as it should be. The third becomes $\tfrac{1}{\sqrt2}(-1, 0, 1)$, which is $-\tfrac{\sqrt3}{2}\,\mathbf{p}_2 - \tfrac12\,\mathbf{p}_3$.

*Write the columns.* In the new directions the turn is
$$ \begin{pmatrix} 1 & 0 & 0 \\ 0 & -\tfrac12 & -\tfrac{\sqrt3}{2} \\ 0 & \tfrac{\sqrt3}{2} & -\tfrac12 \end{pmatrix} . $$
A block with one number, and a block with four. The second is the matrix of $C_3$ for $x$ and $y$, number for number.

*The mirror $\sigma_1$.* It exchanges the second and the third number of each pattern. So $\mathbf{p}_1$ and $\mathbf{p}_2$ stay, and $\mathbf{p}_3$ turns round: 1, 1, −1 on the diagonal. The lower block is again $\sigma_1$ for $x$ and $y$.

*Check with the sums.* The atoms had 3, 0 and 1. The block of $\mathbf{p}_1$ gives 1, 1 and 1. The other gives 2, −1 and 0. Add them: 3, 0, 1.
:::

::: figure fig:mtx-new-axes {fig=f7-05-new-axes-make-blocks width=1}
The six matrices of the atoms, in the old directions and in the new ones. Nothing has been thrown away: the sums of the diagonals are the same above and below.
:::

So the third set was no new one. It was the number 1 and the square of $x$ and $y$, put together and looked at from an awkward side. It is as if somebody had hung a picture at a slant and you had turned your head.

## Can the last block be cut? {#sec:mtx-cut}

Perhaps there are better directions for $x$ and $y$ too, so that this block falls into two single numbers. Then there would have to be a line through the middle that each of the six moves carries to itself. An arrow on this line could turn round, but it could not leave the line. Look for one.

::: figure fig:mtx-cut {fig=f7-05-does-it-fall-apart width=1 interactive=does-it-fall-apart}
A line through the middle of ammonia, and the lines to which the six moves carry it. Turn the line. Can you find a direction in which only one line is left?
:::

You need not search long. The mirror $\sigma_1$ carries a line to itself only if the line lies in the mirror or stands at a right angle to it. That leaves two lines, at 0° and at 90°. The turn by 120° moves both of them. So there is no such line, and the block of $x$ and $y$ stays as it is. In ammonia no direction across the axis is better than another one.

A set that cannot be cut any further is what Chapter 6 calls a *row*. For ammonia you have met three: the number 1 for all moves, the signs +1 and −1, and the square of $x$ and $y$. Are there more? How would you know when to stop looking? For this one needs a new idea, and only the sums of the diagonals.

::: figure fig:mtx-how-many {fig=f7-05-check-how-many-blocks width=1}
For the check: four matrices. A filled box is a number, an empty one is zero.
:::

::: check chk:mtx-blocks
1. How many blocks do you see in each matrix of @fig:mtx-how-many? In D you may first change the order of the rows and of the columns, in the same way for both.
2. The matrix B in the figure is the turn of three atoms. In the text it fell apart into blocks. Is this a contradiction?
3. Water has two hydrogen atoms. Find the two patterns that do not mix. What does $C_2$ do to each?
4. A set falls apart into two blocks. For one move the sum of the set is 5, and one block has the sum −1. What is the sum of the other one?
:::
