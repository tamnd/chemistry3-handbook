---
title: Noise, Background, Ratio
---

## Do it again {#sec:ftr-again}

A detector is never still. Even in the dark its needle trembles a little, because it is warm and its own parts are in motion. This trembling is the *noise*. It lies on the raw signal, and the sum carries it into the spectrum. A line that is lower than the noise is lost in it.

What can you do? Let the mirror go once more, and add the two signals. The gas gives the same waves each time, so they grow to twice their height. The noise is new each time. Sometimes it adds and sometimes it takes away, and it grows more slowly.

::: law law:ftr-root-of-the-scans (The root of the scans) {evidence=lab:ftr-from-the-raw-signal lean="none: the mean of independent values with the same spread, which the library Mathlib has for random variables"}
The mean of $N$ scans has the noise
$$ \text{noise}_N = \frac{\text{noise}_1}{\sqrt N}, $$ {#eq:ftr-scans}
if the noise of one scan knows nothing about the noise of the others.
:::

You have met this law before, wherever people repeat a measurement. It is good news and bad news. The good news: patience replaces a better machine. The bad news: it gets expensive soon (@fig:ftr-noise).

::: figure fig:ftr-noise {fig=p5-12-noise-and-scans width=1}
A trace of hydrogen chloride, twenty times less than in the other figures. One scan, the mean of four scans and the mean of sixteen. The thin line on top is the same spectrum without noise. Calculated, and the noise is made by us.
:::

::: example ex:ftr-sixteen-scans (Sixteen scans)
One scan takes 4 s and has a noise of 0.004 in the absorbance. The highest line that you look for is 0.010 high. You want it to stand ten times as high as the noise. How many scans do you need? And how many for a line that is ten times lower?

**Solution.** The noise must go down to 0.001, that is, to a quarter. So
$$ N = 4^2 = 16, $$
and that takes 64 s.

For a line of 0.001 the noise must be 0.0001, a fortieth: $N = 40^2 = 1600$ scans. That is an hour and three quarters.

*Ten times better costs a hundred times the time.* And after an hour the lamp is not the same any more, nor is the air in the room. At some point more scans do not help, because what is left is no longer noise.
:::

What more scans do *not* do: they do not make a line narrower. Look at the three curves of @fig:ftr-noise again. The lines have the same width in all of them. Width comes from the way, and quiet comes from the time. They are two different knobs. (And they pull at each other. A longer way takes more time for each scan, and its last part adds much noise and little signal. So nobody chooses a finer resolution than the question needs.)

## The empty beam {#sec:ftr-empty}

The ratio of @sec:ftr-to-the-band needs a second signal, the one *without* the gas. How does it look? Not smooth at all (@fig:ftr-empty). Between the lamp and the detector there is the air of the room, and two of its gases take infrared light, water vapour and carbon dioxide.

::: figure fig:ftr-empty {fig=p5-12-empty-beam width=1}
The empty beam in a room with air. The broad hill is the glowing rod with the plate and the detector. The teeth between 1400 and 1900 and between 3500 and 3900 cm⁻¹ belong to water vapour, the cuts at 667 and 2349 cm⁻¹ to carbon dioxide. Calculated, with amounts that we chose. The lines of water are placed with a simple model and may stand some wavenumbers beside the true ones.
:::

This does not matter as long as the air is the same for both signals. The ratio takes it out, together with the rod. But air does not stay the same. Somebody opens a window, somebody breathes near the machine, and an hour passes. Then the ratio does not take out the water completely, and thin lines appear in your spectrum, up or down. They belong to the room, and not to your sample (@fig:ftr-water).

::: figure fig:ftr-water {fig=p5-12-water-that-was-not-there-before width=1}
A liquid with three bands, invented. Above, the empty beam was recorded right before. Below, it was an hour old, and in the meantime the air had become more humid and lost some carbon dioxide. Calculated.
:::

You can recognize them easily. No liquid has lines as thin as these. If you see a thin comb between 1400 and 1900 *and* another one between 3500 and 3900 cm⁻¹, it is water vapour. A single pair of humps near 2349 cm⁻¹, up or down, is carbon dioxide. The cure is simple: record the empty beam again, shortly before or after the sample. Good laboratories also let dry air flow through the machine, and wait until the lines have gone.

And the other parts of the empty beam? The lamp gets a little weaker in the course of a day. If it has lost a tenth, each point of the ratio is too small by a tenth, and the absorbance is too large by $-\log_{10}0.9 = 0.046$ everywhere. The whole spectrum floats. A floating spectrum with good bands is no disaster, because you measure heights from the ground beside the band. Just do not read a band into the ground.

## A detector that is full {#sec:ftr-full}

The spike is a hundred times as high as nearly everything else in the signal. And there the machine can fail in a way that is hard to see. If the lamp is too bright, the detector or its electronics cannot follow to the top of the spike. The top is cut off.

What does the sum make of it? The spike is the place where *all* colours agree. If a piece of it is missing, the same amount is missing from each colour. Where the light is strong, this is hardly noticed. But where a strong band has taken nearly all the light, the sum finds *less than nothing*. Most programs show only the size of the result and not its sign, so they draw some light where there is none. A black band gets a flat top at the wrong height (@fig:ftr-full).

::: figure fig:ftr-full {fig=p5-12-full-detector width=1}
Left, the top of the spike is cut off, one twentieth of it. Right, what this does to an invented liquid with a strong band at 1710 cm⁻¹. Its true height is 3, and the machine draws a flat top at 1.7. The two horns stand where the sum just goes through zero. Even the band at 2950 cm⁻¹ is 5 percent too high. Calculated.
:::

You can find out with one look at the *single beam*. Below 500 cm⁻¹ our plate and our detector let nothing pass. If the curve is not zero there, it is lying, and it is lying everywhere by the same amount. The cure is less light, or less sample.

There is also an honest flat top. A band with the absorbance 3 lets one part in a thousand through. If the noise is larger than that, the machine cannot say more than "nearly nothing". So choose the amount of your sample such that the highest band which you want to *measure* stays below about 1. For the same reason nobody should compare the heights of two bands that are both black.

::: check chk:ftr-what-went-wrong
@fig:ftr-check-wrong has three spectra of the same invented liquid. In each one, one thing went wrong.

1. Which spectrum has a top that was cut off, which one has too few scans, and which one has an old empty beam?
2. For each: what do you do about it?
3. In which of the three can you still trust the *place* of the band at 1710 cm⁻¹?
:::

::: figure fig:ftr-check-wrong {fig=p5-12-check-what-went-wrong width=1}
Three spectra of one liquid, K, L and M, with one fault each. Calculated, and the liquid is invented.
:::

## Why not a prism? {#sec:ftr-prism}

There is an older way to take light apart, and you know it from school: a prism, or a plate with fine lines, a *grating*. It bends each colour by its own angle. A narrow slit lets one colour pass, the detector reads, the prism turns a little, and the next colour comes. The first infrared machine that cost little, in 1957, worked like this, with a prism made of table salt [@wikipediaftir2026]. It gave the same kind of spectrum. Why did nearly everybody change to the mirror?

::: figure fig:ftr-three-machines {fig=p5-12-prism-grating-mirror width=1}
Three ways to sort colours, and what each of them costs.
:::

Think of the time. A slit that looks at 4000 colours, one after another, has a four-thousandth of the time for each. For the rest of the time, the light of this colour falls on the metal beside the slit and is lost. The mirror machine shuts out no colour. Each colour is on the detector *all the time* (@fig:ftr-all-at-once).

::: figure fig:ftr-all-at-once {fig=p5-12-why-all-at-once-wins width=1}
Above, one colour after another: each has one piece of the time. Below, all colours together: each has the whole time. A drawing with eight colours. A real spectrum has thousands.
:::

If the noise belongs to the *detector*, and so is the same with much light and with little, then 4000 times as long for each colour means a noise that is smaller by $\sqrt{4000} = 63$. This gain has the name of Peter Fellgett [@wikipediafellgett2026]. In the infrared it is real, because infrared detectors are noisy and the light is weak.

But look at the condition. If the noise comes from the *light itself*, from photons that arrive like drops of rain, then all colours together also bring the noise of all colours together, and the gain is gone. That is so for visible light with a good detector. Therefore the machines of Chapter 8 have a grating to this day, and nearly all machines of Chapter 5 have a mirror [@wikipediafellgett2026]. *The better machine depends on where the noise comes from.*

There are two more reasons. A slit must be narrow, or the colours mix. The mirror machine needs a round hole only, and that lets more light in. And its scale is made by a wave of light, so spectra of this year and of last year fit on top of one another (@sec:ftr-ruler) [@wikipediaftir2026].

What does it cost? Nobody can see the spectrum while the mirror moves. If a truck drives past during the scan, its trembling is in *every* colour. And without a computer you have only a spike.
