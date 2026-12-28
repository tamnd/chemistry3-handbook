---
title: The missing europium
---

The crust has one brother too few. Its pattern falls smoothly, 38 for samarium, 26 for gadolinium, and between them europium should have about 31. It has 20. Where is the rest?

## One brother with two charges {#sec:ppm-two-charges}

Europium can keep one electron more than the others. Then it is $\ce{Eu^2+}$ and not $\ce{Eu^3+}$. These are two different guests. With eight neighbours $\ce{Eu^3+}$ has a radius of 106.6 pm and sits in the row between its brothers. $\ce{Eu^2+}$ has 125 pm. This is nearly the size of $\ce{Sr^2+}$ with 126 pm, and the charge is the same.

::: figure fig:ppm-europium-two-charges {fig=e4-05-europium-has-two-charges width=1}
Five ions, drawn to one scale. Europium with two charges looks like strontium, and with three charges like samarium and gadolinium. Radii with eight neighbours, data from [@shannonpymatgen2023].
:::

You know which mineral takes strontium. Plagioclase has seats for calcium, and strontium sits there gladly: $D = 1.83$. So plagioclase takes up $\ce{Eu^2+}$ as well, and the brothers with three charges stay outside. In the table of @sec:ppm-one-mineral you see it at once. Samarium has 0.067, gadolinium 0.063, and europium between them 0.34, five times as much. The number is far below 1.83, because in most melts only a part of the europium has two charges. How large this part is depends on the oxygen fugacity (@def:rbd-oxygen-fugacity). Where there is little oxygen, there is more $\ce{Eu^2+}$.

Look at the other minerals in the same table. In olivine, orthopyroxene and diopside europium behaves as its neighbours do. Among the common minerals of a basalt, the plagioclase stands apart in this.

## How deep is the notch? {#sec:ppm-notch}

We need a number for "too little". Compare the measured europium with the value that a smooth line would have. On an axis in powers of ten the middle between two points is the root of their product.

::: definition def:ppm-europium-anomaly (Europium anomaly) {concept=europium-anomaly lean="none: a definition, with nothing to prove"}
The **europium anomaly** is the ratio of europium to the value between its neighbours, all over the chondrite:
$$ \mathrm{Eu/Eu^{*}} = \frac{\mathrm{Eu}_\mathrm{N}}{\sqrt{\mathrm{Sm}_\mathrm{N}\,\mathrm{Gd}_\mathrm{N}}} . $$ {#eq:ppm-anomaly}
Below 1 the pattern has a notch, and above 1 it has a hill. The star marks the value that europium *would* have without its second charge.
:::

For the crust it is $20.0/\sqrt{38.5\times25.6} = 0.64$. A third of the expected europium is missing. For our two basalts it is close to 1, so no notch.

What digs a notch? Not the melting of our mantle rock, because it has no plagioclase. A melt that cools must do it. Crystals of plagioclase grow, take the europium, sink or float away, and leave the melt behind. This is the melting formula in the other direction. Each new crystal takes $D$ times what the melt has at this moment. The melt that is left has
$$ \frac{C}{C_0} = F^{\,D-1} , $$ {#eq:ppm-crystals}
where $F$ is now the share of the melt that is *still liquid*. For $D = 0$ it is $1/F$: the trace collects in less and less melt. For $D = 1$ nothing changes.

::: example ex:ppm-notch (Half of the melt becomes plagioclase)
*Question.* A melt has a flat pattern: Sm, Eu and Gd are all 1. Half of it crystallises, and only plagioclase forms and leaves. How deep is the notch in the melt?

*Work.* With $F = 0.5$ and $D$ = 0.067, 0.34 and 0.063:
$$ \mathrm{Sm}: \qty{0.5}{}^{\qty{-0.933}{}} = \qty{1.91}{} , \qquad \mathrm{Eu}: \qty{0.5}{}^{\qty{-0.66}{}} = \qty{1.58}{} , \qquad \mathrm{Gd}: \qty{0.5}{}^{\qty{-0.937}{}} = \qty{1.91}{} . $$
$$ \mathrm{Eu/Eu^{*}} = \frac{\qty{1.58}{}}{\qty{1.91}{}} = \qty{0.83}{} . $$

*Check.* The crystals that left must have what is missing. Half of the mass, with $2-1.91 = 0.09$ of samarium and $2-1.58 = 0.42$ of europium. Their own ratio is 4.8, a high hill. Notch and hill together give back the flat line.

*What it means.* Europium is still *richer* in the melt than before. It has only become less rich than its brothers. A notch is always a comparison.
:::

::: figure fig:ppm-notch-and-twin {fig=e4-05-a-notch-and-its-twin width=1}
A flat pattern divides. The melt gets a small notch, and the plagioclase that left gets a high hill. Model with half of the melt crystallised, computed with @eq:ppm-crystals.
:::

To get from 1 to 0.64 in this way, four fifths of the melt would have to become plagioclase, and nothing else. This is hard to believe of the whole crust. With more $\ce{Eu^2+}$ the coefficient is larger, and less crystal is enough. It can also happen that the plagioclase never left the source: when a rock *with* plagioclase melts, the feldspar holds the europium back, and the melt has the notch from its birth. In both cases the lost europium must lie in feldspar somewhere below. The notch says *that* feldspar was held back, and not where.

## A hill on the Moon {#sec:ppm-hill-on-the-moon}

The Moon shows two colours to the naked eye, bright highlands and dark plains. Astronauts brought back stones from both.

::: figure fig:ppm-two-moon-rocks {fig=e4-05-two-moon-rocks width=1}
Two rocks of the Moon. The dark basalt of Apollo 11 has a deep notch, and the bright anorthosite 15415 has a hill that is about fifty times as high as its neighbours. Data as compiled in [@anderson1972; @lodders2025].
:::

The bright stone 15415 is an *anorthosite*, a rock of nearly pure plagioclase. It has little of all rare earths, about half of the chondrite or less. But europium has 13.5, and $\mathrm{Eu/Eu^{*}}$ is about 49. The dark basalt of Apollo 11 has 70 to 100 times the chondrite, and europium has 33. Its anomaly is 0.35. A hill here and a notch there: the two fit together like two pieces of a torn sheet.

::: figure fig:ppm-an-ocean-of-melt {fig=e4-05-an-ocean-of-melt width=1}
The story in three steps, as a model. A deep layer of melt cools. Dark crystals sink, and plagioclase is lighter and floats. Later the dark layer melts again and gives basalts with a notch. The picture is drawn and not to scale.
:::

The story that most people tell is this one. The young Moon was covered by an ocean of melt. Olivine and pyroxene grew first and sank. When about four fifths had become solid, plagioclase grew. It is lighter than such a melt, so it floated and built the bright crust. It took the europium along. What sank from the melt that was left had the notch, and when it melted again much later, its basalts had the notch from the beginning [@wikipedialunarmagmaocean2026]. People told this story already in 1970, soon after the first stones had come back.

Is it proved? The two anomalies are often named as evidence for the ocean, and they do say that much plagioclase parted from much melt [@rapp2015]. They do not say that it happened in *one* ocean. Many smaller bodies of melt, one after the other, could leave the same two signs, and some people argue for this. One more warning: our two stones are two stones. They were not once one piece, and the sum of their patterns is not the Moon.

::: figure fig:ppm-check-notch-or-hill {fig=e4-05-check-notch-or-hill width=1}
Three patterns with the europium left out. The words tell what happened to each. Draw the point in: above the line, on it or below it?
:::

::: check chk:ppm-missing-europium
1. Draw the three missing points in @fig:ppm-check-notch-or-hill, and give the reason for each in one line.
2. A melt has $\mathrm{Sm}_\mathrm{N} = 40$, $\mathrm{Eu}_\mathrm{N} = 15$ and $\mathrm{Gd}_\mathrm{N} = 30$. Compute $\mathrm{Eu/Eu^{*}}$.
3. The first text on this page says "about 31". Where does this number come from?
4. A basalt formed where there was so much oxygen that all of its europium had three charges. Then plagioclase left it. What do you expect at europium?
:::
