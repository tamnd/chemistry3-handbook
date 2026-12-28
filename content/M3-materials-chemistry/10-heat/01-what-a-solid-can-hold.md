---
title: What a solid can hold
---

A pan of 180 °C stands on a table. "It is a warm material", somebody says. What does this sentence tell you? Nothing yet. It could mean that the pan holds much heat, that it gives heat away fast, or that it feels warm to a hand.

## Three questions {#sec:xpn-three-questions}

Ask three things in place of one.

- *How much heat does it hold?* This is the heat capacity. It says how many joules one gram takes up for each kelvin.
- *How well does it lead heat?* This is the thermal conductivity. It says how many watts cross a slab when its faces differ by a kelvin.
- *How much does it grow?* This is the expansion. It says by which part of its length a rod gets longer for each kelvin.

::: figure fig:xpn-three-questions {fig=m3-10-three-questions-to-heat width=1}
One bar of copper, three questions, three numbers with three different units. None of them follows from another one by a simple rule.
:::

How a thing *feels* is a fourth matter. It depends on the hand as well, and T2 has a section on it (@sec:cdc-touch).

Look at the units in @fig:xpn-three-questions. Joules for a gram, watts for a metre, parts of a million. Numbers with different units cannot stand for each other. So the words "warm material" have no number, and a designer cannot use them.

## The same for each mole of atoms {#sec:xpn-each-mole}

Begin with holding. In 1819 Petit and Dulong compared the heat capacities of thirteen elements [@petitdulong1819]. For one gram the numbers are far apart. For the same number of *atoms* they are nearly the same (@sec:atw-thirteen). P6 gives the reason. In a warm solid each atom shakes in three directions, and each shaking holds $k_\mathrm{B}T$ of energy (@sec:qui-six-halves).

::: law law:xpn-dulong-petit (Petit and Dulong) {lean="none: a rule from counting, which holds for warm solids only; P6 derives it"}
One mole of atoms in a warm solid takes up about
$$ C = 3R = \qty{24.9}{J/(mol.K)} . $$ {#eq:xpn-dulong-petit}
It does not matter which atoms they are.
:::

The rule counts *atoms*, not formulas. A mole of $\ce{NaCl}$ has two moles of atoms, and a mole of $\ce{Al2O3}$ has five.

::: figure fig:xpn-one-mole {fig=m3-10-one-mole-of-atoms width=1}
Measured heat capacities at 25 °C for one mole of atoms [@janaf1998]. The line is $3R$. Light atoms with strong bonds lie far below it.
:::

Five of the eight solids in @fig:xpn-one-mole lie within 8 percent of the line. Three do not, and they have something in common. Silicon, beryllium and boron have light atoms and stiff bonds. Their atoms shake so fast that room temperature is still cold for them. A quantum of such a shaking costs more than the heat can pay (@sec:qui-cannot-start).

This helps when you know only the formula of a solid.

::: example ex:xpn-alumina (Heat for a plate of alumina)
*Question.* How much heat does one gram of alumina, $\ce{Al2O3}$, take up for each kelvin?

*From the formula.* One mole has five moles of atoms, so $5 \times 24.9 = \qty{125}{J/K}$. It weighs 102 g. The rule gives $125/102 = \qty{1.22}{J/(g.K)}$.

*Measured.* At 20 °C it is 0.755, at 500 °C 1.165, and at 1000 °C 1.255 J/(g K) [@munro1997].

*Look back.* In a cold plate the guess is too high by 60 percent. In a red-hot one it is right within 5 percent. The bonds of alumina are strong and its atoms are light. So the rule tells you what the plate can hold at *most*, as long as it only shakes.
:::

## By the gram or by the litre {#sec:xpn-gram-or-litre}

Nobody buys a mole of a solid. So divide by what you have.

*For one gram* divide by the mass of a mole. A gram of aluminium has more atoms than a gram of lead, because each atom is lighter. So aluminium takes up 0.90 J/(g K) and lead only 0.13.

*For one litre* multiply by the density. Now something odd happens. The numbers move closer together.

::: figure fig:xpn-check-store {fig=m3-10-check-gram-or-litre width=1}
Four metals and their heat capacities, for a gram and for a cubic centimetre. The heat capacities are from [@janaf1998], the densities from [@robie1995].
:::

A litre of nearly any solid holds between one and four kilojoules for each kelvin. The reason is simple. Atoms in solids have similar sizes, so a litre holds a similar number of them. Water beats the whole list with 4.2 kJ in a litre, because its light molecules can also move against each other.

::: check chk:xpn-store
Use @fig:xpn-check-store.

1. A store of heat has to be carried up a mountain. Which of the four metals do you take?
2. A store of heat has to fit under a bench, and its weight does not matter. Which one now?
3. Lead has the lowest number for a gram. Does one *atom* of lead hold less heat than one atom of aluminium?
4. A pan of iron weighs 1.5 kg and cools from 180 to 20 °C. How much heat does it give away? Use 0.45 J/(g K).
:::
