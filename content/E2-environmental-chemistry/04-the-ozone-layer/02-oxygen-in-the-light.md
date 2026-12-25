---
title: Oxygen in the Light
---

## Four reactions {#sec:ozn-four}

Ozone is made of nothing but oxygen, and the stratosphere has plenty of oxygen. So let us ask the simplest question. Take oxygen and sunlight, and nothing else. How much ozone do you get, and where?

Sydney Chapman asked this in 1930 [@chapman1930]. His answer has four reactions. The first one needs a strong photon, because the bond in $\ce{O2}$ is strong.

::: example ex:ozn-longest-wave (The longest wave that breaks oxygen)
The bond in $\ce{O2}$ needs 498.3 kJ/mol. Which light can break it?

A guess first: visible light does not. The air in a sunny garden stays as it is.

The sum. One mole of photons carries $119{,}627/\lambda$ kJ, with the wavelength $\lambda$ in nanometres (@eq:lin-photon). So the longest wave is
$$ \lambda = \frac{119{,}627}{498.3} = 240\ \text{nm}. $$

*What this means:* only the far end of the ultraviolet splits oxygen. This light never comes to the ground. So ozone is made high up, where that light still is.
:::

A photon shorter than 240 nm hits an oxygen molecule, and two single oxygen atoms fly apart (@fig:ozn-four). This is the *making*. An atom has no partner now, and nearly all it meets is oxygen and nitrogen. When it meets $\ce{O2}$, the two can join to ozone. This is the *building*. The new bond sets energy free, and a third molecule must carry it off, or the pair flies apart again. We write M for this third one. It is any molecule of the air.

$$ \ce{O2 ->[\text{light}] O + O} \qquad (J_1) $$ {#eq:ozn-make}
$$ \ce{O + O2 + M -> O3 + M} \qquad (k_2) $$ {#eq:ozn-build}

Ozone itself is not safe in the light. Its third oxygen hangs on a weak bond of only 107 kJ/mol, less than a quarter of the bond in $\ce{O2}$. Ultraviolet light splits it, and even visible light can. This is the *splitting*. It gives an atom back, which soon builds ozone again. Only when an atom meets an ozone molecule and takes its third oxygen away do both come to an *end*, as $\ce{O2}$.

$$ \ce{O3 ->[\text{light}] O2 + O} \qquad (J_3) $$ {#eq:ozn-split}
$$ \ce{O + O3 -> 2 O2} \qquad (k_4) $$ {#eq:ozn-end}

::: figure fig:ozn-four {fig=e2-04-four-reactions width=1}
The four reactions with models: making, building, splitting, end. A wavy arrow is a photon. M is any molecule of the air; it carries energy away and stays what it is. A drawing.
:::

These four are **Chapman's reactions**. The letters behind them say how fast they go. $k_2$ and $k_4$ are rate constants as you know them. A $J$ is the same thing for a photon: the part of the molecules that light splits in each second. It depends on the light, so it is different at each height and at each hour.

::: figure fig:ozn-model {fig=e2-04-ozone-model width=1 interactive=ozone-model}
Ozone beside oxygen, to the same scale. The ozone molecule is bent, with an angle of 117° at the middle atom. Its two bonds are alike, 128 pm long, a little longer than the 121 pm in oxygen. Measured lengths and angle.
:::

## A wide door and two narrow ones {#sec:ozn-doors}

Look at the four reactions as at the tubs of Chapter 1. This time there are two rooms, one for the single atoms O and one for ozone. Between them is a wide door, and all day long there is a crowd in it. From the outside a narrow door leads in, and another narrow door leads out (@fig:ozn-doors).

::: figure fig:ozn-doors {fig=e2-04-fast-pair-slow-pair width=1}
Two rooms and three doors at 30 km. Building and splitting go to and fro all the time. Making and the end are rare. The times are means over a whole day at the equator, computed from the rate constants and the light. The widths of the doors are not to scale.
:::

How wide is the wide door? At a height of 30 km over the equator an ozone molecule is split after 78 minutes, as a mean over day and night. The atom needs only 0.03 seconds to find a new $\ce{O2}$. So an ozone molecule falls apart and is built again many times a day, and nothing comes of it.

And the narrow ones? An $\ce{O2}$ molecule at this height waits 8700 years until a photon splits it. An ozone molecule waits for 290 days until an atom comes and takes its third oxygen.

Something does come of the traffic in the wide door, though. Each time ozone is split, light has gone. Each time it is built again, the third molecule M leaves faster than it came. Add up @eq:ozn-build and @eq:ozn-split, and no substance has changed. *Light went in, and warmth came out.* This is the stove of the stratosphere. It is why it gets warmer the higher you climb (@sec:atm-turns-over).

## The law of the four {#sec:ozn-ratio}

Two doors, two balances. That is enough for a law.

::: derivation der:ozn-chapman-ratio (From two balances to one ratio) {lean="none: two steady states and one division, with the steps in the text"}
1. *The wide door is balanced.* As much ozone is split as is built:
$$ J_3[\mathrm{O_3}] = k_2[\mathrm{O}][\mathrm{O_2}][\mathrm{M}]. $$ {#eq:ozn-fast}
2. *The narrow doors are balanced too.* Each making brings two pieces in, and each end takes two pieces out. Here a piece is an O or an $\ce{O3}$. So
$$ 2J_1[\mathrm{O_2}] = 2k_4[\mathrm{O}][\mathrm{O_3}]. $$ {#eq:ozn-slow}
3. The first line gives the atoms: $[\mathrm{O}] = J_3[\mathrm{O_3}]/(k_2[\mathrm{O_2}][\mathrm{M}])$.
4. Put this into the second line. Then $J_1[\mathrm{O_2}] = k_4J_3[\mathrm{O_3}]^2/(k_2[\mathrm{O_2}][\mathrm{M}])$. Ozone stands there squared, so a root comes out at the end.
:::

::: law law:ozn-chapman-ratio (The ratio of Chapman) {evidence=xp:ozn-tropics lean="none: it rests on four reactions and two steady states; the way to it is @der:ozn-chapman-ratio"}
In air that has only the four reactions of oxygen, and where making and end are in balance,
$$ \frac{[\mathrm{O_3}]}{[\mathrm{O_2}]} = \sqrt{\frac{J_1\,k_2\,[\mathrm{M}]}{J_3\,k_4}}. $$ {#eq:ozn-ratio}
:::

Read it as a story. What makes ozone stands above the line: the light that splits $\ce{O2}$, and the air that lets the atoms build. What ends it stands below. And the root tells you that ozone is stubborn. Four times as much making gives only twice as much ozone, because more ozone also meets more atoms.

## Why there is a hill {#sec:ozn-hill}

Now walk up through the air with this formula in your hand. Two things change, and they change in opposite ways (@fig:ozn-two-hands).

*The light comes from above.* At the top there is plenty of the hard light that splits $\ce{O2}$. On the way down oxygen and ozone take it. Between 40 km and 16 km, $J_1$ falls to about one part in 75,000.

*The air comes from below.* Each kilometre down there is more $\ce{O2}$, and more M. High up there is light and nothing to split. Low down there is plenty to split and no light. Somewhere between them the two help each other best.

::: figure fig:ozn-two-hands {fig=e2-04-two-hands-of-height width=1}
Two hands. Each curve is drawn as a share of its own largest value. The hand of the light, $\sqrt{J_1/J_3}$, gets weaker downwards. The hand of the air, $[\mathrm{O_2}]\sqrt{k_2[\mathrm{M}]/k_4}$, gets stronger downwards. The product is ozone, and it has a hill at 24 km. Computed with the four reactions over the equator.
:::

::: example ex:ozn-chapman (A layer from four numbers)
How much ozone do the four reactions give at 24 km over the equator? And at which height is the most?

What you need stands in the table. The constants $k_2$ and $k_4$ are measured in the laboratory, and they change with the temperature of each height [@demore1997]. The values of $J$ are our own calculation, a mean over day and night. We let the sunlight of space [@wmo1985] come down through the air slice by slice, and took away what oxygen and ozone take.

| Height | [M], in 1 cm³ | $J_1$, 1/s | $J_3$, 1/s | $[\mathrm{O_3}]$, in 1 cm³ |
| ---: | ---: | ---: | ---: | ---: |
| 40 km | $0.83\times 10^{17}$ | $8.8\times 10^{-11}$ | $5.3\times 10^{-4}$ | $1.3\times 10^{12}$ |
| 36 km | $1.5\times 10^{17}$ | $3.4\times 10^{-11}$ | $3.2\times 10^{-4}$ | $3.3\times 10^{12}$ |
| 32 km | $2.8\times 10^{17}$ | $8.4\times 10^{-12}$ | $2.3\times 10^{-4}$ | $6.4\times 10^{12}$ |
| 28 km | $5.2\times 10^{17}$ | $1.5\times 10^{-12}$ | $2.0\times 10^{-4}$ | $8.1\times 10^{12}$ |
| 24 km | $9.8\times 10^{17}$ | $2.0\times 10^{-13}$ | $1.8\times 10^{-4}$ | ? |
| 20 km | $18\times 10^{17}$ | $2.0\times 10^{-14}$ | $1.7\times 10^{-4}$ | $8.2\times 10^{12}$ |
| 16 km | $35\times 10^{17}$ | $1.2\times 10^{-15}$ | $1.7\times 10^{-4}$ | $5.2\times 10^{12}$ |

At 24 km the constants are $k_2 = 1.22\times 10^{-33}$ and $k_4 = 7.0\times 10^{-16}$, in cubic centimetres, molecules and seconds.

The sum. The ratio is
$$ \sqrt{\frac{2.03\times 10^{-13}\times 1.22\times 10^{-33}\times 9.76\times 10^{17}}{1.83\times 10^{-4}\times 7.03\times 10^{-16}}} = 4.3\times 10^{-5}. $$
Oxygen is 0.2095 of the air, so $[\mathrm{O_2}] = 2.04\times 10^{17}$. Ozone is $4.3\times 10^{-5}$ of this, or $8.8\times 10^{12}$ in a cubic centimetre.

*What this means:* four reactions, each measured in a glass vessel or with a lamp, give a layer in the sky. It has one hill, between 20 and 28 km (@fig:ozn-layer). Nobody put the height in.
:::

::: figure fig:ozn-layer {fig=e2-04-layer-from-four-numbers width=1}
The layer of the four reactions over the equator. The crosses are the heights of @ex:ozn-chapman, and the line is the same calculation for all heights. The sum of the curve is 656 DU. Computed.
:::

Does this hill sit still? You can move it in @fig:ozn-slide. With more hard light from the sun it goes up, because the light gets less far down before the greater amount of ozone takes it. When the sun stands low, its light has a long way through the air, and the hill goes up as well. It also gets smaller.

::: figure fig:ozn-slide {fig=e2-04-sun-stronger-air-thinner width=1 interactive=sun-stronger}
The hill of the four reactions for a strong and a weak sun. On the web you set the hard light, below 242 nm, and the height of the sun. Computed with Chapman's four reactions and nothing else, so the real layer can answer in another way.
:::

## The right place and twice too much {#sec:ozn-twice}

A law on paper needs a test in the sky.

::: experiment xp:ozn-tropics (The four reactions against the sky)
Balloons and satellites have measured where the ozone is over the tropics. The hill is at 26 km [@match2025]. Our four reactions put it at 24 km. That is a fine result for them.

And the amount? NASA measures 257 DU between 10° south and 10° north [@nasaozonewatch2026]. Our column over the equator is 656 DU at the time when day and night are equally long, and 616 DU as a mean over the year. The calculation is *more than twice too large*. At 60° from the equator it is the other way round. There the four reactions give 276 DU, and about 340 to 380 are measured (@fig:ozn-twice).
:::

::: figure fig:ozn-twice {fig=e2-04-twice-too-much width=1}
The ozone column from the equator to the north. The line is computed with the four reactions, as a mean over the year. The bars are measured means of whole belts in 2024 [@nasaozonewatch2026]. Too much in the tropics, too little near the pole: two things are missing in the calculation.
:::

A wrong answer is worth something if you look at *how* it is wrong. Here it is wrong in two ways, so two things are missing.

- *The wind.* Most ozone is made over the tropics, and slow winds of the stratosphere carry it towards the poles, where it piles up in winter and spring. The four reactions know no wind.
- *Another end.* Winds only move ozone about. If you add up the whole earth, there is still far too much. Something must destroy ozone faster than @eq:ozn-end does. It took decades to find out what.

One more warning, because this chapter should not be better than the science. Even the right place is partly luck. In 2025 three scientists took the model apart. When they put the *measured* ozone into the light, the same formula set the hill at 15 km. So in our calculation two errors hide each other: too much ozone, and too much shade from it. The missing ends change more than the amount, too. With them, more ultraviolet light from the sun moves the hill *down* and not up [@match2025]. So use @fig:ozn-slide to understand four reactions, and not to forecast the sky.

::: check chk:ozn-hill
@fig:ozn-check-hill shows two layers. Both were computed with the four reactions, for the same air. In one of them the sun sends only a quarter of the hard light below 242 nm.

1. Which curve is the one with less light? Give two signs.
2. Four times less light, and yet not four times less ozone. Which sign in @eq:ozn-ratio says so?
3. At 45 km an atom needs longer to find $\ce{O2}$ than at 25 km. Which of the two rooms in @fig:ozn-doors gets fuller for this reason?
:::

::: figure fig:ozn-check-hill {fig=e2-04-check-hill width=1}
For @chk:ozn-hill. Two layers over the equator, computed with the four reactions.
:::
