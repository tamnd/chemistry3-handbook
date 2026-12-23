---
title: How Hot a Flame
---

A gas flame on a kitchen stove is blue and thin. How hot can it be? You need no thermometer for a first answer. You need two tables and one idea.

## All the heat stays in {#sec:tab-flame-account}

The idea is an account without an exit. Suppose that methane and air come in at 25 °C and burn, and that no heat leaves. Where does the heat go? There is only one place left, the products themselves. They get hotter until they hold all of it. @fig:tab-account shows it.

::: figure fig:tab-account {fig=p3-03-flame-account width=1}
The account of a flame that loses nothing. Cold gas comes in, hot gas goes out, and no heat crosses the border. The nitrogen of the air is on both sides.
:::

Look at the nitrogen. It does not burn, but it must be warmed too. In air there are 3.76 molecules of nitrogen for each molecule of oxygen (we count the argon with it). So the full equation is
$$ \ce{CH4 + 2O2} + \qty{7.52}{}\,\ce{N2} \longrightarrow \ce{CO2 + 2H2O(g)} + \qty{7.52}{}\,\ce{N2}. $$

::: example ex:tab-flame (The hottest methane flame, if nothing falls apart)
*Inside the border:* the gas of one mole of methane with its air. *Across it:* no heat. The pressure stays, so $\Delta H = 0$ from cold gas to hot gas.

Go in two steps. First the reaction at 25 °C, with steam, because a flame has no liquid water. The tables give \qty{-802.3}{kJ/mol} for it. Then these 802.3 kJ warm the products. The tables have the heat that one mole takes up from 25 °C [@janaf1998]:

| Temperature | $\ce{CO2}$ | 2 $\ce{H2O}$ | 7.52 $\ce{N2}$ | Sum, kJ |
| ---- | --- | --- | --- | --- |
| 2300 K | 109.7 | 176.8 | 503.8 | 790.3 |
| 2400 K | 115.8 | 187.5 | 531.2 | 834.5 |

We need 802.3. That is 12.0 above the first line, and the step between the lines is 44.2. So the temperature is $2300 + 100 \times 12.0/44.2 = \qty{2327}{K}$.

*How sure?* A paper that computes the same case has 2326 K [@marzouk2023].
:::

Look at the column of nitrogen. It takes 64 percent of the heat, and it does nothing for it. What if you leave it out? With pure oxygen the same account gives 5210 K. (The paper has 5170 K for this case, less than one percent below us.) This is the reason why a welder has a bottle of oxygen and not only one of gas.

::: figure fig:tab-nitrogen {fig=p3-03-nitrogen-is-a-load width=1}
What one molecule of methane has to warm. In air there are more than ten molecules at the end, and in oxygen only three.
:::

## And nothing is that hot {#sec:tab-falls-apart}

There is no methane flame of 5210 K. What is wrong with our account? We assumed that carbon dioxide and water stay whole. Above 2000 K some of them break:
$$ \ce{CO2 -> CO + 1/2 O2}, \qquad \ce{H2O -> H2 + 1/2 O2}. $$
Breaking takes heat back. At 2000 K it is 278 kJ for a mole of carbon dioxide and 252 kJ for a mole of water. @fig:tab-falls has the share that is broken. At 2000 K it is one or two percent of the carbon dioxide and half a percent of the water. At 3000 K almost half of the carbon dioxide is gone.

::: figure fig:tab-falls {fig=p3-03-falls-apart width=0.95}
The share of each gas that is broken, if the gas is pure and at 1 bar. In Chapter 12 you will compute such curves. Here they come from the equilibrium constants of [@janaf1998].
:::

So the hotter the flame, the more of its heat goes into broken molecules, and it stops itself. For methane in pure oxygen this makes the difference between 5170 K and 3050 K [@marzouk2023].

And a real flame has one more leak. It touches something, and it shines. At a research institute in Germany a methane flame burns on a metal plate that is cooled with water, and laser light measures its temperature. There it had between 1790 K and 2100 K [@dlrflames2026]. The more gas they sent through the plate, the hotter it was, because the plate could take a smaller share from each litre of gas. @fig:tab-three-temps has the three kinds of numbers side by side.

::: figure fig:tab-three-temps {fig=p3-03-flame-temperatures width=1}
How hot are four flames? The pale bar: nothing breaks and nothing leaks. The full bar: products may break. The mark: measured for methane in air on a cooled plate. Data: [@marzouk2023; @dlrflames2026].
:::

| Methane in air | Temperature | What is left out |
| ------ | --- | ------ |
| products stay whole | 2326 K | broken molecules, all losses |
| products may break | 2224 K | all losses |
| measured on a cooled plate | 1790 to 2100 K | nothing, but it is one burner |

Each line is lower than the line above it, and you can say why. That is worth more than the number itself.

## A slow fire {#sec:tab-body}

Your body burns sugar too, at 37 °C and without a flame. A spoon of sugar in the steel vessel gives 16.5 kJ for each gram [@dickinson1915]. In your body the same gram takes a way of dozens of steps. In the end it is carbon dioxide and water again. Hess's law does not ask about the way. So the energy is the same, 16.5 kJ for each gram, as long as the start and the end are the same.

Is the end the same? For sugar and fat, nearly. For protein it is not. The body does not turn the nitrogen of protein into $\ce{N2}$. It sends it out as urea, in the urine, and urea can still burn. So the steel vessel finds more heat in protein than you do. @fig:tab-body has the numbers of a classical table from the United States.

::: figure fig:tab-body {fig=p3-03-body-as-slow-fire width=1}
From the steel vessel to the body, in kcal for one gram. Something leaves with the urine, and something is not taken up. The last column is rounded in the source [@merrill1955].
:::

## Back to the biscuit {#sec:tab-biscuit}

Now you can answer the first question of the chapter. Who measured the 480 kcal? Nobody burned this biscuit. The maker knows how much fat, carbohydrate, protein and fibre is in it. The law of the European Union gives a number for each of them [@eufood2025], and somebody multiplied. @fig:tab-label does it again.

::: figure fig:tab-label {fig=p3-03-label-to-kilojoule width=0.9}
How the label is made. Grams in 100 g of biscuit times the factor of the law. The sum is 480 kcal or 2011 kJ. The biscuit is invented, the factors are not.
:::

The factors 4, 9 and 4 are the ones of @fig:tab-body, without the digits after the point. And those began in a steel vessel in a bucket of water. So the number on the packet is a measurement, but not of your biscuit. It was made long ago on other fat, other sugar and other flour. The label gives you a mean value, and it does not say so.

::: check chk:tab-flame
@fig:tab-check-flame has three burners with the same gas. The drawing is for thinking only. Nobody leads oxygen into a burner at home, because things burn much faster in it.

1. In which one is the flame hottest, and in which one coldest? Give a reason for each.
2. The air of a burner comes in at 400 °C and not at 25 °C. Is the flame hotter? By 375 K, or by less?
3. A flame has twice as much air as it needs. What happens to its temperature, and why?
4. A label says: fat 10 g, carbohydrate 50 g, protein 10 g. How many kcal are these?
:::

::: figure fig:tab-check-flame {fig=p3-03-check-flame width=1}
For @chk:tab-flame. The same methane, three times: with air, with oxygen, and with air under a cold pot.
:::

You can now follow a heat from a thermometer to a table, from 25 °C into a furnace, and from a table into a flame. All of it was counting. Not once did we ask whether a reaction runs. The cold pack of P2 takes in heat and runs, and the next chapter starts there.
