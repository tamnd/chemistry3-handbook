---
title: Many Gases, One Number
---

The table is full: kilograms of carbon dioxide, grams of methane, cubic metres of water. How does one say in one word whether that is much? You cannot add a gram of methane to a litre of water. But you can ask what each of them *does*.

## A factor for each gas {#sec:lca-factor-for-a-gas}

An invented product P sends three gases into the air: 2.0 kg of carbon dioxide, 0.100 kg of methane and 0.004 kg of nitrous oxide. The scale would call the second and the third a trifle.

::: figure fig:lca-many-gases {fig=t3-10-many-gases width=1}
The same three gases twice. Left, what a scale would show. Right, the same masses times a factor for the climate.
:::

A kilogram of methane holds back much more heat than a kilogram of carbon dioxide (@sec:ghg-others). Over a hundred years it does as much as 28 kg of carbon dioxide. For nitrous oxide the number is 265. These are the factors in the table that we use [@ukfactors2025]. So the 0.100 kg of methane count as 2.8 kg, and the small gas is now the largest.

::: definition def:lca-characterisation-factor (Characterisation factor) {lean="none: a definition, with nothing to prove"}
A **characterisation factor** says how much one unit of a flow does in *one kind* of harm, compared with one unit of a fixed substance. For the climate this substance is carbon dioxide, and the factor is called the global warming potential. Mass times factor is written in kilograms of carbon dioxide equivalent, kg CO₂e.
:::

::: figure fig:lca-grams-factor {fig=t3-10-grams-times-factor width=1}
Two products, three gases, one row of factors. The sum on the right is all that a label would print.
:::

The *e* at the end of CO₂e is a small letter with a large meaning. "5.86 kg CO₂e" does *not* mean that 5.86 kg of anything went into the air. It says: over a hundred years this mixture does about as much as 5.86 kg of carbon dioxide would do. The factor is the result of a model of the air. It is not a property that you could weigh.

Why a hundred years? Somebody chose it, and many tables have followed. Methane is gone after some decades, so over a short time it looks far worse. Over twenty years one kilogram counts as 81 to 83 kg of carbon dioxide [@epagwp2026]. With 82 in place of 28, product P jumps from 5.86 to 11.26 kg, and nothing in the factory has changed. For a hundred years the same page prints 27 to 30, and our table 28, because the models are not the same. So write down the years *and* the table.

## The footprint {#sec:lca-footprint}

::: definition def:lca-carbon-footprint (Carbon footprint) {lean="none: a definition, with nothing to prove"}
The **carbon footprint** of a service is the sum of all greenhouse gases that cross the system boundary for one functional unit, each multiplied by its climate factor:
$$ I = \sum_i m_i\, F_i. $$ {#eq:lca-footprint}
Here $m_i$ is the mass of gas $i$ and $F_i$ its characterisation factor. The unit is kg CO₂e.
:::

In daily work one does not begin with the gases. Somebody has already done the sum for a kilowatt hour, for a kilogram of glass or for a tonne that travels one kilometre, and has put it into a table. Such a factor holds a whole small account, with a line and a year. The formula is the same: amount times factor, and then add.

::: example ex:lca-shirt (The five boxes of the shirt)
A cotton shirt of 0.15 kg is worn on 100 days. It is washed after every second day, 50 times, and it goes into the dryer each time. At the end it lies in a landfill. The factors are those of the government of the United Kingdom for 2025 [@ukfactors2025]. A wash takes 0.12 kWh and the dryer 0.50 kWh for one kilogram of clothes. These two are our round numbers. Fill the five boxes.

*Guess first.* You did this on the first page. Look at your guess again.

*The cloth.* New clothes count 22.31 kg for a kilogram, from the raw material to the shop: $0.15 \times 22.31 = 3.35$ kg.

*The washes.* 50 times 0.15 kg are 7.5 kg of clothes. $7.5 \times 0.12 = 0.90$ kWh, and $0.90 \times 0.177 = 0.16$ kg.

*The dryer.* $7.5 \times 0.50 = 3.75$ kWh, and $3.75 \times 0.177 = 0.66$ kg.

*The way.* From the store to the door it is 1000 km by lorry. This is $0.00015\ \text{t} \times 1000\ \text{km} \times 0.1016 = 0.015$ kg.

*The end.* The landfill counts 0.497 kg for a kilogram: 0.07 kg.

*Together* $3.35 + 0.16 + 0.66 + 0.015 + 0.07 = 4.26$ kg CO₂e, or 0.043 kg for each day.

*Look back.* The cloth has nearly four fifths of the whole. The dryer comes second, far behind. The way, about which the brothers quarrelled, is too thin to be drawn.
:::

The factor for the cloth already holds the ship, because it goes from the field to the shop. Is the ship perhaps a large part of it? For 20,000 km on a container ship the same table gives $0.00015 \times 20{,}000 \times 0.0161 = 0.05$ kg. No. The second brother was right when he said that fifty turns in the dryer are not the main thing, and he was wrong about the reason.

::: figure fig:lca-by-parts {fig=t3-10-shirt-by-parts width=1}
One shirt on two grids. The cloth stays the same. What changes is the electricity of the house in which it is washed and dried.
:::

Now move the family to Puerto Rico. There one kilowatt hour counted 0.702 kg in 2023, four times as much [@egrid2023]. The dryer jumps to 2.63 kg and the sum to 6.70. In upstate New York, with 0.110 kg, the same dryer counts 0.41 kg. The machine is the same, the habit is the same, and the answer to "Is the dryer bad?" is another one. (The two tables do not come from the same office, and one is for 2023 and the other for 2025. For a difference of a factor of four this does not matter.)

And what about the *days*? A shirt that somebody wears ten times and gives away has hardly been washed. But all of its cloth lies on ten days.

::: figure fig:lca-per-day {fig=t3-10-per-day-of-wearing width=1}
The same account for one day of wearing. The two curves for dryer and line lie close together. The way to a small number runs from left to right.
:::

After 10 days it is 0.35 kg for each day, after 50 days 0.077, and after 100 days 0.043. The dryer moves this number a little. Ninety more days move it a lot. If you want to do something for your shirt, wear it.

## The climate is one column of many {#sec:lca-other-columns}

An account that counts only gases for the climate is honest if it says so. It is not an account of "the environment". Water, land, poison and the haze above a town have their own factors and their own sums [@finnveden2009].

::: figure fig:lca-another-sum {fig=t3-10-another-sum-another-winner width=1}
Two invented shirts for the same 100 days. One is made from a field, the other one from oil. Which one wins hangs on the column.
:::

By the climate the shirt from oil loses, with 5.0 against 3.0 kg. By the land and by the water the shirt from the field loses, each time by a factor of ten or more. What now? Some people want one number for all of it, and multiply each column with a weight. The weight says how many litres of water are as bad as a kilogram of carbon dioxide. No instrument shows such a weight. It is a wish about the world, written as a number. That is allowed, when the weight stands beside the sum. But a sum that hides it has made a choice in your place.

## A factor has a birthday {#sec:lca-birthday}

::: figure fig:lca-factor-year {fig=t3-10-factor-with-a-year width=1}
Two factors in four editions of one table. The electricity falls from edition to edition. The glass jumped once.
:::

In this table a kilowatt hour counted 0.233 kg in the edition of 2020, 0.177 in the one of 2025 and 0.131 in the one of 2026 [@ukfactors2025; @ukfactors2026]. Most of the last step is real, the office says, because the stations burn less fuel for a kilowatt hour. A part of it is bookkeeping: the data are now one year old and not two. New glass went from 0.84 to 1.40 kg between two editions. It is hard to believe that the furnaces changed so much in four years. More likely the study behind the number is another one, but we have not found out which.

And the factor for new clothes is 22.31 in all four editions. It looks like a rock. In truth it goes back to a study of 2009, and nobody has renewed it in the table [@ukmethod2025]. A number that never changes is not always a sure one. It may only be an old one. This one carries nearly four fifths of our shirt.

::: figure fig:lca-check-factor {fig=t3-10-check-which-factor width=1}
Five flows on the left, four factors on the right. One factor is missing.
:::

::: check chk:lca-factor (Check yourself)
1. Match each flow in @fig:lca-check-factor with its factor, and compute the kilograms. Which one has no partner? You have met it in this section.
2. A table gives "2.0 for 1 kg" and nothing else. Which four things do you want to know?
3. Product P has 5.86 kg and product R 5.31 kg in @fig:lca-grams-factor. Which one is worse over twenty years, with 82 for methane and 265 for nitrous oxide?
:::
