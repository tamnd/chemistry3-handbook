---
title: Five Days in December
---

## What the fog did {#sec:smg-five-days}

How do you find out if a fog kills? Nobody writes "fog" on a death certificate. But somebody counts the deaths of a city, day by day. So you can do what you do with any instrument. Look at the days before, and see what is different.

In the first four days of December 1952, 296 people died each day in Greater London, as a mean. The city had eight and a half million people, and this was usual. Then the fog came, on the 5th. On the 8th it was 915 (@fig:smg-london).

::: figure fig:smg-london {fig=e2-05-london-1952 width=1}
Greater London, 1 to 15 December 1952. Above, the deaths of each day; the grey band is the mean of the first four days. Below, sulfur dioxide and smoke in the air. The fog lay from the 5th to the 9th. All of it was measured; we read the values from a chart of 1953 [@londonchart1953].
:::

Look at the two parts of the picture together. The gas and the smoke climb for four days. The deaths climb with them. On the 9th the wind came back, and in one night the air was clean. The deaths did not fall so fast. On the 15th there were still 430, half as many again as before.

So how many people did the fog kill? Here is a number where one must say how it was counted.

- Count the deaths of 5 to 15 December above the usual 296 a day. That gives 3300.
- The medical services of that time said about 4000 [@metoffice2026smog].
- In 2001 two scientists counted until the end of February, because the deaths did not go back to normal for months. They found about 12,000 [@bell2001].

For the deaths of January and February there was another suspect, the influenza of that winter. The two scientists looked at the reports of influenza, and it was too little to explain them all [@bell2001]. No list says of any single person "this one died of the fog". The number is a *difference*. It is good if the usual number is good.

## A lid of warm air {#sec:smg-lid}

London burned coal every winter. Why did it go wrong in this week? It was cold, and there were more fires than in a mild week. But that does not explain nine hundred deaths in a day. What was missing was a way out.

In Chapter 3 you pushed a parcel of air upwards. It cools on the way, by about one degree for each hundred metres. If the air around it cools faster, the parcel stays warmer than its surroundings and goes on. Warm smoke does the same. It leaves the chimney, climbs into cold air, and the whole sky is there to thin it.

Now turn it round. In a clear, calm winter night the ground loses its heat to space, and it cools the air that lies on it. A few hundred metres up the air stays warm. Or the air of a high-pressure zone sinks from above, and gets warmer on its way down. In London it was both [@metoffice2026smog].

::: definition def:smg-inversion (Temperature inversion) {lean="none: a name for a layer of air"}
A **temperature inversion** is a layer of air in which the temperature rises with the height. A parcel that comes into it from below is soon colder than the air around it, and it sinks back.
:::

The word means "turned round". Nothing is wrong with warm air on top. It lies there as oil lies on water, and that is the trouble: it lies still. @fig:smg-kink shows such a lid, measured by a balloon.

::: figure fig:smg-kink {fig=e2-05-temperature-kink width=1}
Two mornings over Salt Lake City, in December 2024, at five o'clock. On the 6th the air is colder at the ground than anywhere else below 3 km. On the 10th it gets colder with every step, up to 1800 m. The dashed lines are a parcel of smoke that starts 3 degrees warmer than the ground air. Measured by weather balloons [@igra2026]; the parcel is computed.
:::

::: example ex:smg-parcel (How high does the smoke rise?)
On 6 December the air at the ground had −5.3 °C, and 102 m higher it had −1.1 °C. On 10 December it was −0.2 °C at the ground and −7.0 °C at 811 m. Smoke leaves a chimney 3 degrees warmer than the ground air. Is it still lighter than the air around it at these heights?

A guess first: three degrees are not much. But they are the same three degrees on both days.

The sum. On the 6th the smoke starts with −2.3 °C. After 102 m it has cooled by 1.0 degree, to −3.3 °C. The air there has −1.1 °C, so the smoke is colder by 2.2 degrees. It has stopped below this height. On the 10th it starts with 2.8 °C. After 811 m it has $2.8 - 9.8\times 0.811 = -5.1$ °C, and the air has −7.0 °C. It is still warmer, and it rises.

*What this means:* the same smoke gets less than 100 m high on the one morning and about 1800 m high on the other. The station in the city measured 34 µg of fine dust in a cubic metre on the 6th, and 4 µg on the 10th [@epaairdata2026].
:::

::: figure fig:smg-lid {fig=e2-05-lid width=1}
The same town and the same chimneys. Left, cold air above: the smoke goes up and thins out. Right, warm air above: the smoke stops at the lid and spreads out under it. The brown under the lid gets darker with each hour. A drawing.
:::

## A box over a city {#sec:smg-box}

How much worse does a lid make the air? For this you need no weather map. You need a box (@def:wdg-box), a shoe box as large as a city.

Its length $x$ goes along with the wind. Its height $h$ is the height of the lid. The wind blows in clean at one end and goes out dirty at the other, with the speed $u$. And from below, out of each square metre of the city, comes the dirt: $q$ grams in each second.

::: derivation der:smg-box (The air of a city as a store) {lean="none: a balance of one box in the steady state"}
1. Take a strip of the city that is one metre wide. Its ground has the area $x\cdot 1$. So the source is $S = q\,x$, in grams per second.
2. In each second the wind pushes a slice of air out of the end. The slice is $u$ metres long, $h$ high and 1 m wide. It takes $c\,u\,h$ grams away, if the air in the box is well mixed and has the concentration $c$.
3. In the steady state as much goes as comes: $c\,u\,h = q\,x$. This does not mean that nothing happens. New smoke comes all the time.
4. Divide:
$$ c = \frac{q\,x}{u\,h}. $$ {#eq:smg-box}
:::

Read it from left to right. More fires and a longer city make the air worse. Wind and height make it better. And all four stand there with equal rights: *a lid at half the height is as bad as twice as many chimneys.* A city can say something about $q$. The other three belong to the weather and the hills.

::: example ex:smg-lid (The lid comes down)
A city is 20 km long, the wind has 2 m/s, and each square metre gives off 1 µg of a gas in a second. These numbers are round and our own. How much is in the air under a lid at 1000 m? And under one at 200 m?

A guess first: one microgram is nothing that you could see. Will the sum over a city be ten or ten thousand?

The sum. With the lid at 1000 m
$$ c = \frac{1\ \text{µg/(m}^2\,\text{s)}\times 20{,}000\ \text{m}}{2\ \text{m/s}\times 1000\ \text{m}} = 10\ \text{µg/m}^3. $$
With the lid at 200 m the height is five times smaller, so there are 50 µg/m³.

*What this means:* nobody lit one more fire, and the air got five times as bad. The air needs $20{,}000/2 = 10{,}000$ seconds across the city, or a little less than three hours. This is its residence time in the box.
:::

::: figure fig:smg-box {fig=e2-05-box-over-a-city width=1 interactive=move-the-lid}
The box over a city. Clean air comes in on the left, smoke comes from below, and dirty air goes out on the right. On the web you move the lid and the wind, and you see the concentration for the numbers of @ex:smg-lid. A drawing with a computed value.
:::

What if there is no wind at all? Then nothing goes out, and there is no steady state. The store grows by the same amount each hour, and @eq:smg-box, with $u = 0$, warns you by giving infinity. You can see this happen. In December 2024 a lid lay over the valley of Salt Lake City for eight days (@fig:smg-eight-days). From the 1st to the 5th the fine dust grew by 3.8 µg/m³ a day, nearly along a straight line.

::: figure fig:smg-eight-days {fig=e2-05-a-lid-of-eight-days width=1}
Eight days under a lid: fine dust in Salt Lake City, mean of each day from 28 November to 12 December 2024. The line has a slope of 3.8 µg/m³ a day. From 9 December on the lid was gone. Measured [@epaairdata2026]; the line is computed from the first and the fifth of December.
:::

::: check chk:smg-lid
@fig:smg-check-lid shows the temperature on three mornings.

1. On which morning does smoke stay below 200 m? How do you see it?
2. On which morning does the smoke get high, and still cannot leave the valley?
3. The wind is the same on all three. The highest lid is at 900 m, the lowest one at 150 m. By which factor do the concentrations under these two differ, if the city gives off the same?
:::

::: figure fig:smg-check-lid {fig=e2-05-check-lid width=1}
For @chk:smg-lid. Three mornings above one valley. Invented values.
:::

## Acid in a drop {#sec:smg-acid}

Coal is old wood, and wood had some sulfur in it. When coal burns, the sulfur burns too, and becomes the gas sulfur dioxide, $\ce{SO2}$. It smells sharp, and it harms the lungs, above all of people with asthma [@epaso22026]. On the worst day of London there were 0.70 ppm of it, or 2.0 mg in a cubic metre.

But the gas did not stay a gas. The air was full of fog, and each drop of fog is a small vessel with water in it. The gas dissolves in the drop. There it loses two more electrons for each sulfur atom, and becomes *sulfuric acid* (@fig:smg-drop). The oxygen for this comes from the air in the end:

$$ \ce{2 SO2 + O2 + 2 H2O -> 2 H2SO4}. $$ {#eq:smg-acid}

How the electrons find their way was an open question for sixty years. In 2016 a group from China and the United States showed one way. In water, nitrogen dioxide takes them, a gas that the same fires give off. It works only as long as the drop does not get too sour. The large drops of a fog hold so much water that they stay mild for a long time. When the sun dries them, the acid gets strong [@wang2016london].

::: figure fig:smg-drop {fig=e2-05-sulfur-on-a-drop width=1}
What happens in a drop of fog. Sulfur dioxide goes in, meets nitrogen dioxide and water, and stays as sulfuric acid. When the water leaves, the acid is left behind, on a grain of soot. A drawing; a real drop is far too small for the eye.
:::

::: example ex:smg-oxidise-sulfur (Check a sentence)
A page of the British weather service says of each foggy day: "370 tonnes of sulphur dioxide were converted into 800 tonnes of sulphuric acid" [@metoffice2026smog]. Can this be?

A guess first: the acid has more oxygen and hydrogen than the gas, so it weighs more. Twice as much?

The sum. Sulfur goes from +4 in $\ce{SO2}$ to +6 in $\ce{H2SO4}$. Each sulfur atom stays one sulfur atom. So one mole of $\ce{SO2}$, 64 g, gives one mole of acid, 98 g. From 370 tonnes come at most
$$ 370\ \text{t}\times\frac{98}{64} = 570\ \text{t}. $$

*What this means:* 800 tonnes of pure acid need 520 tonnes of sulfur dioxide, and only 370 were there. Perhaps the 800 tonnes have water in them, or one of the numbers is an old estimate. The page does not say so. A balance of atoms is a good lie detector, also for good friends.
:::
