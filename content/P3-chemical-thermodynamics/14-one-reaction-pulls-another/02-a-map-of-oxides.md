---
title: A map of oxides
---

For tin we added two numbers. For ten oxides and six temperatures that would be a long evening. In 1944 Harold Ellingham in London had a better idea: draw all of them on one sheet [@ellingham1944]. The trick is to give every line the same shared substance in the same amount.

## The same mole of oxygen {#sec:cou-same-mole}

Write each reaction so that a metal *takes* exactly 1 mol of $\ce{O2}$:

$$ \ce{2Zn + O2 -> 2ZnO}, \qquad \ce{4/3 Al + O2 -> 2/3 Al2O3}, \qquad \ce{Sn + O2 -> SnO2}. $$

The fractions look odd, but they do one good thing. Take any two of these equations and subtract one from the other. The oxygen drops out each time, with nothing to multiply first.

::: definition def:cou-ellingham (Ellingham diagram) {lean="none: a definition, with nothing to prove"}
An **Ellingham diagram** shows $\Delta G^\circ$ against the temperature for reactions that each take 1 mol of $\ce{O2}$. Every element has its line. All gases have the pressure \const{p_std}, which is 1 bar.
:::

Here are the numbers, computed from a report of the Geological Survey of the United States [@robie1995]. The copper oxide of this chapter is the red one, $\ce{Cu2O}$. The black one, $\ce{CuO}$, has twice as much oxygen for each copper atom, and it turns into the red one when it gets hot enough.

| 1 mol of $\ce{O2}$ goes into | 298 K | 600 K | 800 K | 1000 K | 1200 K | 1400 K |
| --- | --- | --- | --- | --- | --- | --- |
| 2 $\ce{Cu2O}$ | −295.6 | −249.8 | −220.0 | −191.0 | −162.4 | −132.4 |
| 2 $\ce{PbO}$ | −377.8 | −318.6 | −277.8 | −238.0 | | |
| 2/3 $\ce{Fe2O3}$ | −496.3 | −442.4 | −408.3 | −375.2 | −342.1 | −309.2 |
| 2 $\ce{Fe_{0.947}O}$ | −489.8 | −449.2 | −423.6 | −398.0 | −371.8 | −345.6 |
| $\ce{SnO2}$ | −515.8 | −452.3 | −409.4 | −367.3 | −325.9 | −285.1 |
| 2 $\ce{ZnO}$ | −640.8 | −580.4 | −538.8 | −495.4 | −448.4 | −366.8 |
| 2/3 $\ce{Al2O3}$ | −1054.9 | −991.5 | −949.9 | −907.7 | −863.5 | −819.7 |
| 2 $\ce{MgO}$ | −1138.6 | −1073.4 | −1030.6 | −986.6 | −940.4 | −887.8 |
| 2 $\ce{CO}$ | −274.2 | −328.4 | −364.4 | −399.8 | −434.6 | −469.2 |
| $\ce{CO2}$ | −394.4 | −395.2 | −395.6 | −395.9 | −396.1 | −396.2 |

All values are in kJ for 1 mol of $\ce{O2}$. The two empty places are above the melting point of $\ce{PbO}$, where the report stops. The odd formula $\ce{Fe_{0.947}O}$ is no mistake. The oxide that holds iron with two charges always has a few empty places in its crystal, about one in twenty. Its name is wüstite, and the report measured the real solid. The oxides of lead are poisons, and here they are numbers only.

@fig:cou-ellingham-turn is the map. High on the map are the metals that hold oxygen weakly. Far down are those that hold it hard. Copper is at the top and magnesium at the bottom.

::: figure fig:cou-ellingham-turn {fig=p3-14-ellingham-turn width=1 interactive=ellingham-turn}
The map of oxides. Each line is a reaction that takes 1 mol of $\ce{O2}$, with every gas at 1 bar. Computed from the tables of [@robie1995].
:::

## Why the lines rise {#sec:cou-why-rise}

Nearly all lines go up, and nearly side by side. The slope says why. For every substance $G$ changes with the temperature by $-S$. The sum over a reaction then gives

$$ \frac{\mathrm{d}\,\Delta G^\circ}{\mathrm{d}T} = -\Delta S^\circ. $$ {#eq:cou-slope}

A solid metal takes a gas and makes a solid. One mole of gas is gone, and with it most of its entropy, 205 J/K for $\ce{O2}$ at 298 K. The two solids have little entropy, and they have about the same. So $\Delta S^\circ$ is near −200 J/K for almost every metal, and the line rises by about 0.2 kJ for each kelvin (@fig:cou-slope-of-an-oxide). The height of a line depends on the metal. The slope depends on the lost gas.

::: figure fig:cou-slope-of-an-oxide {fig=p3-14-slope-of-an-oxide width=1}
Left: the entropy before and after 2 mol of zinc take 1 mol of $\ce{O2}$ at 298 K. Right: what is lost is the slope of the line.
:::

::: example ex:cou-slopes (One slope, found twice)
Inside the border are 2 mol of zinc and 1 mol of $\ce{O2}$, which become 2 mol of $\ce{ZnO}$ at constant pressure. How steep is the line at 298 K?

*From the entropies.* The report has 43.20 for $\ce{ZnO}$, 41.63 for zinc and 205.15 for $\ce{O2}$, all in J/(mol K). So
<!-- chb:allow N007 the values come from the report at 298 K, in data/P3/oxides, and not from the table of the volume -->
$$ \Delta S^\circ = 2 \times \qty{43.20}{} - 2 \times \qty{41.63}{} - \qty{205.15}{} = \qty{-202.0}{J/K}, $$
and the line rises by 0.2020 kJ/mol for each kelvin.

*From the map.* The values at 298.15 K and 400 K are −640.8 and −620.2 kJ/mol. The slope is
$$ \frac{-\qty{620.2}{} + \qty{640.8}{}}{400 - \qty{298.15}{}} = \qty{0.202}{kJ/K}. $$

The two agree. The first number comes from heat capacities, measured from near 0 K upwards (Chapter 5). The second one has the heat of burning zinc in it.
:::

Why are the lines so straight? The enthalpy and the entropy of such a reaction both change slowly with the temperature, and their changes nearly cancel in $\Delta H^\circ - T\Delta S^\circ$. So $\Delta G^\circ$ is almost a straight line with $\Delta H^\circ$ at its left end, at 0 K, and $-\Delta S^\circ$ as its slope. You may read a value between two columns of the table with a ruler.

## Where a line bends {#sec:cou-kinks}

Follow zinc. Up to 1000 K it rises like the others. Between 1200 and 1400 K it goes up by 0.41 kJ for each kelvin, twice as steep (@fig:cou-kink-at-melting). What happened? At 1180 K zinc boils. Above this temperature the reaction is

$$ \ce{2Zn(g) + O2(g) -> 2ZnO(s)}, $$

and now three moles of gas disappear in place of one. More entropy is lost, so the line is steeper. Magnesium does the same at 1366 K.

::: figure fig:cou-kink-at-melting {fig=p3-14-kink-at-melting width=1}
The line of zinc from 600 K to 1800 K. Melting bends it so little that you cannot see it. Boiling bends it hard, because a gas has far more entropy than a liquid.
:::

Melting gives a kink too, a small one. A liquid metal has about 10 J/(mol K) more entropy than the solid, and a vapour has about 100 more than the liquid. A kink is never a jump. At the boiling point the metal and its vapour have the same $G$, so the two pieces of the line meet there.

## The scale of oxygen {#sec:cou-oxygen-scale}

Now to your prediction. A single oxide in a closed tube splits until the pressure of oxygen has the value of balance. For $\ce{2ZnO -> 2Zn + O2}$ the oxide and the metal are both pure, so each has the activity 1, and the constant is $K = p_{\ce{O2}}/p^\circ$. This is the reaction of the map turned round, so its $\Delta G^\circ$ has the opposite sign. With $\Delta G^\circ$ for the value on the map,

$$ RT\ln\frac{p_{\ce{O2}}}{p^\circ} = \Delta G^\circ. $$ {#eq:cou-oxygen}

So the height of a line is a pressure of oxygen on a logarithmic scale. Every point of the map belongs to one pressure, and the points with the same pressure lie on a straight line that starts at zero at 0 K (@fig:cou-oxygen-scale).

::: figure fig:cou-oxygen-scale {fig=p3-14-oxygen-scale width=1}
The map with its scale of oxygen. Each thin line has one pressure of $\ce{O2}$ in bar. An oxide splits when the gas around it has less oxygen than its line says.
:::

| Oxide | $p_{\ce{O2}}$ over the oxide and its metal at 1000 K, bar |
| --- | --- |
| $\ce{Cu2O}$ | $1.1 \times 10^{-10}$ |
| $\ce{PbO}$ | $3.7 \times 10^{-13}$ |
| $\ce{SnO2}$ | $6.5 \times 10^{-20}$ |
| $\ce{Fe_{0.947}O}$ | $1.6 \times 10^{-21}$ |
| $\ce{ZnO}$ | $1.3 \times 10^{-26}$ |
| $\ce{Al2O3}$ | $3.9 \times 10^{-48}$ |

Copper oxide is the first of your four, at every temperature. At 1000 K it is first by a factor of a billion. Then come tin, zinc and aluminium. Compare with the air, where oxygen has 0.21 bar. No oxide of this map splits in air at a temperature that the map reaches. Heat is not enough, and something must take the oxygen away. For aluminium oxide the number $10^{-48}$ bar has no picture any more: in a room of 30 m³ there would be less than one molecule. It is a height of $\mu$ and not a gas that you could collect.

## Who takes from whom {#sec:cou-who-takes}

Take two lines of the map at one temperature. The metal of the lower line takes the oxygen, and the metal of the upper line loses it. The gap is $\Delta G^\circ$ of the coupled reaction for 1 mol of $\ce{O2}$. All of this stays on paper. Some mixtures of a metal powder with an oxide burn white-hot and throw melted metal. The gap answers questions like these:

| At 1000 K | $\Delta G^\circ$, kJ/mol | Does it go? |
| --- | --- | --- |
| iron takes the oxygen of $\ce{Cu2O}$ | $-398.0 + 191.0 = -207.0$ | yes |
| tin takes the oxygen of $\ce{PbO}$ | $-367.3 + 238.0 = -129.3$ | yes |
| zinc takes the oxygen of $\ce{Fe_{0.947}O}$ | $-495.4 + 398.0 = -97.4$ | yes |
| lead takes the oxygen of $\ce{Fe_{0.947}O}$ | $-238.0 + 398.0 = +160.0$ | no |
| copper takes the oxygen of $\ce{ZnO}$ | $-191.0 + 495.4 = +304.4$ | no |

@fig:cou-who-takes-from-whom has the gaps as arrows.

::: figure fig:cou-who-takes-from-whom {fig=p3-14-who-takes-from-whom width=1}
A cut through the map at 1000 K. An arrow goes from the oxide that loses the oxygen down to the one that forms.
:::

Be careful with "yes". The map has every gas at 1 bar and every solid pure. In this section both sides have only solids and liquids, so there is no gas in $Q_\mathrm{r}$, and the sign of $\Delta G^\circ$ decides for the whole amount. With a gas in the reaction the sign of $\Delta G^\circ$ says only where the balance lies, and the next section has to look at the gas.

::: check chk:map-of-oxides
1. @fig:cou-check-order has lines for three metals X, Y and Z. Which metal can take the oxygen of both others at 800 K? Is this so at every temperature of the picture?
2. One of the three lines has a kink. What happened there, to the metal or to the oxide?
3. A line on a map like this falls from left to right. What can you say about the gases in its reaction?
:::

::: figure fig:cou-check-order {fig=p3-14-check-order width=0.8}
For the questions. $\Delta G^\circ$ for 1 mol of $\ce{O2}$ with three invented metals.
:::
