---
title: How Deep Does It Go?
---

A photon does not know at which height it is. It falls, and at each molecule of ozone it has a small chance to be taken. So there is one question only: *how many molecules has it already passed?*

## The number above your head {#sec:chp-column}

Take a tube with a cross section of one square centimetre. It stands on your hand and goes up to space. Let $N$ be the number of ozone molecules in it. On a mean day of our table $N$ is $9.34\times 10^{18}$ [@noaa1976]. That is 348 Dobson units, a layer of 3.5 mm at the ground (@def:ozn-dobson-unit).

Each molecule has a shadow for each colour, the cross section $\sigma$ (@def:wlt-cross-section). The product $\sigma N$ is a pure number. It says how many shadows lie over one point, as a mean. P5 calls it the optical depth and writes $\tau$ for it (@def:sky-optical-depth). In this volume $\tau$ is a lifetime, so here we keep the two letters $\sigma N$.

::: law law:chp-share (The light that is left) {evidence=lab:chp-light-against-height lean="none: the way to it is @der:chp-share"}
Sunlight of one colour comes down at the angle $\theta$ from straight above. Above some height stand $N$ molecules for each square centimetre, and each has the cross section $\sigma$. The share of the light that is left at this height is
$$ \frac{I}{I_0} = \mathrm{e}^{-\sigma N/\cos\theta}. $$ {#eq:chp-share}
With several gases, add their $\sigma N$ first.
:::

::: derivation der:chp-share (Slice by slice) {lean="none: one step of adding up equal shares, as in the law of Beer and Lambert"}
1. Cut the air into flat slices. A slice has $\Delta N$ molecules over each square centimetre, and it is so thin that no shadow lies on another.
2. *The Sun stands straight above.* The shadows cover the area $\sigma\,\Delta N$ of one square centimetre. So this share of the light is taken, and $\Delta I = -\sigma I\,\Delta N$.
3. *The Sun stands lower.* A beam that is tilted by $\theta$ goes through the slice on a longer way. The way is longer by the factor $1/\cos\theta$, and so is the number of molecules on it: $\Delta I = -\sigma I\,\Delta N/\cos\theta$.
4. The light falls by a share that is equal for equal steps of $N$. Such a quantity is an exponential function. Begin with $I_0$ where $N = 0$, and @eq:chp-share stands there.

*A test.* For $\theta = 0$ and one gas it is @eq:wlt-cross-section, with $N = nl$.
:::

Three things are in the small print. The law needs light of *one* colour. It counts only light that is *taken*, not light that is thrown aside by the air. And it takes the Earth as flat, which is good enough until the Sun is some 15° above the horizon.

## Every colour has its floor {#sec:chp-floor}

Where is a colour taken? Not at one height, but there is a height that is a good name for it. It is the one where the exponent is 1. There $1/\mathrm{e}$, or 37 percent, is left, and 63 percent is gone. We call it the *floor* of this colour. To find it, compute $N = 1/\sigma$ and look up at which height so many molecules stand above you.

Do it once for 300 nm. The shadow is $3.80\times 10^{-19}$ cm², so $1/\sigma = 2.63\times 10^{18}$. In the table of the ozone above each height this lies between 25 km, with $3.46\times 10^{18}$, and 30 km, with $1.74\times 10^{18}$. The floor is at 27 km.

::: figure fig:chp-floor-by-floor {fig=p9-12-floor-by-floor width=1 interactive=floor-by-floor}
The share of the light against the height, for five colours. The dashed line is at 37 percent, and where a curve crosses it is the floor of this colour. On the web you choose the colour and the amount of ozone. Computed with the ozone of a mean day, the Sun straight above, no scattering.
:::

| Wavelength in nm | Shadow of one ozone molecule in cm² | $\sigma N$ at the ground | Floor in km | Share that reaches the ground |
| ---: | ---: | ---: | ---: | ---: |
| 250 | $1.10\times 10^{-17}$ | 103 | 45 | $10^{-45}$ |
| 280 | $3.92\times 10^{-18}$ | 37 | 41 | $10^{-16}$ |
| 290 | $1.38\times 10^{-18}$ | 12.9 | 35 | $2.6\times 10^{-6}$ |
| 300 | $3.80\times 10^{-19}$ | 3.55 | 27 | 0.029 |
| 305 | $1.94\times 10^{-19}$ | 1.81 | 21 | 0.16 |
| 310 | $9.93\times 10^{-20}$ | 0.93 | none | 0.40 |
| 320 | $2.49\times 10^{-20}$ | 0.23 | none | 0.79 |
| 330 | $6.17\times 10^{-21}$ | 0.06 | none | 0.94 |

: Ozone and light. The shadows are read between the bands of the table in [@wmo1985], which are about 5 nm wide.

*Read the first row twice.* A share of $10^{-45}$ is a joke of arithmetic. In a whole year not one photon of 250 nm comes down to a field. Now read the last rows. A colour with $\sigma N$ below 1 has no floor in the air at all. The ground is its floor.

::: figure fig:chp-cross-section {fig=p9-12-cross-section-of-ozone width=1}
The shadow of one ozone molecule and of one oxygen molecule against the wavelength. One step of the scale is a factor of ten. Oxygen has a tiny shadow, but there are half a million times as many oxygen molecules. Measured mean values of bands [@wmo1985].
:::

From 255 to 330 nm the shadow of ozone shrinks by a factor of nearly 2000. That is the whole secret of the sharp cut. The gas is the same and its amount is the same. The *shadow* changes, and it stands in an exponent.

*Is the layer thick where the most light is taken?* No, and this surprises many. The most ozone molecules in a cubic centimetre are at 22 km. The most light of 250 nm is taken at 45 km, where there is only a twentieth as much ozone. At 22 km there is more than enough ozone and no light of 250 nm any more. @fig:chp-most-taken shows how two things that change in opposite ways make a hill between them, and in @exr:chp-where-most-is-taken you derive where it stands.

::: figure fig:chp-most-taken {fig=p9-12-where-most-is-taken width=1}
Two hands make a hill. Ozone for each cubic centimetre, light of 280 nm that is left, and their product, which is the light that is taken. Each curve is drawn as a share of its own largest value. Computed.
:::

## A gap between two gases {#sec:chp-gap}

Do the same for all colours from 176 to 310 nm, with oxygen and ozone together, and draw the floor against the wavelength. You get @fig:chp-floors-by-colour.

::: figure fig:chp-floors-by-colour {fig=p9-12-height-of-most-loss width=1}
The floor of each colour. The dashed line is for ozone without the help of oxygen. Above 309 nm there is no floor. Computed with the smooth part of the absorption of oxygen; its many narrow bands below 200 nm are left out, and with them the line would lie higher there.
:::

There is a dip near 200 nm. Oxygen has its largest shadow at shorter waves, ozone at longer ones, and in between both are weak. In the dip the two gases share the work, and oxygen takes nearly half of it. From 230 nm on ozone does nearly all. So light of 200 nm gets down to 30 km, 15 km deeper than light of 250 nm. This solves the riddle of the last section: at 25 km the hard light that is left came through the gap.

The gap is not a curiosity. In it stands the light that can break a CFC. Such a gas lets all softer light pass, so on the ground nothing happens to it (@sec:ozn-cfc). With the cross section of CFC-11 [@demore1997] and our light we computed how long it lasts in full sun. At 15 km it is about four years, at 25 km nine days, and at 40 km less than a day. The photons that do this have around 200 nm. We come back to it in Section 5.

## A tenth less {#sec:chp-a-tenth-less}

Now the prediction of the first page. A tenth of the ozone goes away, so $N$ becomes $0.9\,N$. What happens to the share?

$$ \frac{\text{share after}}{\text{share before}} = \frac{\mathrm{e}^{-\qty{0.9}{}\,\sigma N}}{\mathrm{e}^{-\sigma N}} = \mathrm{e}^{\,\qty{0.1}{}\,\sigma N}. $$ {#eq:chp-tenth}

::: example ex:chp-tenth-less (Three colours, one loss)
A tenth of the ozone is lost. By which factor does the light at the ground grow at 290, 305 and 330 nm?

*A guess first.* Most people say "by a tenth". Some say "at 290 nm nothing, because all of it is taken anyway".

*The sums.* The values of $\sigma N$ stand in the table: 12.9, 1.81 and 0.06.
$$ \mathrm{e}^{\qty{1.29}{}} = \qty{3.6}{}, \qquad \mathrm{e}^{\qty{0.181}{}} = \qty{1.20}{}, \qquad \mathrm{e}^{\qty{0.006}{}} = \qty{1.006}{}. $$

*What this means.* At 305 nm there is 20 percent more light, twice the loss of ozone. At 330 nm there is 0.6 percent more, which nobody would measure on a day with clouds. At 290 nm there is 3.6 times as much, and yet it is hardly any: 9 photons of a million in place of 3. *A large factor of nearly nothing is nearly nothing.* What counts is the middle.
:::

There is a rule in it. For a small change the light grows by $\sigma N$ percent when the ozone falls by 1 percent. The exponent itself is the lever:

$$ \frac{\Delta I}{I} = -\frac{\sigma N}{\cos\theta}\cdot\frac{\Delta N}{N}. $$ {#eq:chp-lever}

At 305 nm the lever is 1.8, at 330 nm it is 0.06. Now you see why the news about ozone speak of one narrow strip of colours. Where the lever is long there is no light, and where there is much light the lever is short.

## A low Sun {#sec:chp-low-sun}

In the evening the light comes in flat. Its way through the ozone is longer by $1/\cos\theta$, and this factor stands in the exponent, too.

::: figure fig:chp-slant-way {fig=p9-12-slant-way width=1 interactive=slant-way}
The same layer and two ways through it. With the Sun 60° from straight above, the way is twice as long. On the web you move the Sun and read what is left at three colours. Computed for a flat Earth.
:::

At 60° the factor is 2. For the exponent this is the same as twice the ozone. The share of 305 nm goes from 0.163 to $0.163^2 = 0.027$. For 330 nm it goes from 0.94 to 0.89. So in the evening the light has lost most of its shorter ultraviolet and still has nearly all of the rest. The same Sun is another lamp at noon and at six.

*A number to be careful with.* An encyclopedia says that light of 290 nm is 350 million times weaker at the ground than above the air [@wikipediaozonelayer2026]. Our table gives a factor of 390,000 for the Sun straight above. Is one of them wrong? Not at all. The page does not say how high the Sun stood and how much ozone there was. In our table a Sun at 49° gives 330 million. When a number stands in an exponent, a factor without its angle and its column is only half a number.

*What we left out.* We counted only the light that is *taken*. Air also throws light aside, and it does so more strongly the shorter the wave is. This is Rayleigh light, and it makes the sky blue (@sec:ram-three-fates). At 320 nm about 6 photons of 10 change their direction at least once on the way down. Most of them still reach the ground, from all parts of the blue sky and not from the side of the Sun. So real light at the ground is a bit weaker than in our table and comes from everywhere. This is also why there is ultraviolet in the shade of a wall.

::: check chk:chp-low-sun
@fig:chp-check-low shows the share of one colour at the ground against the angle of the Sun, for 305 and for 320 nm.

1. Which curve is which?
2. At which angle is the light of the lower curve down to a quarter of its value at $\theta = 0$?
3. The ozone falls by 5 percent. For which angle does the light of 305 nm grow more, for 0° or for 60°?
4. Two hours before the Sun stands highest and two hours after it, the Sun is equally high. What does @eq:chp-share say about the two times?

::: figure fig:chp-check-low {fig=p9-12-check-low-sun width=1}
Two colours and the angle of the Sun. Computed for 348 Dobson units.
:::
:::

You can now say how much light of each colour there is on each floor. But light is not yet chemistry. *How many molecules does it break in a second?*
