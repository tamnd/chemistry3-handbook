---
title: Thirty-five years
---

Our curves of the last section come from a pencil and a table of constants. Did the sea do what they say? Go back to the dots of the first page. They seem to fall. But they also jump, and an eye that expects a fall will find one. Can we trust it?

## A line through 339 dots {#sec:sea-line}

In @sec:fas-order-is-a-slope we drew the line for which the squares of the distances add up to the least. The same recipe works here, with the year across and the pH up. @fig:sea-hot-ph has the line, and below it what the line leaves over.

::: figure fig:sea-hot-ph {fig=p2-13-hot-ph width=1 interactive=piece-of-the-record}
Above: the pH of 339 trips and the best line. Below: how far each dot lies from the line. The band is one standard deviation wide on each side, 0.014. Data of [@dore2025].
:::

The slope is $-0.00192$ per year. Look at the lower graph to see why nobody could know this after two or three trips. One dot lies 0.014 away from the line, up or down. The line needs seven years to fall that far.

So how sure is the slope? For a line through $N$ dots, @eq:fas-slope-error gives the answer: the error is $u/\sqrt{S_{xx}}$. Here $u$ is the distance of one dot, and $S_{xx}$ is the sum of the squares of the years, counted from the middle. This sum tells us what a long record is worth.

::: derivation der:sea-trend (What a long record is worth) {lean="none: a method of statistics"}
1. *Spread $N$ trips evenly over $L$ years and count the years from the middle.* Then $X$ goes from $-L/2$ to $L/2$.
2. *The mean of $X^2$.* Draw a square of the side $X$ at each place $X$ from 0 to $L/2$, and stack the squares. They fill a pyramid. A pyramid has one third of the volume of its box, so the mean of the squares is one third of the largest one: $\frac13(L/2)^2 = L^2/12$.
3. *So $S_{xx} = N L^2/12$, and the error of the slope is*
$$ u_B = \frac{u}{L}\sqrt{\frac{12}{N}}. $$ {#eq:sea-trend-error}
4. *A ship that sails $m$ times a year makes $N = mL$ trips.* So $u_B = u\sqrt{12/m}\;/\,L^{3/2}$.
:::

::: example ex:sea-ph (How sure is the fall?)
Take $u = 0.0136$, $L = 35.2$ years and $N = 339$. Then
$$ u_B = \frac{\qty{0.0136}{}}{\qty{35.2}{}}\sqrt{\frac{12}{339}} = \qty{0.00007}{}. $$
The full sum over the real dates gives 0.00008. The slope is 25 times as large as its error, so chance did not make it.

And when could the first crew have known? Ask for a slope of three errors. The ship sailed 9.6 times a year. So $L^{3/2} = 3 \times 0.0136 \times \sqrt{12/9.6}\,/\,0.00192 = 23.7$, and $L = 8.3$ years. The real dots agree: the first eight years by themselves give $-0.0023 \pm 0.0007$.
:::

Look at step 4 again. Four times as many trips in a year make the error half as large. Four times as many *years* make it eight times smaller. A long record is worth more than many ships.

## The sea has seasons {#sec:sea-seasons}

The recipe for the error has a hidden condition: each dot is off by its own chance and does not know of its neighbour. Is this true? Sort the distances from the line by the month (@fig:sea-hot-seasons).

::: figure fig:sea-hot-seasons {fig=p2-13-hot-seasons width=1}
Left: the distance of the pH from the falling line, for each month of the year. Right: the temperature of the same water. Small dots are single trips, large ones are the means of the month.
:::

It is not true. In March the pH lies above its line, and in September below. The temperature goes the other way. Much of the scatter is no scatter. It is a wave with the length of a year.

The size of the wave tells a small story. One degree more, with the two counts fixed, lowers the pH of this water by 0.015. From February to September the water gets 3.2 degrees warmer, so the pH should fall by 0.048. It falls by about 0.03. Something works against the heat. The file shows it: in September the total carbon is lower by 12 µmol/kg than in February. Warm water holds less gas, and small algae build with carbon in the light.

How do we get an honest error, then? Make one mean out of each year. The wave cancels in it, and the means of two years know less of each other than two neighbours in one summer. The 35 means from 1989 to 2023 (1988 has only two trips) give the same slope for the pH, $-0.0019 \pm 0.0001$. For the total carbon the slope stays too, but its error grows from 0.08 to 0.19. That water has slow swings that last for years, because wetter and drier years change its salinity. The first recipe did not see them. The next table has the errors from the yearly means.

## Four numbers and one cause {#sec:sea-one-cause}

| At the surface | first ten trips | last ten trips | slope for a year |
| --- | --- | --- | --- |
| total carbon, µmol/kg | 1956 | 2002 | $+1.1 \pm 0.2$ |
| alkalinity, µmol/kg | 2296 | 2305 | $+0.1 \pm 0.2$ |
| $p\ce{CO2}$, µatm | 330 | 407 | $+2.0 \pm 0.1$ |
| pH | 8.110 | 8.037 | $-0.0019 \pm 0.0001$ |
| carbonate, µmol/kg | 239 | 215 | $-0.60 \pm 0.04$ |
| $\Omega$ of aragonite | 3.80 | 3.43 | $-0.0091 \pm 0.0007$ |

Read the first two lines together. The carbon goes up, and the alkalinity stays where it is, as far as we can tell. On the map of @fig:sea-two-knobs this is a step straight to the right. A shell that dissolves would make a step up as well. So this is a gas that comes in. The next lines are what @sec:the-shell promised: more carbon, and *less* carbonate (@fig:sea-hot-carbonate).

::: figure fig:sea-hot-carbonate {fig=p2-13-hot-carbonate width=1}
The same water, the same trips. Left the total carbon, right the part of it that is carbonate. The two axes do not start at zero.
:::

A fall of the pH by 0.073 sounds small. But the pH is a logarithm. The amount of $\ce{H+}$ grew by the factor $10^{0.073} = 1.18$, and that is 18 percent in 35 years.

## Is it the air? {#sec:sea-is-it-the-air}

Two things went up at the same time, the gas in the air and the carbon in the sea. That is no proof. Perhaps the sea only got warmer. Let us give each suspect its own calculation. Take the water of the first ten trips and change one thing.

| Changed | total carbon | pH |
| --- | --- | --- |
| only the temperature, by the 0.57 °C that were found | 0 | $-0.009$ |
| only the gas, from 330 to 407 µatm | $+45$ | $-0.073$ |
| found by the ships | $+46$ | $-0.073$ |

Heat brings no carbon. In a closed glass the total stays, and in the open sea warmer water even gives gas back: 0.57 °C more would drive about 5 µmol/kg *out*. Heat has an effect on the pH, but one eighth of what was found. The gas gives both numbers.

This gas, does it come from the air? @fig:sea-hot-pco2 puts the sea beside the air at Mauna Loa, the mountain on Hawaii that you know from @lab:eqp-air.

::: figure fig:sea-hot-pco2 {fig=p2-13-hot-pco2 width=1}
Carbon dioxide in the air at Mauna Loa [@scripps2026] and in the surface water north of the islands [@dore2025]. The units are not the same: moist air of 100 ppm has a pressure of about 97 µatm.
:::

The air grows by 2.09 ppm a year and the sea by 1.98 µatm. And the sea stays below the air. The two numbers differ by 24 on average, and only half of this comes from the units. So more molecules go in than come out. The gas flows downhill, from the air into the sea.

Now the strictest test. Forget the carbon that the ships measured. Take only the air, and compute how much carbon it asks the water to hold. @fig:sea-is-it-the-air has the result.

::: figure fig:sea-is-it-the-air {fig=p2-13-is-it-the-air width=1}
Dots: the yearly means of the total carbon, all brought to salinity 35. Line: computed from the air of Mauna Loa, for water that stays at 25.0 °C and an alkalinity of 2304 µmol/kg. One number comes from the sea, the mean distance of 24 between air and sea. It sets the height of the line and hardly touches its slope.
:::

The air asks for 1.23 µmol/kg more each year. The ships found $1.10 \pm 0.07$. (The error is smaller than in the table, because at one fixed salinity the wet and the dry years no longer count.) The small rest has a reason: the water also got warmer, by 0.02 °C a year, and warm water holds less. With this in the account the air asks for 1.07.

Look at the dots too. Sometimes they leave the line for five years, and then they come back. The line knows the air and not the currents.

In Chapter 1 a part of the carbon dioxide was missing. The oxygen of the air told how much was burned, and tens of ppm of the gas were not there (@fig:eqp-scripps-missing). Here is some of it. All the seas together took up $2.3 \pm 0.7$ billion tonnes of carbon a year from 2000 to 2009 [@ciais2013]. One ppm of the air is 2.12 billion tonnes of carbon, so this is 1.1 ppm a year. If it went on like this from 2000 to 2024, the sea took 26 ppm, give or take 8. The rest went into the plants and the soils of the land.

## What the line does not say {#sec:sea-line-does-not-say}

- It does not say what comes. The line for $\Omega$ would reach 1 in about 280 years, but the air decides this, and people decide about the air.
- It depends on the years that you choose. From 2015 on the slope of the pH is twice as large, $-0.0039 \pm 0.0005$. In a short piece the slow swings of the sea look like a trend.
- It speaks of one place in warm water, and of the surface only.
- Most of these pH values are computed from the two counts. On 244 trips the pH was also measured with a dye. The mean difference is less than 0.001. But the slope with the dye is $-0.0017$, and the slope of the computed values for the same trips is $-0.0020$. So say $-0.0019 \pm 0.0002$. The people who made the record gave the same numbers after their first twenty years [@dore2009].

::: check chk:thirty-five-years
1. A friend measures the pH at the beach on two days and finds 8.06 and then 8.09. He says that the sea is getting better. What do you answer?
2. A second ship sails with the first one, so there are twice as many trips a year. By which factor does the error of the slope shrink?
3. In a dry year the salinity of the place rises from 35.0 to 35.2. What happens to the two counts? And why did we bring all values to salinity 35 before we compared them with the air?
4. Why does the pH fall in summer, though no gas is added?
:::
