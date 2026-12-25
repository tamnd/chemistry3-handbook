---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. All of them are work on paper. The numbers are invented, unless a problem names a source.

Guess the size of each answer before you compute it.

## First steps

::: exercise exr:noi-four-hundred {level=1 kind=computation}
A detector counts 400 photons in 2 seconds.

1. By how much does this count tremble, in photons and in percent?
2. How many photons do you need for 1 percent?
3. How many seconds does this take with the same light?
4. You have only 10 seconds. How many times as bright does the lamp have to be?
:::

::: exercise exr:noi-scans-for-ten {level=1 kind=computation}
After one scan a peak has $S/N = 2$.

1. What is the ratio after 4 scans, and after 36?
2. How many scans do you need for a ratio of 10?
3. A scan takes 40 seconds. How long do the scans of question 2 take?
4. A student says: "After 25 scans I have ten. So after 50 scans I have twenty." How many scans does it take for twenty?
:::

::: exercise exr:noi-which-record {level=1 kind=context views=true}
Look at the three records of @fig:noi-three-records again. Cover the text under the figure.

1. Say for each record in one sentence what the line does.
2. In which of them does the mean of sixteen neighbours scatter by a quarter of what one reading scatters?
3. In which of them would a second blank at the end help most?
4. Draw a fourth record with the same scatter from top to bottom: one that jumps once, in the middle, and stays there. What could have happened to the instrument?
:::

::: exercise exr:noi-read-ratio {level=1 kind=data}
Ten readings of a blank gave 12, 14, 11, 13, 12, 15, 12, 10, 13 and 11.

1. Compute the mean and the standard deviation of the blank.
2. Sample P reads 15.8 and sample Q reads 27.3. Compute the signal and $S/N$ of both.
3. By how much is the *mean* of the ten blanks uncertain?
4. Somebody computes $S/N$ of sample P as $15.8/1.49 = 10.6$. What was forgotten?
:::

## Two ideas at once

::: exercise exr:noi-two-detectors {level=2 kind=computation}
Detector A turns 80 percent of the photons into electrons, and it makes 10,000 electrons in a second in the dark. Detector B turns only 10 percent into electrons, and it makes 10 in the dark. You measure for one second, and the mean of the dark is known and subtracted (@fig:noi-two-detectors).

1. A lamp sends 100,000 photons in a second. Compute $S/N$ for both detectors.
2. Do the same for 1,000 photons in a second.
3. Which detector do you take for the light of a clear water in front of a bright lamp? Which one for a faint glow in a dark box?
4. Read from the figure where the two are equally good.
:::

::: figure fig:noi-two-detectors {fig=a3-02-problem-two-detectors width=1}
For @exr:noi-two-detectors. The signal-to-noise ratio of two detectors against the light, on axes in powers of ten. Computed.
:::

::: exercise exr:noi-drift-hour {level=2 kind=data}
A laboratory reads one water six times in an hour, with a blank before and after each reading (@fig:noi-drift-hour).

| Time, min | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Blank | 20.0 | | 21.1 | | 21.9 | | 23.1 | | 24.0 | | 24.9 | | 26.0 |
| Water | | 32.5 | | 33.6 | | 34.4 | | 35.6 | | 36.5 | | 37.4 | |

1. Compute the six signals with the first blank only. What is their mean?
2. Compute them with the mean of the two blanks around each reading. What is their mean now, and their standard deviation?
3. How much does the instrument drift in ten minutes?
4. The six signals of question 1 rise in time. Would you have seen the fault if you had read the water only once, at 55 minutes?
:::

::: figure fig:noi-drift-hour {fig=a3-02-problem-drift-hour width=1}
For @exr:noi-drift-hour. Circles are blanks and full dots are the water.
:::

::: exercise exr:noi-lost-third {level=2 kind=context}
A program smooths each record with a window of 27 points, and nobody in the laboratory knows it. The peaks look like the one in @fig:noi-smooth. Use the table below that figure.

1. A standard with 10 mg/L has a true height of 100. Which height does the laboratory read?
2. A sample has a true height of 50. Which height does it read, and which concentration follows, if the standard was smoothed too?
3. One day the program is updated. Now the samples are not smoothed any more, but the old standard is still used. Which concentration follows for the same sample?
4. Which of the five boxes made the error? What would you write into the notebook so that it cannot happen again?
:::

::: exercise exr:noi-morning-chart {level=2 kind=context}
The lamp of @fig:noi-morning gives $100\,(1 - 0.08\,\mathrm{e}^{-t/10})$ percent of its light, with $t$ in minutes. It was switched on at 8:00. Somebody read the blank at 8:02 and the sample at 8:32. The sample lets through *all* of the light, like the blank.

1. Compute the light at both times.
2. Which share of the light seems to go through the sample? Why should this number have warned everybody?
3. The person waits half an hour and then starts with the blank. How large can the error of the lamp still be?
4. Would twenty readings of the sample at 8:32 have helped? Would a second beam?
:::

::: exercise exr:noi-light-or-time {level=2 kind=computation}
A detector gets 100 electrons per second from the light and 900 from the dark.

1. Compute $S/N$ for 10 seconds, for 20 seconds, and for 10 seconds with twice the light.
2. Do the same for a cooled detector with no dark current.
3. For which of the two detectors does it matter whether you double the time or the light?
4. Say the rule in one sentence that a colleague can use without a formula.
:::

::: exercise exr:noi-mains-record {level=2 kind=data views=true}
A detector gives a reading each 2.5 milliseconds. The true signal is 100, and a cable adds a wave of 50 Hz. These eight readings repeat for ever:

| Time, ms | 0 | 2.5 | 5 | 7.5 | 10 | 12.5 | 15 | 17.5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reading | 100 | 107 | 110 | 107 | 100 | 93 | 90 | 93 |

1. Draw the readings from 0 to 40 ms. Mark the time of one wave.
2. Compute the mean of the first 4, 8, 12 and 40 readings. How long does each of these take?
3. Which of the four times are good choices, and why?
4. In a country with 60 Hz a wave takes 16.7 ms. Which times are good there? Which is the shortest time that is good in both?
5. In a country with 50 Hz an instrument takes the mean of 20 ms, and you still see a slow wave on the screen. Can it come from the wall socket?
:::

## For an evening

::: exercise exr:noi-where-do-the-blanks-go {level=3 kind=derivation}
You have time for 20 readings. Some of them you spend on the blank and the rest on the sample. Each single reading scatters by $s$, and there is no drift.

1. You read the blank $m$ times and the sample $n$ times. Show that the signal scatters by $s\sqrt{1/n + 1/m}$.
2. Compute this for $m = 1$, 5 and 10, with $n = 20 - m$.
3. Show that equal numbers are best. *One way:* put $m = 10 - x$ and $n = 10 + x$ into $1/n + 1/m$.
4. One blank serves 19 different samples, each read once. Now you may add one more reading. Where does it help most?
:::

::: exercise exr:noi-best-number {level=3 kind=derivation}
The error of a mean of $n$ readings after one blank is given by @eq:noi-error-of-mean.

1. Square it, and call the square $E(n)$. Why does $E$ have its lowest value at the same $n$ as the error?
2. Find the $n$ for which $E$ is lowest. You get @eq:noi-best-n.
3. Show that at this $n$ the noise part of $E$ is exactly twice as large as the drift part.
4. The two lines of @fig:noi-stop cross where the two parts are equal. Is the best number at the left or at the right of the crossing? By which factor?
5. An instrument has $s = 3$ and $d = 0.1$. After how many readings do you go back to the blank?
:::

::: exercise exr:noi-candle {level=3 kind=estimation}
How many photons of a candle come into your eye at night from a kilometre away?

A candle gives about 1 candela, and by the definition of the unit this is $1/683$ watt into each unit of solid angle, for green light of 555 nm [@wikipediacandela2026]. (A real candle is yellow and gives more photons than this. We want only the size.) The pupil of an eye in the dark is about 7 mm wide.

1. How much energy does one photon of 555 nm have?
2. Which share of a unit of solid angle does the pupil cover at 1 km?
3. How many photons enter in a second, and how many in a tenth of a second?
4. By how many percent does the light of a tenth of a second tremble? Can you see this?
5. Do questions 3 and 4 again for 10 km. What did we leave out?
:::

::: exercise exr:noi-dim-band {level=3 kind=derivation}
A beam with $N_0$ photons goes through the blank and a beam with $N$ photons through the sample. The instrument divides: $T = N/N_0$.

1. Each count trembles by its root. Show that $T$ has the relative uncertainty $\sqrt{1/N + 1/N_0}$.
2. Compute it for $T = 0.5$ with $N_0 = 900$ and with $N_0 = 90\,000$.
3. Compute it for $T = 0.01$ with both.
4. Many chemists say "the sample is dark, so I need a better detector". What do your numbers of question 3 say to this?
:::

::: exercise exr:noi-star {level=3 kind=estimation}
In a clear and dark night you see stars down to about magnitude 6. A star of magnitude 0 sends about $8.8\times 10^{9}$ photons of yellow-green light through each square metre in a second. We computed this number from a table [@wikipediamagnitude2026]. Five magnitudes more are 100 times less light. The pupil is 7 mm wide.

1. How many photons of a star of magnitude 0 come into your eye in a second? How many of a star of magnitude 6?
2. Suppose that the eye collects light for a tenth of a second. How many photons of the faint star is this, and by how much do they tremble?
3. In 1942 three researchers let people look at faint flashes. The people needed between 54 and 148 photons at the front of the eye to see one [@hecht1942]. Compare.
4. A star of magnitude 11: how many photons in a tenth of a second? What happens if you look at it through a telescope whose mirror is 20 cm wide?
5. The researchers said that near this limit the light trembles and not the person. Explain this sentence to somebody who has read only the page about the two roofs.
:::
