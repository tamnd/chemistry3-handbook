---
title: Three Tools, Three Sizes
---

A small bottle in a laboratory holds grains of gold in water, all of nearly one size. It is a standard, sold so that people can test their instruments. A paper of 2012 lists what different tools say about two of these liquids [@wohlleben2012]. Which size would you write on the label?

| Tool | What it looks at | Small gold | Larger gold |
| --- | --- | --- | --- |
| needle that feels heights (AFM) | single grains on a plate | 8.5 nm | 24.9 nm |
| electron microscope, through the grain (TEM) | pictures of single grains | 8.9 nm | 27.6 nm |
| X-rays at small angles (SAXS) | the metal, all grains at once | 9.1 nm | 24.9 nm |
| electron microscope, from above (SEM) | pictures of single grains | 9.9 nm | 26.9 nm |
| flight of charged grains through air (DMA) | the drag in air | 11.3 nm | 28.4 nm |
| flicker of light at 173° (DLS) | the dance in water | 13.5 nm | 28.6 nm |
| flicker of light at 90° (DLS) | the dance in water | | 26.5 nm |

For the small gold the numbers go from 8.5 to 13.5 nm. For the larger gold the same tool, the flicker, gives two sizes at two angles. Is somebody wrong? Not even that. The tools answer different questions.

## Three means of one mixture {#sec:stl-three-means}

Two things make the difference. The first you know: a needle feels the metal, and the dance feels the metal with its coat and the water that goes along. The second is about the crowd. No powder has grains of only one size.

::: definition def:stl-polydispersity (Polydispersity) {lean="none: a definition"}
**Polydispersity** says how unequal the sizes in a crowd are. One gives it as the standard deviation of the diameters divided by their mean. Up to about 0.1 one speaks of grains "of one size".
:::

Now take a mean. A person who counts grains in a picture gives each grain one vote. A person who weighs gives each grain as many votes as it has mass, so $d^3$. The light gives it $d^6$ votes. In one row:
$$ d_n = \frac{\sum N d}{\sum N} , \qquad d_m = \frac{\sum N d^4}{\sum N d^3} , \qquad d_I = \frac{\sum N d^6}{\sum N d^5} . $$ {#eq:stl-means}

Here $N$ is the number of grains with the size $d$. The last mean has a fifth power below, because the flicker averages $D$, and $D$ goes with $1/d$.

::: example ex:stl-means (One grain in a thousand)
A liquid holds 1000 grains of 20 nm for each grain of 200 nm. What do the three tools say?

*By number.* $(1000 \times 20 + 200)/1001 = 20.2$ nm.

*By mass.* The one large grain has the volume of 1000 small ones, so both kinds weigh the same. The mean is $(20 + 200)/2 = 110$ nm.

*By light.* The large one sends $10^6$ times as much light as a small one, and 1000 times as much as all small ones together. The mean is 198 nm.

*Look back.* 20, 110 and 198 nm, and nobody made a mistake. A data sheet that says "size: 198 nm (DLS)" is true, and 999 of 1000 grains are ten times smaller. The number of the tool is a mean, and the word behind it says of what.
:::

::: figure fig:stl-three-means {fig=p8-10-three-means width=1}
The mixture of the example. The upper row counts grains, the middle row weighs them, and the lower row asks how much light they send. The mark shows the mean of each. Computed.
:::

## The tyranny of the large {#sec:stl-tyranny}

The sixth power has two bitter sides. A few large pieces hide all the small ones. And a small second kind can hide beside a slightly larger one, so that nobody ever hears of it.

::: figure fig:stl-few-large {fig=p8-10-a-few-large-ones width=1}
What the flicker says about grains of 20 nm when a small share of the mass is in lumps that are ten times as wide. One percent is enough for a result that is five times too large. Computed.
:::

One percent of the mass in lumps of 200 nm turns the 20 nm into 110 nm. So people who measure in this way work with clean glass and filter their water, and they are afraid of dust. It also helps to look at the liquid at a large angle, because large pieces send most of their light nearly straight on.

The author of the table tested the second side too. He mixed grains of latex of two sizes. When the second size had 5 percent of the mass, the flicker did not show it, with one exception. A centrifuge, which lets the grains run one after the other, found the shares to about one percent [@wohlleben2012].

The rule for a data sheet has three questions. *Which tool? Which mean? How broad is the crowd?* If one of the answers is missing, "the size" is half a number.

## Grains in air {#sec:stl-grains-in-air}

The laws of this chapter hold in a gas as well. Air is fifty times less viscous than water, and it lifts nothing. So everything falls faster, and everything dances more.

But the smallest grains need one more idea. To a large ball the air is a smooth stuff. To a ball of 0.1 µm it is a crowd of molecules with much empty space, because a molecule of air flies 67 nm before it hits another one. Such a ball slips through. The drag is divided by
$$ C = 1 + K\left(\qty{1.165}{} + \qty{0.483}{}\,\mathrm{e}^{-\qty{0.997}{}/K}\right) , \qquad K = \frac{2\ell}{d} , $$ {#eq:stl-slip}
with $\ell = 67.3$ nm for air in a room. The numbers were measured with balls of latex [@kim2005slip].

::: example ex:stl-air (From the ceiling to the floor)
The air in a closed room stands still. A ball with the density of water begins 2 m over the floor. How long does it stay in the air when it is 10, 2.5 or 1 µm wide? The viscosity is $1.83\times10^{-5}$ Pa s.

*For 1 µm.* $K = 0.135$, and $C = 1.16$. So
$$ u = \qty{1.16}{} \times \frac{1000 \times \qty{9.81}{} \times (\qty{1.0}{}\times10^{-6})^2}{18 \times \qty{1.83}{}\times10^{-5}} = \qty{3.4}{}\times10^{-5}\ \mathrm{m/s} , $$
and $2.0/(3.4\times10^{-5}) = 5.8\times10^{4}$ s, about 16 h.

*For the others.* 2.5 µm needs 2.8 h and 10 µm needs 11 min.

*Look back.* No room is as still as this one. A person who walks through it moves the air by many centimetres in a second, a thousand times faster than such a grain falls. So a grain of 1 µm goes where the air goes, and what takes it out of a room is an open window or a wall. That is why people who care about dust speak of fresh air and not of waiting.
:::

::: figure fig:stl-in-air {fig=p8-10-grains-in-air width=1}
The time for 2 m of still air against the size, for balls with the density of water. The thin line leaves the slip out. A model of still air, and no real room. Computed.
:::

What dust does to people, and how one measures it at a workplace, is the matter of E5 and not of this book.

::: check chk:stl-tools (Check yourself)
1. A liquid has equal *masses* of grains of 10 nm and of 100 nm. How many small ones come on one large one? What is the mean by number?
2. A data sheet says "mean size 40 nm". Which three questions do you ask?
3. For the larger gold all tools agree to about 15 percent, and for the small one they do not. Give one reason why a coat or a layer of water makes this difference.
4. A drop of fog of 10 µm and a drop of 1 µm start at the ceiling. How many times longer does the smaller one need? Why is it a little less than 100?
:::
