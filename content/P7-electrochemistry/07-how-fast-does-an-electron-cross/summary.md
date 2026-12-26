---
title: Summary
---

At rest two equal currents cross the border of a metal. A voltage tilts the hill between the two sides, helps one of them and holds up the other. Heights stand in an exponent, so equal steps of voltage multiply the current. @fig:btv-summary-map has the way.

::: figure fig:btv-summary-map {fig=p7-07-summary-map width=1}
From a hill to three regions of one equation. The thick frames are the two numbers that belong to the electrode.
:::

1. An electrode at rest has two currents of the same size in opposite directions. This size is the exchange current density $j_0$. A meter shows only the difference.
2. The overpotential $\eta$ is the distance of an electrode from its balance (@def:btv-overpotential).
3. A more positive metal lowers the side of the hill on which the electron is still in the metal. The top follows with the part $1-\alpha$.
4. So the oxidation gets a factor $\mathrm{e}^{(1-\alpha)F\eta/RT}$ and the reduction $\mathrm{e}^{-\alpha F\eta/RT}$. Their difference is the equation of Butler and Volmer (@law:btv-butler-volmer).
5. Close to rest it is a straight line, and the electrode looks like a resistance $RT/(Fj_0)$. $\alpha$ drops out.
6. Far from rest one exponential remains. Ten times the current costs a fixed step of voltage, the Tafel slope.
7. On paper with powers of ten the slope gives $\alpha$, and the way back to $\eta = 0$ gives $j_0$. The way back is a trust in a line that nobody measured.
8. The way back spoils the left end of a Tafel line, and a resistance spoils the right end. The slopes of short steps show it.
9. For a reaction with several steps the slope gives an *apparent* $\alpha$. It can exclude a mechanism. It cannot choose one.
10. The exchange current of hydrogen spreads over nine powers of ten from metal to metal, and the balance is the same on all of them.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\eta = E - E_\mathrm{eq}$ | @eq:btv-overpotential | always, as a definition |
| $j = j_0[\mathrm{e}^{(1-\alpha)F\eta/RT} - \mathrm{e}^{-\alpha F\eta/RT}]$ | @eq:btv-butler-volmer | one step, one electron, good supply |
| $j = j_0F\eta/(RT)$ | @eq:btv-small | below about 30 mV for $\alpha = 0.5$, below 6 mV for 0.3 |
| $R_\mathrm{ct} = RT/(Fj_0)$ | @eq:btv-resistance | the same |
| $\lvert\eta\rvert = b\,\lg(\lvert j\rvert/j_0)$ | @eq:btv-tafel | above about 80 mV |
| $\Delta\lvert\eta\rvert/\Delta\lg\lvert j\rvert = b + 2.303\,R\lvert j\rvert$ | @eq:btv-local-slope | a Tafel line behind a resistance |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $j_0$ | exchange current density, A/m², in tables mA/cm² | @sec:btv-how-large |
| $E_\mathrm{eq}$ | potential of an electrode in balance, V | @sec:btv-away-from-rest |
| $\eta$ | overpotential, V | @sec:btv-away-from-rest |
| $\Delta G^\ddagger_0$ | height of the hill at rest, kJ/mol | @sec:btv-hill |
| $\alpha$ | transfer coefficient, no unit | @sec:btv-top |
| $R_\mathrm{ct}$ | charge transfer resistance, ohm m² or ohm cm² | @sec:btv-close-to-rest |
| $b$ | Tafel slope, V for a factor of ten | @sec:btv-far-out |
| $U$ | voltage of a cell while a current runs, V | @sec:btv-fuel-cell |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| factor for 0.1 V with $\alpha = 0.5$, 25 °C | 7.0 |
| the same for 1 V | 2.8 × 10⁸ |
| Tafel slope with $\alpha = 0.5$, 25 °C | 118 mV |
| $R_\mathrm{ct}$ at 1 mA/cm² | 25.7 ohm cm² |
| way back below 1 percent | beyond 118 mV |
| electrons for each atom in a second at 1 mA/cm² | about 6 |
| $j_0$ of hydrogen in acid, platinum and mercury | about 10⁻³ and 10⁻¹² A/cm² |

## Close the book

1. Draw the hill at rest and after a push of +0.1 V. Which of the three heights did you move, and which did you leave?
2. Get both exponentials from your drawing, without a book.
3. A friend measures 3 mV and 0.6 mA/cm². What can you tell him, and what can you not?
4. Draw a Tafel line that is spoiled at both ends, and mark the piece that you would use.
5. Why does a lead battery hold its charge? Use one sentence with the word "energy" and one with the word "fast".
