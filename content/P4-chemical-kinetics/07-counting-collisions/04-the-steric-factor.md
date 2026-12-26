---
title: The steric factor
---

Two gases of the air are a good test, because many groups have measured them for decades. Nitrogen monoxide meets ozone, and they become nitrogen dioxide and oxygen, $\ce{NO + O3 -> NO2 + O2}$. The evaluation of 2004 gives $k = 1.8 \times 10^{-14}\ \mathrm{cm^3}$ per molecule and second at 25 °C and a slope of 10.9 kJ/mol [@atkinson2004, page 1574]. What do the balls say?

## A number for the gap {#sec:hit-gap}

::: example ex:hit-factors-of-the-air (Nitrogen monoxide and ozone)
The masses are 30.0 and 48.0 g/mol, and we take one cross section of 0.35 nm² for all small gases of the air. It lies between hydrogen and nitrogen. Compute the constant of the model at 25 °C.

The reduced mass is $\frac{30.0 \times 48.0}{78.0} = 18.5$ g/mol, so @eq:hit-relative-speed gives $\bar v_\mathrm{r} = 585$ m/s. All meetings together give
$$ \sigma\bar v_\mathrm{r} = \qty{0.35}{} \times 10^{-14}\ \mathrm{cm^2} \times \qty{5.85}{} \times 10^{4}\ \mathrm{cm/s} = \qty{2.0}{} \times 10^{-10}\ \mathrm{cm^3\,s^{-1}} $$
for each pair. The threshold is $10.9 - 1.2 = 9.7$ kJ/mol, and the share is $\mathrm{e}^{-9.7/2.48} = 0.020$. So the model says $4.2 \times 10^{-12}\ \mathrm{cm^3}$ per molecule and second.

Measured are $1.8 \times 10^{-14}$. The model is too fast, by a factor of 230.
:::

The energy is not the reason, because we took the *measured* slope. The size is not the reason either: nobody can make a molecule 15 times narrower. So of all meetings with enough energy along the line, only one in 230 does the work. The others lack something that balls do not have.

::: definition def:hit-steric-factor (The steric factor) {lean="none: a definition of a ratio of a measured and a computed constant"}
The **steric factor** $P$ is the measured rate constant divided by the constant of the line of centres, with the threshold taken from the measured slope:
$$ P = \frac{k}{\sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}} = \frac{A}{\sqrt{\mathrm{e}}\;\sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}}. $$ {#eq:hit-steric-factor}
:::

For nitrogen monoxide and ozone $P = 0.0041$. Many books leave out the $\sqrt{\mathrm{e}}$, and then their $P$ is larger by 1.65. Look which one a table uses before you compare.

*Steric* means "in space". The name says how people first read this number: as the share of the meetings that come from the right side. Look at the two partners. The new molecule is $\ce{O-N-O}$, with the nitrogen in the middle. So the NO must arrive with its *nitrogen* side, and not with its oxygen. In ozone one of the two end atoms has to go, and not the one in the middle.

::: figure fig:hit-right-side {fig=p4-07-right-side-first width=1}
Six meetings of nitrogen monoxide with ozone. Only the first one can lead to the new molecule at once: the nitrogen side comes to an end atom of ozone. A drawing, and the sizes are not exact.
:::

::: figure fig:hit-turn {fig=p4-07-turn-the-partner width=1 interactive=turn-the-partner}
Turn and tilt the ozone, and look along the way of the NO. From how many directions does the nitrogen see an end atom of ozone with nothing in between?
:::

But now be careful. Take the number from the picture. The right end of the NO comes first in about one half of the meetings. We turned a model of ozone into 400,000 directions at random, and in three of four an end atom was touched first. That gives 0.4, and measured is 0.004. So the picture explains a part of $P$, and not all of it. The two partners also have to turn, to bend and to give electrons to each other in the short time of a meeting. The steric factor collects *everything* that hard balls do not know. It is a repair factor with a nice name.

## Seven pairs {#sec:hit-seven}

Is a factor of 0.004 normal? Here are seven pairs from the same evaluation. In the lab of this chapter you compute them yourself.

::: figure fig:hit-bars {fig=p4-07-steric-factor-bars width=1}
From all meetings to the measured constant, for seven pairs of gases. The first part of each bar is what the energy costs, in powers of ten, and the second part is what the steric factor costs. The cross section is 0.35 nm² for all.
:::

Two things stand out. First, all seven are smaller than 1, and they lie between 0.02 and 0.0005. Second, the two losses are of about the same size here. For three of the seven pairs $P$ costs even more than the energy. Is this against the last section? No. These pairs were chosen because they are fast, with thresholds below 20 kJ/mol. A reaction that you can watch in a beaker for minutes has 50 to 100 kJ/mol. Its energy costs 9 to 18 powers of ten, and the steric factor two or three more. So in most of chemistry the energy sorts first, and the shape sorts after it.

::: figure fig:hit-finder {fig=p4-07-factor-finder width=1 interactive=factor-finder}
Choose a pair and move the cross section. The computed constant grows with the area, and $P$ gets smaller. Can you bring one of them to $P = 1$ with an area that a molecule can have?
:::

How sure is such a number? The cross section was *chosen* and not measured for this pair. It can be wrong by a factor of 1.5 to each side. And the measured $A$ has its own error, a factor of 2 for most pairs, because it sits at the far end of a line that was measured over a short range.

::: figure fig:hit-weak {fig=p4-07-which-number-is-weak width=1}
How the uncertainty of the area and the one of the measured factor go into $P$. For nitrogen monoxide and ozone the number lies between 0.002 and 0.009. It is small beyond doubt, and its second digit means nothing.
:::

## The reaction that seemed to prove it {#sec:hit-hi}

::: figure fig:hit-story {fig=p4-07-story-of-trautz-and-lewis width=1}
Two people had the same idea in the years of the First World War. Max Trautz published in a German journal in 1916, and William Lewis in an English one in 1918. We have seen the titles of both papers and not the papers.
:::

Max Trautz [@trautz1916] and William Lewis [@lewis1918] tied rate constants to the sizes of molecules. A set that everybody could compare with was that of Max Bodenstein from 1899, for $\ce{H2 + I2 -> 2HI}$ [@bodenstein1899].

::: example ex:hit-hydrogen-iodide (Hydrogen and iodine, 1899)
At 700 K the constant of 1899 is 0.032 L/(mol s) in the units of this book, and the slope is 165.5 kJ/mol (Chapter 4 has the tables). Take $\sigma = 0.40\ \mathrm{nm}^2$. How large is $P$?

The reduced mass is 2.00 g/mol, because hydrogen is so light, and $\bar v_\mathrm{r} = 2720$ m/s. All meetings give $6.6 \times 10^{11}$ L/(mol s). Half an $RT$ is 2.9 kJ/mol here, so $E_0 = 162.6$ kJ/mol, and the share is $7.4 \times 10^{-13}$. The model says 0.48 L/(mol s). Then $P = 0.032/0.48 = 0.066$.
:::

What a success! Between all meetings and the measured constant lie thirteen powers of ten, and the model with its one threshold misses by little more than one. The picture is simple too. Two molecules meet, four atoms change partners, and two molecules leave.

But in 1967 John Sullivan reported that this step does not occur [@sullivan1967]. The way goes over single atoms of iodine. The model had given a good number for something that does not happen. Take this with you: a number that fits is a reason to go on looking. It does not show that the picture is right.

::: check chk:the-steric-factor
1. A gas reaction has $P = 0.5$ with $\sigma = 0.35\ \mathrm{nm}^2$. Somebody finds that 0.70 nm² is a better cross section. What is $P$ now?
2. A steric factor of $10^{-3}$ means the loss of three powers of ten. Which increase of the threshold costs as much at 25 °C?
3. Why does $P$ not depend much on the temperature in this model, and the share does?
4. Put the three pairs of @fig:hit-check-steric in order, from the largest steric factor to the smallest, before you look at any number.
:::

::: figure fig:hit-check-steric {fig=p4-07-check-steric width=1}
For the check question 4. Two atoms, an atom and a small molecule, and two molecules that must meet with one place each.
:::

For all these pairs $P$ was below 1, and you could tell a story about sides and angles. Can it be larger than 1? If $P$ were a share, never.
