---
title: How Far Must It Go?
---

The computer asks its question for one wavenumber after the other. Could it ask for 2100, then for 2100.001, and see finer and finer things? It can ask. But the sum may have no answer to give. How fine you can see is not decided in the computer. It is decided by the rail on which the mirror runs.

## The answer to the prediction {#sec:ift-path-and-detail}

Two lines are $\qty{1}{cm^-1}$ apart. In one centimetre of path the one makes 2100 waves and the other 2101. Stop after 0.2 cm, and the second is ahead by a fifth of a wave. They are still nearly in step. Nothing in the record tells you that there are two. After 0.5 cm they are against each other for the first time, and the sum has faded. But a single wide line would fade as well. After 1 cm the sum swells again, and this no single line can do.

::: figure fig:ift-further {fig=a3-07-further-is-finer width=1}
The same two lines, after four different path differences. The broken lines show where they stand.
:::

So the second choice was right: about 1 cm. The guitar had said it already.

::: law law:ift-path-and-detail (Path and detail) {lean="none: a rule of thumb; how near is near enough is an agreement"}
The finest detail that an interferometer can show is about one divided by the longest path difference:
$$\Delta\tilde\nu \approx \frac{1}{\delta_\mathrm{max}}.$$ {#eq:ift-path-and-detail}
:::

"About" is there for a reason. How deep must the valley between two hills be, before you say "two"? Different people answer differently, and so do the makers of instruments. But nobody gets from 1 to 0.1 by a better computer.

::: example ex:ift-one-centimetre (How far does the mirror go?)
*The question.* How far does the mirror travel to part two lines at a distance of $\qty{1}{cm^-1}$? And for $\qty{4}{cm^-1}$, a common setting for solids?

*Path first.* $1/1 = \qty{1}{cm}$, and $1/4 = \qty{0.25}{cm}$.

*Then the mirror.* It goes half of this: 0.5 cm, and 0.125 cm. That is little more than a millimetre.

*Look back.* For $\qty{0.001}{cm^-1}$ the path is 10 m, and instruments of this kind are for sale [@wikipediaftir2026]. They are not small.
:::

Do you always want the longest way? No. The bands of a solid or a liquid are 10 or $\qty{20}{cm^-1}$ wide. Their waves have faded away after a millimetre of path, and from there on the detector writes nothing but noise. Whoever goes on collects noise, and pays for it with time.

## A laser as a ruler {#sec:ift-laser-ruler}

Now a worry. All this works only if you know at each moment where the mirror is, and to a small part of a micrometre. A rail with a millimetre scale will not do. What is so fine, and so even?

Light is. The instrument sends the red light of a small laser through the same mirrors. This light has one colour, so it writes one wave (@law:ift-one-colour), and each top of this wave says: the path has grown by one wavelength. The other detector takes a reading at each of these marks [@wikipediaftir2026].

::: remark rem:ift-closed-laser (The laser and your eyes)
The light of a laser in such an instrument can blind in an instant; the instrument is closed, and a switch turns the light off when somebody opens it. A strong laser harms the eye faster than you can blink, and with invisible light you may not even notice [@wikipedialasersafety2026]. In this chapter the lasers are words and drawings.
:::

::: figure fig:ift-laser-ruler {fig=a3-07-laser-as-a-ruler width=1}
The laser writes a fast wave below. At each of its tops the instrument reads the infrared light above.
:::

::: example ex:ift-laser-ruler (How many marks in a centimetre?)
*The question.* The red light has a wavelength of 632.99 nm. How many marks are there in 1 cm of path, and how many while the mirror goes 1 cm?

*Count waves.* $\qty{1}{cm}$ is $\qty{10000000}{nm}$, and $10{,}000{,}000/632.99 = 15{,}798$ for each centimetre of path.

*The mirror.* It goes 1 cm while the path grows by 2 cm: 31,596 marks.

*What is it good for?* A wave needs at least two readings in each turn, or it is mistaken for another (@law:fou-half-the-rate). With one reading for each mark, one can read up to $15{,}798/2 = \qty{7899}{cm^-1}$. Bonds end near 4000, so there is room to spare.
:::

There is a gift in this. The scale of the spectrum now hangs on the wavelength of a laser, and that stays the same from day to day. In a spectrometer with a grating it hangs on screws and bearings.

## Where the feet come from {#sec:ift-feet}

At the end of its rail the mirror stops, and the record stops with it. If a wave is still going strong at this moment, it is cut off as with a knife. The computer does not know that somebody has cut it. It has to explain a wave that is there and then suddenly is not, and it does so with a line that has small waves at its feet.

::: figure fig:ift-cut {fig=a3-07-cut-off-too-soon width=1}
Left, a wave that is cut off, and its line. Right, the same wave, made to fade before the end.
:::

The deepest foot goes 22 % of the height below the ground. Somebody could take this for a small line, or for negative light. The cure is to let the record fade out before it is over: the readings are multiplied by a number that falls from one to zero. Then the feet are only 5 % high. But look at the width. The line has become half as wide again. Nothing is free here (@sec:fou-feet tells more).

## The air between the mirrors {#sec:ift-air}

In Chapter 1 we asked of each instrument: *what does it say when there is no sample?* So take the sample out. What is left is the lamp, seen through the air of the box.

::: figure fig:ift-air {fig=a3-07-air-in-the-beam width=1}
The empty beam. The heights are a model. The places of the gaps are known from measurements [@shimanouchi1972].
:::

Carbon dioxide takes out light at 667 and $\qty{2349}{cm^-1}$, and water vapour near 1595 and between 3650 and 3760. This is what stands in the beam on each day of the year. The instrument deals with it by dividing: first a record without the sample, then one with it, and the second spectrum is divided by the first. If the air is the same in both, it falls out.

*If.* You breathe out water and carbon dioxide while you put in the sample. Then the second record has more of both than the first, and the spectrum shows a small band near 2349 that belongs to you. (@sec:ifr-air shows how such a trace looks in a finished spectrum.) So the box is closed, or dry gas without carbon dioxide flows through it, and the empty beam is measured again now and then.

## All at once {#sec:ift-all-at-once}

And why the whole effort? A grating gives you the spectrum directly. Nobody has to multiply and add.

Think of the time. You have, say, 256 places in your spectrum and one minute. With a slit each place gets a quarter of a second, and for the rest of the minute its light falls on the metal beside the slit and warms it. With the mirror each place is on the detector for the whole minute.

::: figure fig:ift-all-at-once {fig=a3-07-all-at-once-wins width=1}
The same three lines, the same time, the same noise of the detector. Left with a slit, right with a moving mirror. Computed with a noise from a random number generator.
:::

If the noise comes from the detector and is there with or without light, then a time that is $M$ times as long brings the root of $M$. For $M$ places measured at once the gain is at best
$$G = \sqrt{M}.$$ {#eq:ift-gain}
In textbooks this is called Fellgett's advantage, after Peter Fellgett.

*At best.* The simple instrument of @fig:ift-beam-splits does not reach it. Two things take a part away. Half of the light goes back to the lamp, so the wave of each colour is only half as high as it could be. And a cosine is not always at its top. Near its zero a reading says next to nothing about this colour, and this costs another factor of $\sqrt 2$. Together:
$$G_\mathrm{simple} = \sqrt{M}\cdot\frac{1}{2}\cdot\frac{1}{\sqrt 2} = \sqrt{\frac{M}{8}}.$$ {#eq:ift-gain-simple}
For the 256 places of @fig:ift-all-at-once this is 5.7, and that is what you see.

::: example ex:ift-nine-hundred (What does it bring from 4000 to 400?)
*The question.* A spectrum goes from 4000 to $\qty{400}{cm^-1}$ in steps of 4. How much better is the mirror than a slit, in the same time and with the same detector?

*Count the places.* $(4000 - 400)/4 = 900$.

*At best* $\sqrt{900} = 30$ times. *In the simple instrument* $\sqrt{900/8} = 10.6$ times.

*In time.* A slit would have to go on $10.6^2 = 112$ times as long for the same picture. What takes the mirror one minute would take the slit nearly two hours.
:::

Is it always so? No, and this is a good question to ask a salesman. The gain comes from noise that is there without any light. The faint warmth of the infrared is such a case. In visible light it is different. There detectors are so good that the noise is that of the light itself, the rain of the photons from Chapter 2. Then all colours together bring all their noise together, and it spreads over the whole spectrum. We tried it in our model: with this kind of noise the simple mirror is half as good as a slit, for a lamp whose light fills all places evenly. (With a few narrow lines on a dark ground it is the other way round. Their noise is spread over all places, the lines are not, and the highest line can gain.) So nobody builds the spectrometer for visible light in this way without a special reason.

## A drop on a diamond {#sec:ift-diamond}

One more thing must be said about the sample. Most solids and many liquids are far too dark for infrared light. A layer of water as thick as a sheet of paper lets nearly nothing through at some places. In former times people pressed thin discs or thin films. Today there is often a small crystal in the middle of the instrument, and somebody puts a drop or a crumb on it.

::: figure fig:ift-diamond {fig=a3-07-drop-on-a-diamond width=1}
The light turns back at the upper face of the crystal. But it reaches a little way out, into the drop. Right, how it fades there. Not to scale.
:::

The light stays inside the diamond and is thrown back at its upper face, as you see the surface of a pool from below like a mirror. Yet it does not turn exactly at the face. It reaches out into the drop, about 0.5 to 2 µm, and what the drop takes away there is missing at the detector [@wikipediaatr2026]. The layer is always thin enough, for the light makes it thin by itself.

Two things follow, and you will meet both. For light of 10 µm we compute a depth of 2.0 µm, and for 3.3 µm only 0.7. So in such a spectrum the bands near 3000 come out smaller than in a spectrum through a thin film, and they do so for this reason and not because of the sample. And the diamond itself takes light between 1900 and $\qty{2600}{cm^-1}$ [@wikipediaatr2026]. A little noise there is no news.

::: figure fig:ift-check-far {fig=a3-07-check-how-far width=1}
Three instruments and their longest path differences.
:::

::: check chk:ift-far
Look at @fig:ift-check-far.

1. What is the finest detail for each of the three?
2. A plastic has bands that are about $\qty{20}{cm^-1}$ wide. Which instrument is enough?
3. Two lines of a gas are $\qty{0.3}{cm^-1}$ apart. Which instrument can part them?
4. How far does the mirror of C travel, and how many marks does the red laser give on this way?
5. Somebody says: "Then I always take C." What do you answer?
:::
