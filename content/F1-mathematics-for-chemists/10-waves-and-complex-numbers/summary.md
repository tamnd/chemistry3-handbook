---
title: Summary
---

One coil, one voltage, and seven lines. All seven tones are in the voltage at the same time, and one calculation takes them apart. The second vote of the opening was right. @fig:wav-chapter-map has the four steps, each with the question that saves you from the most common mistake.

::: figure fig:wav-chapter-map {fig=f1-10-chapter-map width=1}
From a hum to its lines in four steps, and what to ask at each of them.
:::

- *A tone* has three numbers: how high, how often, and how far on it is when the clock starts.
- *Signals add* moment by moment (@def:wav-superposition). Two tones in step give more than each of them, and two tones against each other can give nothing. If the frequencies differ a little, both happen in turn, and the beat counts the difference.
- *The number* $\mathrm{i}$ is a quarter turn. A complex number is an arrow. In a product the lengths multiply and the angles add.
- *A turning arrow* is $\mathrm{e}^{\mathrm{i}2\pi\nu t}$. Its two shadows are the cosine and the sine, and only both together tell which way it turns.
- *The sieve.* Run along with a tone and take the mean. This tone stands still and stays, and the others turn and cancel.
- *A tone that fades* gives a line with a width. Fast fading makes it broad. The height depends on the fading, and the area does not. So areas count atoms.
- *The step between two readings* sets the window. A tone outside it appears inside, at a false place, and nothing warns you.
- *The length of the record* sets what you can separate. Two tones must have time to come back into step once.
- *The spectrum adds nothing.* $N$ readings go in, $N$ numbers come out, and the way back is open.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $s = s_0\cos(2\pi\nu t + \varphi)$ | @eq:wav-tone | the tone is steady |
| sum of two tones as a product | @eq:wav-beats | equal amplitudes; you see a beat if the difference is small |
| $\mathrm{e}^{\mathrm{i}\theta} = \cos\theta + \mathrm{i}\sin\theta$ | @eq:wav-euler | always, with the angle in radians |
| mean of a turning arrow | @eq:wav-mean | the arrow is steady; it is zero for whole turns |
| $S(\nu) = \int_0^\infty s\,\mathrm{e}^{-\mathrm{i}2\pi\nu t}\,\mathrm{d}t$ | @eq:wav-fourier | the signal starts at zero and dies away |
| line $s_0\tau/(1 + \mathrm{i}x)$ | @eq:wav-line | the tone fades as an exponential, and the record is long |
| width $1/(\pi\tau)$ | @eq:wav-width | the same, at half height of the real part |
| area $s_0/2$ | @eq:wav-area | the phase is right, and the whole line is counted, with its feet |
| window $\pm 1/(2\,\Delta t)$ | @eq:wav-same-points | even steps, and both shadows are recorded |
| to separate $\delta$ takes about $1/\delta$ | @sec:wav-length | a rule of thumb for the plain spectrum |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $s$, $s_0$ | signal and its amplitude at the start, V or without a unit | @sec:a-tone |
| $\nu$ | frequency, Hz; negative if the arrow turns with the clock | @sec:a-tone |
| $\varphi$ | phase, the angle at $t = 0$, in radians or degrees | @sec:a-tone |
| $\mathrm{i}$ | the quarter turn, $\mathrm{i}\cdot\mathrm{i} = -1$ | @sec:a-number-that-turns |
| $z$ | a complex number, an arrow in the plane | @sec:a-number-that-turns |
| $\nu_\mathrm{r}$ | the fixed frequency that the instrument takes away, Hz | @sec:wav-which-way |
| $\tau$ | time constant of the fading, s | @sec:wav-fading |
| $S$ | spectrum, V s; in other chapters the entropy | @sec:from-hum-to-spectrum |
| $\Delta t$, $t_\mathrm{r}$ | time between two readings, and length of the record, s | @sec:points-in-time |
| $N$, $n$, $k$ | number of readings, and the counters of time and frequency | @sec:wav-in-and-out |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Two tones sound together and swell four times in a second. What do you know, and what do you not know? (@sec:a-tone)
2. Why is a product with $\mathrm{i}$ a quarter turn? Draw $2 + \mathrm{i}$ and its product. (@sec:a-number-that-turns)
3. How do you find one tone in a sum of many, and why do the others not disturb you? (@sec:a-sum-of-tones)
4. Two lines have the same area, and one is three times as wide. What do you know about their hums? (@sec:from-hum-to-spectrum)
5. Draw a tone and too few readings of it. Which other tone fits the points? (@sec:points-in-time)
6. The lines of two neighbours melt into one. Which two reasons can this have, and which of them can a longer record cure? (@sec:points-in-time)
