---
title: How Often Do They Meet?
---

Without a hill each meeting ends in a lump. But how long must a grain wait for a meeting? And with a hill, how much longer?

## Each grain waits for the dance {#sec:dlv-waits-for-the-dance}

In P4 you counted how often two molecules find each other in a liquid (@law:cro-smoluchowski). Marian Smoluchowski made this count in the first place for grains of a colloid [@smoluchowski1918]. Use it here.

Sit on one grain. The others dance around you, and each one that touches you stays. So there are no free grains at your skin, and fresh ones come down the slope from outside. The stream onto a ball that swallows all goes with the diffusion coefficient and with the distance at which it catches. You dance as well, so the coefficients add up to $2D$. The middles stand $2r$ apart at the touch. With $n$ grains in a cubic metre you are hit
$$ 4\pi\cdot 2D\cdot 2r\cdot n = 16\pi D\,r\,n $$ {#eq:dlv-hits}
times in a second.

::: figure fig:dlv-meeting-balls {fig=p8-11-meeting-balls width=1}
The dance brings the partners. One grain in the middle takes in what touches it. Close around it the crowd is thin, and it fills up from outside. Simulated dice.
:::

Now put in $D = k_\mathrm{B}T/(6\pi\eta r)$ from @law:stl-stokes-einstein. The radius goes out! A large grain dances slowly but is easy to hit. A small one is hard to hit but runs about. The two effects cancel to the last factor, and what is left holds for every equal pair in the same liquid.

::: law law:dlv-smoluchowski (Fast clumping) {lean="none: a law of nature; steady streams and equal balls are an ideal"}
Let $n$ equal balls stand in a cubic metre of a still liquid, and let each meeting end in a lump. Then a given ball is hit $Kn$ times in a second, with
$$ K = \frac{8\,k_\mathrm{B}T}{3\,\eta} . $$ {#eq:dlv-k}
If one counts all lumps and single balls as pieces, their number falls as
$$ n(t) = \frac{n_0}{1 + t/t_{1/2}}, \qquad t_{1/2} = \frac{2}{K n_0} . $$ {#eq:dlv-half}
:::

*Why the 2?* When two pieces meet, there is one piece less, and each meeting has two partners. So $\mathrm{d}n/\mathrm{d}t = -\tfrac12Kn^2$. Its solution is $1/n = 1/n_0 + Kt/2$, and this is @eq:dlv-half. Pay attention when you compare books, for some put the 2 into the constant.

But the pieces do not stay equal. That is true, and @eq:dlv-half helps itself with a trick: it takes $K$ as the same for lumps. By the same reason as above this is not bad as long as the lumps are not too different in size.

::: example ex:dlv-meet (Half of them in sixteen seconds)
A cubic metre of water of 25 °C holds $10^{16}$ model grains. How long does it take until half of the pieces are left, if there is no hill?

$$ K = \frac{8\times4.12\times10^{-21}}{3\times8.90\times10^{-4}}\ \mathrm{m^3/s} = 1.23\times10^{-17}\ \mathrm{m^3/s}, \qquad t_{1/2} = \frac{2}{1.23\times10^{-17}\times10^{16}}\ \mathrm{s} = 16\ \mathrm{s} . $$
With $10^{15}$ grains it is 162 s, and with $10^{14}$ grains 27 minutes.

*Is this a thick mud?* No. $10^{16}$ grains of quartz with a radius of 100 nm are 0.11 g in a litre of water. Their middles are about 5 µm apart, 25 times the size of a grain. And yet they find each other within seconds.
:::

Look at the time once more: ten times fewer grains need ten times longer. This is why a thin mud in a clear lake can hang there for weeks, even with enough salt. The grains would stick, but they do not meet.

In a river and in a works the dance gets help. A slow stirring brings large pieces together that dance too little (@def:tap-flocculation).

## A hill is a number of knocks {#sec:dlv-number-of-knocks}

With a hill most meetings end in nothing. The grains come near, turn round and dance away.

::: definition def:dlv-stability-ratio (Stability ratio) {lean="none: a definition"}
The **stability ratio** $W$ is the time that a liquid needs to clump, divided by the time that it would need if every meeting ended in a lump. So $W = 1$ means fast clumping, and the half time of @eq:dlv-half becomes $W\,t_{1/2}$.
:::

This is the number of @ex:dlv-latex. How does it come from the hill? Your first idea may be $W = \mathrm{e}^{V_\mathrm{max}/k_\mathrm{B}T}$. It is too much. A grain that arrives at the hill does not knock once. It dances on the spot and knocks many hundred times before it leaves. For grains that are much larger than the breadth $b$ of the hill,
$$ W \approx \frac{b}{2r}\;\mathrm{e}^{V_\mathrm{max}/k_\mathrm{B}T} . $$ {#eq:dlv-w}
For the model grain the top of the hill counts as about 0.33 nm wide. That makes $b/2r$ about 1/600. We computed the exact sum over all gaps to get these numbers (see the notes).

| Salt in mmol/L | Hill in $k_\mathrm{B}T$ | $W$ | Half time with $10^{16}$ grains in 1 m³ |
| ---: | ---: | ---: | --- |
| 200 | 3.6 | 1.1 | 17 s |
| 150 | 8.3 | 7.6 | 2 minutes |
| 120 | 12 | 230 | 1 hour |
| 100 | 15 | 4100 | 19 hours |
| 50 | 25 | $1.3\times10^8$ | 66 years |

A table with seconds at the top and a human life at the bottom, and only the salt has changed by a factor of four! Now you see why the tubes of @fig:dlv-tubes turn over so suddenly.

Look at the first line as well. A hill of $3.6\,k_\mathrm{B}T$ is still there, and it does not slow the clumping at all. The many knocks eat it up. So for the model grain the corner of an experiment lies near 0.2 mol/L, somewhat before the 0.25 mol/L of @eq:dlv-corner.

::: figure fig:dlv-half-time {fig=p8-11-half-time width=1 interactive=dlv-half-time}
How the number of pieces falls when every meeting counts, and when only one in ten, in a hundred or in a thousand does. $10^{16}$ grains in a cubic metre of water. Computed. On the web page you can choose the ratio and the number of grains.
:::

"Stable" then is a word about time, as with a car or a yoghurt. How long is long enough? For a paint it is a year or two, for a river the way to the sea.

## Loose lumps and dense ones {#sec:dlv-loose-and-dense}

The speed also leaves its mark on the lumps. If every touch holds, a grain that comes from outside is caught by the first arm of the lump that it meets. It never gets inside. So the lump grows arms, and between the arms there is water. If only one touch in a thousand holds, the grain tries many places, and it often finds a corner deep inside.

::: figure fig:dlv-loose-and-tight {fig=p8-11-loose-and-tight-flakes width=1}
Two lumps with the same number of grains. Left: every touch holds. Right: only a few touches hold. Simulated dice, in a flat world.
:::

That matters for the river. A loose lump is mostly water, so it is only a little denser than the water around it. It falls faster than a single grain because it is larger, but far more slowly than a stone of its size. In measurements on river mud the density falls strongly as the flakes grow [@deng2022].

::: check chk:dlv-times (Check yourself)
1. In warm water of 50 °C the viscosity is 0.55 mPa·s. Is the fast clumping faster or slower than at 25 °C?
2. A liquid has $W = 100$ and a half time of 10 minutes. How long would it take without a hill?
3. You thin a paint with nine parts of water. It has no hill any more. By which factor does the half time change?
4. Why does a hill of $2\,k_\mathrm{B}T$ not help a paint?
:::
