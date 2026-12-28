---
title: Molecules That Fly
---

## Towards you and away from you {#sec:wid-towards-and-away}

An ambulance comes along the street, passes you and drives away. Its horn is higher while it comes and lower while it goes. The horn did not change. You met more waves in each second while it came towards you.

Molecules do this all the time, and light does it too. A molecule that flies against the light meets the waves faster. A colour that is a little too red for a resting molecule looks right to this one, and the molecule takes it. A molecule that flies away with the light needs a colour that is a little too blue. The third one flies to the side. It takes exactly the colour of the table (@fig:wid-towards).

::: figure fig:wid-towards {fig=p5-10-towards-and-away width=1}
Three molecules in one beam of light, and the wavenumber that each of them takes, for a speed of 300 m/s along the beam. The shifts are far too small to see, so the marks on the right are drawn on a scale of their own. Calculated.
:::

How large is the shift? The rule is the same as for the horn, with the speed of light in place of that of sound:

$$ \tilde\nu_\text{taken} = \tilde\nu_0\left(1 - \frac{v}{c}\right), $$ {#eq:wid-shift}

where $v$ is the speed along the beam, counted positive for a molecule that flies *against* the light. A molecule of carbon monoxide flies along a given direction with about 300 m/s. Light is a million times faster. So the shift is one part in a million: 0.002 cm⁻¹ at 2143 cm⁻¹. That is little. But compare it with the $2\times10^{-10}$ cm⁻¹ of the last section. It is ten million times as much.

## A crowd of speeds is a line {#sec:wid-crowd-of-speeds}

In a gas all speeds are there at once. In P1 Chapter 13 you saw how a crowd shares its speeds. Here we need less than that, for we need the speed along one direction only. How a molecule flies up or to the side does not matter to a beam that runs from left to right.

For one direction the factor $v^2$ of @eq:gas-maxwell is not there. It counted the ways in which an arrow can point, and along one line there are only two. What stays is the price: the share goes as $\mathrm{e}^{-mv^2/(2kT)}$. This is a bell with its top at $v = 0$. Most molecules hardly move *along the beam*, however fast they fly.

Each speed takes its own colour. So you can read the bell a second time: write wavenumbers under it instead of speeds, and it is the line (@fig:wid-crowd-line).

::: figure fig:wid-crowd-line {fig=p5-10-crowd-of-speeds-is-a-line width=1}
One bell with two scales. Above: how 1000 molecules of carbon monoxide at 298 K share the speeds along the beam. Below: which wavenumber each group takes, near 2143 cm⁻¹. Calculated.
:::

::: law law:wid-doppler (The width that motion gives) {evidence=xp:gas-stern lean="none: the width of an exponential of a square, two lines of algebra"}
In a gas at the temperature $T$ molecules of the mass $m$ give a line at $\tilde\nu$ the width
$$ \Gamma_\mathrm{D} = \tilde\nu\sqrt{\frac{8\ln2\;kT}{mc^2}} = \qty{7.162e-7}{}\;\tilde\nu\sqrt{\frac{T/\mathrm K}{M/(\mathrm{g/mol})}} . $$ {#eq:wid-doppler}
The line has the shape of the bell of Gauss. This is **Doppler broadening**, after Christian Doppler.
:::

::: derivation der:wid-doppler (From the bell to the width) {lean="none: solving an equation with one exponential"}
Where is the bell at half of its height? Where $\mathrm{e}^{-mv^2/(2kT)} = \tfrac12$, so $v^2 = 2\ln2\;kT/m$. The full width of the bell on the scale of the speeds is twice this $v$:
$$ 2v = \sqrt{\frac{8\ln2\;kT}{m}} . $$
By @eq:wid-shift a speed becomes a shift when you multiply it by $\tilde\nu/c$. That is @eq:wid-doppler. The second form has the constants put in, with $m$ from the [[molar-mass]].
:::

::: example ex:wid-moving-co (Carbon monoxide in a warm room)
Compute the width by motion at 298 K for the first step of the shaking, near 2143 cm⁻¹. Then do it for the line of the opening, at 6377.4 cm⁻¹ and 22 °C.

**Solution.** $M$ is 28.0 g/mol, so
$$ \Gamma_\mathrm{D} = \qty{7.162e-7}{}\times 2143\ \mathrm{cm^{-1}}\times\sqrt{298/\qty{28.0}{}} = \qty{0.0050}{}\ \mathrm{cm^{-1}}. $$
The other line stands three times as high on the scale, so its width is three times as large: 0.0148 cm⁻¹. The speeds are the same. *The width by motion is a fixed share of the wavenumber,* here 2.3 parts in a million.

*A check from outside.* The two people of 2002 give the width by motion of their lines as 3.65 pm. At 1568 nm this is 0.0148 cm⁻¹. They computed it too, and they then built it into the curve that they laid through their points [@swann2002].
:::

## Hot, heavy, high {#sec:wid-hot-heavy-high}

The law has three handles. Look at @fig:wid-hot-heavy before you read on, and cover the columns with your hand. Which gas has the widest line?

::: figure fig:wid-hot-heavy {fig=p5-10-hot-heavy-light width=1}
The width by motion for one line of four gases at two temperatures. Calculated from the masses.
:::

- *Hotter* means faster, but only with the root. To double the width you need four times the temperature.
- *Heavier* means slower, again with the root. Methane has the widest lines in the table, because it is the lightest and because it takes the highest wavenumber.
- *Higher on the scale* means wider, and here there is no root. For the turning of a molecule, down in the radio waves, motion makes a width that is hardly there: the first line of carbon monoxide stands at 115,271 MHz, and motion spreads it over 0.27 MHz. For the violet light of an electron that jumps, the same speed makes a width of a few hundredths of a wavenumber.

A line whose width comes from motion is a thermometer that you can hold against things that you cannot touch. Solve @eq:wid-doppler for $T$, and a line from a far cloud tells you how warm the cloud is. There is one trap. If the cloud also has streams in it, one part of the gas comes towards you and another part flies away, and this makes the line wider too. So such a thermometer gives you the *highest* temperature that is possible. The gas can be colder.

::: check chk:wid-hotter-or-heavier
Two gases take light at the same place. In @fig:wid-check-hot the line of gas B is twice as wide as that of gas A, and both widths come from motion. If the two gases are of the same kind, what do you know about B? If they are equally warm, what do you know then?
:::

::: figure fig:wid-check-hot {fig=p5-10-check-hotter-or-heavier width=0.85}
Two lines at one place, both drawn to the same height. The numbers are invented.
:::

One thing should make you suspicious. In this section nothing depended on the pressure. But the line of the opening got much wider when more gas was there. Motion cannot do that, because the speeds in a gas do not care how many molecules there are. We need the third suspect.
