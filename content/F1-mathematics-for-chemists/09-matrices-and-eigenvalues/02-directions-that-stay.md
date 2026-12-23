---
title: Directions that stay
---

A glass of pure α glucose has 80 α and 20 β after a quarter of an hour. After two quarters it has 66 and 34, then 57 and 43, then 50 and 50. The change gets smaller each time. A glass of pure β changes too, from the other side: 11 α, then 19. Where do the two glasses meet?

@fig:eig-walk shows both. The points lie on one line, because each glass always has 100 molecules. They walk towards the same place, near 35 α and 65 β. In whatever form you dissolve the glucose, the glass ends there. A mixture that starts there does not change at all.

::: figure fig:eig-walk {fig=f1-09-walk width=1}
Two glasses, one point for each quarter of an hour. Blue starts with pure α, red with pure β. The green arrow is the mixture that stays.
:::

We could walk until nothing changes any more. But it is also possible to ask the matrix directly.

## Two arrows that keep their direction {#sec:eig-stay}

Let a mixture $(x, y)$ stay as it is. The matrix of @eq:eig-sugar takes away 0.20 of its α and brings back 0.11 of its β. If nothing changes, these two amounts are equal:
$$ \qty{0.20}{}\,x = \qty{0.11}{}\,y, \quad\text{so}\quad x : y = 11 : 20. $$
The arrow (11, 20) is one such mixture, with 31 molecules. For 100 molecules it is 35.5 of α and 64.5 of β. Every multiple works too, because a glass with twice as much of both is at rest as well. So the answer is not one arrow. It is a *direction*.

There is a second direction, and you find it by taking a difference. Take two glasses with the same number of molecules, one with a little more α and the other with a little more β. Subtract the second arrow from the first. The difference has a plus for α and an equally large minus for β, such as (1, −1). What does the matrix do with it?
$$ \begin{pmatrix} \qty{0.80}{} & \qty{0.11}{} \\ \qty{0.20}{} & \qty{0.89}{} \end{pmatrix}\begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} \qty{0.80}{} - \qty{0.11}{} \\ \qty{0.20}{} - \qty{0.89}{} \end{pmatrix} = \begin{pmatrix} \qty{0.69}{} \\ -\qty{0.69}{} \end{pmatrix} = \qty{0.69}{}\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$
The arrow gets shorter, and it keeps its direction. No glass can contain (1, −1), since there is no negative amount of β. Read it as a *surplus*: one α too many, and one β too few. After a quarter of an hour 0.69 of the surplus is left. @fig:eig-check-by-hand has both results together.

::: figure fig:eig-check-by-hand {fig=f1-09-check-by-hand width=1}
The two arrows go through the matrix, and a multiple of the same arrow comes out. This is also how you check an answer.
:::

All other arrows are turned. @fig:eig-arrows-that-stay shows ten of them, and then the two that are not.

::: figure fig:eig-arrows-that-stay {fig=f1-09-arrows-that-stay width=1 interactive=arrows-that-stay}
What the matrix of the glucose does with arrows of equal length. Most of them move towards the line of the mixture at rest. Two directions stay.
:::

::: definition def:eig-value (Eigenvalue and eigenvector)
An arrow $\mathbf{v}$ that is not zero is an **eigenvector** of the matrix $\mathsf{M}$ if the matrix only multiplies it by a number $\lambda$:
<!-- chb:allow U003 the letters are pure numbers here -->
$$ \mathsf{M}\mathbf{v} = \lambda\mathbf{v}. $$ {#eq:eig-value}
The number $\lambda$ is the **eigenvalue** that belongs to it.
:::

The German word *eigen* means *own*. The matrix has its own directions, and each of them has its own number. The arrow of zero length is not allowed, because every matrix leaves it at zero and we would learn nothing from it. An eigenvalue may be zero or negative. With zero the arrow is pressed to nothing, and with a negative number it points backwards on the same line.

Our letter $\lambda$ was a wavelength up to now, and in this section it is an eigenvalue. The eigenvalues in later sections will be rates, squares of frequencies or energies, and there we write the letter of that quantity.

## What the two arrows are good for {#sec:eig-parts}

Pure α, (100, 0), is not an eigenvector. But it is a sum of two:
$$ \begin{pmatrix} 100 \\ 0 \end{pmatrix} = \begin{pmatrix} \qty{35.5}{} \\ \qty{64.5}{} \end{pmatrix} + \qty{64.5}{}\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$
The first part is the mixture at rest, and the second is a surplus of 64.5. The matrix works on each part by itself. It leaves the first one, and it multiplies the second one by 0.69, as in @fig:eig-split. After $n$ quarters of an hour the glass has
$$ \begin{pmatrix} \qty{35.5}{} \\ \qty{64.5}{} \end{pmatrix} + \qty{64.5}{}\cdot \qty{0.69}{}^n\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$ {#eq:eig-parts}

::: figure fig:eig-split {fig=f1-09-split width=1}
The start is split in two. The green arrow stays the same, and the violet one gets shorter by the same factor in each quarter of an hour. The number beside it is the surplus.
:::

This is the reason why anybody looks for eigenvectors. Four hours are 16 quarters. In the last section they needed several products of matrices. Now they need one power of one number: $0.69^{16} = 0.0026$, so 0.17 of the surplus of 64.5 is left. The table has become two numbers, and each number does its work without the other. You also see how long you have to wait. The surplus is halved in 28 minutes, for any start.

::: pitfall pit:eig-surplus (The minus is not a mistake)
A calculation returns the eigenvector (1, −1), and you think that a mixture with −1 β must be wrong. Then somebody "repairs" it to (1, 1). Test it: the matrix sends (1, 1) to (0.91, 1.09), which is another direction. An eigenvector is one *part* of a mixture. The whole glass needs positive amounts, and a part does not.
:::

## The determinant finds the numbers {#sec:eig-determinant}

For the glucose we guessed both directions from the chemistry. What if you have only the four numbers? The trouble is that @eq:eig-value has three unknowns, $x$, $y$ and $\lambda$, in two equations. The way out is to ask first for which $\lambda$ there is an answer at all.

::: derivation der:eig-determinant (When two equations have an answer that is not zero)
<!-- chb:allow U003 the letters are pure numbers here -->
Bring everything in $\mathsf{M}\mathbf{v} = \lambda\mathbf{v}$ to the left side:
<!-- chb:allow U003 the letters are pure numbers here -->
$$ (a - \lambda)\,x + b\,y = 0, \qquad c\,x + (d - \lambda)\,y = 0. $$
The arrow (0, 0) is always an answer, and we look for another one.

*Step 1. Remove $y$.* Multiply the first equation by $(d - \lambda)$ and the second by $b$, and subtract. The terms with $y$ are equal and go away. What is left is
<!-- chb:allow U003 the letters are pure numbers here -->
$$ \bigl[(a - \lambda)(d - \lambda) - bc\bigr]\,x = 0. $$

<!-- chb:allow U003 the letters are pure numbers here -->
*Step 2. Remove $x$.* Multiply the second equation by $(a - \lambda)$ and the first by $c$, and subtract. Then $\bigl[(a - \lambda)(d - \lambda) - bc\bigr]\,y = 0$.

*Step 3. Read it.* If the bracket is not zero, both $x$ and $y$ must be zero. So an eigenvector needs
<!-- chb:allow U003 the letters are pure numbers here -->
$$ (a - \lambda)(d - \lambda) - bc = 0. $$ {#eq:eig-determinant}

*Step 4. The other way round.* Let the bracket be zero. The arrow $(b, \lambda - a)$ solves the first equation: put it in and see. In the second one it gives $bc + (d - \lambda)(\lambda - a)$, which is the bracket with a minus in front, so it is zero as well. If $b$ and $\lambda - a$ are both zero, take $(\lambda - d, c)$. If this is zero too, the matrix multiplies every arrow by the same number, and every direction stays. So there is always an eigenvector.
:::

The number $ad - bc$ of a matrix is its [determinant]{.idx}. It has a meaning that you can see: it is the area of the shape that the unit square turns into (@fig:eig-unit-square). To see it, put the shape into a rectangle that is $a + b$ wide and $c + d$ high, and cut off the corners: $(a + b)(c + d) - ac - bd - 2bc = ad - bc$. A minus says that the sheet was turned over, as by a mirror. For three components the same is true of volumes, and the determinant is the triple product of the three columns (@der:vec-hand).

Now @eq:eig-determinant has a picture as well. Take $\lambda$ away from the two numbers on the diagonal. If the area is not zero, the new matrix sends no arrow to zero except the arrow (0, 0). If the area is zero, both columns lie on one line. The whole sheet is pressed onto it, and one direction is pressed to nothing. That is the one we want. @fig:eig-determinant-zero shows four values of $\lambda$ for the glucose.

::: lean der:eig-determinant
**A computer checked this.** Lean checked both directions of @eq:eig-determinant. If the bracket is zero, there is an arrow that keeps its direction and is not (0, 0). If the bracket is not zero, there is no such arrow. This holds for every matrix with two rows of real numbers and for every real $\lambda$. Larger matrices are not a part of the proof.
:::

::: figure fig:eig-determinant-zero {fig=f1-09-determinant-zero width=1}
The two columns of the glucose matrix after λ is taken away from the diagonal. At 0.69 they point the same way, and at 1 they are opposite. Both times they lie on one line, and the area is zero.
:::

Multiply the brackets of @eq:eig-determinant, and you have an equation with a square in it:
<!-- chb:allow U003 the letters are pure numbers here -->
$$ \lambda^2 - (a + d)\,\lambda + (ad - bc) = 0. $$ {#eq:eig-quadratic}
For the glucose $a + d = 1.69$, and the determinant is $0.80\cdot 0.89 - 0.11\cdot 0.20 = 0.712 - 0.022 = 0.69$. The equation is $\lambda^2 - 1.69\,\lambda + 0.69 = 0$, and its two answers are 1 and 0.69 (@fig:eig-quadratic).

::: figure fig:eig-quadratic {fig=f1-09-quadratic width=0.8}
The left side of the equation for every λ. Where the curve meets the line of zero, there is an eigenvalue.
:::

::: remark rem:eig-new (If this is new to you)
A *quadratic equation* has a square of the unknown in it. Bring it to the form $\lambda^2 - s\lambda + p = 0$. Its answers are
$$ \lambda = \frac{s}{2} \pm \sqrt{\left(\frac{s}{2}\right)^2 - p}. $$
Why? Move $p$ to the right and add $(s/2)^2$ on both sides. Then the left side is the square $(\lambda - s/2)^2$, and you take the root. The two answers have the sum $s$ and the product $p$. So you can sometimes guess them: which two numbers have the sum 7 and the product 10? They are 2 and 5. For the glucose the sum is 1.69 and the product is 0.69.
:::

The remark has a present in it. *The two eigenvalues have the sum $a + d$ and the product $ad - bc$.* This test takes a moment, and it finds most slips. It also explains why the glucose has the eigenvalue 1. Each column of its matrix has the sum 1, so $c = 1 - a$ and $b = 1 - d$. Put this into the determinant, and it becomes $a + d - 1$. Two numbers with the sum $a + d$ and the product $a + d - 1$ are 1 and $a + d - 1$. So every closed glass that is changed by such a matrix has a state of rest.

## The whole way, once {#sec:eig-way}

Take a matrix without chemistry. You will meet it again, since two equal pendulums and two equal orbitals have the same shape.

::: example ex:eig-two (Rows (2, 1) and (1, 2))
*The numbers.* The sum of the diagonal is 4, and the determinant is $2\cdot 2 - 1\cdot 1 = 3$. From $\lambda^2 - 4\lambda + 3 = 0$ we get $\lambda = 2 \pm \sqrt{4 - 3}$, which is 3 and 1.

*The arrow for 3.* The first row says $2x + y = 3x$, so $y = x$. The second row says $x + 2y = 3y$, and this is $y = x$ again. Take (1, 1).

*The arrow for 1.* The first row says $2x + y = x$, so $y = -x$. Take (1, −1).

*Check.* The rows give (2 + 1, 1 + 2) = 3 (1, 1), and (2 − 1, 1 − 2) = 1 (1, −1).
:::

In the example both rows said the same. This is no accident. At an eigenvalue the two equations are multiples of each other, because the area is zero. If your two rows disagree by more than the rounding, the number $\lambda$ is wrong, and you know it before you write anything else.

How many directions can stay? The quadratic equation has two answers, or one, or none, and @fig:eig-how-many has a matrix for each case. (With one answer it can also happen that every direction stays. A matrix that doubles all arrows is an example.) A turn by 30° keeps no direction. Its equation is $\lambda^2 - 1.73\,\lambda + 1 = 0$, and under the root you find a negative number. Chapter 10 has numbers that solve even this one, and they are made for turning things.

::: figure fig:eig-how-many {fig=f1-09-how-many width=1}
Grey arrows go in. Red ones are turned, and green and violet ones keep their line. The violet pair in the last picture has a negative factor: the arrow up goes down, and the arrow down goes up.
:::

::: check chk:eig-stay
1. The enzyme of @sec:eig-order has the matrix with the rows (1, 0) and (0, 0.5). Say its eigenvectors and eigenvalues without a calculation.
2. A matrix has the rows (4, 1) and (2, 3). Find both eigenvalues, and test them with the sum and the product. Then find the arrows.
3. A friend finds the eigenvalues 3 and 4 for the matrix with the rows (3, 2) and (1, 4). Which of the two quick tests shows the mistake? What has the friend forgotten?
4. A glass has 50 α and 50 β at the start. Split it as in @eq:eig-parts. How large is the surplus of α after 30 minutes?
5. A mirror changes the sign of the second component. Which directions stay, and what are the factors?
:::

The glucose had one mixture at rest and one surplus that fades. Two directions, and each goes its own way. In carbon dioxide nothing fades, and still something keeps its form. What are the two directions of a molecule that swings?
