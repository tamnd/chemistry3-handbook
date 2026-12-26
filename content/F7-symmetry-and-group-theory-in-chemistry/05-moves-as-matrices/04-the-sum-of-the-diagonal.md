---
title: The sum of the diagonal
---

Two people work on the same molecule in two rooms. Both write the matrix of the same mirror. They compare, and not one number agrees. Has one of them made a mistake? Not at all. They have drawn their axes in two directions. There is one thing in the two squares that must agree, and it can be computed in your head.

## It stays when you turn your axes {#sec:mtx-trace}

Add the numbers on the diagonal, from the upper left to the lower right. This sum has the name *trace* and the sign tr. In @fig:mtx-turn-axes a mirror stands still, and you turn your own axes. Each of the four numbers changes. Look at the sum.

::: figure fig:mtx-turn-axes {fig=f7-05-turn-your-own-axes width=1 interactive=turn-your-own-axes}
The same mirror, written with other axes. The four numbers wander, and the sum of the diagonal does not.
:::

It would be a poor book that only said "look". What happens to a matrix when you change the axes? Let $\mathsf{Q}$ be the matrix that makes the new numbers of a point from its old numbers. Somebody gives you a point in new numbers. First go back to the old ones, with $\mathsf{Q}^{-1}$. Then do the move, with $\mathsf{D}$. Then go to the new numbers again, with $\mathsf{Q}$. Read from the right, this is $\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}$. You know this form: it is the walk round the model of @sec:mtb-walk-round.

::: derivation der:mtx-trace-stays (The sum of the diagonal stays)
*First a small fact on two matrices.* Multiply two squares with letters, and look only at the diagonal:
$$ \begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} p & q \\ r & s \end{pmatrix} = \begin{pmatrix} ap + br & \cdot \\ \cdot & cq + ds \end{pmatrix}, \qquad \begin{pmatrix} p & q \\ r & s \end{pmatrix}\begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} pa + qc & \cdot \\ \cdot & rb + sd \end{pmatrix} . $$
Both sums hold the same four products, $ap$, $br$, $cq$ and $ds$. So $\operatorname{tr}(\mathsf{A}\mathsf{B}) = \operatorname{tr}(\mathsf{B}\mathsf{A})$, also when $\mathsf{A}\mathsf{B}$ and $\mathsf{B}\mathsf{A}$ are different matrices.

*Now use it.* Take $\mathsf{Q}$ as the first matrix and $\mathsf{D}\mathsf{Q}^{-1}$ as the second. In the sum of the diagonal the two may change places:
$$ \operatorname{tr}(\mathsf{Q}\,\mathsf{D}\mathsf{Q}^{-1}) = \operatorname{tr}(\mathsf{D}\mathsf{Q}^{-1}\,\mathsf{Q}) = \operatorname{tr}\mathsf{D} . $$ {#eq:mtx-trace}

For larger squares the first step is the same with more letters. You do it in @exr:mtx-trace-product.
:::

::: lean der:mtx-trace-stays
**A computer checked this.** Lean checked this for square matrices of any size. The two matrices may change places under the sum of the diagonal, and $\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}$ has the same sum as $\mathsf{D}$, for each $\mathsf{Q}$ that can be undone.
:::

::: definition def:mtx-character (Character of a move) {lean="none: a definition, with nothing to prove"}
In a set of matrices, the sum of the diagonal of $\mathsf{D}(R)$ is the **character of a move** $R$, with the sign $\chi(R)$. The same move has another character in another set.
:::

The letter is a Greek chi. We will mostly say "the sum of the diagonal", because this tells you what to do. From Chapter 6 on the short word is handy.

## One sum for a class {#sec:mtx-class-sum}

The form $\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}$ has a second reading. Let $\mathsf{Q}$ now be the matrix of a move $Q$ of the group itself. Then $QRQ^{-1}$ is a move of the class of $R$ (@def:mtb-class), and its matrix is $\mathsf{D}(Q)\,\mathsf{D}(R)\,\mathsf{D}(Q)^{-1}$. By @eq:mtx-trace it has the same sum as $R$.

*All moves of one class have the same sum, in each set of matrices.* This is the reason for the work with classes in Chapter 4. You compute one move of each class and are done with the others.

::: figure fig:mtx-same-sum {fig=f7-05-same-sum-in-a-class width=1}
The three mirrors of ammonia, for $x$ and $y$ and for the three atoms. The matrices differ, the sums do not.
:::

For the three arrows $x$, $y$ and $z$ you can go further and find the sum for each move in each molecule, once and for all. Lay your $z$ along the axis of the move. You may do that, because the sum does not mind. Then the matrix is that of @eq:mtx-turn, with 1 at the lower right for a turn and with −1 for an improper turn. A mirror is an improper turn by 0°, and the inversion is one by 180°.

::: proposition prop:mtx-trace-of-moves (The sum for three arrows) {lean="none: the diagonal of one matrix, added"}
For the arrows $x$, $y$ and $z$ the sum of the diagonal is
$$ \chi = 2\cos\theta + 1 \ \text{ for a turn by } \theta, \qquad \chi = 2\cos\theta - 1 \ \text{ for a turn by } \theta \text{ and a mirror across its axis.} $$
:::

| Move | $E$ | $C_2$ | $C_3$ | $C_4$ | $C_6$ | $\sigma$ | $i$ | $S_3$ | $S_4$ | $S_6$ |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sum | 3 | −1 | 0 | 1 | 2 | 1 | −3 | −2 | −1 | 0 |

: The sum of the diagonal for three arrows. The axis may point in any direction.

You need not learn the table. Say to yourself "two cosines, and plus one if my hand stays a hand", and you have each number in two seconds.

::: figure fig:mtx-sum-angle {fig=f7-05-sum-against-angle width=1}
The sum against the angle of the turn. The upper curve is for turns, the lower one for turns with a mirror. The points are the moves that molecules have most often.
:::

::: pitfall pit:mtx-equal-sums (Equal sums mean the same move)
$C_4$ and $\sigma$ both have the sum 1. $C_2$ and $S_4$ both have −1. So the sum tells less than the matrix. A class has one sum, but one sum may belong to two classes. If you must tell $C_4$ from a mirror, ask for the sign of the volume as well.
:::

::: figure fig:mtx-error-sum {fig=f7-05-error-trace-is-angle width=1}
Two matrices with the same sum. One is a turn, and the other is a mirror.
:::

## Stay or go {#sec:mtx-stay-or-go}

Now the large squares. For the nine arrows on water you do not want to write 81 numbers for the sake of nine on the diagonal. And you need not. In @fig:mtx-nine-by-nine an atom that leaves its place has its small square off the diagonal.

::: proposition prop:mtx-stay-or-go (Stay or go) {lean="none: a count of the small squares on the diagonal"}
For three arrows on each atom, the sum of the diagonal is the number of atoms that stay in their places, times the sum for three arrows. An atom that leaves its place adds nothing.
:::

::: figure fig:mtx-diagonal {fig=f7-05-diagonal-only width=1}
Only what stays is on the diagonal. The hydrogen atoms have gone, so the oxygen atom has to answer for all.
:::

::: example ex:mtx-water-nine (Nine arrows on water, in four lines)
*$E$:* all three atoms stay, and each gives 3. The sum is $3 \times 3 = 9$.

*$C_2$:* only the oxygen atom stays. The half turn gives −1. The sum is −1.

*$\sigma(xz)$:* this mirror stands across the plane of the molecule. Only the oxygen atom stays, and a mirror gives 1. The sum is 1.

*$\sigma(yz)$:* this mirror is the plane of the molecule. All three atoms lie in it and stay. The sum is $3 \times 1 = 3$.

*Result:* 9, −1, 1, 3. *A check.* A program built the four squares with all 81 numbers and added the diagonals, and the results are the same.
:::

That was four matrices with 324 numbers, and you wrote down four. In Chapter 8 these four numbers will tell how water shakes.

Which atoms stay? Those that lie *on* the element: on the axis, in the mirror, at the point. For $C_n$ look along the axis. For $\sigma$ look which atoms lie in the plane. For $i$ and each $S_n$ from $S_3$ on only an atom at the middle can stay, because the mirror part turns the axis round.

::: figure fig:mtx-stay-ammonia {fig=f7-05-stay-or-go-in-ammonia width=1 interactive=stay-or-go-in-ammonia}
Ammonia under one move of each class. A ring marks each atom that stays. Under it stand the sums for the four atoms and for all twelve arrows.
:::

::: figure fig:mtx-bf3 {fig=f7-05-check-sum-without-matrix width=1}
For the check: boron trifluoride and four of its moves.
:::

::: check chk:mtx-trace
1. Boron trifluoride has twelve arrows. Find the sums for the four moves in @fig:mtx-bf3 without a matrix.
2. In the 2 × 2 set for $x$ and $y$ of ammonia, what are the sums for $E$, $C_3$ and $\sigma$? How do you get them from the table for three arrows?
3. A computer gives you a 3 × 3 matrix with nine ugly numbers. The diagonal is 0.11, −0.32 and 0.21, and the volume has the sign plus. Which move is it?
4. For a molecule somebody finds the sum 2 for one mirror and 4 for another one, with the arrows on all atoms. Can the two mirrors be in one class?
:::
