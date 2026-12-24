---
title: Lines That Break
---

A plot that is no line at all is a gift. A straight line says "nothing changed from guest to guest". A bend says "somewhere between these two guests something did change", and that is news. In this section you learn to read two kinds of bend. They look like a valley and like a hill, and they mean opposite things.

## A plot like a U {#sec:ham-u-shape}

Go back to the benzyl chlorides. This time there is hydroxide in the water, 0.10 mol/L of potassium hydroxide, at 30 °C [@nbs1951]. Hydroxide is a strong nucleophile. Everything else is as before.

::: example ex:ham-u-shape
**Down and up again.** *The constants are, in $10^{-6}$ s⁻¹: p-$\ce{CH3}$ 9.7, m-$\ce{CH3}$ 4.7, no guest 5.2, p-$\ce{Br}$ 5.7, m-$\ce{Br}$ 2.8, m-$\ce{CN}$ 5.5, p-$\ce{CN}$ 7.2. Compute $k/k_0$. Does the reaction like guests that push or guests that pull?*

*Solution.* From left to right on the ruler: 1.87, 0.90, 1, 1.10, 0.54, 1.06, 1.38. The *para* methyl group speeds the reaction up, and so does *para* cyano. *Meta* bromo slows it down. The answer is "both kinds".

*Check.* The largest and the smallest number differ by a factor of only 3.5. With water at 60 °C the same guests spread over a factor of 69. A small spread can be a sign that two effects work against each other.
:::

::: figure fig:ham-benzyl-hydroxide {fig=o3-07-benzyl-chlorides-with-hydroxide width=1}
Seven benzyl chlorides with hydroxide, at 30 °C. Pushing guests are fast, pulling guests are fast, and the slowest one stands between them.
:::

One line through @fig:ham-benzyl-hydroxide is nonsense. A sheet will give you a slope if you ask for it, and the slope means nothing.

## Two ways side by side {#sec:ham-side-by-side}

What could make such a U? Suppose a molecule has *two* ways to the product. On the first way the chlorine leaves first, a plus grows, and pushing guests help. On the second way the partner comes in with its pair before the chlorine has gone, and pulling guests help. Each molecule takes the way that is lower for it.

The two rates *add*, because each way brings product independently of the other. And when you add two numbers, the larger one decides.

::: figure fig:ham-two-ways {fig=o3-07-two-ways-add width=1 interactive=ham-bend-builder}
A model. Two ways side by side, with slopes of −2 and +1. Their sum follows the higher line, and the plot bends upwards. In the digital book you set the two slopes, and you choose whether the two stand side by side or in a row.
:::

So where the lines cross, the plot turns from one slope to the other, and it is always the *steeper way up* that takes over. The bend opens upwards, like a valley or a smile (@fig:ham-two-ways). Each arm belongs to another mechanism.

## Two steps in a row {#sec:ham-in-a-row}

Now the other case. There is one way, and it has two steps, one after the other. The first step is helped by pulling guests, and the second by pushing ones. At a given guest, one of the two is slow and holds up everything behind it.

Here it is not the rates that add but the *waiting times*. The whole trip takes the time of the first step plus the time of the second (@sec:nev-two-ends). When you add two waiting times, the longer one decides, and this is the *slower* step.

::: figure fig:ham-in-a-row {fig=o3-07-two-steps-in-a-row width=1}
A model. Two steps in a row, with slopes of +2 and −1. The rate follows the lower line, and the plot bends downwards. The mechanism is the same at each point. Only the slow step has changed.
:::

The bend opens downwards, like a hill or a frown (@fig:ham-in-a-row). You have met this shape before. An imine forms fastest near pH 5, because attack and loss of water stand in a row and change places as the slow step (@sec:imi-top).

::: law law:ham-bends (Two bends) {lean="none: a rule for two model cases, with its exceptions in the text"}
Let a Hammett plot be made with the right ruler, and with *meta* and *para* guests only.

- If it bends *upwards*, two ways compete, and the faster one wins at each end: the **mechanism** changes.
- If it bends *downwards*, two steps stand in a row, and the slower one holds the rate at each end: the **slow step** changes, and the mechanism can be the same.
:::

You do not have to learn this by heart. Ask "do rates add, or do times add?", and draw two crossing lines. Side by side: go along the top. In a row: go along the bottom.

## A bend that is no bend {#sec:ham-false-bend}

Before you call a curved plot a new mechanism, go through three questions.

1. **Is it the ruler?** If a plus grows beside the ring, pushing guests in *para* stand far above the line with σ. A plot with a negative slope then looks as if it bent upwards at the left end. Mark the *meta* points in one colour. If they lie on one line from end to end, only the ruler is wrong.
2. **Is it one point?** Take away the point at the end. Does the bend go away with it?
3. **Is it only two shades of one way?** This is the hard one. On a road where the partner comes in while the other group leaves, the pass can shift from guest to guest: with a pushing guest the leaving is ahead, with a pulling guest the coming is ahead (@sec:hil-between-two-passes). No second road opens, and yet the slope changes. The plot bends upwards all the same.

Try the three questions on our U. *Question 1.* The *meta* points go down from +0 to 0.39 and up again to 0.57, so the ruler is not the whole story. *Question 2.* The left arm is the *para* methyl group and nothing else. *Question 3.* Here the old table helps. It has the same chlorides without hydroxide at 30 °C. Water by itself takes *para* methyl away with $2.9 \times 10^{-6}$ s⁻¹, and the plain chloride with $0.37 \times 10^{-6}$ s⁻¹. If this way stays open beside the hydroxide, we can subtract it. What is left for hydroxide is 6.8 for *para* methyl and 4.8 for the plain one, so the ratio falls from 1.87 to 1.41.

Two ways are there, then, and they explain a part of the left arm. The rest of it is still there after the subtraction. Whether this rest is a third way or a pass that shifts, these seven numbers do not say. We leave the question open. An honest "we do not know" is a proper result of a Hammett plot, and you will need more than one kind of evidence to get further. The next chapter has some.

::: figure fig:ham-check-bend {fig=o3-07-check-up-or-down width=1}
Four plots for @chk:ham-bends, drawn as a model. Filled points are *meta* guests, open ones are *para* guests.
:::

::: check chk:ham-bends
1. For each plot of @fig:ham-check-bend: is it a new mechanism, a new slow step, a wrong ruler, or one point that spoils a line?
2. Two ways have the slopes −3 and −1 and cross at $\sigma = 0.2$. Which way wins at $\sigma = 0.7$? Does the plot bend upwards or downwards?
3. Two steps in a row have the slopes +2 and +0.5. Which one is slow for guests that push?
4. Can a plot with a bend upwards belong to a reaction in which every molecule goes the same way?
5. A plot has four points, and the last one lies high. Which experiment would you do first?
:::
