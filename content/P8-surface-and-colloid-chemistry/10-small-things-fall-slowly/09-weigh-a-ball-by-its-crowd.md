---
title: Weigh a Ball by Its Crowd
---

**Not yet tested by a person.** This lab needs a pencil or a spreadsheet. We have done the sums, and no class has.

Perrin weighed a grain by the shape of its crowd. You can do the same with a crowd that nobody has seen. In 2026 two researchers let hard balls fall in a computer, in a box so tall that the crowd had a dense bottom and a thin top, and they gave their numbers away [@macdowellnoya2026]. Balls of this kind know no attraction and no charge. They only cannot go through each other.

::: lab lab:stl-crowded-bottom (How heavy is a ball?) {kind=data data=hard-ball-sediment materials=none}

Heights are in ball diameters $d$. The second column is the mean number of balls in a cube of side $d$, over a slice that is one diameter thick. You need about 40 minutes.

| Middle of the slice, in $d$ | Balls in a cube $d^3$ | Share of the volume | Local length, in $d$ |
| ---: | ---: | ---: | ---: |
| 21.5 | 0.575 | | |
| 22.5 | 0.447 | | |
| 23.5 | 0.283 | | |
| 24.5 | 0.115 | | |
| 25.5 | 0.0253 | | |
| 26.5 | 0.0041 | | |

: Means of the open data for the heavier balls, `gravity` 2.0 and `method` MC in the file.

1. *Guess first.* You see six numbers that fall from 0.575 to 0.0041. Do they fall by the same factor at each step?
2. Fill the third column. A ball of diameter $d$ has the volume $\pi d^3/6$.
3. The *local length* of two neighbours in the table is $\ell = d/\ln(n_1/n_2)$. In the simple law it would be $l_\mathrm{g}$ everywhere. Write it down for each pair.
4. Which pairs would you trust for $l_\mathrm{g}$, and why those? Write down your value.
5. Now weigh. Suppose that the balls are 1.0 µm wide and the water has 25 °C. How large is the weight of one ball in water, $F = k_\mathrm{B}T/l_\mathrm{g}$? How much denser than water is the stuff?
6. Open the file and do the same for `gravity` 1.0. Take slices of half a diameter in the thin top. Which length do you find?
7. A friend draws one straight line through all six points on logarithmic paper and gets a length of about one diameter. How wrong is the weight of the ball now, and in which direction?

:::

## What the crowd says {#sec:stl-what-the-crowd-says}

| Pair | Share of the volume, between the two | Local length, in $d$ |
| --- | ---: | ---: |
| 21.5 to 22.5 | 0.27 | 4.0 |
| 22.5 to 23.5 | 0.19 | 2.2 |
| 23.5 to 24.5 | 0.09 | 1.1 |
| 24.5 to 25.5 | 0.03 | 0.66 |
| 25.5 to 26.5 | 0.005 | 0.55 |

The length shrinks all the way up and comes to rest near one half. The weight that went into the computer says exactly 0.5. So the thin top tells the truth to about 10 percent. In the middle the same formula is wrong by a factor of 8.

For `gravity` 1.0 the computer had the length 1.0. The slices of half a diameter in the thin top give 1.3 at a height of 34 and 1.05 at a height of 35. Leave out the points above 36.2: a plate closes the box there, and the crowd ends at once.

Why is the crowd *higher* where it is dense? Each ball takes room from the others. To go down into a full place costs more than the weight gives back. A dense crowd pushes back harder than the same balls would if they took no room. When the balls fill one percent of the volume, this already makes 8 percent.

With 0.5 µm for $l_\mathrm{g}$ a ball weighs $8.2\times10^{-15}$ N in water, and its stuff is 1600 kg/m³ denser than water. It could be quartz.

::: check chk:stl-crowd (Check yourself)
1. Why must one not take the *last* points of such a file, where there are one or two balls?
2. The friend of question 7 found too large a length. Is his ball too heavy or too light?
3. Perrin worked with thin crowds and looked at a small height. Which fault of this lab did he avoid by it?
:::
