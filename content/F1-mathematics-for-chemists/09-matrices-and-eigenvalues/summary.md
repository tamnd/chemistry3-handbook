---
title: Summary
---

Two equal bonds, and two numbers in the table: 1,333 and 2,349 cm⁻¹. Where does the second number come from? Each number belongs to a motion of the whole molecule, and the two motions are the arrows that a small table of numbers keeps. @fig:eig-chapter-map puts the four tables of this chapter side by side. The question to them was always the same one. *Which arrows keep their direction?*

::: figure fig:eig-chapter-map {fig=f1-09-chapter-map width=1}
Four tables, the two directions that each one keeps, and what the eigenvalue means. Only the symmetric ones have a right angle.
:::

- *A matrix is a machine.* It takes an arrow and gives an arrow. Its columns are what becomes of (1, 0) and (0, 1), and everything else follows from them (@def:eig-matrix).
- *Two machines in a row* are one machine, and the first step stands on the right. The order counts (@def:eig-product).
- *Directions that stay.* An eigenvector only gets a factor, and the factor is its eigenvalue (@def:eig-value). To find them by hand, take the sum and the product of the eigenvalues, one row for the arrow, and then put the arrow back.
- *Split, multiply, add.* Write a start as a sum of arrows that stay. Then each part goes on by itself, and many steps are as easy as one.
- *Vibrations.* In a normal mode all parts swing with one frequency (@def:eig-mode). Two equal bonds with a shared atom have a symmetric and an antisymmetric stretch.
- *Reactions.* The eigenvalues are paces with a minus, and zero is the state of rest. The part nearest to zero dies last and rules the end.
- *Orbitals.* A coupling pushes two levels apart, and the mean stays. The nearer the two partners are in energy, the more evenly they share.
- *Symmetric tables* have all their directions, at right angles. Then each share of a start is a shadow and can be computed by itself (@thm:eig-spectral).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $\mathsf{M}\mathbf{v} = \lambda\mathbf{v}$ | @eq:eig-value | $\mathbf{v}$ is not the zero arrow |
| $\lambda^2 - (a + d)\lambda + (ad - bc) = 0$ | @eq:eig-quadratic | two rows and two columns |
| $\omega_\mathrm{s}^2 = k/m_\mathrm{O}$, and $\omega_\mathrm{a}^2$ with $2/m_\mathrm{C}$ more | @eq:eig-co2-modes | small steps on one line, equal bonds, no coupling but the shared atom |
| [B] in A → B → C | @eq:eig-chain-b | first order, pure A at the start, $k_1$ not equal to $k_2$ |
| two levels from two | @eq:eig-levels | one coupling, and the overlap is left out |
| share = shadow | @eq:eig-shadow | the matrix is symmetric |
| $x_j = 2\cos\bigl(j\pi/(n + 1)\bigr)$ | @eq:eig-long-chain | $n$ equal orbitals in a row, and only neighbours couple |

The first, the second and the sixth line are mathematics. In the others the table came from chemistry, and it is only as good as the thought behind it. The springs of $\ce{CO2}$ missed by 9 %, with the algebra all right.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\mathsf{M}$ | a matrix; its numbers can have units | @sec:eig-columns |
| $\lambda$ | eigenvalue, unit of the numbers in the matrix | @sec:eig-stay |
| $\omega_0^2$, $\kappa$ | pull of the earth and pull of the string, s⁻² | @sec:eig-sum |
| $s_1$, $s_2$ | how much longer than normal a bond is, m | @sec:eig-co2 |
| $k$ | in Section 9.3 the stiffness of a bond, N/m; in Section 9.4 a rate constant, min⁻¹ | @sec:eig-co2, @sec:eig-rate-table |
| $\tilde\nu$ | wavenumber, cm⁻¹ | @sec:eig-test |
| $\beta$ | coupling of two orbitals, an energy; for the sugar only a name | @sec:eig-levels |
| $x$ | level of a chain, counted from $E_0$ in units of $\beta$ | @sec:eig-chains |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Where in a matrix do you see what becomes of the arrow (0, 1)? (@sec:eig-columns)
2. The rows are (2, 1) and (1, 2). Find both arrows that stay, and check them. (@sec:eig-way)
3. Two equal pendulums hang on a string, and one is let go. Why does its swing go over to the other one and come back? (@sec:eig-beats)
4. In a flask with ten substances you know all eigenvalues. Which one tells you when to come back? (@sec:eig-fast-dies)
5. Four electrons and two equal levels: why is nothing gained? (@sec:eig-equal)
6. When may you find the parts of a start with shadows, and when must you solve the equations? (@sec:eig-shadows)
