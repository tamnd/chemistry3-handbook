---
title: All Colours at Once
---

## Two colours {#sec:ftr-two-colours}

One colour gives one wave. What if the light has two? The detector cannot separate them. It adds up all the light that falls on it, so the signal is the sum of two waves (@fig:ftr-beat).

::: figure fig:ftr-beat {fig=p5-12-two-colours-beat width=1}
Light of 2000 cm⁻¹, light of 2400 cm⁻¹, and what the detector writes when both come at the same time. Without the steady part. Calculated.
:::

At $\delta = 0$ both waves are at their top. Then the faster one runs ahead. At 12.5 µm it is ahead by half a wave. One is up while the other is down, and the sum rests. At 25 µm it is ahead by a whole wave, and the sum is as large as in the beginning. You know this from two tones that beat (@sec:wav-beats). The distance between two loud places is one divided by the difference of the wavenumbers, here $1/400$ cm = 25 µm.

Keep this number in mind. *Two colours that stand close together need a long way before the signal shows that they are two.* @sec:ftr-out-of-step makes a rule of it.

## Why there is a spike {#sec:ftr-spike}

A glowing rod sends out not two colours but all of them. For each colour the detector gets one more wave, and it adds them all.

::: law law:ftr-sum-of-waves (The signal is a sum of waves) {evidence=xp:ftr-gas-library lean="none: the detector adds, so it is a sum of the law for one colour"}
If the light has the brightness $S(\tilde\nu)$ at the wavenumber $\tilde\nu$, the changing part of the signal is
$$ I(\delta) = \int S(\tilde\nu)\,\cos(2\pi\tilde\nu\delta)\,\mathrm d\tilde\nu. $$ {#eq:ftr-sum}
Each colour adds one wave to it. The wavenumber sets how fast this wave swings, and the brightness sets how high it is.
:::

$S(\tilde\nu)$ is what we want: the spectrum. $I(\delta)$ is what we get: the *interferogram*, as F5 calls it. We often say simply the *raw signal*.

Why does the raw signal have a spike? Put twenty waves of twenty colours above one another (@fig:ftr-twenty). At $\delta = 0$ every one of them is at its top, whatever its colour, because without a difference of the ways nobody can be out of step. A little further on some are up and some are down, and they put each other out. *There is one place where all colours agree, and only one.* That is the spike.

::: figure fig:ftr-twenty {fig=p5-12-everything-meets-in-the-middle width=1}
Twenty colours between 800 and 4000 cm⁻¹, one line for each, and their sum below. Calculated.
:::

So the spike says little. It is high when the lamp is bright, and it says that both ways are equal here. It knows nothing about the gas. How quickly it dies away tells you how many different colours are at work. For our rod not even a tenth of it is left after 3 µm.

## Where is the gas? {#sec:ftr-where-is-the-gas}

A gas takes a few thin lines out of the light. What does it take out of the raw signal? It takes the waves of these lines, and these waves are now *missing* from the sum. A missing wave can be seen as well as a wave that is there. It has the same number of swings in each centimetre, only up is down.

And here comes the point. The rod has a broad, smooth curve with thousands of colours side by side. Their waves put each other out after a few hundredths of a millimetre, and from then on the rod is silent. A thin line of a gas is nearly one single colour. There is nobody beside it who could put it out. Its wave goes on and on (@fig:ftr-parts).

::: figure fig:ftr-parts {fig=p5-12-spike-and-small-waves width=1}
The raw signal with its parts named. On the left, the first 0.1 mm of the way: the spike and the slow waves beside it belong to the rod. On the right, the way from 0.1 mm to 6 mm, enlarged a thousand times: these small waves belong to the gas. Calculated.
:::

::: figure fig:ftr-gas-or-not {fig=p5-12-gas-in-the-small-waves width=1}
A piece of the raw signal far from the spike, with hydrogen chloride and without it. Without the gas the line is flat. With the gas there are packets of waves, one after about every 0.5 mm. The heights are thousandths of a thousandth of the spike. Calculated.
:::

The packets in @fig:ftr-gas-or-not are the comb of hydrogen chloride, heard as a beat. Neighbours in the comb are about 20 cm⁻¹ apart. So all the teeth are in step again after $1/20$ cm, half a millimetre, and there they add up to a packet. You could measure the distance of the teeth from the raw signal, without any computer. (Try it with the first two packets. After them the packets run into one another. The teeth of the left row stand about 23 cm⁻¹ apart and those of the right row about 18, so the two rows fall out of step. The second packet has two humps already.)

It is also clear now why the lines of a *liquid* are quicker work. Their bands are broad, some ten wavenumbers wide. Such a band is a crowd of colours, not a single one. Its waves put each other out within a millimetre, and after that the mirror could go home.

::: experiment xp:ftr-gas-library (Signals of a real machine)
The Environmental Protection Agency of the United States keeps a library of infrared spectra of gases, and it keeps the raw signals too [@epaftir2026]. For each spectrum there is a signal with the gas in the beam and one with the *same tube pumped empty*. Whoever does not trust the finished spectrum can make it again from the two signals. The program that the agency used is on the same site.
:::

We do not print a signal of this library, because its terms of use are narrower than those of this book. Our own signals are calculated, and each caption says so. If you have a computer and some patience, have a look at one of theirs. You will find the spike and the small waves.

::: check chk:ftr-where-is-the-gas
@fig:ftr-check-gas shows a raw signal with four marks, P, Q, R and S.

1. The lamp gets weaker by a tenth, and nothing else changes. At which marks does the signal change?
2. The gas is pumped out. At which marks do you see it at once?
3. Somebody wants to save time and lets the mirror turn around at the mark Q. What will the spectrum show, and what will it not show?
:::

::: figure fig:ftr-check-gas {fig=p5-12-check-where-is-the-gas width=1}
One side of a raw signal. Behind the break the scale is a thousand times finer. Calculated.
:::
