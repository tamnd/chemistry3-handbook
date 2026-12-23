---
title: Forms That Should Not Be Here
---

A diamond sits in a ring. A bottle of clean water lies in the snow at −5 °C and is still liquid. Yellow crystals of sulfur, needles from a hot melt, lie on a watch glass at room temperature. On the map none of the three has any business where it is.

They do not break a law. The rule "the lowest $\mu$ stays" tells where the matter goes if it goes. It has never told when.

## How far is a diamond from home? {#sec:ice-diamond}

In P2 you found that graphite is lower than diamond by 2.90 kJ/mol at 25 °C and 1 bar (@ex:why-diamond). There pressure was not a part of the story. Now it is. A mole of graphite takes 5.298 cm³ and a mole of diamond 3.417 cm³ [@robie1995]. Diamond is denser, so pressure lifts graphite more. Somewhere the order must turn round (@fig:ice-diamond).

::: example ex:ice-diamond (The pressure that makes diamond the lower one)
*Inside the border:* one mole of carbon at 298 K. *Across it:* the work of the press, and heat.

- *At 1 bar.* $\mu(\text{diamond}) - \mu(\text{graphite}) = +2900$ J/mol.
- *The change with pressure.* The slope of this difference is $V_\text{diamond} - V_\text{graphite} = 3.417 - 5.298 = -1.881$ cm³/mol.
- *Where is it zero?* If the volumes stay constant,
$$ p = \frac{\qty{2900}{J/mol}}{\qty{1.881e-6}{m^3/mol}} = \qty{1.54e9}{Pa}. $$

This is 1.5 GPa, fifteen thousand times the pressure of the air. The uncertainty of the 2.9 kJ/mol is 0.1, and this makes ±0.05 GPa. Both solids get a little smaller under such a pressure, and we have not counted that.
:::

::: figure fig:ice-diamond {fig=p3-09-diamond-and-graphite width=1}
The potential of diamond minus that of graphite, against the pressure, at three temperatures. Below zero diamond is the lower one. Both volumes are taken as constant. Data: [@robie1995].
:::

At 298 K and 2 GPa diamond is the lower form, and graphite stays graphite. Nothing moves. In both crystals each atom is held by strong bonds to its neighbours, and for a new crystal most of these bonds must break. Heat would help the atoms to move, but look at @fig:ice-diamond: at 1500 K the crossing lies at 4.4 GPa. So whoever makes diamonds from graphite needs heat *and* a still higher pressure. The map says how much, and it is silent on how long.

## Cold water {#sec:ice-cold-water}

At −10 °C liquid water lies 0.21 kJ/mol above ice. In 1724 Fahrenheit had water at −9.4 °C that did not freeze. He put a small bit of ice in, and it froze at once [@findlay1904, page 30]. Such water is called *supercooled*. A state that lasts, although another one is lower, is *metastable*.

Its vapour pressure tells the same story. A higher $\mu$ of the liquid means a higher $\mu$ of its vapour, and so a higher pressure.

| Temperature | Vapour pressure of cold water | Vapour pressure of ice | Quotient, measured | Quotient, computed |
| --- | --- | --- | --- | --- |
| −4 °C | 3.450 mmHg | 3.334 mmHg | 1.035 | 1.040 |
| −8 °C | 2.558 mmHg | 2.379 mmHg | 1.075 | 1.081 |
| −10 °C | 2.197 mmHg | 1.999 mmHg | 1.099 | 1.102 |
| −15 °C | 1.492 mmHg | 1.279 mmHg | 1.167 | 1.158 |
| −20 °C | 1.005 mmHg | 0.806 mmHg | 1.247 | 1.216 |

The pressures are from Findlay's table [@findlay1904, page 31]. The last column needs no pressure at all. If both vapours are ideal gases, the difference of the potentials is $RT\ln(p_\text{water}/p_\text{ice})$. So the quotient is $e^{\Delta\mu/RT}$, and $\Delta\mu$ comes from the heat of melting and the heat capacities. For −10 °C it is 213 J/mol, and $e^{213/2188} = 1.102$. @fig:ice-cold-water has both lines.

::: figure fig:ice-cold-water {fig=p3-09-cold-water-waits width=1}
Below 0 °C the line of cold water runs on above the line of ice. The lines are computed, the points are the old measurements [@findlay1904]. The arrow shows where the water goes if both stand in one closed box.
:::

Put a dish of supercooled water and a dish of ice into one closed box. The vapour has more pressure than ice allows and less than water allows. So water leaves its dish, goes through the air and settles on the ice. In the end only ice is left, and the two never touched.

## Why wait? {#sec:ice-small-start}

What does cold water wait for? It waits for a first crystal. A crystal starts small, and in a small crystal most of the molecules sit at the border. There they have neighbours of the wrong kind on one side. That costs.

How many are at the border? Take a cube with $m$ molecules along each edge. It has $m^3$ molecules, and $(m-2)^3$ of them lie inside.

| Molecules along an edge | All | At the border | Share at the border |
| --- | --- | --- | --- |
| 3 | 27 | 26 | 96 percent |
| 10 | 1000 | 488 | 49 percent |
| 30 | 27,000 | 5048 | 19 percent |
| 100 | 1,000,000 | 58,808 | 6 percent |

Now an account with an invented price. Each molecule that becomes ice at −10 °C brings 0.213 kJ/mol. Suppose that a molecule at the border costs 1 kJ/mol. For the small cube with 10 along the edge the gain is 213 and the cost 488, in the same unit. It loses. With 27 along the edge the gain is 4193 and the cost 4058, and for the first time the whole account is paid. But the turn comes earlier. The sum of cost and gain is largest at 18 along the edge. Below 18 each new layer costs more than it brings, and above 18 it brings more than it costs. So crystals below this size melt away again, and only a lucky one gets over the hill. From there on it grows. A speck of dust or a bit of ice gives a ready surface, and then the wait is over (@fig:ice-small-start).

::: figure fig:ice-small-start {fig=p3-09-small-start-costs width=1}
Three cubes with their borders in colour, and the account for each size at −10 °C. The price of 1 kJ/mol for a border molecule is invented. The gain grows with the volume and the cost with the surface, so the sum climbs first and falls later. The top is at 18 along the edge.
:::

This explains a rule that looks unfair at first. Water can wait below its melting point, but ice does not wait above it. Nobody had seen ice above 0 °C at 1 atm, says Findlay [@findlay1904, page 30]. Ice in air always has a surface, and a melt can begin there without a costly start.

## Two sulfurs {#sec:ice-sulfur}

::: example ex:ice-sulfur (What does the line of sulfur tell about its volume?)
*Inside the border:* one mole of sulfur atoms at 95.5 °C, half in each crystal form. *Across it:* heat and the push of the outside pressure.

At 95.5 °C rhombic sulfur changes into monoclinic sulfur. The table of 1995 puts the change at 368.3 K, and there it has the entropies 37.01 and 38.10 J/(mol K) for one mole of atoms [@robie1995]. One atmosphere moves the change by 0.04 to 0.05 K [@findlay1904, page 37].

- *The heat.* $\Delta S = 1.09$ J/(mol K), so $\Delta H = 368.3 \times 1.09 = 401$ J/mol.
- *The volume.* Solve @eq:ice-clapeyron for $\Delta V$, with 0.045 K for 101,325 Pa:
$$ \Delta V = \frac{\Delta H}{T}\,\frac{\mathrm{d}T}{\mathrm{d}p} = \qty{1.09}{J/(mol K)} \times \frac{\qty{0.045}{K}}{\qty{101325}{Pa}} = \qty{4.8e-7}{m^3/mol}. $$

So one mole grows by about 0.48 cm³. Rhombic sulfur takes 15.5 cm³, so this is 3 percent. Nobody had to measure a volume near 100 °C. The range of 0.04 to 0.05 K gives 0.43 to 0.54 cm³.
:::

Two solids change into each other slowly. The atoms have to leave one order and find another, with no liquid to help them. Sulfur that comes from a melt is monoclinic. At room temperature the rhombic form lies lower by about 0.08 kJ/mol, and yet the needles stay for a while. It works in the other direction too. If you heat the rhombic crystals fast, they have no time for the change, and they melt at 114.5 °C [@findlay1904, page 38]. This is the open circle in @fig:ice-sulfur, a melting point in the country of another solid.

## Lower is not faster {#sec:ice-lower-faster}

@fig:ice-lower-faster has the difference in $\mu$ beside the time. The diamond has by far the largest difference, and it waits longest. The largest drop is not the fastest one. You had this in P2 for reactions: thermodynamics looks at the two ends, and the speed lives on the hill between them.

::: figure fig:ice-lower-faster {fig=p3-09-lower-and-faster width=1}
Four things that stand in the wrong field. The second column comes from the map. The last column does not: it comes from experience.
:::

For the map this means a small addition. Each field carries the words "in the end". A phase that you find there today may be another one. But no phase that waits has forgotten the map. Give it a seed, or heat, or time, and it goes the way that the map shows, and never the other way.

::: check chk:ice-forms
@fig:ice-check-forms has a table with gaps.

1. Fill the gaps with "yes" or "no".
2. Which row cannot be true for any substance?
3. A friend says: "Diamond is stable. Nothing happens to it in a million years." Which word is wrong, and which one fits?
4. Somebody keeps a dish with ice and a dish with water in one closed box at +5 °C. In which direction does the matter go through the air?
:::

::: figure fig:ice-check-forms {fig=p3-09-check-forms width=0.9}
For @chk:ice-forms.
:::
