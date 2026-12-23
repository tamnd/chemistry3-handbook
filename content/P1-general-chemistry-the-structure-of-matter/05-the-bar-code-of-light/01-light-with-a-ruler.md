---
title: Light with a ruler
---

You want to tell a friend on the phone which red the line of hydrogen has. "Red like a tomato" will not do. There are thousands of reds between orange and the edge of what you see, and each of you has other tomatoes. You need a number. How do you put a ruler to a colour?

## Two waves meet {#sec:lin-two-waves-meet}

Light travels as a wave. A wave repeats itself in space, and the length after which it repeats is its [wavelength]{.idx}, $\lambda$. For the red of a traffic light this is less than a thousandth of a millimetre. No ruler has marks so close, so we let the light do the measuring.

Two waves of the same kind can meet in one place. If hill comes on hill, they make a wave twice as high. If hill comes on valley, they cancel, and the place stays dark. Which of the two happens depends only on how much farther one wave had to go. @fig:lin-wave-meets-wave has three cases.

::: figure fig:lin-wave-meets-wave {fig=p1-05-wave-meets-wave width=1 interactive=wave-meets-wave}
Two equal waves arrive at one place, the red curve and the blue curve. Both are light of one colour. The black curve is their sum. The second wave had an extra way of zero (a), of half a wavelength (b) and of one whole wavelength (c).
:::

An extra way of one whole wavelength is as good as none. This is the ruler that we need: a length that we can choose, compared with a length that light brings with it.

## A row of slits {#sec:lin-a-row-of-slits}

Send light on a plate with many narrow slits, all at the same distance $d$ from their neighbours. Such a plate is a [grating]{.idx}. Behind it the light spreads from each slit in all directions. Look at one direction, at the angle $\theta$ from the straight way, as in @fig:lin-grating-paths.

::: figure fig:lin-grating-paths {fig=p1-05-grating-paths width=0.85}
Light meets a row of slits at the distance $d$. In the direction $\theta$ the ray from one slit goes farther than the ray from the slit above it. The thick piece is the extra way. Here it is one wavelength, so all the rays arrive hill on hill.
:::

The thick piece in the figure is one side of a triangle with a right angle, and $d$ is its longest side. So the extra way from slit to slit is $d\sin\theta$. The light of all slits adds up when this piece is one whole wavelength:
$$ d\,\sin\theta = \lambda. $$ {#eq:lin-grating}
At other angles the many waves are out of step and cancel. A longer wavelength needs a larger angle, so red goes farther from the middle than blue. The grating sorts light by its wavelength, and an angle is something that you can measure.

The rule works when $\lambda$ is smaller than $d$ and not a great deal smaller. With $d$ less than $\lambda$ no angle fits, because a sine is never above 1. With $d$ a thousand times $\lambda$ all the colours lie almost on the straight way. There are weaker bands farther out too, where the extra way is two wavelengths or three. We use the first.

You may own such a row of lines. If you hold it into the light, use a lamp and never the sun or a laser, because it is a mirror, and such light can harm your eyes for life. A [CD]{.idx} has one long track that winds from the inside to the outside, and the turns of it are 1600 nm apart, with a margin of 100 nm [@ecma1996]. (1 nm is a millionth of a millimetre.) It sends the light back and not through, and the triangle is the same. The coloured bands on its silver side are @eq:lin-grating at work.

::: example ex:lin-disc (Two lines on a card)
A lamp stands behind a card with a slit. Its light falls straight on a disc that is 500 mm from the card. Where on the card do the red line and the blue green line of hydrogen appear? See @fig:lin-disc-on-the-wall.

For the red line, with $\lambda = \qty{656.28}{nm}$ and $d = \qty{1600}{nm}$,
$$ \sin\theta = \frac{\lambda}{d} = \frac{\qty{656.28}{}}{1600} = \qty{0.4102}{}, \qquad \theta = \qty{24.2}{}^\circ. $$
The line stands at $500 \times \tan 24.2^\circ = 225$ mm from the slit. For the blue green line, with 486.13 nm, the angle is $17.7^\circ$ and the distance 159 mm.

Turn it around. You measure 225 mm and 500 mm with a school ruler, and you know the wavelength of a colour. It is as good as your value for the tracks, a few parts in a hundred.
:::

::: figure fig:lin-disc-on-the-wall {fig=p1-05-disc-on-the-wall width=0.85}
A card, a slit, a disc and a ruler, seen from above. The same bands appear on the other side of the slit; they are not drawn. The angles are computed for tracks 1600 nm apart.
:::

If you try it with a disc of your own, take a lamp, and never the sun or a laser. Leave the disc whole: a broken one has edges like a knife.

## From radio to gamma {#sec:lin-from-radio-to-gamma}

In empty space every kind of light has the same speed, $\const{c}$. Each second, $\nu$ waves leave the lamp, each of them $\lambda$ long. So the front has gone $\nu$ times $\lambda$ in one second:
$$ c = \lambda\,\nu. $$ {#eq:lin-speed}
Here $\nu$, the Greek letter nu, is the [frequency]{.idx}, counted in hertz, which means "in each second". Long waves have a low frequency, short waves a high one. The red line of hydrogen has 656.46 nm in empty space, so
$$ \nu = \frac{c}{\lambda} = \frac{\const[5]{c}}{\qty{656.46}{nm}} = \qty{4.5668e14}{Hz}, $$
more than four hundred million million waves in a second.

The colours that you see fill the wavelengths from about 380 nm, violet, to about 750 nm, red. The two ends are not sharp, and they are not the same for all people. Your eye sees less than a factor of two on a scale that has no end, as @fig:lin-spectrum-ruler shows. On both sides there is more light of the same kind, with other names.

::: figure fig:lin-spectrum-ruler {fig=p1-05-spectrum-ruler width=1}
Light of all wavelengths. Red is on the left here, unlike in our other strips, because the waves get shorter to the right. Each mark on the lower scale is ten times shorter than the mark on its left. The words tell what this light does to matter. The borders between the names are customs, not laws of nature, and books draw them in different places.
:::

A chemist uses nearly all of it, and each part answers another question. Radio waves find the hydrogen atoms of a molecule in a strong magnet. Infrared shows which atoms are bonded. X-rays measure where the atoms lie in a crystal. Visible and ultraviolet light speak with the outer electrons, and these electrons make the bonds. So this chapter stays in the small window and a little beside it.

## Three lamps {#sec:lin-three-lamps}

Now look at lamps through a grating, as in @fig:lin-three-lamps, but never at the sun or into a laser.

::: figure fig:lin-three-lamps {fig=p1-05-three-lamps width=1}
The light of three lamps, sorted by wavelength. The candle and the white LED are drawings that show the shape, not measurements. The lines of hydrogen are measured [@sansonetti2005].
:::

A candle gives a band without a gap. Its light comes from tiny grains of hot soot, in each of which millions of atoms touch. Hot solids and hot liquids do this, whatever they are made of, and the band tells you how hot they are and little more.

The white lamp of a phone is not one light. It has a narrow blue part and a wide band from green to red, with a dark place between. To your eye the sum looks white, as the light of the sun does. The eye has no grating in it, so it cannot tell a mixture from the full band.

The third lamp is hydrogen, a thin gas in which each atom is far from the next one. The current breaks many of its molecules into atoms, and the atoms give four lines. (The molecules that are left add a weak glow of many fine lines. The figure leaves it out.) The band comes from a crowd of atoms that touch, the lines from single atoms.

The light that a substance sends out, sorted by wavelength, is its **emission spectrum**. For the thin gas of an element it is a [line spectrum]{.idx}, and no two elements have the same one. The numbers can be read to many digits. The red line of hydrogen is at 656.28 nm in air. In empty space it is at 656.46 nm, because light is slower in air by three parts in ten thousand, and there its waves stand closer. In this chapter the wavelengths that you can see are given in air, as the tables have them, and those below 200 nm in empty space, for such light does not get through air.

You have four numbers now: 656.28, 486.13, 434.05 and 410.17 nm. They do not look like a pattern. Before you search for one, you need to know what a wavelength means for an electron, and the next section starts with a lamp that is too weak and works all the same.

::: check chk:light-with-a-ruler
1. A colour stands at 150 mm from the slit when the disc is 500 mm from the card. What is its wavelength? Which colour is it?
2. You use a film with 1000 slits in each millimetre in place of the disc. Does the red line move away from the middle, or toward it? Find its angle.
3. Which has the higher frequency, blue light or infrared? Which has the longer waves?
4. A lamp looks white. Can you say from this that it gives all colours? How would you find out?
5. Neon gas and a piece of hot iron both glow orange red. What do you see through a grating in each case?
:::
