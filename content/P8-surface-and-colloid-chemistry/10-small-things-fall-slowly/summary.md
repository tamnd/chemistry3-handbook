---
title: Summary
---

Cover the right half of @fig:stl-summary. Which law belongs to each of the four pictures, and which power of $d$ stands in it?

::: figure fig:stl-summary {fig=p8-10-summary-small width=1}
The chapter in four pictures: fall, dance, height and light. Each has one power of the size.
:::

- *Colloid.* Pieces of about 1 nm to 1 µm of one stuff in another one (@def:stl-colloid).
- *The edge grows.* A gram of quartz in grains of 1 µm has 2.3 m², and in grains of 10 nm it has 226 m² (@eq:stl-area).
- *The fall.* Ten times smaller falls a hundred times slower. For 10 cm a grain of 100 nm needs 114 days (@law:stl-stokes).
- *A size from a clock.* Way and time give the size, for a ball that is dry, hard and by itself (@eq:stl-clock).
- *The dance.* Its way goes with the root of the time and does not ask for the density (@law:stl-stokes-einstein).
- *Who wins?* In one second the border is at 1 µm for quartz in water. In a longer time the fall wins, and still no grain stays on the floor (@sec:stl-who-wins).
- *The height.* A crowd stands about as high as one $k_\mathrm{B}T$ can lift a grain (@def:stl-gravitational-length, @thm:stl-height-law).
- *A crowd needs room.* The simple law holds in the thin top (@sec:stl-crowd-needs-room).
- *The light.* A small grain turns light aside with $d^6/\lambda^4$. So the path is blue, and lumps make it cloudy (@law:stl-rayleigh).
- *The flicker.* Small grains make the light tremble fast (@thm:stl-dls).
- *Three tools, three sizes.* Each size is a mean, and light sees the large ones (@sec:stl-three-means).
- *The bottle.* Gold of 10 nm would stand 4.4 cm high. The 10 nm are our guess, and the sentence holds only as long as no grain sticks to another one (@sec:stl-back-to-the-bottle).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------------ | ------------ | ------------------------------ |
| $A_\mathrm{s} = 6/(\rho d)$ | @eq:stl-area | the pieces are balls of one size |
| $u = (\rho_\mathrm{p}-\rho)\,g\,d^2/(18\eta)$ | @eq:stl-stokes | one ball, slow, far from walls and others |
| $D = k_\mathrm{B}T/(3\pi\eta d)$ | @eq:stl-stokes-einstein | a ball that is large beside the molecules |
| $l_\mathrm{g} = 6k_\mathrm{B}T/(\pi(\rho_\mathrm{p}-\rho)\,g\,d^3)$ | @eq:stl-length | always, it is a definition |
| $n(z) = n(0)\,\mathrm{e}^{-z/l_\mathrm{g}}$ | @eq:stl-height | steady state, few grains, a still liquid |
| $I \propto d^6/\lambda^4$ | @eq:stl-rayleigh | $d$ is below about $\lambda/10$, and the grain swallows nothing |
| $g(\tau) = \mathrm{e}^{-2Dq^2\tau}$ | @eq:stl-flicker | equal, single grains, and light that turns aside only once |

## What goes wrong

| What one says | What is right |
| ------------------------------ | ------------------------------------------ |
| "It is so small that it floats." | It falls, only slowly (@mis:stl-light). |
| "Something pushes it up." | Nothing does. It wanders (@mis:stl-pushed-up). |
| "In 31 years it will be down." | At 10 nm the dance is far stronger than the fall (@ex:stl-dance). |
| "The size is 198 nm." | By which mean? (@ex:stl-means) |
| "Milk is white because it holds a white stuff." | It holds clear things with many faces (@sec:stl-white-blue-clear). |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $d$ | diameter of a piece, m | @eq:stl-area |
| $\rho_\mathrm{p}$, $\rho$ | density of the piece and of the liquid, kg/m³ | @eq:stl-stokes |
| $\eta$ | viscosity, Pa s | @eq:stl-stokes |
| $u$ | steady speed of the fall, m/s | @eq:stl-stokes |
| $D$ | diffusion coefficient, m²/s | @eq:stl-stokes-einstein |
| $F$ | weight less lift, N; here no free energy | @eq:stl-weight |
| $l_\mathrm{g}$ | gravitational length, m | @eq:stl-length |
| $n(z)$ | grains in a volume at the height $z$, 1/m³ | @eq:stl-height |
| $n$ | index of refraction, no unit, only in $q$ | @eq:stl-flicker |
| $\theta$ | angle between the beam and the eye; here no share of seats | @eq:stl-flicker |
| $\lambda$ | wavelength of the light, m | @eq:stl-rayleigh |
| $\tau$, $\tau_\mathrm{c}$ | time between two looks, and the time of the dance over $1/q$, s | @eq:stl-time |
| $q$ | how fast the wave turns with the way, 1/m; here no heat | @eq:stl-flicker |
| $g(\tau)$ | likeness of the light with itself after $\tau$; here no pull of the Earth | @eq:stl-flicker |
| $C$ | slip in a gas, no unit | @eq:stl-slip |

## Six questions for tomorrow

1. Why does a grain of 100 nm need ten thousand times as long as a grain of 10 µm?
2. Why does the dance not ask for the density?
3. What is $l_\mathrm{g}$ in one sentence, without a formula?
4. Why does a colloid get cloudier when its grains join?
5. One grain in a thousand is ten times as wide. What does the mean by number say, and what does the light say?
6. What does the bottle of Faraday need so that its gold stays up, besides the dance?
