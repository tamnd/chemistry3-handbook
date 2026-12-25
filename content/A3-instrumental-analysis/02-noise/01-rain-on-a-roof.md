---
title: Rain on a Roof
---

## Eleven drops {#sec:noi-two-roofs}

Two equal roofs, one minute, 97 drops and 108 drops (@fig:noi-two-roofs). If nobody has made a mistake, why are the numbers not equal?

::: figure fig:noi-two-roofs {fig=a3-02-rain-on-two-roofs width=1}
Drops that hit two equal roofs in the same minute. The places and the numbers were drawn by chance in a program.
:::

Follow one drop. High in the cloud it does not know that there are two sheds. A small gust decides if it hits the left roof, the right one or the grass. The next drop knows nothing of the first one. So the rain does not *hand out* a hundred drops to each roof. It throws them, and each roof gets what it gets.

What is fixed, then? The *mean*. Watch one roof for a thousand minutes in the same even rain. The counts lie around 100 like the readings of a balance lie around a weight (@fig:noi-bars). Few of them are 100 on the dot. About two of three lie between 90 and 110. The standard deviation is 10.

::: figure fig:noi-bars {fig=a3-02-counts-as-bars width=1 interactive=rain-counter}
A thousand minutes of rain on one roof, with a mean of 100 drops in a minute. The height of a bar says how many minutes had this count. The dark bars lie within 10 of the mean. On the web you choose the mean and see the spread. Simulated.
:::

The difference of our two roofs was 11. Two counts scatter, so their difference scatters more, by $\sqrt{10^2 + 10^2} = 14$ (@eq:sca-squares-add). Eleven drops are nothing special. Two equal numbers would have been the surprise.

## The root of the count {#sec:noi-root}

Why 10, for a mean of 100? Cut the minute into many moments, so short that in none of them two drops fall. Take 60,000 moments. In each one there is a drop with the chance $p = 1/600$, and the mean is $60\,000/600 = 100$. This is the bag with beans of two colours from A1. The scatter of such a count is $\sqrt{np(1-p)}$ (@der:qst-count). Here $1 - p$ is so near to 1 that it drops out, and $np$ is the mean itself.

::: law law:noi-count (The scatter of a count) {evidence=lab:qst-two-colours lean="none: an empirical law for real events; its mathematics is the scatter of a count in der:qst-count with a small chance"}
Count events that come one by one, at a steady mean rate, and that know nothing of each other. If the mean count is $N$, then the counts scatter with the standard deviation
$$ s = \sqrt{N}. $$ {#eq:noi-count}
:::

You mostly have only one count, and no mean. Then take the root of what you have. For 97 this is 9.8 and for 108 it is 10.4, and nobody will care about the difference.

The law holds for drops on a roof, for photons on a detector, for ions that arrive at the end of a tube, and for atoms of a radioactive substance that decay. It does not hold for cars on a road, because a car knows of the car before it.

Now let the rain get heavier. The root grows, but the count grows faster. So the *share* of the trembling falls:

$$ \frac{s}{N} = \frac{\sqrt{N}}{N} = \frac{1}{\sqrt{N}}. $$ {#eq:noi-share}

::: example ex:noi-hundred-photons (A hundred photons)
A detector counts 100 photons in a reading. By how many percent does this tremble from reading to reading? And with 10,000 photons, or a million?

A guess first: a hundred times as much light, so perhaps a hundred times as steady.

The sum: $1/\sqrt{100} = 0.10$. With 10,000 it is $1/100 = 0.01$, and with a million $1/1000 = 0.001$. So the readings tremble by 10 percent, by 1 percent and by 0.1 percent.

*What this means:* each factor of 100 in the light gives one factor of 10. If you want to know a number to 1 percent, you need at least 10,000 photons, and no engineer can sell you a way around it (@fig:noi-against-count).
:::

::: figure fig:noi-against-count {fig=a3-02-noise-against-count width=1}
The share of the trembling against the number of photons. Both axes go in powers of ten. On such axes the root is a straight line that falls one step for each two steps to the right. Computed.
:::

You have seen this with your own eyes. Take a photo in a dark room, and the picture is full of grains. The phone is not worse at night. It got fewer photons (@fig:noi-dark-picture).

::: figure fig:noi-dark-picture {fig=a3-02-picture-in-the-dark width=1}
The same cup three times, with 5, with 100 and with 10,000 photons in the brightest points. Only the counting of the photons was simulated, with a perfect detector.
:::

## Noise and signal {#sec:noi-words}

The time has come for three words.

::: definition def:noi-noise (Noise) {lean="none: a definition of a word, with nothing to prove"}
The **noise** of a reading is the part of it that changes from one repeat to the next although nothing has changed in the sample. Its size is the standard deviation $s$ of the repeats.
:::

The word comes from the radio, where you could hear it. Here you see it as a line that has a fur.

The noise that comes from counting, and from nothing else, has a name of its own. It is the **shot noise**. Walter Schottky described it in 1918 for the electrons in a radio valve [@schottky1918; @wikipediashotnoise2026]. Think of small shot that falls on a tin plate.

::: definition def:noi-signal-to-noise (Signal-to-noise ratio) {lean="none: a definition of a ratio, with nothing to prove"}
The **signal-to-noise ratio** $S/N$ is the signal, which is the reading less the blank, divided by the standard deviation of the noise. It has no unit.
:::

A signal of 30 on a noise of 10 has $S/N = 3$. For a count with no blank, $S/N = N/\sqrt{N} = \sqrt{N}$. *Here is a trap of the letters:* the $N$ in $S/N$ stands for the noise, and the other $N$ is a count. Everybody writes it like this, so read it as a word.

One of the three pictures in @fig:noi-three-views shows you a needle, one shows the photons, and one shows the law. They are the same thing.

::: figure fig:noi-three-views {fig=a3-02-three-views-noise width=1}
Noise, three times. Left: what you see, a needle that never rests. Middle: what the photons do. They come when they like, now two at once and now none. Right: what we write, the scatter of a count and its share.
:::

::: check chk:noi-how-much-light
@fig:noi-check-light shows three records of the same cup, in percent of the mean. The lamp was not equally bright.

1. Which record had the most light?
2. Record A trembles by about 10 percent. How many photons did one reading have?
3. Record C trembles by about 1 percent. How many times as much light as A did it have?
:::

::: figure fig:noi-check-light {fig=a3-02-check-how-much-light width=1}
For @chk:noi-how-much-light. Simulated, with nothing but the noise of the count.
:::
