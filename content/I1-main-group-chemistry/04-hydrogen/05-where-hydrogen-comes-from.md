---
title: Where hydrogen comes from
---

Hydrogen makes up three quarters of the ordinary matter in the universe by mass [@wikipediahydrogen2026]. In the air around you there is hardly any, about half a millilitre in a thousand litres. The surface of the Earth has plenty of hydrogen, but nearly all of it is bound, most of it in water. So whoever needs $\ce{H2}$ must take it out of something, and that costs energy.

Who needs it? In 2021 the world made about 94 million tonnes. Oil refineries took 40 million of them, ammonia 34 and methanol 15 [@wikipediahydrogeneconomy2026]. Cars that run on hydrogen are a tiny part of this.

## Out of methane {#sec:hyd-out-of-methane}

@fig:hyd-family-tree follows the hydrogen of a year back to its raw materials. More than 99 percent of the hydrogen that is made on purpose comes from plants that use coal, oil or gas. Water split with electricity gives less than one percent.

::: figure fig:hyd-family-tree {fig=i1-04-hydrogen-family-tree width=1}
Where the 94 million tonnes of 2021 came from. One sixth was a side product of other processes. The width of each stream shows the mass. Rounded shares: [@wikipediahydrogeneconomy2026].
:::

The largest stream is methane with steam. A hot catalyst takes the molecules apart, and in two steps they become carbon dioxide and hydrogen. For the whole way the count is
$$ \ce{CH4 + 2H2O(g) -> CO2 + 4H2}, \qquad \Delta H = \qty{+165}{kJ/mol}. $$ {#eq:hyd-steam}
Half of the hydrogen comes from the methane and half from the water, as you can count in @fig:hyd-steam-and-methane. The carbon keeps none. It takes both oxygens and leaves as $\ce{CO2}$.

::: figure fig:hyd-steam-and-methane {fig=i1-04-steam-and-methane width=1}
One molecule of methane and two of steam, before and after. The hydrogens from the methane and those from the water have two shades. A real plant does this in two steps.
:::

::: example ex:hyd-cost-of-hydrogen (What one kilogram costs)
From the heats of formation, in kJ/mol [@wagman1982]:
$$ \Delta H = \qty{-393.51}{} - (\qty{-74.81}{}) - 2\times(\qty{-241.82}{}) = \qty{+164.94}{}. $$
It goes *up*. For one mole of hydrogen the price is $164.94/4 = \qty{41.2}{kJ}$.

Each four moles of $\ce{H2}$ bring one mole of $\ce{CO2}$. For one kilogram of hydrogen that is
$$ \frac{1000}{\qty{2.016}{}}\times\frac14\times \qty{44.01}{g} = \qty{5460}{g}, $$
so 5.5 kg of carbon dioxide. And this is before the heat is counted. If methane is burned for the 165 kJ, it becomes 6.6 kg. Real plants are said to give 6.6 to 9.3 kg [@wikipediahydrogenproduction2026]. No plant of this kind can go below 5.5, however good it is, unless it catches the gas.
:::

## Out of water {#sec:hyd-out-of-water}

The other road starts with water and electricity:
$$ \ce{2H2O(l) -> 2H2 + O2}, \qquad \Delta H = \qty{+571.7}{kJ/mol}. $$
Per mole of hydrogen that is 285.8 kJ, seven times the 41.2 of the road from methane. Oxygen holds hydrogen that tightly. In P2 you counted the electricity (@ex:cor-hydrogen): at least 33 kWh for one kilogram, and with real cells near 50.

Why does anybody pay seven times as much? Because no carbon is in the equation. But electricity comes from somewhere. If it comes from a coal plant, the carbon dioxide leaves there. The equation says what happens in the cell, and not what happens at the other end of the cable.

## Four colours for a gas without colour {#sec:hyd-colours}

Hydrogen has no colour. The colours in the news are names for its history, and @fig:hyd-colours lists four of them.

::: figure fig:hyd-colours {fig=i1-04-colours-of-hydrogen width=1}
Four colour names. What each one claims, and what you have to ask. The molecules are the same in all four rows.
:::

*Grey* is hydrogen from methane, with the carbon dioxide let out into the air. *Blue* comes from the same plant, but most of the carbon dioxide is caught and stored under the ground. *Green* comes from water, with electricity from wind, sun or rivers. *White* is hydrogen that the Earth made by itself.

Each name is a claim, and for each one there is a question. For blue you ask how much is caught in fact, and how much methane was lost on the way from the well. Methane itself warms the air. Studies disagree about blue hydrogen, because they put in different losses [@wikipediahydrogenproduction2026]. For green you ask whether the electricity was *extra*, or whether somebody else now burns coal for it.

White hydrogen sounds like a fairy tale, but there is a village that lives from it. In 1987 a well for water in Bourakébougou in Mali gave a gas that caught fire. Since then one well there drives a generator for about 1500 people. In 2026 it was still the only one in the world that pays for itself [@wikipedianaturalhydrogen2026]. The gas forms where water meets rock that is rich in iron. The iron takes the oxygen, and the hydrogen is left.

## A light load in a large tank {#sec:hyd-large-tank}

"Hydrogen has three times the energy of petrol." "Hydrogen has a tiny part of the energy of petrol." Both sentences are true. @fig:hyd-by-mass shows how. The first counts by the kilogram, the second by the litre.

::: figure fig:hyd-by-mass {fig=i1-04-by-mass-by-volume width=1}
The energy in one kilogram and in one litre. For hydrogen the gas is pressed to 690 times the pressure of the air. The tank is not counted. The battery has the best value of the range. Data: [@wikipediaenergydensity2026].
:::

One kilogram of hydrogen gives 142 MJ when it burns, and one kilogram of petrol 46. But one kilogram of hydrogen fills more than 12,000 litres at ordinary pressure. Pressed to 690 atmospheres it has 5.3 MJ in each litre, and petrol has 34. Then you need the tank. In such a system hydrogen is only about 6 percent of the mass [@wikipediaenergydensity2026]. The tank is heavy, and the load is light.

People have dreamed of hydrogen for a long time. In 1923 the biologist J. B. S. Haldane described a country without coal, where windmills split water and the hydrogen waits for the days without wind [@wikipediahydrogeneconomy2026]. The dream is a hundred years old, and the chemistry in it is right. The bill for it is what you have computed here.

The light gas had a dream of its own, and it ended in 1937. The German airship *Hindenburg* was filled with hydrogen, because the United States did not sell their helium abroad. At its landing in Lakehurst near New York it caught fire (@fig:hyd-hindenburg). Of the 97 people on board 35 died, and one man on the ground [@wikipediahindenburgdisaster2026]. What lit the fire was never settled. That the gas burned is certain.

::: figure fig:hyd-hindenburg {fig=i1-04-hindenburg-and-after width=1}
The *Hindenburg* on 6 May 1937. The photograph is in the public domain.
:::

Hydrogen burns in air over a wide range of mixtures, and its flame is nearly invisible in daylight. Its small, fast molecules get out through gaps that hold other gases back. That is why people who work with it have detectors, open air and training, and why this chapter has no experiment with hydrogen. Nobody looks for a leak with a flame.

::: check chk:where-hydrogen-comes-from
1. In @eq:hyd-steam, which atoms of the four $\ce{H2}$ come from the water? How many is that?
2. A plant catches 90 percent of its carbon dioxide. By @ex:hyd-cost-of-hydrogen it makes 6.6 kg for each kilogram of hydrogen. How much still goes into the air, if you count only the plant?
3. "This bus runs on green hydrogen, so it makes only water." Which question do you ask?
4. Why does a car with a hydrogen tank need more room for the same energy than a car with petrol, although hydrogen gives more energy for each kilogram?
:::

You have now heard many witnesses for and against each place of hydrogen. It is time for a verdict.
