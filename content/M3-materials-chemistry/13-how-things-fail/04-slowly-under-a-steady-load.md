---
title: Slowly, under a steady load
---

## A load that only hangs {#sec:tir-a-load-that-stays}

Not every part is shaken. Some loads only hang there, day and night, always the same. With Chapter 4 you would say: the stress is far below the yield strength, so the part stretches a little and stays so. For a steel hook in a cool room this is right. For a sheet of lead on a steep roof it is not. It sinks, slower than any clock hand, and after many years it has folds and tears. (Lead is poisonous, for children most of all [@atsdrlead2020]. Nobody touches or scrapes such a sheet.)

::: definition def:tir-creep (Creep) {lean="none: a word for a behaviour"}
**Creep** is the slow, lasting change of shape of a solid under a steady load that lies below its yield strength. Its speed grows steeply with the temperature and with the stress.
:::

How does one see such a thing? In 1951 two researchers hung a load on a single crystal of lead at 28 °C and read its length again and again [@neurath1951]. With 2.75 kg it stretched a little and stood nearly still. With 3.25 kg it crept on by 2.2 millionths of its length each minute. With 3.5 kg it was more than ten times as fast, and it got faster while they watched. At −190 °C a crystal stretched a little after each new load, and then the creep almost died out.

::: figure fig:tir-three-stages-of-creep {fig=m3-13-three-stages-of-creep width=1 interactive=tir-three-stages-of-creep}
Strain against time under one steady load. Slide the temperature. The model has three stages: slower and slower, steady, faster and faster. The printed book shows three temperatures.
:::

A long test often shows three stages. At first the part creeps slower and slower, for the glide of the atoms gets in its own way (Chapter 3). Then comes a long time with a steady speed. In the end holes open between the grains, less metal carries the same load, and all goes faster until it breaks. Who measures only in the middle may think that it will go on like this for ever.

## Hot for whom? {#sec:tir-hot-for-whom}

Is 20 °C hot? For ice yes, for iron no. What counts is how near the solid is to its own melting point. Both temperatures must be in kelvin:
$$ T_\mathrm{h} = \frac{T}{T_\mathrm{m}} . $$ {#eq:tir-homologous}

::: example ex:tir-hot-enough (Six solids on one scale)
*The question.* Which of these is "hot": aluminium at 100 °C, lead at 20 °C, a tungsten wire at 2500 °C, ice at −10 °C, iron at 20 °C, nickel at 750 °C?

*Two of them step by step.* Lead melts at 601 K. A room has 293 K. $T_\mathrm{h} = 293/601 = 0.49$. Iron melts at 1811 K, so in the same room $T_\mathrm{h} = 293/1811 = 0.16$.

*All six.*

| Solid | $T$ (K) | $T_\mathrm{m}$ (K) | $T_\mathrm{h}$ |
|---|---:|---:|---:|
| ice at −10 °C | 263 | 273 | 0.96 |
| tungsten wire at 2500 °C | 2773 | 3695 | 0.75 |
| nickel at 750 °C | 1023 | 1728 | 0.59 |
| lead at 20 °C | 293 | 601 | 0.49 |
| aluminium at 100 °C | 373 | 933 | 0.40 |
| iron at 20 °C | 293 | 1811 | 0.16 |

*Look back.* A roof in winter is hotter for lead than boiling water is for aluminium. As a rule of thumb, metals begin to creep noticeably at about 0.35 of the melting point [@wikipediacreep2026]. Five of the six are above it. (Melting points: [@wikipediameltingpoints2026].)
:::

::: figure fig:tir-how-hot-is-hot {fig=m3-13-how-hot-is-hot width=1}
The same six solids on the scale of @eq:tir-homologous. The warm part of the scale begins at about 0.35 for metals.
:::

So ice creeps, and whole glaciers do. A typical one moves by about a metre each day, partly because it flows and partly because it slides on its bed [@wikipediaglacier2026]. The wire of an old lamp sags between its hooks until two turns touch [@wikipediacreep2026].

*And the windows of old churches?* You may have heard that they are thicker below because the glass has flowed. It did not. Such glass creeps measurably only near 500 °C and above. The old panes were uneven from the start, because of the way they were made [@wikipediacreep2026].

## Atoms on the way round {#sec:tir-atoms-walk}

How can a solid flow without breaking? Some of it is the gliding of Chapter 3, only that heat helps the stuck places over their hill. But there is a second way, and it needs no gliding at all.

Pull at a grain from above and below. At its upper and lower border there is now a little more room than at its sides. An atom that leaves the side and settles at the top makes the grain longer. Each jump goes by chance, as in all diffusion (@def:stw-diffusion-coefficient). But jumps that lengthen the grain win by a hair. Billions of them, over years, are a sag that you can see.

::: figure fig:tir-atoms-walk-round-a-grain {fig=m3-13-atoms-walk-round-a-grain width=1}
A grain that is pulled up and down. Atoms walk from the sides to the ends, most easily along the border.
:::

Two things follow. A border between grains is a fast road, for there the atoms are packed loosely (@def:spo-boundary). So *small grains creep faster*, while in the cold small grains make a metal stronger. And whoever builds for the heat gets rid of the borders, first of all those that lie across the pull.

::: figure fig:tir-blade-without-borders {fig=m3-13-blade-without-borders width=1}
Three blades of a turbine: many grains, long grains, one grain. The pull goes along the blade.
:::

That is why the hottest blades of a jet engine are cast as *one single crystal*, without any border [@wikipediaturbineblade2026]. They turn thousands of times a minute, glow, and must not get longer by the breadth of a few hairs, for the wall is close. The job of this part decides everything: its shape, its metal, and even the number of its grains.

## One number for heat and time {#sec:tir-larson}

A maker promises twenty thousand hours. Nobody can wait more than two years for each new alloy. So one tests hotter and shorter, and computes back. How?

Creep needs jumps over a hill, and jumps over a hill follow @law:fas-arrhenius. If the time to break goes like $t = t_0\,\mathrm{e}^{E_\mathrm{a}/RT}$, then
$$ T\,(\log_{10} t - \log_{10} t_0) = \text{constant for one stress.} $$
In the 1950s Larson and Miller worked on the blades of turbines. For metals the number $-\log_{10} t_0$ is typically 20 to 22, with $t$ in hours [@wikipedialarsonmiller2026]. Take 20:
$$ P = T\,(\log_{10} t + 20) . $$ {#eq:tir-larson}
For one stress $P$ is a fixed number, whether it is reached hot and fast or cooler and slowly.

::: example ex:tir-ten-years (From six weeks to ten years)
*The question.* A bar that we made up bears its stress for 1000 hours at 800 K. How hot may it be if it has to last ten years?

*The number.* $P = 800\,(3 + 20) = 18{,}400$.

*Ten years* are 87,600 hours, and $\log_{10} 87{,}600 = 4.94$. So $T = 18{,}400/24.94 = \qty{738}{K}$.

*And at 850 K?* $\log_{10} t = 18{,}400/850 - 20 = 1.65$. The bar breaks after 44 hours.

*Look back.* 62 K cooler, and the life is 88 times as long. 50 K hotter, and of six weeks not even two days remain. A furnace that runs "only a little hotter this winter" pays with years.
:::

Is the 20 a law of nature? Look at real bars. The figure shows 23 bars of a nickel alloy at three temperatures [@manson1959].

::: figure fig:tir-one-number-for-heat-and-time {fig=m3-13-one-number-for-heat-and-time width=1}
Nimonic 80A, a nickel alloy. Left: stress against the time to break, at three temperatures. Right: the same 23 bars against the number of @eq:tir-larson. Measured [@manson1959].
:::

Three curves become nearly one. Nearly: with 20 the points still scatter about a common line by 1.05 units of the old table, and with 15 only by 0.41. So the constant belongs to the alloy and has to be found from tests at several temperatures. The rule is a good servant between the measured points. It is a bad one far outside, because at another temperature another way of creeping may take over. The next section shows the same trap with a plastic.

::: figure fig:tir-check-lead-on-a-roof {fig=m3-13-check-lead-on-a-roof width=1}
For check question 1. Four sheets on four roofs. All have the same size.
:::

::: check chk:tir-slowly
1. Put the sheets of @fig:tir-check-lead-on-a-roof in order of $T_\mathrm{h}$. Which one would you nail at more places, and what does the slope of the roof do?
2. A plastic clip holds a cable on a warm wall and is loose after some years. Nobody pulled at it. What happened?
3. A blade lasted 1000 hours at 1100 K. Somebody says: "At 1050 K it lasts a bit longer." Compute with @eq:tir-larson how much longer.
:::
