---
title: A card of numbers
---

Many people meet this subject as a page full of sums over four indices and close the book. So count first. How many different numbers does a molecule with two functions need for all its pushes? The answer is six, and they fit on a card.

## Three bells for each function {#sec:scf-three-bells}

::: definition def:scf-basis-set (Basis set) {concept=basis-set lean="none: a word for a list of functions"}
The fixed functions from which all orbitals of a calculation are mixed are its **basis set**.
:::

Our set is one of the smallest. Each atom gets one function, and each function is a mixture of three bells that copies $\mathrm{e}^{-\zeta r}$. The weights come from a fit, done once for $\zeta = 1$. The method of this family was first proposed by John Pople, and the set with three bells has the name STO-3G [@wikipediastong2026].

| Bell | Exponent for $\zeta$ = 1 | Weight |
| --- | --- | --- |
| narrow | 2.22766 | 0.154329 |
| middle | 0.405771 | 0.535328 |
| wide | 0.109818 | 0.444635 |

And for another $\zeta$? Make the function narrower by the factor $\zeta$, and each bell gets narrower by the same factor. So each exponent is multiplied by $\zeta^2$, and the weights stay. One fit serves for all atoms.

In a molecule the best $\zeta$ is a little larger than in the single atom, because the bond pulls the cloud together. For hydrogen in molecules people take $\zeta$ = 1.24 in place of 1. For our helium we take the 1.6875 of Chapter 8, also times 1.24, which is 2.0925. Remember this choice. It is one of two places where we chose a number and could have chosen another one. The choice is not our own idea. This ion, with these two numbers and three bells for each function, is the well-known worked example in the textbook *Modern Quantum Chemistry* of Attila Szabo and Neil Ostlund. We did not open the book, and we computed all numbers of the example anew.

## Sixteen pushes, six numbers {#sec:scf-six-numbers}

Number the functions: 1 is at the helium and 2 at the hydrogen. A push needs four places, $(\mu\nu|\lambda\sigma)$, and each of them can be 1 or 2. This makes $2^4 = 16$ integrals. But many of them are the same thing with another name.

- $\phi_1\phi_2$ is the same product as $\phi_2\phi_1$. You may exchange the two letters before the line, or the two behind it.
- The push of cloud A on cloud B is the push of B on A. You may exchange the two sides of the line.

::: figure fig:scf-symmetry-of-indices {fig=q1-13-symmetry-of-indices width=1}
Three exchanges change nothing: inside the left pair, inside the right pair, and the two pairs as a whole. The integral $(12|11)$ therefore has four names.
:::

With two functions there are three different clouds: 11, 22 and 12. The number of pushes is the number of pairs of these three, with each one paired with itself as well: $3 + 2 + 1 = 6$ (@fig:scf-six-numbers).

::: figure fig:scf-six-numbers {fig=q1-13-six-numbers-for-heh width=1}
All sixteen pushes of $\ce{HeH+}$ in a square of four by four. The rows are the cloud of electron 1, the columns the cloud of electron 2. Equal colours are equal numbers, and there are six colours.
:::

What are these six, in words? $(11|11)$ and $(22|22)$ are two electrons in the same function. $(11|22)$ is one electron at each atom. $(12|12)$ is the cloud between the atoms with itself, and $(11|12)$ and $(22|12)$ are this cloud with one of the atoms. You computed one of each sort in @ex:scf-one-of-each.

::: remark rem:scf-two-orders (Two ways to write a push)
In this volume the two letters before the line belong to electron 1, and those behind it to electron 2. This is the order of the chemists. Physicists write $\langle ac|bd\rangle$, with the two *functions of the left side* first. The same number is $(ab|cd)$ in one book and $\langle ac|bd\rangle$ in the other. Look which bracket a book uses before you copy a formula.
:::

## The card {#sec:scf-the-card}

Here is the card for our molecule. The distance is 1.4632 bohr, or 77.4 pm. Behind each push stand $3^4 = 81$ integrals over four single bells, each of the kind that you did by hand. A program added them up.

::: figure fig:scf-card-of-heh {fig=q1-13-card-of-heh width=1}
The card of $\ce{HeH+}$. Function 1 is at the helium, with $\zeta$ = 2.0925. Function 2 is at the hydrogen, with $\zeta$ = 1.24. All energies are in $E_\mathrm{h}$.
:::

The first matrix has the energy of one electron with the two nuclei and nobody else. It is a sum of the first three kinds.

::: example ex:scf-heh-first-matrix (The first matrix)
*Where do $H_{11}$, $H_{12}$ and $H_{22}$ of the card come from?*

*At the helium.* The motion costs 2.1643 $E_\mathrm{h}$. The pull of the own nucleus, with charge number 2, gives −4.1398, and the pull of the proton −0.6772.
$$ H_{11} = \qty{2.1643}{} - \qty{4.1398}{} - \qty{0.6772}{} = -\qty{2.6527}{} $$

*Between the two.* The motion is 0.1670, and the pulls are −1.1029 from the helium and −0.4113 from the proton.
$$ H_{12} = \qty{0.1670}{} - \qty{1.1029}{} - \qty{0.4113}{} = -\qty{1.3472}{} $$

*At the hydrogen.*
$$ H_{22} = \qty{0.7600}{} - \qty{1.2266}{} - \qty{1.2652}{} = -\qty{1.7318}{} $$

*Check.* The last line has a surprise. The pull of the helium nucleus on an electron at the *hydrogen*, −1.2652, is larger than the pull of its own proton, −1.2266. The helium is farther away, but it has twice the charge. So even a single electron would sit lower at the helium: $H_{11}$ is the lowest of the three.
:::

The card of $\ce{H2}$ is shorter. The two atoms are equal, so 1 and 2 can change places as well, and the six pushes become four (@fig:scf-card-of-h2).

::: figure fig:scf-card-of-h2 {fig=q1-13-card-of-h2 width=1}
The card of $\ce{H2}$ at 1.4 bohr, or 74.1 pm. Both functions have $\zeta$ = 1.24. All energies are in $E_\mathrm{h}$.
:::

A good habit when you get a card from somebody else is to look at it before you use it. The overlap must lie between 0 and 1. All six pushes of our functions are positive. $(12|12)$ is smaller than $(11|22)$, because the cloud between two atoms has less in it. And the two pushes on one atom are larger the narrower the function: here 1.3072 at the helium and 0.7746 at the hydrogen, in the ratio of the two $\zeta$. A copying mistake that breaks one of these rules shows at once.

::: check chk:scf-card
1. Use @fig:scf-check-card. Which number is $(21|22)$? Which one is $(22|11)$? Which one is $(21|12)$?
2. How many of the sixteen integrals are equal to $(11|12)$?
3. You make both functions of $\ce{H2}$ narrower by the factor 2 and the distance shorter by the same factor. What happens to $S$? What happens to $(11|11)$?
4. A molecule has three functions. How many different products $\phi_\mu\phi_\nu$ are there, and how many different pushes?
:::

::: figure fig:scf-check-card {fig=q1-13-check-card width=0.95}
For question 1 of @chk:scf-card. The six pushes of $\ce{HeH+}$, with their names in one form only.
:::
