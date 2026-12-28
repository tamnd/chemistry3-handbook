---
title: Counting photons
---

The part has a job: to turn electrons into photons and to waste little. So let us count both, and see where the rest goes.

## One electron, at best one photon {#sec:jnc-one-photon}

A current is a count. One ampere is $6.24 \times 10^{18}$ electrons in each second. Each electron that crosses the border can fall once, and each fall gives one photon or none. So the first number to ask for is the share of electrons that end as a photon outside the lamp. It is called the *external quantum efficiency*, and we write $\eta$ for it.

The second number is the share of the *energy*. The source gives each electron $eU$. The photon carries $E_\mathrm{ph}$ away. So

$$
\frac{\text{light}}{\text{electrical energy}} = \eta\,\frac{E_\mathrm{ph}}{eU} .
$$ {#eq:jnc-efficiency}

::: example ex:jnc-photons (Twenty milliamperes)
*A blue lamp runs with 20 mA at 3.0 V. Its photons have 2.67 eV, and half of the electrons give one that gets out. How much light is it, and how much heat?*

*Electrons.* $0.020/(1.602 \times 10^{-19}) = 1.25 \times 10^{17}$ in each second.

*Photons.* Half of it, $6.2 \times 10^{16}$ in each second.

*Light.* Half of the current times 2.67 V: $0.5 \times 0.020 \times 2.67 = 0.0267$ W, so 27 mW.

*Electrical energy.* $0.020 \times 3.0 = 0.060$ W, so 60 mW. The share is $26.7/60 = 0.45$.

*Back.* By @eq:jnc-efficiency, $0.5 \times 2.67/3.0 = 0.445$. The other 33 mW are heat. That is not much, but it is born in a grain smaller than a millimetre. This is why strong lamps sit on a piece of metal that leads the heat away.
:::

::: figure fig:jnc-count {fig=m3-06-count-the-photons width=1}
Ten electrons go through the lamp of @ex:jnc-photons. Five give a photon that leaves. Of the energy that the source paid, a little less than half is light.
:::

How good can it get? In 1994 the bright blue lamp gave 2.7 photons for 100 electrons [@nobelphysics2014background]. For a lamp of 2024 with 435 nm, a paper reports 92 [@gorczyca2026]. There is not much left to win at this colour. The work has moved to green and red, as @fig:jnc-green shows.

## Light that cannot get out {#sec:jnc-escape}

For a long time the worst loss was a strange one. The photon was there, and it stayed inside.

Light that leaves a crystal bends away from the upright. If it comes to the face at too flat an angle, it does not leave at all. It is thrown back as by a mirror. The refractive index of gallium nitride is 2.4 to 2.5, and so only light within about 23 degrees of the upright gets out [@gorczyca2026]. All other rays go round in the crystal until something swallows them (@fig:jnc-escape).

::: figure fig:jnc-escape {fig=m3-06-light-that-stays-inside width=1}
Rays from one point below a flat face of gallium nitride, with an index of 2.4. Rays inside the narrow cone leave. The others are thrown back.
:::

How large is the share? A cone with the half angle $\theta$ covers $(1-\cos\theta)/2$ of all directions. With $\sin\theta = 1/2.4$ the angle is 24.6 degrees, and the share is 0.045. Through one flat face *one photon in twenty-two* gets out. You could make a perfect crystal and still have a dark lamp.

The help is simple to describe. The first piece of it is the clear plastic cap. Its index is about 1.5, between crystal and air. The cone in the crystal opens to 39 degrees, and the share grows to 11 percent. The round shape does the rest, because the rays hit the plastic upright and get out. So the cap has a job, and it is not the colour. Further, one makes the faces rough or puts a mirror below. A ray that failed gets another angle and another chance.

## The same thing backwards {#sec:jnc-backwards}

Take the lamp, remove the source, and let light fall in. A photon with more than the gap makes an electron and an electron hole. If this happens in the empty zone or close to it, the step takes hold of them. The electron rolls down to the n-type side, and the electron hole rises to the p-type side. The two are parted before they can meet. Connect a wire outside, and a current flows. This is a *solar cell* (@fig:jnc-backwards).

::: figure fig:jnc-backwards {fig=m3-06-the-same-backwards width=1}
One junction, two jobs. Left, a source pushes carriers together, and light comes out. Right, light makes carriers, the step parts them, and they drive a current through the wire.
:::

The two jobs ask for different crystals. A lamp needs a direct gap of exactly the colour that you want. A solar cell wants to take as many photons as it can, and a colour is no aim. A small gap takes more photons, but each electron brings less voltage. Silicon with 1.12 eV takes all visible light. A blue photon brings 2.65 eV, and at least 1.53 of them end as heat. It is a good compromise, and silicon is easy to have. You see that a gap is not good or bad. It is good for a job.

::: check chk:jnc-counting
1. A lamp gives 80 photons for 100 electrons, and it runs at the voltage at which $eU = E_\mathrm{ph}$. Which share of the energy is light?
2. Two lamps, red and blue, have the same current and the same $\eta$. Which one gives more photons, and which one more power as light?
3. Why does a clear cap help although it makes no light?
4. A solar cell in the dark is connected to a battery in the forward direction. What is it now?
:::
