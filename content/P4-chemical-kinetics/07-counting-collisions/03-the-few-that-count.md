---
title: The few that count
---

Two molecules of a gas run at each other at hundreds of metres per second, and nothing happens. They bounce off and fly on. This is the fate of nearly every meeting. What is different in the few that count?

Many people answer "they hit the right place". You will see in the next section that the place does matter. But first look at the large effect. It is so large that everything else looks small beside it.

## What a meeting must have {#sec:hit-threshold}

To make a new bond, the two clouds of electrons have to be pressed into each other. This costs energy, and the energy has to come from the motion. So there is a *threshold* $E_0$: with less than this, the partners slow down, stop, and are pushed apart again.

But which energy counts? Think of two balls on a table. If one runs straight at the middle of the other, all of the motion goes into the push. If it runs far at the side, the two only touch each other lightly, and each flies on nearly as before. It is the same speed and the same energy, and a different meeting.

::: figure fig:hit-side {fig=p4-07-head-on-and-side width=1}
Three meetings with the same speed. The distance $b$ says how far the way goes past the centre. In a full hit all of the energy lies along the line of the centres. At $b = 0.5\,d$ it is 75 percent, and at $b = 0.9\,d$ it is 19 percent.
:::

What counts is the energy *along the line of the two centres*, at the moment when they touch. Call the energy of the relative motion $\varepsilon = \tfrac12 m_\mathrm{r}v^2$, and let $b$ be the distance by which the flying ball would miss the centre of the other one. From the drawing, the part of the velocity along the line is $v\sqrt{1 - b^2/d^2}$. Energies go with the square, so
$$ \varepsilon_\text{line} = \varepsilon\left(1 - \frac{b^2}{d^2}\right). $$ {#eq:hit-line-energy}

::: figure fig:hit-aim {fig=p4-07-aim-and-energy width=1 interactive=aim-and-energy}
Choose the energy of the meeting and how far it goes to the side. The threshold is 50 kJ/mol. With 100 kJ/mol you may miss the centre by 0.7 of the diameter. With 45 no aim helps you.
:::

Move the energy to 55 kJ/mol, and you see something. Only a small spot in the middle of the disc is good. So the cross section for a *reaction* is not $\pi d^2$. It is the area of this spot, and it grows with the energy.

::: figure fig:hit-growing {fig=p4-07-cross-section-that-grows width=0.85}
The part of the disc that is good for a reaction, against the energy of the meeting. Below the threshold it is zero. At twice the threshold it is one half. Only a meeting with a very large energy may touch at the edge.
:::

How many meetings have enough along the line? Here is the curve.

::: figure fig:hit-few {fig=p4-07-the-few-that-count width=0.85}
How the energy along the line is spread over all meetings of two gases at 25 °C, with the energies given per mole of meetings. The mean is $RT$, 2.5 kJ/mol. Even a threshold of only 12 kJ/mol leaves less than one meeting in a hundred. At 50 the curve is still there, but no ink is thin enough to draw it.
:::

It is the simplest curve that there is, an exponential. The most common meeting is a weak one, and each further $RT$ along the line is rarer by the same factor $\mathrm{e}$. So the share above $E_0$ is $\mathrm{e}^{-E_0/RT}$. This is the exponential of Arrhenius, and now it has a picture. The next part shows where it comes from.

## The derivation {#sec:hit-line}

::: law law:hit-line-of-centres (The line of centres) {lean="none: a law of a model; it is derived below from hard balls and the distribution of speeds"}
Two gases are made of hard balls, and the speeds are those of a gas in balance. A meeting is a reaction if the energy along the line of the centres is at least $E_0$. Then
$$ k = \sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}. $$ {#eq:hit-line-of-centres}
:::

::: derivation der:hit-line-of-centres (Why the share is one clean exponential) {lean="none: an integral over the distribution of energies of the pairs that meet"}
*First, the good spot.* A meeting with the energy $\varepsilon$ is good if $\varepsilon(1 - b^2/d^2) \geq \varepsilon_0$. Solve for $b$: it must be smaller than $d\sqrt{1 - \varepsilon_0/\varepsilon}$. The area of this disc is
$$ \sigma_\text{good}(\varepsilon) = \pi d^2\left(1 - \frac{\varepsilon_0}{\varepsilon}\right) \quad\text{for } \varepsilon > \varepsilon_0, $$ {#eq:hit-growing}
and it is zero below.

*Second, the energies of the pairs that meet.* Write $y = \varepsilon/(k_\mathrm{B}T)$. In the curve of Maxwell, the share of pairs with the energy $y$ goes as $\sqrt{y}\,\mathrm{e}^{-y}\,\mathrm{d}y$. But fast pairs sweep a longer tube, so they meet more often, in proportion to their speed, and this is again $\sqrt y$. So among the *meetings* the share is
$$ y\,\mathrm{e}^{-y}\,\mathrm{d}y. $$
Its sum over all $y$ is 1.

*Third, the sum.* Multiply each energy with the good part of the disc, and add, from $y_0 = \varepsilon_0/(k_\mathrm{B}T)$ on:
$$ \int_{y_0}^{\infty}\left(1 - \frac{y_0}{y}\right)y\,\mathrm{e}^{-y}\,\mathrm{d}y = \int_{y_0}^{\infty}(y - y_0)\,\mathrm{e}^{-y}\,\mathrm{d}y = \mathrm{e}^{-y_0}. $$

*Fourth, moles.* $\varepsilon_0/(k_\mathrm{B}T)$ is the same number as $E_0/(RT)$. All meetings give $\sigma\bar v_\mathrm{r}N_\mathrm{A}$ (@eq:hit-k-all), and the good ones are the share $\mathrm{e}^{-E_0/RT}$ of them.
:::

::: figure fig:hit-four-lines {fig=p4-07-from-section-to-exponential width=1}
The derivation as a picture. The spread of the energies is multiplied with the good part of the disc, and the area that is left is the share $\mathrm{e}^{-E_0/RT}$. The threshold is drawn at 2 $RT$, so that you can see something.
:::

Why was it worth the work? Because the lazy answer is wrong. "The share of the meetings with an energy above $E_0$" is not $\mathrm{e}^{-E_0/RT}$. It is $(1 + E_0/RT)\,\mathrm{e}^{-E_0/RT}$, and at 50 kJ/mol this is 21 times larger. Most of these meetings have enough energy and still fail, because they carry too much of it past the side. "Fast enough" is not enough.

::: example ex:hit-share (How rare is rare?)
How large is the share $\mathrm{e}^{-E_0/RT}$ for thresholds of 20, 50, 80 and 100 kJ/mol, at 25 and at 35 °C? And how long does a molecule live, if it has $7.1 \times 10^9$ meetings per second and only this share counts?

| $E_0$, kJ/mol | Share at 25 °C | Share at 35 °C | Factor | Life at 25 °C |
| --- | --- | --- | --- | --- |
| 20 | $3.1 \times 10^{-4}$ | $4.1 \times 10^{-4}$ | 1.3 | 0.45 µs |
| 50 | $1.7 \times 10^{-9}$ | $3.3 \times 10^{-9}$ | 1.9 | 0.08 s |
| 80 | $9.7 \times 10^{-15}$ | $2.7 \times 10^{-14}$ | 2.8 | 4 hours |
| 100 | $3.0 \times 10^{-18}$ | $1.1 \times 10^{-17}$ | 3.7 | 1.5 years |

The threshold grows by a factor of five, and the life goes from half a microsecond to more than a year. No other number in this chapter has such power. And in the column "Factor" you see the rule of the ten degrees again (P2, Chapter 6), now with a reason.
:::

::: figure fig:hit-ladder {fig=p4-07-share-ladder width=0.85}
The share of good meetings against the threshold at 25 °C, on powers of ten. Each 5.7 kJ/mol costs a factor of ten.
:::

::: figure fig:hit-tail {fig=p4-07-tail-at-two-temperatures width=0.85}
The energy along the line, per mole of meetings, at 25 and at 35 °C. In the large picture the two curves are nearly one. The small window shows the tail near 50 kJ/mol, made 200 million times taller, and there the warm curve is twice as high.
:::

## Half an RT {#sec:hit-half}

The model has a threshold $E_0$. An experiment gives a slope $E_\mathrm{a}$. Are they the same? Not exactly, because the speed $\bar v_\mathrm{r}$ grows with the temperature too.

::: derivation der:hit-slope-of-the-model (The slope of the model) {lean="none: the derivative of a logarithm"}
The measured slope is $E_\mathrm{a} = RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T}$. In @eq:hit-line-of-centres the speed goes with $\sqrt T$, so $\ln k = \text{constant} + \tfrac12\ln T - \frac{E_0}{RT}$. The derivative is $\frac{1}{2T} + \frac{E_0}{RT^2}$, and
$$ E_\mathrm{a} = E_0 + \tfrac12 RT. $$ {#eq:hit-half-rt}
Put this back into the law of Arrhenius, $k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$. The half $RT$ gives a factor $\mathrm{e}^{-1/2}$, and $A$ has to take it back:
$$ A = \sqrt{\mathrm{e}}\;\sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}. $$ {#eq:hit-factor}
:::

At 25 °C the half $RT$ is 1.2 kJ/mol, and $\sqrt{\mathrm{e}}$ is 1.65. Both are small against the errors of most measurements. For a threshold of 50 kJ/mol you may forget the difference. For the gases of the air, with 5 to 20 kJ/mol, you should not.

::: figure fig:hit-half-rt {fig=p4-07-half-rt width=0.85}
What the slope says about the threshold in this model. The slope is larger by half an $RT$, and this grows with the temperature: 1.2 kJ/mol in a room, and 4.2 at 1000 K.
:::

You can also see it from the side of the molecules. The good meetings have, in the mean, the energy $E_0 + 2RT$, and any pair of molecules in the gas has $\tfrac32RT$. The difference of the two means is $E_0 + \tfrac12RT$. This is the meaning of a slope: how much more energy the partners that react have than the others.

::: check chk:the-few-that-count
1. Two molecules meet with 80 kJ/mol. The threshold is 60. How far may the way go past the centre, in parts of $d$?
2. A mixture of gases is pressed into half of its volume at one temperature. What happens to the share of good meetings?
3. Why is "the share of the molecules that are faster than some speed" not what this section computes? Name two differences.
4. Read from @fig:hit-check-share: which threshold belongs to a share of one in a million?
:::

::: figure fig:hit-check-share {fig=p4-07-check-share width=0.85}
For the check question 4. The ladder without its rungs. Only two points are marked.
:::

Now you have a full formula: a size, a speed and a threshold. Nothing in it is fitted. It is time to hold it against a measurement.
