---
title: Problems
---

You need $F = \qty{96485}{C/mol}$. If nothing else is said, take 25 °C, which is 298.15 K, and the voltages and energies of the tables in @sec:ent-four-cells. All cells here are cells on paper.

## Short ones {#sec:ent-short-ones}

::: exercise exr:ent-slope-to-entropy {level=1 kind=computation}
The cell with copper and zinc has the slope −0.109 mV/K and two electrons. What is $\Delta S^\circ$? By how much does its voltage differ between a cellar of 5 °C and a hot car of 45 °C? Another cell has one electron and gains 29 J/(K mol). What is its slope?
:::

::: exercise exr:ent-steam-or-water {level=1 kind=computation}
For $\ce{H2 + 1/2 O2 -> H2O}$ the heat $\Delta H^\circ$ is −285.8 kJ/mol when the water is liquid, and −241.8 kJ/mol when it is a gas. Compute the thermoneutral voltage of both. What is the difference in volts, and what does it mean?
:::

::: exercise exr:ent-forty-degrees {level=1 kind=computation}
A cell of hydrogen and silver chloride has 222.34 mV and −0.642 mV/K at 25 °C. Predict its voltage at 40 °C with the slope. Then add the bend, $-0.00282\,x^2$ mV. The table has 212.08 mV. How large is the error of each prediction?
:::

::: exercise exr:ent-one-ampere {level=1 kind=computation}
A fuel cell with hydrogen and oxygen works at 0.75 V and gives 1.0 A. How much heat does it give in each second? Split it into the entropy of the reaction and the price of haste. How much heat is it in one hour, in kJ?
:::

::: exercise exr:ent-which-gets-cold {level=1 kind=computation}
Three cells with one electron have $\mathrm{d}E/\mathrm{d}T$ of −0.40, 0 and +0.25 mV/K. For each one say: does it take or give heat when it works with a tiny current? How many joules are it for one mole of electrons? What changes when you charge it with a tiny current?
:::

## Two ideas in each {#sec:ent-two-ideas}

::: exercise exr:ent-three-temperatures {level=2 kind=data}
Take only 228.57 mV at 15 °C, 222.34 mV at 25 °C and 215.65 mV at 35 °C. Compute $\Delta G^\circ$, $\Delta S^\circ$, $\Delta H^\circ$ and $\Delta C_p^\circ$ at 25 °C. Compare with the results of @sec:ent-four-quantities. Which quantity suffers most, and why?
:::

::: exercise exr:ent-sign-from-the-equation {level=2 kind=computation}
Say the sign of $\Delta S^\circ$ first, from the equation only. Then compute it, and the slope of the voltage.

1. $\ce{H2(g) + Cl2(g) -> 2H+(aq) + 2Cl-(aq)}$
2. $\ce{C(s) + 1/2 O2(g) -> CO(g)}$, with two electrons
3. $\ce{Zn(s) + 2 AgCl(s) -> Zn^2+(aq) + 2Ag(s) + 2Cl-(aq)}$

The entropies in J/(K mol): $\ce{H2}$ 130.6, $\ce{Cl2}$ 223.0, $\ce{Cl-}$ 56.5, C 5.7, $\ce{O2}$ 205.0, CO 197.6, Zn 41.6, AgCl 96.2, Ag 42.6, $\ce{Zn^2+}$ −112.1 [@wagman1968; @wagman1969]. For which one was the sign hard to guess?
:::

::: exercise exr:ent-two-shares {level=2 kind=computation}
**Which part is slow?** A fuel cell gives 100 W of electric power at 0.65 V. What is its share of work, counted from 1.229 V and from 1.481 V? How large is the current? How much heat must the cooling carry away? A better border brings the voltage to 0.75 V at the same power. How much heat is left?
:::

::: exercise exr:ent-entropy-of-chloride {level=2 kind=data}
Use $\Delta S^\circ = \qty{-62.0}{J/(K.mol)}$ from the voltmeter. The entropies of half a mole of hydrogen, of silver chloride and of silver are 65.3, 96.2 and 42.6 J/(K mol). What is the entropy of the chloride ion? Which agreement did you use? How large is the uncertainty, if that of the voltmeter is 0.5?
:::

::: exercise exr:ent-two-lines-one-gap {level=2 kind=data views=true}
@fig:ent-problem-two-lines shows the Gibbs energies of the two sides of a cell reaction with one electron. Read the slopes, and give the entropy of each side. Draw the voltage against the temperature. Then write $E(T)$ as a formula. At which temperature does the cell stand still for both directions? What would a chemist without a voltmeter call this temperature?
:::

::: figure fig:ent-problem-two-lines {fig=p7-06-problem-two-lines width=0.8}
The Gibbs energies of the two sides of a cell reaction, for the problem above. An invented cell with one electron.
:::

::: exercise exr:ent-two-ledgers {level=2 kind=computation views=true}
One mole of hydrogen runs through a cell with oxygen and makes liquid water, at 25 °C. Make a table with two columns, energy in kJ and entropy in J/K, and three rows: the substances, the wire, the room. Fill it for a tiny current. Fill it again for a cell that works at 0.70 V. Show that $T$ times the new entropy of the world is the work that got lost. Then draw both cases as bars.
:::

## Longer ones {#sec:ent-longer-ones}

::: exercise exr:ent-derive-the-bend {level=3 kind=derivation}
Derive @eq:ent-heat-capacity in two ways: from the slope of $\Delta H$, and from the slope of $\Delta S$. (For a substance $\mathrm{d}S/\mathrm{d}T = C_p/T$.) Then answer: a cell has a voltage that is an exact straight line from 0 to 60 °C. What do you know about the two sides of its reaction? Do $\Delta S$ and $\Delta H$ change with the temperature in this cell?
:::

::: exercise exr:ent-where-the-slope-is-zero {level=3 kind=computation}
Use the curve of @ex:ent-whole-table. At which temperature would the slope be zero? What would $\Delta S^\circ$ and $\Delta H^\circ$ be there, and what would the thermoneutral voltage be? Give two reasons not to believe this temperature.
:::

::: exercise exr:ent-best-spacing {level=3 kind=derivation}
You want the slope at 25 °C, but your bath cannot go below 25 °C. So you read at 25 and at $25 + d$. Each reading has the error $\varepsilon$, and the curve is $a + bx + cx^2$. Show that the error of the slope is about $\sqrt2\,\varepsilon/d + |c|\,d$. Which $d$ is best? Compute it for $\varepsilon = \qty{0.05}{mV}$ and $c = -0.00282$ mV/K². What do you gain, if you can read at $25 - d$ and at $25 + d$?
:::

::: exercise exr:ent-cool-then-warm {level=3 kind=derivation}
A cell has $E$, the slope $s = \mathrm{d}E/\mathrm{d}T > 0$ and an inner resistance $R$, so that $U = E - IR$. Show that it cools its room below the current $I_0 = Ts/R$. At which current does it cool most, and how much heat does it take there for each second? Put in the lead cell of the text, and then a cell with half of its resistance. Would you build a refrigerator from it?
:::
