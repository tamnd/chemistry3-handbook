---
title: Summary
---

The frog had its own voltage, and the metals had theirs. In the pile the volts sit at the borders, every border has a share, and no meter can read one share. @fig:sit-summary-map puts the places on one page.

::: figure fig:sit-summary-map {fig=p7-02-summary-map width=1}
Where volts can sit, and what you can learn about each place. The thick frames are the things that a meter gives.
:::

1. In a metal or a liquid at rest the potential is the same everywhere. It changes only at borders, so the way through a cell is a staircase.
2. A step of half a volt needs about 10 µC on each square centimetre. That is one electron for some thirty atoms of the surface, or a few nanograms of zinc.
3. A charged particle has a chemical part and a charge part. Their sum is the electrochemical potential (@def:sit-electrochemical-potential).
4. If a particle can cross a border, the sum is equal on both sides at rest (@law:sit-equal-at-rest). A little charge is enough to reach this, because charge is expensive.
5. The two parts cannot be measured one by one. A *change* of a step can, and it follows the law of Nernst.
6. A voltmeter compares the electrons in two wires. If the wires are of one metal, the reading is the difference of their potentials (@der:sit-what-a-voltmeter-reads).
7. One electrode is half a question. The other half is the hydrogen electrode by agreement (@def:sit-hydrogen-scale). Another zero moves all numbers and no difference.
8. A reference electrode keeps its potential because it has large stores and a quick reaction. In a set of three electrodes one pair carries the current and another pair asks.
9. Where two different waters meet, the quicker ion runs ahead and makes a voltage. It is up to tens of millivolts, and it does not fall while the layer gets wider.
10. A bridge with much potassium chloride makes this voltage small. It does not make it zero.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\tilde\mu_\mathrm{B} = \mu_\mathrm{B} + z_\mathrm{B}F\varphi$ | @eq:sit-sum | always, as the split of one sum into two names |
| $\tilde\mu_\mathrm{B}^{\,1} = \tilde\mu_\mathrm{B}^{\,2}$ | @eq:sit-equal | at rest, for a particle that can cross |
| change of a step $= \frac{RT}{zF}\ln\frac{c_\text{new}}{c_\text{old}}$ | @eq:sit-change | a metal in a thin solution of its ions |
| $E = -(\tilde\mu_\mathrm{e}^\mathrm{right} - \tilde\mu_\mathrm{e}^\mathrm{left})/F$ | @eq:sit-meter | two wires of one metal at one temperature |
| $E_\text{hydrogen} = E_\text{reference} + E_\text{of the reference}$ | @eq:sit-ruler | one temperature, and the junctions left out |
| $E = E^\circ - \frac{RT}{F}\ln\frac{c(\ce{Cl-})}{c^\circ}$ | @eq:sit-chloride | silver chloride in a thin solution of chloride |
| $\varphi_2 - \varphi_1 = (t_- - t_+)\frac{RT}{F}\ln\frac{c_2}{c_1}$ | @eq:sit-junction | one salt with ions of one charge, no current |
| $I = N E_1/(N r + R)$ | @eq:sit-pile | a rough guess for a pile, with $r$ from a reading |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\varphi$ | inner potential, V | @sec:sit-flat-step |
| $\Delta\varphi$ | a step of the potential at a border, V | @sec:sit-flat-step |
| $\mu_\mathrm{B}$ | chemical part, J/mol | @sec:sit-two-parts |
| $\tilde\mu_\mathrm{B}$ | electrochemical potential, J/mol | @sec:sit-two-parts |
| $E$ | voltage of a cell, right minus left, V | @sec:sit-voltmeter |
| $E^\circ$ | standard potential against hydrogen, V | @sec:sit-agreement |
| $t_+$, $t_-$ | transport numbers of the two ions of one salt | @sec:sit-two-waters |
| $J_+$, $J_-$ | amount that crosses an area in a time, mol/(m² s) | @sec:sit-two-waters |
| $r$ | what one pair takes for each ampere, ohm | @lab:sit-stack-by-stack |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| $RT/F$ at 25 °C | 25.7 mV |
| ten times the concentration, one charge | 59.2 mV |
| ten times the concentration, two charges | 29.6 mV |
| charge for one volt on one square centimetre | about 20 µC |
| energy of one mole of single charges at one volt | 96.5 kJ |
| silver chloride against hydrogen, standard | 0.222 V |
| silver chloride in full potassium chloride | 0.197 V |
| calomel in full potassium chloride | 0.244 V |
| junction of hydrochloric acid, 0.1 against 0.01 mol/L | 38 mV |
| the same acid against full potassium chloride | about 4 to 5 mV |

## Close the book

1. Draw the staircase of a zinc and copper cell. Mark the one height that a meter gives.
2. Why does zinc stop going into the water after nanograms?
3. Tell a friend in three sentences what "−0.76 V" at the word zinc means.
4. A reference electrode is broken in the laboratory, and somebody offers a copper wire in tap water as a zero. Which of the three needs of a good zero does it miss?
5. Two waters touch, and one of them has an acid in it. On which side do you expect the plus, and why?
