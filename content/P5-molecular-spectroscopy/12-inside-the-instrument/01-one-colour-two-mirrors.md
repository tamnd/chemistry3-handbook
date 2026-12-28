---
title: One Colour, Two Mirrors
---

## The light meets itself {#sec:ftr-meets-itself}

The heart of the machine is a plate that lets one half of the light through and throws the other half to the side, the *beam splitter* (@fig:ftr-inside). Each half goes to a mirror and comes back. At the plate they meet again, and together they go on, through the gas and into the detector. Albert Michelson built such an arrangement long before there were computers, and it has his name [@wikipediamichelson2026].

::: figure fig:ftr-inside {fig=p5-12-half-silver-plate width=1}
The machine from above. The light of the glowing rod is split at the plate. One half goes to the mirror that stands still, the other to the mirror that moves. They come together again, pass the gas and end in the detector. A drawing, not to scale.
:::

If both ways are equally long, the two halves come back in step. Now somebody moves one mirror back by a distance $d$. The light goes there *and* back, so its way becomes longer by $2d$. This difference of the two ways is what counts, and we call it $\delta$. (F5 writes $x$ for it. In this volume $x$ has other work to do.)

What does the detector see? That depends on how $\delta$ compares with one wave of the light. If $\delta$ is one full wave, or two, or ten, the halves are in step again: crest on crest, and it is bright. If $\delta$ is half a wave, crest falls on trough, and it is dark (@fig:ftr-in-step).

::: figure fig:ftr-in-step {fig=p5-12-in-step-out-of-step width=1}
Two halves of one light with three differences of the ways: none, a quarter of a wave and half a wave. Below each pair stands their sum. Calculated.
:::

You may ask where the light goes when it is dark at the detector. It is not destroyed. It goes back to the rod where it came from, because the plate has two exits. When one exit is dark, the other one is bright.

::: remark rem:ftr-photon (One photon at a time)
You may also ask *who* meets whom. In a machine for a weak light there is often no more than one [[photon]] on its way. The pattern is the same. So a photon does not meet another photon here. Each one has two ways open to it, and what counts is the difference of the two ways, as for the electrons of Q1.
:::

## A colour becomes a slow wave {#sec:ftr-slow-wave}

Now let the mirror glide, slowly and evenly, and let the light have a single colour. Bright, dark, bright, dark. The detector writes a wave (@fig:ftr-mirror-wave).

::: figure fig:ftr-mirror-wave {fig=p5-12-mirror-makes-a-wave width=1 interactive=mirror-makes-a-wave}
One colour in three views: the moving mirror, the two halves of the light at the detector, and the signal that the detector writes. On the site you move the mirror and choose the colour.
:::

::: law law:ftr-one-colour (One colour gives one wave) {evidence=xp:ftr-gas-library lean="none: the square of a sum of two cosines, averaged over a swing, which the library Mathlib has"}
Light with one wavenumber $\tilde\nu$ gives the detector, at the difference $\delta$ of the two ways, the brightness
$$ I(\delta) = \tfrac12 I_0\,\bigl(1 + \cos 2\pi\tilde\nu\delta\bigr). $$ {#eq:ftr-one-colour}
$I_0$ is the brightness when both ways are equal. The signal makes $\tilde\nu$ full waves for each centimetre of $\delta$.
:::

::: derivation der:ftr-one-colour (Why a half, a one and a cosine) {lean="none: the square of a sum of two cosines, averaged over a swing"}
Each half brings a swing of the same size. At the detector one of them is late by $\tilde\nu\delta$ waves, that is, by an angle of $\varphi = 2\pi\tilde\nu\delta$. Take the two as arrows of the length $a$, as in @sec:wav-tone-as-arrow. The sum of two arrows with the angle $\varphi$ between them has the length
$$ \sqrt{(a + a\cos\varphi)^2 + (a\sin\varphi)^2} = a\sqrt{2 + 2\cos\varphi}. $$
A detector feels the *square* of the swing, so it reads something in step with $2a^2(1+\cos\varphi)$. For $\varphi = 0$ this is $4a^2$, and we have called this value $I_0$. So $2a^2 = \tfrac12I_0$.
:::

Read the formula once more, because it is the whole trick. The light itself swings some $10^{14}$ times in a second, and no detector can follow. But the *signal* swings only when the mirror moves. The mirror has turned a wave of light into a wave on paper, and nothing about the colour got lost on the way. It is there as a number that you can count: *waves for each centimetre.* That is exactly what a wavenumber is.

::: example ex:ftr-mirror-for-one-line (How far for one rise and fall?)
A light has the wavenumber 2886 cm⁻¹, the place of the shake of hydrogen chloride. How far does the *mirror* go while the signal rises and falls once? And if the mirror moves by 1 mm in a second, how many times does the signal rise in this second?

**Solution.** One wave of the signal is one wave of light in $\delta$:
$$ \frac{1}{2886\ \mathrm{cm^{-1}}} = \qty{3.465e-4}{}\ \mathrm{cm} = \qty{3.465}{}\ \text{µm}. $$
The light goes to the mirror and back, so the mirror itself moves by only half of this, 1.73 µm.

In one second the mirror moves by 0.1 cm, and $\delta$ grows by 0.2 cm. The signal makes $2886\times0.2 = 577$ waves.

*That is 577 Hz, a tone that you could sing.* The light swings $8.65\times10^{13}$ times in a second. The mirror has made it slower by 150 thousand million times.
:::

So the machine is a kind of ear trumpet for light. Each colour becomes a tone of its own. The bend of carbon dioxide at 667 cm⁻¹ becomes a low hum of 133 Hz with this mirror, and near 4000 cm⁻¹ it becomes 800 Hz. If you put a loudspeaker behind the detector, you would hear the glowing rod as noise, and one missing colour as a tone that is missing.

::: check chk:ftr-which-colour-is-faster
@fig:ftr-check-faster shows two signals. The mirror made the same way for both. One light has 2143 cm⁻¹ and the other one 2886 cm⁻¹.

1. Which signal belongs to which light?
2. Between the two dashed marks, how many full waves does each signal make? Compare their ratio with the ratio of the wavenumbers.
3. Somebody makes the mirror go twice as fast. What changes in this drawing, where the horizontal axis is $\delta$?
:::

::: figure fig:ftr-check-faster {fig=p5-12-check-which-colour-is-faster width=1}
Two signals of one colour each, against the difference of the ways. Calculated.
:::
