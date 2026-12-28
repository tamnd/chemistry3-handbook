---
title: Push, and get a voltage
---

A quartz watch beeps. There is no magnet in its loudspeaker and no coil. There is a thin white disc, glued to a thin disc of metal. The same kind of white ceramic makes the spark in a lighter for a stove. In the lighter a push goes in and a voltage comes out. In the watch a voltage goes in and a push comes out. *Is it the same thing, played backwards?*

## The same number twice {#sec:fie-same-number}

Why some crystals do this and others cannot was a question of symmetry (@sec:fbd-push). A crystal with a centre is out. In a crystal without one, a push moves the plus charges and the minus charges by different amounts, and a moment is left over.

::: figure fig:fie-press {fig=m3-07-press-a-triangle width=0.9}
Three minus charges round a plus charge, at rest and under a push from above. At rest the plus sits in the middle of the three. Under the push it does not. Drawn, and far too large.
:::

Here we want to know something else: how much, and for which job. The measure is one number, $d_{33}$. The two small threes say that push and charge both go along the same special direction of the solid. Press with one newton, and $d_{33}$ is the charge that comes to the plates. Quartz gives 2.31 pC, and one sort of the ceramic PZT gives 466 pC [@aktas2021]. (In quartz the special direction has another number in the tables, and there the 2.31 is called $d_{11}$. We keep one sign.) PZT is a mixed oxide of lead, zirconium and titanium with the structure of a perovskite.

Now the other way. The Curies found the charge from a push in 1880. They did not think of the reverse. Gabriel Lippmann deduced it a year later from the laws of energy, and the Curies saw it at once in their crystals [@wikipediapiezoelectricity2026]. A field $\mathcal{E}$ along the special direction makes the solid longer or shorter by the strain
$$ \varepsilon = d_{33}\, \mathcal{E} , $$ {#eq:fie-strain}
and it is *the same* $d_{33}$. The units show that this can be true. A coulomb for a newton is a coulomb metre for a joule. A joule for a coulomb is a volt. So C/N is m/V, and 466 pC/N is also 466 pm/V.

Take care with a sign here. This $\varepsilon$ without an index is a strain, as in Chapter 4. The $\varepsilon_\mathrm{r}$ with its index is a permittivity.

::: example ex:fie-stretch (How much longer?)
*The question.* A block is 1 mm high and stands in a field of 1 MV/m along its special direction. How much longer does it get, if it is quartz, and if it is a ceramic with 400 pm/V (a round number, chosen by us)?

*Quartz.* The strain is $2.31 \times 10^{-12} \times 10^6 = 2.3 \times 10^{-6}$. For 1 mm this makes 2.3 nm.

*The ceramic.* $400 \times 10^{-12} \times 10^6 = 4 \times 10^{-4}$, and for 1 mm 0.4 µm.

*Look back.* Even the second one is less than a hundredth of a hair. What seemed to be a weakness is a good property for some jobs. If one volt more or less moves a tip by less than the width of an atom, you can put the tip where you like. Microscopes that feel single atoms move their needles in this way [@wikipediapiezoelectricity2026].
:::

::: figure fig:fie-longer {fig=m3-07-voltage-makes-longer width=0.9}
Stretch of a block against the voltage on it, computed with @eq:fie-strain from the measured numbers of quartz and of one sort of PZT. Both axes go in powers of ten. The height of the block does not matter.
:::

Why does the height not matter in @fig:fie-longer? A block that is twice as high has twice the length to stretch. But at the same voltage it has half the field. The two cancel, and the stretch is $d_{33}U$. This gives a trick. For 0.4 µm you need 1000 V, and nobody wants 1000 V in a small device. So one takes a hundred thin layers with metal between them, in place of one thick block. Each layer gets 10 V and grows by 4 nm. All hundred together grow by 0.4 µm again. You met this pile of layers in @ex:fie-tiny-capacitor. There it collected charge, and here it collects stretch.

## A disc that bends {#sec:fie-bends}

A loudspeaker has to push air, and half a micrometre is not much of a push. How does the watch do it?

::: figure fig:fie-speaker {fig=m3-07-a-speaker-that-bends width=1}
Two layers that are glued together. One gets longer in the field, the other does not. Glued together they can do only one thing: bend. Change the direction of the field, and it bends the other way.
:::

The white disc is glued to a disc of metal. In a field the ceramic gets a little wider or narrower, and the metal does not. So the pair must bend, like a strip of two metals that turns with the heat in an old thermostat. A small difference in length becomes a large movement in the middle.

*How large?* Let two layers of 0.1 mm lie on each other, and let one of them grow by one part in 10 000 (chosen). The growth of a strip of 20 mm is then 2 µm. Now bend it. The two middle planes of the layers are 0.1 mm apart, and their lengths differ by $10^{-4}$. If each layer kept its own length, they would lie on circles with a radius of $0.1\ \mathrm{mm}/10^{-4} = 1$ m. The middle of the strip would stand up by $L^2/8R = 50$ µm. In truth each layer holds the other one back a little. The full sum, which we do not show, gives three quarters of it, 38 µm. This is almost twenty times the growth.

What the disc gains in way it loses in force. That suits a beep. A disc of this kind works best between about 1 and 5 kHz, and that is why the watch, the oven and the signal at a crossing sound so much alike [@wikipediapiezospeaker2026]. For the deep notes of a cello it is the wrong material, or better, the wrong shape.

## Ringing on one note {#sec:fie-one-note}

There is a job in which a *small* number is no harm: to keep time. In the watch sits also a tiny fork of quartz. A voltage bends its arms, and when they swing back, they make a voltage again. It swings 32 768 times in a second (@ex:flp-watch).

PZT would answer two hundred times more strongly. Nobody takes it for a watch. Here it does not matter how loud the answer is. What counts is that the fork swings at the same speed today and in a year, in the cold and on a warm arm. Quartz is hard, it hardly loses energy, and one can cut it so that near 25 °C its speed hardly changes with the warmth [@wikipediaquartzclock2026].

| Job | What must be large or steady | Choice |
| --- | --- | --- |
| spark for a stove | charge for each newton | PZT |
| beep of a watch | bend for each volt | PZT on metal |
| needle of a microscope | a small step that repeats | PZT in thin layers |
| the beat of the watch | a speed that does not change | quartz |

PZT holds lead, and lead harms the brain, that of a child most of all [@atsdrlead2020]. In a whole part it is locked up in the ceramic. When such things are ground, burned or thrown away, it is not. So they belong to the collection of old devices and never in the fire, and people look for solids without lead that do the same work. None of them has replaced PZT everywhere yet.

::: figure fig:fie-check-back {fig=m3-07-check-forwards-backwards width=1}
For the check questions. Four things in which a solid answers to pressure or to a voltage.
:::

::: check chk:fie-push-and-get-a-voltage
1. Look at the four things in @fig:fie-check-back. What goes in, and what comes out?
2. You press with 5 N on quartz. How much charge comes to the plates? How much with the PZT of the text?
3. A block of 2 mm and a block of 1 mm of the same ceramic both get 100 V. Which one gets longer by more?
4. Somebody wants to build the fork of a watch from PZT, "because it is 200 times better". What do you answer?
:::
