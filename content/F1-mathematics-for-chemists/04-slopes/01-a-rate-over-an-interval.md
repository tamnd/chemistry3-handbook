---
title: A rate over an interval
---

In 1850 Ludwig Wilhelmy mixed sugar water with nitric acid, at 8 o'clock, in a glass tube. Then he looked through the tube until half past six, and wrote down a number again and again [@wilhelmy1850; @leicester1952].

What could he see? Ordinary sugar, cane sugar, does something to light. When light that swings in one plane goes through the solution, the plane turns to the right, and an instrument reads the angle. With the acid the sugar slowly takes up water, and each molecule falls into two smaller ones.

::: reaction rxn:slo-inversion (Cane sugar and water)
$$
\ce{C12H22O11(aq) + H2O(l) -> C6H12O6(aq) + C6H12O6(aq)}
$$
:::

The two products are glucose and fructose. They have the same formula and a different build. Together they turn the plane to the left. So the angle falls while the reaction runs, and Wilhelmy could follow it without opening the tube. The acid comes out as it went in. Here are his first readings after the mixing.

| Time, min | 15 | 30 | 45 | 60 | 75 | 90 |
| --- | --- | --- | --- | --- | --- | --- |
| Angle, ° | 43.75 | 41.00 | 38.25 | 35.75 | 33.25 | 30.75 |

How fast is that?

## Rise over run {#sec:slo-rise-over-run}

Take two readings, say those at 15 and at 60 minutes. Ask two questions. How far did the angle go, and how long did it take?

We call the angle $\alpha$ (say "alpha") and the time $t$. The change of the angle is written $\Delta\alpha$, "delta alpha". The sign $\Delta$ stands for the words "the change of". It is always the later value minus the earlier one:

$$ \Delta\alpha = \qty{35.75}{}^\circ - \qty{43.75}{}^\circ = -\qty{8.00}{}^\circ, \qquad \Delta t = \qty{60}{min} - \qty{15}{min} = \qty{45}{min}. $$

Divide the first by the second, and you know how far the angle goes in one minute:

$$ \frac{\Delta\alpha}{\Delta t} = \frac{-\qty{8.00}{}^\circ}{\qty{45}{min}} = -\qty{0.178}{}\ \frac{{}^\circ}{\mathrm{min}}. $$ {#eq:slo-mean-rate}

Say it aloud: "delta alpha over delta t is minus 0.178 degrees per minute". This is the [mean rate]{.idx} of the change from 15 to 60 minutes. The word average rate means the same. On the graph of @fig:slo-rise-and-run it is the slope of the straight line through the two points: the way up or down, divided by the way to the right. Many books call it rise over run.

::: figure fig:slo-rise-and-run {fig=f1-04-rise-and-run width=0.8}
The slope between two readings of 1850. The line falls by 8.00° while the clock runs 45 min [@leicester1952].
:::

The result has three parts, and you need all of them. The minus says that the angle falls. The number says how much. The unit says how to use the number: multiply by minutes, and you get degrees. In 10 minutes the angle goes down by about 1.8°. A slope with no unit cannot tell you that. Is it 0.178 in a minute or in a day?

## Which two readings? {#sec:slo-which-interval}

Why 15 and 60? We picked them. Somebody else picks two others, and gets another slope. Here is the rest of Wilhelmy's day.

| Time, min | 120 | 180 | 240 | 330 | 450 | 570 | 630 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Angle, ° | 26.00 | 18.25 | 11.50 | 2.75 | −4.50 | −8.75 | −10.00 |

From 60 to 240 minutes the angle falls by 24.25° in 180 minutes, which gives $-0.135$ degrees per minute. From 15 minutes to the end of the day it falls by 53.75° in 615 minutes, and that is $-0.087$. @fig:slo-three-intervals has the three lines.

::: figure fig:slo-three-intervals {fig=f1-04-three-intervals width=0.85}
All readings of one day in 1850, and three slopes from them. Each belongs to its own interval. The first point is the reading before the acid came in.
:::

Three people, one table, three answers, and each of them has divided correctly. The reaction gets slower while the sugar runs out, so a rate from the morning is not a rate for the day. A mean rate is a statement about an interval. Give it with its two times, or nobody can check it.

::: pitfall pit:slo-later-minus-earlier (Later minus earlier, on both sides)
You may start with either point, but use the same order above and below the line. If you take the later angle minus the earlier one and the earlier time minus the later one, the sign turns over. The sugar then seems to come back.
:::

## The two friends {#sec:slo-two-friends}

Now you can settle the quarrel about the air. Each friend has a slope, and @fig:slo-two-answers shows both.

::: example ex:slo-mlo (Falling or rising?)
From May to September 2025 the clock ran 123 days. That is $123/365 = 0.337$ of a year. The $\ce{CO2}$ changed by $424.11 - 429.66 = -5.55$ ppm, so the mean rate is
$$ \frac{-\qty{5.55}{}\ \mathrm{ppm}}{\qty{0.337}{}\ \mathrm{yr}} = -\qty{16.5}{}\ \mathrm{ppm/yr}. $$
From May 2024 to May 2025 it changed by $429.66 - 426.62 = +3.04$ ppm in one year:
$$ \frac{+\qty{3.04}{}\ \mathrm{ppm}}{1\ \mathrm{yr}} = +\qty{3.04}{}\ \mathrm{ppm/yr}. $$
A longer look gives a similar answer. May 1995 had 363.16 ppm. In 30 years the air gained 66.50 ppm, and $66.50/30 = 2.22$ ppm per year.
:::

::: figure fig:slo-two-answers {fig=f1-04-two-answers width=0.85}
One curve and two slopes. The green line joins the same month of two years. The red line joins the top and the bottom of one summer. Data: [@scripps2026].
:::

Both slopes are right. They answer two questions. In spring and summer the plants of the north grow leaves and take $\ce{CO2}$ out of the air, and in autumn and winter dead leaves rot and give it back [@kelly2013]. The first friend has measured a summer. The second friend took the same month twice, so the seasons cancel, and what is left is the growth from year to year.

Try it with other months. From September 2024, with 421.60 ppm, to September 2025 the air gained 2.51 ppm. It is not 3.04, but it is again a gain. If you want to know where the air is going, compare a month with the same month.

One more look at the first slope. The $\ce{CO2}$ fell at a rate of 16.5 ppm per year. Did it fall by 16.5 ppm? No, by 5.55 ppm, because it fell only for a third of a year. "Per year" is a unit, as in kilometres per hour. A car can go at 60 km/h for five minutes. It has then gone 5 km and not 60.

## What the slope counts {#sec:slo-what-it-counts}

A rate on paper is a number. In the glass it is molecules. A fizzy vitamin tablet lies in a glass of water on a kitchen scale, as in @fig:slo-tablet-three-views. The tablet holds a salt with hydrogen carbonate ions, $\ce{HCO3^-}$, and a solid acid that gives hydrogen ions, $\ce{H^+}$. In water the two meet, and carbon dioxide forms. The gas leaves, so the display goes down.

::: reaction rxn:slo-tablet (Why a tablet fizzes)
$$
\ce{HCO3^-(aq) + H^+(aq) -> CO2(g) + H2O(l)}
$$
:::

::: figure fig:slo-tablet-three-views {fig=f1-04-tablet-three-views width=1}
One rate in three views: a number on a display, molecules that leave, and a sum. The 0.1 g in 10 s is an assumed value, and not a measurement. A drawing, not to scale.
:::

::: example ex:slo-tablet (From grams to molecules)
Suppose that the display falls by $m = \qty{0.1}{g}$ in $\qty{10}{s}$. How many molecules of $\ce{CO2}$ leave the glass in one second?

The mean rate is $\qty{0.1}{g} / \qty{10}{s} = \qty{0.01}{g/s}$, with a minus for the glass, because the glass loses it. One mole of $\ce{CO2}$ has a mass of 44.01 g, so
$$ \frac{\qty{0.01}{g/s}}{\qty{44.01}{g/mol}} = \qty{2.27e-4}{mol/s}. $$
One mole is $\const[4]{N_A}$ times one molecule:
$$ \qty{2.27e-4}{mol/s} \times \const[4]{N_A} = \qty{1.37e20}{1/s}. $$
In each second more than a hundred billion billion molecules leave. The display shows them as one step of its last digit in ten seconds.
:::

The slope did not change on the way. We only changed the unit in which we count: grams, moles, molecules. The last section of this chapter puts a real tablet on a real scale.

## Not only time {#sec:slo-units}

Time was below the line in each example so far. It does not have to be. Weigh 10 mL, 20 mL and 30 mL of a liquid, and plot the mass against the volume. The slope says how many grams each millilitre has. You know it under the name of density, and @fig:slo-units-of-slopes has five more of this kind.

::: figure fig:slo-units-of-slopes {fig=f1-04-units-of-slopes width=1}
Six graphs of chemistry. The unit of the slope is the unit of the upright axis divided by the unit of the level axis, and it often tells you what the slope is.
:::

Read the table line by line, and cover the last column. The unit of a slope is always the upper unit over the lower unit. When you meet an unknown graph, work out the unit of its slope first. Joules per kelvin? Then the slope says how much heat it takes to warm the thing by one kelvin.

## A graph is not a picture {#sec:slo-not-a-picture}

A curve that goes up and down looks like a hill, and the eye reads it as one. A graph against time is not a picture of the land. @fig:slo-hill-or-road has a rider on a road over a hill. On the way up the rider is slow, and on the way down fast. Now look at the graph of the distance. It never goes down, since the rider never turns back. It is flattest exactly where the road climbs.

::: figure fig:slo-hill-or-road {fig=f1-04-hill-or-road width=1}
(a) The road. (b) The ride: how far the rider has come after each time. Up the hill the graph is flat, down the hill it is steep. The speeds are made up.
:::

The same trap waits in a chemistry graph. A curve of a concentration that rises and then runs level does not show a substance that climbs and then rests. In the level part there is much of the substance, and its amount does not change. How high the curve is and how steep it is are two different things. Ask for each of them by itself.

::: check chk:a-rate-over-an-interval
1. Use the table of 1850. What is the mean rate from 240 to 630 minutes? Is the reaction faster or slower there than between 60 and 240 minutes?
2. A friend says: "The slope of the sugar curve is 0.178." Name three things that are missing.
3. In September 2025 the flasks had 424.11 ppm, and in April 2026 they had 430.42 ppm. Somebody says that the $\ce{CO2}$ grows by 6.3 ppm in a year. What do you answer?
4. You plot the volume of a gas in litres against its temperature in kelvin. What is the unit of the slope?
:::

Each slope so far needed two readings with some time between them. But a car has a speed at each moment, also when nobody looks at a second clock. How fast did the sugar react at 60 minutes, and not from 15 to 60?
