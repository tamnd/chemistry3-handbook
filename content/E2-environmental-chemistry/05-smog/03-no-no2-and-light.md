---
title: NO, NO₂ and Light
---

## The brown gas breaks {#sec:smg-breaks}

Ozone near the ground: how can that be? In Chapter 4 oxygen had to be split first, and that needs light of 240 nm. Such light never gets down to us.

But an oxygen atom can come from somewhere else. Nitrogen dioxide has two of them, and it holds the second one badly. To take it off costs 306 kJ/mol, and a photon of 391 nm carries that much (@law:lin-photon). This is the violet edge of visible light. There is plenty of it on every sunny street. That $\ce{NO2}$ takes violet and blue light also tells you why it looks brown.

What happens then goes fast. The free atom meets oxygen and joins it. You know this step from the stratosphere, and there is ozone (@fig:smg-breaks):

$$ \ce{NO2 ->[\text{light}] NO + O} \qquad (J) $$ {#eq:smg-split}
$$ \ce{O + O2 + M -> O3 + M} $$ {#eq:smg-build}

::: figure fig:smg-breaks {fig=e2-05-no2-breaks width=1}
A photon of violet light splits nitrogen dioxide into NO and an oxygen atom. The atom meets an oxygen molecule, and they join to ozone. M is any molecule of the air that carries the energy away. A drawing with models.
:::

So here is the source. Is this the whole answer? No. Now two are there that do not go together. NO and ozone react with each other, in the dark as well as in the light:

$$ \ce{NO + O3 -> NO2 + O2} \qquad (k) $$ {#eq:smg-eat}

Add up the three. $\ce{NO2}$ is used and made. The atom O is made and used, and so are ozone and NO. Everything cancels. The three run in a ring all day long, and at the end nothing has changed but the light, which became warmth (@fig:smg-loop).

::: figure fig:smg-loop {fig=e2-05-closed-loop width=1}
The closed loop. Light takes an oxygen atom from $\ce{NO2}$ and hands it to $\ce{O2}$. Ozone hands it back to NO. In the sum nothing is made and nothing is lost. A drawing.
:::

## How much ozone the ring holds {#sec:smg-steady}

A ring that gives nothing can still *hold* something. A juggler makes no balls, and yet there is always one in the air. How much ozone is in the air while the three go round?

::: derivation der:smg-steady-ozone (The balance of the loop) {lean="none: one steady state and one division, with the steps in the text"}
1. Each split of $\ce{NO2}$ makes one ozone. This is so because the atom O finds an $\ce{O2}$ at once. In each second $J[\mathrm{NO_2}]$ ozone molecules are made in a cubic centimetre.
2. Each meeting of NO and ozone takes one away. In each second these are $k[\mathrm{NO}][\mathrm{O_3}]$.
3. In the steady state both are equal: $J[\mathrm{NO_2}] = k[\mathrm{NO}][\mathrm{O_3}]$.
4. Divide by $k[\mathrm{NO}]$.
:::

::: law law:smg-steady-ozone (The ozone of the loop) {evidence=xp:smg-hours lean="none: it rests on three reactions and a steady state; the way to it is @der:smg-steady-ozone"}
In daylight, where only the three reactions of the loop run,
$$ [\mathrm{O_3}] = \frac{J\,[\mathrm{NO_2}]}{k\,[\mathrm{NO}]}. $$ {#eq:smg-steady}
:::

More light, more ozone. More $\ce{NO2}$, more ozone. More NO, *less* ozone. And only the *ratio* of the two nitrogen gases counts, not how much there is of them. Clean air and dirty air with the same ratio have the same ozone.

This balance is fast. With a high sun an $\ce{NO2}$ molecule lives two minutes until a photon splits it. So the ring finds its balance within minutes, also when a cloud passes.

::: example ex:smg-steady (Ozone from a ratio)
On a sunny day light splits a part $J = 8\times 10^{-3}$ of the $\ce{NO2}$ in each second. Such values have been measured at noon [@trebs2009]. The rate constant at 25 °C is $k = 1.8\times 10^{-14}$ cm³ per molecule and second [@atkinson2004]. How much ozone is there when NO and $\ce{NO2}$ are equal? And when there is three times as much $\ce{NO2}$ as NO?

A guess first: Is it nearer to 1 ppb or to 1000?

The sum. For a ratio of 1
$$ [\mathrm{O_3}] = \frac{8\times 10^{-3}}{1.8\times 10^{-14}} = 4.4\times 10^{11}\ \text{molecules in 1 cm}^3. $$
At 25 °C and 1 atm there are $2.46\times 10^{19}$ molecules of air in this volume. So the share is $1.8\times 10^{-8}$, or 18 ppb. With a ratio of 3 it is three times as much, 54 ppb.

*What this means:* a number from a laboratory and a number from a light meter give the ozone of a street. And they give the right size: a few tens of ppb, not one and not a thousand.
:::

::: experiment xp:smg-hours (The formula against a street)
Does it hold outdoors? The station in Los Angeles measures all three gases. So we can compute the ozone from NO and $\ce{NO2}$ and compare it with the ozone that is there. For $J$ we take values that were computed for a free sky, at the height of the sun in the middle of July [@koepke2010]. The numbers are the means of June to August 2024.

| Hour | $\ce{NO2}$ over NO | $J$, 1/s | Ozone computed, ppb | Ozone measured, ppb |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 1.7 | 0.0051 | 20 | 18 |
| 8 | 1.9 | 0.0066 | 29 | 25 |
| 9 | 2.6 | 0.0075 | 43 | 34 |
| 10 | 3.7 | 0.0081 | 67 | 46 |
| 12 | 5.3 | 0.0083 | 100 | 58 |

In the morning the formula is a little too high. At noon it gives 1.7 times what is there (@fig:smg-ratio).
:::

::: figure fig:smg-ratio {fig=e2-05-ozone-against-ratio width=1}
Ozone against the ratio of $\ce{NO2}$ to NO. The lines are the loop, for a high sun and for a sun 30° high. The dots are the hours from 7 to 13 in Los Angeles, means of June to August 2024. In the morning the dots lie near the line, and at noon below it. Measured [@epaairdata2026]; the lines are computed.
:::

Such a miss is a gift, as in Chapter 4. A part of it is our own fault. We divided means by means, and the light between houses is weaker than under a free sky [@koepke2010]. But look at the direction. At noon there is far more $\ce{NO2}$ than this ozone can explain. *Somebody else is turning NO into $\ce{NO2}$, and he does not use ozone for it.*

## What the ring cannot do {#sec:smg-sum}

There is a second way to see that a helper is missing. Look at the ring and count a sum: ozone and $\ce{NO2}$ together.

When light splits an $\ce{NO2}$, one ozone comes. When NO meets ozone, one $\ce{NO2}$ comes. So the ring can move an oxygen atom from one account to the other, and the *sum of both accounts stays the same*. Fresh NO only makes the ozone hide. If 30 ppb of it come into air with 40 ppb of ozone, in the sunlight of @ex:smg-steady, the ozone falls to 23 ppb. The missing 17 are in $\ce{NO2}$.

Now add up the two in Los Angeles. At 5 in the morning ozone and $\ce{NO2}$ together are 27 ppb. At 13 h they are 66. A part of this comes from above, because in the morning the lid lifts, and air from higher up is mixed in. This air still has ozone from the day before. The rest was made in the street air. The ring cannot do that.

## The fumes open the ring {#sec:smg-fumes}

The helper is the fumes. Petrol that evaporates, paint, a tank that is being filled, and an exhaust that did not burn everything: they all give off hydrocarbons. Trees do too.

You know who attacks a hydrocarbon in the air. It is OH, the radical of Chapter 3 (@sec:atm-one-missing). Take carbon monoxide as the smallest example, because its equations are short. It also comes from the exhaust, and it is a poisonous gas without colour and smell [@epaco2026].

::: derivation der:smg-fumes (One fume, one ozone) {lean="none: four reactions are added up, with the steps in the text"}
Write the steps below each other and cross out what stands on both sides.
$$ \ce{CO + ^{.}OH + O2 -> CO2 + HO2^{.}} $$
$$ \ce{HO2^{.} + NO -> ^{.}OH + NO2} $$
$$ \ce{NO2 ->[\text{light}] NO + O} $$
$$ \ce{O + O2 -> O3} $$

1. OH goes in at the first step and comes back in the second.
2. NO goes in at the second step and comes back in the third.
3. $\ce{HO2}$, $\ce{NO2}$ and O are made and used.
4. What is left is
$$ \ce{CO + 2 O2 ->[\text{light}] CO2 + O3}. $$ {#eq:smg-net}
:::

The second line is the whole secret. *The radical $\ce{HO2}$ gives NO its oxygen atom, and no ozone is used up for it.* Now $\ce{NO2}$ comes back for free, light splits it again, and each time one ozone is left over (@fig:smg-fumes). A hydrocarbon does the same with a chain of its own, and one molecule of it can pay for several ozone molecules. Those chains are the subject of volume E5.

::: figure fig:smg-fumes {fig=e2-05-loop-with-fumes width=1}
The same ring with a second way from NO to $\ce{NO2}$. The fumes and OH make a radical, and this gives NO an oxygen atom. The way over ozone is no longer needed, so ozone piles up. A drawing.
:::

Do you see the joke? NO and OH come out as they went in. They are catalysts. You met both in Chapter 4, where they *destroy* ozone. The same molecule builds ozone in the street and takes it away at 30 km. What changes is the company. Up there are free oxygen atoms and hard light. Down here are fumes. A molecule is not good or bad. It has neighbours.

::: figure fig:smg-three-views {fig=e2-05-three-views-brown-air width=1}
Three views of brown air. What you see: a haze over the city that has a brown edge. What is there: $\ce{NO2}$ among a hundred million other molecules, and a photon on its way. What we write: three reactions and one that opens the ring. A drawing.
:::

## Fewer lorries, more ozone? {#sec:smg-sunday}

Now you can answer the question of the beginning. On Sunday there are fewer lorries. So there is less NO. The ring says: less NO, *more* ozone. The fumes say: less nitrogen, so fewer rounds, *less* ozone. Which one wins?

You can look. We took the thirteen Sundays of June to August 2024 and compared them with the days from Tuesday to Friday (@fig:smg-sunday).

| Ozone, ppb | Los Angeles, 6 to 10 h | Los Angeles, 13 h | Riverside, 13 h |
| --- | ---: | ---: | ---: |
| Tuesday to Friday | 19.3 ± 0.9 | 59.8 ± 1.2 | 90.0 ± 2.3 |
| Sunday | 28.4 ± 1.2 | 59.8 ± 2.7 | 71.4 ± 3.7 |

The number behind ± is the standard error of the mean: it says how far the mean may move because the days differ from each other.

::: figure fig:smg-sunday {fig=e2-05-sunday width=1}
Working days and Sundays. Left, the morning in Los Angeles: ozone and $\ce{NO2}$ change places, and their sum hardly moves (the parts are rounded). Right, ozone over the day in Los Angeles and in Riverside. Means of June to August 2024, measured [@epaairdata2026].
:::

*In the morning, in the city, there is more ozone on Sunday,* by half. Look what the sum does. We took only the hours in which both gases have a number. Ozone and $\ce{NO2}$ together are 37.7 ± 0.8 ppb on a working day and 39.0 ± 1.4 ppb on Sunday. So there is no sign that more ozone was made. On working days it hides in $\ce{NO2}$, and on Sunday it comes out.

*At noon, in the city, it is the same.* The two effects cancel.

*In Riverside there is less on Sunday,* by a fifth. This town lies 75 km further inland. On a summer day the wind blows from the sea towards it. The air of the big city needs hours for this way, and all these hours the sun shines on it. The fresh NO is long used up. What counts now is how many rounds the ring can make, and that needs nitrogen.

::: figure fig:smg-suburb {fig=e2-05-ozone-in-the-suburb width=1}
The way of the air on a July day. Over the city fresh NO keeps the ozone down. Behind it, in the wind, the ozone goes on growing. The two numbers are measured, the means at 13 h in July 2024 [@epaairdata2026]. The land between them is drawn and not to scale.
:::

So the honest answer to "Is there more ozone on Sunday?" is a question back: *where, and when?* And one more: in which year? In 808 stations in cities ozone was 12 percent higher at the weekend, from 2005 to 2014 [@sicard2020]. In the United States the worst days of a weekend had at least 5 percent more ozone than those of the week at about 35 percent of the stations, in the years 1997 to 1999. In 2008 to 2010 it was less than 5 percent of the stations [@wolff2013]. In these years the cars gave off less NO, so there was less of it to hide the ozone. When the hiding stops, the ozone itself gets visible. So the ozone of a city can *rise* for a while when its air gets better.

::: check chk:smg-loop
@fig:smg-check-loop shows NO, $\ce{NO2}$ and ozone at one place, at two moments: noon and one hour after sunset.

1. Which of the two is noon? Give two signs.
2. What is $J$ after sunset? What does @eq:smg-steady say then, and why must you not use it?
3. In the evening somebody starts twenty motors near by. Which gas goes down, and which goes up?
:::

::: figure fig:smg-check-loop {fig=e2-05-check-loop width=1}
For @chk:smg-loop. The three gases at two moments. Invented values.
:::
