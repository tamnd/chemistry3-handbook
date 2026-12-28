---
title: Water walks in paper
---

Dip the corner of a paper towel into tea. The brown front runs up while you look at it. After a minute it is slow, and after ten minutes you are not sure if it moves. Nothing has changed in the paper or in the tea. Why does it lose its breath?

## A pull that stays and a way that grows {#sec:wtn-a-way-that-grows}

::: figure fig:wtn-paper-from-near {fig=p8-03-paper-from-near width=1}
Paper from near is a felt of flat fibres. The water walks in the gaps between them, and its way winds. For the first estimate we take straight tubes instead.
:::

Think of the paper as many thin tubes that lie side by side, and let them lie flat, so that no weight counts. At the front the surface is hollow. It pulls with the pressure $2\gamma\cos\theta_\mathrm{c}/r$, and this pull is the same at the start and at the end.

What changes is the way behind the front. All the water in the tube must be dragged along its wall, and it rubs. In a round tube the mean speed is $v = r^2\Delta p/(8\eta L)$ (@eq:vsc-pipe-flow). Here $\eta$ is the viscosity and $L$ is the length that is full. *A fixed pull works against a growing friction.* Twice as far means half as fast.

::: theorem thm:wtn-washburn (Washburn: the way in a narrow tube) {lean="none: it rests on the measured laws of flow in a narrow tube"}
A liquid that wets a narrow tube walks into it by the length $L$ in the time $t$, with
$$ L^2 = \frac{\gamma\,r\cos\theta_\mathrm{c}}{2\eta}\;t. $$ {#eq:wtn-washburn}
The way grows as the square root of the time.
:::

::: proof
The front has the speed $\mathrm{d}L/\mathrm{d}t = \dfrac{r^2}{8\eta L}\cdot\dfrac{2\gamma\cos\theta_\mathrm{c}}{r} = \dfrac{\gamma r\cos\theta_\mathrm{c}}{4\eta L}$. Bring $L$ to the left: $L\,\mathrm{d}L = \dfrac{\gamma r\cos\theta_\mathrm{c}}{4\eta}\,\mathrm{d}t$. The sum of all steps from 0 to $L$ is $\tfrac12L^2$, and on the right it is the same factor times $t$.
:::

The law is from 1921 [@washburn1921], and its use needs no constants at all. *Four times the time gives twice the way. A hundred times the time gives ten times the way.* If you know one point, you know them all.

::: example ex:wtn-paper (Water in straight channels)
A channel has a radius of 2.0 µm, and water at 20 °C wets it completely. How far does the water get in 1, 10 and 60 minutes?

*The factor.* $\gamma r/(2\eta) = 0.0727\times2.0\times10^{-6}/(2\times1.00\times10^{-3}) = \qty{7.3e-5}{m^2/s}$.

*One minute.* $L = \sqrt{7.3\times10^{-5}\times60} = \qty{0.066}{m}$. That is 66 mm.

*Ten minutes and an hour.* $66\times\sqrt{10} = \qty{209}{mm}$ and $66\times\sqrt{60} = \qty{511}{mm}$.

*Look back.* A wider channel is *faster*, for $r$ stands above the line. A narrower one climbs higher in the end. Height and speed ask for opposite tubes.
:::

## Hold it against a real strip {#sec:wtn-a-real-strip}

::: figure fig:wtn-front-in-paper {fig=p8-03-front-in-paper width=1 interactive=wtn-front-in-paper}
The front of water in a strip of filter paper that is 20 mm wide. On the left against the time, on the right against its square root. The points are read from a graph in [@patari2020], and the line is the law of the square root through the point at one minute.
:::

Two researchers hung strips of filter paper with the end in water and wrote down the height of the front [@patari2020]. Here are some of their points for a strip of 20 mm.

| time | 30 s | 1 min | 2 min | 4 min | 8 min | 10 min |
| ------------- | ------- | ------- | ------- | ------- | ------- | ------- |
| height, mm | 25 | 34 | 46 | 63 | 84 | 92 |
| law, from the point at 1 min | 24 | 34 | 48 | 68 | 96 | 107 |

Table: Measured heights and the law of the square root. The heights are read from the picture, to about half a millimetre.

The law gets the main thing right. The front takes minutes for what it did in seconds before. From 1 to 10 minutes the front got 2.7 times as far, and the law says 3.2. But the points stay behind, and more so the later it gets. If you fit a power, it is $t^{0.44}$ and not $t^{0.50}$.

Why? We can name suspects. Water evaporates from the wet strip on its whole length. The strip hangs, so the weight pulls a little. The fibres drink and swell, and this makes the gaps narrower. The authors tried the simple law and a law with evaporation, and neither of the two hit the points. Only a longer computation did better [@patari2020].

And one more number is of interest. Put the first minute into @eq:wtn-washburn and ask for the radius. You get half a micrometre. The gaps that you see between fibres in a microscope are much wider. This is what the winding costs. A real way is longer than it looks, it goes through narrow places and wide ones, and the narrow places set the speed. So the $r$ that you get from a strip is a number for the *strip*. It is good for comparing two papers. It is not the width of any gap.

::: figure fig:wtn-check-second-hour {fig=p8-03-check-second-hour width=0.85}
A strip of another paper. Three points are drawn. Where will the front be after 36 minutes?
:::

::: check chk:water-walks-in-paper
1. In @fig:wtn-check-second-hour the front stands at 30 mm after 4 minutes and at 45 mm after 9 minutes. Where does the law see it after 36 minutes?
2. The strip is cut to half of its width. What does the law say about the front?
3. Warm water at 50 °C has 94 % of the tension and 55 % of the viscosity of water at 20 °C. How much faster is the first centimetre?
4. Why does a chemist who works with thin-layer plates never make them 1 m long?
:::
