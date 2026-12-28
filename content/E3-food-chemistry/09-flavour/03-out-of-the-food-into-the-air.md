---
title: Out of the Food, into the Air
---

A bowl of sugar and a peeled orange stand on a table. From the door you can say that there is an orange. You cannot say that there is sugar. Both substances are there in plenty, and the nose is open. What does the orange send, and what does the sugar keep?

## What can fly {#sec:nos-what-can-fly}

To be smelled, a molecule has to travel through the air to the patch in the nose. So it must first leave the food. Molecules leave a liquid or a solid when they hold on to their neighbours only weakly. The vapour pressure measures it: it is the pressure of the gas that stands above the pure substance in a closed box when nothing changes any more.

::: figure fig:nos-what-can-fly {fig=e3-09-what-can-fly width=1}
Thirteen substances of foods, with their molar mass to the right and their vapour pressure at 25 °C upwards. Each line upwards is ten times as much. Caffeine tastes bitter and does not smell. Values from PubChem [@pubchem2026].
:::

@fig:nos-what-can-fly runs over eight powers of ten. Ethyl acetate, at the top, smells of pear drops and nail polish remover. Vanillin sits far down, a hundred thousand times lower than hexanal, the smell of cut grass. And people know vanillin well. So a high vapour pressure is not needed. What is needed is *enough* molecules, and the next section but one will show how few that can be. Caffeine is lower again by a factor of a hundred. It stays in the cup, and only the tongue meets it.

Two things keep a molecule down. The first is size. A larger molecule touches its neighbours with a larger surface, and the many weak pulls add up. A count of 2000 food odorants found most of them near a molar mass of 135 g/mol [@wikipediaaromacompound2026]. The second is hydrogen bonds. Sucrose has eight OH groups. In the crystal each of them holds on to a neighbour, and the vapour pressure is so small that nobody gives a number.

This is the first rule for smells: *small enough, and not too many hands*. Many odorants are therefore esters, aldehydes, ketones, terpenes, pyrazines or small phenols. They have one or two oxygen or nitrogen atoms and no more.

## How much is in the air above a drink {#sec:nos-air-over-water}

A food is never a pure odorant. In a drink there are perhaps a few milligrams of it in a litre of water. Then the vapour pressure of the pure substance no longer tells enough. We need to know how the substance shares itself between water and air. You know the rule. It is Henry's law, and Volume E2 has written it as a ratio (@law:mvl-henry).

::: law law:nos-air-over-food (The air over a food) {lean="none: a law of nature for thin mixtures, recalled from E2"}
Above a drink in a closed cup, the concentration of an odorant in the air is its concentration in the *water* times a constant,

$$ c_\mathrm{air} = K_\mathrm{aw}\,c_\mathrm{water} . $$ {#eq:nos-air-over-food}

It holds for thin mixtures at one temperature, after the substance had time to share itself. The sign $c_\mathrm{water}$ means what is free in the water, not what is in fat or bound to a protein.
:::

$K_\mathrm{aw}$ has no unit, when both concentrations are given in the same one. @fig:nos-air-water-oil shows the idea with dots, and the table has the values of eight odorants at 25 °C, computed from the constants in the collection of Sander [@sander2023].

::: figure fig:nos-air-water-oil {fig=e3-09-air-water-oil width=1}
One odorant shares itself between air, water and oil. The oil holds many, the water a few, the air one. Drawn as an idea: for real hexanal there would be 111 dots in the water for one in an equal volume of air.
:::

| Odorant | Smells of | $K_\mathrm{aw}$ at 25 °C | In the air above water with 1 mg/L |
| ------------ | ------------ | ------------ | ------------ |
| limonene | orange peel | 1.1 | 1.1 mg/L |
| ethyl butyrate | pineapple | 0.016 | 16 µg/L |
| hexanal | cut grass | 0.0090 | 9.0 µg/L |
| ethyl acetate | pear drops | 0.0062 | 6.2 µg/L |
| linalool | flowers | 0.0011 | 1.1 µg/L |
| diacetyl | butter | 0.00055 | 0.55 µg/L |
| guaiacol | smoke | 0.000045 | 45 ng/L |
| vanillin | vanilla | 0.00000024 | 0.24 ng/L |

Look at limonene and vanillin. One of them is a chain and a ring of carbon and hydrogen, and water has nothing to offer it. The other one has an OH group and two more oxygen atoms, and water likes it well. Between them lie more than six powers of ten.

::: example ex:nos-hexanal (Cold soup, warm soup)
*A thin soup has 1.0 mg/L of hexanal. How much is in the air above it at 5 °C, at 25 °C and at 60 °C? For hexanal $K_\mathrm{H} = \qty{0.045}{mol/(m^3 Pa)}$ at 25 °C. The constant for the change with temperature is 6400 K [@sander2023].*

First 25 °C. @eq:mvl-kaw gives

$$ K_\mathrm{aw} = \frac{1}{K_\mathrm{H}RT} = \frac{1}{\qty{0.045}{} \times \qty{8.314}{} \times \qty{298.15}{}} = \qty{0.0090}{} , $$

so there are 9.0 µg in each litre of air. At another temperature $K_\mathrm{H}$ changes by the factor $\exp\left(6400\left(1/T - 1/298.15\right)\right)$. This is 4.7 at 5 °C and 0.105 at 60 °C. We put the new constant and the new temperature in.

| Temperature | $K_\mathrm{H}$ in mol/(m³ Pa) | $K_\mathrm{aw}$ | in the air |
| ------------ | ------------ | ------------ | ------------ |
| 5 °C | 0.211 | 0.0021 | 2.1 µg/L |
| 25 °C | 0.045 | 0.0090 | 9.0 µg/L |
| 60 °C | 0.0047 | 0.077 | 77 µg/L |

*Check.* Warm soup smells stronger than cold soup, and it should. From the fridge to the plate the air gets 37 times as much. The measured constants of hexanal in the collection lie between 0.016 and 0.16, so the last digits mean little. The factor between cold and warm is better known than each value.
:::

The law speaks of a closed cup. In an open one the air moves, and what has left is carried away. Then the liquid has to deliver again, and a slow substance falls behind. So @eq:nos-air-over-food gives the most that can be there.

## Fat holds it back {#sec:nos-fat}

Now pour milk into the drink. Milk has small drops of fat in it, and many odorants prefer fat to water. They go into the drops. The air does not see them there: only what is left free in the water counts. How much is left?

Take one litre of a drink. A part $\varphi$ of its volume is fat, and $1-\varphi$ is water. The odorant has the concentration $c_\mathrm{water}$ in the water and $K_\mathrm{fw}$ times as much in the fat. The whole amount per litre is $c_0$:

$$ c_0 = (1-\varphi)\,c_\mathrm{water} + \varphi\,K_\mathrm{fw}\,c_\mathrm{water} . $$

We solve for $c_\mathrm{water}$, put it into @eq:nos-air-over-food and compare with a drink without fat, where $c_\mathrm{water} = c_0$:

$$ \frac{c_\mathrm{air}(\varphi)}{c_\mathrm{air}(0)} = \frac{1}{1 - \varphi + K_\mathrm{fw}\varphi} . $$ {#eq:nos-fat}

::: example ex:nos-fat (Three percent of fat)
*An odorant prefers fat to water by a factor $K_\mathrm{fw} = 100$. How much is left in the air above a drink with 3 % of fat by volume?*

$$ \frac{1}{\qty{0.97}{} + 100 \times \qty{0.03}{}} = \frac{1}{\qty{3.97}{}} = \qty{0.25}{} . $$

A quarter is left. The fat is only 3 % of the drink, and it holds three quarters of the odorant.

*Check.* With $K_\mathrm{fw} = 1$ the fat would be no better and no worse than water, and @eq:nos-fat gives 1, as it should. With no fat it gives 1 for every $K_\mathrm{fw}$.
:::

::: figure fig:nos-fat {fig=e3-09-fat-holds-it-back width=1}
The share that is left in the air when a drink has fat in it, for four odorants. Computed from @eq:nos-fat. As a model for $K_\mathrm{fw}$ we took the measured ratio between octanol and water, because it is known for many substances.
:::

For real odorants we need $K_\mathrm{fw}$. It is seldom measured for milk fat, but the ratio between octanol and water is known for many substances and serves as a model. For hexanal it is 60, for linalool 930, for limonene 37,000 and for diacetyl 0.046 [@pubchem2026]. @fig:nos-fat shows what follows. In full milk with 3.5 % of fat the air keeps one third of the hexanal, 3 % of the linalool, and less than one part in a thousand of the limonene. The diacetyl does not care. It likes water better, and with fat in the drink its place in the water even gets a little smaller. So it has 3 % *more* in the air.

This is why a recipe cannot swap cream for water and keep its smell. The fat is a store. It holds the odorant back in the cup, and in the mouth it gives it off slowly. The smell from the front gets weaker, and the smell from behind lasts longer. And a mixture of odorants does not only get weaker. Its *pattern* shifts, because each substance has its own $K_\mathrm{fw}$. Vanilla ice with more fat is not the same ice with less smell. It is another smell.

Proteins and starch can hold odorants too, as @sec:nos-chilli will show for one of them. For them there is no simple number like $K_\mathrm{fw}$.

::: figure fig:nos-check-cup {fig=e3-09-check-which-cup width=1}
Three closed cups with the same number of odorant molecules, twelve in each. Where they sit is left out. For the check questions.
:::

::: check chk:nos-air
1. @fig:nos-check-cup shows three closed cups with the same amount of an odorant that prefers fat. Cup A has water at 10 °C, cup B water at 50 °C, cup C milk at 10 °C. Put them in the order of the amount in the air.
2. Salt has no smell. Give the reason with one word from this section.
3. An odorant has $K_\mathrm{fw} = 0.05$ for fat over water. A cook adds fat. Does the smell above the drink get weaker?
:::

**If it were not there.** Without the step into the air a kitchen would have no smell at all. Food would still have a flavour, but only for as long as it is in the mouth, and nobody would come when dinner is ready.
