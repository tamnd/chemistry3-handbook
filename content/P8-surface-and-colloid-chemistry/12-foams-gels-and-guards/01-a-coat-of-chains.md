---
title: A Coat of Chains
---

Two grains of soot meet in water. Nothing stops them, their surfaces touch, and the pull at a small gap holds them for good. *The cheapest guard would be one that never lets them come so near.* How thick must it be?

## Keep your distance {#sec:fom-keep-distance}

You know the pull. For two balls it goes with one over the gap (@law:dlv-hamaker). At a wide gap it is there, too, but a push from the water parts the grains again, for each such push is worth about $k_\mathrm{B}T$. So the pull is only a danger where it is larger than $k_\mathrm{B}T$.

::: figure fig:fom-look-here {fig=p8-12-look-here-first width=1}
Two grains with coats, drawn to scale: radius 100 nm, coat 10 nm. The gap between the grains cannot get much smaller than two coats, however the water pushes.
:::

::: example ex:fom-coat (How thick is thick enough?)
*Question.* Grains of radius $r$ wear a coat of thickness $L$ that cannot be pressed together. How large must $L$ be so that the pull never gets above $k_\mathrm{B}T$?

*Plan.* The smallest gap is two coats, $h = 2L$. Put this into @eq:dlv-pull.

*Work.*
$$ \frac{A_\mathrm{H}\,r}{12 \times 2L} < k_\mathrm{B}T \qquad\text{gives}\qquad L > \frac{A_\mathrm{H}\,r}{24\,k_\mathrm{B}T} . $$ {#eq:fom-coat-needed}
We take $A_\mathrm{H} = \qty{9.0e-21}{J}$ from Chapter 11, a value for latex, and 25 °C, where $k_\mathrm{B}T = \qty{4.12e-21}{J}$. A grain with $r = 100$ nm needs a coat of 9 nm. With 250 nm it needs 23 nm, and with 500 nm it needs 46 nm.

*Check.* The factor $A_\mathrm{H}/24k_\mathrm{B}T$ is 0.09. So the coat must be about a tenth of the radius, and all three numbers are.

*What it means.* A coat that is good for a small grain is too thin for a large one. Ten nanometres is no wall. It is the size of a coiled chain molecule.
:::

A tenth of the radius sounds like much, but look at the mass. A chain coat is mostly water. Ten nanometres around a grain of 100 nm, filled to one tenth with chains, weigh about as much as three percent of the soot.

## Why chains push {#sec:fom-why-chains-push}

A chain in water is no stiff rod. It bends and turns at each joint, and it takes on a new shape many times in each millionth of a second. Now fasten one end of it to a grain. The other end goes on wandering about. A crowd of such chains is a layer that is soft and full of water, and still another grain bounces off it. Why?

::: figure fig:fom-coats-touch {fig=p8-12-coats-touch width=1}
Two coats meet. In the place where they overlap there are twice as many pieces of chain in the same water. Blue arrows: water goes in and pushes the grains apart.
:::

Look at the place where two coats overlap (@fig:fom-coats-touch). There is more chain in it than anywhere else, and so less water. Water goes from where there is much of it to where there is less. It is the pressure of osmosis again (@def:osm-osmotic-pressure), and this time no wall is needed, for the chains cannot leave. They are tied. *And the chains lose freedom.* A coil that is squeezed has fewer shapes to choose from, and that costs, too.

::: definition def:fom-steric (Steric stabilization) {lean="none: a definition"}
**Steric stabilization** keeps grains, drops or bubbles apart by a layer of long molecules at their surface. When two layers meet, the crowded chains draw water in between and push the surfaces apart. *Steric* comes from the Greek word for solid and means that it is a matter of room.
:::

How strong is the push? We can estimate it, with one new number.

::: theorem thm:fom-coat-push (The push of two coats) {lean="none: an estimate from a model of evenly filled coats"}
Two grains of radius $r$ wear coats of thickness $L \ll r$, evenly filled to the share $\varphi$ with chains. At a gap $h < 2L$ their energy is about
$$ V_\mathrm{coat}(h) = 4\pi\,r\,\frac{\varphi^2}{v_\mathrm{w}}\left(\tfrac12-\chi\right)\left(L-\tfrac{h}{2}\right)^2 k_\mathrm{B}T . $$ {#eq:fom-coat-push}
Here $v_\mathrm{w} = 0.030\ \mathrm{nm^3}$ is the volume of a water molecule. The number $\chi$ (chi) says how the chain gets on with the water: below one half it likes the water better than its own kind, above one half it does not.
:::

::: derivation
*The place where they overlap.* Two balls of radius $r+L$ share a lens. For $L \ll r$ its volume is $2\pi r\left(L-\tfrac{h}{2}\right)^2$.

*What the lens costs.* In a thin solution of chains, the energy that comes from pairs of chain pieces is $\left(\tfrac12-\chi\right)\varphi^2k_\mathrm{B}T/v_\mathrm{w}$ for each unit of volume. We take this from the theory of polymer solutions [@shvets2020]. Pairs need two, so it goes with the square. In the lens the share is $2\varphi$, which costs $4\varphi^2$. Before, the two coats had this chain in two lenses with the share $\varphi$ each, and that cost $2\varphi^2$. The difference is $2\varphi^2$.

*Multiply.* $2\pi r\left(L-\tfrac{h}{2}\right)^2 \times 2\varphi^2\left(\tfrac12-\chi\right)k_\mathrm{B}T/v_\mathrm{w}$ is @eq:fom-coat-push.
:::

Put in $r = 100$ nm, $L = 10$ nm, $\varphi = 0.1$ and $\chi = 0.45$. The coats touch at a gap of 20 nm. At 19 nm the push is 5 $k_\mathrm{B}T$, at 18 nm 21, and at 15 nm 130. *So it is hardly a hill. It is a wall.* One nanometre into the coat is as far as a grain gets.

## No salt in the formula {#sec:fom-no-salt}

Look once more at @eq:fom-coat-push and search for the salt. There is none. In Chapter 11 the salt stood in the exponent, and a spoonful of it changed everything. Here the push comes from chains and water. The common chains for this have no charge, and then ions have nothing to hide.

::: figure fig:fom-coat-against-charge {fig=p8-12-coat-against-charge width=1}
Two model grains of radius 100 nm in water with as much salt as the sea, 0.7 mol/L. The red line is the energy with a charge of 30 mV and no coat: downhill all the way. The green line is the same grain with a coat of 10 nm and $\chi = 0.45$. Dotted: the charge in water with 0.01 mol/L, where it still made a hill. Computed.
:::

In the sea the hill of 47 $k_\mathrm{B}T$ is gone. The coated grain has only a shallow place at a gap of 20 nm, 0.9 $k_\mathrm{B}T$ deep. A grain that falls into it is out again at once.

The best known guard of this kind is in your fridge. The balls of casein in milk are about 200 nm wide, and on them stands a layer of loose chain ends, about 7 nm thick (@sec:egg-ball-with-hair). These hairs do have charges. But the ions in milk stand at 5 to 40 mmol/L each [@wikipediamilk2026], so a cloud in milk is only about 1 nm thick, and still the balls do not clump. *What keeps them is above all the room that the hairs take.*

::: figure fig:fom-milk-guard {fig=p8-12-milk-guard width=1}
The edge of a ball of casein, to scale: the hair is 7 nm long, and the cloud of ions in milk is about 1 nm thick. The hair reaches far out of the cloud. Beside it, what an enzyme of cheese does.
:::

You can take the guard away with a pair of scissors. The enzyme of cheese cuts the hairs off, and the milk that stood for days turns into curd in minutes (@sec:egg-ball-with-hair).

## How a coat fails {#sec:fom-coat-fails}

A coat does not care about salt. Then what does it care about? Look at the formula once more.

::: figure fig:fom-coat-lets-down {fig=p8-12-coat-lets-down width=1}
Left, water that the chains like. Right, water that they do not like: they lie down on the grain and stick to one another.
:::

- *Bad water.* If $\chi$ goes above one half, the sign turns. The chains now like one another more than the water, the coats fall flat, and two coats *pull*. For many chains some other liquid in the water does this, for others warmth or a lot of a special salt. It goes as suddenly as a melting point.
- *Too thin.* @eq:fom-coat-needed tells you how thin is too thin.
- *Gaps.* A grain with half a coat has bare places. When two bare places meet, nothing guards them.
- *Too few chains for too many grains.* A long chain can sit on two grains at once and tie them together. So a little gum can be worse than none. Waterworks do this on purpose to make dirt sink.
- *Torn off.* A chain that only lies on the grain can come off. So the best guards have one end that hates the water and holds on, and one that loves it and stands out. *This is a soap once more, with a long, long head.*

And why did the ink of the scribe not sink? Now you can say it. The chains of the gum sit on the soot and stand out into the water. Two grains cannot come near enough to hold each other, and single grains fall slowly (Chapter 10). When the ink is dry, one can rub the cake with water, and the grains come apart again. *Without the gum they would have touched, and touched for ever.* We have this picture from the theory. The source on the inks says that gum was in them and not how its chains sit [@rabin2021].

::: figure fig:fom-check-coat {fig=p8-12-check-salt-and-coat width=1}
For the check: three glasses with the same grains. In the first they have a charge, in the second a coat without a charge, in the third a coat that is too thin. In each one somebody stirs a spoonful of table salt.
:::

::: check chk:fom-coat (Check yourself)
1. In which of the three glasses of @fig:fom-check-coat will the grains lie at the bottom tomorrow?
2. A coat of 10 nm keeps grains of 100 nm radius apart. Is it enough for grains of 1 µm radius?
3. The same coat has $\chi = 0.45$ at 20 °C and $\chi = 0.55$ at 60 °C. What do you see in the glass when it is warmed?
4. In @eq:fom-coat-push the share of chain has the power two. Why not one?
:::
