---
title: Into the liquid
---

Now there is surface. How fast does the gas go through it? In this section nothing reacts in the film yet. The gas goes in, and the liquid carries it away.

## A jump and a slope {#sec:bub-edge}

Walk in thought from the middle of a bubble of air into the water, and carry a probe for oxygen (@fig:bub-edge-of-a-bubble). In the bubble you read 8.3 mol/m³ everywhere, for a gas mixes easily. At the skin the reading jumps down to 0.26 mol/m³, a thirtieth. This is no resistance. It is the balance between the two sides: more than this the water does not hold (@eq:mix-henry). In grams it is the 8.3 mg/L that you know. (That the two numbers look the same is an accident of the units.)

Behind the jump comes a slope. In a thin still film the concentration falls from the value at the skin, $c_\mathrm{s}$, to the value in the open water, $c_\mathrm{b}$. The open water is called the *bulk*. The eddies there keep it even.

::: figure fig:bub-edge-of-a-bubble {fig=t6-12-edge-of-a-bubble width=1}
The concentration of oxygen from the middle of a bubble into the water. The jump is a balance and costs nothing. The slope in the film is the resistance.
:::

The flux through each square metre is $k_\mathrm{m}(c_\mathrm{s} - c_\mathrm{b})$. A cubic metre of the mixture has $a$ square metres. So the uptake in each cubic metre and each second is
$$ r_\mathrm{in} = k_\mathrm{m}a\,(c_\mathrm{s} - c_\mathrm{b}) . $$ {#eq:bub-uptake}

The two letters $k_\mathrm{m}a$ nearly always go together. Together they have the unit 1/s, like a rate constant of first order. This is lucky, for $a$ and $k_\mathrm{m}$ are hard to measure one by one, and their product is easy to measure. We take the liquid for the whole mixture here. With a tenth of gas this makes an error of a tenth.

## Fill the water {#sec:bub-filling}

How does one measure it? Take water without oxygen, let air bubble through, and follow the oxygen with a probe. This is called the gassing-out method [@kirk2013]. Nothing uses up the oxygen, so all that goes in stays in:
$$ \frac{\mathrm dc_\mathrm{b}}{\mathrm dt} = k_\mathrm{m}a\,(c_\mathrm{s} - c_\mathrm{b}) . $$
You have solved this equation many times. The gap $c_\mathrm{s} - c_\mathrm{b}$ dies away like an exponential:
$$ c_\mathrm{b} = c_\mathrm{s}\left(1 - \mathrm e^{-k_\mathrm{m}a\,t}\right) . $$ {#eq:bub-filling}

::: figure fig:bub-filling-up {fig=t6-12-filling-up width=1}
Oxygen in water while air bubbles through, for two vessels. Both end at the same height. The time to get there is set by $k_\mathrm{m}a$.
:::

@fig:bub-filling-up shows two such curves. After the time $3/k_\mathrm{m}a$ the water is 95 percent full. Both curves end at the same level, because the end is a matter of balance and not of speed. A probe has a film of its own and needs some seconds to answer [@kirk2013]. For a very fast vessel you then measure the probe and not the vessel. @exr:bub-slow-probe looks at this.

Typical values, collected in a review [@kirk2013]: shaken flasks have 0.003 to 0.05 1/s. Stirred vessels of 1 to 30 litres have 0.02 to 0.1 1/s. Large tanks for production go up to 0.5 1/s. In the books you will find them for each hour, and then they are 3600 times as large.

## The most that a tank can take up {#sec:bub-most}

Now something in the water uses the oxygen: yeast, a dissolved substance, a pond full of life. In a steady state the uptake equals the use. If the use $r$ is slow, the water stays nearly full. If it is faster, $c_\mathrm{b}$ falls, the gap gets larger, and more goes in. This can go on until $c_\mathrm{b}$ is zero. Then the gap is as large as it can ever be, and more than $k_\mathrm{m}a\,c_\mathrm{s}$ does not go in.

::: example ex:bub-most-oxygen (The most oxygen)
*The question.* A tank has $k_\mathrm{m}a$ = 0.050 1/s, and its water can hold 8.3 mg/L of oxygen. How much can it take up in an hour? How many times is this what the water holds?

*Compute.* At most
$$ k_\mathrm{m}a\,c_\mathrm{s} = \qty{0.050}{1/s}\times\qty{8.3}{mg/L} = \qty{0.415}{mg/(L.s)} . $$
In an hour this is 1494 mg, or 1.5 g for each litre.

*Compare.* That is 180 times what the water holds at one time. So the water is no store. If the air stops while the crowd in the tank is as hungry as the tank allows, the store is empty after $8.3/0.415$ = 20 seconds.

*Who could live on it?* A review gives 8 mmol of oxygen in an hour for each gram of yeast, counted dry [@kirk2013]. That is 0.26 g. So this tank can supply about 6 grams of such yeast in each litre, and not one gram more, whatever you feed them.
:::

::: figure fig:bub-take-up-and-need {fig=t6-12-take-up-and-need width=1}
Oxygen left in the water, against the use in the tank. The straight line ends at zero where the use is as large as the most that goes in. A crowd that wants more does not get more.
:::

## When the gas is the narrow gate {#sec:bub-narrow-gate}

This is Chapter 10 in new clothes. Again two steps stand in a row, a film and a reaction. For a reaction of first order in the bulk, with the rate constant $k$, set both equal: $k_\mathrm{m}a(c_\mathrm{s} - c_\mathrm{b}) = k\,c_\mathrm{b}$. It follows, as in @eq:coa-in-a-row, that the rate in each cubic metre is
$$ r = \frac{c_\mathrm{s}}{\dfrac1{k_\mathrm{m}a} + \dfrac1k} . $$ {#eq:bub-in-a-row}
Two resistances in a row, both in seconds. The larger one is in charge. *There is one question that tells them apart: how much gas is in the bulk?* If the water is nearly full, the reaction is slow and the gas waits. If the water is nearly empty, the gas is the narrow gate.

In that case a better catalyst, more yeast and more heat bring nothing. What helps is more surface, a thinner film, or a gas with more oxygen in it, for then $c_\mathrm{s}$ goes up.

And more air? Often it helps, for more bubbles are more surface. But not always. A group blew air into 25 litres of tap water through a machine that makes extremely fine bubbles [@kizhisseri2025]. With 0.5 litres of air in a minute $k_\mathrm{m}a$ was 0.42 for each minute. With 2.5 litres it was 0.28, and with 5 litres 0.26. Ten times the air brought *less*. The bubbles had become larger. With ordinary stones the same group got more from more air, but the step from 2.5 to 5 litres brought only a little.

::: figure fig:bub-check-narrow-gate {fig=t6-12-check-narrow-gate width=1}
Three tanks, P, Q and R. The upper bar shows the oxygen that the water could hold, the lower one the oxygen that is there.
:::

::: check chk:into-the-liquid
1. In which tank of @fig:bub-check-narrow-gate is the gas the narrow gate? In which one would twice as much surface bring next to nothing?
2. Water fills to 95 percent in 100 s. How large is $k_\mathrm{m}a$?
3. A tank with $k_\mathrm{m}a$ = 0.020 1/s must supply 300 mg of oxygen for each litre and hour. How much oxygen stays in the water?
:::
