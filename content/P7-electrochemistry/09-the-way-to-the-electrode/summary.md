---
title: Summary
---

A metal uses up the partners beside it, and new ones have to come. Without a field and without a flow they walk, and the walk gives a root of the time. A flow stops the hollow from growing, and then the current has a ceiling. @fig:way-summary-map has the whole way.

::: figure fig:way-summary-map {fig=p7-09-summary-map width=1}
From three ways to one ceiling. The thick frames are the two laws that you use most.
:::

1. A partner comes to an electrode by its walk, by the pull of a field, and with the flow of the liquid. The last piece of the way is always a walk.
2. Much extra salt takes the field on itself. Then only the walk and the flow are left.
3. In a row of boxes each box becomes the mean of its two neighbours. From this count come the two laws of Fick (@law:way-fick-one, @law:way-fick-two).
4. A profile that is bent up fills, one that is bent down empties, and a straight one stays.
5. After a step in still liquid the hollow keeps its shape and only stretches. Its thickness is $\delta = \sqrt{\pi Dt}$.
6. The current falls with one over the root of the time (@law:way-cottrell). The charge grows with the root.
7. A flow sets an end to the hollow. The current is then $zFDc^*/\delta$ at most, whatever the voltage (@def:way-limiting-current).
8. A turning disc makes the same layer each time. Four times the speed gives twice the limit (@law:way-rotating-disc).
9. The wait for the crossing and the wait for the way add up (@eq:way-two-waits). Stirring shortens only the second one.
10. A tiny disc collects from all sides. Its current soon stays, even in still liquid.
11. A lack of the partner at the metal costs voltage: 18 mV at half of the limit for one electron, and without end at the limit itself.
12. In real data the root can come late and go early. Look at the power between neighbouring points, and ask whether the law may hold at that time at all.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $J = -D\,\partial c/\partial x$ | @eq:way-fick-one | no field, no flow, thin solution |
| $\partial c/\partial t = D\,\partial^2c/\partial x^2$ | @eq:way-fick-two | the same, and one $D$ everywhere |
| $j = zFc^*\sqrt{D/(\pi t)}$ | @eq:way-cottrell | flat, still, much extra salt, empty at the metal |
| $Q = 2jt$ | @eq:way-charge | the same, from the start on |
| $j_\mathrm{lim} = zFDc^*/\delta$ | @eq:way-limit | steady, with a still layer |
| $j_\mathrm{lim} = 0.620\,zFD^{2/3}\nu_\mathrm{k}^{-1/6}\omega^{1/2}c^*$ | @eq:way-levich | smooth disc, no eddies, SI units |
| $1/j = 1/j_\mathrm{k} + 1/j_\mathrm{lim}$ | @eq:way-two-waits | far from rest, $j$ in proportion to $c$ at the metal |
| $j = zFDc^*(1/\sqrt{\pi Dt} + 1/r_0)$ | @eq:way-sphere | a ball in a large still liquid |
| $\eta = \frac{RT}{zF}\ln(1 - \lvert j\rvert/j_\mathrm{lim})$ | @eq:way-lack | fast crossing, ions deposited |
| $t = L^2/(5.3\,D)$ | @eq:way-back-side | one percent is missing, closed back |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $J$ | stream, mol/(m² s) | @sec:way-walk-pull-flow |
| $D$ | diffusion coefficient, m²/s | @sec:way-count-to-law |
| $c^*$, $c_\mathrm{s}$ | concentration far away and at the metal, mol/m³ | @sec:way-ceiling |
| $\delta$ | thickness of the diffusion layer, m | @sec:way-layer |
| $j_\mathrm{lim}$, $j_\mathrm{k}$ | current density of the way and of the crossing, A/m² | @sec:way-two-in-a-row |
| $\omega$ | speed of a disc, radians in a second | @sec:way-disc |
| $\nu_\mathrm{k}$ | viscosity divided by density, m²/s | @sec:way-disc |
| $m$ | power of the time between two points, no unit | @sec:way-power |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| $D$ of a small ion or molecule in water | about 10⁻⁹ m²/s |
| layer after 1 s in still liquid | about 50 µm |
| current then, 1 mmol/L, one electron | about 0.15 mA/cm² |
| still layer in unstirred water | some tenths of a millimetre |
| still layer at a disc, 900 turns in a minute | about 15 µm |
| lack at 90 percent of the limit, one electron | 59 mV |
| oxygen of the air in water, through 0.5 mm | about 40 µA/cm² |

## Close the book

1. Draw the profile beside a metal one second and four seconds after a step, with both tangents.
2. Get the first law of Fick from a count at one border, without a book.
3. A current is too small. You have a spoon and a knob for the voltage. Which two tests do you make, and what does each answer tell you?
4. Say in two sentences why a layer in stirred water does not grow.
5. A straight line on two axes with powers of ten has the slope −0.5. What do you ask before you write "diffusion" beside it?
