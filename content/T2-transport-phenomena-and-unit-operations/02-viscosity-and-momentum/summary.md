---
title: Summary
---

What crosses the layers is momentum, and it goes from fast to slow.

::: figure fig:vsc-summary-momentum {fig=t2-02-summary-momentum width=1}
The chapter in five pictures: two plates, a slice, a film, a pipe and a grain.
:::

- *Viscosity is stress for each shear rate.* It is the slope in a graph, and it needs a temperature beside it (@def:vsc-viscosity).
- *A liquid sticks to a wall.* Water does it, too (@sec:vsc-two-plates).
- *Stress and flux of momentum are one number with two names* (@sec:vsc-layers).
- *Newton's law:* the flux is $-\eta$ times the slope of the speed (@law:vsc-newton).
- *A shell balance has four lines:* in, made inside, out, and the sum (@sec:vsc-shell).
- *Where nothing is made inside, the profile is straight.* Where weight or pressure works in each slice, it is a parabola.
- *A film runs with the square of its thickness.* So it gets thin with the root of the time, and there is no last drop (@eq:vsc-drain).
- *A pipe carries with the fourth power of its radius.* Two powers are the area, and two are the speed (@thm:vsc-pipe).
- *Look for the narrowest place first* (@ex:vsc-narrow-place).
- *A small grain sinks with the square of its size.* Test Re before you trust it (@law:vsc-stokes).
- *Chains, crowds and nets do not obey.* Ask at which shear rate a viscosity was measured (@sec:vsc-four-curves).

Four numbers that are good to remember:

| What | Number |
| --- | --- |
| water at 20 °C | 1 mPa s |
| momentum over 1 mm of water | half a second |
| half the width of a pipe | a sixteenth of the flow |
| a grain of 10 µm in water | 10 cm in 18 minutes |

## The signs and the formulas

| Sign or formula | Meaning | Where |
| --------------------------------- | ---------------------------------- | ---------------- |
| $\tau_\mathrm{s}$ | shear stress, in Pa, always with the index s | @def:vsc-shear-stress |
| $\eta$ | viscosity, in Pa s | @def:vsc-viscosity |
| $\dot\gamma$ | shear rate, in 1/s | @sec:vsc-two-plates |
| $\tau_\mathrm{s} = -\eta\,\mathrm du/\mathrm dx$ | Newton's law of viscosity | @eq:vsc-newton |
| $\eta/\rho$ | how fast speed evens out, in m²/s | @sec:vsc-the-law |
| $\bar u = \rho g\delta^2/3\eta$ | mean speed of a film | @eq:vsc-film-mean |
| $\delta = \sqrt{\eta z/\rho gt}$ | a film that drains | @eq:vsc-drain |
| $\dot V = \pi R^4\Delta p/8\eta L$ | Hagen and Poiseuille | @eq:vsc-pipe-flow |
| $\mathrm{Re} = \rho\bar ud/\eta$ | Reynolds number of a pipe | @sec:vsc-reynolds |
| $F = 3\pi\eta du$ | Stokes' law | @eq:vsc-stokes |
| $u = (\rho_\mathrm{p}-\rho)gd^2/18\eta$ | settling velocity | @eq:vsc-settling |
| $\tau_0$ | start stress of a liquid that needs a push | @eq:vsc-bingham |

## Five questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Two trains roll side by side, and people jump across. Why does the slow one get faster? (@sec:vsc-two-trains)
2. Which four lines does a shell balance have? (@sec:vsc-shell)
3. After a minute 2 g hang on a sheet. When is it 1 g? (@sec:vsc-drain)
4. Where do the four powers in the law of the pipe come from? (@sec:vsc-rings)
5. What do you compute after you have used Stokes' law, and why? (@sec:vsc-stokes-stops)
