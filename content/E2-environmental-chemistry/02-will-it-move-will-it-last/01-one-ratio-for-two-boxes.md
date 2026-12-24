---
title: One Ratio for Two Boxes
---

## A bottle with two rooms {#sec:mvl-two-rooms}

A bottle of sparkling water stands in the kitchen. You drank half of it and screwed the cap on. Some time later nothing moves in it any more. No bubble rises. Below is water, above is gas, and carbon dioxide is in both.

Where is more of it, in one litre of the water or in one litre of the gas?

Most people say: in the water, that is why it is called sparkling water. The answer is that the two are nearly the same. At room temperature one litre of the gas holds 1.2 times as much carbon dioxide as one litre of the water below it. It does not matter how hard the bottle was filled. If you let half of the gas out and wait again, both numbers have become smaller, and their *ratio* is 1.2 as before.

How can the bottle know such a number? Look at the surface of the water, with eyes that see molecules (@fig:mvl-equal-traffic).

::: figure fig:mvl-equal-traffic {fig=e2-02-equal-traffic width=1}
A closed bottle after a long time. In each moment as many molecules leave the water as come back to it, and so the arrows have the same size. The numbers of molecules in the two rooms differ. A drawing with invented numbers.
:::

Molecules of the gas hit the surface all the time, and some of them stay in the water. Molecules in the water come to the surface all the time, and some of them get out. How many go down in a second? It depends on how many are above: twice as many above, twice as many hits. How many go up? It depends on how many are below. In the end the two streams are equal. Then the numbers stand still, and the molecules do not.

Say that of the molecules in one litre of air a share $a$ goes down in a second, and of those in one litre of water a share $w$ goes up. When the streams are equal, then

$$ a\,c_\mathrm{air} = w\,c_\mathrm{water}, \qquad \text{and so} \qquad \frac{c_\mathrm{air}}{c_\mathrm{water}} = \frac{w}{a}. $$ {#eq:mvl-traffic}

On the right stands no amount at all. The ratio does not depend on how much you put in. It depends on how easily the molecule leaves one room and how easily it leaves the other one. This is an equilibrium constant like those of P2, for a "reaction" that does no more than carry a molecule through a door.

::: definition def:mvl-partition-coefficient (Partition coefficient) {lean="none: a definition"}
The **partition coefficient** of a substance between two boxes 1 and 2 is the ratio of its concentrations when nothing changes any more:
$$ K_{12} = \frac{c_1}{c_2}. $$ {#eq:mvl-partition}
It has the same value for small amounts and for smaller ones, and it changes with the temperature.
:::

Read it with one sentence: *$K = 10$ means ten times as much in each litre of box 1 as in each litre of box 2.* The words "in each litre" carry the weight. Leave them out, and you will be wrong half of the time. We come to this in a moment.

And note which box is on top. $K_{12}$ and $K_{21}$ are the same fact, and one is 10 where the other one is 0.1. In this volume the first letter is always the box above the line. $K_\mathrm{aw}$ is air above water.

::: figure fig:mvl-three-views {fig=e2-02-three-views-between-two-boxes width=1}
One thing in three views. Left: what you see, a bottle in which nothing moves. Middle: the particles, which go both ways. Right: the symbols. A drawing.
:::

*Why does the ratio not depend on the amount?* Because we thought of molecules that do not meet each other. In one litre of dirty river water there is a molecule of the dirt for each billion molecules of water. It has only water around it, and it does not know if there are two or three of its kind in the river. In this volume nearly everything is so thin. In a barrel of pure solvent it would be different, and there the ratio breaks down.

## How much, and not only how thick {#sec:mvl-size-counts}

::: figure fig:mvl-ratio-ten {fig=e2-02-ratio-ten width=1}
Both pictures have $K = 10$: ten times as many molecules in each square of the upper room. Left, the two rooms have the same size, and most of the molecules are above. Right, the lower room is twenty times as large, and most of them are below. A drawing with counted dots.
:::

Look at @fig:mvl-ratio-ten. In both pictures the ratio is 10, and in the right one most of the substance is in the room with the *thinner* mixture. There is so much more room there.

So the question "where is it?" has two parts. The ratio says how thick it is in one box against the other. The volumes say how much room each box has. The amounts are concentration times volume:

$$ \frac{\text{amount in 1}}{\text{amount in 2}} = \frac{c_1V_1}{c_2V_2} = K_{12}\,\frac{V_1}{V_2}. $$ {#eq:mvl-amounts}

There is a good way to think about it. A litre of box 1 holds as much as $K_{12}$ litres of box 2. So you can *exchange* box 1 for a box of the volume $K_{12}V_1$ that is full of stuff 2. After this exchange you have one kind of stuff in the whole world, and in one kind of stuff the substance is shared by volume. We shall call this volume the *water that would hold as much*. At the end of the chapter it gives us the whole earth in three lines.

::: example ex:mvl-benzene-glass (Benzene in a closed bottle)
Benzene is a liquid from petroleum, and it is also in the smoke of a fire. Its ratio of air and water at 25 °C is $K_\mathrm{aw} = 0.22$; @sec:mvl-kaw shows where this number comes from. A closed bottle of one litre is half full of water, with a trace of benzene in it. Which share of the benzene is in the air of the bottle?

A guess first: per litre there is a fifth as much in the air as in the water, so perhaps a fifth of it.

The sum: exchange the half litre of air. It holds as much as $0.224 \times 0.5 = 0.112$ L of water. The world is now $0.112 + 0.5 = 0.612$ L of water, and the share of the air is $0.112/0.612 = 0.18$.

*What this means:* 18 percent of the benzene is above the water. When somebody opens the bottle, this part goes out. Close it again and wait: 18 percent of the rest is up there again. After five openings only 36 percent is left in the water. This is why a sample of river water that is tested for benzene stands in a bottle that is full to the brim, without any air under the cap.
:::

::: figure fig:mvl-bottle {fig=e2-02-bottle-of-benzene width=1}
The bottle of @ex:mvl-benzene-glass, with its two shares, and the same bottle filled to the brim. Computed from the constant in Sander 2023 [@sander2023].
:::

::: check chk:mvl-ratio
@fig:mvl-check-ratio shows a box with two rooms after a long time.

1. Count the dots. What is the ratio $K$ of the upper room to the lower one?
2. The lower room is made twice as large, and you wait. Does $K$ change? Does the share of the molecules in the upper room change?
3. A friend says: "$K = 1$ means that half of the substance is in each room." When is he right?
:::

::: figure fig:mvl-check-ratio {fig=e2-02-check-ratio width=1}
For @chk:mvl-ratio. Each square of the grid is one litre. The dots are invented, and you can count them.
:::
