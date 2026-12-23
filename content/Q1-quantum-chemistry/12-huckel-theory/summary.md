---
title: Summary
---

Take a flat molecule, write down who sits next to whom, and you have the cloud. @fig:huc-summary has the way from the drawing to the map.

::: figure fig:huc-summary {fig=q1-12-summary-hueckel width=1}
From the drawing to the table, from the table to the levels, from the levels to the map of charges and bonds.
:::

- *The model.* The frame stays, the cloud is computed. $\alpha$ stands on the diagonal, $\beta$ for each pair of neighbours, zero everywhere else (@law:huc-matrix).
- *Chains and rings.* A chain is a string that is held one step outside its ends. A ring is a polygon in a circle, with one corner down (@law:huc-chain, @law:huc-ring).
- *Four n plus two.* Above the lowest level of a ring come pairs. With 2, 6, 10 electrons the last pair is full. Benzene gains $2\beta$ and the square nothing (@law:huc-four-n-plus-two).
- *The square gives way.* If two equal levels hold two electrons, the molecule moves its atoms and splits them. The gain grows in step with the change, and the cost with its square.
- *Charge and bonds.* Squares of the coefficients give the charge, products give the order of a bond (@def:huc-bond-order). Azulene has a minus end and a plus end, and its two border functions keep apart. So it is blue.
- *Three tests.* Lengths are good to about 3 pm. Heats give $\beta$ = 75 or 36 kJ/mol, and light gives 350 or 446. $\beta$ is fitted, and it is no constant of nature.
- *What stands without numbers.* In a molecule that you can star, the levels lie in pairs, each atom has one electron, and more stars than empty places mean electrons without a partner (@law:huc-pairing).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $\mathsf H = \alpha\,\mathsf 1 + \beta\,\mathsf A$ | @eq:huc-matrix | flat, all atoms of the cloud equal, no overlap |
| $x_j = 2\cos\frac{j\pi}{N+1}$ | @eq:huc-chain | an open chain with equal couplings |
| $x_j = 2\cos\frac{2\pi j}{N}$ | @eq:huc-ring | one ring with equal couplings |
| $q_r = \sum_j n_jc_{jr}^2$ | @eq:huc-charge | no overlap; the size of the charges is too large |
| $p_{rs} = \sum_j n_jc_{jr}c_{js}$ | @eq:huc-bond-order | neighbours, no overlap |
| $\ell = 154.9 - 22.7\,p$, in pm | @eq:huc-length | a fit to nine bonds between carbon atoms, good to 3 or 4 pm |
| $E = \alpha + \frac{x}{1 + sx}\beta'$ | @eq:huc-overlap | the same overlap $s$ for each pair of neighbours |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\alpha$ | energy of an electron in one 2p function, eV or kJ/mol; negative | @def:huc-resonance-integral |
| $\beta$ | energy integral of two neighbours, eV or kJ/mol; negative | @def:huc-resonance-integral |
| $\mathsf A$ | table of zeros and ones, who sits next to whom | @law:huc-matrix |
| $x$ | a level, counted from $\alpha$ in units of $\beta$, no unit | @law:huc-matrix |
| $c_{jr}$ | coefficient of function $j$ at atom $r$ | @eq:huc-sum |
| $n_j$ | number of electrons in level $j$: 0, 1 or 2 | @sec:huc-charge |
| $q_r$ | number of electrons at atom $r$ | @eq:huc-charge |
| $p_{rs}$ | order of the bond between $r$ and $s$ in the cloud | @def:huc-bond-order |
| $s$, $\beta'$ | overlap of neighbours, and the coupling that belongs to it | @eq:huc-overlap |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What stands in the Hückel matrix of a branch with four atoms? (@sec:huc-drawing-to-table)
2. How do you find the levels of a ring of seven with a compass? (@sec:huc-ring)
3. Why can four electrons not make a good ring of four? (@sec:huc-full-and-half-full)
4. Why does the square give way at once, and the hexagon not? (@sec:huc-square-gives-way)
5. Naphthalene is white and azulene is blue. Which *two* facts about the functions explain it? (@sec:huc-azulene)
6. A table says "$\beta$ = −75 kJ/mol". What do you ask first? (@sec:huc-what-beta-hides)
