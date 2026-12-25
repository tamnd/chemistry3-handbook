---
title: Summary
---

Three things keep a chain short: ends that have not reacted, ends that have no partner, and water that comes back. @fig:stg-summary-three-limits puts them on one scale.

::: figure fig:stg-summary-three-limits {fig=m1-04-summary-three-limits width=1}
Free ends of three reactions as time goes on. The first one goes on without a limit. The second one stops at its slip, and the third one at its water. Computed with numbers chosen for the picture.
:::

1. A molecule with two ends that can join is still able to join after each step (@sec:stg-one-end-or-two).
2. In a step growth any two pieces can join, whatever their length (@def:stg-step-growth).
3. Each link makes one molecule out of two. So the mean length is units divided by units minus links (@der:stg-count-the-molecules).
4. The mean length depends on the ends that are *left*. Half of the free ends means twice the length.
5. Single molecules are used up early. Long chains come from the last links.
6. When both sorts of ends meet as in a reaction of second order, the mean length grows as a straight line in time (@der:stg-second-order).
7. One sort of ends too many sets a ceiling. The chains then have the same end at both sides (@der:stg-balance).
8. Chains for each unit can be added: the part from the free ends and the part from the slip (@eq:stg-add).
9. A guest with one end sets the length on purpose: as many chains as guests.
10. In a closed vessel the mean length is $1 + \sqrt K$. For long chains the water must go, nearly to the last trace.
11. Water in a hot melt opens links. A wet plastic loses length and not mass.
12. A small molecule may also be a diol. When it is pumped off, a wrong balance repairs itself.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $X_\mathrm{n} = 1/(1-p)$ | @eq:stg-carothers | two ends on each molecule, equal numbers of both sorts, no rings |
| $(1-p)^2$ single molecules | @eq:stg-free-monomer | the two ends react without knowing of each other |
| $X_\mathrm{n} = 1 + kc_0t$ | @eq:stg-line | one $k$ for all lengths, and the small molecule leaves at once |
| $X_\mathrm{n} = \dfrac{1+s}{1+s-2sp}$ | @eq:stg-balance | $p$ counts the scarce ends |
| $1/X_\mathrm{n} \approx (1-p) + \tfrac12(1-s)$ | @eq:stg-add | both parts are small |
| $X_\mathrm{n} = (N_0+N')/N'$ | @eq:stg-stopper | the reaction has gone to its end |
| $X_\mathrm{n} = 1 + \sqrt K$ | @eq:stg-closed-length | closed vessel, no water at the start |
| $w = K/[X_\mathrm{n}(X_\mathrm{n}-1)]$ | @eq:stg-water-left | equilibrium, $w$ for each unit |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $p$ | conversion: share of the ends that have reacted | @sec:stg-each-link |
| $N_0$, $N$ | number of units; number of molecules now | @sec:stg-each-link |
| $X_\mathrm{n}$ | mean number of units in a chain | @sec:stg-each-link |
| $M_0$ | mean molar mass of one unit, g/mol | @sec:stg-four-numbers |
| $c$, $c_0$ | concentration of one sort of ends, now and at the start, mol/L | @sec:stg-tail |
| $s$ | balance: scarce ends divided by the other ends | @sec:stg-left-over |
| $N'$ | number of guests with one end | @sec:stg-stopper |
| $K$ | equilibrium constant of one link | @sec:stg-closed-vessel |
| $w$ | water that is left, molecules for each unit | @sec:stg-how-little |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| 90, 95, 99, 99.5 percent | 10, 20, 100, 200 units |
| one percent of one sort of ends too many | at most 199 units |
| closed vessel with $K = 4$ | 3 units |
| water that may stay for 100 units with $K = 4$ | 1 of 2500 |
| mass of one unit, nylon 6,6 and PET | 113 and 96 g/mol |
| PEF, five hours at 205 °C | from 57 to 144 units |

## Close the book

1. Derive the Carothers equation with 100 matches and no formula.
2. Why can you not clean a polymer of ends that have not reacted?
3. A chain has an amine at both ends. What does this tell you about the recipe?
4. Why does a factory for polyester have a pump, and a factory for a salt has none?
5. Which measurement would you make to know the mean length of a sample, without weighing one molecule?
