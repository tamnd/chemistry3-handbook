---
title: Two lamps without paint
---

The cap is clear. So the colour must be made inside, in a crystal of less than a millimetre. What can a crystal do to a colour? You know one half of the answer already. It can *take* light. Here you meet the other half.

## A colour is an energy {#sec:jnc-colour-energy}

Look at the light of the two lamps through a grating, which spreads light by its wavelength. The blue lamp has its strongest light near 467 nm and the red one near 623 nm. A photon is a packet of light, and its energy goes down when the wavelength goes up (@eq:fla-packet). With $E_\mathrm{ph}$ for the energy of one photon and $\lambda$ for the wavelength,

$$
E_\mathrm{ph} = \frac{hc}{\lambda} .
$$ {#eq:jnc-colour}

You can use it without any powers of ten. Put the wavelength in nanometres and divide 1240 by it, and you get electronvolts. The exact number is 1239.84 eV nm.

::: example ex:jnc-red-and-blue (Four lamps, four energies)
*A teacher in Portugal and a colleague from a university wrote down the typical wavelengths of four diodes: 467, 567, 586 and 623 nm [@andre2014]. Which energy does a photon of each have?*

*Divide.* $1239.84/467 = 2.65$ eV for the blue one. In the same way 567 nm gives 2.19 eV, 586 nm gives 2.12 eV, and 623 nm gives 1.99 eV.

*In words.* A photon of the blue lamp brings one third more energy than a photon of the red one, because $2.65/1.99 = 1.33$.

*Back.* The wavelengths go the other way by the same factor: $623/467 = 1.33$. If your two factors differ, you have divided the wrong way round.
:::

::: figure fig:jnc-colour-energy {fig=m3-06-colour-is-an-energy width=1}
One strip of light with two scales. Above it stands the wavelength, below it the energy of one photon. The marks are the four diodes of [@andre2014].
:::

@fig:jnc-colour-energy has a trap in it. The two scales run in opposite directions, and only one of them can have equal steps. Here the wavelength has them. So the marks for 2 and 3 eV lie far apart, and those for 3 and 4 eV would be close together.

## A gap that takes and a gap that gives {#sec:jnc-takes-gives}

A crystal with a gap takes a photon when the photon brings at least the gap. An electron goes up into the empty band and leaves an electron hole behind. This is how silicon looks grey and gallium phosphide orange (@sec:mse-edge).

Now run the film backwards. An electron sits in the upper band, and an electron hole in the lower one. The electron falls down into the empty seat. Its energy must go somewhere, and it can leave as *one photon*. The photon then has about the energy of the gap,

$$
E_\mathrm{ph} \approx E_\mathrm{g} .
$$ {#eq:jnc-photon-gap}

::: figure fig:jnc-in-and-out {fig=m3-06-light-in-light-out width=1}
One gap, used in two ways. Left, light goes in and makes an electron and an electron hole. Right, the two meet, and light goes out.
:::

This looks like a mirror image, but there is a difference. A crystal that *takes* light is not choosy. Each photon above the gap will do, so silicon takes red, green and blue. A crystal that *gives* light is choosy. Before an electron falls, it has bumped its way down to the bottom of the upper band, in a time that is much shorter than its wait for the fall. The electron hole has gone to the top of the lower band. So the fall is always about as deep as the gap, whatever the electron had before. This is why the light of a diode has one colour and the light of a hot wire has all of them.

"About" is a careful word. The carriers shake with the warmth, and so the light is spread a little. How much?

::: example ex:jnc-width (How sharp is the colour?)
*In a simple model the photons of a warm crystal have energies in a hump that is about $1.8\,k_\mathrm{B}T$ wide. How wide is the light of the blue and of the red lamp, in nanometres, at 300 K?*

*The width as an energy.* $1.8 \times 0.02585\ \mathrm{eV} = 0.0465$ eV. It is the same for both.

*The width as a share.* For blue this is $0.0465/2.655 = 0.0175$ of the energy. A small share of the energy is the same share of the wavelength. So the light is $0.0175 \times 467 = 8.2$ nm wide.

*Red.* $0.0465/1.990 = 0.0234$, and $0.0234 \times 623 = 14.6$ nm.

*Back.* The light of real lamps is wider. The encyclopedia lists 24 to 27 nm for three colours [@wikipedialightemittingdiode2026]. So warmth explains a part of the width. The rest comes from the crystal, and Section 6.5 says how. A width of 27 nm is still small next to the 300 nm that an eye sees.
:::

## Two ways to ask for the gap {#sec:jnc-two-ways-plan}

You now have one way to find the gap of a crystal in a lamp: look at its colour and divide. It asks the photons.

There is a second way, and it asks the electrons. To lift an electron over the gap, somebody has to pay. In a lamp the battery pays, and an electron that crosses 1 V takes 1 eV from it. So a lamp with a gap of 2.65 eV should want about 2.65 V, and one with 1.99 eV about 1.99 V. The table shows four lamps from a school laboratory. The rule is nearly right, and *nearly* is the interesting word.

| Colour | Wavelength / nm | Voltage of the first glow / V |
| --- | ---: | ---: |
| red | 623 | 1.78 |
| orange | 586 | 1.90 |
| green | 567 | 2.00 |
| blue | 467 | 2.45 |

The values are typical ones from [@andre2014]. To understand why the voltage has anything to do with the gap, you must know what is in the crystal and where the voltage sits in it. This takes two sections. Then we come back to the table with a ruler.

::: check chk:jnc-which-gap
1. A crystal has a gap of 2.3 eV. Which wavelength does it give when electrons fall over the gap, and which colour is that? Use @fig:jnc-colour-energy.
2. The same crystal lies in white light. Which photons does it take, and which ones pass?
3. A lamp gives light of 940 nm. Can you see it? Which gap does its crystal have?
:::

::: figure fig:jnc-check-gap {fig=m3-06-check-which-gap width=1}
For the check questions: the colours that an eye sees, with the energy below. Three gaps are marked A, B and C, and each one belongs to one question or to none.
:::
