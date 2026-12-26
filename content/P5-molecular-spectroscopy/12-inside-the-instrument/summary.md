---
title: Summary
---

Look at @fig:ftr-summary-map and cover the lower row. For each of the four stations: what can the person at the machine choose there, and what does it change in the spectrum?

::: figure fig:ftr-summary-map {fig=p5-12-summary-map width=1}
From the way of the mirror to the spectrum: way, wave, sum and ratio. Below each station stands what you choose there and what it does.
:::

- *One colour, one wave.* When the mirror moves, the light of one colour gets brighter and darker. The number of waves in each centimetre of the way is the wavenumber itself (@law:ftr-one-colour).
- *All colours, one sum.* The detector adds up the waves of all colours. Only where both ways are equal do they all agree, and that is the spike (@law:ftr-sum-of-waves).
- *Thin lines ring long.* The rod is silent after a short way. What still swings far from the spike belongs to thin lines (@sec:ftr-where-is-the-gas).
- *Multiply and add.* You ask for one colour after another, with a trial wave. For a colour that is not there, the products cancel (@law:ftr-back).
- *Two readings for each wave.* What swings faster turns up at a wrong place (@law:ftr-points-per-wave).
- *Way buys sharpness.* Two lines need a difference of the ways of about one divided by their distance (@law:ftr-way-and-lines).
- *Scans buy quiet.* Four times as many scans give half of the noise, and the same width (@law:ftr-root-of-the-scans).
- *The ratio.* It takes out the lamp, the plate and the air, but only if they were the same for both signals (@sec:ftr-empty).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------------ | ------------ | ------------------------------ |
| $I(\delta) = \tfrac12I_0(1+\cos2\pi\tilde\nu\delta)$ | @eq:ftr-one-colour | one colour, a plate that splits evenly, straight mirrors |
| $I(\delta) = \int S(\tilde\nu)\cos(2\pi\tilde\nu\delta)\,\mathrm d\tilde\nu$ | @eq:ftr-sum | without the steady part, and with a detector that is not full |
| $S(\tilde\nu) \propto \sum_k I(\delta_k)\cos(2\pi\tilde\nu\delta_k)$ | @eq:ftr-back | equal steps, both sides of the spike |
| $\tilde\nu_\text{largest} = 1/(2\Delta\delta)$ | @eq:ftr-points | always. What lies above must be kept out |
| $\delta_\text{max} \approx 1/\Delta\tilde\nu$ | @eq:ftr-way | a rule with a factor between about 0.6 and 2 |
| $\text{noise}_N = \text{noise}_1/\sqrt N$ | @eq:ftr-scans | each scan has its own noise, and nothing else changes |

Two pairs of numbers are worth knowing by heart. A quarter of a centimetre of the way gives 4 cm⁻¹, enough for a liquid. Two centimetres give 0.5 cm⁻¹, enough for the twins of hydrogen chloride. The mirror goes half as far each time.

## What goes wrong

| What you see | What it is |
| ------------------------------ | ------------------------------------------ |
| thin lines near 1600 and 3700 cm⁻¹, up or down | water of the room, and an old empty beam (@sec:ftr-empty) |
| the ground is not at zero | the lamp has changed (@sec:ftr-empty) |
| a flat top | too much sample, or a detector that was full (@sec:ftr-full) |
| ears beside a line, below zero | the signal was cut off hard (@sec:ftr-windows) |
| a band where none can be | a ghost: too few readings and no filter (@sec:ftr-ruler) |
| all lines equally wide | the width is that of the machine (@sec:ftr-melts) |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\delta$ | difference of the two ways, twice the way of the mirror, cm | @sec:ftr-meets-itself |
| $\delta_\text{max}$ | the largest value of $\delta$ in a scan, cm | @eq:ftr-way |
| $\Delta\delta$ | step from one reading to the next, cm | @eq:ftr-points |
| $I(\delta)$ | the raw signal | @eq:ftr-one-colour |
| $S(\tilde\nu)$ | the brightness at one wavenumber | @eq:ftr-sum |
| $\Delta\tilde\nu$ | distance of two lines that you want to separate, cm⁻¹ | @eq:ftr-way |
| $N$ | number of scans | @eq:ftr-scans |

## Six questions for tomorrow

1. Why does the raw signal have one high spike and not two?
2. You stop the mirror half way. Which half of the spectrum is missing?
3. Two lines stand a tenth of a wavenumber apart. How far must the mirror go?
4. Your spectrum is noisy, and its lines are too wide. Which knob do you turn for which fault?
5. Why does a machine record the empty beam, if nothing is in it?
6. When would you rather take a slit?
