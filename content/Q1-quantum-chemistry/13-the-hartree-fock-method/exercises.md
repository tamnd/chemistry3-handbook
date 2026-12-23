---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. All energies are in $E_\mathrm{h}$ and all distances in bohr if nothing else is written. All of this is work on paper.

## First steps

::: exercise exr:scf-next-density {level=1 kind=computation}
A round for $\ce{HeH+}$ ends with $c_1 = 0.8168$ and $c_2 = 0.3163$. The overlap is 0.4508.

- *(a)* Find $P_{11}$, $P_{12}$ and $P_{22}$.
- *(b)* Count the electrons. Do you get 2?
- *(c)* How many of them are at the helium, if each atom gets half of the shared part?
:::

::: exercise exr:scf-energy-from-a-matrix {level=1 kind=computation}
For $\ce{H2}$ at 1.4 bohr all three elements of $\mathsf P$ are 0.6027. The Fock matrix has $F_{11} = F_{22} = -0.3655$ and $F_{12} = -0.5939$. The card is in @fig:scf-card-of-h2.

- *(a)* Compute the energy of the electrons with @eq:scf-energy-from-p, and add the protons.
- *(b)* Compute the level from $\mathsf F$ and the coefficients.
- *(c)* You tell a friend: "Hydrogen has −1.1167 $E_\mathrm{h}$." What does this number not say? Name three things that the friend must know before he uses it.
:::

::: exercise exr:scf-terms-of-carbon {level=1 kind=computation}
Write down the energy of a carbon atom with three full pairs, 1s² 2s² 2p².

- *(a)* How many terms $h$, how many $J$ and how many $K$ are there, each counted once for each electron or pair?
- *(b)* Check with @eq:scf-energy.
- *(c)* In the real carbon atom the last two electrons sit in two different 2p orbitals and have equal spins. How do your three numbers change? Which new term lowers the energy?
:::

::: exercise exr:scf-which-card-is-wrong {level=1 kind=data}
Four cards for $\ce{H2}$ at 1.4 bohr are on the table. Three of them have a copying mistake. Find it without computing an integral, and give the rule that is broken.

| | A | B | C | D |
| --- | --- | --- | --- | --- |
| $S$ | 0.6593 | 1.6593 | 0.6593 | 0.6593 |
| $(11\vert11)$ | 0.7746 | 0.7746 | 0.7746 | 0.7746 |
| $(11\vert22)$ | 0.5697 | 0.5697 | 0.5697 | 0.5697 |
| $(12\vert12)$ | 0.2970 | 0.2970 | 0.6970 | 0.2970 |
| $(11\vert12)$ | 0.4441 | 0.4441 | 0.4441 | −0.4441 |
:::

## Two ideas, or a graph

::: exercise exr:scf-middle-of-a-product {level=2 kind=derivation}
Look again at @eq:scf-product-letters and @eq:scf-one-square.

- *(a)* Multiply out both sides of @eq:scf-one-square and compare the terms with $x^2$, with $x$ and without $x$.
- *(b)* A bell with $g$ = 9 stands at the oxygen and one with $g'$ = 1 at the hydrogen, 1.8 bohr away. Where is the centre of the product?
- *(c)* What happens to the centre and to $\mu$ if $g$ grows without end? Say it in one sentence, without a formula.
:::

::: exercise exr:scf-equal-start {level=2 kind=computation}
Start the rounds for $\ce{HeH+}$ with an orbital that has equal parts at both atoms.

Before you compute: is this start better or worse than "no push", and will the energy of the first cloud lie above or below −4.2275?

- *(a)* All three elements of $\mathsf P$ are equal. Find them from the condition that there are two electrons.
- *(b)* Do one round with the card. Give the energy of the first cloud, the level and the ratio $k$.
- *(c)* Compute the energy of the second cloud. How far is it from the end?
:::

::: exercise exr:scf-hydrogen-at-two-bohr {level=2 kind=computation}
The card of $\ce{H2}$ at 2.0 bohr has $S$ = 0.4628, $H_{11}$ = −0.9544, $H_{12}$ = −0.6294, $(11|11)$ = 0.7746, $(11|22)$ = 0.4595, $(12|12)$ = 0.1352 and $(11|12)$ = 0.2832.

- *(a)* Which of these numbers could you have written down without looking?
- *(b)* Compute the energy of the molecule.
- *(c)* The two bells of @ex:scf-one-of-each gave −0.886 at the same distance. What do the three bells and the narrower function bring, in eV?
:::

::: exercise exr:scf-equal-spins {level=2 kind=derivation views=true}
Two electrons are in the orbitals $a$ and $b$. In state I they have opposite spins, in state II equal spins.

- *(a)* In symbols: write the push for both states.
- *(b)* In a picture: draw two places on a line. Orbital $a$ is large at the left place and $b$ at the right one, and both are small, but not zero, at the other place. For each state, mark how often you find both electrons at the *same* place.
- *(c)* In words, and without the word "exchange": why is the push in state II smaller?
- *(d)* When is there no difference between the two states?
:::

::: exercise exr:scf-prices-of-water {level=2 kind=data}
One determinant for water with the set cc-pVTZ has the levels −36.61, −19.30, −15.72 and −13.73 eV, and one far below at −559.33 eV. Light takes electrons out of water at 32.4, 18.72, 14.82 and 12.62 eV [@marie2024] (@fig:scf-ionize-water).

- *(a)* Compute the four misses in eV and in percent. On which side are they?
- *(b)* Two errors of the theorem pull against each other. Which one wins in water?
- *(c)* With 115 functions in place of 58 the levels are −36.71, −19.43, −15.83 and −13.83 eV. Does the larger set repair the misses?
- *(d)* The order of the levels is right. Give one use of the calculation for which this is enough.
:::

::: figure fig:scf-ionize-water {fig=q1-13-problem-ionize-water width=1}
For @exr:scf-prices-of-water. Four prices of the electrons of water, computed with fixed orbitals and measured.
:::

::: exercise exr:scf-three-starts {level=2 kind=data views=true}
@fig:scf-three-starts has four walks for $\ce{HeH+}$. Three of them start from different clouds and take the lower orbital in each round. The fourth takes the *upper* one each time.

- *(a)* From the graph: where do the four walks end, and after how many rounds?
- *(b)* The fourth walk comes to rest as well. So its orbital makes the push that makes the orbital. Is it self-consistent? Is it the state that you want?
- *(c)* Change the view. Draw the cloud of the fourth end along the axis. It has 0.12 electrons at the helium, and its function changes sign between the nuclei.
- *(d)* A program prints "converged". What would you still check?
:::

::: figure fig:scf-three-starts {fig=q1-13-problem-start-from-nothing width=1}
For @exr:scf-three-starts. The energy of the electrons of $\ce{HeH+}$, round by round, for four walks.
:::

::: exercise exr:scf-size-of-the-job {level=2 kind=estimation}
With $N$ functions there are about $N^4/8$ different pushes (@fig:scf-size-of-the-job).

- *(a)* Guess first: how many functions can a laptop with 16 GB of memory hold, if each number takes 8 bytes? Then compute.
- *(b)* You double the length of a molecule. By which factor does the number of pushes grow?
- *(c)* A program computes ten million of them in a second. How long does it need for $N$ = 1000? And does it have to do so in each round?
:::

::: figure fig:scf-size-of-the-job {fig=q1-13-problem-size-of-the-job width=1}
For @exr:scf-size-of-the-job. The number of different pushes against the number of functions. Both scales are logarithmic.
:::

## An evening

::: exercise exr:scf-overlap-of-two-bells {level=3 kind=derivation}
Two normalized bells have *different* exponents $g$ and $g'$ and the distance $R$.

- *(a)* Show that
$$ S = \left(\frac{2\sqrt{gg'}}{g + g'}\right)^{3/2}\mathrm{e}^{-\mu R^2}. $$
- *(b)* Check that this gives @eq:scf-overlap for $g = g'$.
- *(c)* Two bells stand at the same place, and one is four times as narrow in $g$ as the other. What is their overlap? Why is it not 1?
:::

::: exercise exr:scf-how-many-pushes {level=3 kind=derivation}
How many *different* pushes are there for $N$ functions?

- *(a)* Find the number of different products $\phi_\mu\phi_\nu$.
- *(b)* Find the number of pushes, and test your formula with $N = 1$ and $N = 2$.
- *(c)* Show that for a large $N$ it is nearly $N^4/8$. How large is the error of this short form for $N$ = 7?
- *(d)* Why does $\ce{H2}$ need only four and not six?
:::

::: exercise exr:scf-helium-two-plus {level=3 kind=computation}
Two helium nuclei share two electrons, $\ce{He2^{2+}}$. Take the helium function of our card at both. At 1.3 bohr the card is $S$ = 0.4071, $H_{11}$ = −3.4889, $H_{12}$ = −1.8658, $(11|11)$ = 1.3072, $(11|22)$ = 0.7237, $(12|12)$ = 0.1720 and $(11|12)$ = 0.4073.

- *(a)* Compute the energy with the nuclei.
- *(b)* At 1.2 bohr the same way gives −3.5107 and at 1.4 bohr −3.5188. What does this tell you about 1.3 bohr?
- *(c)* Two separate ions $\ce{He+}$ have $2 \cdot (-1.9755) = -3.9510$ in this function. Compare. Is the molecule bound?
- *(d)* At 4 bohr the determinant gives −3.187. Two ions $\ce{He+}$ that push each other as two points have $-3.951 + 1/4$ there. Which of the two do you believe, and what does it mean for the hill between 1.3 bohr and far away?
:::

::: exercise exr:scf-sum-of-levels {level=3 kind=derivation}
All electrons are in full pairs.

- *(a)* Start with $\varepsilon_a = h_a + \sum_b(2J_{ab} - K_{ab})$ and derive @eq:scf-half-sum from @eq:scf-energy.
- *(b)* Test it with beryllium: $\varepsilon$ = −4.7326 and −0.3093, $h$ = −7.9421 and −1.5890.
- *(c)* For a neutral atom the sum of all levels, one for each electron, lies *above* the energy. Is this always so?
- *(d)* Take one electron out of $a$ and keep the orbitals. Show with @eq:scf-energy that the energy changes by $-\varepsilon_a$.
:::

::: exercise exr:scf-program-for-lithium {level=3 kind=context}
A student wants to change the program of @sec:scf-program so that it can do lithium, with two electrons of spin ↑ and one of spin ↓. Do not write a program. Write the steps for him, in numbered sentences.

- *(a)* There are now two density tables, one for each direction of spin. What are the elements of each?
- *(b)* Which part of the push does an electron with spin ↑ feel from *all* others, and which part only from those with its own spin? Write $\mathsf F_\uparrow$ in the way of @eq:scf-fock.
- *(c)* What has to be the same in the end, for the program to stop?
- *(d)* With a large set the two 1s levels come out as −2.487 and −2.469. Which one belongs to spin ↑, and why?
:::
