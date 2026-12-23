---
title: Summary
---

Look at @fig:nud-summary. Can you tell the chapter with these four pictures and without a formula?

::: figure fig:nud-summary {fig=q1-09-summary-small width=1}
An old cloud on a new floor, two levels that push each other, a cloud that leans in a field, and two equal levels that part like scissors.
:::

- *Keep the old answer.* Write the operator as the solved problem and a disturbance (@eq:nud-split). Then ask what the disturbance adds.
- *First order.* It is the average of the disturbance in the old state (@law:nud-first-order). For the lowest level this is never too low.
- *Where the cloud is.* A bump on a node does nearly nothing (@sec:nud-where). An average can also be zero because of the shape, as it is for a round cloud in a field.
- *One neighbour.* A neighbour at the distance $D$ with the coupling $b$ mixes in with the share $-b/D$ and shifts the level by $b^2/D$ (@der:nud-one-neighbour).
- *The half.* The cloud gains twice the shift and pays half of the gain for the mixing (@sec:nud-half).
- *The sign.* Neighbours push a level away from themselves. So the second order lowers the lowest level, for each disturbance (@sec:nud-always-down).
- *Softness.* An atom gets its dipole only in the field. So its energy falls with the square of the field, and the polarizability of hydrogen is $4.5\,a_0^3$ (@eq:nud-hydrogen).
- *Equal levels.* They mix half and half at once, and they split with the first power of the disturbance. Solve their small matrix first (@sec:nud-full-mixing).
- *Small against the gap.* Compare each coupling with the distance of the levels that it joins, and with nothing else (@prop:nud-small).
- *When to stop.* Even for a small disturbance the series can turn bad. The smallest term is the place to stop, and it tells you the error (@sec:nud-turns-bad).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $E^{(1)} = \int\psi_0\,\hat H'\,\psi_0\,\mathrm{d}\tau$ | @eq:nud-first-order | the state has its level for itself |
| $c_j = -\frac{H'_{j0}}{E_j - E_0}$ | @eq:nud-shares | each share is small |
| $E^{(2)} = -\sum_j\frac{\lvert H'_{j0}\rvert^2}{E_j - E_0}$ | @eq:nud-second-order | the same, and the sum runs over free states too |
| $\sqrt{(D/2)^2 + b^2} - \tfrac D2$ | @eq:nud-exact-two | two levels only, for any size of $b$ |
| $E - E_0 = -\tfrac12\alpha_\mathrm{p}\mathcal{E}^2$, $\mu = \alpha_\mathrm{p}\mathcal{E}$ | @eq:nud-polarizability | weak field, the same in the whole atom, no dipole before |
| $\frac{\alpha_\mathrm{p}}{4\pi\varepsilon_0} = \tfrac92a_0^3$ | @eq:nud-hydrogen | first level of hydrogen, proton as a point at rest |
| $\Delta E = \pm3F$ in hartree | @eq:nud-minus-three | second level of hydrogen, $F$ in units of $\qty{5.142e11}{V/m}$, coupling larger than the fine gaps |
| $\frac{E}{E_\mathrm{h}} = -Z^2 + \tfrac58Z - 0.1577 + \frac{0.0087}{Z}$ | @eq:nud-family | two electrons at a nucleus, $Z \ge 2$, no relativity |

Three numbers are worth knowing by heart: $4.5\,a_0^3$ or 0.67 Å³ for the softness of hydrogen, 1.6 meV for the shift of its second level in $10^7$ V/m, and one quarter for the share at which the second order is off by 6 percent.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\hat H_0$, $\hat H'$ | the solved problem, and the disturbance | @eq:nud-split |
| $E^{(1)}$, $E^{(2)}$ | first and second order of the energy, J, eV or $E_\mathrm{h}$ | @law:nud-first-order |
| $H'_{j0}$ | coupling of the states $j$ and 0 by the disturbance | @eq:nud-coupling |
| $b$, $D$ | coupling and distance of two levels | @der:nud-one-neighbour |
| $c_j$ | share of the state $j$ that is mixed in | @eq:nud-shares |
| $\mathcal{E}$ | electric field, V/m | @eq:nud-field |
| $F$ | the same field in units of $5.142\times10^{11}$ V/m | @der:nud-exact-cloud |
| $\alpha_\mathrm{p}$ | polarizability; $\alpha_\mathrm{p}/(4\pi\varepsilon_0)$ is a volume, $a_0^3$ or Å³ | @def:nud-polarizability |
| $\mu$ | dipole moment, C m or debye | @def:nud-polarizability |
| $\chi$ | change of the function in first order | @eq:nud-one-equation |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What does the first order need to know about the electron, and what does it not know? (@sec:nud-where)
2. A level has one neighbour above it. In which direction does it move, and what are the two things that decide how far? (@sec:nud-one-neighbour)
3. Why does a hydrogen atom in a field have half of the energy that you would expect from its dipole? (@sec:nud-half)
4. Why does a balloon pull at a piece of paper, whatever the sign of its charge is? (@sec:nud-how-small)
5. The first level of hydrogen shifts with the square of the field and the second one with the field itself. Why? (@sec:nud-full-mixing)
6. Somebody tells you that a disturbance of 0.1 eV is small. What do you ask? (@sec:nud-small)
