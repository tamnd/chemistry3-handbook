---
title: Three Airs
---

## Two bodies of one size {#sec:vns-one-size}

Start with what can be weighed and measured from far away. A probe that flies round a planet gives its mass. A telescope gives its size, and radar sees through the clouds. Then a few probes went down through the air of Venus and measured on the way. All of this stands on sheets that anybody can read.

| | Venus | Earth | Mars |
| :-- | --: | --: | --: |
| mass, 10²⁴ kg | 4.867 | 5.972 | 0.642 |
| radius, km | 6052 | 6371 | 3390 |
| gravity $g$, m/s² | 8.87 | 9.82 | 3.73 |
| pressure at the ground, bar | 92 | 1.014 | 0.0064 |
| mean temperature at the ground, °C | 464 | 15 | −59 |
| carbon dioxide, % by volume | 96.5 | 0.042 | 95.1 |
| nitrogen, % | 3.5 | 78.1 | 2.6 |
| oxygen, % | not found | 20.9 | 0.16 |

Table: Three planets on one sheet, from [@nasavenus2024; @nasaearth2024; @nasamars2025]. The pressure of Mars goes up and down with its seasons, from 0.0040 to 0.0087 bar.

Read the first two lines, and Venus and the Earth are sisters. Read the next lines, and they are strangers.

A bar is not easy to picture on a foreign planet, because the same air presses less where gravity is weak. A better number is the *mass* of air over one square metre of ground. The pressure $P$ is the weight of this column, so the mass is $P/g$:
$$ \text{Venus: } \frac{\qty{9.2e6}{Pa}}{\qty{8.87}{m/s^2}} = \qty{1.04e6}{kg}, \qquad \text{Earth: } \qty{10300}{kg}, \qquad \text{Mars: } \qty{170}{kg}. $$
Over your head there are ten tonnes of air. Over the same square metre on Venus there are a thousand tonnes.

::: figure fig:vns-three-airs {fig=e4-14-three-airs width=1}
The air over one square metre, on a scale of powers of ten, and how it is shared out by mass. One step to the right is ten times as much. Computed from the sheets of NASA.
:::

@fig:vns-three-airs also shows something that is easy to miss. Mars has a thin air, but it is nearly all carbon dioxide. Over each square metre of Mars hang 164 kg of it, and over each square metre of the Earth only 6.6 kg. Mars has 25 times more of the famous gas over its ground than we have. Remember this number. We need it in a moment.

One more word on Venus. At 92 bar and 464 °C carbon dioxide is a supercritical fluid, neither gas nor liquid. Near the ground it has a density of 65 kg/m³ [@wikipediavenus2026], 50 times the density of our air. A slow wind there pushes like a stream.

## What would they be without their air? {#sec:vns-without-air}

Is Venus hot because it is nearer to the Sun? You have the tool to test this. A planet that neither warms nor cools sends out what it takes in (@law:ghg-balance). Solve the balance for the temperature:

$$ T = \left[\frac{S\,(1 - a)}{4\sigma}\right]^{1/4} . $$ {#eq:vns-no-air}

Here $S$ is the sunlight through a square metre that faces the Sun, $a$ is the albedo, the share of the light that is thrown back, and $\sigma = \qty{5.67e-8}{}\ \mathrm{W\,m^{-2}\,K^{-4}}$. The result is the temperature of a bare ball that takes in the same light. So it says what the *light* does, and all the rest is the work of the air.

Do not skip the albedo. Venus looks so bright in the evening because its clouds are nearly white. They are made of droplets of sulfuric acid, and they throw back 77 percent of the light.

::: figure fig:vns-cooler {fig=e4-14-cooler-than-the-earth-without-air width=1}
Sunlight for each square metre of the whole ball. The pale bar is what arrives, and the strong bar is what is kept. Venus gets the most and keeps less than the Earth. From the sheets of NASA.
:::

::: example ex:vns-three-temperatures (Three planets without a greenhouse)
*Question.* How warm would Venus, the Earth and Mars be if they took in the same light as today and no gas held back any infrared light?

*Work.* The light that is kept is $S(1-a)/4$.

| | $S$, W/m² | $a$ | kept, W/m² | $T$ from @eq:vns-no-air |
| :-- | --: | --: | --: | --: |
| Venus | 2601.3 | 0.77 | 150 | 227 K, or −47 °C |
| Earth | 1361.0 | 0.294 | 240 | 255 K, or −18 °C |
| Mars | 586.2 | 0.25 | 110 | 210 K, or −63 °C |

*Check.* The sheets of NASA have 226.6 K, 254.0 K and 209.8 K. The two sums agree within about one degree.

*What it means.* Venus takes in *less* sunlight than the Earth. By its light it should be the colder one of the two.
:::

So the first answer has broken. The distance to the Sun gives Venus nearly twice the light, and the clouds give most of it back. Without its air, and with the same white face, Venus would be colder than Antarctica in most months. Something else makes the ground glow.

A fair doubt: without the air there would be no clouds either. A bare Venus of dark rock with an albedo of 0.1 would have about 46 °C (@exr:vns-other-albedo). That is hot, but it is 400 degrees less than the ground has today. Whichever way you count, the light does not explain it.

## What the air adds {#sec:vns-what-air-adds}

Compare the two temperatures of each planet, the computed one of the bare ball and the measured one of the ground.

::: figure fig:vns-with-and-without {fig=e4-14-temperature-with-and-without-air width=1}
Pale: the temperature from sunlight and albedo, computed. Dark: the mean at the ground, measured. The gap between the two is the work of the air.
:::

The Earth gains 33 degrees, Mars 4 and Venus 510. At 464 °C the ground of Venus sends out 16,700 W for each square metre. Only 150 W may leave, because only 150 come in. The air holds back the rest and sends it down again. Nowhere in the solar system is the greenhouse effect stronger [@wikipediavenus2026].

But look at Mars. It has 25 times more carbon dioxide over each square metre than the Earth, and it gains only 4 degrees. How can that be? Three things work together.

- *Little company.* On the Earth water vapour does most of the work (@sec:ghg-water). The cold air of Mars holds nearly none.
- *Little pressure.* A molecule that is bumped often takes light over a wider band of colours. In thin air each line of the spectrum is narrow, and light passes between the lines.
- *A cold ground.* The ground of Mars sends out only about 120 W for each square metre. There is not much to hold back.

So a greenhouse is not a matter of one gas and its amount. Pressure, water and temperature belong to it. That is why nobody can take the 510 degrees of Venus, divide them by its carbon dioxide and compute our next century from it.

::: check chk:vns-which-planet
@fig:vns-check-planet has three rows of data without names. One is Venus, one is Mars, and one is a planet that we made up.

1. Which row is which?
2. For the invented planet, how many degrees does the air add?
3. In which row is the mass of the air over a square metre the largest? You need the pressure and the gravity.
:::

::: figure fig:vns-check-planet {fig=e4-14-check-which-planet width=1}
For the check above.
:::
