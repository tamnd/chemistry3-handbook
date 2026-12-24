---
title: The Hunger of the Water
---

## A spoon of sugar {#sec:bod-spoon-of-sugar}

Sugar is no poison. You can eat it. Can one kill a fish with it?

For the microbes in a river sugar is food. They do with it what you do with your breakfast. They take oxygen and end with carbon dioxide and water:

$$ \ce{C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O}. $$ {#eq:bod-glucose}

The carbon in the sugar has the mean oxidation number 0. In $\ce{CO2}$ it has +4. So each carbon atom gives four electrons away, and each oxygen molecule takes four. Six carbon atoms need six molecules (@fig:bod-sugar).

::: figure fig:bod-sugar {fig=e2-08-sugar-and-oxygen width=1}
What the microbes do, as an account of atoms. The arrow stands for more than twenty steps inside a cell, and none of them is drawn. Count carbon, hydrogen and oxygen on both sides. A drawing.
:::

::: example ex:bod-sugar (One gram of sugar)
How much oxygen does 1 g of glucose need?

A guess first: oxygen and sugar are both made of light atoms, so it could be as much as the sugar itself.

The sum: one mole of glucose has a mass of 180.2 g. It needs 6 moles of oxygen, and these have $6 \times 32.0 = 192$ g. So 1 g needs $192/180.2 = 1.07$ g.

*What this means:* one gram of sugar can use up all the oxygen of $1066/9.09 = 117$ litres of water at 20 °C. That is a bath tub that is nearly full. The sugar does no harm to the fish. What it makes the microbes do harms it.
:::

It works for each substance whose equation you can write. One gram of ethanol needs 2.1 g of oxygen and one gram of methane 4.0 g, because their carbon starts at a lower oxidation number and has more electrons to give. So we can compare quite different waste with one number. We do not ask what it is. We ask how much oxygen it will take.

::: definition def:bod-oxygen-demand (Oxygen demand) {lean="none: a definition"}
The **oxygen demand** of a substance is the mass of oxygen that is used when 1 g of it is oxidized completely, to $\ce{CO2}$ and $\ce{H2O}$ where it is made of C, H and O. The oxygen demand of a water, in mg/L, is the oxygen that all the substances in one litre of it would use.
:::

What does a person add? Streeter and Phelps took 112 g of oxygen for each person and day from the waste water of the city of Washington, and 100 g from Chicago [@streeterphelps1925]. That was before 1925. Take 100 g as a round number. Then the waste water of one person in one day uses up the oxygen in 11 cubic metres of a river. A town of 50,000 people needs a large river, or a treatment plant.

## A bottle in the dark {#sec:bod-bottle}

Nobody can write an equation for waste water. It has a thousand substances in it. So people let the microbes do the sum. They fill a bottle to the top with water, measure the oxygen, close it so that no air gets in, and put it into the dark at 20 °C. After five days they measure the oxygen again. What is missing was used [@epabod2012]. The number is called BOD₅. The letters stand for *biochemical oxygen demand*, and the 5 stands for the days.

*Why the dark?* In the light the algae in the bottle would give oxygen off, and the sum would be wrong. *Why no air?* Air would fill up what was used. If the water is dirty, it is first mixed with much clean water that has plenty of oxygen. Else the oxygen would be gone before the five days are over, and the microbes would stop.

How the oxygen is measured with a titration is told in A1, in a lab for a teaching room (@lab:rdx-oxygen-in-the-river). Many stations use an electric or an optical sensor, as at the Stour.

@fig:bod-bottle shows how the use goes on. In the first days much food is there, and much oxygen is used. Then the food gets less. The decay is of the first order, as in P2:

$$ L = L_0\,\mathrm{e}^{-k_\mathrm{d}t}. $$ {#eq:bod-decay}

Here $L$ is the oxygen demand that is *still in the water*, $L_0$ is the demand at the start, and $k_\mathrm{d}$ is the [[rate-constant]] of the decay. What was used until the time $t$ is $L_0 - L$.

::: figure fig:bod-bottle {fig=e2-08-bottle-in-the-dark width=1}
The oxygen that is used in the bottle over twenty days, for a water with a demand of 20 mg/L and $k_\mathrm{d} = 0.23$ per day. The mark at five days is BOD₅. The broken line adds the ammonia, which begins later. Computed; the 20 mg/L and the ammonia are invented.
:::

::: example ex:bod-five-days (What five days show)
Streeter and Phelps used $k_\mathrm{d} = 0.23$ per day at 20 °C for waste water (they wrote 0.100, for logarithms to the base ten). Which share of the demand does BOD₅ show?

A guess first: the test was made so that it shows most of it.

The sum: after five days $\mathrm{e}^{-0.23 \times 5} = 0.32$ of the demand is left. So 68 percent was used.

*What this means:* a BOD₅ of 200 mg/L belongs to a water with a demand of nearly 300 mg/L. The river goes on where the test stops.
:::

## What five days leave out {#sec:bod-five-days}

Why five days, and not twenty? Because people want an answer this week. It is a good test. But a number is only as good as your idea of what it does *not* count (@fig:bod-leaves-out).

::: figure fig:bod-leaves-out {fig=e2-08-what-bod5-leaves-out width=1}
Three things that BOD₅ misses. Left: wood and leaves, which rot too slowly. Middle: ammonia, whose microbes are few at the start. Right: a substance that harms the microbes, so that the bottle looks clean. A drawing.
:::

1. **What rots slowly.** A splinter of wood is food for months. In five days it uses hardly any oxygen.
2. **Ammonia.** In waste water much of the nitrogen is ammonia or ammonium. Other microbes oxidize it to nitrate:
$$ \ce{NH3 + 2 O2 -> HNO3 + H2O}. $$ {#eq:bod-ammonia}
One gram of nitrogen in it needs 4.6 g of oxygen. These microbes grow slowly, and in many waters they are few at first. So their use begins after the test is over. Keep this in mind. In the last section a whole river waits because of it.
3. **What poisons the microbes.** If a water holds chlorine or much of a metal, the microbes in the bottle die. No oxygen is used, and the BOD₅ is low. The report says "2 mg/L", and it means "nothing could live in it". The rules of the test say that chlorine must be taken out before [@epabod2012].

A low BOD₅ can therefore mean two things: there is little food, or there is nobody to eat it.

And one more thing that no bottle can show: the wind, the light and the falling water of a real river. In the bottle nothing comes in. In the river the air pays back all the time. For this we need two arrows, and we take them now.

::: check chk:bod-demand
@fig:bod-check-demand shows the oxygen in three closed bottles in the dark.

1. Which water has the largest BOD₅, and how large is it?
2. In one bottle something is wrong with the test. Which one is it, and what would you do?
3. In one bottle the use starts again after day 7. What could have started?
:::

::: figure fig:bod-check-demand {fig=e2-08-check-demand width=1}
For @chk:bod-demand. Oxygen left in the bottle, in mg/L, over twelve days. The numbers are invented.
:::
