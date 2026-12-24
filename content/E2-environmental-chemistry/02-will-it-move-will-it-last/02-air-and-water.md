---
title: Air and Water
---

## A table with many names {#sec:mvl-kaw}

Rain falls through dirty air. Which of the gases does it take with it?

You have met the answer twice. In P2 the sea took up carbon dioxide, and the concentration in the water was a constant times the pressure in the air, $[\ce{CO2}] = K_\mathrm{H}\,p$ (@sec:sto-six). In P3 it was the law of William Henry, for the few among many (@law:mix-henry). It says: double the pressure of the gas above the water, and you double what is dissolved in it.

It is the partition coefficient of the last section in other clothes. A pressure is a concentration, times $RT$. For a gas that is thin, $p = c_\mathrm{air}RT$. Put this into $c_\mathrm{water} = K_\mathrm{H}\,p$, and out comes the ratio.

::: law law:mvl-henry (Henry's law as a ratio) {evidence=lab:mvl-henry-ladder lean="none: a law of nature for thin mixtures, and its algebra is one line"}
For a gas that is thin in the air and thin in the water, and that does not react with the water, the ratio of the two concentrations is
$$ K_\mathrm{aw} = \frac{c_\mathrm{air}}{c_\mathrm{water}} = \frac{1}{K_\mathrm{H}\,R\,T}. $$ {#eq:mvl-kaw}
Here $K_\mathrm{H}$ is the concentration in the water divided by the pressure in the air, $R$ is the gas constant and $T$ is the temperature in kelvin.
:::

*A trap, before you open any table.* Some tables divide the concentration by the pressure. Then a large number means "goes into the water". Others divide the pressure by the concentration, and then a large number means "goes into the air". Both write $K_\mathrm{H}$ or $H$, and both are called *the constant of Henry's law*. P3 had the second kind. Rolf Sander, who collected more than 46,000 of these constants, warns that a phrase like "a large Henry's law constant" has no meaning unless the kind is named with it [@sander2023]. So look at the unit. In this volume $K_\mathrm{H}$ has the pressure below the line, and as soon as we can we turn it into $K_\mathrm{aw}$. That one has no unit and only one meaning: *air above water*.

At 25 °C the product $RT$ is $8.314 \times 298.15 = 2479$ J/mol, and a joule is a pascal times a cubic metre. For benzene the collection has $K_\mathrm{H} = 1.8\times 10^{-3}$ mol/(m³ Pa) [@sander2023]. So

$$ K_\mathrm{aw} = \frac{1}{\qty{1.8}{}\times 10^{-3} \times 2479} = \qty{0.22}{}. $$

This is the number of the bottle. *What this means:* a litre of air holds a fifth of what a litre of the water under it holds.

## From oxygen to nitric acid {#sec:mvl-ladder}

::: figure fig:mvl-kaw-ladder {fig=e2-02-kaw-ladder width=1}
The ratio of air and water for 22 substances at 25 °C, on a scale of powers of ten. Each step to the right is ten times as much in the air. Computed with @eq:mvl-kaw from the constants in Sander 2023 [@sander2023], CC BY 4.0.
:::

@fig:mvl-kaw-ladder goes over eight powers of ten. Between oxygen at one end and nitric acid at the other lies a factor of 160 million. No other property that you met so far spreads the molecules so far apart. Draw the smaller one as a line of one millimetre, and the larger one is 160 kilometres long.

Look at who stands where, and use your chemistry.

- *On the right:* oxygen, nitrogen monoxide, methane. They are small, they have no charge anywhere, or nearly none, and they cannot form a hydrogen bond with water. For such a molecule water is a crowd that holds hands with itself.
- *In the middle:* carbon dioxide, benzene, sulfur dioxide. They are at home in both.
- *On the left:* ethanol, ethanoic acid, hydrogen peroxide, nitric acid. They have OH groups. They give hydrogen bonds to water and take them. To get out, a molecule must break several of these bonds at once.

It has little to do with the mass. Nitric acid has 63 grams a mole, and it stays in the water. Mercury has 200 grams a mole, and it stands further to the right than benzene.

*The limit.* The law counts the molecules that stay as they are. Many do not. Nitric acid splits into ions as soon as it is in the water, and an ion has no way back into the air. Then the drop has room for more, and it takes in still more. Ammonia takes a proton and becomes $\ce{NH4+}$, and sulfur dioxide becomes $\ce{HSO3-}$. For these the ladder shows only the *first* step. The water takes up more than the ladder says, never less, and how much more depends on its pH.

## What a cloud can wash out {#sec:mvl-cloud}

A cloud looks like a solid thing. Weigh it, and you find that it is nearly all air. In one cubic metre of a cloud there is about half a millilitre of water, in many small drops. We take 0.5 mL.

::: example ex:mvl-cloud (One cubic metre of a cloud)
There is some benzene in the cloud, and some nitric acid. Which share of each is in the drops?

A guess first: the drops are a two-millionth of the volume. If the ratio were one, they would hold a two-millionth of the gas.

The sum, for benzene: the cubic metre of air holds as much as $0.224 \times 1\ \mathrm{m^3} = 0.224$ m³ of water. The drops are $0.5\times 10^{-6}$ m³. Their share is $0.5\times 10^{-6}/0.224 = 2\times 10^{-6}$, two millionths.

For nitric acid, $K_\mathrm{aw} = 1.9\times 10^{-7}$. The air holds as much as $1.9\times 10^{-7}$ m³ of water. The share of the drops is
$$ \frac{\qty{0.5}{}\times 10^{-6}}{\qty{0.5}{}\times 10^{-6} + \qty{0.19}{}\times 10^{-6}} = \qty{0.72}{}. $$

*What this means:* the cloud has 72 percent of the nitric acid, before a single molecule has split into ions, and with the ions nearly all of it. It leaves the benzene where it is. When the drops fall as rain, the acid is gone from the air and the benzene flies on.
:::

::: figure fig:mvl-cloud {fig=e2-02-cloud-washes-some width=1}
A small piece of a cloud, much too crowded. Nitric acid is found in the drop, and benzene is found in the air. A drawing: the drop is far too large for its air.
:::

Now you can read a line of Chapter 1 again. Water, salt and sulfate leave the air after days, and methane after years (@sec:wdg-five-times). It is this ladder. Where is the border? A cloud with 0.5 mL in a cubic metre takes one half of a gas when $K_\mathrm{aw} = 5\times 10^{-7}$. Of the 22 only hydrogen peroxide and nitric acid reach it. But rain falls again and again, and ions help. So a gas with a ratio of $10^{-5}$ is also washed out, after many rains. A gas with a ratio of 0.1 never is.

## A pond and the whole sky {#sec:mvl-pond-and-sky}

Go back to the ammonia. Its ratio is $6.8\times 10^{-4}$, so a litre of water holds 1500 times as much as a litre of air. "It stays in the water," you say. Does it?

Take a pond that is one metre deep, and above it one kilometre of air that the wind mixes. There is a thousand times more air than water. The air holds as much as $6.8\times 10^{-4} \times 1000 = 0.68$ metres of water. Its share is $0.68/1.68$, and that is 41 percent (@fig:mvl-size-of-the-boxes).

::: figure fig:mvl-size-of-the-boxes {fig=e2-02-size-of-the-boxes width=1}
One ratio, two worlds. Left: a closed jar with as much air as water. Right: a pond one metre deep under one kilometre of air. The dark part is the share of ammonia in the air, computed with $K_\mathrm{aw} = 6.8\times 10^{-4}$. The heights are not to scale.
:::

In the jar less than a thousandth of the ammonia is in the air. Above the pond it is nearly one half. The molecule is the same, and the ratio is the same. What has changed is the *room*. This is the first half of the answer to the penguin: the air is thin, and it is large.

*Cold changes the number.* A molecule must break bonds to get out of the water, and in the cold fewer of them have the energy for it. The collection gives a second number for each substance, which says how fast the constant changes with the temperature. For benzene the ratio falls from 0.22 at 25 °C to 0.076 at 0 °C, to a third. For DDT it falls to a ninth. So the same lake that gives a substance to the air in summer takes it back in winter. Keep this in mind. It is a pump, and it points towards the poles.

::: check chk:mvl-cloud
Two gases escape from a factory (invented). Gas A has $K_\mathrm{aw} = 10$, and gas B has $K_\mathrm{aw} = 10^{-6}$. Neither reacts with water.

1. It rains. Which of the two will you find in the puddles beside the factory?
2. Which one can be found a thousand kilometres away a month later?
3. The factory puts a shower into its chimney, so that the smoke goes through a rain of clean water. Which gas does the shower take out? What has to be done with the water afterwards?
:::
