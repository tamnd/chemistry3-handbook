---
title: Answers
---

## The checks

::: answer chk:noi-how-much-light
1. C. It trembles least.
2. About 100, because $1/\sqrt{100} = 0.10$.
3. About a hundred times as much. A tenth of the trembling needs 100 times the count, so 10,000 photons.
:::

::: answer chk:noi-which-noise
1. A is the cable: a regular wave. B is the room that cools down: a walk in one direction. C is the few photons: fur without a memory. D is the slow lamp: swells and dips that last for many readings.
2. A closed door helps B, because the room keeps its temperature. A brighter lamp helps C. It does not help D, for a brighter lamp can flicker as well.
3. A. The mean over whole waves is free of it.
:::

::: answer chk:noi-days
1. Plan 2. The days differ, and it has more days.
2. Plan 1: $\sqrt{4/4 + 25/100} = 1.12$. Plan 2: $\sqrt{4/25 + 25/100} = 0.64$. The number of readings is the same.
3. The four days are still only four. Their part, $2/\sqrt{4} = 1$, stays, however often you read on each of them.
:::

::: answer chk:noi-chart
1. Instrument 1. Its readings jump by about 3 from one to the next, those of instrument 2 by less than 1.
2. Instrument 2. It climbs by about 20 in the two hours.
3. For one reading right after a blank, take instrument 2: it has no time to walk away. For thirty samples after one blank, take instrument 1. After thirty readings the other one has walked by 10, and this is more than the noise of the first. Or take instrument 2 and read a new blank every few samples. This is the best plan of all.
:::

## First steps

::: answer exr:noi-four-hundred
1. By 20 photons, 5 percent. 2. 10,000. 3. 50 s. 4. Five times as bright.
:::

::: solution exr:noi-four-hundred
1. $\sqrt{400} = 20$, and $20/400 = 5$ percent.
2. $1/\sqrt{N} = 0.01$ gives $N = 10\,000$.
3. There are 200 photons in each second, so $10\,000/200 = 50$ s.
4. In 10 s the lamp has to send 10,000 photons, so 1,000 in a second. That is 5 times as many as now.
:::

::: answer exr:noi-scans-for-ten
1. 4 and 12. 2. 25. 3. 1000 s, nearly 17 minutes. 4. 100 scans.
:::

::: solution exr:noi-scans-for-ten
1. $2\sqrt{4} = 4$ and $2\sqrt{36} = 12$.
2. $(10/2)^2 = 25$.
3. $25 \times 40 = 1000$ s.
4. The student added in a straight line. For twenty the ratio has to become ten times as large, and this takes $10^2 = 100$ scans. After 50 scans it is $2\sqrt{50} = 14$.
:::

::: answer exr:noi-which-record
1. Fur, waves, a walk. 2. Only in the top one. 3. In the bottom one. 4. For example, somebody moved the cup or a cable.
:::

::: solution exr:noi-which-record
1. Top: it jumps up and down and forgets at once where it was. Middle: it swells and sinks slowly. Bottom: it walks in one direction and trembles a little on the way.
2. In the top one, because there the readings know nothing of each other. In the middle one sixteen neighbours are high together or low together, and in the bottom one the mean walks with the line.
3. In the bottom one. The walk is steady, so the line between the two blanks catches it. In the middle record the blank at the end tells little about the time between.
4. Two level lines, one higher than the other, both with a fine fur. The cup was moved, a bubble came into the light, a cable was touched, or somebody opened the door. The standard deviation of such a record says nothing. Compute it for each half.
:::

::: answer exr:noi-read-ratio
1. 12.3 and 1.49. 2. P: 3.5 and 2.3. Q: 15.0 and 10. 3. By 0.47. 4. The blank.
:::

::: solution exr:noi-read-ratio
1. The sum is 123, so the mean is 12.3. The squares of the distances add up to 20.1, and $\sqrt{20.1/9} = 1.49$.
2. P: $15.8 - 12.3 = 3.5$ and $3.5/1.49 = 2.3$. Q: $27.3 - 12.3 = 15.0$ and $15.0/1.49 = 10$.
3. $1.49/\sqrt{10} = 0.47$. This part is shared by all signals that you compute with this blank.
4. The signal is the reading less the blank. With this wrong sum an *empty* cup would have a ratio of $12.3/1.49 = 8$, and that would be a clear signal of nothing.
:::

## Two ideas at once

::: answer exr:noi-two-detectors
1. A: 267. B: 100. 2. A: 7.7. B: 9.5. 3. A for the bright lamp, B for the glow. 4. Near 1,700 photons in a second.
:::

::: solution exr:noi-two-detectors
The signal is the yield times the photons. The noise is the root of *all* electrons, from the light and from the dark.

1. A: $80\,000/\sqrt{80\,000 + 10\,000} = 267$. B: $10\,000/\sqrt{10\,000 + 10} = 100$.
2. A: $800/\sqrt{800 + 10\,000} = 7.7$. B: $100/\sqrt{100 + 10} = 9.5$.
3. In front of a bright lamp the dark is nothing, and the yield counts. In the dark box the quiet detector wins, although it misses nine photons of ten.
4. The curves cross near 1,700 photons in a second. There both have about 12.5. "The better detector" is a question with two answers.
:::

::: answer exr:noi-drift-hour
1. 12.5, 13.6, 14.4, 15.6, 16.5, 17.4. The mean is 15.0. 2. The mean is 12.0 and the standard deviation 0.08. 3. By 1.0. 4. No.
:::

::: solution exr:noi-drift-hour
@fig:noi-drift-hour-answer has both rows of signals.

::: figure fig:noi-drift-hour-answer {fig=a3-02-answer-drift-hour width=1}
For @exr:noi-drift-hour. The six signals, with the first blank only and with the blanks on both sides.
:::

1. Take 20.0 away from each reading of the water. The mean is $90.0/6 = 15.0$.
2. The blanks between are 20.55, 21.5, 22.5, 23.55, 24.45 and 25.45. The signals are 11.95, 12.1, 11.9, 12.05, 12.05 and 11.95. Their mean is 12.0.
3. From 20.0 to 26.0 in 60 minutes, so 1.0 in ten minutes.
4. No. You would have written down 17.4, without a doubt and 45 percent too high. One reading cannot show a drift. The series in the order of time can.
:::

::: answer exr:noi-lost-third
1. 37. 2. 18.5, and 5.0 mg/L. This is right. 3. 13.5 mg/L instead of 5.0. 4. The last one, the number.
:::

::: solution exr:noi-lost-third
1. 37 percent of the height is left, so 37.
2. $0.37 \times 50 = 18.5$. By the smoothed standard this is $10 \times 18.5/37 = 5.0$ mg/L. Both lost the same share, so the ratio is right.
3. Now the sample keeps its height of 50. $10 \times 50/37 = 13.5$ mg/L, nearly three times too much.
4. The error was made in the box that turns the signal into a number. Nothing was wrong with source, sample, selector and detector, so no new lamp and no new cup would have found it. Write the name of the filter, the width of its window and the version of the program beside each result. And measure the standards again after each change.
:::

::: answer exr:noi-morning-chart
1. 93.45 and 99.67 percent. 2. 106.7 percent, more than all of the light. 3. 0.4 percent. 4. The readings no, the second beam yes.
:::

::: solution exr:noi-morning-chart
1. $100\,(1 - 0.08\,\mathrm{e}^{-0.2}) = 93.45$ and $100\,(1 - 0.08\,\mathrm{e}^{-3.2}) = 99.67$.
2. $99.67/93.45 = 1.067$. A water cannot let through more light than came in. Such a number is a gift, because it cannot be believed. If the sample had taken away 10 percent, the result would have been 96 percent. This is just as wrong, and nobody would have noticed.
3. After half an hour the lamp gives 99.6 percent, and it never gives more than 100. So 0.4 percent.
4. Twenty readings in a row at 8:32 all see the same warm lamp. Their mean is steady and wrong. The error sits in the blank. A second beam sees the same lamp at the same moment, and the ratio is right even at 8:02.
:::

::: answer exr:noi-light-or-time
1. 10, 14 and 19. 2. 32, 45 and 45. 3. Only for the one with the dark current. 4. See the solution.
:::

::: solution exr:noi-light-or-time
1. 10 s: $1000/\sqrt{10\,000} = 10$. 20 s: $2000/\sqrt{20\,000} = 14$. Twice the light: $2000/\sqrt{11\,000} = 19$.
2. 10 s: $1000/\sqrt{1000} = 32$. 20 s: $2000/\sqrt{2000} = 45$. Twice the light: also $2000/\sqrt{2000} = 45$.
3. For the detector with the dark current. Twice the time brings twice the dark electrons as well. Twice the light does not.
4. For example: "If the detector is mostly counting its own dark, get more light or cool it. If it is mostly counting light, more light and more time are the same."
:::

::: answer exr:noi-mains-record
2. 106 (10 ms), 100 (20 ms), 102 (30 ms), 100 (100 ms). 3. 20 and 100 ms. 4. Multiples of 16.7 ms. 100 ms is good in both. 5. No.
:::

::: solution exr:noi-mains-record
1. The wave goes up to 110 and down to 90, and it is back at 100 after 20 ms. In 40 ms there are two waves.
2. The first four readings are all in the upper half: $424/4 = 106$. Eight are a full wave: $800/8 = 100$. Twelve are one wave and a half: $1224/12 = 102$. Forty are five waves: 100.
3. 20 and 100 ms, because they hold whole waves. 30 ms is *longer* than 20 and worse.
4. 16.7, 33.3, 50, 66.7, 83.3 and 100 ms. The shortest time with whole waves of both kinds is 100 ms: five of 50 Hz and six of 60 Hz.
5. No. After a mean over whole waves nothing of the mains is left. Look for something slow: the lamp, the room, the electronics.
:::

## For an evening

::: hint exr:noi-where-do-the-blanks-go
The mean of $n$ readings scatters by $s/\sqrt{n}$. For question 3 write the two fractions over one denominator.
:::

::: answer exr:noi-where-do-the-blanks-go
2. $1.03\,s$, $0.52\,s$ and $0.45\,s$. 3. 10 and 10. 4. At the blank.
:::

::: solution exr:noi-where-do-the-blanks-go
1. The two means scatter by $s/\sqrt{n}$ and $s/\sqrt{m}$. In a difference the squares add: $s^2/n + s^2/m$. The root is $s\sqrt{1/n + 1/m}$.
2. $m = 1$, $n = 19$: 1.03. $m = 5$, $n = 15$: 0.52. $m = n = 10$: 0.45, each times $s$. With one blank only, nineteen readings of the sample are nearly wasted.
3. $\frac{1}{10+x} + \frac{1}{10-x} = \frac{20}{100 - x^2}$. The denominator is largest for $x = 0$, and then the sum is smallest. So the two numbers must be equal.
4. A second blank brings *all* nineteen signals from $s\sqrt{1 + 1} = 1.41\,s$ down to $s\sqrt{1 + 1/2} = 1.22\,s$. A second reading of one sample does this for one signal only. The blank is the reading that everybody shares.
:::

::: hint exr:noi-best-number
A square root is lowest where the thing under it is lowest. Take the derivative of $E$ after $n$ as if $n$ were any number, and set it to zero.
:::

::: answer exr:noi-best-number
4. At the left, by the factor 0.79. 5. After 12.
:::

::: solution exr:noi-best-number
1. $E(n) = s^2/n + n^2d^2/4$. The root grows when the thing under it grows, so both are lowest at the same place.
2. $E' = -s^2/n^2 + n\,d^2/2 = 0$. So $n^3 = 2s^2/d^2$, and this is @eq:noi-best-n.
3. The drift part is $n^2d^2/4 = n^3d^2/(4n)$. Put in $n^3 = 2s^2/d^2$ and you get $s^2/(2n)$. This is half of the noise part $s^2/n$.
4. They are equal when $s^2/n = n^2d^2/4$, so $n^3 = 4s^2/d^2$. The best number is smaller, by the factor $(1/2)^{1/3} = 0.79$. In @fig:noi-stop the lines cross at 13.6, and the best number is 10.8.
5. $n = (2 \times 9/0.01)^{1/3} = 1800^{1/3} = 12.2$, so after about 12 readings.
:::

::: hint exr:noi-candle
The energy of a photon is $hc/\lambda$. A pupil with the area $A$ at the distance $r$ covers $A/r^2$ units of solid angle.
:::

::: answer exr:noi-candle
1. $3.6\times 10^{-19}$ J. 2. $3.8\times 10^{-11}$. 3. About 160,000, and 16,000 in a tenth of a second. 4. By 0.8 percent, and nobody sees this. 5. About 160 in a tenth of a second, with 8 percent.
:::

::: solution exr:noi-candle
1. $6.63\times 10^{-34} \times 3.00\times 10^{8}/(555\times 10^{-9}) = 3.58\times 10^{-19}$ J.
2. The pupil has $\pi \times (3.5\ \mathrm{mm})^2 = 38.5\ \mathrm{mm^2}$. Divided by $(10^{6}\ \mathrm{mm})^2$ this is $3.8\times 10^{-11}$.
3. The energy in a second is $3.85\times 10^{-11}/683 = 5.6\times 10^{-14}$ J. That is 157,000 photons, and 15,700 in a tenth of a second.
4. $1/\sqrt{15\,700} = 0.8$ percent. The light of the candle looks steady, as far as the photons go. If it dances, this is the air.
5. Ten times as far is a hundred times less: 157 photons in a tenth of a second, and they tremble by 8 percent. This is near the smallest flash that people can see (@exr:noi-star). We left out what the air swallows, the other light of the night, and that a candle is yellow.
:::

::: hint exr:noi-dim-band
In a quotient the *relative* uncertainties add as squares. The relative uncertainty of a count is $1/\sqrt{N}$.
:::

::: answer exr:noi-dim-band
2. 5.8 and 0.58 percent. 3. 33 and 3.4 percent. 4. A brighter lamp helps, and a perfect detector would tremble by the same amount.
:::

::: solution exr:noi-dim-band
1. The relative uncertainties are $1/\sqrt{N}$ and $1/\sqrt{N_0}$. Their squares are $1/N$ and $1/N_0$, and they add.
2. $N = 450$: $\sqrt{1/450 + 1/900} = 5.8$ percent. $N = 45\,000$: 0.58 percent. A hundred times the light gives a tenth of the uncertainty.
3. $N = 9$: $\sqrt{1/9 + 1/900} = 33$ percent. $N = 900$: 3.4 percent.
4. With 9 photons a detector that misses none still gives a third of uncertainty. The dark sample needs more light: a stronger lamp, a longer look, or a thinner layer or a more dilute sample, so that more light comes through. A better detector helps only if the old one misses many photons or has a large dark current.
:::

::: hint exr:noi-star
Six magnitudes are a factor of $100^{6/5} = 251$. The light that a mirror collects grows with its area.
:::

::: answer exr:noi-star
1. 340,000 and 1,350. 2. 135, trembling by 9 percent. 3. It is the same size. 4. One or two. With the telescope 1,100.
:::

::: solution exr:noi-star
1. The pupil has $3.85\times 10^{-5}\ \mathrm{m^2}$. For magnitude 0 this gives $8.8\times 10^{9} \times 3.85\times 10^{-5} = 340\,000$ photons. For magnitude 6 it is 251 times less, 1,350.
2. 135 photons. The root is 11.6, so 9 percent.
3. 135 lies between 54 and 148. So the faintest stars that people see send just as much light as the faintest flashes that they saw in the experiment. This agreement is better than our estimate deserves. The air takes a part of the light, the eye does not collect for exactly a tenth of a second, and the flashes had another colour.
4. Five magnitudes more are 100 times less light: 1.3 photons in a tenth of a second. The mirror is $20/0.7 = 29$ times as wide as the pupil, so it has 816 times the area, and it sends 1,100 photons into the eye. A telescope is first of all a larger roof for the rain.
5. Most of the photons at the front of the eye never count. Of the 54 to 148 at most 5 to 14 are caught by the cells that see [@hecht1942]. Seven caught photons tremble by $\sqrt{7} = 2.6$, nearly 40 percent. So one can say: "The same flash is never the same. When seven photons are caught in the mean, it is four the first time and ten the next, as on two small roofs. So a person who says no to one and yes to the next one has not changed her mind. The light has changed."
:::
