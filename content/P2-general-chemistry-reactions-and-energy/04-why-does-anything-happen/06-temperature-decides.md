---
title: When the temperature decides
---

A piece of limestone lies on a hill. It has been limestone for millions of years, through hot summers and cold winters. Then it goes into a kiln at 1000 °C, and the next day a lighter white lump is left. The lump is quicklime, and carbon dioxide has gone up the chimney. The equation has not changed between the hill and the kiln. The temperature has.

## Four cases {#sec:why-four-cases}

In $\Delta G = \Delta H - T\,\Delta S$ the temperature multiplies only one of the two terms. At a low temperature $T\,\Delta S$ is small, and the sign of $\Delta H$ decides. At a high temperature $T\,\Delta S$ is large, and the sign of $\Delta S$ decides. When both ask for the same direction, nothing changes on the way up. When they do not, the answer turns somewhere. Two signs for each of two quantities make four cases, and @fig:why-four-cases has a reaction for each.

::: figure fig:why-four-cases {fig=p2-04-four-cases width=1}
Four reactions, and $\Delta G^\circ$ of each against the temperature, computed from the table [@wagman1968] with constant $\Delta H^\circ$ and $\Delta S^\circ$. Where the line is in the shaded part, below zero, the reaction can run by itself. The four graphs have different scales.
:::

- Hydrogen peroxide falls apart into water and oxygen. It gives out heat and makes a gas. The reaction can run at each temperature.
- Limestone takes in heat and makes a gas. It needs a high temperature.
- Nitrogen and hydrogen form ammonia. This gives out heat, and four moles of gas become two. It needs a low temperature.
- Oxygen turns into ozone. It takes in heat, and three moles of gas become two. This does not run by itself at any temperature. Ozone forms where something else drives the change, such as a spark or ultraviolet light.

Many people think that heating helps each reaction to go further. The third case shows that this is wrong. Hot ammonia falls apart into its elements. Heat makes reactions faster, which is another matter, and Chapter 6 deals with it.

## Where the answer turns {#sec:why-turning-point}

::: derivation der:why-turning-temperature (The turning temperature)
Assume that $\Delta H$ and $\Delta S$ do not change with the temperature. The answer turns where $\Delta G$ is zero, so
$$ 0 = \Delta H - T\,\Delta S, \qquad T = \frac{\Delta H}{\Delta S}. $$ {#eq:why-turning-temperature}
If $\Delta H$ and $\Delta S$ have the same sign, this temperature is positive, and the line crosses zero there. If the signs differ, the formula gives a negative number. No such temperature exists in kelvin, and the answer never turns.
:::

::: lean der:why-turning-temperature
**A computer checked this.** Lean checked that $\Delta G$ is zero at $\Delta H/\Delta S$ and at no other temperature. If the entropy goes up, $\Delta G$ is negative above this temperature and nowhere else. If the entropy goes down, $\Delta G$ is negative below it and nowhere else. If the signs of $\Delta H$ and $\Delta S$ differ, $\Delta G$ keeps its sign at every temperature above 0 K. That $\Delta H$ and $\Delta S$ stay the same when the temperature changes went in as it is.
:::

You know one such temperature. For ice it is $6007/21.99 = 273.2$ K, the melting point. Now take the limestone.

::: example ex:why-limestone (How hot must a lime kiln be?) {assume="constant-H-S"}
The reaction is
$$ \ce{CaCO3(cr, \text{calcite}) -> CaO(cr) + CO2(g)}. $$
With the table of 25 °C [@wagman1968],
$$ \Delta H^\circ = (\qty{-635.09}{} - \qty{393.51}{} + \qty{1206.92}{})\ \unit{kJ/mol} = \qty{178.32}{kJ/mol}, $$
and @sec:why-standard-entropies found $\Delta S^\circ = \qty{160.6}{J/(mol K)}$. For the limestone on its hill, at 25 °C,
$$ \Delta G^\circ = \qty{178.32}{kJ/mol} - \qty{298.15}{K} \times \qty{0.1606}{kJ/(mol K)} = \qty{130.4}{kJ/mol}. $$
The limestone stays. The answer turns at
$$ T = \frac{\qty{178.32}{kJ/mol}}{\qty{0.1606}{kJ/(mol K)}} = \qty{1110}{K}, $$
which is about 840 °C.
:::

How good is this? We used values of 25 °C for a red-hot kiln. People have also measured the heat capacities of the three substances up to high temperatures, and a table made with them has $\Delta G^\circ$ at 1100 K and at 1200 K [@stern1969]. Between the two it crosses zero near 1158 K. And there is a direct test: a laboratory heats limestone in a closed vessel that is built for this, and reads the pressure of the gas. It reaches one atmosphere at 898 °C, or 1171 K, in the measurements of Johnston, as a report on kilns gives them [@emley1913, page 12].

So the estimate from two numbers for room temperature is 5 percent too low. For a first look that is good enough, and @fig:why-limestone-turn shows why. The points of the better table lie almost on our straight line. They leave it slowly, because $\Delta H$ and $\Delta S$ both change a little and the two changes partly cancel in $\Delta G$.

::: figure fig:why-limestone-turn {fig=p2-04-limestone-turn width=1}
Lime burning. The line has constant $\Delta H^\circ$ and $\Delta S^\circ$ and crosses zero at 1110 K. The dots come from measured heat capacities [@stern1969]. The tick at 1171 K is the direct measurement. The band shows how hot the kilns of a report of 1913 were inside [@emley1913].
:::

The same report visited lime works in the United States and gives the temperature inside many of the kilns: from about 1000 °C to about 1425 °C. All of them are above the turning temperature. A kiln has to be hotter than the limit, because the heat must also get into the middle of each stone in a reasonable time.

Take the limit with care. It belongs to carbon dioxide at 1 bar. If the draught of the chimney carries the gas away, its pressure stays lower, each molecule has more room, and limestone falls apart at a lower temperature too. So the kiln has a chimney for a second reason, besides the smoke.

## A gas that is half way {#sec:why-half-way}

The brown gas $\ce{NO2}$ joins in pairs to $\ce{N2O4}$, which has no colour. The opposite change takes in heat and makes two moles of gas from one:
$$ \ce{N2O4(g) -> 2 NO2(g)}. $$
The table gives $\Delta H^\circ = \qty{57.20}{kJ/mol}$ and $\Delta S^\circ = \qty{175.8}{J/(mol K)}$. The answer turns at 325 K, which is 52 °C, the temperature of hot tap water. The gas is poisonous, so a laboratory seals it into a glass tube, and this is not for a kitchen. The tube is pale in ice water and dark brown in hot water. It goes back and forth as often as you like. @fig:why-n2o4-turn has the line.

::: figure fig:why-n2o4-turn {fig=p2-04-n2o4-turn width=0.9}
$\Delta G^\circ$ for $\ce{N2O4}$ that splits into two $\ce{NO2}$. Below 325 K the pairs are favoured, and above it the single molecules. The colour is a sketch and not a measurement.
:::

But something here does not fit. At 25 °C $\Delta G^\circ$ is +4.78 kJ/mol. That is above zero, so $\ce{N2O4}$ should not split. Yet a tube at 25 °C is brown, so some of it has split. The way out is the small circle again. $\Delta G^\circ$ compares pure $\ce{N2O4}$ at 1 bar with pure $\ce{NO2}$ at 1 bar, and the tube holds a mixture. The next chapter asks how far such a change goes before it stops.

## A ring that should be pencil lead {#sec:why-diamond}

::: example ex:why-diamond (The diamond in a ring)
Diamond and graphite are both carbon:
$$ \ce{C(cr, \text{diamond}) -> C(cr, \text{graphite})}. $$
The table gives [@wagman1968]
$$ \Delta H^\circ = \qty{-1.90}{kJ/mol}, \qquad \Delta S^\circ = (\qty{5.74}{} - \qty{2.38}{})\ \unit{J/(mol K)} = \qty{3.36}{J/(mol K)}. $$
At 25 °C the product $T\,\Delta S^\circ$ is \qty{1.00}{kJ/mol}, and
$$ \Delta G^\circ = \qty{-1.90}{kJ/mol} - \qty{1.00}{kJ/mol} = \qty{-2.90}{kJ/mol}. $$
Heat and entropy ask for the same direction. At a pressure of 1 bar diamond can turn into graphite by itself, at each temperature.
:::

No jeweller tells you this, and none has to. The diamond in a ring stays a diamond for longer than anybody can wait. The sign of $\Delta G$ tells you which side of the hill is lower. It does not tell you how high the hill between them is. In @fig:why-diamond-ledger that part has a question mark, and Chapter 6 fills it in.

::: figure fig:why-diamond-ledger {fig=p2-04-diamond-ledger width=0.9}
Diamond lies 2.90 kJ/mol above graphite at 25 °C and 1 bar. The table knows the two levels. It knows nothing about the wall between them.
:::

::: check chk:temperature-decides
1. A reaction has $\Delta H = \qty{-50}{kJ/mol}$ and $\Delta S = \qty{-100}{J/(mol K)}$. At which temperatures can it run by itself?
2. For hydrogen peroxide a friend computes a turning temperature of −1559 K. What does this number say about the reaction?
3. Ammonia forms with $\Delta H^\circ = \qty{-92.22}{kJ/mol}$ and $\Delta S^\circ = \qty{-198.75}{J/(mol K)}$ for two moles. Where does the answer turn? Why would a factory still like a hot reactor?
4. A kiln heats limestone in the open air, which has little carbon dioxide in it. Does it begin to fall apart below or above 1171 K?
:::
