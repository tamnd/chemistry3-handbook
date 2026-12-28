---
title: The Thinner and the Dirtier Air
---

Chlorine high up, brown gas in a street: E2 has told both stories. We do not tell them again. We go through them with one question, *which photon starts it?*, because now we can answer it with a number.

## A quick family {#sec:chp-quick-family}

Up there an oxygen atom becomes ozone and ozone becomes an atom again, over and over. Call the two a family, and count its members together. It is called *odd oxygen*, because O has one atom and $\ce{O3}$ has three.

Inside the family all goes fast. At 30 km ozone lasts 23 minutes in full sun, and the free atom finds an $\ce{O2}$ after 0.03 seconds. So the ratio of the two is always in balance:

$$ \frac{[\ce{O}]}{[\ce{O3}]} = \frac{J_3}{k\,[\ce{O2}][\ce{M}]}. $$ {#eq:chp-family}

Here $J_3$ is the rate constant with which light breaks ozone in any way, and $k$ belongs to the step that joins O and $\ce{O2}$, with a third partner M. Both rates are equal in the steady state (@law:nev-steady-state-fair), and one division gives the line.

From outside, new members come slowly. Only a photon that breaks $\ce{O2}$ brings two of them.

| Height in km | Ozone breaks after | Ozone molecules for one atom | All ozone made anew after |
| ---: | ---: | ---: | ---: |
| 50 | 2.4 min | 10 | 3.4 h |
| 40 | 7.4 min | 580 | 13 h |
| 30 | 23 min | 49,000 | 2.4 days |
| 20 | 36 min | 2 million | 28 days |

: Times of full sun, straight above. Real days have a night and a low Sun, so the times on a clock are several times as long. Computed from [@noaa1976; @wmo1985; @demore1997].

::: figure fig:chp-quick-family {fig=p9-12-quick-family width=1}
A family with a fast ring and two slow doors. Light and $\ce{O2}$ turn O and $\ce{O3}$ into each other in minutes and less. New members come in only when a hard photon breaks $\ce{O2}$. The numbers are for 30 km.
:::

The last column says who rules on each floor. At 50 km the light rules: change the light, and within hours there is another amount of ozone. At 20 km the ozone is older than any weather. It was made somewhere else, and the wind has brought it.

::: example ex:chp-turns (How often does an ozone molecule break before it is gone?)
Take 30 km. Ozone breaks after 23 minutes of full sun, and the whole stock is made anew in 2.4 days of full sun. In a steady state it is lost at the same pace. How many times does the light break one ozone, before it is lost for good?

*A guess first.* Once? Ten times?

*The sum.* 2.4 days are 3400 minutes. Divide by 23, and you get 150.

*What this means.* In 149 of 150 times the atom comes back as ozone. Each time the photon is gone and the air is warmer. *One ozone takes some 150 photons in its life.* It works like a stove that is not used up, and that is why such a thin gas can stop so much light.
:::

## Which photon opens the round? {#sec:chp-catalyst-light}

Now the helpers that end ozone (@def:ozn-catalytic-loss). A chlorine atom goes round in two steps, @eq:ozn-cl-one and @eq:ozn-cl-two. In neither of them stands a photon. Still the round is photochemistry, in three places.

*The atom must get free.* It comes up locked in a CFC. The photon for this lies in the gap near 200 nm, and it is found only above some 20 km (@sec:chp-gap).

*The round needs a free oxygen atom.* ClO gives its oxygen to an O. By @eq:chp-family there is one O for 580 ozone molecules at 40 km, and one for 2 million at 20 km. So this round runs high up and nearly stops low down. Over the South Pole ozone is lost low down all the same, and by @eq:chp-family you know that it must be another round. There two ClO join, and soft light breaks the pair (@eq:ozn-polar-sum).

*A photon can also spoil the round.* This happens to nitrogen monoxide:

$$ \ce{NO + O3 -> NO2 + O2}, \qquad\text{then}\qquad \ce{NO2 + O -> NO + O2} \quad\text{or}\quad \ce{NO2 ->[\text{light}] NO + O}. $$

With the first ending two of the family are gone. With the second the atom is back, it makes ozone, and nothing has been lost. The two endings race.

::: example ex:chp-spoiled-round (A race between an atom and a photon)
How many of a hundred rounds of NO end ozone, at 40 km and at 20 km?

*A guess first.* The same number on both floors, since the reactions are the same?

*What we know.* Light breaks $\ce{NO2}$ with $J = 8\times 10^{-3}$ s⁻¹. This was measured at the ground at noon [@trebs2009]. Higher up it is somewhat larger, and we take the same number. For the other ending the constant is $k = 6.5\times 10^{-12}\,\mathrm{e}^{120\ \mathrm{K}/T}$ cm³ per molecule and second [@demore1997]. In a cubic centimetre there are $1.0\times 10^{9}$ oxygen atoms at 40 km and $2.4\times 10^{6}$ at 20 km.

*The rates.* At 40 km and 250 K, $k[\ce{O}] = 1.1\times 10^{-2}$ s⁻¹. At 20 km and 217 K it is $2.8\times 10^{-5}$ s⁻¹.

*The shares.*
$$ \frac{\qty{1.1e-2}{}}{\qty{1.1e-2}{} + \qty{0.8e-2}{}} = \qty{0.58}{}, \qquad \frac{\qty{2.8e-5}{}}{\qty{2.8e-5}{} + 8\times 10^{-3}} = \qty{0.0035}{}. $$

*What this means.* At 40 km more than half of the rounds end ozone. At 20 km it is one in three hundred, and in the other 299 a violet photon has undone the work. *Whether a molecule is an enemy of ozone depends on the floor and on the light, and not only on the molecule.*
:::

::: figure fig:chp-catalyst {fig=p9-12-catalyst-in-the-round width=1}
One round, two endings. Left the atom O closes the round, and two members of the family are gone. Right a violet photon does it, and nothing is lost. Below, the share of rounds that end ozone at four heights.
:::

## A layer that mends a part {#sec:chp-mends}

A tenth less ozone, on all floors. What does the light do then? More of it gets down, also of the light that breaks $\ce{O2}$. So *more* oxygen is broken lower down, and this makes new ozone there.

::: figure fig:chp-mends {fig=p9-12-a-layer-that-mends width=1}
A tenth less ozone on all floors. How much more oxygen the light breaks at each height. Computed for the Sun straight above.
:::

At 40 km oxygen breaks 5 percent more often, at 30 km 12 percent and at 20 km 29 percent. The light fills a part of the gap. Is this a comfort? Look at the last column of the table above. At 20 km the whole stock needs a month of full sun, and much longer on a real clock. The ozone hole opens in a few weeks. The repair is real, but it is slow. We computed only the first push of it: a full answer needs the wind and all the helpers.

At the ground the same tenth means that ozone gives 17 percent more excited atoms, $3.85\times 10^{-5}$ in place of $3.29\times 10^{-5}$ s⁻¹. So a thinner layer high up makes more hydroxyl low down. *Two floors of the air that never touch are tied together by light.*

## A street at noon {#sec:chp-street}

Go down to the street. Oxygen cannot be broken here, since no photon below 242 nm has come so far. The free atom has another source: nitrogen dioxide, @eq:smg-split. It costs 306 kJ/mol, and light up to 391 nm can pay. That is violet, and all of it is there.

::: figure fig:chp-street {fig=p9-12-street-at-noon width=1}
Four events in one cubic centimetre of a street, for each second at noon. The air has 20 ppb of nitrogen dioxide and 40 ppb of ozone, which is our choice. The scale goes by powers of ten.
:::

| Event in each cubic centimetre and second | Number | Which light |
| :--- | ---: | :--- |
| $\ce{NO2}$ breaks, and ozone is made | $3.9\times 10^{9}$ | up to about 400 nm |
| $\ce{O3}$ breaks and is made again | $4\times 10^{8}$ | mostly orange |
| $\ce{O3}$ gives an excited atom | $3.2\times 10^{7}$ | below about 320 nm |
| two radicals are born from water | $3.5\times 10^{6}$ | the same |

The first two run in rings and give nothing in the sum (@sec:smg-steady). The last is a thousand times smaller than the first, and it is the one that begins the slow work. The new radicals attack the vapours of petrol and solvents, and their products let the ring make more ozone than it eats. For this E2 has a chapter of its own.

So smog needs two kinds of photons: many soft ones for the ring, and a few hard ones for the start. In winter the soft ones come through and the hard ones do not. *That is one reason why smog of this kind belongs to the summer.*

::: check chk:chp-first-photon
@fig:chp-check-first is a table with four events and four colours of light.

1. Give each event the longest wavelength from the list that can start it.
2. Which of the four can happen at the ground in sunlight?
3. Which one happens on a street at 5 in the afternoon in winter, when the Sun is near the horizon?

::: figure fig:chp-check-first {fig=p9-12-check-first-photon width=1}
Which photon starts it? The energies are those of the text.
:::
:::

You have followed the light down to the street. The two labs that come next do it with numbers that people have measured.
