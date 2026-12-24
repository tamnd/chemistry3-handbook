---
title: The heat of a working cell
---

A battery that works hard gets warm. How much of this warmth belongs to the reaction, and how much to the haste? You can only save the second part.

## Volts that are missing {#sec:ent-volts-missing}

Let the cell give the current $I$, and let $U$ be the voltage at its ends while it works. In each second the charge $I$ passes, and the reaction gives $-\Delta H/(zF)$ joules for each coulomb. The wire carries $U$ joules for each coulomb away. What is missing stays as heat.

::: derivation der:ent-heat-of-a-cell (The heat for each second) {lean="none: the first law for one second"}
*The chemistry gives* for each second $I\cdot\dfrac{-\Delta H}{zF} = I\,E_\mathrm{tn}$.

*The wire takes* for each second $I\,U$.

*The first law.* The cell keeps its temperature, so the rest must leave as heat: $I\,(E_\mathrm{tn} - U)$.

*Split it.* Put $E_\mathrm{tn} = E - T\,\mathrm{d}E/\mathrm{d}T$ into it, from @eq:ent-thermoneutral:
$$ I\,(E_\mathrm{tn} - U) = I\,(E - U) - I\,T\,\frac{\mathrm{d}E}{\mathrm{d}T}. $$ {#eq:ent-two-parts}
:::

::: law law:ent-heat-of-a-cell (The heat of a working cell) {lean="none: a law of nature; it is the first law of thermodynamics for a cell"}
A cell that keeps its temperature and gives the current $I$ at the voltage $U$ gives the heat
$$ \dot q = I\,(E_\mathrm{tn} - U) $$ {#eq:ent-heat-of-a-cell}
to the room in each second. When a current is pushed backward through the cell, the heat is $I\,(U - E_\mathrm{tn})$. A negative value means that the cell takes heat.
:::

The law does not ask what happens inside. It needs two voltages and a current, and it holds for a cell of any kind, as long as one reaction makes the whole current.

::: figure fig:ent-where-the-heat-is-made {fig=p7-06-where-the-heat-is-made width=1}
Where the volts of a working cell stay. Two parts are the price of haste: at the borders and in the water. The third part is the entropy of the reaction, and it changes its sign when the current turns round. A drawing, not to scale.
:::

@eq:ent-two-parts has two different parts, and you should keep them apart:

- $I\,(E - U)$ is the **price of haste**. It is never negative. You pay it for a quick border (Chapter 7), for ions that must walk (Chapter 1), and for a crowd that thins out (Chapter 9). A smaller current makes it smaller, and a better cell too.
- $-I\,T\,\mathrm{d}E/\mathrm{d}T$ is the entropy of the reaction. No engineer can change it. It turns its sign when the current turns.

## Cool first, warm later {#sec:ent-cool-first}

Take a lead cell with an inner resistance of 0.010 ohm. (The resistance is invented, and we say that all haste is this one resistance.) Then the price of haste is $0.010\,I^2$, and the entropy part is $-0.0617\,I$, both in watts. One grows with the square and the other one with the current itself. So the entropy wins first, and later it has no chance.

::: figure fig:ent-heat-with-current {fig=p7-06-heat-with-current width=1}
The heat of a lead cell against its current, for an inner resistance of 0.010 ohm. Below 6.2 A the cell takes more heat than it makes. A model, computed.
:::

::: example ex:ent-lead-with-current (One cell, three currents)
*1 A.* $0.010 - 0.062 = \qty{-0.052}{W}$. The cell takes heat.

*6.2 A.* The two parts are level. Such a cell is neither warm nor cold.

*50 A.* $25 - 3.1 = \qty{21.9}{W}$. If the cell weighs so much that it needs 1 kJ for each kelvin, it warms by 1.3 K in each minute.
:::

At 50 A this is still a small part beside the 71 W of work that the wire gets. But a pack has many cells, and the cells in the middle have only warm neighbours. This is why large packs have cooling, and Volume T15 calculates it.

::: figure fig:ent-slow-and-fast {fig=p7-06-slow-and-fast width=1}
The same charge, one ampere-hour, out of the lead cell of the text at three currents. Work and heat for each. The sum is always the same, because the reaction is the same. Computed from the model.
:::

@fig:ent-slow-and-fast says it once more. The *sum* of work and heat does not depend on the current. The current only decides how it is shared.

## The warmth of a fuel cell {#sec:ent-fuel-cell}

A cell with hydrogen and oxygen has 1.229 V at rest and 1.481 V without heat. Say that it works at 0.70 V. For each ampere it gives 0.70 W to the wire and $1.481 - 0.70 = \qty{0.78}{W}$ to the room.

Split the heat. The entropy has $1.481 - 1.229 = \qty{0.25}{W}$, and nobody can save it. The haste has 0.53 W, and a better cell saves a part of it.

::: figure fig:ent-fuel-cell-heat {fig=p7-06-fuel-cell-heat width=1}
Each joule for one coulomb in a hydrogen cell, at three working voltages. Dark: work. Middle: price of haste. Light: entropy of the reaction. The full height is 1.481 V. Computed for 25 °C and liquid water.
:::

People say that such a cell has "47 percent". Others say 57 percent for the same cell. Both are right. The first ones divide 0.70 by 1.481, the whole heat of the reaction. The second ones divide by 1.229, the best work. Whenever you read an efficiency, ask what stands below the line.

## What a voltmeter cannot tell {#sec:ent-cannot-tell}

You know the heat of the whole cell now. Which of its two electrodes gets warm?

The volts do not say it. A voltmeter sees two borders at once, and its slope is an entropy of the *whole* reaction. Tables do give a slope for one electrode, against a hydrogen electrode of the same temperature. But there somebody has decided that the hydrogen electrode has the potential zero at *each* temperature (@def:sit-hydrogen-scale). So half of the answer is an agreement.

The two electrodes do have two heats, and these are real. You would have to measure them with a thermometer at each electrode. It is the old pattern of this volume: the *cell* is a fact, and the half needs one more idea.

::: check chk:the-heat-of-a-working-cell
1. A cell with $E_\mathrm{tn} = \qty{1.13}{V}$ works at 1.00 V with 2.0 A. How much heat does it give for each second?
2. Why does the price of haste grow with the *square* of the current in our model?
3. The lead cell of the text gets another inner resistance of 0.005 ohm. From which current on does it give heat?
4. A cell is charged and then discharged, with the same small current. Its entropy part made 5 kJ of heat on the way out. What did it do on the way in? And the price of haste?
:::
