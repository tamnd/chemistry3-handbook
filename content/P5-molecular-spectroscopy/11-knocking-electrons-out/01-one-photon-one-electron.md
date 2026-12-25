---
title: One photon, one electron
---

You put a coin into a machine, take a drink and get your change. If you know the coin and the change, you know the price. You need not look at the label.

This is the whole idea of the chapter. The coin is a photon, the drink is an electron, and the change is the motion of the electron after it has left.

## The change tells the price {#sec:pes-money}

A lamp with helium in it gives light with the wavelength 58.43 nm. Each photon of it has the same energy, 21.218 eV. The light meets a thin gas. A molecule takes in one whole photon, and one electron flies out. The molecule becomes an ion with one positive charge.

Where does the energy of the photon go? There are three places. One part is the price for taking the electron out. A second part is the motion of the free electron. A third part can stay behind in the ion, when the ion begins to swing.

::: law law:pes-balance (Where the energy of the photon goes) {evidence=lab:pes-pay-for-an-electron lean="none: a balance of energy"}
One photon frees one electron from a molecule that is at rest in its lowest state. Then
$$ h\nu = E_\mathrm{i} + E_\mathrm{stay} + E_\mathrm{kin}. $$ {#eq:pes-balance}
Here $E_\mathrm{i}$ is the ionization energy that leads to the lowest vibration of the ion, $E_\mathrm{stay}$ is the energy of vibration that stays in the ion, and $E_\mathrm{kin}$ is the energy of motion of the free electron.
:::

This is @law:per-photoelectron of P1 with one more term. An atom has no bond, so nothing in it can swing. A molecule can.

You cannot see $E_\mathrm{stay}$ by itself, because the instrument measures only $E_\mathrm{kin}$. What you can compute at once is the sum of the first two terms, the energy that is *missing* at the electron:

$$ E_\mathrm{missing} = h\nu - E_\mathrm{kin} = E_\mathrm{i} + E_\mathrm{stay}. $$ {#eq:pes-missing}

Such a missing energy is the place of one line in the spectrum. People often call it a binding energy.

::: example ex:pes-nitrogen (Three speeds from nitrogen)
Light of 21.218 eV falls into nitrogen. Three strong lines have electrons with 5.64, 4.52 and 2.47 eV. What did the three electrons cost?

*Estimate.* The photon has about 21 eV, and the fastest electron took about 6 of it with it. So the first price is about 15 eV, and the last one is near 19 eV.

*Solution.*
$$ 21.218 - 5.64 = 15.58, \qquad 21.218 - 4.52 = 16.70, \qquad 21.218 - 2.47 = 18.75 \quad\text{(all in eV)}. $$

*Check.* The first number is the ionization energy of nitrogen in the tables, 15.581 eV [@linstrom2026]. The two others are the heights of two more states of the ion, which are known from the light that the ion gives off [@huberherzberg2026].

*What if the gas had no name?* Then the three prices would be a fingerprint. No other gas of this chapter has these three.
:::

Look at the order once more. The electron with 5.64 eV is the *fastest*, and its price is the *lowest*. It was held most weakly. A large change means a cheap drink.

## A machine that sorts speeds {#sec:pes-machine}

How do you find out how fast an electron flies? You bend its way.

::: figure fig:pes-machine {fig=p5-11-electron-machine width=1}
The parts of the instrument, not to scale. The lamp shines into the gas. Electrons fly out, and a slit lets a narrow beam into the space between two curved plates. An electron that is too slow hits the inner plate, and one that is too fast hits the outer plate. Only one speed gets round to the counter. Pumps keep the inside nearly empty.
:::

The two plates carry charge, and they pull at an electron as it passes. A slow electron is bent much, and a fast one is bent little. For each setting of the charge only one speed gets round the bend and into the counter. Change the charge step by step and count. The list of counts is the spectrum.

The inside is nearly empty for two reasons. An electron that hits a molecule on its way loses energy, and then its change lies about the price. And air swallows the light of this lamp completely, so the lamp and the gas share one closed space.

This page tells you how the thing works. It is a machine for a laboratory with trained people, and no part of it is for a table at home. Light of 58 nm harms eyes and skin, and no window lets it out of the machine.

::: example ex:pes-how-fast (How fast is that?)
How fast does an electron with 5.64 eV fly?

*Estimate.* One electronvolt belongs to an electron with about 600 km/s. The energy grows with the square of the speed, so six times the energy is about 2.4 times the speed, about 1400 km/s.

*Solution.* From $E_\mathrm{kin} = \tfrac12m_\mathrm{e}v^2$ follows
$$ v = \sqrt{\frac{2 \times 5.64 \times \qty{1.602e-19}{J}}{\qty{9.109e-31}{kg}}} = \qty{1.41e6}{m/s} = 1410\ \text{km/s}. $$

*Check.* This is half a percent of the speed of light, so the formula without relativity is good enough.

*What if it was the slowest group?* With 2.47 eV it is 930 km/s. An electron of the third group needs half as long again for the same way.
:::

In 1905 Einstein used the same balance for light that falls on a metal, and P1 told the story in its Chapter 5. For gases it took until the 1960s. In Leningrad a group with F. I. Vilesov measured the energies of such electrons in 1961. In London D. W. Turner built an instrument with the helium lamp in the years after, and his spectra had the lines of the vibration in them [@wikipediaups2026].

## The other coin {#sec:pes-other-coin}

How do you know that 15.58 eV belongs to the nitrogen and not to the lamp? Pay with another coin.

::: figure fig:pes-slide-the-photon {fig=p5-11-slide-the-photon width=1 interactive=slide-the-photon}
Three photons and the same molecule. The arrow of the photon gets longer, and the part above the dashed line grows with it. The part below the line, the price, stays. Calculated from the prices of nitrogen.
:::

::: check chk:pes-other-lamp
A second lamp has photons of 40.81 eV. Where do the three groups of nitrogen come now on an axis of $E_\mathrm{kin}$? And where on an axis of the missing energy?
:::

::: answer chk:pes-other-lamp
At 25.23, 24.11 and 22.06 eV on the first axis. All three have moved by the same 19.59 eV. On the axis of the missing energy nothing has moved. So a printed spectrum has the missing energy on its axis, and then two laboratories with two lamps can compare their pictures.
:::

## Read the axis first {#sec:pes-axis}

Here is the place where most mistakes in this chapter can start. A printed photoelectron spectrum has two possible axes, and they run against each other. Where $E_\mathrm{kin}$ is large, the missing energy is small. Many books also let the missing energy grow to the *left*, so that fast electrons stand on the right. In this chapter the missing energy grows to the right, and each axis carries its name.

A safe way through any such picture has three steps.

1. Read the name of the axis. Is it the motion or the missing energy?
2. Find the end with the electrons that were held *most weakly*: large motion, small missing energy.
3. Give the first band at this end to the highest orbital. Then go on from there.

::: check chk:pes-axis
@fig:pes-check-axis has a spectrum of argon without a name on the axis, only with numbers. The lamp had photons of 21.22 eV. Which quantity is on the axis? At which end were the electrons held weakly?
:::

::: figure fig:pes-check-axis {fig=p5-11-check-label-the-axis width=1}
For @chk:pes-axis. The two lines of argon as a drawing. The places are calculated from the prices 15.76 and 15.94 eV [@kramida2024], and the heights are drawn as 2 to 1.
:::

::: answer chk:pes-axis
The first electron of argon costs 15.76 eV, and no line stands there. But $21.22 - 15.76 = 5.46$ is there. So the axis is the energy of motion. The electrons that were held weakly are at the right end, where the motion is large. And the *right* line of the two belongs to the lower price.
:::

What have you gained? You can turn the picture round in your head, and you can check it with one number that you know. In the next section the lines stop being single.
