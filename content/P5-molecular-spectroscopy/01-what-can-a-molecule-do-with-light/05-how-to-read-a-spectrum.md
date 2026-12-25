---
title: How to read a spectrum
---

Open four books on four kinds of spectra. In the first one the lines stand up like grass. In the second they hang down like icicles, and the numbers below them run backwards. The third has a broad hill, and the fourth has peaks but no light on either axis, only electrons. The four pictures may all be of the same gas.

Nobody planned this. Each trade drew its first spectra as its first machines did. You can live with it, if you ask four questions before you look at any peak.

## Up or down? {#sec:wlt-up-or-down}

Begin with the axis that stands. A machine compares the light that comes through with the light that went in. The share that passes is $I/I_0$. For 40 photons of 100 it is 0.40, or 40 percent. Volume A1 calls it the transmittance (@def:bee-transmittance). On such a curve a line hangs down.

The other choice is the absorbance (@def:sol-absorbance),
$$ A = -\log_{10}\frac{I}{I_0}, $$ {#eq:wlt-absorbance}
and on this curve the same line stands up. For 40 percent it is 0.40, by an accident of the numbers. For 10 percent it is 1, for 1 percent it is 2.

::: figure fig:wlt-transmittance-and-absorbance {fig=p5-01-transmittance-and-absorbance width=1}
The same three lines, drawn twice. Above, the share that passes. Below, the absorbance. The third line has ten times as many molecules in the light as the second, and only the lower curve says so. The lines are invented.
:::

Which one is better? The upper one shows what the detector sees. But twice as many molecules do not take twice as much light, because the second half of them stands in the shadow of the first half. The logarithm repairs this: twice the molecules, twice the absorbance. So this volume draws infrared bands upward as absorbance, from here on.

There is a limit, and the machine hides it. At an absorbance of 3 only one photon in a thousand passes. The detector then sees mostly its own noise and light that went astray (@def:bee-stray-light), and the top of such a peak tells you nothing.

## The shadow of one molecule {#sec:wlt-shadow}

The absorbance belongs to a tube with some gas in it. Take a longer tube, and it changes. What belongs to the molecule itself?

Think of each molecule as a small dark disc in the beam. If the discs are few, the share of the light that they take is the share of the area that they cover. This area is a number for one molecule.

::: definition def:wlt-cross-section (Absorption cross section) {lean="none: a definition"}
The **absorption cross section** $\sigma$ of a molecule, for light of one wavenumber, is the area of the shadow that would take as much light as the molecule does. Its unit is cm² for each molecule. With $n$ molecules in each cubic centimetre and a path of $l$ centimetres,
$$ I = I_0\,\mathrm{e}^{-n\sigma l}. $$ {#eq:wlt-cross-section}
:::

It is the law of Beer and Lambert (@law:bee-beer-lambert) for people who count molecules instead of moles. To change over, compare the two laws. A mole in a litre is $6.022\times 10^{20}$ molecules in a cubic centimetre, and between the two kinds of logarithm there is the factor $\ln 10 = 2.303$. So
$$ \sigma = \frac{1000\,\ln 10}{N_\mathrm{A}}\;\varepsilon = 3.82\times 10^{-21}\,\varepsilon , $$ {#eq:wlt-shadow}
with $\sigma$ in cm² and $\varepsilon$ in L/(mol cm).

::: example ex:wlt-shadow-of-a-molecule (The shadow of a dye)
A strong dye has $\varepsilon = 10^5$ L/(mol cm) at the top of its band. How large is its shadow, and is it as large as the molecule?

*The shadow.* $\sigma = 3.82\times 10^{-21} \times 10^5 = 3.82\times 10^{-16}$ cm². One ångström is $10^{-8}$ cm, so a square ångström is $10^{-16}$ cm², and the shadow is 3.8 Å². A round disc of this area has a radius of 1.1 Å.

*The molecule.* A flat ring of six carbon atoms already covers more than this, and a dye has several rings. So even a strong dye catches only a part of the light that goes through its own area.

*The same number a second way.* Take a layer with 0.916 for $n\sigma l$, which is $-\ln 0.40$. It lets 40 percent through. Its absorbance is $0.916/2.303 = 0.398$, and $-\log_{10} 0.40 = 0.398$. The two laws agree.
:::

The disc is only a picture. The wave of green light is a thousand times longer than the molecule, and nothing about the light is as sharp as the edge of a disc. Also, the shadow has no fixed size. It is large at one wavenumber, and one hundredth of a wavenumber beside a sharp line it can be nearly zero. For a narrow line in a thin gas the shadow at the top can be larger than the molecule itself. Chapter 2 asks what the *area below* the whole curve says, and that is the better question.

## Left or right? {#sec:wlt-left-or-right}

Now the axis that lies. It may have nanometres, micrometres, wavenumbers, gigahertz or electronvolts. You can change them all into each other. But look first for the end where the photons are rich.

- On an axis with wavelengths, rich photons are at the *small* numbers, so on the left.
- On an axis with frequencies, wavenumbers or energies, rich photons are at the *large* numbers.
- In an infrared spectrum of practice the wavenumbers run from right to left, from 4000 on the left to 400 on the right. So rich photons are on the left here too. The first machines had a scale of wavelengths, and nobody wanted to turn the old pictures round.

::: figure fig:wlt-axis-that-runs-backwards {fig=p5-01-axis-that-runs-backwards width=1}
The comb of carbon monoxide on three axes, with an arrow that points to more energy. Above, over the wavelength. In the middle, over the wavenumber from right to left, as in practice. Below, over the wavenumber from left to right, as in the pictures of this volume that explain a law. The places are measured [@plyler1960], and the depths and nine places that the table leaves out are calculated.
:::

In this volume each axis of this kind has an arrow with the words "more energy". Other books do not have it, so draw it in, with a pencil.

One trap is worth a warning. Equal steps on a scale of wavelengths are not equal steps of energy. A band that looks narrow at 200 nm can be wider, in energy, than a band that looks broad at 800 nm. When you want to compare widths or distances, change to wavenumbers first.

## What did the machine measure, and what did it compute? {#sec:wlt-what-the-machine-did}

No detector has ever measured an absorbance. It measures how much light arrives. This curve is ugly: it has the hill of the lamp, the hollows of the glass or the mirrors, and lines from the water and the carbon dioxide of the air in the room. The machine takes such a curve two times, once without the sample and once with it. Then it divides, and all that is common to both falls out (@fig:wlt-what-the-machine-did).

::: figure fig:wlt-what-the-machine-did {fig=p5-01-what-the-machine-did width=1}
From two ugly curves to a clean one. The two raw curves are measured, the share and the absorbance are computed from them. The curves are invented.
:::

So a spectrum is a quotient. If something in the beam has changed between the two runs, it stays in the result as a false line. Breath in front of the machine is enough, and it can even give a peak that points the wrong way. When you see a strange line, ask for the two raw curves.

Even the raw curve may be a sum on a computer. In most infrared machines of today the detector sees no colours at all, only a signal that changes while a mirror moves. Chapter 12 tells how a spectrum comes out of it.

Not each spectrum needs an empty run. A lamp or a flame is measured by its own light. And when light knocks out electrons, the machine sorts the electrons by their speed and counts them.

## Four spectra of one gas {#sec:wlt-four-spectra}

Now read. Here are four spectra of carbon monoxide, one for each job.

::: figure fig:wlt-four-spectra {fig=p5-01-four-spectra-one-page width=1}
The four jobs of one molecule, each with the axes of its own trade. The lines of turning are computed from the constants, the places of the comb are measured [@plyler1960] but for nine that are calculated, and the far ultraviolet steps and the three energies of the lost electron are drawn from the constants and values of [@nistwebbookco2026]. The heights are drawn, not measured.
:::

*The first one* has gigahertz below. The lines stand up and have equal distances of 115 GHz. That is 3.845 cm⁻¹, so the molecule turns. Rich photons are on the right.

*The second one* has wavenumbers that run backwards, and the lines hang down. 2143 is in the middle, so the molecule shakes, and the teeth say that it turns as well.

*The third one* has nanometres. The band begins on the right, at 154.4 nm, and its steps go to the left: 151.0, 147.8, 144.8. An electron is lifted, and the steps are the shaking in the upper state. Rich photons are on the left.

*The fourth one* has electronvolts below, and electrons are counted. All the light has one energy, 21.22 eV, from a lamp with helium. What a packet has left after it has knocked out an electron is the energy of motion of this electron. The machine measures it and subtracts. So 14.01, 16.54 and 19.67 eV are the energies that it takes to pull three different electrons out. It is the only one of the four in which the light fits always.

::: figure fig:wlt-check-read-the-axes {fig=p5-01-check-read-the-axes width=1}
For question 1. A spectrum without a word about what it is.
:::

These are the four questions for any spectrum that you will ever meet:

1. What stands below the axis, and at which end are the rich photons?
2. Does a line stand up or hang down, and is the height a share or a logarithm?
3. What was compared with what?
4. Which of the four jobs has packets of this size?

::: check chk:how-to-read-a-spectrum
1. Ask the four questions about @fig:wlt-check-read-the-axes. You have met this gas. Which one is it?
2. Two peaks in a spectrum have the absorbances 0.5 and 1.0. Which shares of the light pass? How many times more molecules does the second one need, if both belong to the same line?
3. A machine measures the empty run in the morning. At noon the air in the room is more humid, and somebody measures a sample. What will the spectrum show that the sample does not have?
4. A band goes from 200 to 210 nm, and another one from 800 to 850 nm. Which one is wider in energy?
:::
