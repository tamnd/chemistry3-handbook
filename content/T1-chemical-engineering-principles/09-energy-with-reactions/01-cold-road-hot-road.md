---
title: Cold road, hot road
---

You want to know how much heat a boiler takes out of a gas flame. So you look for the heat of the reaction. The table gives it for 25 °C. But no flame has 25 °C! The gas burns at far more than 1000 °C, and it leaves the boiler with 200 °C. Do you need a table for 1500 °C now, and one for 200 °C?

You need neither. You need one table and one good idea.

## Take the road that you know {#sec:enr-cold-road}

Think of a mountain. You start at a hut and end at another hut, and you want to know how much higher the second one is. There is a hot road and a cold road. The hot road climbs high up into the rocks and comes down again. The cold road runs along the lake and climbs a little at the end. Both arrive at the same hut. So both have gained the same height.

Enthalpy is such a height. It depends on the state in which a substance is, and not on the way it came there. This is the law of Hess (@sec:hea-hess-law). It is also the whole trick of this chapter.

::: figure fig:enr-cold-road-hot-road {fig=t1-09-cold-road-hot-road width=1}
Two roads from methane and air at 25 °C to the gas in the chimney at 200 °C. On the hot road the gas burns, gets hot and is cooled. On the cold road it reacts at 25 °C and is warmed afterwards. The difference between the first height and the last one is the same.
:::

*The hot road* is what happens. The gas burns and all the heat stays in it at first, so it gets hot. Then it gives heat to the water of the boiler and cools to 200 °C.

*The cold road* is what we compute. We let the gases react at 25 °C, as if a magician held the temperature. For this we have a table. Afterwards we warm the products from 25 to 200 °C. For this we have a table, too.

Nothing in the world takes the cold road. That does not matter. A road that nobody walks still tells you the height of the hut (@fig:enr-cold-road-hot-road).

::: example ex:enr-methane (One mole of methane)
*The question.* Methane burns, and all is at 25 °C at the beginning and at the end. How much heat is that for one mole?

*The reaction.* $\ce{CH4 + 2O2 -> CO2 + 2H2O}$.

*The table* has the heats of formation in kJ/mol: methane $-74.87$, carbon dioxide $-393.52$, water as a vapour $-241.83$, and oxygen 0 [@nistmethane2026; @nistheats2026].

*Products minus reactants* (@eq:hea-formation), with water as a vapour:
$$ \Delta_\mathrm{r}H = \qty{-393.52}{kJ/mol} + 2 \times (\qty{-241.83}{kJ/mol}) - (\qty{-74.87}{kJ/mol}) = \qty{-802.3}{kJ/mol} . $$

*And if the water becomes liquid?* Each mole of water gives another 44.0 kJ when it turns into drops at 25 °C. There are two of them:
$$ \qty{-802.3}{kJ/mol} - 2 \times \qty{44.0}{kJ/mol} = \qty{-890.3}{kJ/mol} . $$

*Look back.* Both numbers are negative, so heat goes *out*. They differ by the factor $890.3/802.3 = 1.11$. This small factor has misled many buyers of a boiler, and Section 9.2 is about it.
:::

## The elements are the sea level {#sec:enr-sea-level}

In Chapter 8 you could put the zero of the enthalpy where you liked. Water had its own zero, and sugar had another one (@sec:enf-own-zero). It was allowed because each substance that came in went out again. Its zero stood on both sides and fell away.

Now this is over. Methane goes in and does not come out. If methane has its zero at home and carbon dioxide has a different one, the difference between them means nothing. You would measure one hut from the sea and the other one from the floor of a cellar.

So all substances need *one* sea level. What do methane, oxygen, carbon dioxide and water have in common? The atoms. We take the elements in their usual form at 25 °C as the sea level, and the heat of formation is the height of a substance above the sea or below it (@fig:enr-elements-as-sea-level).

::: figure fig:enr-elements-as-sea-level {fig=t1-09-elements-as-sea-level width=1}
Heats of formation as heights. The elements are the sea level. Most of the substances here lie under water, and a reaction that goes down gives heat.
:::

If the substance is warmer than 25 °C, it lies a little higher. This is the warming, and for one mole we write it as $\Delta h(T)$. So the height of one mole at the temperature $T$ is
$$ h(T) = \Delta_\mathrm{f}H^\circ + \Delta h(T) , \qquad \Delta h(\qty{25}{\degree C}) = 0 . $$ {#eq:enr-height}

This table has the warming for the four gases in a chimney. The page of the NIST for each gas has an equation for it, and we have put the temperatures in [@nistheats2026].

| Warming of one mole from 25 °C, kJ | 100 °C | 150 °C | 200 °C | 500 °C | 1000 °C | 1500 °C | 2000 °C |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| carbon dioxide | 2.91 | 4.97 | 7.12 | 21.4 | 48.6 | 77.8 | 108.0 |
| water, vapour | 2.53 | 4.25 | 5.98 | 17.0 | 37.7 | 61.4 | 87.0 |
| oxygen | 2.22 | 3.73 | 5.25 | 14.9 | 32.4 | 50.7 | 69.6 |
| nitrogen | 2.19 | 3.65 | 5.12 | 14.2 | 30.6 | 48.0 | 66.0 |

Table: The warming $\Delta h(T)$ of one mole of a gas.

Compare it with the 802 kJ of the reaction. To warm a mole of nitrogen by 175 degrees takes 5 kJ. *Reactions move far more energy than temperatures do.* This is why a little gas heats so much water.

## The account of a box with a reaction {#sec:enr-account}

Now we have all we need. Put the heights of @eq:enr-height into the balance of Chapter 8, and count in moles instead of kilograms.

::: theorem thm:enr-reaction-in-a-flow (The energy balance of a steady box with a reaction) {lean="none: it follows from the law of nature of Chapter 8, and the page gives its derivation"}
Streams go through a box, and nothing inside it changes with time. One reaction runs in it with the extent $\dot\xi$ in each second. $\Delta_\mathrm{r}H$ is its reaction enthalpy at 25 °C, and $\Delta h_i(T)$ is what warms one mole of the substance $i$ from 25 °C to $T$. Then
$$ \dot Q + \dot W_\mathrm{s} = \dot\xi\,\Delta_\mathrm{r}H + \sum_\mathrm{out} \dot n_i\,\Delta h_i(T_\mathrm{out}) - \sum_\mathrm{in} \dot n_i\,\Delta h_i(T_\mathrm{in}) . $$ {#eq:enr-flow}
:::

*Why?* @thm:enf-flow says that heat and work are the enthalpy of all that goes out minus the enthalpy of all that goes in. Each mole has the height $\Delta_\mathrm{f}H^\circ_i + \Delta h_i$. The parts with $\Delta h_i$ stand in the equation already. The parts with $\Delta_\mathrm{f}H^\circ_i$ remain. For each substance they have the factor "moles out minus moles in", and this is $\nu_i\,\dot\xi$ (@def:eqp-extent). So they add up to $\dot\xi \sum \nu_i\,\Delta_\mathrm{f}H^\circ_i$, which is $\dot\xi\,\Delta_\mathrm{r}H$ (@eq:hea-formation).

In words: *cool everything that comes in to 25 °C, let it react there, and warm everything that leaves.* The three parts of the equation are the three parts of the cold road, in another order.

::: figure fig:enr-look-here-first {fig=t1-09-look-here-first width=1}
Look here first. Fuel and air come in with one temperature, and the smoke leaves with another. Each stream has two parts in its height. The red arrow is what you want to know.
:::

Before you compute, draw the box and write a temperature at each arrow (@fig:enr-look-here-first). After that nobody needs the equation. You need a table with three rows (@fig:enr-steps-of-the-account).

::: figure fig:enr-steps-of-the-account {fig=t1-09-steps-of-the-account width=1}
The account of the boiler as a table with three steps, for one mole of methane, 20 percent excess air and smoke of 200 °C.
:::

::: example ex:enr-boiler (What the water of the boiler gets)
*The question.* One mole of methane burns with 20 percent excess air. Gas and air come in with 25 °C. The smoke leaves the boiler with 200 °C. How much heat does the water get?

*Step 1, coming in.* All is at 25 °C already, so this is 0.

*Step 2, reaction at 25 °C.* $1 \times (-802.3) = -802.3$ kJ. The water leaves as a vapour, so we take this number and not the other one.

*Step 3, going out.* We warm 1 mol of carbon dioxide, 2 mol of water, 0.40 mol of oxygen and 9.03 mol of nitrogen to 200 °C, with the table of @sec:enr-sea-level:
$$ 1 \times \qty{7.12}{} + 2 \times \qty{5.98}{} + \qty{0.40}{} \times \qty{5.25}{} + \qty{9.03}{} \times \qty{5.12}{} = \qty{67.4}{kJ} . $$

*The sum* is $-802.3 + 67.4 = -734.9$ kJ. It is negative, so 734.9 kJ go *out* of the box, into the water.

*Look back.* 67.4 of the 802.3 kJ leave by the chimney. That is 8.4 percent, and more than two thirds of it sit in the nitrogen, which did nothing at all.
:::

## Turn the reaction by hand {#sec:enr-by-hand}

The extent stands in the equation as a plain factor. Half the gas gives half the heat. That sounds dull, and it is the most useful thing about it. Whoever turns the valve of the gas turns the heat, and nothing else is needed.

::: figure fig:enr-reaction-turned-by-hand {fig=t1-09-reaction-turned-by-hand width=1 interactive=enr-reaction-by-hand}
One mole of methane in each second, all at 25 °C. The more of it reacts, the lower the stream that leaves, and the more heat comes out. In the moving version you set the share that reacts.
:::

And the other direction? In a lime kiln limestone falls apart, $\ce{CaCO3 -> CaO + CO2}$. Here the products lie *higher* than the stone, by 178.3 kJ for each mole (@sec:hea-the-table). So $\dot\xi\,\Delta_\mathrm{r}H$ is positive, and heat has to go *into* the box. If nobody brings it, the kiln gets colder and the reaction stops. A reaction that gives heat can keep itself going. A reaction that takes heat has to be fed.

::: figure fig:enr-check-sign {fig=t1-09-check-sign width=1}
Check question. Three reactions at 25 °C, with the height before and after. In which box does heat go in?
:::

::: check chk:enr-sign
1. Answer the question of @fig:enr-check-sign.
2. Gas and air of @ex:enr-boiler come in with 150 °C, because the smoke has warmed them in an exchanger. Which row of the table changes, and does the water get more heat or less?
3. A student takes the zero of each substance at 25 °C, "as in Chapter 8", and gets 67.4 kJ for the boiler of @ex:enr-boiler, with a plus. What has the student left out, and what does the sign say?
4. Why do we need no heat of reaction at 1500 °C?
:::
