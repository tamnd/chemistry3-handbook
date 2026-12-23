---
title: The route does not matter
---

You cannot burn carbon to carbon monoxide in a clean way. But look at what a laboratory can do. It can burn carbon with plenty of oxygen, and all of it turns into carbon dioxide. And it can burn carbon monoxide from a steel bottle, again to carbon dioxide and nothing else. (This gas kills, and you cannot smell it. It is not for a kitchen.) Both heats can be measured in a good calorimeter:

$$ \begin{aligned} &\ce{C(\text{graphite}) + O2(g) -> CO2(g)} &\qquad \Delta H^\circ = \qty{-393.51}{kJ/mol} \\ &\ce{CO(g) + 1/2 O2(g) -> CO2(g)} &\qquad \Delta H^\circ = \qty{-282.99}{kJ/mol} \end{aligned} $$

Now think of the ladder. Carbon with oxygen stands on one rung, and carbon dioxide on a lower one. Somewhere between them there must be a rung for carbon monoxide with the oxygen that is left over. The second measurement tells you how far above the lowest rung it is. So you know its place, and @fig:hea-hess-triangle shows it.

::: figure fig:hea-hess-triangle {fig=p2-03-hess-triangle width=0.85}
From carbon to carbon dioxide in one step, or in two with a stop at carbon monoxide. The full arrows can be measured, the dashed one is what is left. $\Delta H^\circ$ in kJ/mol at 25 °C, to scale [@wagman1968].
:::

The step that nobody can run by itself is the difference of the two others:
$$ \Delta H^\circ = \qty{-393.51}{} - (\qty{-282.99}{}) = \qty{-110.52}{kJ/mol}. $$

Burning carbon to the monoxide gives 28 percent of the heat of a full fire. The other 72 percent leave with the gas, unburned. That is why a stove with too little air is a bad heater. It is a deadly one too, for carbon monoxide has no smell and binds to the blood in the place of oxygen [@pubchem2026].

## A law, and what it stands on {#sec:hea-hess-law}

We took for granted that the two routes give the same sum. @sec:hea-constant-pressure gave the reason. At constant pressure the heat is the change of the enthalpy, and the enthalpy depends on the state and not on the way. Germain Henri Hess found the rule in 1840, from heats.

::: law law:hea-hess (Hess's law) {evidence=xp:hea-hess-1840 lean="none: a law of nature; its evidence is the experiment"}
A reaction that goes from the same start to the same end has the same $\Delta H$, in one step or in many. This is **Hess's law**. For steps that add up to the reaction,
$$ \Delta H = \Delta H_1 + \Delta H_2 + \dots $$ {#eq:hea-hess}
The start, the end and the station between the steps have the same temperature and pressure.
:::

What if it were false? Suppose that one route from A to B gave 10 kJ more than another. Then go down the first route and climb back on the second. You are at the start, with every molecule in its old place, and you have 10 kJ. Go round again. A box with A in it would heat your house for ever. Nobody has ever found such a box. The law is the conservation of energy, seen by a chemist.

That is an argument. Hess had measurements, made with a copper vessel, 7.5 litres of water and a thermometer.

::: experiment xp:hea-hess-1840 (Strong acid, weak acid)
Hess took sulfuric acid and mixed it with ammonia solution. Then he did it again with acid to which he had added some water before. Sulfuric acid gets hot with water, so a part of its heat was already gone, and the ammonia gave less. In the table the unit is the calorie, the heat that warms a gram of water by one degree. All heats are for one gram of $\ce{SO3}$ in the acid [@hess1840, sections 14 to 18].

| Water for each $\ce{H2SO4}$ | Heat with water, before | Heat with ammonia | Sum |
|:--|--:|--:|--:|
| none | 0 | 595.8 | 595.8 |
| 1 | 77.8 | 518.9 | 596.7 |
| 2 | 116.7 | 480.5 | 597.2 |
| 5 | 155.6 | 446.2 | 601.8 |
:::

He wrote: when a compound forms, the heat is constant, whether it forms directly, or indirectly and in several steps. The words are our translation. @fig:hea-hess-1840 has the four rows as bars.

::: figure fig:hea-hess-1840 {fig=p2-03-hess-1840 width=0.9}
The numbers of Hess, from 1840. The more heat the water took out before, the less was left for the ammonia. The sum stays between 595.8 and 601.8 [@hess1840].
:::

Is the evidence as good as it looks? The four sums differ by one percent. But read his notes. In the last run the thermometer rose by 1.7 degrees, and he gives one digit after the point. Half a unit of this digit is 3 percent. So the agreement is better than the thermometer, and a bit of luck must be in it. The numbers for water are not raw either. He had measured 77.2 and 77.3 for the first portion of water, 38.6 for the second one by itself, and 116.7 for both together. In his table stand 77.8, 116.7 and 155.6. These are two, three and four times 38.9, because he believed that such heats are multiples of one number. One paper with four rows does not make a law. The many thousand heats measured since then, which fit together in one table, do more. We come to that table in the next section.

## How to add equations {#sec:hea-adding-equations}

The law lets you treat equations like sums. Three moves are enough.

1. **Turn an equation around,** and $\Delta H$ changes its sign.
2. **Multiply an equation by a number,** and multiply $\Delta H$ by it.
3. **Add equations,** and add their $\Delta H$. A substance that stands on both sides drops out, if it is in the same state.

Here is an example. We know two reactions that make an oxide of nitrogen from the elements:

$$ \begin{aligned} &\text{(a)}\quad \ce{N2(g) + 5/2 O2(g) -> N2O5(g)} &\qquad \Delta H^\circ_\mathrm{a} = +\qty{11.3}{kJ/mol} \\ &\text{(b)}\quad \ce{1/2 N2(g) + O2(g) -> NO2(g)} &\qquad \Delta H^\circ_\mathrm{b} = +\qty{33.18}{kJ/mol} \end{aligned} $$

::: example ex:hea-n2o5 (A reaction that takes in heat)
Dinitrogen pentoxide falls apart, \ce{N2O5(g) -> 2NO2(g) + 1/2 O2(g)}. Chapter 6 measures how fast. Does it give heat or take it? We need the pentoxide on the left, so turn (a) around. We need two $\ce{NO2}$, so take (b) twice. In the sum the $\ce{N2}$ drops out, and of the oxygen half a molecule stays on the right. So
$$ \Delta H^\circ = \qty{-11.3}{kJ/mol} + 2 \times \qty{33.18}{kJ/mol} = \qty{55.06}{kJ/mol}. $$
The sign is plus. The reaction takes heat from the vessel.
:::

@fig:hea-hess-n2o5 has the same sum as a ladder. Here the route over the elements first goes down and then up. And there is something strange in it. The reaction climbs, and yet it runs by itself in a warm flask, until no pentoxide is left. The cold pack of our opening climbs too. "Things run downhill" is not the whole story, and Chapter 4 looks for the rest.

::: figure fig:hea-hess-n2o5 {fig=p2-03-hess-n2o5 width=0.85}
Two routes from dinitrogen pentoxide to nitrogen dioxide, one straight and one over the elements. $\Delta H^\circ$ in kJ/mol, to scale [@wagman1968].
:::

## Choose your own station {#sec:hea-own-station}

Nothing in the law asks that a route is practical. You may lead it over atoms, over diamond, or over a gas that no one can keep in a bottle. If you know the rungs, the sum is right. @fig:hea-hess-loop goes from carbon to carbon dioxide over a high station and comes back over a low one. The four steps make a closed path, and the sum of all four is zero.

::: figure fig:hea-hess-loop {fig=p2-03-hess-loop width=1 interactive=hess-loop}
A round trip in four steps, to scale. Add the four numbers in the direction of the arrows and you get zero. In the moving figure you choose the two stations, and the zero stays. Values in kJ/mol [@wagman1968].
:::

This freedom has a price. Look at diamond and graphite. Diamond turns into graphite so slowly that nobody has ever seen a ring get grey, so no cup can measure that heat. But both burn. Diamond gives 395.41 kJ for each mole of carbon, graphite 393.51 kJ, and the difference is the heat of the change: $\Delta H^\circ = -1.90$ kJ/mol.

::: pitfall pit:hea-small-difference (The error does not subtract)
Say that you burn both with a calorimeter that is right to half a percent. That is good work. Half a percent of 394 kJ is 2 kJ, for each of the two. The numbers subtract and leave 1.9 kJ. The errors do not, and together they are about 2.8 kJ, for $\sqrt{2^2 + 2^2} = 2.8$. Your result is $-1.9 \pm 2.8$ kJ/mol, so you do not even know the sign. If a small step comes from two large ones, ask first how good the large ones are.
:::

::: check chk:hess
1. For $\ce{2CO(g) + O2(g) -> 2CO2(g)}$, what is $\Delta H^\circ$? And for the reverse reaction?
2. A student adds the two equations $\ce{H2(g) + 1/2 O2(g) -> H2O(l)}$ and $\ce{H2O(g) -> H2O(l)}$ and strikes out the water. What went wrong?
3. In the last row of Hess's table the acid had already taken up five waters. Where did the 155.6 units go that are missing in the heat with ammonia?
4. Hot carbon takes oxygen away from carbon dioxide, and one gas turns into another: $\ce{C(\text{graphite}) + CO2(g) -> 2CO(g)}$. Find $\Delta H^\circ$ from the two measured values at the start of this section. Does this reaction heat a fire or cool it?
5. "The route over the atoms needs much more energy, so it has a larger $\Delta H$." What do you answer?
:::

With three moves and a few measured heats you can reach many reactions. But you need a new puzzle for each of them, and you must find the right pieces first. Is there one station that serves for all reactions, so that nobody has to puzzle any more?
