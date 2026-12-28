---
title: A curve, a point, a sum
---

No instrument shows a rate. A probe shows a concentration, or a colour, or a voltage. The rate is something that you compute from two or more of these. How much you must compute depends on the vessel.

## Three tools {#sec:rfd-three-tools}

::: figure fig:rfd-three-tools {fig=t6-02-three-tools width=1}
The same reaction in three vessels, and what one afternoon gives. A batch gives a curve over time. A tank at rest gives one number for each flow. A tube gives one number too, but this number is a sum over the whole way. Not to scale.
:::

Chapter 1 wrote one balance for each of the three. There the rate was known and the outlet was asked for. Here it is the other way round.

*The batch gives a curve.* You fill it, and you read the concentration again and again. The balance is
$$ r = -\frac{\mathrm{d}c}{\mathrm{d}t}. $$ {#eq:rfd-batch}
So the rate is a slope. One run passes through all concentrations from $c_0$ down to where you stop. That is rich. But a slope has to be made from readings, and this makes the errors grow.

*The tank gives a point.* A stirred tank with a steady flow comes to rest after a while. Then what flows in minus what flows out is what reacts:
$$ r = \frac{c_0 - c}{\tau}. $$ {#eq:rfd-tank}
There is no slope in it. You need one difference and one space time, and you have the rate at the concentration $c$ of the outlet. For the next rate you must change the flow and wait again.

*The tube gives a sum.* At the inlet the rate is high, and at the outlet it is low. The outlet shows what all the pieces of the way have done together:
$$ c_0 - c = \int_0^{\tau} r\,\mathrm{d}\tau'. $$ {#eq:rfd-tube}
One reading at the end of a long tube gives no rate. It gives a mean of many rates, and it does not say which ones.

A tube can still give a rate, in two ways. You can run it with several flows and draw $c$ against $\tau$. Then the slope is the rate, as in a batch. Or you can make it so short that nearly nothing happens in it. This is the short step of @sec:rfd-thin-bed.

| | What you read | What you must do | Rates in one run |
| --- | --- | --- | --- |
| batch | a curve $c(t)$ | make a slope, or try a law | many |
| tank at rest | one outlet | subtract and divide | one |
| long tube | one outlet | try a law and add it up | none by itself |
| thin bed | one small difference | subtract and divide | one |

A textbook of reaction engineering has the same table in formulas, and it draws one more line [@davis2003, Section 3.5]. In a flow the reading and the reaction have separate clocks. A slow instrument is no trouble for a tank at rest, for the tank waits. In a batch the instrument must be faster than the reaction.

## Two units and one trap {#sec:rfd-two-units}

A rate has two common forms in this volume. In a liquid it is an amount for each volume and each time, for example $\unit{mol/(L.min)}$. With grains of a catalyst it is better to count for each kilogram of grains, because the grains do the work:
$$ r' = \frac{\dot V\,(c_\mathrm{in} - c_\mathrm{out})}{m}. $$ {#eq:rfd-rate-per-mass}
Here $\dot V$ is the flow and $m$ the mass of the grains. The dash tells the two apart.

::: example ex:rfd-rate-of-a-bed (The rate of a small bed)
A tube holds 2.0 g of grains. Liquid flows through it with 50 mL a minute. At the inlet the concentration is 1.000 mol/L, and at the outlet it is 0.952 mol/L. (The numbers are invented.) Give the rate for each kilogram of grains.

*Units first.* The flow is $\qty{0.050}{L/min}$, and the mass is $\qty{0.0020}{kg}$.

*The rate.* $r' = 0.050 \times (1.000 - 0.952)/0.0020 = \qty{1.2}{mol/(kg.min)}$.

*Look back.* The difference has two digits, though each concentration has three or four. So the rate has two digits as well. A better balance for the grains would not help.
:::

The trap is the *volume*. In a gas, or in a liquid that swells, the flow at the outlet is not the flow at the inlet. Then a concentration falls without any reaction, because the same molecules have more room (@der:rat-volume-term). In this chapter the volume stays the same, as it nearly does in thin solutions.

::: check chk:rfd-what-is-measured
::: figure fig:rfd-check-what-is-measured {fig=t6-02-check-what-is-measured width=1}
Four small experiments with a reaction A → B. The dots are what somebody wrote down.
:::

Which of the four show a rate after one subtraction and one division? Which show a curve, and which show a sum? For the one with a sum, what would you change to get a rate?
:::

## What the balance needs {#sec:rfd-what-the-balance-needs}

Each of the three balances rests on a condition, and each condition can fail without a sound.

- The batch must be mixed. If not, the probe sees its own corner.
- The tank must be mixed *and* at rest. @sec:rfd-at-rest shows how long this takes.
- The tube must let all pieces travel equally long. Chapter 7 measures how far this is from true in real vessels.
- The temperature must be the same everywhere. A reaction that gives out heat warms its own vessel, and then you measure two things at once.

And one more, for grains. The molecules must reach the inside of the grains faster than they react there. If not, you measure how fast they travel, and you call it chemistry. Chapters 9 and 10 have tests for this. For now keep the thought: a rate from a vessel is a rate *of this vessel*, until you have shown that it is one of the reaction.
