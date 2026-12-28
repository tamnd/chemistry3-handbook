---
title: A Map of Liquids
---

You have a powder, and it does not dissolve in water. What do you try next? There are hundreds of liquids on the shelf of a chemical store. "Like dissolves like" is a good rule, but how *like* is like? This section turns the rule into a distance.

## Three numbers for a pull {#sec:svt-three-numbers}

Molecules of a liquid hold on to each other. You know the three kinds of pull from P1. All molecules pull a little, because their clouds of electrons move. Molecules with a positive and a negative end pull more. And an OH group can make a hydrogen bond, which is stronger still.

::: figure fig:svt-forces {fig=t3-04-forces-behind-the-axes width=1}
Three pairs of molecules, one for each kind of pull. Every liquid has the first kind, some have the second, few have much of the third.
:::

One can put a number on each kind. Take the energy that holds the molecules of one cubic centimetre of the liquid together. Split it into the three kinds, and take the square root of each part. The roots are the three numbers, and chemists name them after Charles Hansen.

::: definition def:svt-hansen (Hansen parameters) {lean="none: a definition, with nothing to prove"}
The three **Hansen parameters** of a substance say how strongly its molecules hold each other: $\delta_\mathrm{D}$ by the pull of moving electron clouds, $\delta_\mathrm{P}$ by the pull of charged ends, and $\delta_\mathrm{H}$ by hydrogen bonds. Their squares are energies for each volume, so their unit is $\sqrt{\mathrm{MPa}}$. The distance between two substances A and B is
$$ R_\mathrm{a} = \sqrt{4\,(\delta_\mathrm{D,A} - \delta_\mathrm{D,B})^2 + (\delta_\mathrm{P,A} - \delta_\mathrm{P,B})^2 + (\delta_\mathrm{H,A} - \delta_\mathrm{H,B})^2}. $$ {#eq:svt-hansen}
:::

The formula is Pythagoras in a room, with one odd thing: the factor of four before the first difference. It comes from experience. With it, the liquids that dissolve a given substance lie in something like a ball, and without it they lie in a flat egg. We give the values of a table with 132 liquids that anybody can turn on a screen [@larsen2021].

Can we trust such numbers? Here is a test. The three parts must add up to the *whole* pull, and we know the whole pull from another side: it is the heat that one needs to boil the liquid away.

::: example ex:svt-heat-and-place (Three liquids from two sides)
Ethanol (it catches fire easily) has the three numbers 15.8, 8.8 and 19.4. One mole takes 42.3 kJ to become vapour at 25 °C, weighs 46.07 g, and the liquid has a density of 0.789 g/cm³. Do the two agree?

*From the map.* The squares add up: $\delta^2 = 15.8^2 + 8.8^2 + 19.4^2 = 703$ MPa. The root is 26.5.

*From the heat.* The vapour also pushes the air away, and this costs $RT = 2.5$ kJ of the 42.3. So 39.8 kJ hold one mole together. One mole fills $46.07/0.789 = 58.4$ cm³. Then
$$ \delta^2 = \frac{39\,800\ \mathrm{J}}{\qty{58.4}{}\ \mathrm{cm^3}} = 682\ \mathrm{J/cm^3} = 682\ \mathrm{MPa}, $$
and the root is 26.1.

*Look back.* 26.5 and 26.1, from two tables that know nothing of each other. Water gives 47.8 and 47.9 in the same way, and hexane (it catches fire easily, and it harms the nerves) 14.9 and 14.9. So a place on the map is a heat of boiling, split into three parts.
:::

## Neighbours {#sec:svt-neighbours}

Now each liquid is a point in a room. Hexane and heptane sit in the corner where two of the numbers are zero. Water sits far away from everybody. It holds itself together so well that it has no neighbour at all.

::: figure fig:svt-room {fig=t3-04-svt-room-of-liquids width=1 interactive=svt-room-of-liquids}
Twelve liquids and one invented solid in the room of the three numbers. On the screen you can turn the room and ask each liquid for its distance.
:::

Here are the twelve. Beside each name stands the main hazard that its official label shows, because a point on a map looks harmless, and a liquid need not be. Each row has the number of its point.

| No. | Liquid and hazard | $\delta_\mathrm{D}$ | $\delta_\mathrm{P}$ | $\delta_\mathrm{H}$ |
| --: | ------------------------------------------------ | ---: | ---: | ---: |
| 1 | water, no hazard class | 15.5 | 16.0 | 42.3 |
| 2 | ethanol, catches fire easily | 15.8 | 8.8 | 19.4 |
| 3 | 2-propanol, catches fire easily, irritates the eyes | 15.8 | 6.1 | 16.4 |
| 4 | 1-butanol, burns, damages the eyes | 16.0 | 5.7 | 15.8 |
| 5 | acetone, catches fire easily, irritates the eyes | 15.5 | 10.4 | 7.0 |
| 6 | ethyl acetate, catches fire easily, irritates the eyes | 15.8 | 5.3 | 7.2 |
| 7 | butyl acetate, burns, makes drowsy | 15.8 | 3.7 | 6.3 |
| 8 | toluene, catches fire easily, may harm an unborn child | 18.0 | 1.4 | 2.0 |
| 9 | heptane, catches fire easily, toxic to life in water | 15.3 | 0.0 | 0.0 |
| 10 | hexane, catches fire easily, harms the nerves | 14.9 | 0.0 | 0.0 |
| 11 | limonene, burns, skin allergy, toxic to life in water | 17.2 | 1.8 | 4.3 |
| 12 | dichloromethane, may cause cancer | 17.0 | 7.3 | 7.1 |

::: remark rem:svt-near-dissolves-near (Near dissolves near) {lean="none: a rule of thumb"}
A liquid is likely to dissolve a substance if its point lies near the point of the substance. How near? For each substance one finds a radius by trying. Inside it most liquids work, outside most do not. It is a rule of thumb. It says where to look first, and not what will happen.
:::

A *solid* gets its place from its solvents. Somebody tries thirty liquids and writes yes or no beside each. Then one looks for a ball that has the yes inside and the no outside. The middle of the ball is the place of the solid.

::: figure fig:svt-sphere {fig=t3-04-sphere-of-a-solid width=1}
A cut through the room at the height of our solid. Two of the twelve liquids lie inside its ball of radius 5. The first number is nearly the same for all that are drawn here.
:::

## Two poor neighbours make a good one {#sec:svt-blend}

What if no liquid is near enough? Then mix two. The place of a blend lies on the straight line between its parts, and the share of the volume says how far along.

::: example ex:svt-blend (A place between two liquids)
Our invented solid sits at (16, 8, 12). How far away are ethyl acetate and ethanol? And how far is a blend of 60 parts ethyl acetate and 40 parts ethanol by volume? This is a sum on paper. Nobody has to mix anything.

*Ethyl acetate.* The differences are 0.2, 2.7 and 4.8:
$$ R_\mathrm{a} = \sqrt{4 \times \qty{0.2}{}^2 + \qty{2.7}{}^2 + \qty{4.8}{}^2} = \qty{5.5}{}. $$

*Ethanol.* The differences are 0.2, 0.8 and 7.4, and $R_\mathrm{a} = 7.5$.

*The blend.* Its place is $0.6 \times (15.8,\ 5.3,\ 7.2) + 0.4 \times (15.8,\ 8.8,\ 19.4) = (15.8,\ 6.7,\ 12.1)$. The differences are 0.2, 1.3 and 0.1, and $R_\mathrm{a} = 1.4$.

*Look back.* With a radius of 5 both liquids fail, and the blend lies deep inside. It is nearer than any of the twelve single liquids. A person who only tries pure liquids never finds this. But look at the price too: a blend must be taken apart again before one can use its parts once more. We come back to it in @sec:svt-where-lost.
:::

::: figure fig:svt-blend {fig=t3-04-blend-between-two width=1}
All blends of the two liquids lie on the line. The nearest one has 58 parts of ethyl acetate and 42 of ethanol.
:::

## Where the map fails {#sec:svt-map-fails}

In 2021 a group in Sweden wanted to replace a liquid. They print layers that shine, and their ink had been made with chlorobenzene (harmful to breathe, toxic to life in water). They took the map, looked for liquids with better marks for health and environment, and tried the seven nearest ones in the order of their distance [@larsen2021].

::: figure fig:svt-map-fails {fig=t3-04-where-the-map-fails width=1}
Seven liquids by their distance from the old one, and what happened. The first three dissolved the solids, the next four did not.
:::

The order was right: the near ones worked, and the far ones did not. The map saved much work. But look at the numbers 5.7 and 6.2. Between them lies the border, and *no table told anybody where it is*. A person who believes that 6 is near stops too late, and a person who believes that 5 is far stops too early.

There are more things that the map does not see.

- *It has no temperature.* The table is for 25 °C. Many solids dissolve much better in a warm liquid.
- *It has no speed.* A plastic can be inside the ball and still need a day to swell.
- *It knows no reaction.* An acid takes chalk apart, although no map puts the two side by side, because they react. Then nothing comes back when the liquid dries.
- *It has no label.* Two points can sit side by side, and one of them burns or harms the nerves.

So the map answers one question of the four hats, the first one. Whether a liquid carries heat well, whether it leaves the product easily, whether one can breathe beside it: these stand on other pages.

::: figure fig:svt-check-neighbour {fig=t3-04-check-nearest-neighbour width=1}
A new invented solid X at (16, 4, 9), and six liquids. The first number of all six is close to 16, so the paper shows nearly the whole distance.
:::

::: check chk:svt-neighbour (Check yourself)
1. Which liquid of @fig:svt-check-neighbour would you try first, and which second? Compute both distances.
2. On this paper dichloromethane is 3.8 away from X. In the room it is 4.3. Where do the missing 0.5 come from?
3. The near one catches fire easily, and so does the second one. What do you do now: take the third, or ask another question first?
:::
