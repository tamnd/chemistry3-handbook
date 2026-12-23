---
title: Symmetric matrices
---

Draw two pairs of arrows on squared paper. The first pair is (1, 1) and (1, −1), from the pendulums. The second pair is (3, −4) and (0, 1), the two parts of the flask that die. Now lay the corner of a sheet of paper on each pair. It fits the first and not the second. Try the arrows of your other matrices, and you will see that the corner fits whenever each number has an equal one on the other side of the diagonal.

## A right angle for free {#sec:eig-symmetric}

A matrix is called *symmetric* if it does not change when you exchange rows and columns. In @fig:eig-fold you can fold the table along its diagonal, and equal numbers come to lie on each other. The table counts what one thing does to another. So it is symmetric if each does to the other what the other does to it. The string pulls both pendulums with the same force, one to the left and one to the right. In the chain, A makes B but B makes no A.

::: figure fig:eig-fold {fig=f1-09-fold width=1}
Three tables of this chapter, with a fold along the diagonal. In the first two each number meets an equal one. In the third 0.20 meets a zero.
:::

::: derivation der:eig-orthogonal (Why the corner fits)
*Step 1. A symmetric matrix can change sides.* Let $\mathbf{u}$ and $\mathbf{v}$ be two arrows. Send $\mathbf{v}$ through the matrix with the rows $(a, b)$ and $(b, d)$, and take the scalar product with $\mathbf{u}$:
$$ \mathbf{u}\cdot(\mathsf{M}\mathbf{v}) = a\,u_1v_1 + b\,(u_1v_2 + u_2v_1) + d\,u_2v_2. $$
Exchange $\mathbf{u}$ and $\mathbf{v}$ on the right. Nothing changes, because $b$ stands before both products. So $\mathbf{u}\cdot(\mathsf{M}\mathbf{v}) = (\mathsf{M}\mathbf{u})\cdot\mathbf{v}$.

<!-- chb:allow U003 the arrows and the matrix are pure numbers here, and n counts orbitals -->
*Step 2. Put in two eigenvectors.* Let $\mathsf{M}\mathbf{u} = \lambda_1\,\mathbf{u}$ and $\mathsf{M}\mathbf{v} = \lambda_2\,\mathbf{v}$. Then the left side is $\lambda_2\,\mathbf{u}\cdot\mathbf{v}$, and the right side is $\lambda_1\,\mathbf{u}\cdot\mathbf{v}$.

*Step 3. Subtract.*
$$ (\lambda_1 - \lambda_2)\,\mathbf{u}\cdot\mathbf{v} = 0. $$ {#eq:eig-orthogonal}
If the two eigenvalues are different, the scalar product is zero. By @sec:vec-length this is a right angle.
:::

Step 1 is the same for a table with three rows or with thirty: each number beside the diagonal has a partner of the same size. So the corner fits there too, with three arrows like the edges of a box. @fig:eig-right-angle-pair shows the two cases side by side.

::: lean der:eig-orthogonal
**A computer checked this.** Lean checked this for a symmetric matrix of real numbers with any number of rows. Two eigenvectors with different eigenvalues have the scalar product zero. When two eigenvalues are equal, the proof says nothing about their directions.
:::

::: figure fig:eig-right-angle-pair {fig=f1-09-right-angle-pair width=1}
Left: a circle of arrows and its image under the symmetric matrix of the two unequal orbitals. The image is an ellipse, and both eigenvectors lie along its axes. Right: the same for A and B in the chain. The two eigenvectors are 37° apart, and the axes of the ellipse do not show them. The ellipse on the right is drawn about seven times too large against its circle.
:::

And there is more for free. In @eq:eig-levels we had a sum of two squares under the root, and such a sum is never negative. So a symmetric table with two rows *always* has its two eigenvalues. A turn by 90° has none, because it leaves no arrow on its line. For larger tables the proof needs other tools, and you find it in math3:A1. We state the result.

::: theorem thm:eig-spectral (What a symmetric matrix guarantees) {lean="none: a theorem that the library Mathlib has, and this chapter uses it"}
Let a symmetric matrix have $n$ rows and real numbers. Then it has $n$ eigenvectors, each at a right angle to all the others. All its eigenvalues are real.
:::

For a chemist this is a promise. A molecule with $n$ orbitals that couple has $n$ levels, and none is missing. A molecule with $n$ masses on springs has its full number of motions, and none is missing here either. (The table of the places in carbon dioxide does not look symmetric, because the masses are different. It becomes symmetric if you count each place in a unit that contains the root of the mass. Volume Q1 does this.)

## Shares by shadows {#sec:eig-shadows}

What is a right angle good for? It saves work. In @ex:eig-rates we had to solve three equations to split a start into its parts. Now look at @fig:eig-split-a-start. If the two directions stand at a right angle, each part is the shadow of the start on its direction. You know the shadow from Chapter 8. It is a scalar product:
$$ \text{share of } \mathbf{v} = \frac{\mathbf{v}\cdot\mathbf{s}}{\mathbf{v}\cdot\mathbf{v}}. $$ {#eq:eig-shadow}
Here $\mathbf{s}$ is the start. Each share is computed by itself. You need not know the other directions at all.

::: figure fig:eig-split-a-start {fig=f1-09-split-a-start width=1}
The start (5, 1) as a sum. Left: the directions of the pendulums. The two shadows, put together, give the start. Right: the directions of the chain. The shadows, put together, end somewhere else.
:::

::: example ex:eig-shadow (Two pendulums with a push)
The pendulums start at 5 cm and 1 cm. How much of each mode is in this start?

*Together.* (1, 1) · (5, 1) = 6, and (1, 1) · (1, 1) = 2. The share is 3.

*Against each other.* (1, −1) · (5, 1) = 4, and again we divide by 2. The share is 2.

*Check.* 3 (1, 1) + 2 (1, −1) = (5, 1).

*Now with squares.* The start has the square 5² + 1² = 26. The parts are (3, 3) and (2, −2), with the squares 18 and 8. Their sum is 26. This is Pythagoras, and it needs the right angle.
:::

The last line is why the shares of an electron in @ex:eig-unequal made sense. We took squares and divided by their sum. This gives parts that add up to 1 only if the directions stand at right angles to each other. The energy of a swinging molecule can be shared out among its modes in the same way. For the flask with A, B and C there is no such account.

::: pitfall pit:eig-shadow (Shadows in a flask)
Do not use @eq:eig-shadow for the chain of reactions. The shadow of (100, 0) on (3, −4) is 300/25 = 12 times this arrow, and the right number is 33.3. In a table that is not symmetric, you have to solve the equations. Look at the table before you look for the short way.
:::

## Three and four in a row {#sec:eig-chains}

In ethene two carbon atoms stand side by side, each with one of these orbitals. What if there are three in a row? That happens in the allyl cation, C₃H₅⁺, which you meet in Volume O1. Each orbital couples with its neighbour, and the first and the third do not touch. We count energies from $E_0$, in units of $\beta$. Then the table has zeros on the diagonal and ones beside it:
$$ \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}. $$ {#eq:eig-three}

::: example ex:eig-allyl (Three in a row, and four)
*Three.* Let $x$ be the eigenvalue. The three rows say
$$ c_2 = x\,c_1, \qquad c_1 + c_3 = x\,c_2, \qquad c_2 = x\,c_3. $$
The first and the third row give $x\,c_1 = x\,c_3$. So there are two ways out. Either $x = 0$. Then $c_2 = 0$ and $c_3 = -c_1$, and the arrow is (1, 0, −1). Or $c_3 = c_1$. Then the middle row says $2c_1 = x\,c_2 = x^2c_1$, so $x = \pm\sqrt{2}$, and the arrows are (1, √2, 1) and (1, −√2, 1).

*Test the corner.* (1, √2, 1) · (1, −√2, 1) = 1 − 2 + 1 = 0, and (1, √2, 1) · (1, 0, −1) = 1 − 1 = 0.

*Four.* The chain looks the same from both ends. So each arrow has equal or opposite numbers at places that are mirror images: $c_4 = \pm c_1$ and $c_3 = \pm c_2$, with the same sign. The first row says $c_2 = x\,c_1$. The second says $c_1 + c_3 = x\,c_2$, or $c_1 = (x \mp 1)\,c_2$. Together
$$ x\,(x \mp 1) = 1. $$
With the upper sign $x$ is 1.618 or −0.618. With the lower one it is 0.618 or −1.618.
:::

Since $\beta$ is negative, the largest $x$ is the lowest level. @fig:eig-allyl-butadiene has the levels for two, three and four. Here you did not need a determinant with three rows. The look from both ends did the work, and Volume F7 makes a method of this look. (A table that counts only neighbours, all with the same coupling, is called the [Hückel method]{.idx} in chemistry.)

::: figure fig:eig-allyl-butadiene {fig=f1-09-allyl-butadiene width=1}
The levels of two, three and four equal orbitals in a row, and the arrow of each level as bars up and down. The numbers are the eigenvalues $x$. The electrons are drawn for the neutral molecules ethene and buta-1,3-diene and for the allyl radical.
:::

Now read the pictures as a chemist. The allyl radical has three electrons. Two fill the lowest level, and the third sits in the level with $x = 0$. Its arrow is (1, 0, −1), and the squares are 1, 0 and 1. So this electron is at the two ends, half and half, and never in the middle. When the radical meets a partner, it holds out an end. And in the cation this level is empty. The missing electron is missing at the ends too. A drawing with one double bond can show the plus sign at one end only, and so chemists draw two of them. The matrix needs one.

Butadiene has four electrons, two at 1.618 and two at 0.618. The sum is 2 · 1.618 + 2 · 0.618 = 4.472, in units of $|\beta|$. Two single molecules of ethene have 4 · 1 = 4. So the coupling between the two double bonds brings another 0.472. Two double bonds that stand next to each other notice each other.

One thing is left to see. Draw the numbers of an arrow as beads, as in @fig:eig-string-of-beads. They lie on a wave. The lowest level has half a wave, the next one two halves, and so on, like the tones of a string of a guitar. This is so for every length. With the sine curves you can even write down the levels of a chain of $n$ without a matrix:
<!-- chb:allow U003, U004 the arrows and the matrix are pure numbers here, and n counts orbitals -->
$$ x_j = 2\cos\frac{j\,\pi}{n + 1}, \qquad j = 1, 2, \ldots, n. $$ {#eq:eig-long-chain}
For $n = 3$ and $j = 1$ this is 2 cos 45° = 1.414, and for $n = 4$ it is 2 cos 36° = 1.618.

::: figure fig:eig-string-of-beads {fig=f1-09-string-of-beads width=1}
The four arrows of a chain of four, as beads on a string that is held at both ends one step outside. The dashed curves are half a wave, two halves, three and four. Each bead sits on its curve.
:::

@fig:eig-long-chains shows what becomes of it. A longer chain has more levels in the same strip, so they come closer. The step from the highest filled level to the lowest empty one gets shorter: 2 for two atoms, 1.24 for four, 0.89 for six. An electron needs less energy for this step, and light of a longer wave is enough. That is one part of the answer why a carrot is orange. Volume Q1 looks at a row of dyes that get longer, and measures how far the idea goes. If you let the chain grow without end, the levels fill the strip. A strip full of levels is what you find in a metal.

::: figure fig:eig-long-chains {fig=f1-09-long-chains width=1}
All levels of the chains with 1 to 12 orbitals. The full marks are the filled levels if each place brings one electron, and a half-filled level has a ring. No level leaves the strip between −2 and 2.
:::

::: check chk:eig-chains
1. Which of these tables is symmetric? Rows (2, 5), (5, −1); rows (2, 5), (−5, 2); rows (0, 3), (3, 0).
2. A symmetric matrix with two rows has the eigenvector (2, 1). Find the other one without the matrix.
3. Split the start (4, 0) of @sec:eig-beats with @eq:eig-shadow.
4. An electron of the allyl radical is put at the first atom, (1, 0, 0). Split this start into the three arrows of @ex:eig-allyl. What are the three shares of the square?
5. Use @eq:eig-long-chain for $n = 5$. Which level lies at zero, and at which places is its electron never?
:::

Here the chapter closes its circle. It began with two bonds that are equal and have two numbers. In the end it is about waves on a string of atoms. How do you add waves, take them apart again, and find each tone in a sum? Chapter 10 does this, with shadows on arrows that have thousands of components.
