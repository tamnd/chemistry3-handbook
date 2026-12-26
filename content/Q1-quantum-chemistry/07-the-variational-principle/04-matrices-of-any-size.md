---
title: Matrices of any size
---

Two functions were better than one. Then why stop at two? This section does the same work with three functions, with twelve, and at last with functions that overlap. It is the longest one of the chapter, and it is the workshop for the rest of the volume. Go through it with a pencil, one part a day if you like.

## A function becomes a list {#sec:gue-list}

A curve has endlessly many points. That is too much for a sheet of paper. But if you agree on a few building blocks $\phi_1, \phi_2, \ldots, \phi_n$, then a curve is only a list of numbers, so much of the first block and so much of the second:
$$ \phi = c_1\phi_1 + c_2\phi_2 + \cdots + c_n\phi_n. $$
Two people who use the same blocks can send each other a function in one line of a letter. The best mixture of the last section was (0.967, 0.255), and nothing more had to be said.

What becomes of an operator? It takes a function and gives a function. In the language of lists it takes a list and gives a list. A thing that does this, in step with each number, is a matrix. F1 calls it a machine for arrows. @fig:gue-grid shows how you fill it. The place in row $a$ and column $b$ holds one area,
$$ H_{ab} = \int\phi_a\,\hat H\phi_b\,\mathrm{d}\tau, $$ {#eq:gue-element}
and it asks: how much do the blocks $a$ and $b$ have to do with each other when the energy looks at them?

::: figure fig:gue-grid {fig=q1-07-matrix-as-a-grid width=1}
The energy matrix as a table of areas. Row $a$ and column $b$ meet at one square, and in it stands one area made from the blocks $a$ and $b$. The table is the same if you mirror it at the diagonal, because the areas $ab$ and $ba$ are equal.
:::

On the diagonal stands the energy of each block by itself. Beside it stand the couplings. Many of them are zero, and it saves hours to see this *before* you compute.

::: example ex:gue-zero-elements (Which squares stay empty?)
Take the box with the step and the states 1, 2, 3 and 4 as blocks. The coupling of $a$ and $b$ is 2 times the area under $\psi_a\psi_b$ over the right half.

*Blocks 1 and 3.* Both are symmetric about the middle, so their product is too. Its area over the whole box is zero, and the two halves are equal. So each half is zero, and $H_{13} = 0$.

*Blocks 1 and 2.* The first is symmetric and the second changes its sign at the middle. The product changes its sign as well. The two halves are opposite, and one of them by itself need not be zero.

*The rule for this step:* two states couple if one has an odd and the other an even number. So
$$ \frac{\mathsf{H}}{E_1} = \begin{pmatrix} 2 & -\qty{0.8488}{} & 0 & \qty{0.3395}{} \\ -\qty{0.8488}{} & 5 & -\qty{0.5093}{} & 0 \\ 0 & -\qty{0.5093}{} & 10 & -\qty{0.7276}{} \\ \qty{0.3395}{} & 0 & -\qty{0.7276}{} & 17 \end{pmatrix}. $$ {#eq:gue-step-matrix}
On the diagonal stands $j^2 + 1$.
:::

::: check chk:gue-elements
1. @fig:gue-which-is-zero has three pairs of functions on a flat floor with a small bump in the middle. For which pair is the coupling through the bump zero? Give the reason without a number.
2. How many different numbers does a symmetric matrix with 12 rows have?
3. In @eq:gue-step-matrix the numbers on the diagonal grow fast, and the others do not. What does this mean for the shares of the high states?
:::

::: figure fig:gue-which-is-zero {fig=q1-07-check-element width=1}
For question 1 of the check. Three pairs of functions, and a bump on the floor in the middle of the box, drawn as a grey band.
:::

## Turn until nothing is left {#sec:gue-turn}

With more blocks the derivation of the last section stays word for word. Move each $c_a$ a little, and demand that the energy does not change. You get one equation for each block, and all of them together are one line, $\mathsf{H}\mathbf{c} = E\,\mathbf{c}$. The lowest eigenvalue is the energy of the best mixture. For two rows a formula gives it. For three rows you would have to solve an equation of the third degree, and for twelve nobody would like to try.

There is a way with a picture. For two rows the best mixture was a *turn* by 14.8° (@fig:gue-circle). After the turn the two new blocks have no coupling any more, and their energies stand on the diagonal. So do this with a large matrix: choose two rows with a coupling, and turn these two blocks until their coupling is zero. Then take the next pair. Each turn spoils a little of what you did before, but the leftovers get smaller and smaller.

::: example ex:gue-three-turns (Three rows by turning)
Take the first three blocks of @eq:gue-step-matrix, as in @fig:gue-turns.

*Turn 1 and 2* by 14.75°. The diagonal becomes 1.7765, 5.2235 and 10. The couplings with block 3 are now −0.130 and −0.493.

*Turn 2 and 3* by 5.8°. The diagonal becomes 1.7765, 5.1733 and 10.0503. What is left is −0.013 and −0.129.

*Turn 1 and 3* by 0.9°. The diagonal is 1.7745, 5.1733 and 10.0523. The only thing left is −0.013.

*Turn 1 and 2* once more, by 0.2°. The energies are 1.7744, 5.1733 and 10.0523, and nothing above 0.001 is left beside the diagonal. After each turn the sum of the diagonal is 17, as at the start.
:::

::: figure fig:gue-turns {fig=q1-07-solve-three-by-three width=1}
Three rows, turned four times. The colour of a square shows how large the number is. Each turn empties the marked pair of squares, and the diagonal takes up what was there.
:::

This is an old and safe way, and a computer does it in the same manner. @fig:gue-coloured shows a table with 12 rows before and after. We take the result as given from now on. When this volume says "solve the matrix", you can always do it with a pencil for two rows, with patience for three, and with a machine for more.

::: figure fig:gue-coloured {fig=q1-07-coloured-matrix width=1}
The matrix of the box with a step for 12 blocks. Left: before, with the pattern of empty squares. Right: after the turns, in the new blocks. Everything stands on the diagonal, and the first square holds 1.7659.
:::

## What one more function can do {#sec:gue-more-functions}

How good does the box with the step get? The right energy is 1.765821 $E_1$.

| Blocks | Lowest energy, $E_1$ | Too high by, $E_1$ |
| --- | --- | --- |
| 1 | 2.0000 | 0.2342 |
| 2 | 1.7765 | 0.0107 |
| 3 | 1.7744 | 0.0086 |
| 4 | 1.7678 | 0.0020 |
| 6 | 1.7665 | 0.0007 |
| 10 | 1.7660 | 0.0002 |

The energy goes down with each new block, sometimes by much and sometimes by nearly nothing. It never goes up. This needs no luck.

::: theorem thm:gue-more-functions (One more function) {lean="none: a lowest value over a larger set; planned for the Lean phase of the volume"}
If you add one more function to the blocks, the lowest energy of the best mixture gets lower or stays the same.
:::

::: proof thm:gue-more-functions
Every mixture of the old blocks is also a mixture of the new ones, with the coefficient zero for the added block. So the best old mixture is still in the race. The new winner is at least as good.
:::

A block of the wrong kind changes nothing. If its coupling to the best mixture is zero, the energy stays (@exr:gue-no-use). And a block that repeats what you have already changes nothing either, but it makes trouble. This brings us to the last tool.

## Functions that overlap {#sec:gue-overlap}

So far the blocks had a favour built in: the product of two different ones had the area zero. The states of a box are like this. The functions of atoms are not. Put a function on one nucleus and a function on the next one, and there is a region where both are large. Even on one atom two bells of different width lie on top of each other.

The area under the product has a name,
$$ S_{ab} = \int\phi_a\phi_b\,\mathrm{d}\tau, $$ {#eq:gue-overlap}
the **overlap integral** or short the overlap. For normalized functions it lies between −1 and 1. One means that the two are the same function. Zero means that they have nothing in common. @fig:gue-overlap shows two functions that move apart.

::: figure fig:gue-overlap {fig=q1-07-overlap-as-an-area width=1}
Two equal bells at three distances. The filled area is the product of the two functions, and its size is the overlap. The overlap falls to zero as they move apart, but it is never gone completely.
:::

What does the overlap change? Only the bottom of the fraction. The area under $\phi^2$ is no longer $c_1^2 + c_2^2$. The mixed terms stay:
$$ \int\phi^2\,\mathrm{d}\tau = c_1^2 + 2c_1c_2S_{12} + c_2^2. $$
Go through @der:gue-two-equations with this new bottom. Moving $c_1$ now gives $2c_1E + 2c_2S_{12}E$ on the left side. So the two equations are
$$ \begin{pmatrix} H_{11} & H_{12} \\ H_{12} & H_{22} \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = E\begin{pmatrix} 1 & S_{12} \\ S_{12} & 1 \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix}. $$ {#eq:gue-two-with-overlap}

There is one such line for each solution. Put all lists of coefficients side by side as the columns of one matrix $\mathsf{C}$, and all energies on the diagonal of a matrix $\mathsf{E}$. Then one short line says everything.

::: law law:gue-secular (Linear variation) {evidence=lab:gue-bells-for-hydrogen lean="none: the slopes of a fraction, as in der:gue-two-equations; planned for the Lean phase of the volume"}
The best mixtures of given functions, and their energies, solve
$$ \mathsf{H}\mathsf{C} = \mathsf{S}\mathsf{C}\mathsf{E}. $$ {#eq:gue-secular}
Here $\mathsf{H}$ is the matrix of the energy integrals, $\mathsf{S}$ the matrix of the overlaps, each column of $\mathsf{C}$ one mixture, and $\mathsf{E}$ has the energies on its diagonal. The lowest one lies at the lowest level of the system or above it.
:::

This is the method of **linear variation**, because the coefficients come into the function in a straight line, each only once. It is the engine under Chapters 10 to 14. For two functions the energies follow from the determinant. A list that is not zero solves @eq:gue-two-with-overlap only if
<!-- chb:allow U003 the overlap is a pure number times an energy -->
$$ (H_{11} - E)(H_{22} - E) - (H_{12} - ES_{12})^2 = 0. $$ {#eq:gue-determinant}

## Two bells by hand {#sec:gue-two-bells}

Now we can do hydrogen with two bells and turn no knob. We choose the widths once and for all, one wide bell with $g$ = 0.2 and one narrow bell with $g$ = 1.3. The matrix finds the heights. The integrals come from the same areas as in @der:gue-one-gaussian. For two normalized bells with the exponents $a$ and $b$ they are
$$ S_{ab} = \left(\frac{2\sqrt{ab}}{a + b}\right)^{3/2}, \qquad \frac{H_{ab}}{E_\mathrm{h}} = S_{ab}\left(\frac{3ab}{a + b} - 2\sqrt{\frac{a + b}{\pi}}\right). $$ {#eq:gue-bell-integrals}
Test them with $a = b = g$. The overlap is 1, and the energy is @eq:gue-bell-energy.

::: example ex:gue-two-bells (Hydrogen from two bells)
*The overlap.* $2\sqrt{0.2 \times 1.3}/1.5 = 0.6799$, and to the power 3/2 it is $S$ = 0.5606.

*The elements* in hartree. $H_{11} = 0.3 - 0.7136 = -0.4136$. This is the wide bell by itself. $H_{22} = 1.95 - 1.8195 = +0.1305$. The narrow bell by itself is not even bound. The mixed one is $H_{12} = 0.5606\,(0.52 - 1.3820) = -0.4832$.

*The equation.* Put these into @eq:gue-determinant and sort by powers of the energy. With $E$ in hartree
$$ \qty{0.6857}{}\,E^2 - \qty{0.2586}{}\,E - \qty{0.2875}{} = 0. $$

*The lower root* is $E = -0.4858$, and the other one is $+0.863$.

*The mixture.* The first row says $(H_{11} - E)\,c_1 = -(H_{12} - ES)\,c_2$, or $0.0722\,c_1 = 0.2109\,c_2$. So there is 2.92 times as much of the wide bell as of the narrow one.
:::

The narrow bell has an energy above zero. As a guess for the atom it is worse than no atom at all. Yet it brings the mixture down from −0.4136 to −0.4858 $E_\mathrm{h}$, by nearly 2 eV. It is not there to be good. It is there to mend the tip, and the wide bell carries it. And compare with the table in @sec:gue-more-bells: the best two bells of all give −0.48581. Our widths were round numbers, and we lost only 0.00001 $E_\mathrm{h}$. That is the valley with the flat bottom again.

## Make them square {#sec:gue-make-square}

There is a second way to the same number, and it shows what an overlap *is*. In the picture of arrows two blocks without overlap are two axes at a right angle. Two blocks with overlap are axes that lean toward each other (@fig:gue-lean). The overlap is the cosine of the angle between them, by the scalar product of F1 (@sec:length-and-angle). Our two bells with $S$ = 0.5606 enclose an angle of 56°.

::: figure fig:gue-lean {fig=q1-07-axes-that-lean width=1}
Functions as arrows of the length one. The overlap is the shadow of one arrow on the other. For the bells with the exponents 0.2 and 1.3 the shadow is 0.561 long, and what stands up from the first arrow is 0.828.
:::

So take away from the second arrow the shadow that it throws on the first. What is left stands at a right angle. Stretch it until its length is one again:
$$ \phi_2' = \frac{\phi_2 - S\,\phi_1}{\sqrt{1 - S^2}}. $$ {#eq:gue-make-square}
Now you have two blocks without overlap, and they can make the same mixtures as before. @fig:gue-square-steps goes through the steps.

::: figure fig:gue-square-steps {fig=q1-07-make-them-square width=1 interactive=make-them-square}
Two leaning axes become a square pair. Step 1: the two arrows. Step 2: the shadow of the second on the first. Step 3: take the shadow away. Step 4: stretch what is left to the length one. Below, the two bells go through the same steps.
:::

::: example ex:gue-two-bells-again (Two bells, the second way)
*The new elements.* Put @eq:gue-make-square into the areas:
$$ H_{12}' = \frac{H_{12} - S H_{11}}{\sqrt{1 - S^2}}, \qquad H_{22}' = \frac{H_{22} - 2S H_{12} + S^2H_{11}}{1 - S^2}. $$
With $S$ = 0.5606 the root is 0.8281. In hartree $H_{12}' = (-0.4832 + 0.2319)/0.8281 = -0.3035$ and $H_{22}' = (0.1305 + 0.5418 - 0.1300)/0.6857 = 0.791$.

*The energies.* Now there is no overlap, and @eq:eig-levels works. The middle is 0.1886, and half of the gap is 0.6022. So the lower level is
$$ \qty{0.1886}{} - \sqrt{\qty{0.6022}{}^2 + \qty{0.3035}{}^2} = \qty{0.1886}{} - \qty{0.6744}{} = -\qty{0.4858}{}. $$
This is the energy of @ex:gue-two-bells.
:::

::: pitfall pit:gue-near-copies (Two blocks that are nearly the same)
Take two bells with the exponents 0.20 and 0.21. Their overlap is 0.99955. The part that stands up is $\sqrt{1 - S^2} = 0.030$. You find it as a difference of two numbers that agree in the first three digits, and then you divide by it. A calculator with few digits gives nonsense, and the "best energy" may even fall below the right one. The principle is not broken. Your areas were. Programs watch the overlaps for this reason and throw out blocks that repeat the others.
:::

::: check chk:gue-overlap
1. Two normalized functions have $S$ = 1. What can you say about the matrix equation?
2. In @ex:gue-two-bells the coefficients stand as 2.92 to 1. Why must you not say that the electron is in the wide bell in $2.92^2/(2.92^2 + 1)$ of all measurements?
3. Two equal functions on two equal atoms have $H_{11} = H_{22}$. Show with a guess for $c_1$ and $c_2$ that the energies are $(H_{11} + H_{12})/(1 + S)$ and $(H_{11} - H_{12})/(1 - S)$.
4. What is the unit of $S_{12}$, and what is the unit of $H_{12}$?
:::

The result of question 3 is worth a line in your notebook. With it the molecule H₂⁺ takes one page (Chapter 10).
