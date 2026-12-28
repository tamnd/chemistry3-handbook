---
title: Counting the Free Water
---

## Ask the air above the food {#sec:jam-ask-the-air}

Put a food into a small box, close the lid and wait. Water leaves the food and goes into the air of the box. Some of it comes back. After a time as much comes back as leaves, and the vapour in the air has a steady pressure $p$. Now do the same with pure water at the same temperature. It gives the pressure $p_0$.

::: figure fig:jam-air-above {fig=e3-01-air-above width=1}
Two closed boxes at 25 °C. Above pure water the vapour has a pressure of 3.17 kPa [@nistwatervapour2026]. Above the jam it is lower. The value for the jam is computed in @ex:jam-the-jar. A drawing.
:::

If the water of the food left as easily as pure water, the two pressures would be equal. The harder it leaves, the smaller $p$ is. So the quotient is the number that we want (@fig:jam-air-above).

::: definition def:jam-water-activity (Water activity) {lean="none: a definition"}
The **water activity** $a_\mathrm{w}$ of a food is the pressure of the water vapour that is at equilibrium with the food, divided by the pressure over pure water at the same temperature:
$$ a_\mathrm{w} = \frac{p}{p_0}. $$ {#eq:jam-activity}
It has no unit. Pure water has 1, and a thing that gives no water away has 0.
:::

You know this number already, by another name. The weather report says "relative humidity 60 percent" when the vapour in the air has 60 percent of the pressure over pure water. A food with $a_\mathrm{w} = 0.60$ is in balance with such air. In damper air it takes up water, and in drier air it gives water away. This is also how one measures it: a sample lies in a small closed box, and an instrument reads the humidity above it. The temperature must hold still. If the instrument is wrong by 0.1 °C, the activity can be wrong by 0.005 [@fdawater1984].

In P3 the activity stood for the true share of a substance in a mixture (@def:mix-activity). It is the same thing here, only with a w. People often call it "free water", as if some molecules were free and others were tied. We use the words once, for they are easy to keep in mind, and then we warn you. No molecule in a syrup is tied for good. Each one changes its place again and again, and the pressure is a mean over all of them. What makes the activity fall in detail is still discussed among people who study it [@zuorro2021].

## Fewer can leave {#sec:jam-fewer-can-leave}

Why does sugar lower the pressure? Look at the surface in @fig:jam-fewer. In pure water each place at the surface is taken by water. In the syrup some places are taken by sugar, and sugar does not fly off. So fewer molecules of water leave in a second. In the air the pressure falls until the return is as small as the way out.

::: figure fig:jam-fewer {fig=e3-01-fewer-leave width=1}
The surface of pure water and of a syrup. In both, one half of the water at the surface leaves. In the syrup there is less of it at the surface. A drawing, with invented numbers.
:::

If this were all, the activity would be the share of the water among all dissolved and liquid molecules, its mole fraction:

$$ a_\mathrm{w} \approx x_\mathrm{w} = \frac{n_\mathrm{w}}{n_\mathrm{w} + n_\mathrm{s}}. $$ {#eq:jam-raoult}

This is Raoult's law (@law:mix-raoult). Read it once more, for it says something strange. It counts *molecules* and not grams. A large molecule lowers the activity as much as a small one. So 10 g of glucose do more than 10 g of sucrose, because they are nearly twice as many molecules. And 10 g of table salt do still more, because each unit of it falls into two ions. Starch does almost nothing. A spoon of it holds many grams and hardly any molecules.

## The correction for sugar {#sec:jam-correction}

Raoult's law is for ideal mixtures, in which a molecule of water does not notice whether its neighbour is water or sugar. Water does notice. A sugar has many OH groups, and each of them can hold a molecule of water by a hydrogen bond. So the water leaves less easily than the count says. How much less was measured for many sugars, and one short formula fits the measurements well.

::: law law:jam-norrish (The equation of Norrish) {lean="none: a fitted rule"}
In a solution of one sugar in water, the water activity is
$$ a_\mathrm{w} = x_\mathrm{w}\,\mathrm{e}^{-k_\mathrm{N}(1 - x_\mathrm{w})^2}. $$ {#eq:jam-norrish}
The constant $k_\mathrm{N}$ is fitted to measurements. It is 6.78 for sucrose, 2.92 for glucose and 2.35 for fructose [@zuorro2021].
:::

It is a rule from a fit and no law of nature. For sucrose it was tested up to about 60 percent of sugar by mass [@zuorro2021]. Beyond that you use it at your own risk. Look at its shape, and it tells you why it works. With no sugar the power is zero, and $a_\mathrm{w} = 1$. With a little sugar $(1 - x_\mathrm{w})^2$ is tiny, and Raoult is right. Only in a thick syrup does the correction count (@fig:jam-raoult-norrish).

::: figure fig:jam-raoult-norrish {fig=e3-01-raoult-norrish width=1}
The water activity of a solution of sucrose. The broken line is Raoult's law, and the full curve is the equation of Norrish. Both dots belong to a syrup with 65 percent of sucrose by mass. Computed, with the constant of [@zuorro2021].
:::

::: example ex:jam-the-jar (The label of a jar of jam)
A jam has 65 g of sucrose and 35 g of water. We leave out the fruit. What is its water activity?

A guess first: only one third of it is water, so about 0.35? This is the guess of somebody who counts grams. Count molecules.

The sum: water gives $35/18.015 = 1.943$ mol, and sucrose gives $65/342.3 = 0.190$ mol. So
$$ x_\mathrm{w} = \frac{\qty{1.943}{}}{\qty{1.943}{} + \qty{0.190}{}} = \qty{0.911}{}. $$
There are ten molecules of water for each one of sugar. Now the correction:
$$ a_\mathrm{w} = \qty{0.911}{}\,\mathrm{e}^{-\qty{6.78}{} \times \qty{0.089}{}^2} = \qty{0.863}{}. $$

*What this means:* two thirds of the jar are sugar, and still the water leaves with 86 percent of the ease of pure water. Above this jam the vapour has $0.863 \times 3.17 = 2.74$ kPa. The simple formula was too high by 0.05. The jam is a little thicker than the range of the fit, so the last digit is not certain.
:::

Real jam is cooked with acid fruit, and the acid splits a part of the sucrose into glucose and fructose. Say that one half is split. Each split takes one molecule of water and makes two sugars out of one. Now there are 0.285 mol of sugars and 1.848 mol of water, and $x_\mathrm{w}$ falls to 0.866 before any correction. The grams did not change. There are only more molecules, and so the water leaves less easily. The bees know this trick, too: honey is nearly all glucose and fructose, and hardly any sucrose.

::: example ex:jam-salt (Water that is full of salt)
100 g of water at 25 °C dissolve 35.9 g of table salt and no more. What is the activity over such water?

A guess first: salt is lighter than sugar and falls into two ions. So it should beat the jam, with half the mass.

The sum: water gives 5.551 mol. Salt gives $35.9/58.44 = 0.614$ mol, and so 1.229 mol of ions. Then
$$ x_\mathrm{w} = \frac{\qty{5.551}{}}{\qty{5.551}{} + \qty{1.229}{}} = \qty{0.819}{}. $$
The published value is 0.753 [@kashiwakura2024].

*What this means:* again the bare count is too high, this time by 0.07. Ions hold the water around them, and they hold it firmly. The measured number is worth a place in your head. Whatever you do with table salt and water, you cannot get below 0.75. The salt that you add after this point lies on the ground.
:::

## Foods on one line {#sec:jam-scale}

Now the row from the first page can be drawn (@fig:jam-scale).

::: figure fig:jam-scale {fig=e3-01-scale width=1}
Foods on the scale of water activity, from 0.5 to 1. Published values [@fdawater1984; @polatidou2025; @kashiwakura2024], and the jam of @ex:jam-the-jar. Breakfast flakes are no longer crisp from about 0.65 on [@wikipediawateractivity2026].
:::

Most fresh foods are crowded at the right end, above 0.95 [@fdawater1984]. A cucumber is there, close to tap water. Then comes the wet heap of salt with 0.75, and honey with 0.53 to 0.60. Crisp things are near honey or below. So the row is: tap water, cucumber, wet salt, and then honey and the biscuit, which may change places. Did you put the wet salt near the tap water, because it is wet? Many people would. It is wet, and its water does not leave easily.

Look at the numbers and not only at the order. The scale from 1 down to 0.86 needed a jar with two thirds of sugar. The first steps on this line are the dearest.

::: check chk:jam-scale
@fig:jam-check-scale shows the scale with three marks.

1. One of the marks is for salami, one for liver sausage and one for a honey. Which is which?
2. Which of them loses water in a room with 70 percent humidity? Which takes water up?
3. The three lie together in a closed box. What happens to the honey?
:::

::: figure fig:jam-check-scale {fig=e3-01-check-scale width=1}
For @chk:jam-scale. Three foods without their names.
:::

::: figure fig:jam-three-views {fig=e3-01-three-views width=1}
One syrup in three ways: what you see, what the particles do, and what the symbols say. The number is that of @ex:jam-the-jar.
:::

@fig:jam-three-views puts the section into one picture. You see a jar that looks calm. Inside, water leaves and comes back at each moment, and sugar never leaves. And the symbols say it with one quotient of two pressures.
