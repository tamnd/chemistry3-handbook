---
title: Drops in mid-air
---

A drop on a leaf touches the leaf, and a drop on a thread gets heat from the thread. Can a drop hang on nothing? It can, if loud ultrasound holds it. Two researchers near Tokyo let single drops float in this way and filmed them while they dried [@niimura2019]. Nobody hears the sound. Do the squares fall on a straight line?

::: lab lab:mfx-drops (Three drops that float) {kind=data data=T2/drops}

No person has done this lab yet. We read the points from the figures of the paper, to about 0.01.

**The numbers.** The table has the *square* of the diameter, divided by its first value. The air had about 25 °C and a humidity of about 50 percent. The drops of water and of ethanol began with 1.4 mm, the drop of hexane with 1.6 mm. @fig:mfx-data-lab-drops has all points that we read.

| Time in s | 0 | 50 | 100 | 150 | 200 | 250 | 300 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| water | 1.00 | 0.98 | 0.93 | 0.91 | 0.88 | 0.84 | 0.81 |
| ethanol | 1.00 | 0.73 | 0.53 | 0.44 | 0.41 | 0.38 | 0.35 |

| Time in s | 0 | 10 | 20 | 30 | 40 |
| --- | ---: | ---: | ---: | ---: | ---: |
| hexane | 1.00 | 0.79 | 0.58 | 0.39 | 0.20 |

::: figure fig:mfx-data-lab-drops {fig=t2-04-data-lab-drops width=1}
The square of the diameter, divided by its first value, against the time for three floating drops. Points read from the figures of Niimura and Hasegawa (2019), CC BY 4.0. One of the three does not follow a straight line.
:::

1. Plot the three rows. Which of them follow the square law from the first point to the last?
2. Find the slope for hexane and for water. Multiply each by the square of the first diameter. This is the rate $b$ of @eq:mfx-square-law.
3. When will each of these two drops be gone, if its line goes on?
4. Compute $b$ for water from the theorem, for a drop at 25 °C in air of 50 percent. Take $D = 2.5\times10^{-5}$ m²/s and 1.28 mol/m³ for full air. Compare it with question 2. Give a reason for the difference.
5. Compute $b$ for ethanol twice, from the first 50 s and from the last 100 s. To which other drop does the late value belong?
6. Which share of the *volume* of the ethanol drop is left at 200 s? Which liquid is it, do you think? Remember that the drop is cold and that the air is damp.

:::

## What the drops say {#sec:mfx-drops-answer}

Cover this part until you have your own table.

*Hexane* is the best pupil. Its square falls by 0.020 in each second, on a straight line. So $b = 0.020\times(1.6\times10^{-3})^2 = 5.1\times10^{-8}$ m²/s, and the drop is gone after 50 s.

*Water* falls evenly as well, thirty times more slowly. The slope is 6.4 × 10⁻⁴ in a second, so $b = 1.3\times10^{-9}$ m²/s, and the drop needs about 26 minutes. The theorem with a drop of 25 °C gives $2.3\times10^{-9}$, nearly twice as much. The reason is the cold. A camera for heat showed the surface at 20 to 23 °C, good to 2 °C. With 22 °C the theorem gives $1.6\times10^{-9}$, and with 21 °C it gives $1.4\times10^{-9}$. The humidity is known only to 10 percent, and this changes $b$ by about 30 percent. So law and drop agree, as well as anybody can say.

One thing does not fit. By @eq:mfx-cold-drop a drop in still air of 25 °C should cool to 17 °C. The camera says that it stayed warmer. We do not know why.

*Ethanol* bends. In the first 50 s $b$ is $1.1\times10^{-8}$ m²/s. After 200 s it is $1.2\times10^{-9}$ m²/s, as slow as water. The authors give the reason: it *is* water by then. The drop is cold, and vapour from the damp air settles on it. The ethanol leaves, and water stays behind. At 200 s the square is 0.41, so the volume is $0.41^{1.5} = 0.26$ of the first one, and most of it did not come out of the bottle.

So a bent line is no failure of the law. It says that something else has begun. The theorem speaks of *one* liquid, and here there were two.
