---
title: Reading a temperature
---

Turn @eq:bol-ratio round. If you know the gap and can count the molecules on both sides of it, you know the temperature:
$$ T = \frac{\varepsilon_j - \varepsilon_i}{k\,\ln(n_i/n_j)}. $$ {#eq:bol-read-t}

No glass tube has to touch the sample. Only light has to come from it. In this way chemists take the temperature of a flame, of a gas in a cold chamber, and of clouds between the stars.

## A ladder that you know: iodine {#sec:bol-iodine}

The bond of the molecule $\ce{I2}$ is weak and its atoms are heavy. So its steps are small, and it shakes also at room temperature (@ex:vib-who-shakes).

::: example ex:bol-iodine (A thousand molecules of iodine)
From the table of Huber and Herzberg the first step is 213.3 cm⁻¹ [@huberherzberg2026]. Divided by $k$ this is an energy of $\varepsilon/k = \qty{306.9}{K}$. At $T = \qty{298.15}{K}$ each step keeps
$$ \mathrm{e}^{-\qty{306.9}{}/\qty{298.15}{}} = \qty{0.357}{} $$
of the molecules. Of a thousand there are 643 on the lowest level, then 230, 82, 29, 10 and 6 on all higher ones (@fig:bol-iodine-ladder).

Now the other way round. A spectrum of another sample shows 300 molecules on the second level for each thousand on the first. Then
$$ \frac{\qty{306.9}{}}{\ln(1000/300)} = \qty{254.9}{}, $$
so this vapour had 255 K.

*Look back.* We took all steps as equal. The real ones of iodine get smaller by 0.6 % from step to step, and the third digit of the numbers would feel it.
:::

::: figure fig:bol-iodine-ladder {fig=p6-02-iodine-ladder width=1}
A thousand molecules of iodine on the ladder of their bond at 298 K, by the Boltzmann factor. Each dot is ten molecules.
:::

An energy divided by $k$ is a temperature, and this is a handy way to look at a ladder. It says when the ladder wakes up. Iodine has 307 K. Far below it everything is on the lowest level. Far above it many levels are full. For nitrogen the same number is 3352 K, and at 300 K one molecule in 71,000 is off the ground.

::: figure fig:bol-population-gap {fig=p6-02-population-against-gap width=1}
The Boltzmann factor against the gap divided by $kT$. The curve is the same for all molecules. The marks are the first steps of three bonds at 300 K.
:::

@fig:bol-population-gap is one curve for all of chemistry. Three places on it are worth keeping. At a gap of $0.7\,kT$ half is left. At $kT$ it is 37 %. At $4.6\,kT$ it is one in a hundred. For a gap of $10.3\,kT$, as for carbon monoxide at 300 K, you look for one molecule among 29,000.

## A thermometer between the stars {#sec:bol-cyanogen}

There is a small molecule, $\ce{CN}$, in the thin clouds between the stars. It has two atoms and turns. When starlight passes through a cloud, the molecules on the lowest level of turning take out one colour, and those on the next level take out another one beside it. So one can count both with a telescope.

The next level lies only a little higher. Radio waves of 2.64 mm carry a molecule from the lowest level to the next [@roth1993], and that is an energy of $\varepsilon/k = 5.45$ K. In a room this gap would be nothing. But how cold is it out there?

::: example ex:bol-cyanogen (How cold is a cloud?)
The next level has *three* states with the same energy, and the lowest has one. So by @eq:bol-ratio $n_1/n_0 = 3\,\mathrm{e}^{-\varepsilon/(kT)}$. In front of the star Zeta Persei the measured temperature is 2.79 K [@kaiser1990]. What did the astronomers count?
$$ 3\times\mathrm{e}^{-\qty{5.45}{}/\qty{2.79}{}} = \qty{0.425}{}. $$
On the next level there were 42 or 43 molecules for each hundred on the lowest. @fig:bol-two-numbers shows the way back.

*Look back.* This is a calculation backwards and no test, because the 2.79 K came from such a count. But look what it says about the method. At 2.6 K the number would be 0.369 and at 3.0 K it would be 0.488. So a count that is good to 2 % gives the temperature to about 0.03 K.
:::

::: figure fig:bol-two-numbers {fig=p6-02-two-lines-one-temperature width=1}
From two numbers to one temperature. The curve is the ratio of the molecules on the first two levels of turning of CN. Read from the measured ratio to the curve, and then down.
:::

Why just this temperature? The main store of these molecules is not the cloud, which is thin. It is a weak radiation that fills the whole sky. Collisions in the cloud add a little, and one must subtract that. In 1993 Katherine Roth, David Meyer and Isabel Hawkins did so for five clouds. They found 2.73 K, with an error of about 0.03 K. A satellite had measured the radiation itself, with 2.726 K [@roth1993]. (We read the abstracts of both papers.) Two atoms in the dark and an instrument in orbit tell the same temperature.

::: pitfall pit:bol-states-and-levels (States or levels?)
The Boltzmann factor belongs to one *state*. A level can have several states with one energy, and then you must count each. Forget the 3 in the example, and the same count gives 6.4 K, more than twice as much. In a table of levels look for the number of states first. Chapter 3 gives it the letter $g$.
:::

::: check chk:bol-read-temperature
@fig:bol-check-read shows the first levels of a molecule. One step is $\varepsilon/k = 200$ K. Read the temperature from two bars. Then take two other bars, and see if you get the same.
:::

::: figure fig:bol-check-read {fig=p6-02-check-read-temperature width=1}
The shares of the molecules on the first five levels of a ladder with equal steps. One step divided by $k$ is 200 K.
:::
