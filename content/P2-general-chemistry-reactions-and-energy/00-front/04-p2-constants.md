---
title: Constants and numbers
---

A number in this book has a unit, a source and a reason for its last digit. This page says where the numbers come from, so that the chapters do not have to say it each time.

## The constants

Since 2019 the most used constants of chemistry have exact values, because the units are defined with them. The values are those of CODATA 2022 [@codata2022].

| Constant | Symbol and value |
| --- | --- |
| Avogadro constant | $N_\mathrm{A} = \const[6]{N_A}$ |
| Boltzmann constant | $k_\mathrm{B} = \const[6]{k_B}$ |
| gas constant, $N_\mathrm{A} k_\mathrm{B}$ | $R = \const[6]{R}$ |
| elementary charge | $e = \const[6]{e}$ |
| Faraday constant, $N_\mathrm{A} e$ | $F = \const[6]{F}$ |

A calculation in the text takes all digits of a constant and rounds once, at the end. If your last digit differs from ours by one, you have probably rounded on the way. Nothing is wrong with your chemistry.

## The standard state

The energy of a reaction depends on the state of its substances, so a table has to say which state it means. The small circle in $\Delta H^\circ$, $\Delta G^\circ$ and $S^\circ$ stands for this choice:

- a gas has a pressure of 1 bar and behaves as an ideal gas;
- a dissolved substance has a concentration of 1 mol/L and behaves as in a dilute solution, where its particles never meet;
- a liquid or a solid is the pure substance at 1 bar.

The circle says nothing about the temperature. Our tables are for 25 °C, that is 298.15 K.

**One bar, not one atmosphere.** Older tables use 1 atm, which is 1.01325 bar. For a solid or a liquid the change does not matter here. For one mole of a gas it moves $\Delta_\mathrm{f} G^\circ$ by 0.03 kJ/mol and $S^\circ$ by 0.11 J/(mol K), and it moves $\Delta_\mathrm{f} H^\circ$ not at all. We changed the values of the old tables, so all of this volume is at 1 bar. Only Chapter 13 keeps the atmosphere in places, as the people who measure the sea do, and it says so.

An equilibrium constant $K$ is a pure number in this book. Each concentration in it is divided by 1 mol/L and each pressure by 1 bar, so the units are gone before they can make trouble. Voltages of half-reactions are against the standard hydrogen electrode.

## How to read the table

The energies come from one source, the Technical Note 270 of the National Bureau of Standards [@wagman1968]. One source has an advantage: its values fit one another. Never take one number from this table and its neighbour from another one. @sec:p2-tables has all rows that the volume uses, and @fig:p2-reading-a-table shows five of them.

::: figure fig:p2-reading-a-table {fig=p2-00-reading-a-table width=1.0}
Five rows of the table. The first two columns of numbers are in kJ/mol and the last one is in J/(mol K). Water has two rows, because a gram of steam holds more energy than a gram of water. An element in its usual state has zero twice, because all other substances are counted from the elements. Its entropy is counted from zero kelvin, so it is not zero. The zeros of the hydrogen ion are a choice, because no one can make a glass with one kind of ion.
:::

Try it with the bottle of peroxide. For $\ce{2 H2O2(l) -> 2 H2O(l) + O2(g)}$ the table gives

$$ \Delta G^\circ = 2 \times \qty{-237.13}{kJ/mol} + 0 - 2 \times \qty{-120.35}{kJ/mol} = \qty{-233.56}{kJ/mol}. $$

The answer is for the equation as it stands there: two moles of peroxide. Write the equation for one mole, and the number is half as large. So a $\Delta G^\circ$ without its equation says nothing.

**Three slips that cost the most time.** The first is the state: water as a gas in place of the liquid changes $\Delta_\mathrm{f} H^\circ$ by 44 kJ/mol. The second is the unit: $S^\circ$ is in joules and the other two are in kilojoules. The third is the sign, and there the cure is boring and safe: write products minus reactants on the paper, every time.
