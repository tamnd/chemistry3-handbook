---
title: A lamp made of the same element
---

Nearly all atoms in the flame can absorb. So take a white lamp, a flame with zinc or sodium in it and a good spectrometer, and look for the light that is missing. People did this in the 19th century and saw dark lines (@sec:lin-the-same-line-dark). But as a measurement it fails. Why?

## How narrow is a line? {#sec:flm-narrow}

A free atom takes light of one colour only. How sharp is "one"? The atoms in a flame fly about. A sodium atom at 2,500 K makes 1,500 metres in a second. If it flies towards the lamp, the light seems a little bluer to it, and if it flies away, a little redder. You know this from the horn of a car that passes you.

The shift is as large as the ratio of the two speeds. Light makes 300 million metres in a second. So
$$ \frac{\Delta\lambda}{\lambda} \approx \frac{\qty{1.5}{} \times 10^{3}}{\qty{3.0}{} \times 10^{8}} = 5 \times 10^{-6}, \qquad \Delta\lambda \approx 5 \times 10^{-6} \times \qty{589}{nm} \approx \qty{3}{pm}. $$

The full calculation takes atoms of all speeds and directions and measures the width at half height. For sodium at 2,500 K it gives 4.4 pm. The collisions in the flame make the line wider still. We leave this out, because it does not change the argument.

::: figure fig:flm-in-slit {fig=a3-06-line-inside-a-slit width=1}
A line of 4.4 pm in a band of 1 nm, as a slit lets it through. In the upper drawing the line is thinner than the ink. The lower drawing shows a piece that is a hundred times narrower.
:::

A usual slit lets through a band of about 1 nm. Compare: 1 nm is 1,000 pm. The line is 227 times narrower than the band.

## What a white lamp would see {#sec:flm-white-lamp}

::: example ex:flm-wide-lamp (Light that never met an atom)
Send even light through a band of 1 nm. Let there be so much sodium that the atoms take *all* the light in their 4.4 pm. What absorbance does the instrument read?

*Which share is lost?* $4.4/1{,}000 = 0.0044$. The detector still gets 0.9956 of the light.

*The absorbance:* $A = -\log_{10} 0.9956 = 0.0019$.

*Read it.* We took the line as a box with sharp edges. For such a box this is as much as there can ever be, because the light beside it does not meet any atom that can take it. A real line has soft edges. With more sodium they begin to take light too, and the reading creeps a little above 0.0019. It never becomes useful, and 0.0019 is lost in the trembling of most instruments.
:::

You have met this fault. In A1 it was the light that never passed the dye (@def:bee-stray-light). Here it is not a fault of the box. It lies in the nature of the thing: the band is wide, and the line is narrow.

::: law law:flm-line-in-a-band (A line in a band) {lean="none: a share of the light is subtracted, as in the example before it"}
Even light in a band of the width $\Delta\lambda$ passes atoms that absorb only in a piece of the width $w$ inside the band. However many atoms there are, the absorbance does not get larger than
$$ A_\mathrm{max} = -\log_{10}\left(1 - \frac{w}{\Delta\lambda}\right). $$ {#eq:flm-line-in-a-band}
:::

You could use a finer slit. For $A_\mathrm{max} = 1$ the band must be no wider than $w/0.9$, and this is about 5 pm. A spectrometer that can do this exists, but it lets through little light of an ordinary lamp.

## Turn the question round {#sec:flm-same-element}

If the band cannot be made as narrow as the line, make the *lamp* narrow. Which lamp gives out exactly the light that zinc atoms absorb? Zinc atoms do.

::: definition def:flm-hollow-cathode-lamp (Hollow cathode lamp) {lean="none: a definition, with nothing to prove"}
A **hollow cathode lamp** is a closed lamp filled with a little noble gas. One of its two electrodes is a cup made of the element that is to be measured, or lined with it. The lamp gives out the sharp lines of this element.
:::

::: figure fig:flm-lamp {fig=a3-06-lamp-with-a-hollow-cup width=1}
A hollow cathode lamp and what happens in its cup. Ions of the noble gas hit the metal and knock atoms out. Collisions lift these atoms, and they shine.
:::

A voltage tears some atoms of the gas into ions and electrons. The ions fly to the cup, hit it and knock metal atoms out of its wall. These atoms are free now. In the cup they are hit and lifted, and they give out their lines [@wikipediahollowcathode2026]. The lamp is a closed glass tube under high voltage. Nobody opens it, and a lamp for copper or for nickel stays closed to its last day.

*Is the line of the lamp narrow enough?* It must be narrower than the line of the atoms in the flame, or part of its light would pass beside them again. The metal atoms in the lamp are cooler and fly more slowly, and the gas is thin, so they collide less often. For a guess, take 600 K in the lamp. Then the line of sodium is 2.2 pm wide, half as wide as in the flame.

::: figure fig:flm-lamp-line {fig=a3-06-lamp-line-narrower-than-atom-line width=1}
Three widths on one axis: the band of the slit, what the atoms can absorb, and the light of the lamp. All light of the lamp falls where atoms absorb. Widths from the speed of the atoms, for 2,500 K and for a guess of 600 K.
:::

Now the slit has an easy task. It does not have to cut out the line. It only has to keep the *other* lines of the lamp away, and they are often some tenths of a nanometre apart. The lamp has done the fine work.

In 1955 Alan Walsh published a paper on the use of atomic absorption spectra for chemical analysis [@walsh1955]. The idea lives on in the instruments with a lamp and a flame that laboratories use today.

## The five boxes in another order {#sec:flm-five-boxes}

::: figure fig:flm-instrument {fig=a3-06-absorption-instrument width=1}
The instrument for absorption, with the five boxes of this volume. The selector stands *behind* the sample.
:::

In the spectrometer for a dye the selector may stand in front of the cell. Here it stands behind the flame. The reason is the flame. It is a lamp too. It glows in many colours, and the selector keeps most of them away from the detector.

But one light passes the selector: the flame's own light in the band of the line, and with it the glow of the excited atoms. The detector would count it as light of the lamp.

::: figure fig:flm-flicker {fig=a3-06-flicker-the-lamp width=1}
The lamp goes on and off, and the glow of the flame stays. The difference between "on" and "off" is the light of the lamp by itself. A model with invented numbers.
:::

::: example ex:flm-flicker (A lamp that blinks)
A model with invented numbers. The detector shows 62 with the lamp on and 12 with the lamp off, while the sample is in the flame. With the blank it shows 112 and 12.

*Without the trick:* $A = \log_{10}(112/62) = 0.257$.

*With the trick:* the light of the lamp is $112 - 12 = 100$ for the blank and $62 - 12 = 50$ for the sample. So $A = \log_{10}(100/50) = 0.301$.

*Read it.* The glow of the flame made the absorbance 15 percent too small. It is stray light, and here it can be measured and taken away, because it does not blink.
:::

## What else takes light away {#sec:flm-background}

Grains that have not become a gas scatter light, mostly below 300 nm [@harveyac21atoms]. Molecules in the flame absorb. Both take light from the lamp, and the detector calls it zinc.

The way out uses @law:flm-line-in-a-band as a tool. Send a second light through the flame, from a lamp with an even, broad spectrum. In a band of 1 nm the zinc atoms take almost nothing of it: less than 0.001. Grains and molecules take light from the whole band. So

- the light of the zinc lamp is weakened by zinc *and* by all the rest;
- the broad light is weakened by all the rest only.

The difference is zinc. What was a fault in @ex:flm-wide-lamp is now a way to see everything *except* the atoms.

::: pitfall
The correction works if the background is even over the band. If a molecule has sharp lines of its own, the broad light and the line of the lamp see different things. Then the difference is wrong, and nothing on the screen tells you so.
:::

::: figure fig:flm-check-lamp {fig=a3-06-check-why-this-lamp width=0.95}
For the check: a flame with copper and zinc in it, and three lamps to choose from.
:::

::: check chk:flm-lamp
1. In @fig:flm-check-lamp somebody wants to know the copper. Which lamp does he take, and what does the zinc in the flame do to his reading?
2. A slit lets through 0.2 nm in place of 1 nm. How large can the absorbance of @ex:flm-wide-lamp get now?
3. Why does the instrument need a new lamp for the next element, while a spectrometer for dyes keeps its lamp?
4. The glow of the flame does not blink. What would happen if the light of the lamp and the glow both blinked together?
:::
