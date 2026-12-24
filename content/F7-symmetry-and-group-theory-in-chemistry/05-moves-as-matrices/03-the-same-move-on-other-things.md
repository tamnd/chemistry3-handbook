---
title: The same move on other things
---

A photograph of a football team is turned upside down. What has happened to the goalkeeper? One person says: "He is now at the other end of the picture." Another one says: "His head points down." Both are right. They have asked two questions about one move.

## Atoms that change places {#sec:mtx-atoms}

Forget the arrows $x$ and $y$ for a while, and ask only which hydrogen atom of ammonia goes where. Again you need a list of things that go somewhere. This time it has three entries: the atom on place 1, the atom on place 2 and the atom on place 3. And again each column is an answer. Write a 1 at the place where the atom arrives, and zeros at the two others.

::: example ex:mtx-three-atoms (Three hydrogen atoms)
*The turn.* The atom on 1 goes to 2. So the first column has its 1 in the second row. The atom on 2 goes to 3, and that on 3 goes to 1:
$$ \mathsf{P}(C_3) = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} . $$

*The mirror $\sigma_1$.* The atom on 1 stays, and the other two are exchanged:
$$ \mathsf{P}(\sigma_1) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$
Six of the nine numbers are zero. Each row and each column has a single 1, because each atom arrives somewhere and no two arrive at one place. Was this your guess?

*The diagonal.* A 1 on the diagonal means that an atom has gone from its place to the same place. It has stayed. The sum of the diagonal therefore counts the atoms that stay: 3 for $E$, 0 for each turn and 1 for each mirror. Keep these three numbers, 3, 0 and 1. They come back in each of the next chapters.
:::

::: figure fig:mtx-atoms-change {fig=f7-05-atoms-change-places width=1}
Three atoms with marks, before and after a move, and the square that tells the move. Read a column from top to bottom: "from here, to there".
:::

Do these matrices multiply as the moves? They must. Send the atoms along with one move and then with another, and each arrives where the product of the moves would have carried it. The program that made @fig:mtx-six-by-six has also multiplied all thirty-six pairs of these squares, and the table was the same.

So now the group of ammonia has a set of 2 × 2 matrices, a set of 3 × 3 matrices with 0 and 1, and the set of signs. They look nothing like each other. They have one thing in common, and this one thing is what Chapter 4 was about: the table.

## Arrows on each atom {#sec:mtx-arrows}

In Chapter 8 the molecule will begin to shake. To say how it shakes you must say for each atom how far it has gone to the right, how far up and how far toward you. That makes three arrows on each atom. Water has three atoms, so it has nine arrows. What does a move do with nine arrows?

It does both things of the football picture at once. It carries an atom to a new place, and it turns the arrows that sit on it.

::: figure fig:mtx-nine-arrows {fig=f7-05-arrows-on-each-atom width=1 interactive=arrows-on-each-atom}
Water with three arrows on each atom, before and after the half turn. The arrows of the two hydrogen atoms change places *and* turn round. Those of the oxygen atom stay on their atom.
:::

Write this as a matrix, and you get a square of nine rows, with 81 numbers. It is less terrible than it sounds. Sort the rows and columns by atoms: three for the oxygen atom, three for the first hydrogen atom, three for the second. Then the large square falls into nine small ones of 3 × 3. A small square is empty if its atom goes somewhere else. If not, it holds the matrix of @fig:mtx-water-four, always the same one.

::: figure fig:mtx-nine-by-nine {fig=f7-05-nine-by-nine-of-water width=1}
The half turn of water on nine arrows. Where the atom goes decides which small square is filled. How the arrows turn decides what stands in it.
:::

The two questions are kept apart. *Where does the atom go?* gives the place of the small square. *What becomes of an arrow?* gives its content. You will never write such a square again after today. But look once more at the diagonal from the upper left to the lower right. The two hydrogen atoms have left their places, so their small squares lie off the diagonal, and they add nothing to it.

::: figure fig:mtx-three-answers {fig=f7-05-one-move-three-matrices width=1}
One move, the mirror $\sigma_1$ of ammonia, and three questions. The answers have four, nine and eighty-one numbers.
:::

For the last square the nine arrows sit on the three hydrogen atoms of ammonia. With the nitrogen atom there are twelve arrows and 144 numbers for each move.

## No end of sets {#sec:mtx-no-end}

::: figure fig:mtx-no-end {fig=f7-05-no-end-of-sets width=1}
A stair of sets for the same six moves. The number says how many rows the matrices have. Is there a last step?
:::

There is no last step. You can take the arrows on all atoms, or the orbitals on all atoms, or the bonds, or two molecules side by side. Whenever a move carries your things into each other, you get a set of matrices, and it multiplies as the moves. This looks like bad news. A subject that promises to be short begins with a list that has no end.

The good news needs two more sections. Most of the large sets are small ones in disguise. In @sec:mtx-atoms-apart you will take the 3 × 3 set of the atoms, turn it a little, and find two small sets inside. The signs, the number 1 and the square of $x$ and $y$ will be all that you ever need for ammonia, whatever you ask. That this is so for *every* set is shown in Chapters 6 and 7.

::: misconception mis:mtx-one-matrix (A move has one matrix)
**The idea:** "I looked up the matrix of $C_3$. Here it is."

**What is true:** There is no *the* matrix of $C_3$. There is one for the arrows $x$, $y$, $z$ (@sec:mtx-columns), another for the three hydrogen atoms (@sec:mtx-atoms), another for the twelve arrows on all atoms of ammonia, and so on. Before you write a matrix, say what it acts on. A good habit is to write the things over the columns: $x$, $y$, $z$, or H1, H2, H3.

We know of no study that counted this slip. It is easy to make, because most pages show only one set.
:::

::: figure fig:mtx-error-one {fig=f7-05-error-one-move-one-matrix width=1}
One turn, asked twice. The tag over the columns tells what is asked.
:::

::: pitfall pit:mtx-axes-stay (The matrix moves the axes)
In this book the molecule moves, and the axes $x$, $y$ and $z$ stay in the room. The three arrows that we ask are painted on the molecule. At the start they lie on the axes, and after the move they do not.

Some books and many programs do it the other way: the thing stays, and the axes turn. Then the same point gets new numbers too, but as if the thing had turned the *other* way. The matrix is that of the way back. Both are right. If your picture turns to the wrong side, this is the first thing to look for.
:::

::: figure fig:mtx-write-it {fig=f7-05-check-write-the-matrix width=0.85}
For the check: four atoms, and a move that exchanges two of them.
:::

::: check chk:mtx-other-things
1. Write the matrix for @fig:mtx-write-it. How many zeros has it? What is the sum of its diagonal?
2. A matrix for four atoms has two times a 1 in one column. What would this mean? Can it belong to a move?
3. The mirror $\sigma(yz)$ of water holds all three atoms. Which small squares of the 9 × 9 matrix are filled? What stands in them?
4. How many rows has the matrix for the arrows on all atoms of methane? How many numbers does it have?
:::
