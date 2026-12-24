---
title: Summary
---

You asked what the numbers 0.8, −0.6, 0.6 and 0.8 do to a face. You can now see it without a pencil: they turn it by 37° and leave it as long and as wide as it was. @fig:mtx-summary shows the whole way of this chapter, from a move to one number.

::: figure fig:mtx-summary {fig=f7-05-summary-matrix-to-number width=1}
One turn of ammonia, asked what it does to the arrows and to the atoms. From each question comes a square, and from each square one number.
:::

1. *The columns are the answers.* Ask each arrow where it goes, and write the answer from top to bottom (@der:mtx-columns). In space three arrows are enough for every point.
2. *Matrices multiply as the moves do.* $\mathsf{D}(QR) = \mathsf{D}(Q)\,\mathsf{D}(R)$, with the first move on the right (@def:mtx-representation). The sign of the volume tells a turn from a mirror.
3. *A move has as many matrices as you have questions* (@mis:mtx-one-matrix). The same mirror of ammonia is a square of four, of nine or of 81 numbers, for arrows, for atoms, or for arrows on atoms.
4. *The sum of the diagonal does not mind how you draw your axes,* and it is the same for all moves of a class (@der:mtx-trace-stays). For arrows on atoms you count the atoms that stay and multiply (@prop:mtx-stay-or-go).
5. *Large sets are small ones, put together.* In good directions the matrices fall apart into blocks. The three hydrogen atoms of ammonia gave the number 1 and the square of $x$ and $y$, and nothing else (@ex:mtx-pattern-that-stays).

The square of $x$ and $y$ could not be cut any further. How many such last pieces are there? For ammonia there are three, for benzene there are twelve, and in Chapter 6 you will know this before you have written one matrix.

## Formulas

| Formula | What it is good for | When it fails |
| ---------------- | ------------------------ | ------------------------ |
| $\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ | a turn against the clock | when the axes turn and the thing stays: then the minus goes to the lower left |
| $\begin{pmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{pmatrix}$ | a mirror whose line stands at $\varphi$ | if you forget the 2 |
| $\mathsf{D}(QR) = \mathsf{D}(Q)\,\mathsf{D}(R)$ | checking a box of a table with numbers | if the two matrices belong to different questions |
| $\operatorname{tr}(\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}) = \operatorname{tr}\mathsf{D}$ | one sum for a class, and for all axes | never |
| $\chi = 2\cos\theta \pm 1$ | the sum for three arrows; plus for a turn, minus with a mirror across the axis | for other things than three arrows |
| atoms that stay $\times\ (2\cos\theta \pm 1)$ | the sum for the arrows on all atoms | if an atom beside the element is counted |

## Signs

| Sign | Meaning | Where |
| ------------ | -------------------------------------- | ------------ |
| $\mathsf{D}(R)$ | the matrix of the move $R$ for the arrows | @sec:mtx-columns |
| $\mathsf{P}(R)$ | the matrix of $R$ for atoms that change places | @sec:mtx-atoms |
| $\det\mathsf{D}$ | the volume with its sign, +1 or −1 | @sec:mtx-hand |
| $\operatorname{tr}\mathsf{D}$ | the sum of the diagonal | @sec:mtx-trace |
| $\chi(R)$ | the sum of the diagonal, as a property of the move in one set | @sec:mtx-trace |
| $\mathbf{p}_1$, $\mathbf{p}_2$, $\mathbf{p}_3$ | three patterns of numbers on the hydrogen atoms | @sec:mtx-atoms-apart |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. The first column of a matrix is 0, 0, 1. What do you know about the move? (@sec:mtx-columns)
2. Which of the two matrices in $\mathsf{A}\mathsf{B}$ works first? (@sec:mtx-one-box)
3. Why is it wrong to ask for "the" matrix of $C_3$? (@sec:mtx-atoms)
4. Two people have different matrices for the same mirror. Which one number must they share? (@sec:mtx-trace)
5. How do you find the sum for all arrows of a molecule in half a minute? (@sec:mtx-stay-or-go)
6. Which pattern on three equal atoms does no move change? (@sec:mtx-atoms-apart)
