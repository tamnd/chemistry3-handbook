---
title: Summary
---

An electrode at rest has the potential at which the traffic of one particle is equal in both directions. This gives one line, and with it a page of 88 voltages shrinks to one row. @fig:nst-summary-map has the way through the chapter.

::: figure fig:nst-summary-map {fig=p7-05-summary-map width=1}
One border, one line, and the five things that the chapter gets from it. The thick frames are numbers that a meter gives.
:::

1. The particle that crosses the border has the same electrochemical potential on both sides at rest. From this comes the law of Nernst for one electrode (@law:nst-one-electrode).
2. A factor of ten in an activity costs 5.7 kJ/mol at 25 °C. For one charge this is 59.2 mV, for two charges 29.6 mV.
3. The factor is heat, counted in volts. It grows with the absolute temperature, from 54 mV at 0 °C to 72 mV at 90 °C.
4. In a cell with one acid both electrodes push the same way. So the factor counts twice, and only the product of the two activities appears.
5. Without a cloud the voltage is wrong by some millivolts even at 0.001 mol/kg. With a cloud of 0.50 nm it is right within a millivolt up to 0.1 mol/kg.
6. One row of voltages, the law and three facts about water give 76 of 77 other voltages within 1 mV.
7. A standard potential is what is left at zero concentration, when you take out what a theory knows (@def:nst-extrapolation-function).
8. The voltage of silver chloride is 0.2223 V, and the last digit is not sure by 2.
9. A salt on a metal, or a partner in the water, lowers its potential by 59 mV for each power of ten that it takes from the free ion.
10. The order of two pairs can change with the activities when their standard potentials are near each other.
11. The formal potential holds the clouds of one solution. The standard potential holds none.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $E = E^\circ + \frac{RT}{zF}\ln a$ | @eq:nst-metal | a metal in its own ions, at rest |
| $E = E^\circ - \frac{RT}{zF}\ln\frac{a_\text{red}}{a_\text{ox}}$ | @eq:nst-one-electrode | one half reaction, quick both ways, at rest |
| $E = E^\circ - \frac{2RT}{F}\ln\bigl(\gamma_\pm\frac{m}{m^\circ}\bigr)$ | @eq:nst-common-cell | hydrogen and silver chloride in one acid |
| $\ln\gamma_\pm = \frac{F(E^\circ - E)}{2RT} - \ln\frac{m}{m^\circ}$ | @eq:nst-gamma-back | the same cell |
| $E^\circ(\ce{AgX}) = E^\circ(\ce{Ag+}) + \frac{RT}{F}\ln K_\mathrm{sp}$ | @eq:nst-coated-metal | the coat is at rest with the water |
| $E^{\circ\prime} = E^\circ + \frac{RT}{zF}\ln\frac{\gamma_\text{ox}}{\gamma_\text{red}}$ | @eq:nst-formal | nothing binds to the ions |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $E$ | potential of an electrode, or voltage of a cell, right minus left, V | @sec:nst-one-step |
| $E^\circ$ | the same with all activities at one, V | @sec:nst-one-step |
| $E'$ | what is left of the voltage without the amount and the cloud, V | @sec:nst-line-to-zero |
| $E^{\circ\prime}$ | formal potential, V | @sec:nst-standard-or-formal |
| $z$ | number of electrons in the half reaction | @sec:nst-not-only-metals |
| $m$, $m^\circ$ | molality, and its unit of 1 mol/kg | @sec:nst-two-borders |
| $\gamma_\pm$ | mean activity coefficient | @sec:nst-two-borders |
| $A$, $B$, $a$ | the two constants of the cloud and the size of the ions, nm | @sec:nst-write-it-down |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| $RT/F$ at 25 °C | 25.7 mV |
| factor of ten for one electron at 0, 25, 37 and 90 °C | 54.2, 59.2, 61.5 and 72.1 mV |
| 1 mV for one electron | 4 percent of the activity |
| silver chloride at 25 °C | 0.2223 V |
| silver in its ions | 0.799 V |
| end of 1 mV: no cloud, limiting law, size of 0.50 nm | under 0.001, 0.01 and 0.1 mol/kg |

## Close the book

1. Derive the law of Nernst for a metal from one border, without the word "Gibbs energy of the reaction".
2. Somebody finds a line with 30 mV for each factor of ten. What do you know now, and what not?
3. Predict the voltage of a cell with one acid. Which three inputs do you need, and which one makes the largest error?
4. How do you find the voltage at an activity of one, when no bottle has it?
5. Say in one sentence why silver iodide makes silver look like a base metal.
