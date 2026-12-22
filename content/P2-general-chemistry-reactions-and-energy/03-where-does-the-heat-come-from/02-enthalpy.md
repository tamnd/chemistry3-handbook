---
title: Enthalpy
---

Vinegar runs over baking soda. It foams, and the liquid gets cold. The vinegar brings the hydrogen ions, and the gas in the foam is carbon dioxide:

::: reaction rxn:hea-soda (Baking soda and an acid)
$$
\ce{NaHCO3(s) + H+(aq) -> Na+(aq) + CO2(g) + H2O(l)}
$$
:::

The gas needs room. It had none before, for it was part of a solid. Now it pushes the air of the kitchen away, and the air pushes back. To move something against a push is [work]{.idx}, and work costs energy. This is a second way for energy to leave the system, and it has nothing to do with a difference of temperature.

Does the heat depend on it? Think of the reaction twice, and only on paper, because gas in a closed vessel can burst it. The amounts are the same, and each time heat comes in until the liquid is back at 25 °C. The first time the vessel is closed with a lid that cannot move. The second time it is open to the air. @fig:hea-piston-work draws the air as a piston that rests on the gas.

::: figure fig:hea-piston-work {fig=p2-03-piston-work width=1}
The same reaction with 0.200 mol of soda, at 25 °C at the start and at the end. (a) The lid is fixed, so no work is done, and 5.77 kJ of heat come in. (b) The gas lifts the piston and pays 0.50 kJ for it, so 6.27 kJ of heat come in. Calculated from [@wagman1968], as if all the gas came out of the liquid. A drawing: in a tight vessel the pressure would rise and could break it, so never close one.
:::

The reaction is the same and the heat is not. So heat is not a property of the substances. It depends on what you do on the way. That looks bad for a science of heat. We rescue it with one condition.

## The heat at constant pressure {#sec:hea-constant-pressure}

Add up all the energy that the system has inside, the motion of its particles and the pulls between them. The sum is the [internal energy]{.idx} $U$. Nobody knows the whole sum, and nobody needs it, for only its change shows up in an experiment.

Energy is conserved. So $U$ changes only by what crosses the border: heat $q$, and work $w$. We count work like heat, as positive when it goes into the system.
$$ \Delta U = q + w $$ {#eq:hea-first-law}

::: derivation der:hea-constant-pressure (Heat at constant pressure) {lean="none: two lines of algebra, with the physics in the assumptions"}
The system has the volume $V_1$ and the internal energy $U_1$ at the start, and $V_2$ and $U_2$ at the end. The air presses on it with the constant pressure $p$, and the system itself has this pressure at the start and at the end.

What is the work? Work is force times distance. The air pushes on the piston with a force, and this force is the pressure times the area of the piston. The area times the distance that the piston moves is the volume that the system gains, $V_2 - V_1$. So the system does the work $p\,(V_2 - V_1)$ on the air. This energy leaves the system, and it gets a minus sign:
$$ w = -p\,(V_2 - V_1). $$
Put this into @eq:hea-first-law and solve for the heat:
$$ q = U_2 - U_1 + p\,(V_2 - V_1). $$
Now sort the terms, those of the end first and those of the start after them:
$$ q = (U_2 + pV_2) - (U_1 + pV_1). $$
Each bracket belongs to one state of the system. No word of the way between them is left.
:::

The heat is the difference of one quantity between the end and the start. A quantity that does this work deserves a name.

::: definition def:hea-enthalpy (Enthalpy) {lean="none: a definition, with nothing to prove"}
The **enthalpy** of a system with the internal energy $U$, the pressure $p$ and the volume $V$ is
$$ H_\mathrm{sys} = U + pV. $$ {#eq:hea-enthalpy}
Its unit is the joule. At constant pressure, and with no work but that of the volume, the heat is the change of the enthalpy:
$$ q = \Delta H_\mathrm{sys}. $$ {#eq:hea-q-is-dh}
:::

Think of a mountain. Two paths go from one hut to a higher one, as in @fig:hea-state-not-route. One climbs steadily, the other goes over a peak and comes down again to the hut. You sweat a different amount on each. But the difference of height between the two huts is the same, and you can look it up on a map before you walk. Enthalpy is like height, and the heat of a careless experiment is like sweat. At constant pressure you read the height from the sweat.

::: figure fig:hea-state-not-route {fig=p2-03-state-not-route width=0.8}
Two paths, one difference of height. For a quantity like height or enthalpy, only the start and the end count. A drawing, with no scale.
:::

A quantity that depends only on the state, and not on how the system got there, is a [state function]{.idx}. The volume is one, and so are $U$ and $H_\mathrm{sys}$. Heat and work are not.

How much is the work of the volume worth? Let us go back to the soda.

::: example ex:hea-soda (Lifting the air)
For \ce{NaHCO3(cr) + H+(aq) -> Na+(aq) + CO2(g) + H2O(l)} the table gives $\Delta H^\circ = \qty{31.35}{kJ/mol}$. You take $n = \qty{0.200}{mol}$ of soda, about 17 g, at $T = \qty{298.15}{K}$. How much of the heat goes into lifting the air?

The heat at constant pressure is
$$ q = n \times \qty{31.35}{kJ/mol} = \qty{6.27}{kJ}. $$
The new volume is that of the gas, since the liquid hardly changes its volume. For a thin gas $p\,\Delta V = n R T$, so
$$ w = -n \times \const[4]{R} \times T = \qty{-496}{J}. $$
The internal energy goes up by the sum of the two:
$$ \Delta U = q + w = \qty{5.77}{kJ}. $$
Eight percent of the heat went into the air. The same 496 J would lift a one-litre bottle of water by 50 metres.
:::

Here a gas forms from things that are not gases, and the work is large. When only liquids and solids take part, the volume changes by a millilitre or so, and the work is about a tenth of a joule. Then $\Delta H_\mathrm{sys}$ and $\Delta U$ are the same for every purpose of this book.

## For each mole of the equation {#sec:hea-per-mole}

Twice the soda takes twice the heat. To get a number that belongs to the reaction and not to your spoon, divide by the extent $\xi$ of Chapter 1:
$$ \Delta H = \frac{\Delta H_\mathrm{sys}}{\xi}. $$ {#eq:hea-per-mole}
This is the [reaction enthalpy]{.idx}. Its unit is kJ/mol, and "mol" means one mole of the equation as you wrote it. A small circle, as in $\Delta H^\circ$, says that each substance is in its [standard state]{.idx}. For a gas, a liquid or a solid this is the pure substance at a pressure of 1 bar, and a gas is counted as an ideal gas. For a dissolved substance it is 1 mol/L, with particles that do not feel each other. The values of this volume are for 25 °C.

The sign works as for heat. An endothermic reaction has $\Delta H > 0$ and an exothermic one has $\Delta H < 0$.

@fig:hea-ladder-water draws the enthalpies for hydrogen that burns. A drawing of this kind is an energy ladder. Each rung is a set of substances, and an arrow down is heat that comes out.

::: figure fig:hea-ladder-water {fig=p2-03-enthalpy-ladder-water width=0.8}
One mole of $\ce{H2}$ and half a mole of $\ce{O2}$ above the water that they make, to scale. The arrows give $\Delta H^\circ$ in kJ/mol at 25 °C [@wagman1968]. Only differences are drawn, so the ladder has no zero.
:::

You can read three things from it.

**The state of the substances counts.** With steam as the product, 241.82 kJ come out. With liquid water it is 285.83 kJ. The \qty{44.01}{kJ} between them come out when the steam condenses. So write (g) or (l) in the equation, or the number means nothing.

**The way back has the other sign.** To split a mole of liquid water you must climb the same step, with $+285.83$ kJ.

**The equation counts.** Nothing in the ladder says that you must burn one mole. For $\ce{2H2 + O2 -> 2H2O}$ all steps are twice as high, and $\Delta H^\circ$ is $-571.66$ kJ/mol. The flame is the same.

::: pitfall pit:hea-per-mole-of-what (Per mole of what?)
A statement like "water has $-571.66$ kJ/mol" cannot be used. Give the equation beside the number, with the states. If you want the heat for each mole of water, divide by its coefficient.
:::

## Where the rule stops {#sec:hea-where-it-stops}

The rule $q = \Delta H_\mathrm{sys}$ has two conditions, and both can fail.

- **The pressure is not constant.** In a closed steel vessel the volume is constant instead. There the heat is $\Delta U$, as in part (a) of @fig:hea-piston-work, and you have to add the $pV$ part yourself.
- **There is other work.** In a fuel cell, hydrogen and oxygen turn into water too, and drive a motor with their current. The step on the ladder is the same $-285.83$ kJ. But a part of it leaves as electrical work, so less heat comes out.

In both cases $\Delta H^\circ$ in the table stays what it is. Only the heat is another one.

The temperature is a smaller worry. The start and the end must have the same one, and the table has 25 °C. For liquid water from its elements, $\Delta H^\circ$ at 100 °C differs by about 2.4 kJ/mol, computed with constant heat capacities from the table. That is less than one percent.

::: check chk:enthalpy
1. Plaster sets in an open bucket and gets warm. The system is the plaster with its water. What are the signs of $q$ and of $\Delta H_\mathrm{sys}$, once it is back at the temperature of the room?
2. For $\ce{N2(g) + 3H2(g) -> 2NH3(g)}$ at constant pressure, does the air do work on the system or the system on the air?
3. A table gives $\Delta H^\circ = -890.36$ kJ/mol for $\ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)}$. What is it with $\ce{H2O(g)}$ as the product? Use @fig:hea-ladder-water.
4. Two students measure the heat of the same reaction. One uses a closed steel vessel, the other an open cup, and their values differ by 2 percent. Must one of them be wrong?
5. "The enthalpy of the system is the heat in it." Give one reason why this cannot be right.
:::

We have a quantity that belongs to the substances, and a rule that turns heat into it. What is missing is the heat. No instrument shows joules that cross a border. A thermometer shows degrees. How do you get from one to the other, with a cup from the kitchen?
