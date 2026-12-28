---
title: One curve for three fluxes
---

A stream rubs at a wall, cools it and dries it. You could measure each of the three with an instrument of its own. Do you need all three?

## One parcel, three loads {#sec:cnv-one-parcel}

Watch one eddy near the wall. It brings a parcel of water from the middle of the pipe. The parcel is fast, it is cold, and it has little sugar in it. It touches the quiet layer for a moment and leaves again. What did it carry? It gave away some of its push, it took some heat, and it took some sugar. One parcel, three loads (@fig:cnv-three-fluxes-one-pipe).

::: figure fig:cnv-three-fluxes-one-pipe {fig=t2-05-three-fluxes-one-pipe width=1}
The same wall and the same eddies, three times. Push goes from the stream into the wall, heat goes from the warm wall into the stream, and molecules go from the wet or sweet wall into the stream.
:::

Put a number to it. Each flux is a speed times a load. For heat the load of one cubic metre is $\rho c_p\,\Delta T$. So $h/(\rho c_p)$ is a speed. In our pipe it is 0.70 mm/s. It is as if each second a layer of 0.70 mm of water went from the middle to the wall and took the temperature of the wall. For push the load of one cubic metre is $\rho\bar u$, and the speed is $\tau_\mathrm s/(\rho\bar u) = \tfrac f8\bar u$, that is 2.7 mm/s. For molecules the speed is $k$.

The three speeds are not equal. The eddies are the same for all, but the quiet layer at the end of the way is not. Heat crosses it more slowly than push when $\mathrm{Pr}$ is above 1. Measured values show that a power of two thirds makes this good.

$$ \frac f8 \;\approx\; \frac{h}{\rho c_p\bar u}\,\mathrm{Pr}^{2/3} \;\approx\; \frac{k}{\bar u}\,\mathrm{Sc}^{2/3} . $$ {#eq:cnv-analogy}

This is the analogy of the three fluxes, or **transport analogy**. The two terms on the right have the short name $j$. It is a correlation too, and it holds for the *friction at a smooth wall* in turbulent flow. In one sentence: who knows one of the three knows the other two.

::: figure fig:cnv-common-curve {fig=t2-05-common-curve width=1}
One curve for three fluxes. The points are $f/8$ from the friction in five pipes with water and air [@stantonpannell1914]. The line is $j$ from the correlation for heat, @eq:cnv-pipe. Nobody has moved the line to the points. They lie between 5 % below it and 17 % above it.
:::

Our pipe shows it. From the friction, $f/8$ = 0.0033. From the heat, $j$ = 0.0032. The first was measured with a pressure gauge and the second with thermometers.

::: example ex:cnv-friction-to-heat (Heat from a pressure gauge)
A gauge at the pipe of @ex:cnv-one-pipe says that the wall holds the water back with $\tau_\mathrm s$ = 2.1 Pa. What is $h$?

First the friction factor: $f/8 = \tau_\mathrm s/(\rho\bar u^2) = 2.1/(998\times0.80^2)$ = 0.0033. Then @eq:cnv-analogy, solved for $h$:
$$ h = \frac f8\,\rho c_p\bar u\,\mathrm{Pr}^{-2/3} = \qty{0.0033}{}\times998\times4180\times\qty{0.80}{}\times\qty{0.273}{} = \qty{3000}{W/(m^2 K)} . $$

*Look back.* The curve for heat gave 2900. Nobody has warmed the pipe.
:::

## A proof that hangs on a wall {#sec:cnv-wet-cloth}

There is a small instrument that lives from the analogy. Two equal thermometers hang side by side in moving air. One has a sleeve of wet cloth. It shows a lower temperature, and it stays there (@fig:cnv-wet-and-dry-thermometer). This temperature is the **wet-bulb temperature** [@wikipediawetbulb2026].

::: figure fig:cnv-wet-and-dry-thermometer {fig=t2-05-wet-and-dry-thermometer width=1}
Two thermometers in the same wind. The cloth sucks water from a small cup. In air of 25 °C with a relative humidity of 50 percent the wet one shows 17.6 °C in our model.
:::

Why does it stop at 17.6 °C? Two fluxes meet at the cloth. Water evaporates, and this takes heat out of the cloth. So the cloth gets colder than the air, and now heat flows from the air into it. The colder it gets, the more heat comes in and the less water goes off. At one temperature the two are equal, and nothing changes any more (@fig:cnv-two-fluxes-balance). This is a steady state and no equilibrium, for the water goes on evaporating.

::: figure fig:cnv-two-fluxes-balance {fig=t2-05-two-fluxes-balance width=1}
The two fluxes at the cloth against its temperature, for air of 25 °C and 50 percent. The heat that comes in falls with the temperature, and the heat that the vapour takes away climbs. They cross at 17.6 °C. Computed, with $h$ = 40 W/(m² K).
:::

::: derivation der:cnv-wet-bulb (The balance at the wet cloth) {lean="none: a balance of two correlations"}
1. The heat that comes in for each square metre is $h\,(T - T_\mathrm w)$.
2. The water that leaves has the flux $k\rho\,(\omega_\mathrm w - \omega)$. Here $\omega$ is the humidity ratio of the air (@def:vap-humidity-ratio), $\omega_\mathrm w$ is the one of moist air right at the cloth, where the air is full of vapour, and $\rho$ is the density of the air. Each kilogram of it takes the heat $\Delta_\mathrm{vap}h$.
3. In the steady state both are equal: $h\,(T - T_\mathrm w) = k\rho\,\Delta_\mathrm{vap}h\,(\omega_\mathrm w - \omega)$.
4. The analogy gives $h/k = \rho c_p\,(\mathrm{Sc}/\mathrm{Pr})^{2/3}$. Put it in. The density falls out, and so does the speed of the air:
$$ T - T_\mathrm w = \frac{\Delta_\mathrm{vap}h}{c_p\,(\mathrm{Sc}/\mathrm{Pr})^{2/3}}\,(\omega_\mathrm w - \omega) . $$ {#eq:cnv-wet-bulb}
:::

Look at what is *not* in this equation. There is no speed, no size of the thermometer and no $h$. A faster wind brings more heat and takes more vapour, both by the same factor. So the instrument shows the same in a breeze and in a storm, and nobody has to measure the wind. Without the analogy this would be a wonder.

For water in air $\mathrm{Sc}$ is 0.61 and $\mathrm{Pr}$ is 0.71. The factor is 0.90, so near to 1 that it is easy to forget. For other pairs it is not. For the vapour of a heavy solvent $\mathrm{Sc}$ is about 2.

::: example ex:cnv-wet-cloth (Three days in summer)
The equation has $T_\mathrm w$ on both sides, because $\omega_\mathrm w$ belongs to it. So guess, compute the two sides, and guess again. For 25 °C and 50 percent $\omega$ is 0.0099. Try 17.6 °C. There water has the vapour pressure 2.01 kPa [@iapws2012], so $\omega_\mathrm w$ is 0.0126, and the difference is 0.00273. The heat side gives $1006\times0.90\times7.4$ = 6700 J for each kilogram of air, and the water side $2.46\times10^6\times0.00273$ = 6700 J. The guess was right.

| Air | Humidity | Wet cloth |
| ---: | ---: | ---: |
| 25 °C | 50 % | 17.6 °C |
| 35 °C | 20 % | 18.2 °C |
| 35 °C | 80 % | 31.7 °C |

*Look back.* On a hot dry day the cloth is as cool as on a mild day. On a hot wet day it is of little use. A wet towel on a jug helps in a desert and not in a rain forest.
:::

::: figure fig:cnv-wet-bulb {fig=t2-05-wet-bulb width=1 interactive=cnv-wet-bulb}
The temperature of the wet cloth for air of 15, 25, 35 and 45 °C, against the relative humidity. Computed with @eq:cnv-wet-bulb. On screen two sliders set the air, and the two fluxes at the cloth follow.
:::

A chart of moist air has nearly the same numbers. It is drawn for another process, in which a stream of air gets full of vapour without any heat from outside. That balance is @eq:cnv-wet-bulb with the factor 1, and it gives 17.9 °C in place of 17.6 °C. For water in air the two temperatures are close by luck, because $\mathrm{Sc}$ and $\mathrm{Pr}$ are close.

## Where the curve ends {#sec:cnv-limits}

The analogy speaks about parcels that touch a wall. Three cases do not fit.

*A body with a wake.* Behind a ball in a wind there is a region of slow and wild air. The pressure behind the ball is lower than in front of it, and this pulls the ball back. This pull is a drag, and no parcel at the wall carries it (@fig:cnv-where-the-analogy-fails). So the total drag tells you nothing about $h$. Heat and molecules still go together.

::: figure fig:cnv-where-the-analogy-fails {fig=t2-05-where-the-analogy-fails width=1}
On the left a flat plate along the wind: all the drag is friction, and the analogy holds. On the right a ball: most of the drag is a pull of the pressure in the wake.
:::

*A smooth flow in a pipe.* There are no eddies. The friction is $f = 64/\mathrm{Re}$, and for a long pipe with a wall of one temperature theory gives $\mathrm{Nu}$ = 3.66 at each speed [@lienhard2024]. For air at $\mathrm{Re}$ = 1000 the friction part is 0.0080 and $j$ is 0.0041. That is wrong by a factor of two.

*A liquid metal.* It conducts so well that $\mathrm{Pr}$ is near 0.01. Heat needs no eddies there, and it runs ahead of the push. The curve was never measured for this.

Rough walls belong on the list too. Little bumps catch the stream and raise the friction more than the heat.

::: check chk:one-curve-for-three-fluxes
1. Why does the wet thermometer show the same value when the wind gets twice as fast?
2. The relative humidity is 100 percent. What does the wet thermometer show, and why?
3. In a smooth pipe with turbulent air $f$ is 0.024. How large is $j$ for heat, and how large is it for water vapour from a wet wall?
4. A friend measures the wind force on a ball and computes $h$ from it. Is the result too large or too small?
:::
