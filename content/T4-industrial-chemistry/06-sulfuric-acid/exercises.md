---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. If nothing else is said, the gas from the fire has 10 percent of sulfur dioxide and 11 percent of oxygen, its heat capacity is 33 J/(mol K), the pressure is 1 bar, and each bed goes up to the curve. All problems are paper work with numbers, and nobody needs a chemical for them.

## First steps

::: exercise exr:cnt-sulfur-per-tonne {level=1 kind=computation}
A plant makes 500 t of pure sulfuric acid a day from sulfur, air and water. Take a conversion of 100 percent.

- *(a)* How many tonnes of sulfur does it burn in a day?
- *(b)* How many tonnes of oxygen and of water go into the acid?
- *(c)* Add the three masses. What do you find, and why must it be so?
:::

::: exercise exr:cnt-read-the-curve {level=1 kind=data}
Use @fig:cnt-share-against-temperature.

- *(a)* Read the share at 450, 550 and 650 °C, at 1 bar and at 10 bar.
- *(b)* At which temperature does the curve for 1 bar pass 90 percent? And the one for 10 bar?
- *(c)* Where is a gas with 80 percent at 600 °C and 1 bar, above the curve or below it? Which way does it go if it touches the catalyst?
:::

::: exercise exr:cnt-two-chimneys {level=1 kind=computation}
- *(a)* An old plant turns 97 percent of its dioxide into acid. How many kilograms of dioxide leave with one tonne of acid?
- *(b)* It gets a second absorption and reaches 99.7 percent. By which factor does the chimney get better?
- *(c)* A new plant has 99.9 percent. By which factor is it better than the one with 99.7?
:::

::: exercise exr:cnt-three-uses {level=1 kind=context}
Choose three things from your home. For each one, say whether sulfuric acid may have been used on the way to it, and at which step. Say also where the sulfur is now: in the thing, in a waste, or on its way back into the acid. Use @sec:cnt-where-it-goes, and mark what you only guess.
:::

## Two ideas at once

::: figure fig:cnt-problem-metal-works {fig=t4-06-problem-metal-works width=1}
The share of sulfur dioxide in the gas from a copper works, hour by hour. The numbers are invented. A furnace is filled, it works, and it is emptied.
:::

::: exercise exr:cnt-metal-works {level=2 kind=computation}
A copper works sends its gas to an acid plant (@fig:cnt-problem-metal-works). The gas comes in to the first bed at 420 °C. If it has 8 percent of dioxide, it has 13 percent of oxygen, and its curve goes through 75.8 percent at 590 °C, 72.8 percent at 600 °C and 69.7 percent at 610 °C.

- *(a)* By how many kelvin does the gas get warmer for 10 percent of conversion?
- *(b)* Find the end of the first bed. Draw the curve and the line near 600 °C, or try numbers.
- *(c)* With 5 percent of dioxide the bed ends at 551 °C and 88 percent, and with 12 percent at 626 °C and 57 percent. Say in one sentence what the thin gas does better and in one what it does worse.
- *(d)* The share changes each hour. What does this do to the coolers? Name one thing that the plant could build against it.
:::

::: exercise exr:cnt-thirty-hotter {level=2 kind=computation views=true}
The gas comes in to the first bed at 450 °C. The three later beds are as in @ex:cnt-staircase.

- *Symbols:* the first bed now ends at 60.1 percent. Compute the temperature at its end.
- *Curve:* draw both first beds on one map. How do the two lines lie to each other?
- *Particles:* two molecules of trioxide sit on the catalyst, one at 615 and one at the new temperature. For which of them is it easier to fall apart?
- *(d)* After four beds the gas has 98.17 percent in place of 98.20. So the first bed hardly matters for the end. Why does the plant still not do it? Look at @sec:cnt-too-cold.
:::

::: exercise exr:cnt-oxygen-left {level=2 kind=computation}
- *(a)* 100 moles of our gas go through the four beds of @ex:cnt-staircase. How many moles of oxygen are left, and which share of the gas is this?
- *(b)* A plant would like a smaller tower and sends in a gas with 14 percent of dioxide and 7 percent of oxygen. What is the highest conversion that the oxygen allows? And what does @eq:cnt-equilibrium say on the way there?
- *(c)* Why does nobody use a gas with much more oxygen and little dioxide?
:::

::: exercise exr:cnt-one-country {level=2 kind=estimation}
A country has 10 million hectares of fields. Each hectare gets phosphate that is counted as 25 kg of P₂O₅ in a year. One tonne of P₂O₅ in phosphoric acid takes 2.80 t of sulfuric acid [@ober2002].

- *(a)* How much sulfuric acid is this in a year, and how much sulfur?
- *(b)* How many plants of 2000 t a day are needed, if each runs 350 days in a year?
- *(c)* A lorry carries 25 t. Would you put the acid plant near the refinery that has the sulfur, or near the rock? Compare what must be carried.
:::

::: exercise exr:cnt-match {level=2 kind=data}
A small factory has six streams. All numbers are invented. An exchanger needs a difference of 20 K or more at both ends.

| Must be cooled | From, °C | To, °C | MW | | Would like heat | From, °C | To, °C | MW |
| :-- | --: | --: | --: | :-- | :-- | --: | --: | --: |
| gas A | 500 | 250 | 2.0 | | boiling water 1 | 230 | 230 | 1.2 |
| gas B | 220 | 120 | 1.0 | | air 2 | 25 | 180 | 0.8 |
| liquid C | 90 | 60 | 3.0 | | town water 3 | 40 | 70 | 2.0 |

- *(a)* Join the streams so that no heat must be bought. Look at @fig:cnt-match-the-streams.
- *(b)* How much heat goes to the cooling water in the end?
- *(c)* Somebody gives all of gas A to the town. What must be bought now?
- *(d)* All six add up to 6.0 MW and 4.0 MW. Is this enough to tell you that nothing must be bought?
:::

::: exercise exr:cnt-run-colder {level=2 kind=context}
In a meeting somebody says: "Our curve is higher when it is colder. So the plant should run colder, for that gives more." What is true in this sentence, and what is missing? Write an answer of four sentences that a person without chemistry can follow. One of them should have a number.
:::

## An evening each

::: exercise exr:cnt-slope {level=3 kind=derivation views=true}
Look once more at the slope of the line, $\Delta T = s\left|\Delta H\right|\Delta x/c_p$.

- *Symbols:* derive it again for a gas that also has the share $w$ of a substance that burns in the bed with the heat $q$ for one mole, all of it at once at the entrance. Where does the line start now?
- *Curve:* draw the lines for $s = 0.05$, 0.10 and for a mixture of pure dioxide and pure oxygen in the ratio 2 to 1, all from 420 °C. Take the same $c_p$ for all.
- *Particles:* in the third mixture there is no nitrogen. What does a nitrogen molecule do for the reaction, though it never reacts?
- *(d)* A better catalyst is put in. Which of your lines change?
:::

::: exercise exr:cnt-no-number-of-beds {level=3 kind=computation}
How many beds without absorption does our gas need for 99.5 percent?

- *(a)* The catalyst works from 420 °C on. Read the wall in the table of @lab:cnt-stairs-on-paper, or in @fig:cnt-share-against-temperature. What is your answer?
- *(b)* A new catalyst works from 400 °C on. And now?
- *(c)* The curve passes 99.5 percent at 384 °C. What would a catalyst for this temperature have to do that the one of today cannot?
- *(d)* At 10 bar the curve passes 99.5 percent at 428 °C. So pressure could do it. Why is a second absorption chosen all the same? Think of what is in the gas.
:::

::: exercise exr:cnt-price-on-the-gas {level=3 kind=estimation}
A plant makes 2000 t of acid a day on 350 days in a year. It absorbs once and turns 98 percent. A second absorption would bring 99.8. The new tower costs 25 million coins and lasts 20 years, and to run it costs 1.0 million coins a year. A tonne of acid sells for 60 coins. All prices are invented.

- *(a)* How many tonnes of sulfur dioxide stay out of the air in a year?
- *(b)* What does the tower cost in a year, and how much does the additional acid bring?
- *(c)* What would a tax on one tonne of sulfur dioxide have to be, so that the plant builds the tower by itself?
- *(d)* A limit of 2 kg for each tonne of acid has the same effect. Name one thing that the tax does better and one that the limit does better.
:::

::: exercise exr:cnt-after-which-bed {level=3 kind=data}
The absorption can stand after bed 1, 2 or 3. We computed the end of the plant for each, with the temperatures of @ex:cnt-staircase.

| Washing after | Left before it | Left after four beds | Conversion |
| :-- | --: | --: | --: |
| no bed | none | 1.80 % | 98.20 % |
| bed 1 | 34.9 % | 0.57 % | 99.43 % |
| bed 2 | 9.5 % | 0.15 % | 99.85 % |
| bed 3 | 3.2 % | 0.06 % | 99.94 % |

- *(a)* Why is the place after bed 3 better than after bed 1, though the washing does the same each time? Use @fig:cnt-stairs-with-a-jump.
- *(b)* Which of the three places keep the limit of 2 kg for each tonne? (It needs 99.7 percent.)
- *(c)* An old last bed does not get to the curve any more. Let it do only nine tenths of its step, and compute the end again for the places after bed 2 and after bed 3. If the wash stands after bed 2, the third bed leaves 0.38 percent. Which place would you take now?
- *(d)* Why not wash twice?
:::

::: exercise exr:cnt-battery-acid {level=3 kind=context}
A car battery has plates of lead and dilute sulfuric acid. At the end of its life it goes back to a place that collects it. *Nobody opens a battery at home.* Draw two loops, one for the lead and one for the acid.

- *(a)* The lead of old batteries is melted and becomes plates again. Why is this loop closed nearly everywhere?
- *(b)* Name three ways that the acid could go: back into a battery, to a salt that is sold, or to a plant that burns spent acid to sulfur dioxide. What does each need, and what does it leave?
- *(c)* In the United States some acid plants burned spent acid and hydrogen sulfide, about 8 percent of all plants in the 1990s [@epaap421995]. Most of this acid came from refineries and not from batteries. Give two reasons that you find likely, and mark them as guesses. Hydrogen sulfide is a poisonous gas that can stop the breathing, and the nose soon tires of its smell [@nioshh2s]. In such a plant it stays in closed pipes until it burns.
:::

::: exercise exr:cnt-never-crosses {level=3 kind=derivation}
Show that the staircase can never cross the curve, whatever the beds and coolers are.

- *(a)* Take a bed. Let $r$ be the rate of the step minus the rate of the way back. What is the sign of $r$ below the curve, and what on it? What follows for a gas that walks up its line?
- *(b)* Take a cooler. In which direction does the point move, and how does the curve fall? Show that the distance to the curve grows.
- *(c)* What would a *heater* do to a gas that stands on the curve, and what would the next bed do with it?
- *(d)* Your proof uses one property of the reaction. What changes if the reaction takes heat, as the splitting of ethane does?
:::
