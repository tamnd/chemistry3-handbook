---
title: A millisecond on platinum
---

Ammonia can burn. So one might think that the first step is easy: set fire to the gas and collect the oxide of nitrogen. If you did this, you would get heat, water and nearly nothing else. The nitrogen would go back into the air from which Chapter 4 took it, with so much steel and so much gas. How can one burn a molecule and still keep its nitrogen?

## Three ways down {#sec:ost-net}

Ammonia and oxygen have more than one way to go. Here are three of them, each for four molecules of ammonia:
$$ \ce{4NH3 + 5O2 -> 4NO + 6H2O} $$ {#eq:ost-to-no}
$$ \ce{4NH3 + 4O2 -> 2N2O + 6H2O} $$ {#eq:ost-to-n2o}
$$ \ce{4NH3 + 3O2 -> 2N2 + 6H2O} $$ {#eq:ost-to-n2}

::: figure fig:ost-three-ways {fig=t4-05-three-ways-of-ammonia width=1}
Three ways down from the same place. The numbers are the heats for 4 mol of ammonia, computed from tables, with the water as a gas.
:::

Look at @fig:ost-three-ways. All three go down, so all three give heat. The way to nitrogen, N₂, goes down furthest. If the reaction could wait until it had found its lowest place, there would be only nitrogen and water. And the plant would like to stop at the place that is *highest* of the three, at nitrogen monoxide, NO.

You have met this kind of question before. Equilibrium says where a reaction ends if it has time. A catalyst says which way is fast. So the plant needs two things: a catalyst that opens the first way much wider than the two others, and a clock that stops the reaction before the gas has found its way further down.

::: definition def:ost-ostwald-process (Ostwald process) {lean="none: a definition, with nothing to prove"}
The **Ostwald process** makes nitric acid from ammonia and air in three steps: ammonia is burned to nitrogen monoxide on hot platinum, the cooled gas takes up more oxygen and becomes nitrogen dioxide, and water turns this into nitric acid.
:::

Wilhelm Ostwald had his patent in 1902. But the process needs cheap ammonia, and it became large only when the works of Chapter 4 ran, from 1913 on [@wikipediaostwaldprocess2026].

## Fast in, fast out {#sec:ost-fast}

The catalyst is a net. Wires of platinum with a tenth of rhodium are woven like a fine cloth, and some such nets lie on top of each other. The gas goes through at about 900 °C [@wikipediaostwaldprocess2026]. Nothing else in this book is a reactor so thin.

How long is the gas on it? Let us take round numbers of our own. If the pack of nets is 1 mm thick and the hot gas moves at 1 m a second, it is through after
$$ \frac{\qty{0.001}{}\ \text{m}}{1\ \text{m/s}} = \qty{0.001}{}\ \text{s} , $$
a thousandth of a second. A published design has thicker nets and faster gas, 2.3 mm and 10 m a second, and comes to 0.2 thousandths [@alhasan2024]. Whichever you take, a blink of your eye lasts more than a hundred times as long.

Why such a hurry? On the wires NO is made fast. But NO is not the end of the road. If it stays on the hot platinum, or if it meets ammonia that has not burned yet, nitrogen forms:
$$ \ce{4NH3 + 6NO -> 5N2 + 6H2O} $$ {#eq:ost-spoil}
Here the good product eats up the raw material, and both are lost.

::: figure fig:ost-time {fig=t4-05-time-on-the-net width=1}
What one gets against the time at the net. The curve is a model with two speeds that we chose: ammonia becomes NO quickly, and NO becomes nitrogen a hundred times more slowly.
:::

@fig:ost-time shows the two dangers. If the gas is too fast, some ammonia slips through without a touch. If it is too slow, NO is lost again. In between lies a top, and with our two speeds it is at 0.9 of a millisecond and 95 percent. A real plant finds its top by measuring. But the shape is always the same when the thing that you want stands in the middle of a way and not at its end.

You know such a curve from the kitchen. An onion in the pan is raw, then golden, then black. There is no "finished". There is only the moment at which somebody takes it off the fire.

## Heat for nothing {#sec:ost-net-heat}

Who keeps the net at 900 °C? Nobody. It does it by itself.

::: example ex:ost-gauze-heat (How much hotter does the gas get?)
*The question.* One mole of a mixture of ammonia and air has 0.10 mol of ammonia in it. All of it becomes NO. By how many kelvin does the gas get hotter, if no heat leaves?

*The heat.* @eq:ost-to-no gives 905.5 kJ for 4 mol of ammonia, so 226.4 kJ for one. For 0.10 mol this is 22.6 kJ.

*The gas that must be warmed.* Nine molecules on the left of the equation become ten on the right. So 0.10 mol of ammonia make 0.025 mol more gas, and 1.025 mol leave the net. Take 33 J/(mol K) for it, a round value for such a mixture between warm and hot. The gas needs $1.025 \times 33 = 33.8$ J for each kelvin.

*The step.* $22{,}640/33.8 = 669$ K.

*What it means.* If the net shall have 900 °C, the mixture must come in at about 230 °C. So it must be warm, but by no means hot. The heat that the plant needs for this comes from the gas behind the net.

*Look back.* If the ammonia went to nitrogen, it would be 1266.5 in place of 905.5 kJ, and the net would get 1.4 times as much heat. A plant that loses its NO sees it on the thermometer.
:::

So the net is a fire that feeds itself, as in the first bed of the sulfuric acid plant and in the converter of @ex:hab-self-heating. The share of ammonia sets the temperature. Remember it. We need it for a problem at the end.

Behind the net the gas has given up nothing yet. It is at 900 °C, and pipes with water in them take the heat and make steam. The steam drives the machines that press the air into the plant.

## Platinum that walks away {#sec:ost-platinum}

A catalyst comes out of the reaction as it went in. This sentence is true for the count of a reaction. It is not true for a wire that glows for months.

::: figure fig:ost-wires {fig=t4-05-gauze-before-and-after width=1}
Wires of a net, new and after 2000 hours, drawn from a description in [@kralik2025]. The crusts are about 10 micrometres wide.
:::

A new wire is smooth. After some weeks it has crusts that look like cauliflower (@fig:ost-wires). The metal has moved, and how it did so is still not known for sure [@wikipediaostwaldprocess2026]. A net lasts from one to six months [@kralik2025].

Some of the metal does not stay at all. Platinum takes up oxygen, the oxide flies off, and it goes with the gas. In plants with high pressure a tonne of acid costs 0.25 to 0.4 g of platinum, and in plants without it about 0.05 g [@alhasan2024]. That sounds like nothing. A plant that makes 1000 tonnes a day under pressure loses up to 400 g, a lump as large as a walnut, each day. So a second net lies behind the first one, made of palladium or gold, and it catches some of what flies by [@wikipediaostwaldprocess2026].

Look at the tonne of acid from the other side. It contains 222 kg of nitrogen. A third of a gram of metal has touched all of it.

::: figure fig:ost-check-slow {fig=t4-05-check-too-slow width=1}
Three points on the curve of @fig:ost-time. The plant works at A.
:::

::: check chk:a-millisecond-on-platinum
1. A valve sticks, and the gas flows through the net at half its speed. To which point of @fig:ost-check-slow does the plant go, B or C? What does it lose?
2. Which of the three ways of @fig:ost-three-ways gives the most heat? Why does the plant not want it, although it sells steam?
3. The ammonia pump gets weaker, and the mixture has 9 percent of ammonia in place of 10. Does the net get hotter or colder?
:::

At the end of the net there is a hot gas with a tenth of NO in it. It has no colour. Now it is cooled, and something happens in the pipe that you can see.
