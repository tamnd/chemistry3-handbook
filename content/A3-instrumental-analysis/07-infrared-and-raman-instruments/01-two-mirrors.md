---
title: Two Mirrors
---

We begin with one colour. Not with the lamp, and not with a spectrum. If you know what one colour does in this instrument, the rest is adding.

## One beam becomes two {#sec:ift-one-beam}

::: figure fig:ift-three-views {fig=a3-07-three-views-interferogram width=1}
The same moment in three views: a mirror that has moved, two waves that meet, and one point on a curve.
:::

A beam falls on a plate that stands at an angle in its way. The plate lets half of the light through and sends the other half to the side, like a shop window in which you see both the coats behind it and your own face. Each half runs to a mirror and comes back. At the plate they meet again.

::: figure fig:ift-beam-splits {fig=a3-07-beam-splits width=1}
Left, the way out. Right, the way back. What meets at the plate goes on to two places: to the detector, and back to the lamp.
:::

Look at the right half of @fig:ift-beam-splits, because most drawings leave something out here. On its way back each half meets the plate a second time, and is split a second time. So there are two exits. One leads to the detector. The other leads back to where the light came from.

If the two waves arrive at the detector in step, they add up, and it is bright. If one is late by half a wave, crest meets trough, and it is dark. Where does the light go when it is dark? It does not vanish. It goes back to the lamp, all of it. What the detector gets, the lamp loses, and the other way round. In the mean over a long travel each of the two gets half. Keep this half in mind, for it will cost us something in @sec:ift-all-at-once.

::: definition def:ift-interferometer (Interferometer) {lean="none: a definition"}
An **interferometer** is an instrument that sends light on two ways and lets the two parts meet again, so that the brightness depends on the difference between the ways. This difference is the *path difference* $\delta$. If one of two mirrors moves back by the length $d$, the light goes this length there and back, and
$$\delta = 2d.$$
:::

The factor 2 is the most common slip of this chapter. The mirror goes 1 cm, and the light goes 2 cm more. Think of somebody who walks to a wall and back. Move the wall one step away, and he has two steps more to walk.

(In a chapter on magnets $\delta$ is the chemical shift, and it will be so in @sec:ift-area too. Volume F5 calls the path difference $x$. There are more quantities than letters.)

## What one colour writes {#sec:ift-one-colour}

Now let the mirror glide, slowly and evenly, with light of 10 µm. At the start both ways are equally long: bright. The mirror goes 2.5 µm. One wave is 5 µm late, half of its length: dark. The mirror goes on to 5 µm: one whole wave late, and bright again. The detector goes up and down, up and down.

::: figure fig:ift-one-colour {fig=a3-07-one-colour-one-wave width=1}
Light of 10 µm on the detector. Two scales run under the curve: the path difference, and half of it, the place of the mirror.
:::

::: law law:ift-one-colour (One colour writes one wave) {evidence=fig:ift-one-colour lean="none: a law of light; its mathematics is der:ift-one-colour"}
Light of one colour with $\tilde\nu$ waves in one centimetre gives the detector the brightness
$$I(\delta) = \frac{I_0}{2}\,\bigl(1 + \cos 2\pi\tilde\nu\delta\bigr),$$ {#eq:ift-one-colour}
where $\delta$ is the path difference in centimetres, and $I_0$ is the brightness at $\delta = 0$.
:::

Read it like a sentence. $\tilde\nu\delta$ is the number of waves by which one beam is late. If it is a whole number, the cosine is 1 and all the light arrives. If it is a whole number and a half, the cosine is $-1$ and nothing does. In between it goes smoothly from one to the other.

::: derivation der:ift-one-colour (From two swings to a brightness) {lean="none: elementary trigonometry in the text"}
*Step 1: two swings.* At the detector one half of the light swings as $\cos\omega t$ and the other, which is late, as $\cos(\omega t - \varphi)$. One whole wave late is a full turn, so $\varphi = 2\pi\tilde\nu\delta$.

*Step 2: add them.* The rule for a sum of two cosines gives
$$\cos\omega t + \cos(\omega t - \varphi) = 2\cos\tfrac{\varphi}{2}\,\cos\bigl(\omega t - \tfrac{\varphi}{2}\bigr).$$
This is one swing again, as fast as before. Only its height has changed: it is $2\cos\frac{\varphi}{2}$.

*Step 3: from the swing to the light.* The energy of a wave goes as the square of its height. So the brightness goes as $4\cos^2\frac{\varphi}{2}$, and this is the same as $2\,(1 + \cos\varphi)$.

*Step 4: fix the scale.* At $\varphi = 0$ the bracket is 2, and we have called this brightness $I_0$. Hence $I = \frac{I_0}{2}(1 + \cos\varphi)$.

*What we have used:* that both halves are equally strong. If they are not, the dark places keep a little light, but the wave has the same length.
:::

Is this not a little strange? Infrared light of 10 µm swings 30 million million times in one second, and no detector can follow it. But the mirror turns the swing into something slow. If it glides 1 mm in a second, the path difference grows by 2 mm, and the detector goes up and down 200 times in this second. That is a deep hum, and any microphone could follow it.

And the hum still knows its colour. Light of 5 µm would make 400 in the same time. So the instrument does not sort the colours. It gives a different *sound* to each of them.

::: figure fig:ift-mirror-by-hand {fig=a3-07-mirror-by-hand width=1 interactive=mirror-by-hand}
The mirror at 1.25 µm. Light of 10 µm comes back a quarter of a wave late, and half of it arrives. In the moving figure you push the mirror and choose the wavelength.
:::

::: pitfall pit:ift-bright-again (Bright again is not back again)
At 10, 20 and 30 µm of path difference it is as bright as at zero. The detector cannot tell you which of these places it is. With one colour only, an interferometer does not know where its zero lies. Watch how the lamp with its many colours helps out in @sec:ift-flash.
:::

::: figure fig:ift-check-half {fig=a3-07-check-half-a-wave width=1}
Three places of the mirror. The light has a wavelength of 8 µm.
:::

::: check chk:ift-half
Look at @fig:ift-check-half. At zero both ways are equally long.

1. What is the path difference at A, B and C?
2. Is it bright or dark at each of them?
3. The light is now of 16 µm. Which answers change?
4. Where should the mirror stand to get half of the full light, with 8 µm? Give the nearest place to zero.
:::
