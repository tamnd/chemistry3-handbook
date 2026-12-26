---
title: Summary
---

@fig:rdf-summary has the road of this chapter in one drawing. Tell somebody what happens at each arrow.

::: figure fig:rdf-summary {fig=p6-11-summary-count-divide width=1}
Count in a shell, divide by chance, read the curve, add up again. Waves on a screen are the second way to the same curve.
:::

- *Count, then divide.* A shell farther out has more room. Only the ratio to chance tells you something (@def:rdf-g).
- *A crowd is enough.* Three rods on ten places touch in 15 of 35 ways, and nothing pulls them (@ex:rdf-rods).
- *Order that fades.* A liquid has a peak, a valley and weaker hills. After a few molecules all is chance (@sec:rdf-read).
- *Neighbours.* Up to the first valley argon has about twelve, and water has between four and five (@sec:rdf-neighbours, @sec:rdf-water). Say where you stopped.
- *How we know.* Two atoms give a soft ring, and all rings together give the curve (@sec:rdf-way-back).
- *From distances to energy.* If the pairs are all, the energy is a sum over shells (@law:rdf-energy). For argon it gives 690 K for each atom, and the table has 700 K.
- *Two curves.* $u(r)$ belongs to the pair. $-kT\ln g(r)$ belongs to the pair and the crowd (@def:rdf-mean-force). Only in a thin gas they are one (@law:rdf-thin-gas).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $g(r) = \mathrm{d}n/(4\pi r^2\rho\,\mathrm{d}r)$ | @eq:rdf-g | always, as a definition |
| $n(R) = \int_0^R 4\pi r^2\rho\,g(r)\,\mathrm{d}r$ | @eq:rdf-count | always; you choose $R$ |
| $Q = 4\pi\sin\theta/\lambda$ | @eq:rdf-q | the wave keeps its length |
| $S(Q)$ from $g(r)$, and back | @eq:rdf-s-of-q, @eq:rdf-back | one kind of atom, no direction is special |
| $U_\mathrm{pot} = \tfrac N2\int 4\pi r^2\rho\,g(r)\,u(r)\,\mathrm{d}r$ | @eq:rdf-energy | the energy is a sum of pairs |
| $g(r) = \mathrm{e}^{-u(r)/(kT)}$ | @eq:rdf-thin-gas | a thin gas |
| $w(r) = -kT\ln g(r)$ | @def:rdf-mean-force | always, as a definition |

Numbers worth knowing by heart. In liquid argon the first peak is about 3 high and stands at 0.36 nm, with twelve neighbours. In water it stands at 0.28 nm, with four to five. A peak of 3 is 1.1 $kT$.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $g(r)$ | pair distribution function, no unit | @def:rdf-g |
| $\rho$ | molecules in a unit of volume, 1/nm³ | @def:rdf-g |
| $n(R)$ | number of neighbours up to $R$ | @eq:rdf-count |
| $Q$ | how far a ring stands from the beam, 1/nm | @eq:rdf-q |
| $S(Q)$ | structure factor, no unit | @eq:rdf-s-of-q |
| $U_\mathrm{pot}$ | energy from the forces, J | @eq:rdf-energy |
| $w(r)$ | potential of mean force, J | @def:rdf-mean-force |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why do you divide the count in a shell by something, and by what? (@sec:rdf-divide)
2. How can two rods be driven together when nothing pulls? (@sec:rdf-three-rods)
3. What are the peak, the valley and the flat end of the curve of argon? (@sec:rdf-read)
4. Somebody says "a water molecule has 4.4 neighbours". What do you ask? (@sec:rdf-neighbours)
5. Why does a liquid give rings and no points? (@sec:rdf-two-atoms)
6. When is $-kT\ln g(r)$ the energy of a pair? (@sec:rdf-thin)
