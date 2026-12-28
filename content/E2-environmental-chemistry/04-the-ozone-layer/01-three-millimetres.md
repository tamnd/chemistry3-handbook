---
title: Three Millimetres
---

## A layer that is not a layer {#sec:ozn-three}

Ozone is a gas of three oxygen atoms, $\ce{O3}$. In the air you never meet it by itself. Nine tenths of it are in the stratosphere, most of that between 15 and 35 km. There it is mixed into the thin air as a trace, at most eight molecules in a million. This zone of the stratosphere is what people call the **ozone layer**. It has no skin and no border. If you flew through it, you would see nothing.

How much is it, all together? Do this in your mind. Take a column of air from the ground up to space. Pick out each ozone molecule, and bring them all down to the ground. There they have the pressure of the sea and a temperature of 0 °C. How thick is the layer that you get?

Three millimetres. It is as thick as two coins on top of each other (@fig:ozn-three-mm). The whole air, treated in the same way, would be 8 km thick.

::: figure fig:ozn-three-mm {fig=e2-04-three-millimetres width=1}
All the ozone overhead, brought down to the ground at 0 °C and 1 atm. A mean column is 3.0 mm, and the deepest hole of the table in this chapter, in 1994, left 0.92 mm. The coins are drawn beside it to the same scale; each is 1.5 mm thick.
:::

::: definition def:ozn-dobson-unit (Dobson unit) {lean="none: a unit"}
One **Dobson unit**, 1 DU, is as much ozone over the ground as makes a layer of 0.01 mm at 0 °C and 1 atm. A column of 300 DU is a layer of 3.00 mm.
:::

The unit has its name from Gordon Dobson, who built the instrument of the hut. A mean over the whole earth and the year is about 300 DU. The number changes from place to place and from day to day, because the winds up there move the ozone about. Over the tropics it is about 260 DU all year round. Near the poles it goes up to 500 DU in a good spring.

::: example ex:ozn-three-mm (Three hundred Dobson units)
How many molecules are over one square centimetre at 300 DU? How many grams are over a square metre? And which part of all the air is it?

A guess first: 3 mm of gas is hardly anything. A few grams?

The sum. The layer over 1 cm² has a volume of 0.300 cm³. One mole of a gas fills 22,414 cm³ at 0 °C and 1 atm. So there are
$$ \frac{\qty{0.300}{}}{22{,}414}\times \qty{6.022e23}{} = \qty{8.06e18}{}\ \text{molecules over each cm}^2. $$
Over a square metre there are ten thousand times as many, or 0.134 mol. Ozone has 48.0 g/mol, so this is 6.4 g. Above the same square metre there are ten tonnes of air (@sec:atm-what-a-pressure-weighs), which is $3.6\times 10^5$ mol. The share is $0.134/(3.6\times 10^5)$, or 0.4 ppm.

*What this means:* the ozone over a square metre is as heavy as one sheet and a quarter of A4 paper. One DU is $2.69\times 10^{16}$ molecules over a square centimetre.
:::

## What it takes from the light {#sec:ozn-light}

Six grams over a square metre. What can so little do?

It can stop light, if the light has the right colour. The sun sends us visible light, from about 400 to 700 nm, and beyond the violet end it sends *ultraviolet*. People cut the ultraviolet in three parts by its wavelength. UV-A goes from 400 down to 315 nm, UV-B from 315 to 280 nm, and UV-C lies below. The shorter the wave, the more energy each photon has, and the more harm it does in a living cell.

The law is the one that you know from coloured water (@eq:sol-beer-lambert). Each thin slice of ozone takes the same share of the light that comes to it. So the light falls like a power, and a small change in the exponent is a large change in what is left. @fig:ozn-which-light shows it for a column of 300 DU and the sun overhead.

::: figure fig:ozn-which-light {fig=e2-04-which-light-stops width=1}
The share of the sunlight that gets through 300 DU of ozone, and through 100 DU. The sun is overhead, and only ozone is counted. Below 290 nm next to nothing gets through. At 305 nm the small column lets through nearly three times as much. Computed from measured cross sections [@wmo1985].
:::

| Light | Through 300 DU | Through 100 DU |
| --- | ---: | ---: |
| 253 to 256 nm (UV-C) | $6\times 10^{-41}$ | $4\times 10^{-14}$ |
| 294 to 298 nm (UV-B) | 0.7 percent | 19 percent |
| 303 to 308 nm (UV-B) | 23 percent | 61 percent |
| 313 to 317 nm (its border) | 67 percent | 87 percent |
| 338 to 342 nm (UV-A) | 99 percent | 99.7 percent |

Read the first line again. For UV-C it makes no difference if a hole is over your head or not. A third of the ozone still stops all of it. And for UV-A it makes none either, because ozone hardly takes it. The whole quarrel is about the narrow band in the middle, a strip of thirty nanometres. There 3 mm of gas decide how fast skin burns.

This is also how the instrument in the hut works. It looks at two waves in or near this band. The sun gives both, and what comes down differs with the ozone. If you know how strongly ozone takes each of the two, the *ratio* of the two tells you the column. A thin cloud or a dusty lens weakens both nearly alike, and the ratio stays.

*Never look at the sun to test any of this.* It harms the eye, and no eye can see ultraviolet light. The instrument looks for you.

::: check chk:ozn-du
@fig:ozn-check-du shows the ozone over two places, slice by slice.

1. Which place has the larger column in Dobson units?
2. How thick is each layer on the ground, and how many grams of ozone are over a square metre at A?
3. Over B the ozone sits higher. Does more or less ultraviolet reach the ground there?
:::

::: figure fig:ozn-check-du {fig=e2-04-check-du width=1}
For @chk:ozn-du. Two columns of air, cut into slices of 10 km. The number is the ozone of the slice in DU. Invented values.
:::
