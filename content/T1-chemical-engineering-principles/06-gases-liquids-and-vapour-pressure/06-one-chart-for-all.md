---
title: One chart for all
---

You have now four numbers for one and the same air: its temperature, its relative humidity, its grams for each kilogram, its dew point. Two of them give you the other two, if one of the two is the temperature or the percentage. The grams and the dew point together do not help: they say the same thing twice. Engineers did this sum so often that they drew it once and for all. The drawing needs one page, and you read it with two fingers.

## The chart in four steps {#sec:vap-chart-steps}

::: figure fig:vap-chart-in-four-steps {fig=t1-06-chart-in-four-steps width=1}
The chart grows. First the two axes, then the line of 100 percent, then its smaller sisters, then one point.
:::

1. **The axes.** To the right goes the temperature of the air, and up goes the humidity ratio $\omega$. Every state of moist air is one point.
2. **The line of 100 percent.** For each temperature compute $\omega$ with $p_\mathrm{w} = p^*$. That gives 3.8 g/kg at 0 °C, 7.6 at 10, 14.7 at 20, 27.2 at 30. Above this line there is no clear air. There the rest of the water is mist or drops.
3. **The other lines.** For 50 percent do the same with half of $p^*$, and so on. The lines rise as the first one does and lie below it.
4. **A point.** 25 °C and 60 percent: go up from 25 °C until you are between the lines of 50 and 70 percent. On the axis you read 11.9 g/kg.

The chart is drawn for one whole pressure, here 101.3 kPa. In Mexico City, on 2240 m, you need another page.

::: figure fig:vap-moist-air-chart {fig=t1-06-moist-air-chart width=1}
The chart of moist air at 101.3 kPa, computed with @eq:vap-humidity-ratio and the vapour pressure of [@iapws2012]. On it are the summer day, the bathroom after a shower and the winter street of @fig:vap-grams-in-a-room.
:::

And the dew point? Put a finger on your state and go *left*, at the same height, until you touch the line of 100 percent. Below your finger stands the dew point. For the summer day it is 16.7 °C. You have done @eq:vap-dew-point with one finger.

## Four roads {#sec:vap-four-roads}

What people do to air is a road on this chart (@fig:vap-roads-on-the-chart).

- *Warming* goes to the right. The water stays, so the height stays. The lines of percent fall away under your finger.
- *Cooling* goes to the left. When you touch the line of 100 percent, you turn and slide down along it. The height that you lose is the water that drips.
- *Drying* goes down, when somebody keeps the temperature the same. A bed of dry grains catches water in this way. Without cooling the road also goes to the right, because the water gives its heat back when the grains catch it. That is about 2.5 degrees or more for each gram taken from a kilogram of dry air.
- *Wetting* with steam goes up. If you spray cold *water* into the air, the road goes up and to the left, because the water takes heat from the air when it evaporates. That is why a wet towel feels cool in the wind.

::: figure fig:vap-roads-on-the-chart {fig=t1-06-roads-on-the-chart width=1}
Warming, cooling, drying and wetting as four roads. Only the road of cooling has a corner in it. It is the dew point.
:::

The coil of @ex:vap-cold-coil is now a drawing with one corner: from 30 °C to the left until 23.9 °C, down along the line to 10 °C, then right to 22 °C. No sum was needed to see that water runs off.

::: figure fig:vap-walk-on-the-chart {fig=t1-06-walk-on-the-chart width=1 interactive=vap-walk}
Choose a state of the air with the first two sliders, and with the third the temperature to which you bring it. The point walks along its road, and the picture tells you how much water leaves each kilogram of dry air.
:::

::: example ex:vap-chart-shower (The bathroom after the shower)
*The question.* The bathroom has 25 °C and 95 percent. The window has 12 °C on its inside. Does it get wet? And how much water could it take from each kilogram of dry air that passes?

*On the chart:* the state lies at 19.0 g/kg. Go left: the line of 100 percent is reached at 24 °C. The window has 12 °C, so it gets wet at once. Air that cools down to 12 °C at the glass keeps 8.7 g/kg.

*The answer:* $19.0 - 8.7 = 10.3$ g for each kilogram of dry air.

*Look back.* Compare it with an open window. If this air goes out and winter air with 3.0 g/kg comes in, 16 g leave for each kilogram, and the frame of the window stays dry.
:::

## Where the chart was born {#sec:vap-history}

In 1902 a printing house in Brooklyn had trouble. It printed in colours, each on its own run through the press. Between two runs the weather changed, and the paper took up water or gave it back and changed its size. The second colour no longer met the first. A young engineer, Willis Carrier, was asked to keep the humidity of the rooms the same, in summer and in winter. He did it with cold coils in a stream of air [@energyairconditioning2026; @wikipediacarrier2026].

::: figure fig:vap-history-carrier {fig=t1-06-history-carrier width=1}
Why a printer needs dry air that stays the same. The paper has grown between two runs, and the second colour sits beside the first. The growth is drawn much too large.
:::

Nine years later he read a paper to the engineers of his country, with formulas for moist air and with charts to read them from. He counts the industries for which humidity matters, and "lithographing" is on the list [@carrier1911]. Today the machine is known for cool rooms. At the beginning its task was to keep paper from growing.

::: figure fig:vap-check-road {fig=t1-06-check-road width=1}
For question 1 below. Three roads on the chart.
:::

::: check chk:vap-chart
1. Name the three roads in @fig:vap-check-road. On which one does water drip?
2. Two rooms have the same dew point, and one is warmer. How do their points lie on the chart?
3. Air of 20 °C and 50 percent is warmed to 35 °C. Read or compute its new relative humidity.
4. Can a state lie above the line of 100 percent? What would you see there?
:::
