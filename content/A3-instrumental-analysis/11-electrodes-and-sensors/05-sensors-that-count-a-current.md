---
title: Sensors That Count a Current
---

## Oxygen through a skin {#sec:sen-oxygen}

A river has oxygen in it, about nine milligrams in a litre when it is in balance with the air at 20 °C (@sec:bod-two-litres). How can a stick see it? Oxygen has no charge. No membrane gets a voltage from it in the way of @sec:sen-two-faces.

But an electrode can *use it up*. Give a platinum wire a voltage at which it hands electrons to every oxygen molecule that arrives:

$$ \ce{O2 + 2H2O + 4e- -> 4OH-} $$ {#eq:sen-oxygen}

Each molecule takes four electrons. So the current counts the molecules that arrive, second by second. A silver electrode beside it closes the circle.

A bare wire would work for an hour. Dirt sits on it, and other substances take electrons too. In 1956 Leland Clark told of a better way [@wikipediaglucosemeter2026]: he put a thin film of plastic in front [@wikipediaclarkelectrode2026]. Oxygen gets through the film, and salts and proteins do not.

::: figure fig:sen-oxygen-through-a-skin {fig=a3-11-oxygen-through-a-skin width=1}
A sensor for oxygen in section, far too thick. Oxygen goes through the film, and the wire uses it up at once. So the current says how fast oxygen comes through, and this goes with the oxygen outside.
:::

Look at what the film does. It is the *selector*, because it keeps the others out. And it is the slowest step. Right at the wire there is no oxygen left, and outside there is all of it. So the flow through the film goes with the amount outside (@law:way-fick-one). More voltage does not help, because the wire already takes all that comes (@def:way-limiting-current).

Now the source box is filled again. The *source* is the fixed voltage that the instrument puts on the wire.

::: example ex:sen-river-oxygen (Oxygen in a river)
A sensor gives 0.02 µA in water without oxygen and 2.40 µA in water that is full of air at 20 °C, with 9.1 mg/L. In the river, also at 20 °C, it gives 1.86 µA. (The currents are a model.)

*Take the zero away:* $1.86 - 0.02 = 1.84$ and $2.40 - 0.02 = 2.38$.

*The ratio:* $1.84/2.38 = 0.773$. So the river has $0.773 \times 9.1 = 7.0$ mg/L.

*Look at the zero.* This sensor has one, and you can measure it. In water without oxygen the current falls almost to nothing.
:::

## The sensor eats {#sec:sen-eats}

There is a price. A pH stick leaves the cup as it was. This one *uses up* what it measures.

::: example ex:sen-how-much-it-eats (How much does it eat?)
A current of 1.0 µA flows for an hour. How much oxygen is gone?

The charge is $1.0 \times 10^{-6} \times 3600 = 3.6 \times 10^{-3}$ C. With four electrons for each molecule this is $3.6 \times 10^{-3}/(4 \times 96{,}485) = 9.3 \times 10^{-9}$ mol, or 0.30 µg.

A litre of river has 9,100 µg. It does not feel this. A single drop of 0.05 mL has 0.46 µg, and the sensor would empty two thirds of it.
:::

Also in a full bucket something happens. The water *in front of* the film gets empty when it stands still, and the reading falls. So the water must move. In a river it does this by itself. In a bottle there is a stirrer. A reading that falls when you stop stirring is a good sign that you have a sensor of this kind.

## An enzyme on a strip {#sec:sen-enzyme}

Sugar gives no voltage and no current by itself. But there is a molecule that knows it: an enzyme, glucose oxidase. It takes two electrons from a molecule of glucose and passes them on to oxygen, or to another helper [@wikipediaglucoseoxidase2026].

In 1962 Leland Clark and Ann Lyons laid a layer of this enzyme on an oxygen sensor [@wikipediaclarkelectrode2026]. Where there is sugar, the enzyme uses oxygen, and the current falls. From the fall they read the sugar.

The strips of today do it in one step. A helper molecule takes the electrons from the enzyme, wanders to a small electrode and hands them over [@harveyacvoltammetry2026]. Now the sugar itself makes a current.

::: figure fig:sen-strip-with-an-enzyme {fig=a3-11-strip-with-an-enzyme width=1}
The idea of a strip. Glucose meets the enzyme and gives two electrons away. A helper carries them to the electrode, and the meter reads a current. Table sugar finds no place in the enzyme and passes by.
:::

The selector is now a *shape*. The enzyme has a place into which glucose fits (@def:enz-active-site), and other sugars do not or hardly fit. No glass and no crystal comes near this choice.

An enzyme also has a limit. Each molecule serves one glucose after the other. With little sugar, twice as much gives twice the current. With much sugar all places are taken, and more sugar brings nothing more (@sec:mmk-law).

::: figure fig:sen-current-against-sugar {fig=a3-11-current-against-sugar width=1}
The current of a strip against the sugar, computed with the law of an enzyme. The sugar is counted in multiples of the amount at which half of the places are taken. Only the first piece is nearly a line.
:::

So the scale of such a strip is a curve, and it is good only in its lower part. A maker can bend it straight with a second film that lets sugar in slowly. Then the film sets the pace, as in the oxygen sensor, and the enzyme always has free places.

> **People use such strips for their health.** This chapter explains the instrument only. It gives no value of anybody's blood and no advice. Such questions belong to a doctor.

## Volts or amperes {#sec:sen-volts-or-amperes}

::: figure fig:sen-volts-or-amperes {fig=a3-11-volts-or-amperes width=1}
Two families of sensors side by side. What the one is good at is hard for the other.
:::

A sensor of *voltage* compares. It takes nothing from the sample, and it covers ten powers of ten on one scale. Its price is the logarithm: one millivolt is four percent, everywhere. It has no zero.

A sensor of *current* counts what arrives. Twice the amount is twice the current. So one percent in the current is one percent in the amount, and this is the second half of the prediction. It has a zero that you can measure. Its price: it eats, it needs moving water, and its film gets old. A film with a coat of green slime lets less oxygen through, and the slime makes some of its own in the sun.

::: figure fig:sen-river-for-a-day {fig=a3-11-river-for-a-day width=1}
Oxygen in a slow river from morning to morning, a model. By day green plants make oxygen, and by night all that lives uses it. The dashed line is what a sensor with a dirty film writes down. The dots are samples that somebody has titrated.
:::

Look at @fig:sen-river-for-a-day. The sensor has the right *shape*. It misses a tenth of each value, because its film has got thick. No single reading looks wrong. Only the titrated samples show it (@lab:rdx-oxygen-in-the-river tells how that is done). A sensor that hangs in a river for a month needs such visits, and they cost more than the sensor.

::: check chk:sen-volts-or-amperes
@fig:sen-check-volts-or-amperes shows four sensors that you can find in or near a house.

1. Which of them read a voltage, and which read a current?
2. Which ones use up a part of what they measure?
3. For which one must the water move?
4. The number of one of them is wrong by one percent of its signal. For which kind is this one percent in the amount?
:::

::: figure fig:sen-check-volts-or-amperes {fig=a3-11-check-volts-or-amperes width=1}
For @chk:sen-volts-or-amperes. Four sensors, each with one line that says how it works.
:::
