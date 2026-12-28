---
title: Watts for Each Square Metre
---

## A push, in watts {#sec:ghg-forcing}

You add CO₂ to the air. Before anything else has had time to change, less light leaves the planet, because the last layers have moved up. Now 240 W/m² come in and a little less goes out. This little is what we want to know. It is the push that a gas gives, before the ground has answered.

::: definition def:ghg-forcing (Radiative forcing) {lean="none: a name for a difference"}
The **radiative forcing** $\Delta F$ of a change is the difference that it makes between the light that comes in and the light that goes out, in W/m², as a mean over the earth and *before the temperature at the ground has changed*. When $\Delta F$ is larger than zero, the earth takes in more than it sends, and it gets warmer. In this chapter the year 1750 is the starting point.
:::

The papers know several sorts of forcing. They differ in what may already have answered: the stratosphere, or the clouds as well. The numbers in the table of @sec:ghg-others let all of that answer except the ground. For CO₂ the sorts differ by some percent, and we do not follow them further.

How does one get the number? Nobody can switch the CO₂ of the earth on and off. One takes the lines of the molecule, which were measured in the laboratory, and the measured air, layer by layer. Then a program does for some hundred thousand beats what our small model did for a few. So a forcing is *calculated*, from things that were measured. The result of such programs can be written in one line [@myhre1998; @noaaaggi2026].

::: law law:ghg-log (The logarithm of the forcing) {evidence=lab:ghg-ice-and-forcing lean="none: a fit to long calculations, and no exact law"}
When the CO₂ of the air goes from $C_0$ to $C$, the forcing is about
$$ \Delta F = \qty{5.35}{}\ \mathrm{W/m^2} \times \ln\frac{C}{C_0} . $$ {#eq:ghg-log}
It holds for amounts not far from ours, between a half and some doublings of 280 ppm.
:::

You know already why there is a logarithm in it. Each equal *factor* makes the band wider by an equal strip (@der:ghg-doubling-strip).

::: figure fig:ghg-three-views {fig=e2-06-three-views-warm-air width=1}
One thing in three views. What an instrument sees: the bite in the light of the earth, measured from space [@hanel1971]. What the molecules do: a CO₂ takes a photon of the ground and bends. What we write: the line of the forcing.
:::

@fig:ghg-three-views puts the three sections beside each other: what is seen from space, what the molecule does, and what one writes down.

::: example ex:ghg-forcing (The push of the new CO₂)
Around 1750 the air had 278 ppm, and in 2025 it had 425.6 ppm [@noaaaggi2026]. How large is the forcing?

A guess first. The air got 53 percent more of a gas that matters. Of the 240 W/m² perhaps a tenth?

The sum.
$$ \Delta F = \qty{5.35}{} \times \ln\frac{\qty{425.6}{}}{278} = \qty{5.35}{} \times \qty{0.426}{} = \qty{2.28}{}\ \mathrm{W/m^2}. $$
The NOAA index uses a newer and longer formula and gets 2.37 for the same year [@noaaaggi2026].

*What this means:* it is one percent of the light that goes through the account. That seems little. But it works day and night on each square metre. Over a room of 20 m² it is a lamp of 46 W that somebody forgot to switch off, on the whole earth, for as long as the gas stays.
:::

## Equal factors, equal steps {#sec:ghg-equal-factors}

In your prediction you had to say what the next 140 ppm would do.

::: example ex:ghg-doubling (The first 140 and the next 140)
How large is the forcing from 280 to 420 ppm, from 420 to 560, and for a doubling?

A guess first. You made it at the beginning of the chapter.

The sum. From 280 to 420 the factor is 1.5, and from 420 to 560 it is 1.333. So
$$ \qty{5.35}{} \ln \qty{1.5}{} = \qty{2.17}{} \qquad\text{and}\qquad \qty{5.35}{} \ln \qty{1.333}{} = \qty{1.54}{}\ \mathrm{W/m^2}. $$
The two together are $5.35 \ln 2 = 3.71$ W/m², a doubling.

*What this means:* the next 140 ppm push less than the first, but still 71 percent as much. "Less" does not mean "nothing". To get a push of 2.17 once more, the CO₂ must again grow by a half, from 420 to 630 ppm.
:::

::: figure fig:ghg-log-curve {fig=e2-06-log-curve width=1}
The forcing of CO₂ against the year 1750, from @eq:ghg-log with 280 ppm at the start. Each step on the right side is as high as the one before, and each step below is twice as wide. The dot is the air of 2025. Calculated.
:::

One can read @fig:ghg-log-curve in two ways, and in quarrels people read it in one way only. The curve gets flatter: each further ppm does a little less than the last. That is true. But we do not add equal *steps* of gas. For sixty years the yearly step itself has grown (@sec:ghg-mountain). And the curve never becomes flat. No amount of CO₂ is "full".

How good is the line with 5.35? The long programs give a formula in which the number itself changes a little with the amount of CO₂ and of nitrous oxide [@etminan2016]:

| From 280 ppm to | @eq:ghg-log, W/m² | Longer formula, W/m² |
| ---: | ---: | ---: |
| 420 | 2.17 | 2.19 |
| 560 | 3.71 | 3.80 |
| 1120 | 7.42 | 7.96 |

For the air that we have, the short line is good to some percent. For four times the gas it is 7 percent too low. So the real curve bends a little *less* than a logarithm.

## The other gases, and the haze {#sec:ghg-others}

CO₂ is not the only one. This table has the forcings of 2025, all against 1750 [@forster2026]. The range is made so that nine of ten times the true value should lie in it. The row before the last is our sum of four small ones.

| What people changed | Forcing in 2025, W/m² | Range |
| --- | ---: | --- |
| carbon dioxide | 2.37 | 2.09 to 2.65 |
| methane | 0.57 | 0.46 to 0.68 |
| nitrous oxide | 0.23 | 0.20 to 0.26 |
| CFCs, HFCs and others with fluorine, chlorine or bromine | 0.41 | 0.34 to 0.49 |
| ozone of the lower air, and the lost ozone above | 0.48 | 0.24 to 0.72 |
| haze, by the light that it throws back | −0.20 | −0.40 to 0.00 |
| haze, by the clouds that it makes brighter | −0.76 | −1.37 to −0.23 |
| brighter land, dark dust on snow, tracks of planes, water high up | 0.00 | small |
| all together | 3.10 | 2.35 to 3.83 |

::: figure fig:ghg-forcings {fig=e2-06-forcings-by-gas width=1}
The same numbers as a picture. A bar to the right warms and a bar to the left cools. The thin line on each bar is the range. Look at the lengths of the thin lines: the gases are well known, and the haze is not. Calculated from measured amounts [@forster2026].
:::

Two things are worth a second look.

*Few molecules can do much.* Since 1750 methane has grown by 1.2 ppm and CO₂ by 147 ppm. The methane pushes with 0.57 W/m² and the CO₂ with 2.37. So each new molecule of methane does about 30 times as much as a new molecule of CO₂. It is no better at catching light. But there is so little methane that its band is still open, while the middle of the CO₂ band is shut. And the CFCs together are less than one molecule in a billion ($10^{-9}$) molecules of air, and they push with 0.30 W/m² [@noaaaggi2026], because they stand in the window.

*Haze cools, and we do not know well how much.* Small drops and grains from chimneys throw sunlight back, and they make clouds whiter. So they hide a part of the warming. If their push is −0.4 or −1.6 makes a large difference, and people still argue about it (@sec:ghg-ledger).

What of the sun? Its light has changed too, by 0.01 W/m² against 1750, with a range from −0.06 to 0.08 [@forster2026]. This can be measured since there are satellites.

## Seen at the ground {#sec:ghg-ground}

A forcing is calculated. Can one *see* it?

One can. If more CO₂ is over your head, more infrared light must come down from the sky, in the band of CO₂ and nowhere else. Daniel Feldman and his colleagues looked for it. From 2000 to 2010 two instruments stood in clear nights and days and measured the infrared light of the sky, beat by beat. One stood on the plains of Oklahoma and the other on the coast of Alaska. In these eleven years the CO₂ grew by 22 ppm. The light that it sends down grew by 0.2 W/m² in ten years at both places [@feldman2015] (@fig:ghg-at-the-ground).

::: figure fig:ghg-at-the-ground {fig=e2-06-forcing-seen-at-the-ground width=1}
How much more infrared light CO₂ sent down year by year at two stations. The dark line has the measured slope, the light field its uncertainty, and the grey band the size of the swing in a year. The start is set to zero. Drawn from the slopes in the paper, and not from single measurements [@feldman2015].
:::

They even saw the seasons. The light of the CO₂ went up and down by 0.1 to 0.2 W/m² in each year, in step with the CO₂ itself. So the green leaves of the north can be seen in the heat of the sky.

Be careful with this number. It is the light at the *ground* on *clear* days, and @eq:ghg-log is for the border to space. The two need not be equal. For 22 ppm more the formula gives 0.3. What the measurement tells is that the push is there, that it grows with the gas, and that it has the size that was calculated for these two places.

::: check chk:ghg-log
@fig:ghg-check-log shows a line for the forcing of CO₂, and three arrows. Each arrow is a step of 140 ppm.

1. Which arrow gives the largest push?
2. How large is the push of each? Use @eq:ghg-log.
3. Somebody says, "One more tonne of CO₂ does less than the last one, so we can stop worrying." Which half of the sentence is right?
:::

::: figure fig:ghg-check-log {fig=e2-06-check-log width=1}
For @chk:ghg-log. The curve is calculated with @eq:ghg-log, from 280 ppm. The three steps are equally wide.
:::
