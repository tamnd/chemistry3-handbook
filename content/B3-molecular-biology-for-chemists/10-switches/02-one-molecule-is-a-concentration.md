---
title: One molecule is a concentration
---

In a glass of water one speaks of concentrations, and nobody counts. A millilitre with 1 nmol/L holds 600 billion molecules. In a cell one can count the repressors on two hands. Does it make sense to speak of the concentration of *one* molecule? It does, and it gives us the first number of this chapter.

## How crowded is one? {#sec:swi-how-crowded}

A bacterium like ours has a volume of about 1 fL. That is a cube with edges of one thousandth of a millimetre. Put one molecule into it:

$$ c = \frac{1}{\qty{6.022e23}{mol^{-1}} \times \qty{1e-15}{L}} = \qty{1.66e-9}{mol/L} . $$

*One molecule in a cell is 1.7 nmol/L.* This is a small number for a chemist, but a repressor holds its place so well that a few nmol/L are plenty.

::: figure fig:swi-one-in-a-cell {fig=b3-10-one-in-a-cell width=1}
One molecule in a cell and one in a drop of a tenth of a millilitre. The number of molecules is the same, and the concentration is not.
:::

How long is the place taken? Look at one place and the free repressors around it. While the place is free, repressors arrive at a rate that is proportional to their concentration $c$. While it is taken, the one that sits there leaves at a rate that does not depend on $c$. In the long run there are as many arrivals as departures. So the shares are

$$ \text{taken} = \frac{c}{c + K_\mathrm{R}}, \qquad \text{free} = \frac{K_\mathrm{R}}{c + K_\mathrm{R}} , $$ {#eq:swi-taken}

with the dissociation constant $K_\mathrm{R}$ of the repressor and its place. It is the curve of every protein with one pocket (@sec:hbn-half-full). The pocket is now a stretch of DNA.

Do you stop at the letter $c$? You should. When the only repressor of the cell sits on its place, no repressor swims any more. Must we not take it off? No, because $c$ stands for the arrivals, and a repressor arrives only while the place is *free*. At that moment all copies swim. So count all copies of the cell, and you are right even when there is one.

::: example ex:swi-one-molecule (One repressor for the whole cell)
The cell has 1 fL, one repressor and one place for it, with $K_\mathrm{R} = \qty{1}{nmol/L}$. For which share of the time is the place taken?

$$ \text{taken} = \frac{\qty{1.66}{}}{\qty{1.66}{} + 1} = \qty{0.62}{} . $$

*It is taken for 62 percent of the time and free for 38.* In your prediction this was the third answer. One molecule holds the gene shut for more than half of the day, though it has the whole cell to swim in.

*Back.* Now let it bind ten times less well, with 10 nmol/L. Then $1.66/11.66 = 14$ percent. One molecule is not much of a switch any more, and the cell needs more copies.
:::

## Ten and a hundred {#sec:swi-ten}

::: example ex:swi-ten-and-a-hundred (What more copies do)
The same place, with 10 copies and with 100. How long is it free?

Ten copies are 16.6 nmol/L, and the place is free for $1/(1 + 16.6) = 5.7$ percent of the time. A hundred copies are 166 nmol/L and leave it free for $1/167 = 0.60$ percent.

*Ten times as many copies make the free share about ten times smaller.* It does not become zero, and there is no number of copies that makes it zero. A gene that is "off" is read now and then.
:::

::: figure fig:swi-free-against-copies {fig=b3-10-free-against-copies width=1}
The free share against the number of copies in a cell of 1 fL, for one place with a constant of 1 nmol/L. Both scales go in steps of ten. Computed with @eq:swi-taken.
:::

From about five copies on the curve in @fig:swi-free-against-copies is nearly a straight line. There the place is almost always taken, and only the few free moments count. Double the copies, and you halve the free moments. *This is why a cell with 10 copies is another cell than one with 100, though both are "off".*

How many copies does a real cell have? For our repressor one counts about ten whole ones, and most of the time nine tenths of them hang on other DNA [@bionumberstf2026; @elf2007]. The next section has to deal with that.

## What the shares look like in time {#sec:swi-in-time}

A share of 38 percent is a long average. What would you see if you could watch the place itself?

::: figure fig:swi-share-of-the-time {fig=b3-10-share-of-the-time width=1}
One place during 100 minutes, with one repressor in the cell (above) and with ten (below). Simulated, with chance: a repressor stays 5 minutes on average, and $K_\mathrm{R}$ is 1 nmol/L.
:::

A repressor stays on its place for about five minutes [@hammar2014]. We have used this number for @fig:swi-share-of-the-time, and the rest follows. With one repressor the place is free 38 percent of the time, so a free spell lasts $5 \times 38/62 = 3$ minutes on average. With ten repressors the next one comes ten times as soon, after 18 seconds. The one that sits there does not care how many others there are. It stays for five minutes as before.

You may have heard this sentence: *a switch is on or off.* Look for the "off" in the figure. The place itself is taken or free, that is true. But the cell feels the share, and a share can have each value between 0 and 1. In each free spell a polymerase has a chance. One start gives one message, and one message gives several enzymes. So even a cell without milk sugar has a few of them. **A switch of molecules is a share of the time.**

In a cell the free spells come by chance. Of two sister cells with the same genes, one may have had three starts this hour and the other none. With ten molecules one cannot expect evenness.

::: check chk:swi-copies
::: figure fig:swi-check-copies {fig=b3-10-check-copies width=1}
The free share of one place, for two repressors P and Q, in a cell of 1 fL. Invented for this page.
:::

1. How many copies of P leave the place free for half of the time? What is the $K_\mathrm{R}$ of P?
2. How much weaker does Q hold?
3. A cell has 3 copies of P. It grows to twice its volume and makes no new P. Which share is free now?
:::
