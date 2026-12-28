---
title: Two basalts, one that does not fit
---

Now we have a rule and two stones from the same cruise. Can one rule read both of them?

## The one that fits {#sec:ppm-one-that-fits}

Basalt 558-29-1 has six elements that stand in our table of coefficients. Over the chondrite they are:

| | Ce | Nd | Sm | Eu | Yb | Lu |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Basalt 558-29-1 | 35.7 | 27.8 | 21.6 | 19.8 | 14.4 | 16.5 |
| Model, 3 percent | 53.4 | 44.9 | 36.2 | 36.2 | 17.6 | 15.7 |
| Model, 7 percent | 30.1 | 27.3 | 24.0 | 23.9 | 14.3 | 13.1 |
| Model, 10 percent | 22.7 | 21.1 | 19.1 | 19.1 | 12.6 | 11.7 |

Table: One basalt and three models, all over the chondrite. Basalt from [@hertogen1985], models computed with @eq:ppm-batch from a rock with 2.7.

The eye says 7 percent. But eyes like what they hope for, and so we want a number that can say no. For each element, take the logarithm of model over basalt. It is zero when the two agree, and it counts "too much" and "too little" alike. Square it, take the mean of the six squares, and take the root. This is the *distance* of the model from the stone. A distance of 0.15 means that the model misses by some 15 percent on the average.

::: example ex:ppm-distance (The distance at 7 percent)
*Question.* How far is the 7 percent model from basalt 558-29-1?

*Work.* The six logarithms are $\ln(30.1/35.7) = -0.17$, then −0.02, 0.10, 0.19, −0.01 and −0.23. Their squares add up to 0.13. The mean is 0.0214, and its root is 0.146.

*Check.* The largest single miss is 0.23, and the smallest is 0.01. The distance must lie between them, nearer to the large ones, because squares count them more.

*What it means.* The model misses by 15 percent. At 3 percent the distance is 0.42, at 5 it is 0.22, and at 10 it is 0.27. The best place is near 7.
:::

::: figure fig:ppm-model-on-the-basalt {fig=e4-05-model-on-the-basalt width=1}
The dots are the basalt, and the squares are the models. At 7 percent the squares go through the dots, some above and some below. Data from [@hertogen1985], models computed.
:::

::: figure fig:ppm-misfit-against-share {fig=e4-05-misfit-against-share width=1}
The distance between model and stone for each melted share. The valley is wide: from 5 to 9 percent the distance stays below 23 percent. Computed.
:::

The valley of @fig:ppm-misfit-against-share has no sharp floor. So the honest answer is not "6.9 percent". It is "some 5 to 9 percent, if the rock was as we said".

## What a fit does not say {#sec:ppm-what-it-does-not-say}

*If the rock was as we said.* Here is the weak point. We chose the start, 2.7 times the chondrite. What if somebody chooses 3.5? Then the same basalt is best with 10 percent of melt, and the distance is as small as before. With 2.2 it is 5 percent, and the distance is hardly larger. A richer rock that melts more gives the same basalt as a poorer rock that melts less.

::: figure fig:ppm-valley-of-pairs {fig=e4-05-valley-of-pairs width=1}
Each square is a pair: a start and the melted share that fits best with it. All pairs on the dark part miss the basalt by less than 16 percent. The stone cannot choose between them. Computed for basalt 558-29-1.
:::

Six numbers went in, and they fix only *one* thing well: a combination of start and share. To get the share, you need the start from somewhere else, for example from a rock of the mantle. This is so for many models in science. A good fit says that a story is *possible*. It does not say that it is the only one.

What else did we put in without a proof?

- **The coefficients.** They are means, and single pairs scatter by factors of 2 to 50 (@fig:ppm-crystal-over-melt).
- **The minerals.** We took 57, 28 and 15 percent, and we let them melt in the same shares.
- **The way.** We took one batch, and no crystal left the melt on its way to the sea floor. The people who measured the stones think that olivine did leave [@hertogen1985]. This makes all six elements a little richer and hardly changes the slope.
- **The sameness.** We took one rock, the same everywhere.

Each of them may be wrong by a little, and the distance of 15 percent has room for all of them.

## The one that does not fit {#sec:ppm-does-not-fit}

Now the second stone, 556-2-1. Over the chondrite it has 9.6 of cerium, 12.2 of neodymium, 14.6 of samarium, 14.8 of europium, 15.8 of ytterbium and 17.6 of lutetium. It *rises* to the right.

::: figure fig:ppm-does-not-fit {fig=e4-05-the-basalt-that-does-not-fit width=1}
Every model from the chondritic rock falls to the right, whatever the share is. The basalt rises. No share can turn one into the other. Data from [@hertogen1985], models computed.
:::

At 7 percent the distance is 65 percent. The best share is 15.5 percent, and there it is still 37. We can do better than to try. Look at @eq:ppm-batch. If two elements start with the same $C_0$, then their ratio in the melt is
$$ \frac{C_\mathrm{Ce}}{C_\mathrm{Yb}} = \frac{D_\mathrm{Yb} + F(1-D_\mathrm{Yb})}{D_\mathrm{Ce} + F(1-D_\mathrm{Ce})} . $$ {#eq:ppm-ratio}
Ytterbium has the larger $D$. So the upper sum is larger than the lower one for each $F$ below 1, and cerium is always ahead. A pattern that rises *cannot* come from a flat rock in this model. No choice of the share helps.

This is worth more than a fit. The fit of the first stone told us that our story is possible. The failure at the second one tells us that something in the story is *false* for it. And the pattern even says what. Light brothers are missing. Who takes the light ones out of a rock? You have seen it in @fig:ppm-what-the-crystals-keep: a melt does. So the rock of this basalt had given off a melt before.

::: example ex:ppm-melted-before (A rock that has melted before)
*Question.* First our mantle rock loses 5 percent as one batch. Then what is left melts again, 5 percent in one batch. What do cerium and ytterbium have?

*Work.* After the first melt the crystals keep $C_\mathrm{s} = D\,C$, with $C$ at 5 percent: for cerium $0.0212\times38.5 = 0.815$, and for ytterbium $0.1272\times15.8 = 2.01$. These are the new starts. The second melt has $0.815/0.0701 = 11.6$ and $2.01/0.171 = 11.8$.

*Check.* The rock lost more cerium than ytterbium, so the new pattern must be lower on the left than the first one. It is: 38.5 has become 11.6, and 15.8 only 11.8.

*What it means.* The slope has gone from 2.4 to 1.0. The distance to the basalt falls to 24 percent, and from a flat rock it was never below 37. The story of an earlier melt points in the right direction, but one batch is not enough.
:::

If the earlier melt left drop by drop (@eq:ppm-fractional), it took even more of the light ones. With 4.1 percent in this way and then a batch of 2.4 percent, the distance is 17 percent, nearly as good as for the first stone. Is this what happened? We have used two numbers more to fit it, so it had to get better. What we may say is this: *the mantle below hole 556 was poor in light rare earths before this basalt was born, as it is when a melt has left it.* The people who measured the stone also call its source depleted [@hertogen1985].

::: figure fig:ppm-melted-twice {fig=e4-05-melted-twice width=1}
The second basalt and three stories. A flat rock misses it. A rock that has lost a batch before comes nearer. A rock that lost its first melt drop by drop comes nearest. Models computed.
:::

::: misconception mis:ppm-good-fit-is-proof (A good fit is a proof)
*"The model gives the numbers of the stone, so this is how it was."* In @sec:ppm-what-it-does-not-say a whole valley of models gives the same numbers. A fit keeps a story in the game. A story leaves the game when it cannot fit, whatever you choose. So look for the measurement that could go wrong.
:::

::: check chk:ppm-two-basalts
1. A model gives twice the measured value for one element and half of it for another. What is the mean of the two misses, once in percent and once in logarithms? Which way of counting is fairer?
2. The cerium of 558-29-1 is measured to 3 percent. Would a better instrument bring the model at 7 percent nearer to this point?
3. A third basalt has 60 of cerium and 15 of ytterbium over the chondrite. Name two stories that give this, with one word each.
4. What would you have to know to choose one point of the valley in @fig:ppm-valley-of-pairs?
:::
