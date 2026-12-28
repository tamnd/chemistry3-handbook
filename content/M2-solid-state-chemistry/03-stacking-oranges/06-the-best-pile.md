---
title: The best pile
---

Seventy-four percent, in endless versions. Is there any pile that does better? And why does a jar of peas never come near it?

## A claim that waited {#sec:ccp-proved}

::: proposition prop:ccp-kepler (The best pile) {lean="none: the proof fills a paper and gigabytes of computer data, and it is cited here and not given"}
No pile of equal balls fills more than $\pi/\sqrt{18} = 0.7405$ of space, with order or without. [@hales2017]
:::

Read the last four words again. For piles *with* order, those with a cell that repeats and one ball in it, Carl Friedrich Gauss had a proof in 1831. The hard part is "without". A pile without order has no cell, so there is nothing to compute. Perhaps some clever mess holds a little more. How would you exclude every mess at once?

In 1953 László Fejes Tóth showed that a finite number of computations would be enough. Finite, but far too many for a person. Thomas Hales followed this way and announced a proof in August 1998. It had 250 pages of notes and 3 gigabytes of programs and data (@fig:ccp-kepler-to-computer).

::: figure fig:ccp-kepler-to-computer {fig=m2-03-kepler-to-computer width=1}
Four hundred years between a claim and its proof [@wikipediakeplerconjecture2026; @hales2017].
:::

Twelve referees read it for years. In 2003 they reported that they were 99 percent certain, and that they could not check all the computations. That is an odd verdict for a proof. So Hales began a second work: to write the proof in a language in which each step is so small that a program can check it. The heart of such a program is short, so that people can read it. The last step was done on 10 August 2014, and the paper came out in 2017.

## Why it is so hard {#sec:ccp-why-hard}

There is a simple reason why the claim is not plain. *Locally there is something better.*

Lay three balls on a table and a fourth in the hollow. This is the tightest group of four. Join the middles, and you have a tetrahedron. The balls fill 78 percent of it, more than 74. So one would like to fill all of space with such tetrahedra, and Kepler would be wrong.

It does not work. Put tetrahedra around a common edge. Each takes an angle of 70.5°. Five of them make 352.6°, and a full round is 360°. A gap of 7.4° stays, too small for a sixth one. Whoever builds tightly at one place gets gaps at the next. The best pile does not have the best groups of four everywhere. It mixes tetrahedra with wider holes, and Chapter 4 looks into both.

So a ball that rolls to its nearest good place does not help to build the best pile. This is also the reason for the next section.

## Piles with no order {#sec:ccp-no-order}

Pour balls into a jar. Nobody lays them. How full is the jar?

::: figure fig:ccp-pour-and-shake {fig=m2-03-pour-and-shake width=1}
The filled share of balls that nobody has laid, as ranges [@wikipediarandomclosepack2026; @song2008]. On the right the best pile, for comparison.
:::

It depends on how you pour (@fig:ccp-pour-and-shake). Balls that sink slowly in a liquid can come to rest at 0.56. Poured ones reach 0.61 to 0.62. Then you shake, and the pile sinks, and it sinks more slowly, and near 0.64 it stops.

Why there, and not at 0.74? Each ball has found a place where its neighbours hold it. To get on, many balls would have to move at the same time, and shaking moves them in all directions. The dense pile exists, and nothing in the jar shows the way to it.

A theory from 2008 computes the two ends for balls in disorder: 53.6 percent for the loosest pile that still stands, and 63.4 percent for the densest [@song2008]. Measurements lie near 55 and between 63 and 64.

## A famous number with no sharp meaning {#sec:ccp-no-sharp}

The number 0.64 has a name, *random close packing*. Look at the two words. "Random" means as little order as possible. "Close" means as full as possible. Which one comes first?

Take a pile with 0.64 and shake it with much patience. Small groups of balls fall into layers. The share rises to 0.65, then 0.66. Is it still random? A little less. No bell rings at any point. Salvatore Torquato and his colleagues said in 2000 that the state cannot be defined sharply, because each step to more filling can be paid with a bit of order [@torquato2000].

::: figure fig:ccp-order-against-fill {fig=m2-03-order-against-fill width=1 interactive=order-against-fill}
A map of piles, drawn by us after the idea of Torquato and his colleagues. The shape of the region is a sketch, and only the marked shares are numbers. Along the upper edge a pile gets fuller and more regular in one move.
:::

They proposed another question. Look only at piles that are *jammed*, so that no ball can move. Among them, which one has the least order? This question has an answer (@fig:ccp-order-against-fill). To give it, you must first say how you measure order. Then you can compute.

This happens in science more often than you may think. A number has been measured many times and always comes out nearly the same. That does not yet tell us what it is the number *of*.

## Sweets do better than balls {#sec:ccp-sweets}

One more surprise. Press the balls flat, to the shape of chocolate sweets with a sugar shell. Pour them and shake. You might expect more air, because odd shapes lie badly.

The opposite is true. Such sweets fill 68 to 71 percent, with no order at all, and other egg-like bodies come near 74 [@donev2004]. Why? A ball that turns stays where it is, and nothing is gained. A flat body can turn and slip into a gap. So it needs more neighbours before it is stuck: about 10 in place of 6 (@fig:ccp-sweets-fill-better).

::: figure fig:ccp-sweets-fill-better {fig=m2-03-sweets-fill-better width=1}
Cuts through two piles that we simulated, of balls and of flattened balls. The shares and the numbers of neighbours that touch are from the abstract of a paper of 2004 [@donev2004].
:::

Now sort what this section gave you into three boxes. *Proved*: no pile of equal balls is fuller than 0.7405. *Measured*: poured and shaken balls stop at 0.6 to 0.64. *Not sharply defined*: the "random close packing". A sentence in a book can sound the same in all three cases.

::: check chk:the-best-pile
1. Gauss had a proof in 1831, and Hales gave one in 1998. What did the second one add?
2. Five tetrahedra leave a gap of 7.4° around an edge. Why does this help disorder and hinder order?
3. A paper gives "the density of random close packing: 0.6366". What would you ask the author?
:::
