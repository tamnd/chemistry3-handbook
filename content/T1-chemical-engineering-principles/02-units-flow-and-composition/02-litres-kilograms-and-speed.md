---
title: Litres, kilograms and speed
---

A litre of water weighs a kilogram, or so close to it that a kitchen never sees the difference. This is a kind fact, and it spoils us. For oil, milk, air and steam, litres and kilograms go different ways.

## Over the bridge of the density {#sec:ucf-density}

The density $\rho$ says how much mass sits in each unit of volume. For a flow it does the same work as for a jug:
$$ \dot m = \rho\,\dot V . $$ {#eq:ucf-density}

Do you multiply or divide? Look at the units, and you need no rule. Kilograms per litre times litres per hour gives kilograms per hour, because the litres cancel. If you divide by mistake, you get litres squared, and nobody has ever sold those.

There is one trap. The volume of the same stream changes when it gets warmer or when it is pressed. Its mass does not. This is why tables of streams are written in kilograms or in moles, and not in litres. A pump may count litres, but an account counts kilograms.

## The box that passes in one second {#sec:ucf-box-in-the-pipe}

How fast does the water run in the pipe? Imagine that you colour the water that passes a mark within one second. It is a round box, as wide as the pipe. Its length is the way that the water goes in one second, and that is the speed $v$.

::: figure fig:ucf-box-in-the-pipe {fig=t1-02-box-in-the-pipe width=1 interactive=ucf-box-in-the-pipe}
The water that passes the mark in one second. Its volume is the flow, its end has the area of the pipe, and its length is the speed. In the moving version you turn the pipe and change its width.
:::

The volume of this box is its area times its length (@fig:ucf-box-in-the-pipe). So
$$ \dot V = A\,v , $$ {#eq:ucf-speed}
where $A$ is the area of the opening. For a round pipe of diameter $d$ it is $A = \pi d^2/4$.

::: example ex:ucf-speed (The tap in two pipes)
*The question.* The tap of @ex:ucf-tap gives 7.5 L in a minute. How fast is the water in a pipe that is 20 mm wide inside, and how fast in one of 10 mm?

*In good units.* 7.5 L/min is 0.125 L in each second, or $\qty{1.25e-4}{m^3/s}$.

*The wide pipe.* Its opening has the area
$$ A = \frac{\pi}{4} \times (\qty{0.020}{m})^2 = \qty{3.14e-4}{m^2} , $$
and the speed is
$$ v = \frac{\dot V}{A} = \frac{\qty{1.25e-4}{m^3/s}}{\qty{3.14e-4}{m^2}} = \qty{0.40}{m/s} . $$

*The narrow pipe.* Half the width gives a quarter of the area, $\qty{0.785e-4}{m^2}$. The same box has to be four times as long:
$$ v = \frac{\qty{1.25e-4}{m^3/s}}{\qty{0.785e-4}{m^2}} = \qty{1.59}{m/s} . $$

*Look back.* 0.4 m/s is a slow walk. 1.6 m/s is a fast one. A litre each eight seconds walks out of your wall.
:::

## Narrow and wide {#sec:ucf-narrow-and-wide}

This also answers the question from *Predict*. Many people say "twice as fast". It is four times. The width halves in two directions, to the left and right *and* up and down, and so the opening has only a quarter of its area.

::: figure fig:ucf-narrow-and-wide {fig=t1-02-narrow-and-wide width=1}
The same flow in two pipes that are joined. The coloured box has the same volume in both. In the narrow pipe, with half the width, it is four times as long.
:::

Look at the two boxes in @fig:ucf-narrow-and-wide once more. Why must they have the same volume? Because the water has no other place to go. If more came out at the narrow end than went in at the wide end, it would have to come from nothing. If less came out, the pipe would have to swell.

::: theorem thm:ucf-continuity (What passes one place passes every place) {lean="none: it follows from the definition of the flow and from the fact that nothing is stored, and the text gives the reason in words"}
A liquid runs through a full pipe that has no branch and no leak, and nothing is stored in between. Then the volume flow is the same at each place:
$$ A_1 v_1 = A_2 v_2 . $$ {#eq:ucf-continuity}
:::

The rule belongs to *liquids*, because a liquid keeps its volume. A gas can be pressed together on its way, and then its litres change. For a gas the *mass* flow is the same at each place, as long as nothing is stored.

Does the rule hold in a real pipe? Here is one that is 1288 km long. It carries oil through Alaska, and it is 1.22 m wide. In 2015 it carried 80,836 m³ of oil in a day [@wikipediatransalaska2026]. That is 0.936 m³ in each second. The opening has 1.17 m², so the oil should run with 0.80 m/s, the speed of a stroll. From one end to the other it would need
$$ \frac{\qty{1288000}{m}}{\qty{0.80}{m/s}} = \qty{1.61e6}{s} , $$
nearly 19 days. The same source says that in 2018, with about the same flow, a drop of oil was on its way for 18 days. In 1988, when the pipe was at its fullest, it was four and a half. You can check that one with the flow of that year in @exr:ucf-hose.

## A gas needs its weather {#sec:ucf-gas-weather}

"The fan moves 100 m³ of air in an hour." For a liquid such a sentence is complete. For a gas something is missing. On a cold day there is more air in a cubic metre than on a hot one.

::: figure fig:ucf-gas-needs-its-weather {fig=t1-02-gas-needs-its-weather width=1 interactive=ucf-litre-of-gas}
Twelve molecules each time, and three volumes. Heat makes the gas wider, and pressure makes it smaller. In the moving version you set the temperature and the pressure. The molecules are drawn much too large.
:::

The number that you need is the volume of one mole, the *molar volume* $V_\mathrm{m}$. For a thin gas it follows from $pV = nRT$:
$$ V_\mathrm{m} = \frac{V}{n} = \frac{RT}{p} . $$ {#eq:ucf-molar-volume}

At 1 bar it is 22.7 L at 0 °C, 24.8 L at 25 °C and 31.0 L at 100 °C. At 25 °C and 10 bar it is only 2.48 L. It does not matter which gas it is, as long as it is thin.

::: example ex:ucf-fan (A fan in summer and in winter)
*The question.* A fan moves 100 m³ of air each hour, summer and winter. How many kilograms is that at 30 °C, and how many at 0 °C? The pressure is 1.00 bar, and one mole of air weighs 28.97 g.

*In summer.* One mole fills 25.2 L at 30 °C. In 100 m³, which are 100,000 L, there are
$$ \frac{\qty{100000}{L}}{\qty{25.2}{L/mol}} = \qty{3970}{mol} , $$
and they weigh 115 kg.

*In winter.* One mole fills 22.7 L at 0 °C:
$$ \frac{\qty{100000}{L}}{\qty{22.7}{L/mol}} = \qty{4405}{mol} , $$
and they weigh 128 kg.

*Look back.* The fan turns as before, and it moves 11 percent more air in winter. Whoever pays for warm air pays for the kilograms. So a flow of a gas in cubic metres needs two more numbers beside it, a temperature and a pressure. Without them it is like a price without a currency.
:::

Engineers have a habit that helps, and that can also confuse. They count the gas *as if* it stood at 0 °C and at a fixed pressure, and call the unit a "standard" or "normal" cubic metre. It is a way of counting molecules. If you meet such a unit, look for the small print. Different countries and companies have different standards.

## Three towns {#sec:ucf-three-towns}

You have met three ways to say how much: mass, volume and amount. @fig:ucf-three-roads draws them as three towns with a road between each two. The road from mass to volume is the density. The road from mass to amount is the molar mass $M$. It is in g/mol, so a mass in kilograms becomes grams first. The road from amount to volume is the molar volume, and for a gas you have to look at the weather before you take it.

::: figure fig:ucf-three-roads {fig=t1-02-three-roads width=1}
Mass, volume and amount as three towns. Each road is a number that you look up. In one direction you multiply, in the other you divide.
:::

The roads are the same for amounts and for flows. If you start with kilograms per hour, you arrive with moles per hour. The hour comes along like a bag.

::: figure fig:ucf-check-three-roads {fig=t1-02-check-three-roads width=1}
For question 1 below. Four tasks, with a start and an end. Which roads do you take, and which number do you need for each?
:::

::: check chk:ucf-litres-and-speed
1. For each task in @fig:ucf-check-three-roads name the roads and the numbers that you need. You need not calculate.
2. Oil has a density of 0.92 kg/L. A pump moves 200 L of it in an hour. What is the mass flow?
3. Water runs from a pipe of 30 mm into one of 10 mm. How many times faster is it there?
4. A label on a gas bottle says "contains 2 m³". What do you have to ask?
:::
