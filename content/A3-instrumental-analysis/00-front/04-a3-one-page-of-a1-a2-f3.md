---
title: Four ideas from other books
---

Do you come from another book? Then you may know all of this, and you need a quarter of an hour to see if we use the same words. Four ideas come back in every chapter. Volumes A1, A2 and F3 have them in full.

::: figure fig:a3-one-page {fig=a3-00-one-page width=1}
Absorbance, the line of standards, the scatter and the spectrum.
:::

## Absorbance {#sec:a3-page-absorbance}

Light goes through a cup, and only a tenth comes out. A second cup of the same kind takes nine tenths of *what comes to it*, so a hundredth is left. The share that comes through is the transmittance $T$ (@def:bee-transmittance). Shares multiply, and that is a nuisance. So one takes the logarithm:

$$
A = -\log_{10} T.
$$

A tenth has the absorbance 1, a hundredth has 2, and two cups add up. For light of one colour and a thin solution, the absorbance grows in step with the concentration and with the length of the way (@law:bee-beer-lambert). Both conditions matter. Chapter 4 has an instrument that breaks the first one.

## The line of standards {#sec:a3-page-standards}

An instrument does not know milligrams. You show it three or four solutions that you know, the *standards*, and you draw a line through their readings (@eq:cal-line). Then you go backwards: from the reading of the unknown solution across to the line, and down to the concentration.

The line does not begin at zero. Where it begins is the reading of the *blank*, a sample that has everything in it but the substance (@def:tru-blank). The slope says how much the reading rises for each milligram in a litre. If something else in the sample changes the slope, one puts the standards into the sample itself. This is standard addition (@def:cal-standard-addition).

## The scatter {#sec:a3-page-scatter}

You read the same thing ten times and get ten numbers. The standard deviation $s$ says how far such a reading typically lies from the middle (@def:sca-standard-deviation). When many small causes add up, the readings form a bell, and 68 percent of them lie within one $s$ of the middle (@mod:sca-bell).

Three rules do most of the work in this book:

- The mean of $n$ readings scatters by $s/\sqrt{n}$ (@law:sca-mean-of-many). Four readings halve the scatter, and a hundred bring it down to a tenth.
- Two independent errors add by their squares, so 3 and 4 make 5 and not 7 (@eq:sca-squares-add).
- No number of repeats takes away an error that is the same each time. A blank or a known sample can show it (@def:tru-trueness).

## The spectrum {#sec:a3-page-spectrum}

A spectrum is a curve over an axis, and for light the axis is a wavelength $\lambda$. Visible light goes from about 400 nm, violet, to about 700 nm, red. A photon carries the energy $hc/\lambda$ (@law:lin-photon), so violet photons carry more than red ones. Atoms and molecules take a photon when its energy fits a gap between two of their levels, and this is why each of them has a pattern of its own.

For infrared light one counts the other way round, by the number of waves that fit into a centimetre. This is the wavenumber (@def:ifr-wavenumber). It grows with the energy. Light of 10 µm has a thousand waves in a centimetre, so its wavenumber is 1,000 cm⁻¹.

A mass spectrum has another axis: the mass of an ion for each charge, $m/z$ (@sec:mas-push). No light is in it. It has the name because its picture also shows a row of lines.
