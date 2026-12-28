---
title: Fourteen brothers
---

A detective with one witness has a story. With fourteen witnesses who all saw the same thing from places a little apart, he has a proof or a contradiction. Which elements are such witnesses?

## Almost the same {#sec:ppm-almost-the-same}

In the long row below barium stand the elements from lanthanum, number 57, to lutetium, number 71. In a rock nearly all of them have three charges. The only thing that changes along the row is the size: the ion shrinks at each step, from 116 pm to 97.7 (eight neighbours). Volume I8 tells why. The whole way is 16 percent, and one step is little more than one percent.

::: figure fig:ppm-fourteen-shrinking-ions {fig=e4-05-fourteen-shrinking-ions width=1}
The radius of the ions with three charges and eight neighbours. Promethium, number 61, is left out: it has no lasting isotope, and no rock has a supply of it. Data from [@shannonpymatgen2023].
:::

They are called *rare earths*, and both words mislead. "Earth" is an old word for an oxide that dissolves in acid and does not burn any further. "Rare" is wrong as well.

::: misconception mis:ppm-rare-earths-are-rare (Rare earths are rare)
*"The name says it: there is hardly any of them."* The crust has 60 ppm of cerium and 55 of copper. Even thulium, one of the rarest of the row, has 0.48 ppm, seven times as much as silver and a hundred times as much as gold. All fourteen together have 151 ppm, by the table of @sec:ppm-almost-the-same. What *is* rare is a place where they lie together in a heap. They build few minerals of their own and spread thin as guests in the minerals of others [@wikipediarareearth2026].
:::

| | La | Ce | Pr | Nd | Sm | Eu | Gd |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Crust, ppm | 30 | 60 | 8.2 | 28 | 6.0 | 1.2 | 5.4 |
| Chondrite, ppm | 0.248 | 0.633 | 0.0957 | 0.482 | 0.156 | 0.0601 | 0.211 |
| | **Tb** | **Dy** | **Ho** | **Er** | **Tm** | **Yb** | **Lu** |
| Crust, ppm | 0.9 | 3.0 | 1.2 | 2.8 | 0.48 | 3.0 | 0.50 |
| Chondrite, ppm | 0.0385 | 0.259 | 0.0568 | 0.167 | 0.0263 | 0.170 | 0.0255 |

Table: The fourteen lasting rare earths in the crust, after Taylor 1964 from [@parker1967], and in the chondrite [@lodders2025].

## From a saw to a line {#sec:ppm-saw-to-line}

Look at the crust: 30, 60, 8.2, 28. The numbers jump up and down. An element with an even number has more than its two odd neighbours. This has nothing to do with the crust. The chondrite jumps in the same way, and so does the Sun. Even numbers of protons make nuclei that hold together better, and the stars made more of them. Two chemists saw the rule early, Oddo in 1914 and Harkins in 1917 [@wikipediaoddoharkins2026].

For our question the jumps are noise. They were there before the Earth was. So we divide them away: each content of the rock by the content of the *same* element in the chondrite.

::: figure fig:ppm-sawtooth-and-line {fig=e4-05-sawtooth-and-line width=1}
Eight rare earths of our basalt 558-29-1, before and after. On the left, in ppm, it is a saw. On the right each one is divided by the chondrite, and a line comes out. Data from [@hertogen1985; @lodders2025].
:::

::: definition def:ppm-rare-earth-pattern (Rare-earth pattern) {concept=rare-earth-pattern lean="none: a definition, with nothing to prove"}
A **rare-earth pattern** is a plot of the rare earths of a rock, each divided by its content in the chondrite, in the order of their numbers. The upright axis goes in powers of ten. The *slope* of a pattern is the ratio of a light one to a heavy one, both over the chondrite, for example $(\mathrm{Ce/Yb})_\mathrm{N}$. The index N stands for "divided by the chondrite".
:::

A pattern has a gift that a table has not. Neighbours in it have nearly the same size and the same charge, so nature treats them nearly alike. A true pattern is smooth. If one point stands far from its two neighbours, there are three possibilities: the measurement is bad, the element has another charge, or you have made a mistake. The next section is about the second one.

::: figure fig:ppm-three-patterns {fig=e4-05-three-patterns width=1}
Three patterns. The crust falls steeply from left to right, basalt 558-29-1 falls gently, and basalt 556-2-1 rises. Data from [@parker1967; @hertogen1985; @lodders2025].
:::

Three rocks, three slopes. For the crust $(\mathrm{Ce/Yb})_\mathrm{N}$ is $94.8/17.6 = 5.4$. For 558-29-1 it is 2.5, and for 556-2-1 it is 0.61. We already understand the middle one. A small melted share takes the light ones more gladly than the heavy ones, and so the melt slopes down to the right (@ex:ppm-seven-percent). The crust is, for a large part, what such steps have brought to the top. The third one, which rises, is a riddle for @sec:ppm-one-that-fits.

And the crust has a point that sits low. Dysprosium has 11.6, and its neighbours have 23 and 21. No chemistry of dysprosium explains this. The table is from 1964, and the crust was put together from many rocks and many hands. A pattern finds such a number at once. In a table of ppm you would not have seen it.

## What garnet does {#sec:ppm-garnet}

In the table of @sec:ppm-one-mineral two numbers were larger than all others: garnet takes ytterbium 11.5 times as gladly as the melt, and lutetium 11.9 times. For cerium it has 0.028. No other mineral of the mantle sorts the brothers so sharply. Its seats with eight neighbours are a little small for a light rare earth, and they fit the heavy ones.

Garnet stands in mantle rock only where the pressure is high. In a rock with aluminium, plagioclase holds it at small depth, then spinel, and below some 60 kilometres garnet [@wikipediaperidotite2026]. So a trace can say from which depth a melt came, if garnet stayed behind.

::: example ex:ppm-garnet (A few percent of garnet)
*Question.* We put 4 percent of garnet into our mantle rock and scale the other three down. Seven percent melts. What changes for cerium, and what for ytterbium?

*Work.* The new coefficients are
$$ D_\mathrm{Ce} = \qty{0.96}{}\times\qty{0.0212}{} + \qty{0.04}{}\times\qty{0.028}{} = \qty{0.021}{} , $$
$$ D_\mathrm{Yb} = \qty{0.96}{}\times\qty{0.1272}{} + \qty{0.04}{}\times\qty{11.5}{} = \qty{0.582}{} . $$
With @eq:ppm-batch and 2.7 at the start the melt has 30.0 of cerium and 4.4 of ytterbium.

*Check.* Without garnet it was 30.1 and 14.3. The cerium has not noticed anything, and this is right, because its $D$ hardly moved.

*What it means.* The slope $(\mathrm{Ce/Yb})_\mathrm{N}$ rises from 2.1 to 6.8. Four percent of one mineral triple it.
:::

::: figure fig:ppm-garnet-holds-the-small-ones {fig=e4-05-garnet-holds-the-small-ones width=1 interactive=garnet-holds-the-small-ones}
The melt at 7 percent, from a mantle rock without garnet and with 4 percent. The left end of the pattern stays, and the right end sinks. Computed with @eq:ppm-bulk and @eq:ppm-batch.
:::

Now turn it round. If you find a basalt with a steep right end, it may come from a rock in which garnet stayed behind, and so from a depth of more than 60 kilometres or so. Is there another way to a steep pattern? Yes. A rock that was steep before it melted gives a steep melt, too. So the pattern says "garnet, or a steep start". To choose, you need another witness.

Our basalt 558-29-1 has 14.4 of ytterbium. With 4 percent of garnet the model gives 4.4, far too low. So *in this model* no garnet stayed in its rock, or only a trace of it.

::: figure fig:ppm-check-slope {fig=e4-05-check-slope-of-a-pattern width=1}
Three invented patterns. One is a melt from a small share without garnet, one is a melt with garnet left behind, and one is the crystals that a melt has left. Which is which?
:::

::: check chk:ppm-fourteen-brothers
1. Give the names to the three patterns of @fig:ppm-check-slope, and say for each what you looked at.
2. A rock has 1.0 ppm of samarium and 0.5 ppm of europium. In ppm there is twice as much samarium. How is it over the chondrite?
3. Why do we not divide the rock by the crust instead of the chondrite? Would the pattern be wrong?
4. Lutetium of 558-29-1 is measured as 0.42 ppm with an uncertainty of 0.07. How far can its point move in the pattern?
:::
