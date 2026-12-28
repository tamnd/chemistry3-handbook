---
title: A staircase of beds
---

The gas comes in to the first bed at 420 °C. By the map it could go to 98.7 percent there. It leaves the bed with 65. Nobody has made a mistake. What went wrong?

## One bed {#sec:cnt-one-bed}

A bed is a layer of grains, as wide as a room, and the gas runs down through it. The wall is far away from most of the gas, and no pipe with water is in the bed. So the heat of the reaction stays in the gas, and the gas gets hotter as it reacts. How does this look on the map?

::: proposition prop:cnt-adiabatic-line (The line of an adiabatic bed) {lean="none: an energy balance with a constant heat capacity"}
A gas has the share $s$ of sulfur dioxide and the molar heat capacity $c_p$. It runs through a bed that loses no heat. Then its temperature rises in a straight line with the conversion:
$$ T = T_\text{in} + \frac{s\,\left|\Delta H\right|}{c_p}\,(x - x_\text{in}) . $$ {#eq:cnt-adiabatic-line}
:::

::: derivation
Follow one mole of the gas that came from the fire. It holds $s$ moles of sulfur dioxide. When the conversion rises by $x - x_\text{in}$, then $s(x - x_\text{in})$ moles react, and they give the heat $s(x - x_\text{in})\left|\Delta H\right|$. No heat leaves, so all of it warms this one mole of gas by $T - T_\text{in}$, and this takes $c_p(T - T_\text{in})$. Set the two equal and divide by $c_p$.

The number of moles falls a little in the reaction, and the heat capacity changes with the mixture and the temperature. We put all this into one round number, $c_p = 33$ J/(mol K). So the line is a model, and a good one.
:::

For our gas the factor is $0.10\times98{,}900/33 = 300$ K. *Each 10 percent of conversion cost 30 K.* This price belongs to the gas. No catalyst and no builder can change it.

::: figure fig:cnt-one-bed {fig=t4-06-one-bed width=1}
One bed on the map. The gas starts at 420 °C and walks up its line. The line leans to the right, the curve falls to the right, and where they meet it is over.
:::

In @fig:cnt-one-bed the gas goes up its line and runs into the curve at 615 °C and 65 percent. There it is at equilibrium, and any more catalyst would do nothing. *The gas has closed its own door with its own heat.*

## Beds and coolers {#sec:cnt-beds-and-coolers}

What now? The gas stands on the curve at 615 °C. Take it out of the bed and cool it. In a cooler there is no catalyst, so the conversion stays, and on the map the gas goes straight to the left. At 440 °C it is again far below the curve. Now it can go into a second bed and walk up again, on a line with the same slope.

::: figure fig:cnt-staircase {fig=t4-06-staircase width=1}
Four beds and three coolers. The slanting lines are beds, and the level ones are coolers. Each bed goes to equilibrium here, which a real bed does only nearly. All numbers were computed.
:::

::: example ex:cnt-staircase (Four beds)
Our gas comes in at 420 °C, and the coolers bring it back to 440, 440 and 430 °C. Each bed goes up to the curve.

| Bed | In, °C | Out, °C | Conversion at the end | Step |
| :-- | --: | --: | --: | --: |
| 1 | 420 | 615 | 65.1 % | 65.1 % |
| 2 | 440 | 516 | 90.5 % | 25.4 % |
| 3 | 440 | 459 | 96.8 % | 6.3 % |
| 4 | 430 | 434 | 98.2 % | 1.4 % |

*Check one line.* In bed 2 the conversion rises by 0.254. The gas gets warmer by $300\times0.254 = 76$ K, from 440 to 516 °C. This fits.

*Look back.* The first bed does two thirds of the work, and the last one only one part in seventy. But look at the *other* column. After bed 1 there are 35 percent left for the chimney, after bed 4 not even 2.
:::

So here is what the coolers are for. *A cooler does not take something from the reaction. It gives it back the room to go on.* Without coolers this plant would stop at 65 percent, and a third of its sulfur would go into the air.

::: figure fig:cnt-build-the-stairs {fig=t4-06-build-the-stairs width=1 interactive=cnt-build-the-stairs}
Other coolers, another staircase: here the gas comes back at 480 °C each time. The steps are the same in kind, and the end is lower. On screen you choose the temperature in front of each bed. This is a computed model.
:::

Now you can play with the stairs (@fig:cnt-build-the-stairs). A cooler that brings the gas only down to 480 °C makes each later step end lower. Colder is better for the end of the way. But 420 °C is the floor, for there the catalyst stops. In a real plant the first bed also needs heat to start at all, because a cold gas would put the melt to sleep. So the hot gas that leaves a bed warms the one that comes in. A cooler for one stream is a heater for another.

::: figure fig:cnt-check-hotter-start {fig=t4-06-check-hotter-start width=1}
For the second question below. The gas comes in to the first bed at 450 °C and not at 420 °C. Which of the three lines does it take?
:::

## The tower {#sec:cnt-the-tower}

::: figure fig:cnt-tower-cut-open {fig=t4-06-tower-cut-open width=1}
A tower with four beds, cut open as an idea. The gas leaves the tower after each bed, goes through a cooler and comes back. The layers get thicker downwards. No size is given.
:::

@fig:cnt-tower-cut-open puts the staircase into steel. The beds lie on top of each other, and the pipes go out to the coolers and back in. The thin layer is on top. That may surprise you, because the first bed does most of the work. But it works at the hottest place and with the most dioxide, and there the reaction is fast. The last bed has hardly anything to do, and does it slowly in the cold. It needs the most catalyst.

This is a pattern that you can take away from this chapter: *a reaction that gives heat and can turn back is run in steps with cooling between them.* You have seen it in the making of ammonia, and you will see it again for methanol in Chapter 12.

::: check chk:the-staircase-one
1. On the map a bed is a slanting line and a cooler is a level one. What would a heater be? And a bed that is cooled while it works, so that its temperature stays?
2. Choose A, B or C in @fig:cnt-check-hotter-start. Is the conversion at the end higher or lower than with 420 °C?
3. The gas has only 5 percent of sulfur dioxide. How many kelvin does it get warmer for 10 percent of conversion?
:::

## Why not a fifth bed? {#sec:cnt-fifth-bed}

After bed 4 the gas has 98.2 percent. Add a fifth bed at 430 °C, and you get 98.35. Add ten more, and you get 98.37. The stairs run up against the curve itself, and at 430 °C the curve stands at 98.4 percent. If the plant could work at 400 °C, the wall would be at 99.2.

So more steel does not help. For a long time plants stopped here. They sent their last 2 percent up the chimney, and this was thought to be a good plant. Is there another way through the wall? Look at @eq:cnt-equilibrium again. It holds a third thing that we have not touched.

::: check chk:the-staircase-two
1. Why does each step of the staircase get shorter?
2. A fifth bed lifts the conversion from 98.2 to 98.35 percent. How much less sulfur dioxide goes up the chimney, in percent of what went before?
3. "With enough beds the plant gets to 100 percent." What do you answer?
:::
