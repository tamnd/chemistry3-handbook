---
title: Size from a Flicker
---

You want to know the size of grains of 100 nm. A light microscope does not show them as balls. The clock of @sec:stl-clock needs four months for quartz. But there is a way that takes a minute. You do not look at the grains. You look at how the light from them *trembles*.

## Speckles that boil {#sec:stl-speckles}

A laser beam goes through a glass with grains. On a screen beside the glass there is no even spot. There is a pattern of bright and dark points, the *speckles*. Each point of the screen gets light from many thousand grains. Where the waves come in step, it is bright, and where they cancel, it is dark.

::: figure fig:stl-speckles {fig=p8-10-speckles width=1 interactive=stl-speckles}
The pattern on a screen at the start and a little later, for small and for large grains. With the small ones the pattern is a new one, and with the large ones you can still find the old points. Simulated. On the web page you can choose the size and the time.
:::

Now the grains dance. A step of a part of a wavelength is enough to turn the wave of a grain from "in step" to "against". So the bright points go dark and new ones are born. The pattern boils. Small grains dance fast, and it boils fast. Large grains are slow. *The rhythm of the light tells the size.*

## How long does the light remember? {#sec:stl-memory}

One needs a number for the boiling. Take one point of the screen and note its brightness again and again. Then ask: how much is the brightness now like the brightness a time $\tau$ later? After a short time it is nearly the same. After a long time the two have nothing to do with each other. The number for this likeness begins at 1 and falls to 0. The time in which it fades is the memory of the light.

::: figure fig:stl-memory {fig=p8-10-memory-of-light width=1}
The likeness of the light with itself after the time $\tau$, for grains of 10, 100 and 1000 nm in water. Each curve has the same shape, and the time scale goes in steps of ten. Computed for red laser light at an angle of 90°.
:::

::: theorem thm:stl-dls (The flicker and the size) {lean="none: from the walk without an aim and the phase of a wave; the last step rests on a relation from a source"}
Light of the wavelength $\lambda$ falls on equal small grains in a liquid with the index of refraction $n$. One looks at the angle $\theta$ to the beam (an angle here, and no share of seats). Then the likeness of the light after the time $\tau$ is
$$ g(\tau) = \mathrm{e}^{-2Dq^2\tau} , \qquad q = \frac{4\pi n}{\lambda}\,\sin\frac{\theta}{2} . $$ {#eq:stl-flicker}
Here $D$ is the diffusion coefficient of the grains (@eq:stl-stokes-einstein).
:::

::: derivation der:stl-dls (Why the memory fades like this)
1. A grain moves by $x$ in the direction that counts. Then the way of the light by this grain changes, and its wave is turned by the angle $qx$. The length $1/q$ is the way that turns it by one radian.
2. The grain walks without an aim. The mean over many grains of the cosine of the turn is $\langle\cos qx\rangle = \mathrm{e}^{-q^2\langle x^2\rangle/2}$, because the ways $x$ are spread like a bell curve.
3. Put in $\langle x^2\rangle = 2D\tau$. The likeness of the *waves* is $\mathrm{e}^{-Dq^2\tau}$.
4. The eye and the instrument see the brightness, and it goes with the square of the wave. For light from many grains its likeness is the square of the likeness of the waves [@wishard2019]. The square brings the 2 into @eq:stl-flicker.
:::

This method is called **dynamic light scattering**, short DLS. The time
$$ \tau_\mathrm{c} = \frac{1}{Dq^2} $$ {#eq:stl-time}
is the time in which a grain dances about as far as $1/q$. The brightness forgets in half of it.

::: example ex:stl-flicker (A size from half a millisecond)
Red laser light of 633 nm falls on grains in water at 25 °C, with $n = 1.332$. The instrument stands at 90°. *(a)* How long is $1/q$? *(b)* The likeness of the brightness falls to $1/\mathrm{e}$ in 0.29 ms. How large are the grains?

*(a)* $q = \frac{4\pi \times 1.332}{633\times10^{-9}} \times 0.707 = 1.87\times10^{7}$ 1/m, so $1/q = 53$ nm.

*(b)* From @eq:stl-flicker, $2Dq^2\tau = 1$. So
$$ D = \frac{1}{2 \times (\qty{1.87}{}\times10^{7})^2 \times \qty{2.9}{}\times10^{-4}} = \qty{4.9}{}\times10^{-12}\ \mathrm{m^2/s} . $$
Turn @eq:stl-stokes-einstein around:
$$ d = \frac{k_\mathrm{B}T}{3\pi\eta D} = \frac{\qty{4.12}{}\times10^{-21}}{3\pi \times \qty{8.90}{}\times10^{-4} \times \qty{4.9}{}\times10^{-12}} = \qty{1.0}{}\times10^{-7}\ \mathrm{m} . $$
The grains are 100 nm wide.

*Look back.* Then $\tau_\mathrm{c} = 0.58$ ms. In this time a grain of 100 nm moves about 75 nm to one side. The light of 633 nm sees this step, although the light in a microscope could not. For grains of 10 nm it would be 0.058 ms, and for 1 µm it would be 5.8 ms.
:::

::: figure fig:stl-from-time {fig=p8-10-from-time-to-size width=1}
Three steps from a trembling point of light to a diameter. Behind each step stands a condition.
:::

## What the flicker does not see {#sec:stl-flicker-does-not-see}

Look at the three steps in @fig:stl-from-time and ask what goes in.

*The viscosity and the temperature.* An error of one degree makes about 2 percent in the size, because the viscosity of water changes so fast [@wishard2019].

*One grain by itself.* The law of the dance holds for a ball that is far from others. In a crowd the grains get in each other's way.

*A ball.* The flicker measures how a piece *dances*. If a rod dances like a ball of 80 nm, the instrument writes 80 nm. And a grain with a coat of molecules or water on it is as large as with its coat. This size has its own name, the *hydrodynamic diameter*.

*All alike.* If the grains have several sizes, the curves add, each with the weight of its light. And the light goes with the sixth power. What comes of this is the subject of the next section.

::: check chk:stl-flicker (Check yourself)
1. The pattern of one glass boils ten times as slowly as that of another one. What do you say about the grains?
2. The same grains are put into a sugar solution that is twice as viscous. The instrument does not know it. Which size does it show?
3. An instrument looks at 173° in place of 90°. Does the likeness fade faster or more slowly?
4. Why does one not need to know the density of the grains?
:::
