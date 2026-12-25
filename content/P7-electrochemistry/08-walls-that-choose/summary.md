---
title: Summary
---

A wall that lets one ion through and holds another back has a voltage. A few ions are enough to make it. What the voltage is depends on who can cross. @fig:wal-summary-map has the three cases.

::: figure fig:wal-summary-map {fig=p7-08-summary-map width=1}
One question, "who can cross?", and three answers. Each has its own condition and its own equation. The glass bulb is a fourth case that looks like the third and is built like the first.
:::

1. A wall between two salt waters is a capacitor. In a cell with a radius of 10 µm three of 100,000 potassium ions make 90 mV.
2. The extra charges sit at the wall. The water on both sides is neutral as far as an analysis can tell.
3. A few nanometres of wall turn a small voltage into a field that air could not bear.
4. When one ion cannot cross and the others can, the others come to rest. The product of the plus and the minus ion is then equal on both sides (@def:wal-donnan-equilibrium).
5. The voltage of a gel depends on the ratio of its fixed charges to the salt outside. Much salt hides the charges. This is also why an exchange membrane stops choosing in strong salt.
6. When several ions cross and none of them can come to rest, the voltage is the one at which their flows carry no charge together (@eq:wal-zero-current).
7. In the equation of Goldman each ion counts with its permeability *times* its concentration. A leak of a hundredth can move the voltage by a tenth.
8. Rest is not equilibrium. The leaks go on, and a pump pays for them.
9. A signal of a nerve is a wall that changes its choice. The concentrations hardly notice.
10. A glass bulb has a skin with seats for $\ce{H+}$. In a strong base sodium takes some of the seats, and the reading is too low.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\text{part} = 3C\lvert\Delta\varphi\rvert/(Fcr)$ | @eq:wal-part | a round cell, a wall like a capacitor |
| $c_{\ce{K}}^\mathrm{in}c_{\ce{Cl}}^\mathrm{in} = c^2$ | @eq:wal-products | both ions at rest, one charge each, thin solutions |
| $\Delta\varphi = \frac{RT}{F}\operatorname{arsinh}\frac{z_\mathrm{X}c_\mathrm{X}}{2c}$ | @eq:wal-donnan | the same, and neutral inside |
| $J_{\ce{K}} + J_{\ce{Na}} - J_{\ce{Cl}} = 0$ | @eq:wal-zero-current | always, when the voltage stands still and no pump moves charge |
| $\Delta\varphi$ with $P_\mathrm{B}c_\mathrm{B}$ | @eq:wal-goldman | constant field, ions with one charge that do not disturb each other |
| $\Delta\varphi = \text{const} + \frac{RT}{F}\ln(a_{\ce{H}} + ka_{\ce{Na}})$ | @eq:wal-selectivity | equal seats in the skin; roughly for real glass |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta\varphi$ | membrane potential, inside minus outside, V | @sec:wal-capacitor |
| $C$ | capacitance of the wall for its area, F/m² | @sec:wal-capacitor |
| $u$ | voltage in steps of $RT/F$, no unit | @sec:wal-equal-products |
| $c_\mathrm{X}$, $z_\mathrm{X}$ | concentration and charge number of the fixed charges | @sec:wal-two-rules |
| $\Pi$ | osmotic pressure, Pa | @sec:wal-water-follows |
| $J$ | net flux out of the cell, mol/(m² s) | @sec:wal-two-ways |
| $P_\mathrm{B}$ | permeability of the wall for B, m/s | @sec:wal-how-easily |
| $g$, $E_{\ce{K}}$ | conductance of the wall for one ion, S/m²; its balance voltage, V | @sec:wal-constant-field |
| $k$ | selectivity of a glass for sodium against $\ce{H+}$, no unit | @sec:wal-bulb |
| $\theta$ | part of the seats that $\ce{H+}$ holds, no unit | @sec:wal-bulb |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| capacitance of the wall of a cell | about 1 µF/cm² |
| thickness of the wall | about 5 nm |
| $RT/F$ at 25 °C and at 37 °C | 25.7 mV and 26.7 mV |
| ions for 90 mV | 5.6 × 10¹¹ for 1 cm² |
| a cell at rest | about −70 mV |
| potassium and sodium of a cell, at rest | −86 mV and +67 mV |
| glass, for one unit of pH at 25 °C | 59.2 mV |
| resistance of a glass bulb | about 100 megaohm |

## Close the book

1. How many ions make 90 mV? Say it as a part of the potassium, and say why it is so few.
2. Get the voltage of a gel from two balances and one sum of charges.
3. Potassium has its balance at −86 mV and sodium at +67 mV. Say in two sentences what decides the voltage between them.
4. What is zero in a gel, and what is zero in a nerve?
5. A meter shows pH 12.0 in a strong lye of sodium. Do you believe it?
