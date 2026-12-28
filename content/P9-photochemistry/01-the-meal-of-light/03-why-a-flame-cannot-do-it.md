---
title: Why a Flame Cannot Do It
---

Molecules push each other all the time. Some of them get much more than their share by chance, and that is how ordinary reactions start. *So why not wait until chance hands out a blue photon's worth?*

## One among many {#sec:mea-one-among-many}

Picture a thousand molecules in a glass of water at room temperature, and one of them is a dye. Each one has a few $RT$, and with every push a little of it changes hands. Now a blue photon comes, and the dye takes it (@fig:mea-crowd).

::: figure fig:mea-crowd {fig=p9-01-one-molecule-in-a-cold-crowd width=1 interactive=one-molecule-in-a-cold-crowd}
A cold crowd just after one of them took a blue photon. The grey ones have a few $RT$ each. The one with the star is the dye, and it has 107 $RT$ more. The picture is a sketch.
:::

This is the picture to keep from this chapter. The *water* is not hot. A thermometer in the glass shows nothing. But one molecule has more energy than its neighbours can hope for. A flame would have to make everybody hot to give one of them so much. *Light can make one molecule rich in a crowd that stays poor.*

## Waiting for luck {#sec:mea-waiting-for-luck}

How rare is it that chance does the same? The share of the molecules with at least the energy $E$ is about $\mathrm{e}^{-E/(RT)}$ (@eq:fas-fraction-above). So put in the energy of a photon.

::: example ex:mea-no-flame (The same energy from warmth)
*Question.* Take 240 kJ/mol, the energy of a photon of blue-green light and nearly the price of a Cl-Cl bond. Which share of the molecules has so much at 25 °C? Which share has it at 1200 K, in a flame?

*Plan.* Compute $E/(RT)$ and then the power of e.

*Work.* At 298 K, $E/(RT) = 240/2.479 = 96.8$, and $\mathrm{e}^{-96.8} = 9 \times 10^{-43}$. At 1200 K, $RT$ is 9.98 kJ/mol. Then $E/(RT) = 24.1$, and $\mathrm{e}^{-24.1} = 4 \times 10^{-11}$.

*Check.* The temperature is four times as high, so the exponent is a quarter: $96.8/4.02 = 24.1$. That fits.

*What it means.* At 25 °C you would need $1.1 \times 10^{42}$ molecules to find one of them with so much. That is a cube of water with sides of 32 km. In a glass there is nobody. In a flame it is one molecule in 28 billion.
:::

Go one step further and turn the question round. *How hot would it have to be, so that each molecule has such energy as its everyday share?* For that $RT$ itself must be as large as a mole of photons. For light of 700 nm it is $T = 170\,900/8.314 = 20\,600$ K. For 450 nm it is 32,000 K. No flame comes near this, and long before it no molecule would be left.

::: figure fig:mea-share {fig=p9-01-share-against-temperature width=1}
Which share of the molecules has the energy of a photon, against the temperature. Each step down on the scale is a factor of a million million. Computed from @eq:fas-fraction-above for photons of 700 nm and of 450 nm.
:::

Here is the reason in one sentence. *Heat gives a little to everybody, and light gives much to one.* If you want one molecule in a million to have the energy of a blue photon, you need about 2300 K for all of them. The light does it at room temperature, and it can do it in milk, in a leaf and in an eye. None of these would live through the flame.

## Stairs or a lift {#sec:mea-stairs-or-lift}

There is one more difference, and it decides which products come out.

::: figure fig:mea-stair {fig=p9-01-stair-or-lift width=1}
Two ways up. With warmth a molecule climbs by many small kicks, and it falls back just as often. It leaves by the lowest door. A photon lifts it past all these doors in one go.
:::

A molecule in a flame climbs by many small kicks. On its way up it passes the easiest reaction first, and it takes this exit nearly always. So warmth favours the *weakest* place of a molecule. A photon does not pass by the lower doors. It puts the molecule into an excited state, and what is easy from there is not what was easy before. Some shapes that no oven gives come out of the light with ease. Chapter 11 has rings of this kind.

So light is no better oven. It is another entrance.

## Hot for a moment {#sec:mea-hot-for-a-moment}

Is there no warmth in the story at all? There is, and it comes later. Most excited molecules never react. In the end their energy becomes ordinary motion, first in the molecule itself and then in the neighbours.

::: example ex:mea-shared-out (How hot is one molecule?)
*Question.* Anthracene is a flat molecule of 24 atoms. It takes a photon of 375 nm, which is 319 kJ/mol, and all of this energy spreads over its own vibrations. How much hotter is it for a moment?

*Plan.* A molecule with $N$ atoms has $3N - 6$ vibrations. Give each of them its full classical share $R\,\Delta T$, and compute $\Delta T$.

*Work.* There are $3 \times 24 - 6 = 66$ vibrations. So $\Delta T = 319\,000/(66 \times 8.314) = 581$ K.

*Check.* This is a lower limit. Stiff vibrations take less than their full share at such temperatures. Fewer takers mean that each one gets more, so the real molecule is hotter.

*What it means.* For a moment the molecule is as hot as if it came out of an oven of more than 800 K. The liquid around it does not notice.
:::

How long is a moment? The neighbours take the energy away by touching. In a liquid this takes a time of the order of picoseconds, and Chapter 2 has measured values. The curve in @fig:mea-hot is a model with a time that we chose.

::: figure fig:mea-hot {fig=p9-01-hot-for-a-moment width=1}
A hot molecule in a cold liquid, model. The start is the 581 K of the example. The time to cool to 37 percent, 10 ps, is our choice for the drawing.
:::

So the light does warm the glass in the end, a tiny bit for each photon. When all light is taken and nothing else happens, all of its energy ends as warmth. But this is the *last* act. By then the photochemistry has happened or has not.

::: check chk:mea-hotter-lamp
1. In @fig:mea-check-lamp the lamp becomes brighter from A to B, and bluer from A to C. In which step does one molecule get more energy?
2. By which factor does the share $\mathrm{e}^{-E/(RT)}$ of 240 kJ/mol grow from 298 K to 1200 K? Give only the power of ten.
3. A cup of tea has a temperature of 60 °C. Why does the tea not glow blue, though its molecules have a lot of energy in total?
4. Why does warmth mostly break the weakest bond of a molecule, while light need not do so?

::: figure fig:mea-check-lamp {fig=p9-01-check-hotter-lamp width=1}
Three lamps, invented. Each arrow is a million million photons in a second, and its length is the energy of one photon.
:::
:::

We have used the word "takes" for the photon many times. *Is there a law for this?*
