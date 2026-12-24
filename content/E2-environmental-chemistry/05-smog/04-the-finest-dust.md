---
title: The Finest Dust
---

## A dust with a size in its name {#sec:smg-sizes}

You wipe your finger along a shelf, and there is dust on it. This is not the dust that this section is about. What you can wipe up has fallen down. The dust that matters here does not fall down.

Think of one hair of your head. It is about 70 µm thick. A grain of 2.5 µm is thirty times thinner [@epapm2026]. You cannot see such a grain. But you see a sky full of them: it is hazy, and the mountains behind the city are gone (@fig:smg-sizes).

::: figure fig:smg-sizes {fig=e2-05-sizes width=1}
A hair, and what fits beside it: a grain of 10 µm, one of 2.5 µm and some of 0.3 µm. All are drawn to one scale. The hair is so wide that only a part of it is in the picture. The sizes of the hair and of the two limits are from the EPA [@epapm2026].
:::

::: definition def:smg-fine-particles (Fine particles) {lean="none: a name with a limit of size"}
**Fine particles**, or $\text{PM}_{2.5}$, are the grains and droplets in the air that are 2.5 µm across or smaller. The number that goes with the name is the mass of all of them together in one cubic metre of air, in µg/m³. $\text{PM}_{10}$ is the same with a limit of 10 µm.
:::

Read the definition once more. It speaks of a size and of a mass. It does not say what the grains are made of. Soot, salt, soil, and droplets of acid are all in one number. This will come back as a quarrel.

What is much and what is little? In the United States the limit for the mean of a year is 9.0 µg/m³, and for a day it is 35 µg/m³ [@epanaaqs2026]. Our street in Salt Lake City had a mean of 7.4 in 2024, and the one in Los Angeles had 13.5. The dustiest day in Salt Lake City was 2 March, with 36 µg/m³. London had about 1600 µg of smoke in a cubic metre on its worst day. This was measured in another way, so you may compare the size of the two numbers and not their digits.

## One grain or thirty-seven thousand {#sec:smg-many}

Ten micrograms in a cubic metre. This is a sixth of one grain of kitchen salt, spread out in a wardrobe. Can that matter? It depends on the cut.

::: example ex:smg-count (How many grains are in a thimble of air?)
A cubic metre of air has 10 µg of dust in it. All grains are balls of 0.3 µm, with 1.5 g in a cubic centimetre. These are round numbers of our own. How many grains are in one cubic centimetre?

A guess first: less than one, about a hundred, or a million?

The sum. One ball has the volume
$$ V = \frac{\pi}{6}\,(0.3\times 10^{-4}\ \text{cm})^3 = 1.41\times 10^{-14}\ \text{cm}^3, $$
and the mass $2.1\times 10^{-14}$ g. In one cubic centimetre of air are $10\times 10^{-6}\ \text{g}/10^{6} = 10^{-11}$ g. So there are $10^{-11}/(2.1\times 10^{-14}) = 470$ grains.

*What this means:* clean-looking air has hundreds of grains in each thimble. If the same 10 µg were grains of 10 µm, there would be 13 of them in a whole litre.
:::

The size goes into the mass with its third power. A grain of 10 µm is 33 times as wide as one of 0.3 µm, and it weighs $33.3^3 = 37{,}000$ times as much (@fig:smg-37000). So one large grain can hide thousands of small ones when you only weigh.

::: figure fig:smg-37000 {fig=e2-05-one-against-37000 width=1}
The same mass, cut in two ways. Left one grain of 10 µm. Right 37,000 grains of 0.3 µm, of which we draw a part. The large grain falls 100 m in six hours. The small ones would need half a year for it. Computed for balls in calm air.
:::

And they stay. A grain of 10 µm sinks by 4.6 mm in a second. From a height of 100 m it needs six hours to the ground. A grain of 2.5 µm sinks 26 m in a day, and one of 0.3 µm half a metre. The smallest puff of wind lifts it by more. So coarse dust falls out beside its source, and the finest dust goes with the air to the next town, until a cloud washes it out. These speeds are computed from the drag of the air on a ball.

*A microgram is not a microgram.* The same mass can be a few grains that fall down or a cloud that does not. It can have 33 times more surface. And the small ones get to other places in the body.

## Dust that comes out of clear air {#sec:smg-gases-to-dust}

You would think that dust is made by grinding, sweeping and burning. A part of it is. But most fine particles were never blown out of anything. They *form in the air*, out of gases such as sulfur dioxide and the oxides of nitrogen [@epapm2026].

You have seen one way already. Sulfur dioxide becomes sulfuric acid in a drop. The water dries up, and a grain is left. Salt Lake City shows the other way. The nitrogen dioxide of the traffic becomes nitric acid. This gas meets ammonia, another gas of the valley. Together they are a salt, ammonium nitrate, and it does not stay a gas (@fig:smg-gases-dust):

$$ \ce{NH3(g) + HNO3(g) <=> NH4NO3(s)}. $$ {#eq:smg-salt}

::: figure fig:smg-gases-dust {fig=e2-05-gases-become-dust width=1}
Two gases become a grain. Above, the molecules: ammonia takes a proton from nitric acid, and two ions are there. The red arrow shows the way of the proton, not of electrons. Below, many ions sit together in one grain of salt, with some water. This happens in cold air by itself, and nobody blew out any dust. A drawing with models.
:::

Look at the double arrow. In warm air the grain falls back into its two gases. In the cold the salt is favoured. That is one reason why this dust belongs to winter. Under the winter lids of the valleys in northern Utah 70 to 80 percent of the fine dust is this salt, by mass [@mcduffie2019].

::: example ex:smg-gas-to-dust (How much gas is in this dust?)
On 5 December 2024 there were 34 µg/m³ of fine dust in Salt Lake City. Suppose that three quarters of it are ammonium nitrate, as in the winters before. How many ppb of nitric acid went into it? The air has −5 °C and 883 hPa there.

A guess first: in the same air there were 87 ppb of nitrogen oxides, NO and $\ce{NO2}$ together. Did the dust need more than that, or a small part of it?

The sum. A cubic metre of this air holds $88{,}300/(8.314\times 268.15) = 39.6$ mol. One ppb of it is $3.96\times 10^{-8}$ mol, and as ammonium nitrate, with 80.0 g/mol, this is 3.17 µg. The salt is $0.75\times 34 = 25.5$ µg/m³. So $25.5/3.17 = 8$ ppb of nitric acid went into the dust.

*What this means:* 8 ppb of a gas, in air that still has 87 ppb of the gases from which it is made, give more than three times the dust of a mean day. A broom does not help against such dust. One must look at the gases.
:::

How fast does it go? In these valleys the dust under a lid grows by 6 to 10 µg/m³ from one day to the next, until it stops growing after about six days [@mcduffie2019]. Our eight days had a slower rise, 3.8. And by a model for these valleys, half of the acid or more is made at night, high under the lid, where nitrogen dioxide and ozone meet in the dark [@mcduffie2019]. Smog does not sleep.

::: check chk:smg-dust
1. Two towns both have 20 µg/m³ of $\text{PM}_{10}$. In one of them the wind blows over dry fields, in the other one there is a winter lid. Which town has more grains in the air, and which has more $\text{PM}_{2.5}$?
2. Somebody builds a good filter into each chimney and holds back every grain. There is still fine dust in the air. How can that be?
3. On a warm spring day the grains of ammonium nitrate become less without any wind or rain. Where did they go?
:::

## How far does it get? {#sec:smg-lung}

With each breath the air goes round a corner in the nose, down the throat and then through tubes that fork again and again, each time narrower. Gas can take each corner. A grain has mass, so for a moment it goes straight on. How far? In air of 2 m/s that suddenly turns, a grain of 10 µm flies on for about 1 mm. One of 2.5 µm flies 0.06 mm, and one of 0.3 µm about a thousandth of a millimetre. So the coarse ones hit a wall early, and the fine ones go round all corners like a gas.

This is a sum about a corner and no measurement in a lung. The environmental agency of the United States puts it this way. Some particles below 10 µm get deep into the lungs, and some may even get into the blood. Those below 2.5 µm are the greatest risk for the health [@epapm2026]. @fig:smg-lung has the way.

::: figure fig:smg-lung {fig=e2-05-lung-map width=1}
How far do they get? The larger the grain, the earlier it hits a wall. The arrows show how far a part of each size gets. The borders are not sharp: of each size some grains stop earlier and some later. A drawing after the text of the EPA [@epapm2026].
:::

Deep in the lung only a thin wall parts the air from the blood. What the dust does there is the subject of volume B11. For us another question comes first. How do you know at all that it does anything?
