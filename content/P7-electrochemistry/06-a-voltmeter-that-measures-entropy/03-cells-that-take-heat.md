---
title: Cells that take heat
---

A reaction gives 359 kJ of heat when it runs without a cell. The same reaction in a cell gives 371 kJ of work. Where do the other 12 kJ come from?

## Four cells, four accounts {#sec:ent-four-cells}

For each cell there are three numbers. What the reaction gives away in all is $-\Delta H$. What can become work is $-\Delta G$. And what must change hands as heat is $T\Delta S$.

| Reaction, at 25 °C | $z$ | $E^\circ$, V | $\mathrm{d}E^\circ/\mathrm{d}T$, mV/K | $\Delta H^\circ$ | $\Delta G^\circ$ | $T\Delta S^\circ$ |
| --------------------------------- | --- | --- | --- | --- | --- | --- |
| $\ce{1/2 H2 + AgCl -> Ag + H+ + Cl-}$ | 1 | 0.222 | −0.648 | −40.1 | −21.5 | −18.6 |
| $\ce{Zn + Cu^2+ -> Zn^2+ + Cu}$ | 2 | 1.101 | −0.109 | −218.7 | −212.5 | −6.3 |
| $\ce{H2 + 1/2 O2 -> H2O(l)}$ | 2 | 1.229 | −0.846 | −285.8 | −237.2 | −48.7 |
| $\ce{Pb + PbO2 + 2 H+ + 2 HSO4- -> 2 PbSO4 + 2 H2O}$ | 2 | 1.925 | +0.207 | −359.4 | −371.4 | +11.9 |

The energies are in kJ/mol, and all of them come from the same tables [@wagman1968; @wagman1969]. The lead cell holds acid and lead. We use its numbers and open none.

::: figure fig:ent-four-cells-four-bars {fig=p7-06-four-cells-four-bars width=1}
Heat of the reaction and most work for four cells, for one mole of electrons. In three cells the bar of the work is shorter. In the lead cell it is longer. Computed from [@wagman1968; @wagman1969].
:::

Read @fig:ent-four-cells-four-bars from left to right. The silver cell gives a little more than half of its heat of reaction as work. Copper and zinc give 97 percent, because two metals and two ions with the same charge change places, and little entropy moves. Hydrogen and oxygen give 83 percent: one and a half moles of gas disappear. And lead gives 103 percent.

## The lead cell takes heat {#sec:ent-lead-takes-heat}

More work than heat looks like a trick. You met it with carbon in Volume P3 (@sec:gib-heat-is-no-limit). Here it is in each car with a lead battery.

::: figure fig:ent-lead-takes-heat {fig=p7-06-lead-takes-heat width=1}
The account of a lead cell that works with a tiny current, for two moles of electrons. The chemistry gives 359.4 kJ, the room gives 11.9 kJ, and both leave as work. Computed for standard states from [@wagman1968; @wagman1969].
:::

The entropy of the reaction is +40.0 J/(K mol). So the substances *gain* entropy, and a cell that stays at 25 °C must get it from the room, together with heat:

| | the first law, in kJ | the second law, in J/K |
| ------------ | ------------ | ------------ |
| the chemistry | gives 359.4 | gains 40.0 |
| the room | gives 11.9 | loses 40.0 |
| the wire | gets 371.4 | nothing: work has no entropy |
| sum | nothing is lost | 0 |

Both columns are in order. (The first one closes to 0.1 kJ, because the numbers are rounded.) The first law asks only that the energy adds up, whoever pays. The second law asks that the entropy of the world does not fall. It stays the same here, and that is allowed for a slow path that can turn round.

Now you can answer the question of the opening page. The cell takes heat. If the room cannot bring it quickly enough, the cell gets a little colder. The answer was B.

"A little" is a weak word. For one ampere the cell takes 62 mW. In the next section you see that every real current makes heat, too, and that a few amperes are enough to hide the effect. So a driver never feels a cold battery that works. But a good thermometer in a laboratory can.

## The voltage without heat {#sec:ent-no-heat}

Is there a voltage at which a cell neither takes nor gives heat? The whole $-\Delta H$ must then leave through the wire.

::: definition def:ent-thermoneutral-voltage (Thermoneutral voltage) {lean="none: a definition"}
The **thermoneutral voltage** of a cell reaction is the voltage at which the electric work is as large as the heat of the reaction:
$$ E_\mathrm{tn} = -\frac{\Delta H}{zF} = E - T\frac{\mathrm{d}E}{\mathrm{d}T}. $$ {#eq:ent-thermoneutral}
At this voltage the cell exchanges no heat with the room.
:::

For our four cells it is 0.416, 1.133, 1.481 and 1.863 V. In three cells it lies *above* the voltage at rest. No cell that works can reach it, because a working cell has at most its voltage at rest. So these cells give heat at each current. For lead it lies below, and there a slow cell can work without heat.

::: figure fig:ent-no-heat-voltage {fig=p7-06-no-heat-voltage width=1}
The heat of a cell with hydrogen, oxygen and water, for one ampere, against the voltage. Left of 1.229 V the cell gives current and heat. Right of 1.481 V the splitting of water gives heat. Between the two the splitting runs and *takes* heat. Computed for 25 °C.
:::

Look at the middle part of @fig:ent-no-heat-voltage. If you push the current backward, water splits. For this you need at least 1.229 V. But the reaction asks for more energy than that: it needs $T\Delta S$ as heat. At 1.30 V the wire brings a part, and the room must bring 0.18 J for each coulomb. Only from 1.481 V on does the wire pay for everything.

So 1.481 V is the honest price of splitting water when nobody brings heat. (This is about industrial plants. Splitting water makes a gas that explodes, and it is nothing for a kitchen.)

The same holds for a battery that you charge. A cell that gives heat when it works slowly takes heat when you charge it slowly, and a lead cell does the opposite. At rest both directions have the same $T\Delta S$, with the other sign.

::: figure fig:ent-check-cold-or-warm {fig=p7-06-check-cold-or-warm width=1}
For questions 1 and 2. Four cells. The full mark is the voltage at rest, and the open mark is the thermoneutral voltage. Invented cells.
:::

::: check chk:cells-that-take-heat
1. Which cells of @fig:ent-check-cold-or-warm get colder when they work with a tiny current?
2. Which one gets colder when you *charge* it with a tiny current? And which one does not care?
3. Somebody says: "The lead cell makes 12 kJ out of nothing." Answer in one sentence.
4. A cell has a positive slope of 0.1 mV/K and one electron. How far, and to which side, is its thermoneutral voltage from its voltage at 25 °C?
:::
