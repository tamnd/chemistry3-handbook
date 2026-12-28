---
title: A Rate Made of Sunlight
---

Chapter 1 had two questions for a molecule in the light. *Did it take a photon? And what did the photon do then?* With one lamp and one colour that is enough. The Sun is a lamp with all colours at once, and the molecule answers each of them differently. We need a sum.

## Three numbers for each colour {#sec:chp-three-numbers}

Take one molecule of ozone and one second. For a narrow strip of colours ask three things, and each has a number that somebody has measured.

*How many photons come by?* This is the flux $F$: the photons that go through one square centimetre in one second, from all sides. On its way down the light loses some, so $F$ depends on the height.

*How large is the target?* This is the shadow $\sigma$, the cross section. Multiply it by the flux, and you have the hits for one molecule in a second.

*How often does a hit do it?* This is the quantum yield $\Phi$ of the event, a number from 0 to 1 (@def:glw-quantum-yield).

The product of the three is the chance that this strip of light does the event with this molecule in one second. Now go to the next strip. A photon of 310 nm knows nothing of a photon of 305 nm, so the chances add up.

::: law law:chp-rate-of-light (The rate constant of light) {evidence=lab:chp-a-rate-by-hand lean="none: the way to it is @der:chp-rate-of-light"}
Light with the photon flux $F_\lambda$ for each nanometre falls on molecules that have the cross section $\sigma(\lambda)$. The event has the quantum yield $\Phi(\lambda)$. Then each molecule does the event with the rate constant
$$ J = \int \sigma(\lambda)\,\Phi(\lambda)\,F_\lambda(\lambda)\,\mathrm{d}\lambda, $$ {#eq:chp-j}
and the rate is $J$ times the concentration of the molecules. The unit of $J$ is s⁻¹.
:::

::: derivation der:chp-rate-of-light (One molecule, one second) {lean="none: a product of three measured numbers and a sum over the colours"}
1. Take a strip of colours of the width $\Delta\lambda$. In one second $F_\lambda\,\Delta\lambda$ photons pass through each square centimetre.
2. A molecule takes each photon that would go through the area $\sigma$ (@def:wlt-cross-section). So in one second it takes $\sigma F_\lambda\,\Delta\lambda$ photons. The number is far below 1, and we read it as a chance.
3. *Second law of photochemistry:* one photon excites one molecule (@law:mea-one-photon-one-molecule). So this is also the chance to be excited.
4. A part $\Phi$ of the excited molecules does the event. The chance for it is $\sigma\Phi F_\lambda\,\Delta\lambda$.
5. Add all strips, and let them get narrow. The sum becomes the integral.

*Where it can fail.* Step 2 needs a molecule that is not in the shadow of others. In air this is taken care of in $F_\lambda$, which is the light at the place of the molecule. Step 3 needs ordinary light. Sunlight is ordinary, and it is far from a strong laser.
:::

A chemist would call $J$ a rate constant of first order. It works like the $k$ of a decay: the lifetime is $1/J$. But it is no constant of nature. $J$ belongs to a molecule *and* a place *and* an hour. A cloud changes it.

## From three curves to one hill {#sec:chp-hill}

Look at the three curves for one event at the ground: ozone breaks, and one of the two pieces is an oxygen atom with extra energy. That atom has Section 4 for itself.

::: figure fig:chp-three-curves {fig=p9-12-three-curves-one-rate width=1 interactive=three-curves-one-rate}
Three curves and their product, for ozone at the ground. The photons grow to the right, the shadow shrinks, and the yield falls off a cliff. Only in a narrow strip near 305 nm are all three there. On the web you choose the height and the amount of ozone. Computed from measured tables [@wmo1985; @noaa1976; @demore1997].
:::

Left of 295 nm the target is large and nearly every hit works, but there is no light. Right of 320 nm there is plenty of light, but the target is small and the hits do nothing. Between them stands a hill. Its area is $J$.

::: figure fig:chp-area {fig=p9-12-area-is-the-rate width=1}
The area is the rate. Each block is one row of the table below. The blocks between 303 and 312 nm make two thirds of the sum.
:::

| Strip in nm | Photons at the ground, for each cm² and second | Shadow in cm² | Yield | Product in s⁻¹ |
| :--- | ---: | ---: | ---: | ---: |
| 289.9 to 298.5 | $1.01\times 10^{12}$ | $6.30\times 10^{-19}$ | 0.95 | $0.06\times 10^{-5}$ |
| 298.5 to 303.0 | $1.31\times 10^{13}$ | $3.43\times 10^{-19}$ | 0.95 | $0.43\times 10^{-5}$ |
| 303.0 to 307.7 | $7.51\times 10^{13}$ | $1.85\times 10^{-19}$ | 0.93 | $1.29\times 10^{-5}$ |
| 307.7 to 312.5 | $1.98\times 10^{14}$ | $9.80\times 10^{-20}$ | 0.47 | $0.92\times 10^{-5}$ |
| 312.5 to 317.5 | $3.41\times 10^{14}$ | $5.01\times 10^{-20}$ | 0.27 | $0.47\times 10^{-5}$ |
| 317.5 to 322.5 | $4.70\times 10^{14}$ | $2.49\times 10^{-20}$ | 0.10 | $0.11\times 10^{-5}$ |

: Sun straight above, 348 Dobson units, no scattering. The photons and the products are ours, the shadows and yields come from the tables [@wmo1985; @demore1997]. The first row joins two bands.

The sum is $3.3\times 10^{-5}$ s⁻¹. So a molecule of ozone at the ground has a chance of three in a hundred thousand, each second, to give such an atom. On its own that would need more than eight hours of noon.

*Which strip matters most?* Not the one with the most photons and not the one with the largest shadow. This is what the news miss when they print one curve only.

## Two clocks {#sec:chp-two-clocks}

::: example ex:chp-two-clocks (Two molecules at the top of the air)
At 75 km the sunlight is still whole. For ozone the sum over all colours gives $J = 8.5\times 10^{-3}$ s⁻¹, counting each way to break. For $\ce{O2}$ it gives $6.7\times 10^{-10}$ s⁻¹. How long does each of them last in full light?

*A guess first.* Both take ultraviolet light, and the bond of oxygen is stronger. Ten times longer? A thousand times?

*The sums.*
$$ \frac{1}{8.5\times 10^{-3}}\ \text{s} = 118\ \text{s}, \qquad \frac{1}{6.7\times 10^{-10}}\ \text{s} = \qty{1.5e9}{}\ \text{s}. $$
This is two minutes against 47 years.

*What this means.* The ratio is ten million. Oxygen needs a photon below 242 nm, and there are few. It also has a tiny shadow for most of them. So up there an ozone molecule is a thing of minutes, and it exists only because the atom finds another $\ce{O2}$. When you read "the ozone layer is billions of tonnes", think of a fountain. It keeps its shape, and the water in it is never the same.
:::

::: check chk:chp-two-clocks
1. At 75 km there is full light, and at the ground $J$ of ozone for all ways to break is $4.2\times 10^{-4}$ s⁻¹. How long does ozone last at the ground in full sun, if only light took it away?
2. At night, what is $J$?
3. An encyclopedia prints "photolysis rate constant of nitrogen dioxide: 0.008 per second". Which two things does it forget to say?
:::

## The rate and the height {#sec:chp-rate-and-height}

::: figure fig:chp-rates-height {fig=p9-12-rates-against-height width=1}
Three rate constants against the height, on a scale by powers of ten: ozone breaks in any way, ozone gives an atom with extra energy, and oxygen breaks. Computed, the Sun straight above, yields at 298 K.
:::

| Height in km | $\ce{O2}$ breaks, in s⁻¹ | $\ce{O3}$ breaks, in s⁻¹ | $\ce{O3}$ gives an atom with extra energy, in s⁻¹ |
| ---: | ---: | ---: | ---: |
| 50 | $6.2\times 10^{-10}$ | $7.1\times 10^{-3}$ | $6.0\times 10^{-3}$ |
| 40 | $3.6\times 10^{-10}$ | $2.3\times 10^{-3}$ | $1.7\times 10^{-3}$ |
| 30 | $7.7\times 10^{-11}$ | $7.2\times 10^{-4}$ | $2.9\times 10^{-4}$ |
| 20 | $2.5\times 10^{-12}$ | $4.6\times 10^{-4}$ | $6.5\times 10^{-5}$ |
| 10 | $7\times 10^{-16}$ | $4.2\times 10^{-4}$ | $3.7\times 10^{-5}$ |
| 0 | about 0 | $4.2\times 10^{-4}$ | $3.3\times 10^{-5}$ |

*Three lines, three tempers.* Oxygen falls by a factor of 250 between 50 and 20 km, and then into nothing. Its light is used up on the high floors. The atoms with extra energy fall by a factor of nearly 200 and then get steady, because the light near 305 nm comes through in part. And ozone itself falls by only 17. Below 25 km its line hardly moves any more. Why?

Because visible light breaks it, too. Ozone has a weak shadow in the orange part of the spectrum, around 600 nm, 2300 times smaller than at 255 nm. But there are so many visible photons, and nobody takes them away on their road. They give $3.4\times 10^{-4}$ s⁻¹ on every floor. At the ground four of five ozone molecules that break do so by *visible* light. They give an ordinary oxygen atom. It joins an $\ce{O2}$ after about a hundred thousandth of a second, and the ozone is back.

*So what is worth counting?* An event that undoes itself at once changes nothing but the warmth. Of a hundred ozone molecules that break at the ground, only eight give an atom with extra energy. These eight can begin something new.

::: check chk:chp-colours-count
@fig:chp-check-colours shows for three other gases the light at one height, the shadow, and the yield. Nothing in it is measured: we invented the curves.

1. For which gas does the light at 350 nm count most?
2. One of the gases has a large shadow and a yield of 1, and yet its $J$ is nearly zero. Why?
3. Draw with a pencil the hill for the third gas. Where is its top?

::: figure fig:chp-check-colours {fig=p9-12-check-which-colours-count width=1}
Three invented gases in the same light. Each panel has the photons, the shadow and the yield, each as a share of its largest value.
:::
:::

## What a small number hides {#sec:chp-small-print-j}

How good is such a $J$? Four doubts belong to it, and they do not have the same size.

- *The sunlight itself.* The tables of 1985 give 10 to 15 percent from 175 to 210 nm and about 10 percent above [@wmo1985].
- *The yield.* The report of 1997 gives a factor of 1.2 from 290 to 305 nm and 1.3 above [@demore1997]. This doubt is the largest one, and it sits right under the top of the hill.
- *Our model.* We left out the light that is thrown about by the air and comes from the whole sky, and the light that comes back from snow, sand or a cloud. Near the ground this light is a large part of the ultraviolet.
- *The width of the strips.* A shadow that falls by half within one strip of 5 nm is not well described by its mean.

So $3.3\times 10^{-5}$ is a number with one good digit and a hint of a second. It is made to compare: this height with that one, today with a day that has less ozone. *And what does the atom do that made us count so carefully?*
