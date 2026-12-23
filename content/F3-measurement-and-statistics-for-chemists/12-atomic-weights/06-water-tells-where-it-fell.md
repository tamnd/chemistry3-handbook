---
title: Water tells where it fell
---

Two bottles of river water stand on a table, and both labels have come off. One is from Alaska and one is from Florida. The water looks the same, and it was filtered, so no mud gives it away. Can you still tell which is which?

You have the tool already. Up to now the interval of hydrogen was a trouble. Here it becomes a gift: if water differs from place to place, it carries its place with it.

## The first drops are the heavy ones {#sec:awt-rain-out}

Why should rain differ at all? Nearly all of it comes from the sea, and the sea is well mixed. The change happens on the way. A water molecule with a heavy hydrogen stays in the liquid a little more often than a light one. So the vapour over water is lighter than the water, at 5 °C by about 100 ‰ [@usgsranges2002, p. 5]. We take this number as it was measured.

Now follow a cloud. It leaves the sea with $-100$ ‰. When a part of it turns to rain, the drops are heavier than the vapour that stays behind. So each rain takes more than its share of the heavy atoms, and the rest of the cloud becomes lighter. The next rain is made from this lighter rest (@fig:awt-rain-on-its-way).

::: figure fig:awt-rain-on-its-way {fig=f3-12-rain-on-its-way width=1 interactive=rain-on-its-way}
One cloud and four rains, computed. Above each cloud: the part of the water that is left. In the cloud: its delta. Under it: the delta of the rain. Each rain takes a fifth of the water that is there.
:::

::: derivation der:awt-rain (What one rain does to a cloud) {lean="none: a balance of heavy atoms with one division; the content is the model"}
Let the cloud have the ratio $R$ of heavy to light atoms before the rain. A part $f$ of its water stays as vapour, with the new ratio $R'$. The rest falls. The vapour is lighter than the rain by 100 ‰, so the rain has $R'/0.9$. Heavy atoms are so few that we may count water by its light atoms. No heavy atom gets lost, and so
$$ R = f R' + (1 - f)\,\frac{R'}{\qty{0.9}{}}, \qquad \frac{R'}{R} = \frac{1}{f + (1-f)/\qty{0.9}{}}. $$ {#eq:awt-rain}
With $f = 0.8$ this is 0.9783. Each such rain multiplies the ratio by 0.9783, both in the cloud and in the rain that follows.
:::

The first rain has $0.9783 - 1$, or $-22$ ‰. The second has $0.9783^2 - 1$, or $-43$ ‰, and the fourth has $-84$ ‰. After eight rains the cloud has 17 percent of its water left, and the rain is at $-161$ ‰.

This is a poor cloud. It keeps one temperature from the beach to the mountain, and it takes up no new water on the way. But it foretells three things that you can look for. Rain should become lighter towards the inside of a continent. It should become lighter up a mountain, because rising air cools and loses water. And it should become lighter towards the poles, where the air has a long and cold way behind it. The report on the ranges of the elements names the same three: distance from the coast, altitude and latitude. On the side of a mountain that faces the wind, 100 m of height bring 1.5 to 4 ‰ [@usgsranges2002, p. 5].

## A map made of hydrogen {#sec:awt-river-map}

For some years the Geological Survey of the United States kept samples from its rivers and measured their isotopes. The report has 4791 values for hydrogen from 391 places [@usgsrivers2000]. @fig:awt-river-map has a dot for each place, and nothing else is drawn. We put in no coast and no border.

::: figure fig:awt-river-map {fig=f3-12-river-map width=1}
The mean delta of hydrogen in the rivers of the United States. Data: [@usgsrivers2000].
:::

You see the coast of the Gulf of Mexico as a chain of dark red dots, and the mountains of the West in dark blue. You can nearly draw the country from the weight of its hydrogen. Look at the west coast too. Many rivers near the ocean have the colour of sand, and a few hundred kilometres inland they are dark blue. In between stand the mountains.

::: example ex:awt-rivers (The two bottles)
The Tanana at Nenana in Alaska was sampled ten times, and the mean of its deltas is $-167.6$ ‰. Fisheating Creek in Florida has twelve samples with the mean $+0.6$ ‰. These are the lowest and the highest mean of all 391 places. What are the atomic weights, and is one sample enough to tell the bottles apart?

*Solve.* With @der:awt-from-delta the hydrogen of the Tanana has the atomic weight 1.0079555, and that of the creek has 1.0079818. In a million hydrogen atoms there are 130 heavy ones in Alaska and 156 in Florida.

*One sample.* The river changes with the season. Single values scatter around the mean by 2.6 ‰ in the Tanana and by 6.1 ‰ in the creek (@fig:awt-two-rivers). The gap is 168 ‰. One drop is enough.

*Look back.* On the scale of the table, both are "1.0080". They differ in the fifth decimal place, and the gap is a tenth of the interval of hydrogen. So all these rivers together use a small part of it, and the gases of @fig:awt-interval-of-hydrogen need the rest.
:::

::: figure fig:awt-two-rivers {fig=f3-12-two-rivers width=0.85}
Two rivers through three years. The dashed lines are the means, and beside them stand the atomic weights. Data: [@usgsrivers2000].
:::

Alaska against Florida is the easy case. Now take a bottle with $-100$ ‰. In this data set the ten places in Nevada have a mean of $-104$ ‰, the ten in North Dakota $-102$ ‰, and the 21 in Washington $-99$ ‰. So the hydrogen does not put a pin into the map. It crosses out most of the map, and that can be all you need. It says: this is not from Florida.

And a river is not a rain gauge. The water at a bridge has come from all the land above it, from old snow and from last night's rain. The delta belongs to this whole land, and not to the bridge.

## Two witnesses {#sec:awt-two-witnesses}

There is a second trap. Water that stands in the sun evaporates. The light molecules leave a little more easily, so the rest becomes heavier. Then a pond in a cold place could pass for rain from a warm one. Can you find out?

Oxygen has a rare heavy isotope as well, ¹⁸O, and rain treats it like the heavy hydrogen, only more gently. The vapour is lighter by 11 ‰ and not by 100 [@usgsranges2002, p. 41]. So each water has two deltas. @fig:awt-two-heavy-atoms shows them for all rivers.

::: figure fig:awt-two-heavy-atoms {fig=f3-12-two-heavy-atoms width=0.85}
The two deltas of each river. The line goes through all samples, without four that lie far off. The dot on the right is a water from a basin in the northwestern Sahara. Data: [@usgsrivers2000; @usgsranges2002, pp. 5 and 41].
:::

The rivers lie on one line. Its slope is 8.2: for each per mill in oxygen, hydrogen changes by about eight. Our poor cloud gives 9.2 after eight rains, so it has caught the main thing. What it does not explain is that the line passes 9 ‰ above the sea water at 0 and 0.

Evaporation goes another way. In the desert basin the oxygen is at $+31.3$ ‰. On the line this would mean $+265$ ‰ for the hydrogen, but there it is only $+129$ ‰. The water has left the line. So two deltas tell you more than one. If they fit together, you see rain. If they do not, the water has stood in the sun, or something else has happened to it. (Four samples of the rivers also lie far off the line, by about 40 to 65 ‰. The report does not explain them, and neither can we.)

## Who asks where water comes from? {#sec:awt-who-asks}

The juice of the opening is one answer. An orange tree takes up the rain of its place, and then its leaves evaporate a part of it. So the water in the fruit is heavier than the local rain, by up to 40 ‰ [@usgsranges2002, p. 6]. Whoever fills up a syrup with water from a cooler place pulls the delta down.

Snow keeps its delta too. In a cold time the clouds lose more water before they reach the ice, and the snow is lighter. A long core from a glacier holds one layer above the other, and the deltas tell cold times from warm ones. Ground water can be asked where and when it fell as rain [@usgsranges2002, p. 5]. @fig:awt-who-asks-for-origin puts the three questions side by side.

::: figure fig:awt-who-asks-for-origin {fig=f3-12-who-asks-for-origin width=1}
Three waters and what is asked of them.
:::

Now go back to the box of hydrogen in the periodic table. It says [1.00784, 1.00811], and at the start this looked like a failure to measure. Somebody who reads it now sees a world in which rain falls, leaves breathe and glaciers grow, and each of them leaves a trace in the fifth decimal place.

::: check chk:water-tells-where-it-fell
1. Why is the second rain of a cloud lighter than the first?
2. Two towns lie at the same height and the same distance from the coast, one before a mountain range and one behind it, as the wind blows. Which town has the lighter rain?
3. A bottle has $-60$ ‰ for hydrogen and $-8.5$ ‰ for oxygen. Does it look like rain that nobody has changed? Use the slope 8.2 and the height 9 ‰.
4. In winter the rain of a place is lighter than in summer. Which part of our model would you change to get this?
:::
