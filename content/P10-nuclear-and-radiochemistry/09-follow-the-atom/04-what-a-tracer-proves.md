---
title: What a Tracer Proves
---

A tracer is an honest witness who has seen one thing. It says: *an atom that was there is now here.* It does not say how the atom came, in which company, or whether the amount has changed. Most wrong stories with tracers come from people who heard more than the witness said. Here are the three ways to hear too much.

## The atom, not the molecule {#sec:fol-atom-or-molecule}

Give an animal sugar with a marked carbon atom, and look at its fat a day later. The mark is there. Has sugar gone into the fat?

No. The sugar was taken to pieces on the way. One of its carbon atoms has found a new place, in a molecule that never was sugar. The sentence "sugar became fat" may still be useful. But no molecule of sugar sits in the fat, and the counter cannot tell you so. It hears an atom and knows nothing of the neighbours.

::: figure fig:fol-atom-or-molecule {fig=p10-09-atom-or-molecule width=1}
One marked atom on its way through three molecules. Each time the molecule is another one, and the click is the same. To know *which* molecule clicks, somebody has to part the molecules first, as with the paper in @sec:fol-spots. A drawing of ours.
:::

So a good experiment has two halves. The tracer says where the atom is. Another method, a paper, a column or a mass spectrometer, says in which molecule it sits.

It gets worse with a mark that *falls off*. Take the hydrogen atoms of ethanol. Five of them sit on carbon atoms, and one sits on the oxygen atom. The one on oxygen trades places with the hydrogen of water all the time, in less than a second. The other five stay for as long as nobody breaks a bond on purpose.

::: figure fig:fol-falls-off {fig=p10-09-mark-that-falls-off width=1}
Two ways to mark ethanol with heavy hydrogen, D. At the oxygen atom the mark is lost to the water almost at once, and then it follows the *water*. At a carbon atom it stays with the molecule.
:::

Hevesy had this rule already: the hydrogen in water-like groups, on oxygen or on nitrogen, trades its place, and the hydrogen on carbon does not. Carbon in a sugar and phosphorus in a fat do not trade either [@hevesy1944]. The trade itself is in @sec:kie-exchange. For the choice of a mark it means: *ask of the bond, not of the molecule.*

## Small pools and large pools {#sec:fol-pools}

The mark comes to one substance after two seconds and to another one after ten minutes. Is the second one far away in the chain? Not at all. Perhaps it is only *large*.

Think of all molecules of one substance in a cell as a pool. New molecules come in, and the same number goes out. The mark comes in with them and is stirred into the pool. In a small pool a few marked molecules are a large share. In a large pool they drown.

::: derivation der:fol-pool (How fast a pool takes the mark of its source) {lean="none: a balance over a pool, the same equation as for a stirred tank in Volume T6"}
A pool has the amount $n_\mathrm{p}$, and a stream $\dot n$ runs through it, in and out. Of the molecules that come in, the share $x_0$ is marked. In the pool the marked share is $x$, and it is the same everywhere.

In a short time $\Delta t$ the marked amount $x_0\dot n\,\Delta t$ comes in, and $x\dot n\,\Delta t$ goes out. So the marked amount in the pool changes by
$$ n_\mathrm{p}\,\Delta x = (x_0 - x)\,\dot n\,\Delta t . $$

Divide by $n_\mathrm{p}\,\Delta t$:
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = \frac{x_0 - x}{t_\mathrm{p}}, \qquad t_\mathrm{p} = \frac{n_\mathrm{p}}{\dot n} . $$ {#eq:fol-pool}

The time $t_\mathrm{p}$ is the amount in the pool divided by the stream through it. If $x_0$ stays the same and the pool begins without a mark, the solution is
$$ x = x_0\left(1 - \mathrm{e}^{-t/t_\mathrm{p}}\right) . $$ {#eq:fol-filling}
:::

Read @eq:fol-pool aloud: *a pool runs after its source, and the time it needs is pool divided by stream.* It is the residence time of Volume E2 (@def:wdg-residence-time), and it was the 13.5 days of the water in a body.

Two things can be read off without a sum. As long as $x$ is smaller than $x_0$, it rises. So a pool never has a larger marked share than its source has had. And at the first moment the slope is $x_0/t_\mathrm{p}$: the smaller the pool, the steeper.

::: example ex:fol-pool (Three minutes to 63 percent)
*Question.* A pool holds 30 units, and 10 units run through it in each minute. All molecules that come in are marked from the time zero on. Which share of the pool is marked after 3 minutes, and after 10?

*Plan.* First $t_\mathrm{p}$ from @eq:fol-pool, then @eq:fol-filling with $x_0 = 1$.

*Work.* $t_\mathrm{p} = 30/10 = 3$ minutes. After 3 minutes $x = 1 - \mathrm{e}^{-1} = 0.63$. After 10 minutes $x = 1 - \mathrm{e}^{-10/3} = 0.96$.

*Check.* Go in steps of a minute, by hand: each minute a third of the pool is replaced. The part without a mark is $1 \times 2/3 \times 2/3 \times 2/3 = 0.30$, so 0.70 is marked. The steps are too coarse. With steps of a tenth of a minute it is $(29/30)^{30} = 0.36$, and 0.64 is marked. The true 0.63 is close.

*What it means.* After three minutes 30 units have run in, as much as the pool holds. Yet 37 percent are still old. New molecules go out too, together with the old ones.
:::

::: figure fig:fol-small-large {fig=p10-09-small-pool-large-pool width=1 interactive=small-pool-large-pool}
The same stream of 10 units in a minute through two pools, one with 10 units and one with 60. Both stand *directly* behind the source. The large one answers late, and nobody should think that it is a later step of the chain. A model.
:::

This is why the word *share* has two meanings here, and both are useful. In @sec:fol-five-seconds we asked: which part of the *whole mark* is in this substance? Now we ask: which part of *this substance* is marked? A large pool can hold most of the mark, and still only one molecule in twenty of it is marked. In the lab of this chapter you will need both.

## Two stories for one curve {#sec:fol-two-stories}

In an animal, substance *A* takes the mark first, and substance *B* follows. "So *B* is made from *A*," somebody writes. Is there another story?

::: figure fig:fol-two-stories {fig=p10-09-two-stories-one-curve width=1}
Two stories that give almost the same pair of curves in the first minutes. Left: *A* is the source of *B*. Right: both are made from a third substance *X* that nobody measured, and *B* is the larger pool. The lower row shows the marked shares, and the difference is in the first moment: in the left story *B* begins flat, in the right one it begins with a slope. A model.
:::

There is a second story, and it often is the right one. The two can be told apart. If *A* is the only source of *B*, then @eq:fol-pool holds with $x_0 = x_A$. So *B* can only rise while it is *below* $A$. After a pulse, the top of the curve of *B* must lie where the two curves cross. If *B* goes on rising above *A*, it has another source.

Hevesy used this rule to find where an egg gets its fats with phosphorus. After marked phosphate had been given to a hen, he compared the marked share in the liver, in the blood and in the ovary. It was highest in the liver, less high in the blood and lowest in the ovary. So these fats are made in the liver and carried by the blood [@hevesy1944]. For milk the same rule gave a "no". The simple phosphate of the milk had a high marked share. The phosphorus fats of the blood had a low one, and so they could not be its source.

*A tracer is best at saying no.* A pool whose marked share has been low all the time is not the only source of a pool with a high one. That is certain. "It *is* the source" stays a guess, as long as somebody can think of a third substance.

::: check chk:fol-what-else (What else could it be?)
@fig:fol-check-else has three results and the sentence that somebody made of each.

1. For each result, say whether the sentence follows. If not, tell a second story.
2. For which of them would you weigh as well as count?
3. For which of them would you look at the *bond* of the mark?
4. Which one can be decided by a shorter time?
:::

::: figure fig:fol-check-else {fig=p10-09-check-what-else-could-it-be width=1 kind=table}
For @chk:fol-what-else. Three invented results with three quick sentences.
:::
