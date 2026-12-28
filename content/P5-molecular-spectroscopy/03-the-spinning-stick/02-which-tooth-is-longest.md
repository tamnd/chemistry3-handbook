---
title: Which Tooth Is Longest?
---

The teeth of a comb have equal distances. They do not have equal lengths. How strong a line is depends on how many molecules stand ready for it. So the lengths of the teeth tell you something new: how warm the gas is.

## Many directions, few molecules {#sec:rgd-two-factors}

A molecule with $J$ = 0 has one state. With $J$ = 1 it has three, with $J$ = 2 five, and in general $2J + 1$ (@fig:rgd-many-directions). Nature does not prefer one of them. So a higher level has more room, and this pulls the molecules up.

::: figure fig:rgd-many-directions {fig=p5-03-many-directions width=1}
How many states has each level? The arrow is the angular momentum, and each arrow of a group is one state. All arrows of a group have the same energy. A drawing.
:::

On the other side stands the energy. A state that lies higher by $E$ holds fewer molecules by the factor $\mathrm{e}^{-E/kT}$. Both together give the crowd in level $J$:
$$ N_J \propto (2J+1)\,\mathrm{e}^{-hc\tilde B J(J+1)/kT}. $$ {#eq:rgd-crowd}
The first factor grows slowly and for ever. The second falls, slowly at first and then steeply. Their product is a hill (@fig:rgd-two-factors).

::: figure fig:rgd-two-factors {fig=p5-03-two-factors-one-hill width=1}
More directions, fewer molecules in each, and a hill. The three curves belong to carbon monoxide at 100 K and are calculated. The hill has its top at $J$ = 4.
:::

::: example ex:rgd-crowd-of-co (The crowd of carbon monoxide)
At 100 K, which share of the molecules is in $J$ = 3, 4 and 5?

A guess first. Is the lowest level the fullest?

The sum. Divide $hc\tilde B$ by $k$, and you get a temperature: 2.766 K. So the energy factor is $\mathrm{e}^{-2.766\,J(J+1)/100}$.
$$ J=3:\ 7 \times \qty{0.7175}{} = \qty{5.02}{}, \qquad J=4:\ 9 \times \qty{0.5751}{} = \qty{5.18}{}, \qquad J=5:\ 11 \times \qty{0.4361}{} = \qty{4.80}{} . $$
The sum of these numbers over *all* levels is 36.5. So the shares are 13.8, 14.2 and 13.1 percent.

*What this means:* the top is at $J$ = 4, and it is flat. The lowest level holds only $1/36.5$, or 2.7 percent. At 298 K the top is at $J$ = 7 with 8.3 percent (@ex:vib-most-frequent-turn). In a cloud with 10 K it is at $J$ = 1 with 43 percent.
:::

The number 36.5 is worth a second look. It is the sum over states, and it says how many states the molecules use. For a stick you can write it down at once.

::: example ex:rgd-count-of-states (How many states count?)
How many turning states does carbon monoxide use at 298 K?

The sum. If the levels lie close to each other, the sum over $J$ becomes an area. With $x = J(J+1)$ it is
$$ \sum_J (2J+1)\,\mathrm{e}^{-\theta J(J+1)/T} \approx \int_0^\infty \mathrm{e}^{-\theta x/T}\,\mathrm{d}x = \frac{T}{\theta}, \qquad \theta = \frac{hc\tilde B}{k} = \qty{2.766}{}\ \mathrm{K}. $$
At 298 K this is 107.7. Adding all the terms one by one gives 108.1.

*What this means:* the thermal energy $kT$ is as large as 108 states can use. At 10 K the short formula gives 3.6 and the true sum is 4.0. The area is a bad picture when only a few levels count.
:::

You can watch the hill move in @fig:rgd-hill-of-co. A warmer gas has a broader and lower hill, and its top goes to higher $J$. It goes slowly: four times the temperature gives about twice the $J$.

::: figure fig:rgd-hill-of-co {fig=p5-03-hill-of-co width=1 interactive=hill-of-co}
The crowd of carbon monoxide at 10, 20, 100, 298 and 1000 K. The numbers are calculated with @eq:rgd-crowd, and the points of each hill add up to 100 percent.
:::

## The longest tooth is not where the crowd is {#sec:rgd-longest-tooth}

Now a trap. The most crowded level at 298 K is $J$ = 7. So the strongest line starts from $J$ = 7. Does it?

It does not. The strongest radio line of warm carbon monoxide starts from $J$ = 12. Three things decide how much of the light a line takes, and the crowd is only the first.

::: derivation der:rgd-strongest (From the crowd to the longest tooth)
*The crowd.* The level $J$ holds a share proportional to $(2J+1)\,\mathrm{e}^{-\theta J(J+1)/T}$.

*The strength of one molecule.* For the step from $J$ to $J+1$ the square of the transition dipole, summed over the directions, is $\mu^2(J+1)/(2J+1)$ for each molecule. The factor $2J+1$ goes away against the one of the crowd. A photon with a higher frequency is taken more easily, in proportion to $\nu$, and $\nu$ is proportional to $J+1$. So far we have two factors $J+1$.

*What comes back.* The light also pushes molecules down from $J+1$ to $J$, and each of them gives a photon back. Only the surplus of the lower state counts: $1 - \mathrm{e}^{-h\nu/kT}$. Radio photons are small against $kT$, so the two states are almost equally full. The surplus is only about $h\nu/kT$, and this is a third factor $J+1$.

Together a line has the strength
$$ S_J \propto (J+1)^3\,\mathrm{e}^{-\theta J(J+1)/T} \qquad (h\nu \ll kT). $$ {#eq:rgd-strength}
The top of the crowd lies where the slope of $(2J+1)\,\mathrm{e}^{-\theta J(J+1)/T}$ is zero. This gives $2J+1 = \sqrt{2T/\theta}$, or
$$ J_\text{crowd} = \sqrt{\frac{T}{2\theta}} - \frac12 . $$ {#eq:rgd-top-of-crowd}
The top of @eq:rgd-strength lies near
$$ J_\text{line} + 1 \approx \sqrt{\frac{3T}{2\theta}} . $$ {#eq:rgd-top-of-line}
It is farther out by about $\sqrt3$.
:::

For 298 K the two formulas give 6.8 and 11.7, so the crowd is at 7 and the longest tooth starts from 12. At 100 K the crowd is at 4 and the longest tooth starts from 6. At 20 K they are at 1 and 2.

This holds for lines that *take* light, seen against a warm lamp. A telescope that hears a cold cloud shine meets other factors, but the idea is the same: the crowd, the strength of one molecule, and the way back.

::: figure fig:rgd-heights {fig=p5-03-heights-of-the-teeth width=1}
The comb of carbon monoxide at 20 K and at 298 K. The teeth stand at the same places, and only their lengths change. The mark shows the line that starts from the most crowded level. Calculated with the full surplus, and in each comb the longest tooth has the length 1.
:::

## A thermometer that nobody touches {#sec:rgd-thermometer}

So the places of the teeth say *what* turns, and their lengths say *how warm* it is. Two teeth are enough. Take their ratio, and all that belongs to the amount of gas goes away. What stays is $T$. This is how one learns the temperature of a cloud to which nobody can travel.

There are two traps. If a line is so strong that the gas lets nothing through at its place, the tooth cannot grow any more, and the ratio lies. And a gas must have shared its energy among its molecules by collisions. In the thinnest clouds this takes so long that the turning is colder than the flying.

::: check chk:rgd-colder-or-warmer
@fig:rgd-check-temperature shows two combs of the same gas, carbon monoxide.

1. Which comb belongs to the colder gas?
2. From which $J$ does the longest tooth of comb A start? The first tooth starts from $J$ = 0.
3. Do the teeth of the warmer gas stand at other places?
4. Another gas has a $\tilde B$ that is four times as small. At the same temperature, does its longest tooth start from a smaller or a larger $J$?
:::

::: figure fig:rgd-check-temperature {fig=p5-03-check-colder-or-warmer width=1}
For @chk:rgd-colder-or-warmer. Two combs of carbon monoxide at two temperatures, calculated. In each comb the longest tooth has the length 1.
:::
