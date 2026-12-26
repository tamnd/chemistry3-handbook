---
title: Operators and their own functions
---

The place was the friendly case. A place can be read from the picture of the function. But where in the picture is the energy? You know one answer from Chapter 2. We bend a sine, and its bend divided by its height gives the energy of motion. Let us look at this step as a step of its own.

## A machine for functions {#sec:ope-machine}

Here is what the wave equation of Chapter 2 does with a function $\psi$. Take its second derivative. Multiply it by $-\hbar^2/2m_\mathrm{e}$, which is $-0.0381$ eV nm². Add the function itself, multiplied at each place by $V(x)$. The result is again a function.

So there is a machine. A function goes in at the left, and another function comes out at the right (@fig:ope-machine-for-functions). It has two parts. One part takes the bend, and the other one multiplies by $V$.

::: figure fig:ope-machine-for-functions {fig=q1-03-machine-for-functions width=0.95}
The operator of the energy as a machine. A function goes in, two parts work on it, and a function comes out.
:::

A rule that makes a function out of a function is an **operator**. We write it as a letter with a hat. The two parts are $\hat T$, for the energy of motion, and $\hat V$. The whole machine is $\hat H$:
$$ \hat H = \hat T + \hat V, \qquad \hat T = -\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2}{\mathrm{d}x^2}, \qquad \hat V = V(x)\,\cdot $$ {#eq:ope-hamiltonian}

$\hat H$ has the name *Hamilton operator*, or *Hamiltonian*, after William Rowan Hamilton. With it the wave equation (@law:box-wave-equation) shrinks to
$$ \hat H\psi = E\psi. $$ {#eq:ope-short}

Do not cancel the $\psi$ on both sides. On the left stands a machine and what goes into it. On the right stands a number times a function. The equation says something special, and we shall see now how special it is.

## Four functions go in {#sec:ope-four-functions}

Take a flat box of 1 nm, so inside there is only $\hat T$. We send four functions through it. The first two are the levels 1 and 2. The third is their sum. The fourth is the parabola $x(1-x)$ of @exr:box-parabola.

::: example ex:ope-four-functions (What comes out)
*Level 1.* The second derivative of $\sin\pi x$ is $-\pi^2\sin\pi x$. So out comes $0.0381 \times 9.870 = 0.376$ times the function that went in.

*Level 2.* The second derivative of $\sin 2\pi x$ is $-4\pi^2\sin2\pi x$. Out comes 1.504 times the function.

*Their sum.* Out comes $0.376\sin\pi x + 1.504\sin2\pi x$. The second part has grown four times as much as the first. This is no multiple of what went in. It has another shape.

*The parabola.* The second derivative of $x - x^2$ is $-2$. Out comes the constant 0.0762, the same number at each place. A hill went in, and a flat line came out.
:::

::: figure fig:ope-turn-or-stretch {fig=q1-03-turn-or-stretch width=1}
The operator $\hat T$ on four functions in a box. The upper row goes in, the lower row comes out. Two of them are only stretched. The other two come out with a new shape.
:::

The first two functions pass the machine and keep their shape. They only get higher or lower. The machine cannot do more to them than multiply them by a number. This is rare, and it has a name.

::: definition def:ope-eigenfunction (Eigenfunction and eigenvalue) {lean="none: a word for a function that is only multiplied"}
A function $\psi$ that is not zero everywhere is an *eigenfunction* of the operator $\hat A$ when
$$ \hat A\psi = a\psi $$ {#eq:ope-eigen}
with a number $a$, the same at each place. The number is the *eigenvalue*.
:::

The test takes one line: send the function in, divide what comes out by what went in, and look whether the quotient is the same everywhere. For the parabola the quotient is $0.0762/(x - x^2)$. In the middle this is 0.305 eV, and at a tenth of the way it is 0.847 eV. So the parabola fails.

You have used this test before. In Chapter 2 it had the name "the bend divided by the height tells the energy" (@sec:box-bend). There we asked when this quotient fits at each place. Now you see what the levels are: *the levels of a box are the eigenvalues of its Hamiltonian.* The word was made in German, where *eigen* means "own". The functions belong to the machine as its own.

## An old friend with many rows {#sec:ope-many-rows}

In F1 a matrix did the same with arrows. Most arrows were turned, and a few were only stretched (@def:eig-value). Is an operator a matrix in disguise? Let us make one and see.

Put four beads into the box of 1 nm, at 0.2, 0.4, 0.6 and 0.8 nm, and forget everything between them. A function is then a list of four heights. The bend is the change of the slope, so it comes from the two neighbours of a bead. Take the slope to the right neighbour, subtract the slope from the left one, and divide by the distance. What stands there is left neighbour plus right neighbour minus twice the bead itself, divided by the square of the distance. The factor in front is $0.0381/0.2^2 = 0.952$ eV. So $\hat T$ becomes a table of numbers,
$$ \mathsf T = \qty{0.952}{eV} \times \begin{pmatrix} 2 & -1 & 0 & 0\\ -1 & 2 & -1 & 0\\ 0 & -1 & 2 & -1\\ 0 & 0 & -1 & 2\end{pmatrix}. $$ {#eq:ope-bead-matrix}

This is the matrix of the string of beads in F1. Its lowest eigenvalue is 0.364 eV. The true level is 0.376. Four beads already come within 4 %.

| Beads | Level 1, eV | Level 2, eV | Level 3, eV |
| ---: | ---: | ---: | ---: |
| 4 | 0.364 | 1.316 | 2.494 |
| 9 | 0.373 | 1.455 | 3.141 |
| 19 | 0.375 | 1.492 | 3.322 |
| 99 | 0.376 | 1.504 | 3.382 |
| without end | 0.376 | 1.504 | 3.384 |

More beads, more rows, and the numbers go to the levels. So you may think of an operator as a matrix with endlessly many rows, and of a function as an arrow with endlessly many entries, one for each place (@fig:ope-matrix-and-operator). Nothing that you learned about eigenvectors is lost.

::: figure fig:ope-matrix-and-operator {fig=q1-03-matrix-and-operator width=0.95}
Left, a matrix makes a list of numbers from a list of numbers. Right, an operator makes a curve from a curve. With more and more beads the left picture becomes the right one.
:::

This is not only a comfort. A program that computes molecules cannot hold a function with endlessly many places. It holds lists and tables. From Chapter 7 on we do the same, with better lists than beads.

## The average energy of a parabola {#sec:ope-average-energy}

The parabola has no single energy. But it is a good state: it is zero at the walls and has one hill. It must have at least an *average* energy. How do we find it?

At each place we have a number for the energy of motion, the bend divided by the height, $\hat T\psi/\psi$. And each place has its chance, $\psi^2\mathrm{d}x$. So do what we did with the places: multiply each number by its chance, and add.
$$ \int \psi^2\,\frac{\hat T\psi}{\psi}\,\mathrm{d}x = \int \psi\,\hat T\psi\,\mathrm{d}x. $$

The division disappears. That is good, because at a node it would be a division by zero.

::: example ex:ope-parabola-energy (The average energy of the parabola)
With the right height the parabola is $\psi = Bx(L - x)$ with $B^2 = 30/L^5$ (@exr:box-parabola). The operator makes the flat line $\hat T\psi = 2B \times 0.0381$ eV nm² from it. The area under $x(L - x)$ is $L^3/6$. So
$$ \int\psi\,\hat T\psi\,\mathrm{d}x = \qty{0.0381}{eV.nm^2} \times 2B^2 \times \frac{L^3}{6} = \frac{10 \times \qty{0.0381}{eV.nm^2}}{L^2}. $$
For $L = 1$ nm this is 0.381 eV. Level 1 has 0.376 eV.
:::

The parabola costs 1.3 % more than the true lowest function. You can look for a function that costs less than level 1. You will not find one, and Chapter 7 says why and makes a tool of it.

Now we can write the rule for any quantity. In the next section we will need functions with complex numbers. Then one of the two $\psi$ gets a star, $\psi^*$, which means that each i becomes −i. For the real functions of this section the star does nothing.

::: definition def:ope-average (Average of a quantity in a state) {lean="none: each value times its chance, as an area"}
A quantity with the operator $\hat A$ has in the normalized state $\psi$ the average
$$ \langle A\rangle = \int \psi^*\,\hat A\psi\,\mathrm{d}x. $$ {#eq:ope-average}
:::

Try it on the old cases. For the place the operator $\hat x$ multiplies by $x$, and @eq:ope-average becomes @eq:ope-mean-place. For an eigenfunction $\hat A\psi = a\psi$, and the average is $a$ times one. The average is $a$, and the spread is zero, because $\langle A^2\rangle = a^2$. So *in an eigenfunction the quantity has one sharp value.* Each measurement gives $a$. That is why the eigenfunctions matter so much.

## At right angles {#sec:ope-right-angles}

Multiply level 1 by level 2, place by place, and look at the area. In the left half the product is positive and in the right half negative, and both pieces are equal (@fig:ope-two-functions-at-right-angles). The area is zero. Try 1 with 3, or 2 with 3. It is zero each time.

::: figure fig:ope-two-functions-at-right-angles {fig=q1-03-two-functions-at-right-angles width=0.95}
The product of levels 1 and 2, and the product of levels 1 and 3. As much area lies over the axis as under it.
:::

For two arrows the sum of the products of their entries is zero when they stand at right angles. A function is an arrow with endlessly many entries, and the sum has become an area. So we say that these two functions are at right angles, too. The word is *orthogonal*, and the property is **orthogonality**.

In F1 the eigenvectors of a symmetric matrix were at right angles (@der:eig-orthogonal). The reason carries over. A symmetric matrix may change from one arrow to the other in a product. The operator $\hat H$ may do so, too:
$$ \int \phi\,\hat H\psi\,\mathrm{d}x = \int \psi\,\hat H\phi\,\mathrm{d}x $$ {#eq:ope-change-sides}
for two real functions that are zero at the walls. For the part with $V$ this is plain, since a product has no order. For the part with the bend look at the derivative of $\phi\psi' - \psi\phi'$. It is $\phi\psi'' - \psi\phi''$. So the area under $\phi\psi'' - \psi\phi''$ is the value of $\phi\psi' - \psi\phi'$ at the right wall minus the value at the left wall. Both are zero, because both functions are zero there.

::: derivation der:ope-orthogonal (Different levels, right angles) {lean="none: one operator, taken to the left and to the right"}
Let $\hat H\psi_1 = E_1\psi_1$ and $\hat H\psi_2 = E_2\psi_2$. Look at the area under $\psi_1\hat H\psi_2$ in two ways.

*First way.* $\hat H$ acts on $\psi_2$ and gives $E_2\int\psi_1\psi_2\,\mathrm{d}x$.

*Second way.* By @eq:ope-change-sides it may act on $\psi_1$ and gives $E_1\int\psi_1\psi_2\,\mathrm{d}x$.

Both are the same number, so
$$ (E_2 - E_1)\int\psi_1\psi_2\,\mathrm{d}x = 0. $$ {#eq:ope-orthogonal}
If the energies are different, the area must be zero.
:::

The proof did not ask for a flat box. It holds for each well with any floor. If two states have the *same* energy, the proof is silent. Then you may choose the pair so that it is at right angles, as sine and cosine on the ring (@sec:box-ring).

::: remark
**A word that you will meet.** An operator that may change sides in this way is called *Hermitian*, after Charles Hermite. With complex functions one side gets the star. Such an operator has only real eigenvalues, and this is needed: a result on the scale of an instrument is a real number. All operators of quantities that can be measured are of this kind.
:::

::: check chk:ope-operators
1. @fig:ope-check-own-function shows three functions and what an operator makes of each. Which of them are eigenfunctions, and what are the eigenvalues?
2. Is $\mathrm{e}^{-3x}$ an eigenfunction of $\mathrm{d}/\mathrm{d}x$? Is $x^2$?
3. The function $\psi$ is an eigenfunction of $\hat H$ with 2 eV. What is $\hat H(5\psi)$, and what is the energy of the state $5\psi$ after you normalize it?
4. A state has the average energy 0.5 eV in a box with the levels 0.376 and 1.504 eV. Is it an eigenfunction?
:::

::: figure fig:ope-check-own-function {fig=q1-03-check-own-function width=0.95}
For the first question. The full line goes in, and the dashed line comes out.
:::
