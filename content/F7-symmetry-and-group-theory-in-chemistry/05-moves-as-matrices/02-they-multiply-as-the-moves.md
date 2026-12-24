---
title: They multiply as the moves
---

You have six matrices for ammonia. Are they only a second list of names, or can they do something that the names cannot? Here is a test. In Chapter 4 the card said that the turn and then the mirror $\sigma_1$ make $\sigma_2$. The numbers know nothing of the card. Let us see what they say.

## One box, in numbers {#sec:mtx-one-box}

::: example ex:mtx-product-check (A turn times a mirror is another mirror)
*The question.* Is $\mathsf{D}(\sigma_1)\,\mathsf{D}(C_3)$ equal to $\mathsf{D}(\sigma_2)$?

*Set it up.* The turn is done first, so it stands on the right, next to the arrow. We take the matrices for $x$ and $y$ from @fig:mtx-ammonia-six.
$$ \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} \\ \tfrac{\sqrt3}{2} & -\tfrac12 \end{pmatrix} = \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} \\ -\tfrac{\sqrt3}{2} & \tfrac12 \end{pmatrix} $$

*Read the result.* The left matrix keeps the first row and turns the sign of the second row round. Now compare. The mirror $\sigma_2$ stands at 120°. With $2\varphi = 240°$ in @eq:mtx-mirror you have $\cos 240° = -\tfrac12$ and $\sin 240° = -\tfrac{\sqrt3}{2}$. It is the same square.

*The other order.* Now $\sigma_1$ stands on the right. It keeps the first *column* of the turn and turns the sign of the second column round. The result has the rows $(-\tfrac12, \tfrac{\sqrt3}{2})$ and $(\tfrac{\sqrt3}{2}, \tfrac12)$. This is $\sigma_3$, as the card said.
:::

::: figure fig:mtx-one-box {fig=f7-05-box-of-the-table-in-numbers width=1}
One box of the table of ammonia. The row says what is done second and stands on the left. The column says what is done first and stands on the right.
:::

Is this luck? No. The matrix $\mathsf{D}(R)$ says where $R$ carries the arrows. Send these pictures on through $\mathsf{D}(Q)$, and you have the places of the arrows after both moves. But that is what the columns of $\mathsf{D}(QR)$ are. So for any two moves
$$ \mathsf{D}(QR) = \mathsf{D}(Q)\,\mathsf{D}(R) . $$ {#eq:mtx-product}
The product of matrices was made for this: @def:eig-product says "first the right one, then the left one", in the same order as we write moves.

## A whole table {#sec:mtx-six-by-six}

Then the thirty-six boxes must come out one and all. A program has done them, and @fig:mtx-six-by-six shows the result without a single name. Each of the six matrices is a small square of four colours. The same six squares fill the table, and no seventh one is there.

::: figure fig:mtx-six-by-six {fig=f7-05-six-by-six-with-matrices width=1}
The table of ammonia with a small square for each matrix. Dark blue is 1, light blue one half or 0.87, white is zero, and orange stands for the numbers below zero. Compare any box with @fig:mtb-fill.
:::

::: definition def:mtx-representation (Matrix representation) {lean="none: a definition, with nothing to prove"}
Give each move $R$ of a group a square matrix $\mathsf{D}(R)$, all of the same size. If $\mathsf{D}(Q)\,\mathsf{D}(R) = \mathsf{D}(QR)$ holds for each pair of moves, and $\mathsf{D}(E)$ has 1 on the diagonal and 0 elsewhere, then the set of these matrices is a **matrix representation** of the group.
:::

The long name is common in books, and "representation" says it well: the matrices stand for the moves as an actor stands for a king. In this volume we mostly say *a set of matrices*. The definition asks for one thing only, that they multiply as the moves do. It does not ask that two moves have two different matrices. It also does not say what the matrices act on, and the next section makes use of this.

Two things come for free. The way back of a move has the matrix that undoes the first one. For a turn or a mirror you need no computation for this: write the rows as columns. Try it with $C_3$. You get the matrix of $C_3^2$. And the bracket rule of @def:mtb-group, which the card could only show for one case after the other, holds for matrices in general, because a sum of products does not care where you begin to add.

## Plus one and minus one {#sec:mtx-hand}

You can now ask a matrix a question that is hard for the eye: *are you something that I can do with a real thing?* Turns can be done with a model in the hand. Mirrors, the inversion and improper turns cannot, because they make a left hand of a right hand (@sec:kal-five).

@der:vec-hand of Volume F1 gave the number that answers. Take the three columns as the edges of a box and compute its volume with a sign. A turn gives +1, and a mirror gives −1. This number is the *determinant* of the matrix, $\det\mathsf{D}$. For two rows $(a, b)$ and $(c, d)$ it is $ad - bc$. For a turn this is $\cos^2\theta + \sin^2\theta = 1$, and for a mirror $-\cos^2 2\varphi - \sin^2 2\varphi = -1$.

::: figure fig:mtx-hand {fig=f7-05-sign-of-the-volume width=1 interactive=sign-of-the-volume}
Three arrows and the box on them. Under a turn they keep their order: from the tip of $z$ you go from $x$ to $y$ against the clock. Under a mirror, the inversion or an improper turn the order is reversed, and the volume gets a minus.
:::

The sign multiplies as the moves do. Minus times minus is plus: two mirrors make a turn. You have seen the pattern already, in the four coloured blocks of @fig:mtb-colours. If you write only the sign in place of the matrix, you have again a set that multiplies as the moves. Its matrices have one row and one column. So the definition covers it, and you have your second set for the same group.

::: figure fig:mtx-find-error {fig=f7-05-check-find-the-error width=0.85}
For the check: three products. One of them is wrong.
:::

::: check chk:mtx-multiply
1. One product in @fig:mtx-find-error is wrong. Find it by asking the arrow $x$, without a full computation. Which mistake was made?
2. Multiply the matrix of $C_3$ by itself. Which move do you get?
3. Somebody gives each of the six moves of ammonia the number 1. Is this a set in the sense of @def:mtx-representation?
4. Somebody gives the two turns and $E$ the number 1 and each mirror the number 2. Which box of the table fails?
:::
