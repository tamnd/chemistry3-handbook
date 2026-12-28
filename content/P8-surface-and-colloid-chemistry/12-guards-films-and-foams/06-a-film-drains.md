---
title: A Film Drains
---

**Not yet tested by a person.** This lab needs a pencil, a ruler and paper with steps of ten on both sides, or a spreadsheet. We have done the sums, and no class has.

Nobody can measure a film of soap water for nine minutes in a kitchen. It dries, it shakes, and it breaks. A group in Nice laid one flat into a closed, humid box and let it *turn*. The turning drives the water outwards, as weight drives it down in an upright film. They read the thickness from the rings of colour, with the ruler of @sec:fom-colours [@monier2026; @monier2026data].

::: lab lab:fom-a-film-drains (How does a film get thin?) {kind=data data=P8/soap-film-drains materials=none}

You need about 40 minutes. The numbers are in `thickness.csv`, with `place` "edge". Here are 12 of the 23.

| Time, s | Thickness, µm | Time, s | Thickness, µm |
| ---: | ---: | ---: | ---: |
| 9.3 | 3.8 | 84.1 | 1.8 |
| 14.7 | 3.3 | 126.9 | 1.6 |
| 22.2 | 2.8 | 205.2 | 1.3 |
| 32.7 | 2.6 | 263.0 | 1.1 |
| 45.6 | 2.3 | 356.9 | 1.0 |
| 56.1 | 2.1 | 529.5 | 0.7 |

1. *Guess first.* From 9 to 530 seconds the film loses four fifths. If it went on like this, when would it be black?
2. Draw the 12 points. Both axes go in steps of ten: time from 1 to 1000 s, thickness from 0.1 to 10 µm.
3. Lay a ruler through the points after 50 s. By which power of the time does the film get thinner?
4. Do the same with the points before 50 s. Is it the same power?
5. A simple picture says $1/h^2$ grows evenly with the time. Compute $1/h^2$ for the times 9.3, 126.9, 263.0 and 529.5 s, and draw it on ordinary paper. Is it a straight line?
6. Use this line and foretell the thickness after one hour. Then foretell when the film is 0.03 µm thick and black.
7. The file prints 3.8, 3.7, 3.6, 3.4, 3.3. Why does the thickness come in steps, and how large is one step?

:::

## What you should find {#sec:fom-film-find}

@fig:fom-film-thinner shows all 23 points. After 50 s the slope is about −0.45, and before it about −0.32. So it is no single power. The film did not begin at the time zero with an endless thickness. It began with some micrometres, and it takes a while until it has forgotten this.

::: figure fig:fom-film-thinner {fig=p8-12-film-gets-thinner width=1}
The thickness of a turning film of soap water at its edge [@monier2026data], and the line of step 5, $1/h^2 = 0.034 + 0.00313\,t$, with $h$ in µm and $t$ in s. Both scales go in steps of ten.
:::

$1/h^2$ is 0.07, 0.39, 0.83 and 2.04. The first three lie on a line, and the last one lies above it. The best line through all 23 points misses them by 0.16 µm on average, about one step of the ruler. After one hour it gives 0.30 µm, and for 0.03 µm about four days.

*Would you bet on the four days?* You should not. The data end at 0.7 µm, and at 0.03 µm something else holds the film, the push between its faces (@def:fom-disjoining-pressure). And real films get black at their thinnest place much sooner, because thin pieces form at the edge and wander. The authors saw such pieces, and in their article they use another formula, in which the late power is −2/3. Our simple line and their formula both go through these points within the steps of the ruler. *A curve that fits is no proof of the picture behind it.*

The steps are the rings. From a dark ring to the bright one beside it the thickness changes by 0.14 µm, and between two rings one cannot read anything. Did you expect 0.10 µm, from @eq:fom-colour with green light of 532 nm? That rule is for light that comes straight at the film. Here the light and the camera stood at a slant, 70° away from straight [@monier2026]. Then the two waves differ by less for the same thickness, and the steps are longer. This ruler has marks and nothing between them, and it is still the best that one can have for a wall of water.

**What the data rule out.** The film does not lose the same thickness in each second. In the first 36 s it lost 1.5 µm, and in the last 173 s 0.3 µm. A thin film holds its water better than a thick one.

**Change one thing.** The file has a second place, `border`, with 27 points. Draw them into the same picture. Are they thicker or thinner than the edge at the same time, and by which factor?

::: check chk:fom-drains
1. Another group measures only from 200 to 500 s. Which power would they print, and what would they not see?
2. Why did the authors close the box and keep it humid?
3. With the line of step 5, how long does it take from 1.0 to 0.5 µm?
:::
