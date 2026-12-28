---
title: A constant from nothing
---

Here comes the moment for which all this was built. We take four molecules, and no measured number about any of them. At the end stands an equilibrium constant. Then we open the book.

## Four gases {#sec:ens-four-gases}

$$ \ce{CO + H2O <=> CO2 + H2} $$

This is the *water-gas shift*. A works for ammonia runs it at a scale of tonnes, because it makes hydrogen from steam. (Carbon monoxide is a poisonous gas without a smell; we only compute with it.) P3 found its constant from tables (@sec:ext-k-water-gas), and P6 can find it from spectra. We are more daring: our inputs are the masses, the nuclear charges and the numbers of electrons.

::: figure fig:ens-gases-of-the-shift {fig=q2-06-gases-of-the-shift width=1}
@@caption gases-of-the-shift@@
:::

The reaction is a good case for a first try. Two molecules go in, two come out, so the large flights nearly cancel. All four are small and stiff, so no soft wave can hurt us. And for an electronic method it is a hard case, because the bonds on the two sides are of different kinds.

::: example ex:ens-gas-shift (From E to K)
@@example gas shift@@
:::

## Against the book {#sec:ens-against-the-book}

::: figure fig:ens-constant-against-temperature {fig=q2-06-constant-against-temperature width=1}
@@caption constant-against-temperature@@
:::

@@text constant: computed against Wagman 1945@@

## Where the misfit comes from {#sec:ens-misfit}

A constant is a poor place to look at an error. The factor by which $K_p$ is wrong changes with the temperature, although the mistake stays the same. So turn it into an energy:
$$ \delta(T) = \Delta G_\text{computed} - \Delta G_\text{measured} = -RT\ln\frac{K_\text{computed}}{K_\text{measured}}. $$ {#eq:ens-misfit}

Now plot $\delta$ against $T$. If only $\Delta E$ is wrong, $\delta$ is the same at each temperature, and you see a flat line. If the entropy is wrong, the line is tilted, and its slope is $-\delta S$. *One look separates the two.*

::: figure fig:ens-misfit-in-two-parts {fig=q2-06-misfit-in-two-parts width=1}
@@caption misfit-in-two-parts@@
:::

@@text misfit@@

::: figure fig:ens-move-the-energy {fig=q2-06-move-the-energy width=1 interactive=move-the-energy}
@@caption move-the-energy@@
:::

The lesson is worth a frame on the wall. *The thermochemistry is cheap and good. The energy is dear and bad.* This is why chemists compute the structure and the waves with a modest method, and then pay for one better energy at the same place.

::: figure fig:ens-three-methods {fig=q2-06-three-methods-one-constant width=1}
@@caption three-methods-one-constant@@
:::

@@text three methods@@

## How far to trust it {#sec:ens-how-far}

@@text how far@@

::: figure fig:ens-how-far-to-trust {fig=q2-06-how-far-to-trust width=1}
@@caption how-far-to-trust@@
:::

::: figure fig:ens-check-sign-of-misfit {fig=q2-06-check-sign-of-the-misfit width=1}
@@caption check-sign-of-the-misfit@@
:::

::: check chk:a-constant-from-nothing
1. In @fig:ens-check-sign-of-misfit a computed constant lies above the measured one at low temperature, and the two meet in the heat. Is the computed $\Delta E$ too low or too high?
2. $\Delta E$ is wrong by 5 kJ/mol. By which factor is $K_p$ wrong at 298 K, and at 1000 K?
3. Why does a wrong $s$ for one of the four gases give the same factor in $K_p$ at each temperature?
:::
