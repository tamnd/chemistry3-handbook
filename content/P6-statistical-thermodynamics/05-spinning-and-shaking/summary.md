---
title: Summary
---

@fig:stp-summary has the three motions in one drawing. Tell somebody what each number on it means, and where it comes from.

::: figure fig:stp-summary {fig=p6-05-summary-three-motions width=1}
Three motions of a molecule, each with its step, its sum, and its part of the heat capacity when it is awake.
:::

- *A step has a temperature.* $\theta$ is the step of a motion, divided by $k$ (@def:stp-theta). Far below $\theta$ the motion sleeps, and far above it is awake.
- *Products and sums.* The partition functions of the motions are multiplied, so their heats and their entropies add (@law:stp-product).
- *Turning.* The level $J$ has $2J+1$ states. In a warm gas the sum is $T/(s\,\theta_\mathrm{r})$, and the turning of a line takes one $R$ (@law:stp-rotation).
- *Equal ends.* A turn that changes nothing makes no new state. So the sum is divided by the symmetry number (@law:stp-symmetry). The entropy sees this, and the heat does not.
- *Shaking.* The sum is that of a ladder. At a third of $\theta_\mathrm{v}$ the shaking takes half an $R$ (@law:stp-vibration).
- *Squares.* When the steps are small, each square in the energy is worth $\tfrac12R$ (@law:stp-equipartition). When they are not, the law is wrong.
- *A test.* The heat capacity of $\ce{CO2}$, computed from three wave numbers, agrees with the measurements of 1952 to 0.05 % (@sec:stp-misfit).
- *Light against heat.* The entropies in the tables come from light. Where a heater finds less, the crystal has a secret (@sec:stp-table-or-test).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $\theta_\mathrm{r} = hc\tilde B/k$, $\theta_\mathrm{v} = hc\tilde\nu/k$ | @eq:stp-theta | always, as a definition |
| $q = q_\mathrm{tr}\,q_\mathrm{rot}\,q_\mathrm{vib}\,q_\mathrm{el}$ | @eq:stp-product | the motions do not disturb each other |
| $q_\mathrm{rot} = T/(s\,\theta_\mathrm{r})$ | @eq:stp-rot-s | atoms on a line, and $T$ is at least $10\,\theta_\mathrm{r}$ |
| $q_\mathrm{vib} = 1/(1-\mathrm{e}^{-\theta_\mathrm{v}/T})$ | @eq:stp-vib | all steps are equal |
| $C_\mathrm{vib} = Rx^2\mathrm{e}^x/(\mathrm{e}^x-1)^2$ | @eq:stp-vib-heat | the same |
| $q_\mathrm{rot} = (\sqrt\pi/s)\sqrt{T^3/(\theta_1\theta_2\theta_3)}$ | @eq:stp-water | atoms not on a line, $T$ is much larger than each $\theta$ |

Numbers worth knowing by heart. One wave number is 1.44 K. $\theta_\mathrm{r}$ of nitrogen is 2.9 K, and its $\theta_\mathrm{v}$ is 3350 K. $R\ln2$ is 5.8 J/(K mol).

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\theta_\mathrm{r}$, $\theta_\mathrm{v}$ | characteristic temperatures of the turning and of the shaking, K | @def:stp-theta |
| $\theta_1$, $\theta_2$, $\theta_3$ | the same for the three axes of a body, K | @law:stp-water |
| $J$ | number of a level of turning, 0, 1, 2 and so on | @eq:stp-rot-sum |
| $s$ | symmetry number, no unit | @def:stp-symmetry-number |
| $x$ | $\theta_\mathrm{v}/T$, no unit | @law:stp-vibration |
| $q_\mathrm{tr}$, $q_\mathrm{rot}$, $q_\mathrm{vib}$, $q_\mathrm{el}$ | sums over the states of one motion, no unit | @law:stp-product |
| $C_\mathrm{rot}$, $C_\mathrm{vib}$ | heat capacity of one motion, J/(K mol) | @law:stp-rotation |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why does nitrogen have $\tfrac52R$ on a warm day, and not $\tfrac72R$? (@sec:stp-theta)
2. In a warm gas, why is $J = 0$ not the most common level? (@sec:stp-two-tendencies)
3. Nitrogen and carbon monoxide are nearly twins. Which has the larger entropy, and by how much? (@sec:stp-twins)
4. How do you count the symmetry number of methane? (@sec:stp-symmetry)
5. Which motion of $\ce{CO2}$ takes the most heat at 0 °C, and why does it count twice? (@sec:stp-co2-motions)
6. Oxygen has 9 J/(K mol) that nobody finds in its turning or shaking. Where do they come from? (@sec:stp-oxygen-spin)
