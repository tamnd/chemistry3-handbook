---
title: Summary
---

Cover the words on the arrows of @fig:sky-summary-map. Say for each picture which temperature you read, and where the thing is that has it.

::: figure fig:sky-summary-map {fig=p5-13-summary-map width=1}
One question for the air and for the stars: from where does this light come, and how warm is it there?
:::

- *Everything shines.* A warm body sends light, and the colour at which it sends most tells its temperature. A place on the Earth sends most near 565 cm⁻¹ (@law:sky-planck).
- *A thermometer for each colour.* Any amount of light can be told as the temperature of a black body that would send it (@def:sky-brightness-temperature).
- *Who takes part.* A molecule takes this light only when its charge swings. Nitrogen, oxygen and argon do not, and they are more than 99 of 100 parts of dry air (@sec:sky-charge-must-swing).
- *Taken, shared, sent.* A molecule that has taken a photon gives its energy to its neighbours long before it could shine. The floor of air sends light of its own, by its own temperature (@sec:sky-taken-shared-sent).
- *The last stop.* The light that leaves comes from the height above which there is one shadow over each point (@law:sky-light-leaves-from-depth-one).
- *The bite is cold air.* In the middle of the band the last stop is high, and there it is cold. Where it is not colder, there is no bite (@sec:sky-bite-is-gone).
- *Black, and still growing.* More gas moves the edges. The wings fall by equal factors, so each doubling makes the same step (@law:sky-wings-and-logarithm).
- *Two lines, one cold cloud.* The lines of carbon monoxide show how the molecules stand on their ladder, and so how warm the cloud is (@eq:sky-ratio-to-temperature).
- *Coming or going.* A line that is moved tells the speed along our line, and nothing about the speed across it (@law:sky-doppler).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------------------- | ------------ | -------------------------- |
| $\tilde\nu_\text{top} = 1.961\,T$ | @eq:sky-top | light counted for each cm⁻¹; $T$ in K |
| $\lambda_\text{top} = 2898/T$ | @eq:sky-top-in-micrometres | light counted for each µm; $T$ in K |
| $T = 1.4388\,\tilde\nu/\ln(1+q)$ | @eq:sky-strip-to-temperature | a narrow strip; the result is the temperature of a black body |
| edge moves by $\ell\ln2$ for each doubling | @eq:sky-doubling | the middle is black, and the wings fall by equal factors |
| $F_2/F_1 = 32\,\mathrm{e}^{-11.06/T}$ | @eq:sky-ratio-to-temperature | thin cloud of $\ce{CO}$, levels filled by bumps; $T$ in K |
| $\Delta\nu/\nu = v/c$ | @eq:sky-doppler | speeds far below that of light |

Three numbers are worth knowing by heart. The bend of carbon dioxide stands at 667 cm⁻¹. Its last stop has about 220 K, while the ground has 288 K in the mean. And the first line of carbon monoxide stands at 115 GHz.

## What goes wrong

| What one says | What is right |
| ------------------------------ | ------------------------------------------ |
| "The gas is a lid that throws heat back." | It takes light and sends its own (@sec:sky-lid). |
| "Black means that no light comes out." | Light comes from higher and colder air (@sec:sky-black-is-black). |
| "So little gas cannot matter." | Count the shadows over one point, not the share (@sec:sky-so-little). |
| "The ozone hole lets the heat in." | Another light and another direction (@sec:sky-ozone-hole). |
| "The top of the hill is one colour." | It depends on the axis (@sec:sky-one-top). |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\tilde\nu$, $\Delta\tilde\nu$ | wavenumber, and the width of a strip, cm⁻¹ | @eq:sky-planck |
| $\lambda$ | wavelength, µm | @eq:sky-top-in-micrometres |
| $T$ | temperature, K | @law:sky-planck |
| $F$ | light that leaves one square metre in a strip, W/m² | @eq:sky-strip-to-temperature |
| $\tau$ | optical depth: the mean number of shadows over one point | @def:sky-optical-depth |
| $\sigma$ | shadow of one molecule, m² | @def:sky-optical-depth |
| $\ell$ | the step in cm⁻¹ over which the wings fall by the factor e | @law:sky-wings-and-logarithm |
| $J$ | number of the turning; a line has the $J$ of its upper level | @eq:sky-line-light |
| $F_J$ | light of the line that falls from $J$, W/m² | @eq:sky-line-light |
| $v$ | speed along our line, km/s | @law:sky-doppler |

## Six questions for tomorrow

1. Why does nitrogen not appear in the heat light of the Earth, although most of the air is nitrogen?
2. A strip shows 220 K. Which three sentences about the air could be true?
3. The middle of the band is black. Why does more gas still change something?
4. What would the bite look like if the air got warmer on the way up?
5. Why do astronomers use a poison that makes up a small part of a cloud, and not hydrogen?
6. Which sentence of this chapter did a satellite measure, and which one did a model give?
