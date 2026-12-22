---
title: Constants and units
---

This page says where the numbers of the volume come from and how to read them, so that the chapters do not have to say it each time.

## Seven constants

Since 2019 most of these constants have exact values. The kilogram, the mole, the ampere and the kelvin are now defined *by* them. The values are those of CODATA 2022 [@codata2022].

| Constant | Symbol and value | First used |
| --- | --- | --- |
| Avogadro constant | $N_\mathrm{A} = \const[6]{N_A}$ | Chapter 1 |
| elementary charge | $e = \const[6]{e}$ | Chapter 2 |
| Faraday constant, $N_\mathrm{A} e$ | $F = \const[6]{F}$ | Chapter 2 |
| Planck constant | $h = \const[6]{h}$ | Chapter 5 |
| speed of light | $c = \const[6]{c}$ | Chapter 5 |
| gas constant, $N_\mathrm{A} k_\mathrm{B}$ | $R = \const[6]{R}$ | Chapter 1 |
| Boltzmann constant | $k_\mathrm{B} = \const[6]{k_B}$ | Chapter 13 |

A calculation in the text takes all digits of a constant and rounds once, at the end. If your last digit differs from ours by one, look for a number that you rounded on the way.

## How sure is a number?

Two kinds of numbers stand in this book, and @fig:p1-reading-a-value has one of each.

::: figure fig:p1-reading-a-value {fig=p1-00-reading-a-value width=1.0}
A defined value and a measured one. The digits in brackets belong to the last digits before them. So the edge of the silicon cell is 5.431 020 511 with an uncertainty of 0.000 000 089, both times $10^{-10}$ m. The edge of this cell is the ruler with which Chapter 2 counts the atoms in a ball.
:::

A number without brackets is sure to about one or two units in its last digit. If the text writes 95.84 pm, the measurement did not say 96 pm, and it did not say 95.8400 pm either. When you calculate, the answer cannot be surer than the least sure number that went in. A calculator does not know this. It shows ten digits for everything, with the same confidence.

## The units of this book

- **Lengths of atoms** are in picometres, $\qty{1}{pm} = \qty{1e-12}{m}$. An atom is a few hundred of them wide. Older books use the ångström, which is 100 pm.
- **Energies of one particle** are in electronvolts, and energies of one mole are in kilojoules per mole. The bridge between them is worth learning by heart:

$$ \qty{1}{eV} \text{ for each particle} = \qty{96.485}{kJ/mol}. $$

  One is what a single atom pays. The other is the bill for a whole mole of them.
- **Pressures** are in kilopascals or bar. The standard pressure in this book is 1 bar, which is 100 kPa, and not one atmosphere, which is \const[6]{atm}. So a mole of gas takes 24.79 L at 25 °C, and some older books print 24.47 L for 1 atm. Both are right. They do not talk about the same pressure.
- **Temperatures** in a formula are in kelvin. In the text and in the kitchen they are in degrees Celsius, and you add 273.15.

The atomic masses in the examples are the abridged standard values. @sec:p1-tables has them, together with the other tables of the volume.
