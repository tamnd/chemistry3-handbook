---
title: A Journey Down
---

A lift goes down through a tall house, and on each floor some people get out. When the doors open at the bottom, you count who is left. Our lift is a beam of sunlight, and its people are photons. *Who gets out first?*

## Four floors {#sec:chp-four-floors}

What can a photon do in clean air? Nearly all of the air is nitrogen and oxygen, and neither of them takes visible light. That is why you can see through a kilometre of it. Ultraviolet light is another matter. The table goes from the shortest waves to the longest.

| Light | Who takes it | What happens to the molecule |
| :--- | :--- | :--- |
| below 100 nm | nitrogen, very high up | it loses an electron or breaks |
| 100 to 200 nm | oxygen, high up | it breaks into two atoms |
| 200 to 242 nm | oxygen and ozone together | each of them breaks |
| 242 to 310 nm | only ozone | it breaks |
| 310 to 400 nm | hardly anybody | most of the light reaches the ground |

The first two lines are common knowledge that we take from an encyclopedia [@wikipediaozonelayer2026]. For the others we have the measured numbers [@wmo1985], and we use them from here on. Our table of sunlight starts at 175 nm, so the story below starts there too.

::: figure fig:chp-four-floors {fig=p9-12-four-floors width=1}
Four floors of the air, and who takes which light on each of them. The arrows end at the height where 63 percent of a colour is gone. Computed for a mean day, with the Sun straight above. The gas of each floor is only the one that takes the light, because nitrogen and oxygen are everywhere.
:::

Look at the third and the fourth line. Ozone is a trace. Of a million molecules of air, less than one is ozone when you count the whole column. Yet from 242 nm on it does all the work by itself, and nobody would stand in for it. Oxygen cannot, because a photon of 250 nm is too small to break it. Is this so? Let us compute it.

::: example ex:chp-break-oxygen (Which photon breaks oxygen?)
The bond in $\ce{O2}$ costs 498.3 kJ/mol at 25 °C [@demore1997]. Up to which wavelength can one photon pay for it?

*A guess first.* The strongest bond of the list in Chapter 1 needed about 250 nm, and this one is stronger. So the wave must be a little shorter.

*The sum.* One mole of photons has $119{,}627/\lambda$ kilojoules, by @eq:mea-mole-of-photons. So
$$ \lambda = \frac{119{,}627}{\qty{498.3}{}} = \qty{240.1}{}\ \text{nm}. $$

*But the books say 242 nm.* Both are right. The heat of 498.3 kJ/mol is counted between warm gases. A molecule at rest needs a bit less, and one that is warm brings a few kilojoules of its own. 242 nm is 494.3 kJ/mol, so only 4 kJ/mol lie between the two numbers. That is less than one percent. A limit like this is a slope and not a cliff.

*What this means.* One floor of the house is ruled by a bond. If the bond in oxygen were weaker by a fifth, light of 300 nm could break it. Then there would be much more ozone lower down, and another air.
:::

::: check chk:chp-floors
1. A photon of 230 nm comes in at the top. Which two gases can take it?
2. A photon of 280 nm meets a molecule of $\ce{O2}$. What happens?
3. Why does the list not say that nitrogen takes light of 220 nm? The bond in $\ce{N2}$ needs 945 kJ/mol.
:::

## Few can do much {#sec:chp-few-can}

How many photons are we talking about? Take one square centimetre at the top of the air, straight below the Sun, and count for one second.

::: example ex:chp-few-can (How many are large enough?)
The table of sunlight has 158 bands from 175 to 852 nm [@wmo1985]. We added up the bands below a limit. How many photons in a second can break $\ce{O2}$, and how many can break ozone in the way of Section 4, which needs about 310 nm?

*The sums.* Below 242 nm there are $1.7\times 10^{14}$. Below 310 nm there are $2.7\times 10^{15}$. In visible light, from 400 to 700 nm, there are $1.5\times 10^{17}$.

*The shares.* For each photon that can break oxygen, there are 16 below 310 nm, and about 850 in the visible light.

*What this means.* The hard photons are few. All ozone of the Earth starts with them, and so the ozone layer hangs on one photon among a thousand. It also tells you why the amount of ozone follows the moods of the Sun: its hard light changes far more than its yellow light does.
:::

::: figure fig:chp-sun-above-below {fig=p9-12-sun-above-and-below width=1}
Photons of sunlight for each nanometre, at the top of the air and at the ground. The scale goes by powers of ten. Between the two lines lies what oxygen and ozone took. Computed from measured tables [@wmo1985; @noaa1976], with the Sun straight above and without scattering.
:::

@fig:chp-sun-above-below is the answer to the first half of the opening question. The two lines lie on top of each other above 330 nm. Then the lower one falls away. At 300 nm three photons of a hundred are left, at 290 nm three of a million, and below 280 nm none that you could count. *The light at the ground does not thin out. It is cut off.*

## What is left at each stop {#sec:chp-stops}

Now the second half: where did they stay? We stop the lift four times and count.

| Photons for each cm² and second | 74 km | 50 km | 25 km | ground |
| :--- | ---: | ---: | ---: | ---: |
| 175 to 242 nm | $1.7\times 10^{14}$ | $1.5\times 10^{14}$ | $2.8\times 10^{12}$ | less than 1 |
| 242 to 290 nm | $1.1\times 10^{15}$ | $9.2\times 10^{14}$ | $4.5\times 10^{11}$ | $1\times 10^{7}$ |
| 290 to 310 nm | $1.4\times 10^{15}$ | $1.4\times 10^{15}$ | $3.7\times 10^{14}$ | $8.9\times 10^{13}$ |
| 310 to 330 nm | $2.3\times 10^{15}$ | $2.3\times 10^{15}$ | $2.0\times 10^{15}$ | $1.6\times 10^{15}$ |
| 330 to 400 nm | $1.3\times 10^{16}$ | $1.3\times 10^{16}$ | $1.3\times 10^{16}$ | $1.3\times 10^{16}$ |

: Our own sum over the bands. A band counts where its middle lies. Only oxygen and ozone take light here.

Read it line by line. The last line does not change at all. The line above it loses 30 photons of a hundred, and most of them below 25 km. The third line is still whole at 50 km and loses three quarters above 25 km. The second line has nothing left at 25 km that would matter: one photon in 2000.

And the first line holds a surprise. At 25 km there is *more* left of the light below 242 nm than of the light from 242 to 290 nm. The harder light gets deeper. How can that be? Keep the question for Section 2. It has to do with a gap between two gases.

::: check chk:chp-what-is-left
@fig:chp-check-left shows the photons between 280 and 340 nm at three heights, as three lines.

1. Which line belongs to the ground, which to 25 km and which to 74 km?
2. At which wavelength do the three lines meet?
3. Someone says: "At 25 km you are above the ozone, because the layer is at 25 km." What does the figure say?

::: figure fig:chp-check-left {fig=p9-12-check-what-is-left width=1}
Three heights, one Sun. Computed as in @fig:chp-sun-above-below.
:::
:::

## The warmth on the way {#sec:chp-warmth}

What becomes of the energy? It cannot be gone. A photon of 255 nm brings 469 kJ/mol to an ozone molecule, and to take one oxygen atom off costs 107. The rest goes into the pieces, which fly off quickly or have extra energy of another kind. They hit their neighbours, and after a few hits the air there is a bit warmer. Soon the atom joins an $\ce{O2}$ to make ozone once more, and the price of the bond comes back as warmth too (@sec:ozn-four).

So ozone is no mirror. *It takes the light, and it warms the air on its own floor.* That is why it gets warmer above 20 km the higher you go, up to about 50 km. In a standard air the temperature is −56.5 °C at 20 km and −2.5 °C at 50 km [@noaa1976].

*A word about the words.* "Stops", "absorbs", "filters out", "blocks", "shields": five words for one event, and two of them are bad pictures. A shield throws back what hits it. Ozone takes the photon, and the photon is no more.

You know now what is missing and roughly where it stayed. *Can you compute the floor for a colour, with a pencil?*
