---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. Squared paper and a ruler help, because many of these problems are easier with arrows than with cosines. Before you calculate, say about how large the answer must be.

## First steps

::: exercise exr:wav-read-tone {level=1 kind=data}
Read the amplitude, the period and the frequency of the tone in @fig:wav-prob-tone. What is its phase, in degrees and in radians? Test your phase: compute the reading at $t = 0$ from it, and compare with the curve.
:::

::: figure fig:wav-prob-tone {fig=f1-10-prob-tone width=0.85}
For @exr:wav-read-tone. A tone on squared paper.
:::

::: exercise exr:wav-i-three-times {level=1 kind=computation}
Start with $z = 2 + \mathrm{i}$. Multiply it by $\mathrm{i}$, then by $\mathrm{i}$ again, and then once more. Draw all four arrows. Which single number does the same as the three multiplications together? Show that this number is also $1/\mathrm{i}$.
:::

::: exercise exr:wav-four-arrows {level=1 kind=data}
Four waves have the same frequency. @fig:wav-prob-arrows shows their arrows at the start. What are the amplitude and the phase of the sum? A fifth wave of the same frequency shall make silence. Which arrow must it have?
:::

::: exercise exr:wav-match {level=1 kind=data views=true}
Each hum on the left of @fig:wav-prob-hums has its spectrum on the right, but the order is mixed. Which spectrum belongs to A, to B and to C? Give a reason for each.

Now go from the curve to the nuclei. Hum C comes from two kinds of nuclei, equally many of both. Draw the two arrows at the start, after 1/8 s and after 1/4 s. At which of the three moments is the coil silent, although all the nuclei still turn?
:::

::: figure fig:wav-prob-arrows {fig=f1-10-prob-arrows width=0.8}
For @exr:wav-four-arrows. The arrows of four waves at $t = 0$. One square is 1 mV.
:::

::: figure fig:wav-prob-hums {fig=f1-10-prob-hums width=1}
For @exr:wav-match. Three hums and three spectra. The spectra show the real part.
:::

::: exercise exr:wav-ppm-hz {level=1 kind=computation}
Neighbouring lines of ethanol are 7.1 Hz apart. How much is this in ppm, at 400.13 MHz and at 800 MHz? How wide is the group of four, from its first line to its last, in both units and at both frequencies? One of the two units is good for the places of the groups, and the other for the steps inside a group. Which is which, and why?
:::

::: exercise exr:wav-co2-bend {level=1 kind=computation}
Carbon dioxide has another vibration, in which the molecule bends. It is listed at \qty{667}{cm^{-1}} [@nistco2vib2026]. What is its frequency, and how long does one swing take? Which wavenumber would a vibration have whose swing takes 10 fs?
:::

::: exercise exr:wav-end-of-hum {level=1 kind=context}
A record of 3.4 s holds a hum that fades with $\tau$ = 0.50 s. The noise of the instrument is equally strong in all the readings. How large is the amplitude after 2.5 s, compared with the start? A chemist throws away all readings after 2.5 s, and the spectrum gets better. Another one throws away all after 0.5 s, and the spectrum gets worse. Explain both.
:::

## Two ideas at once

::: exercise exr:wav-forks {level=2 kind=data}
A tuning fork gives 440 Hz [@wikipediatuningfork2026]. A second one has lost its label. @fig:wav-prob-beats shows the sound of the two together. What are the two amplitudes? By how many hertz do the forks differ?

Then somebody sticks a bit of clay on the second fork, which makes it slower. Now the sound swells only once in 0.50 s. What was the frequency of the second fork before, and what is it now?
:::

::: figure fig:wav-prob-beats {fig=f1-10-prob-beats width=1}
For @exr:wav-forks. The sound of two tuning forks. The single swings are too close to be seen.
:::

::: exercise exr:wav-width-back {level=2 kind=computation}
A line in a spectrum of 400.13 MHz is 0.50 Hz wide at half height.

1. With which $\tau$ does its tone fade? How wide is the line in ppm?
2. After which time is only 5 percent of the amplitude left?
3. In a thick, sticky liquid the same hum fades with $\tau$ = 0.020 s. How wide is the line now? Can you still see a splitting of 7.1 Hz?
:::

::: exercise exr:wav-outside {level=2 kind=computation views=true}
Our record of ethanol has a reading every 208.0 µs, and its fixed frequency lies at 4.700 ppm. Another substance has a hydrogen nucleus whose tone is at $+3000$ Hz.

1. At which frequency does the line appear? Which ppm does the chemist read, and which would be right? Use the ring of @fig:wav-one-turn.
2. Draw the arrow of this tone at the first three readings. What did the nucleus do between two readings, and what does the table make you believe?
3. How short must $\Delta t$ be, so that the line appears at its true place?
:::

::: exercise exr:wav-upside-down {level=2 kind=data}
@fig:wav-prob-phase shows the real part of three spectra. In each there is one line, and its true place is the dashed line. A beginner writes three notes. A: "This substance has a negative amount." B: "The line has moved to the right." C: "There are two lines, one up and one down."

All three notes make the same mistake. Which one? With which number must you multiply each spectrum to get an upright peak?
:::

::: figure fig:wav-prob-phase {fig=f1-10-prob-phase width=1}
For @exr:wav-upside-down. The real part of three spectra around one line.
:::

::: exercise exr:wav-triangle {level=2 kind=derivation}
A triangle wave starts at $-1$, climbs in a straight line to $+1$ at half of its period, and falls back in the same way. Its period is 1 s.

1. What does its slope look like? Compare it with the square wave of @eq:wav-square.
2. Find the tones of the triangle from the tones of the square. You know that the slope of $\cos\theta$ is $-\sin\theta$.
3. How high is the sum of the first three tones at the top of the triangle?
4. For the square wave many tones were needed, and the corners never came out right. Why is the triangle so much easier?
:::

::: exercise exr:wav-tenth {level=2 kind=estimation}
Two lines lie 0.10 Hz apart in a spectrum at 400.13 MHz. How long must you record to see them as two? How slowly must the hum fade, if each line may be as wide as the distance of the two? How large is the distance in ppm? The magnetic field must stay the same during all this time. To about which part of itself?
:::

::: exercise exr:wav-cos-square {level=2 kind=derivation}
Write $\cos\theta$ as half the sum of two arrows that turn in opposite ways. Square this sum, and show that
$$ \cos^2\theta = \tfrac{1}{2} + \tfrac{1}{2}\cos 2\theta. $$
A wire carries a current that swings 50 times in a second, and its warmth follows the square of the current. How often does the warmth swell in a second? What is the mean of the power, compared with its highest value?
:::

## Longer ones

::: exercise exr:wav-pascal {level=3 kind=derivation}
A neighbour that is a hydrogen nucleus moves the tone of a nucleus up by $J/2$ or down by $J/2$, and both happen equally often.

1. Show that one neighbour multiplies the hum by $\cos(\pi J t)$.
2. Three equal neighbours multiply it by $\cos^3(\pi J t)$. Write the cosine with two arrows, multiply out, and find the places and the areas of the lines.
3. When is a hum with $J$ = 7.1 Hz silent for the first time? Compare with @fig:wav-beads.
4. How many lines do six equal neighbours give, and with which areas?
5. A nucleus has two neighbours that are not equal, with $J$ = 7.1 Hz and 14.2 Hz. How many lines are there, and where? How can you tell this group from the group of question 2?
:::

::: exercise exr:wav-cut {level=3 kind=derivation}
A tone starts with the amplitude $s_0$ and fades with $\tau$. The record stops at the time $t_\mathrm{r}$, while the tone still sounds.

1. Find the spectrum. Take the integral of @eq:wav-line, but only up to $t_\mathrm{r}$.
2. How high is the line at $\nu = \nu_0$, compared with the line of the whole hum? Put in $t_\mathrm{r} = \tau$, and compare with @fig:wav-cut-off.
3. What is left of your formula when the tone does not fade at all? Where is the first zero beside the line?
4. Before the calculation a chemist multiplies the readings by $\mathrm{e}^{-t/\tau_2}$, with $\tau_2 = \tau$ = 0.50 s. The record has $t_\mathrm{r}$ = 0.50 s. How high is the edge at the end now? How wide would the line of the whole hum be? What has the chemist won, and what is the price?
:::

::: exercise exr:wav-pulse {level=3 kind=estimation}
A flash of light lasts 100 fs. Its light has the wavelength 620 nm, so it looks orange-red.

1. How many swings does the light make during the flash?
2. A tone that is recorded for the time $t_\mathrm{r}$ has a hump of about $1/t_\mathrm{r}$ in its spectrum. Use this for the flash. How broad is its light, in THz, in cm⁻¹ and in nanometres?
3. In one vibration of @ex:wav-co2 a swing takes 14.2 fs. Somebody would like to watch this swing with flashes, so a flash must be no longer than one swing. How broad is the light of such a flash, in cm⁻¹? Which number of that example do you meet again, and why?
:::

::: exercise exr:wav-same-size {level=3 kind=derivation}
At the end of @lab:wav-ethanol two sums came out equal. Here you find out why.

1. Take the eight lengths of the table in the lab, square them, and take the mean. Then square the eight means of @fig:wav-lab-runners and add them. The two large ones are 2.01 and 2.94, and the largest of the others is 0.06.
2. Two arrows with the lengths $a$ and $b$ have the angle $\alpha$ between them. Show that the square of their sum is $a^2 + b^2 + 2ab\cos\alpha$.
3. The signal is a sum of two tones, and each makes whole turns in the record, with different numbers of turns. What is the mean of the square of the signal?
4. Now take $N$ tones. Why do the two sums have to be equal for each record of $N$ readings?
:::
