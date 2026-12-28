---
title: One batch of melt
---

Some forty kilometres down, a rock of the mantle begins to melt. A little liquid lies between the grains. It stays there for a while, and then all of it goes up at once. What does it carry?

## One balance is enough {#sec:ppm-one-balance}

Take one kilogram of the rock. It holds the share $C_0$ of a trace. The part $F$ melts, and the part $1-F$ stays crystal. Nothing is lost, so the trace of the rock is the trace of the melt plus the trace of the crystals:
$$ C_0 = F\,C + (1-F)\,C_\mathrm{s} . $$ {#eq:ppm-balance}
The crystals touch the melt all the time, so $C_\mathrm{s} = D\,C$. Put this in, and only one unknown is left.

::: law law:ppm-batch (One batch of melt) {concept=batch-melting evidence=lab:ppm-fit-the-basalt lean="none: two lines of algebra from the balance, worked in the text"}
In **batch melting** the melt stays with its crystals until the share $F$ is liquid, and leaves in one go. Then the melt has
$$ C = \frac{C_0}{D + F\,(1-D)} , $$ {#eq:ppm-batch}
and the crystals keep
$$ C_\mathrm{s} = D\,C . $$ {#eq:ppm-residue}
Here $D$ is the bulk coefficient of the crystals that are still there.
:::

What does the formula say at its two ends? When the whole rock is liquid, $F = 1$, and the melt has $C_0$. It must, because it *is* the rock. When only the first drop is liquid, $F = 0$, and the melt has $C_0/D$. This is the most that a melt can get. No trace can become richer than $1/D$ times.

::: example ex:ppm-first-drop (The first drop)
*Question.* A trace has $D = 0.01$. How much richer than the rock is the melt at $F$ = 0, 1, 5 and 20 percent?

*Work.* Divide by $C_0$ and put in the numbers. For one percent:
$$ \frac{C}{C_0} = \frac{1}{\qty{0.01}{} + \qty{0.01}{}\times\qty{0.99}{}} = \frac{1}{\qty{0.0199}{}} = 50 . $$
In the same way you get 100 for the first drop, 17 at five percent and 4.8 at twenty percent.

*Check.* At 20 percent and $D$ near zero, a fifth of the rock holds all of the trace. So the melt should be nearly five times as rich. It is 4.8, and the missing part is still in the crystals.

*What it means.* Between the first drop and one percent, half of the riches are gone already. A small melted share leaves a strong trace, and a large one leaves a weak trace.
:::

Now your prediction from the start of the chapter. The element found no seat at all, so $D = 0$, and @eq:ppm-batch becomes $C/C_0 = 1/F$. One percent is liquid, and the melt is *a hundred times* richer. If you said twice or ten times, look at it in this way: everybody who lived in a hundred rooms has to move into one.

::: figure fig:ppm-one-element-one-batch {fig=e4-05-one-element-one-batch width=1 interactive=one-element-one-batch}
Two hundred atoms of a trace in one kilogram of rock. With $D = 0.1$ and a tenth of the rock melted, 105 of them are in the melt. This is a tenth of the mass and more than half of the trace. Computed with @eq:ppm-batch.
:::

Move the share in @fig:ppm-one-element-one-batch, or think it through. When more melts, more atoms go into the liquid, but the liquid grows faster than its cargo. So the number of atoms in the melt rises, and its *content* falls. These are two different questions, and people often mix them.

::: figure fig:ppm-enrichment-against-share {fig=e4-05-enrichment-against-share width=1 interactive=enrichment-against-share}
How rich is a batch? Each line belongs to one $D$. On the left end the line stands at $1/D$, and at the right end all lines meet at 1. Computed with @eq:ppm-batch.
:::

@fig:ppm-enrichment-against-share has a second message. Look where a line turns down. While $F$ is far smaller than $D$, the line is flat, and the crystals decide. When $F$ is far larger than $D$, the line follows $1/F$, and the melted share decides. So an element tells you $F$ only when its $D$ is smaller than $F$. Cerium with 0.021 begins to tell at a few percent. Ytterbium with 0.127 keeps silent until the melt is above ten percent.

::: misconception mis:ppm-melt-is-the-rock (The melt has the recipe of its rock)
*"Lava is melted rock, so it has the composition of the rock."* This is right for ice and for a pure metal, and nearly never for a rock. A rock melts in part, and the part is not a fair sample. In @sec:ppm-one-balance the first drop has a hundred times as much of a trace as its rock. The main elements shift less, but they shift too (@sec:fdr-which-way). The melt has the recipe of the rock only when everything is liquid.
:::

## The mantle rock and its melt {#sec:ppm-seven-percent}

Now we need a $C_0$. Which content did the mantle have before? Nobody can fetch a piece from the place where a basalt was born. We start from the chondrite and think about what the Earth has lost. Water, carbon and most of the sulfur of the chondrite are not in the rock of the Earth, and its iron went into the core (@def:wtc-bulk-silicate-earth). None of them took the rare earths along. So the rest got richer in them. We take 2.7 times the chondrite for all of them. *This factor is our choice.* In @sec:ppm-one-that-fits we test how much depends on it.

It is easy to count in units of the chondrite. A rock with 2.7 has 2.7 times as much as the chondrite.

::: example ex:ppm-seven-percent (Seven percent of the mantle melts)
*Question.* The rock of @ex:ppm-bulk-d has 2.7 times the cerium and the ytterbium of the chondrite. Seven percent of it melts in one batch. What do the melt and the crystals have?

*Work.* For cerium $D = 0.0212$, and
$$ C = \frac{\qty{2.7}{}}{\qty{0.0212}{} + \qty{0.07}{}\times\qty{0.9788}{}} = \frac{\qty{2.7}{}}{\qty{0.0897}{}} = \qty{30.1}{} , $$
$$ C_\mathrm{s} = \qty{0.0212}{}\times\qty{30.1}{} = \qty{0.64}{} . $$
For ytterbium $D = 0.1272$, and the same steps give 14.3 in the melt and 1.82 in the crystals.

*Check.* The balance must close: $0.07\times30.1 + 0.93\times0.64 = 2.11 + 0.60 = 2.7$. It does.

*What it means.* The basalt of the opening has 36 and 14. We are near to it, and we had only two assumptions: a rock and one share. The melt has twice as much cerium as ytterbium, over the chondrite, though the rock had the same of both.
:::

What about the rock that stays behind? It has lost more than three quarters of its cerium and little more than a third of its ytterbium. It looks the same as before, a green stone of olivine and pyroxene. But its traces carry the opposite sign of the melt. If you find such a stone, you know that a melt has left it.

::: figure fig:ppm-what-the-crystals-keep {fig=e4-05-what-the-crystals-keep width=1}
One rock becomes two. The melt lies above the start, the crystals below it, and both tell the same story from two sides. Model with 7 percent melt, computed with @eq:ppm-batch and @eq:ppm-residue.
:::

## Drop by drop {#sec:ppm-drop-by-drop}

One batch is a picture with an assumption: the melt waits. What if each drop runs away as soon as it is there? Then the second drop meets crystals that are poorer already, and the third meets still poorer ones.

::: figure fig:ppm-drop-by-drop {fig=e4-05-drop-by-drop width=1}
Two ways to leave. On the left the melt waits and goes as one batch. On the right each drop goes for itself, and the next one finds less. The numbers belong to $D = 0.1$, computed with @eq:ppm-batch and @eq:ppm-fractional.
:::

> **For readers who know calculus.** A little rock $\mathrm{d}F$ melts and takes the trace $C\,\mathrm{d}F$ out of crystals with $C_\mathrm{s} = DC$. The balance is $\mathrm{d}\big[(1-F)\,C_\mathrm{s}\big] = -C\,\mathrm{d}F$. Its solution is the formula below. You can use the formula without this line.

$$ C = \frac{C_0}{D}\,(1-F)^{\,1/D-1} . $$ {#eq:ppm-fractional}

This is the content of the drop that leaves *now*. With $D = 0.1$ the first drop has 10 times the rock, as before. When 10 percent have left, the next drop has 3.9, and at 20 percent it has 1.3. When you collect all drops in one place and stir, you get
$$ \bar C = \frac{C_0}{F}\,\Big[1-(1-F)^{1/D}\Big] . $$ {#eq:ppm-collected}

::: figure fig:ppm-first-drop-last-drop {fig=e4-05-first-drop-last-drop width=1}
The same trace, $D = 0.1$, in three liquids: one batch, the drop that leaves now, and all drops together. The first and the last of them stay near to each other. The single drop falls to nothing. Computed.
:::

::: example ex:ppm-batch-or-drop (Does it matter for our basalt?)
*Question.* How much cerium does our rock give at 7 percent, once as a batch and once as all drops together?

*Work.* The batch has 30.1. For the drops, $1/D = 1/0.0212 = 47.2$ and $0.93^{47.2} = 0.033$, so
$$ \bar C = \frac{\qty{2.7}{}}{\qty{0.07}{}}\,(1-\qty{0.033}{}) = \qty{37.3}{} . $$

*Check.* If all cerium were in the melt, it would have $2.7/0.07 = 38.6$. Both numbers are below it, and they must be.

*What it means.* The two pictures differ by a quarter. For ytterbium they give 14.3 and 16.8, a sixth. For the collected melt the choice of the picture matters little. For the *residue* it matters much: with single drops the crystals keep 0.09 times the chondrite of cerium, and not 0.64.
:::

Which picture is right in the Earth? Neither, as it stands. Melt can flow between grains at a few percent, so it does not wait for long. But the drops touch new crystals on their way up, and they take part in new balances. Arth writes that many hold it for physically unlikely that tiny drops leave one by one [@arth1976]. The people who measured our basalts describe those of the kind of 556-2-1 by batches, with 8 to 18 percent of melt [@hertogen1985]. We use the batch, and we say that it is a model.

One more honest line. Our $D$ stays the same while the rock melts. This is true only when the minerals melt in the shares in which they stand. In a real rock the diopside goes first, and with it the seats for the rare earths. For a few percent of melt the error is small, and above 20 percent the formula needs more care.

::: figure fig:ppm-check-which-curve {fig=e4-05-check-which-curve width=1}
Three curves, $A$, $B$ and $C$. They belong to potassium, ytterbium and strontium in a rock with much plagioclase, but not in this order. Which is which?
:::

::: check chk:ppm-one-batch
1. Give the names to the curves of @fig:ppm-check-which-curve. In our mantle rock potassium has $D = 0.009$. In the plagioclase rock strontium has $D = 1.1$.
2. A trace has $D = 1$. What does @eq:ppm-batch say for each $F$, and why must it be so?
3. A melt has 40 times the rock's content of an element with $D = 0.005$. Which share has melted, in one batch?
4. Somebody says: "At 20 percent there is more cerium in the melt than at 2 percent." Is this right or wrong? It depends on one word.
:::
