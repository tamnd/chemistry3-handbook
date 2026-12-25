---
title: A Small Gap in a Large Light
---

A lamp sends 1,000 photons into a cup, and 998 come out on the other side. Was there something in the cup? You do not know the 1,000. You only see what comes out. Would you have noticed the two?

## What is missing {#sec:glw-missing}

The rule for coloured liquids is an old friend. The absorbance $A$ grows with the concentration (@law:bee-beer-lambert), and the light that comes through is $P = P_0\,10^{-A}$. But a detector does not see an absorbance. It sees light. So ask what the substance has *taken*:
$$ \text{missing share} = \frac{P_0 - P}{P_0} = 1 - 10^{-A}. $$ {#eq:glw-share}

::: example ex:glw-one-thousandth (What a thousandth takes)
Three cups have the absorbances 0.001, 0.01 and 0.1. Which share of the light is missing behind each?

*Think.* We put the numbers into @eq:glw-share.

*Work.* $1 - 10^{-0.001} = 0.0023$. $1 - 10^{-0.01} = 0.0228$. $1 - 10^{-0.1} = 0.206$.

*Look back.* The first cup takes 0.23 % and the second 2.3 %. For ten times the absorbance you get ten times the gap. The third takes 20.6 %, a little less than ten times. The gap cannot go on growing in a straight line, for no cup takes more than all.
:::

Where does the 2.3 come from? For a small $A$, the power $10^{-A} = \mathrm{e}^{-2.303\,A}$ is nearly $1 - 2.303\,A$. So the missing share is nearly $2.303\,A$. @fig:glw-share shows it over four powers of ten. *A small absorbance is a small gap, and the gap is 2.3 times the number on the display.*

::: figure fig:glw-share {fig=a3-05-share-against-absorbance width=1}
The share of the light that is missing, against the absorbance. Both axes go up in tens. The dashed line is $2.303\,A$. Up to about 0.1 nobody could tell the two apart in this picture.
:::

Now to the thousand photons. An absorbance of 0.001 takes two of them (@fig:glw-gap).

::: figure fig:glw-gap {fig=a3-05-gap-in-the-light width=1}
A thousand photons before the cup and 998 behind it, one point for each. Two are missing on the right. Can you find the places?
:::

You found them only because the points stand in rows. Photons do not. They come like rain, and a count of 1,000 scatters by its root, which is 32. *The gap is two, and the noise is 32.* With this lamp you see nothing.

A brighter lamp helps. How bright must it be? We want the gap to be three times as large as the scatter. For $N$ photons the gap is $0.0023\,N$ and the scatter is $\sqrt N$. So $0.0023\,\sqrt N = 3$, and $N = (3/0.0023)^2 = 1.7$ million. This is no problem for a lamp. A milliwatt of this light brings so many photons in far less than a millionth of a second.

So is a small gap easy after all? It would be, if photons were the only thing that trembles. But the lamp itself does not burn evenly. If it is brighter by 0.23 % when the blank is in, you see a gap that nobody has made. And a finger mark on a cell takes more than two photons of a thousand. *Such errors do not go away with more light, for they grow with the light.* This is why nobody trusts the last thousandth of an absorbance.

## A star at noon {#sec:glw-star}

At noon there are as many stars above you as at midnight. Each sends the same light into your eye. You see none, because the sky is bright. The star is a small thing *added* to a large one (@fig:glw-star).

::: figure fig:glw-star {fig=a3-05-star-by-day width=1}
The same star in two skies. It sends the same light in both. By day the sky trembles by more than the star is worth.
:::

The cup with the absorbance 0.001 is a star at noon, only the other way round: a small thing taken from a large one. In both cases the large light brings its own unrest with it.

Night would help. So we need a cup in which the molecule does not take from a large light but adds to a dark. This is what the glow does. Say that a million photons come to the cup. Our quinine takes 2,300 of them. A little more than half of these come back as blue light, in all directions, 1,250 in all. A detector at the side catches perhaps one of a hundred, so it counts about 12.

Twelve! And before there were a million. How can twelve be better? Because beside them there is *nothing*. If the cup has only water in it, the detector counts about zero. Twelve against zero is a clear yes, and 997,700 against a million is a no, as soon as the lamp trembles by a quarter of a percent.

::: figure fig:glw-noise-two-ways {fig=a3-05-noise-of-two-ways width=1}
How far one reading may be wrong, in percent of the amount, for a colour and for a glow. A model: $10^{11}$ photons of a lamp that trembles by 0.05 %; the detector of the glow catches one of a hundred, and the blank glows as much as 0.002 mg/L of quinine. Lower is better.
:::

@fig:glw-noise-two-ways has both ways over many concentrations. On the left, where little substance is, the glow wins by a factor of hundreds. On the right the colour is as good, and it is simpler. Note one more thing: the glow also has an end on the left. No water is dark in full. What gives light in a cup without quinine? We come to this in @sec:glw-blank.

Of course not each molecule helps us. Most substances take light in and give none out. A colour works for all that absorb. A glow works for the few that shine, and this is a gift as well, because the others in the cup stay dark.

::: check chk:glw-gap
1. @fig:glw-check-light has the light behind four cups. The light before each cup is 100. Which cup has the absorbance 0.01, and which has 0.3?
2. A lamp trembles by 0.1 %. You add ten times as many photons. Does the smallest absorbance that you can see get ten times smaller?
3. Somebody says "the glow is more sensitive because it is brighter". What is wrong in the sentence?
:::

::: figure fig:glw-check-light {fig=a3-05-check-missing-light width=0.9}
For the first question. The light behind four cups, in percent of the light before.
:::
