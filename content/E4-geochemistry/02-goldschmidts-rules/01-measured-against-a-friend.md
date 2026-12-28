---
title: Measured Against a Friend
---

In the table of Chapter 1 the crust has 37 times less gold than the chondrite, by mass. Does this mean that 36 of 37 atoms of gold are gone? Not yet. Something is wrong with this sum, and a glass of water shows you what.

## A share can fall and nothing has left {#sec:gds-a-share-can-fall}

Stir 10 g of salt and 10 g of sugar into a glass, and fill it up with water to 200 g. The salt has a share of 5 percent. Now pour in another 200 g of water. The share is 2.5 percent. *Has half of the salt left the glass?* No. The rest has grown.

Shares have this weakness everywhere. When one thing is added, all others go down. When one thing leaves, all others go up. If you know only the share of the salt, you cannot tell the one from the other.

But you put two things into the glass. Before the water there was 1 g of salt for each gram of sugar, and after the water there still is. The water did not touch this *ratio*. So take the sugar as a friend, and always ask how much salt there is *for one gram of sugar*. @fig:gds-friend shows both ways to count.

::: figure fig:gds-friend {fig=e4-02-why-a-friend width=1}
Two glasses with the same salt and the same sugar. In the right one there is twice as much. The share of the salt has halved, and the ratio of salt to sugar has not changed.
:::

A good friend has one property: *it stays*. If somebody took sugar out in secret, your ratio would lie to you.

## A friend in the rocks {#sec:gds-a-friend}

The crust and the chondrite are two such glasses. A CI chondrite has up to a fifth of its mass as water, and a lot of carbon and sulfur. The Earth has lost most of these. So all elements that stayed have a larger share now, though nobody brought any of them.

Whom do we take as a friend? It must not run into the metal. It must not fly away, not even from a hot stone. It should be easy to measure. Aluminium does all this. Its oxide is one of the hardest to break up, as you will see in @sec:gds-ladder, and it melts only at a high temperature. Titanium would do as well, and in @exr:gds-another-friend you try it.

::: definition def:gds-enrichment-factor (Enrichment factor) {lean="none: a definition of words, with nothing to prove"}
The **enrichment factor** $\mathcal{F}_i$ of an element $i$ in a rock says how much of it the rock has for each part of aluminium, compared with the CI chondrite:

$$ \mathcal{F}_i = \frac{(w_i/w_\mathrm{Al})_\text{rock}}{(w_i/w_\mathrm{Al})_\text{chondrite}} . $$ {#eq:gds-factor}

It has no unit. A factor of 1 means that the rock has kept the element as well as aluminium. Below 1 the rock has lost some of it, and above 1 it has collected more.
:::

You can also read it as two steps. First divide the share in the rock by the share in the chondrite. Then divide by the same number for aluminium. For the crust this number is $8.23/0.847 = 9.72$. The crust has nearly ten times as much aluminium as the chondrite, and so an element must be ten times richer, too, before we say that it was *kept*.

::: example ex:gds-nickel-lost (How much nickel is gone?)
*The crust has 75 ppm nickel and the chondrite 1.118 percent. How much of the nickel is left?*

Bring both to ppm: 1.118 percent are 11,180 ppm. Then

$$ \mathcal{F}_\mathrm{Ni} = \frac{75/\qty{11180}{}}{\qty{8.23}{}/\qty{0.847}{}} = \frac{\qty{0.00671}{}}{\qty{9.72}{}} = \qty{0.00069}{} . $$

*What does 0.00069 mean?* Turn it over: $1/0.00069 = 1450$. Take a piece of chondrite with 1450 grains of nickel, and take the piece of crust with the same aluminium. It has one grain. The other 1449 are somewhere else.

*Test it.* Without the friend we get $11180/75 = 149$. The loss looks ten times smaller, because the crust is so rich in all that stays with stone. Both numbers are right. They answer different questions, and only the second one asks what the rock has lost.
:::

Now the kitchen table.

::: example ex:gds-ring-and-pan (The ring and the pan)
*How much aluminium is there for one part of gold, in the crust and in the chondrite?*

In the crust there are 82,300 ppm of aluminium and 0.004 ppm of gold:

$$ \frac{\qty{82300}{}}{\qty{0.004}{}} = \qty{2.1e7}{} . $$

In the chondrite it is $8470/0.150 = 5.6 \times 10^4$. So on the way from the chondrite to the crust each part of aluminium has lost most of its gold. The two ratios differ by a factor of 364, and this is $1/\mathcal{F}_\mathrm{Au}$, with $\mathcal{F}_\mathrm{Au} = 0.0027$.

*Test it.* A ring with 4 g of gold needs all the gold of 1000 tonnes of average crust. A pan with 1 kg of aluminium needs 12 kg of it. No miner digs in average rock for gold. Somewhere the Earth must have collected it again, and that is a story for Chapter 12.
:::

## Kept and lost {#sec:gds-kept-and-lost}

We did the same sum for 24 elements. @fig:gds-against-aluminium has them on a scale of powers of ten, for they do not fit on any other.

::: figure fig:gds-against-aluminium {fig=e4-02-against-aluminium width=1 interactive=against-aluminium}
Enrichment factors of the crust against aluminium, computed from the table of Chapter 1. Each line of the grid is ten times the one below. On the web you go on step by step: first the plain ratio, then with aluminium as the friend, then with titanium, then with magnesium.
:::

Look at the lower end, for there is the answer to your prediction. Iron has 0.031, gold 0.0027, nickel 0.00069 and sulfur 0.00052. *The crust has lost most of the sulfur, then nickel, then gold, and iron least.* Most people bet on gold, because gold is rare. But it is a question of *loss*, and gold was rare from the beginning.

This is the most important picture of the chapter, so stay with it for a moment.

- *Above 2:* barium, strontium, rubidium, potassium. The crust has collected them. Uranium is even higher, with 34. How a crust collects is the subject of Chapters 4 and 5.
- *Between 2 and 0.1:* tungsten, titanium, aluminium, lead, sodium, calcium, silicon, oxygen. They have stayed, more or less. Oxygen stands at the lower edge. Its share is nearly the same in both, but the share of aluminium has grown tenfold.
- *Between 0.1 and 0.01:* manganese, copper, silver, iron, magnesium, zinc.
- *Below 0.01:* cobalt, chromium, gold, nickel, sulfur.

The factor says *that* something is missing, and it does not say *where it went*. Two names in the list should worry you already. Why is magnesium there, a metal that holds oxygen so hard? And why chromium? Keep them in mind for the lab (@lab:gds-who-went-where).

## Rare is a place {#sec:gds-rare-is-a-place}

*Is nickel a rare element?* In the crust it has 75 ppm, less than one gram in ten kilograms. In a chondrite it has more than one percent. In the core it has more than five. @fig:gds-rare-here shows the three heaps.

::: figure fig:gds-rare-here {fig=e4-02-rare-here-common-there width=1}
The nickel in 1 kg of three materials: chondrite, core and crust. The three heaps are drawn with the right areas. The value of the core is computed with the balance of Chapter 1.
:::

So "rare" says nothing about nickel. It says something about the place where we stand. This sounds like a small thing, and it is the reason why this chapter exists. If an element were rare by its nature, there would be nothing to explain.

::: check chk:gds-two-rocks
@fig:gds-check-two-rocks gives the analysis of two rocks. One of them has lost nickel, and the other one was only mixed with something.

1. Compute the ratio of nickel to aluminium for the fresh rock and for A and B.
2. Which rock has lost nickel? What happened to the other one?
3. A friend looks only at the nickel and says: "Both have lost the same." What do you answer?

::: figure fig:gds-check-two-rocks {fig=e4-02-check-two-rocks-one-factor width=1}
Three invented rocks, for the check.
:::
:::

You can now tell a true loss from a share that was thinned, and you can say what a factor of 0.001 means. *But where are the lost ones?*
