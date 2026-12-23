---
title: Summary
---

A computer begins with a step that is surely wrong. It puts the electrons somewhere, computes their push, finds the orbitals in this push, and goes round until nothing changes (@fig:scf-summary).

::: figure fig:scf-summary {fig=q1-13-summary-method width=1}
The method on one page: the circle, the card that feeds it, the result, and the rest that it never finds.
:::

- *The decision.* Each electron moves in the average cloud of all the others. The orbitals make the push, and the push makes the orbitals (@def:scf-self-consistent).
- *The circle.* Guess, build, solve, compare (@alg:scf-round-trip). The energy comes to rest before the cloud. If the walk swings, take only a part of each new cloud.
- *The energy.* One $h$ for each electron, one $J$ for each pair, and one $-K$ for each pair with equal spins (@law:scf-energy).
- *The equation.* $\mathsf{FC} = \mathsf{SCE}$, where $\mathsf F$ is made from the orbitals (@law:scf-fock, @law:scf-roothaan).
- *The levels.* $-\varepsilon$ is the price of an electron if the others stay as they were (@law:scf-koopmans). Two errors nearly cancel. The levels do not add up to the energy, because each push is in two of them (@law:scf-not-a-sum).
- *The functions.* The product of two bells is one bell. So each integral has a formula, with one function from a table.
- *The result.* With a card of ten numbers and a pencil: −2.8605 $E_\mathrm{h}$ for $\ce{HeH+}$ and −1.1167 $E_\mathrm{h}$ for $\ce{H2}$.
- *The limit.* Good forms of molecules, bonds a little too short, bond energies too small. More functions lead to a limit above the true energy.

## The formulas and their limits

| Formula | Number | It holds when |
| --- | --- | --- |
| $E = 2\sum_a h_a + \sum_{ab}(2J_{ab} - K_{ab})$ | @eq:scf-energy | one determinant, all electrons in full pairs |
| $\mathsf{FC} = \mathsf{SCE}$ | @eq:scf-roothaan | the best orbitals from a fixed set of functions |
| $E = \sum_a(\varepsilon_a + h_a)$ | @eq:scf-half-sum | full pairs, and only when the circle has come to rest |
| $S = \mathrm{e}^{-\mu R^2}$ | @eq:scf-overlap | two normalized bells of equal exponent |
| $T = \mu(3 - 2\mu R^2)S$ | @eq:scf-kinetic | the same |
| $V = -2Z\sqrt{p/\pi}\,S\,F_0(pd^2)$ | @eq:scf-pull | the same; $d$ from the nucleus to the centre of the product |
| $(ab\vert cd) = 2\sqrt{q/\pi}\,S_{ab}S_{cd}\,F_0(qd^2)$ | @eq:scf-push | the same within each pair; $d$ between the two products |

## Symbols

| Symbol | Meaning and unit | Where |
| --- | --- | --- |
| $h_a$ | energy of one electron in $a$: motion and pull of the nuclei, $E_\mathrm{h}$ | @sec:scf-three-kinds |
| $J_{ab}$, $K_{ab}$ | push of two clouds; what equal spins save, $E_\mathrm{h}$ | @sec:scf-three-kinds |
| $\varepsilon_a$ | level: the energy of one electron in $a$ with the whole push on it, $E_\mathrm{h}$ | @sec:scf-price |
| $P_{\lambda\sigma}$ | element of the density matrix, no unit | @def:scf-density-matrix |
| $F_{\mu\nu}$ | element of the Fock matrix, $E_\mathrm{h}$ | @law:scf-fock |
| $(\mu\nu\vert\lambda\sigma)$ | push between the clouds $\phi_\mu\phi_\nu$ and $\phi_\lambda\phi_\sigma$, $E_\mathrm{h}$ | @law:scf-fock |
| $g$, $p$, $\mu$, $q$ | exponent of a bell; of a product; what the distance costs; what two products have together, 1/bohr² | @sec:scf-two-bells |
| $F_0(t)$ | area under $\mathrm{e}^{-tu^2}$ from 0 to 1, no unit | @eq:scf-f0 |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What is self-consistent, and why does it not mean "right"? (@sec:scf-round-trip)
2. How many $J$ and how many $K$ has beryllium? (@sec:scf-three-kinds)
3. Helium has two electrons on −0.918 $E_\mathrm{h}$. Why is its energy not −1.836? (@sec:scf-levels-do-not-add-up)
4. Where is the product of a narrow and a wide bell? (@sec:scf-two-bells)
5. Why has a molecule with two functions six pushes and not sixteen? (@sec:scf-six-numbers)
6. A colleague wants a better bond energy and buys more functions. What do you tell him? (@sec:scf-never)
