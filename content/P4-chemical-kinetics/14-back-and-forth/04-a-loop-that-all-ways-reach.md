---
title: A loop that all ways reach
---

What would a mixture need to find its swing again after a knock? Not a loop for each start, but one loop for all starts. Ways from outside must run inwards to it, and ways from inside must run outwards.

::: definition def:osc-limit-cycle (Limit cycle) {lean="none: a definition, with nothing to prove"}
A **limit cycle** is a closed loop that the ways near it approach in the course of time. The height and the period of the swing then belong to the mixture and not to its start.
:::

Does chemistry have such a thing? In 1974 Richard Field and Richard Noyes published a model with a limit cycle that comes from a real reaction [@field1974]. The reaction is the one of our record, and it bears the names of Belousov and Zhabotinsky.

## One round in words {#sec:osc-in-words}

Three hidden substances matter. You need their parts in the play more than their names.

- The *helper* makes more of itself, as B does in @sec:a-product-that-helps-itself. In the real mixture it is bromous acid, $\ce{HBrO2}$.
- The *brake* takes the helper away. In the real mixture it is bromide, $\ce{Br-}$.
- The *signal* is the catalyst in its changed form, and it is what you see or measure. The helper makes it, and it slowly makes new brake.

::: figure fig:osc-in-words {fig=p4-14-three-areas-of-the-model width=1}
One round in four cards. Start at 1 and follow the arrows.
:::

Look for the two things that the last sections asked for. Something helps itself: card 3. Something takes it away, and it comes *late*: the brake is made from the signal, and the signal is made by the helper. By the time the brake arrives, the helper has soared. If the brake came at once, the helper would never get far, and the mixture would settle.

## The model with two equations {#sec:osc-oregonator}

Field and Noyes wrote five steps for this play, with the three hidden substances X, Y and Z. The University of Oregon was their home, and the model is called the Oregonator [@field2007]. The brake answers fast to the other two, so one may put it in its steady state, as you did with a carrier in Chapter 10. Two equations stay:
$$ \varepsilon\,\frac{\mathrm{d}x}{\mathrm{d}\tau} = x\,(1-x) - f z\,\frac{x-q}{x+q}, \qquad \frac{\mathrm{d}z}{\mathrm{d}\tau} = x - z. $$ {#eq:osc-oregonator}

Here $x$ is the helper and $z$ the signal, both as pure numbers, and $\tau$ is a time without a unit. Take it apart.

- $x(1-x)$ is the S-curve of @sec:a-product-that-helps-itself: growth that ends.
- $f z (x-q)/(x+q)$ is what the brake takes. The brake itself is $y = f z/(x+q)$. While $y$ is larger than one, the helper falls. When it goes below one, the helper grows.
- $x - z$ says that the signal runs after the helper, about one unit of time behind.
- $\varepsilon$ is small, so $x$ changes fast and $z$ slowly.
- $f$ says how much new brake the signal makes. This is the number to play with.

We take $\varepsilon = 0.04$ and $q = 8\times10^{-4}$, as numbers of the model. The helper then runs through nearly three powers of ten.

::: figure fig:osc-model-time {fig=p4-14-model-against-time width=1}
Two rounds of the model with $f = 1$, on a scale of powers of ten. Follow the brake down its slope. When it goes through 1, the helper starts, and in about half a unit it has grown four hundred times.
:::

::: example ex:osc-oregonator (Rest, swing, rest)
For which $f$ does the model swing, and what is the period?

*At $f$ = 1.* A program goes forward in steps of 0.0004. From one rise of the signal to the next it takes 5.76 units. In a round the signal goes from 0.004 to 0.32 and back, and the helper from 0.0008 to 0.85.

*Other values.* The periods are 6.08 at $f$ = 0.6, 5.80 at 0.8, 5.76 at 1, 5.87 at 1.4 and 6.30 at 2. At $f$ = 0.50 the model goes to rest, and at 2.40 too.

*The edges.* The place of rest is where $x = z$ and nothing changes. Give the mixture a small push there and ask whether the push grows. It does between $f$ = 0.523 and $f$ = 2.338. Outside of these numbers the rest holds.

*Check.* Field gives the range for a model with a tiny $\varepsilon$ and a tiny $q$: from $\tfrac12$ to $1+\sqrt2 = 2.414$ [@field2007]. Our numbers lie a little inside this range. @exr:osc-edges-of-f derives them.
:::

What do the edges mean? With a small $f$ there is too little brake. The helper stays up, and so does the signal. With a large $f$ there is so much brake that the helper never gets off the ground. Only between them do the two take turns.

::: figure fig:osc-turn-f {fig=p4-14-turn-f width=1 interactive=turn-f}
The signal for three values of $f$. Turn $f$ yourself, slowly, and look for the two edges. The model stops swinging there, although nothing in its equations jumps.
:::

The edges have a surprise. At $f$ = 2.20 the swing is still large. At 2.30 it is four hundred times smaller, and at 2.40 the mixture is at rest. At the lower edge you find another one: at $f$ = 0.52 a mixture near rest stays at rest, and a mixture that starts far away swings with full height. One and the same mixture has two answers, and its past decides. So nobody should say "it does not swing" after one try.

## All ways lead there {#sec:osc-all-ways}

Now the test that Lotka's equations failed. Start the model inside the loop, outside it, far above and far below.

::: figure fig:osc-all-ways {fig=p4-14-all-ways-reach width=0.8}
Four starts, marked with dots, for $f = 1$. Each way meets the loop within less than one round and stays on it. The open ring is the place of rest. A start exactly there would stay, and any push drives it away.
:::

The loop has corners. That is because the two substances live at two speeds. @fig:osc-jumps shows how: the dashed curve has the points at which the helper does not change. Where the state sits on this curve, only the slow signal moves, and the state creeps along. At a bend of the curve there is nothing to hold it, and the helper jumps to the other branch.

::: figure fig:osc-jumps {fig=p4-14-fast-jumps-slow-ways width=0.8}
The loop follows the dashed curve slowly and jumps where the curve turns back. The creeping along the lower branch takes 4.8 of the 5.76 units.
:::

This also tells you what sets the period. It is the time that the brake needs to run down, and not the speed of the jump. If you want a faster clock, do something to the slow part.

## One push tells {#sec:osc-one-push}

How can you find out in a laboratory if a swing is a limit cycle? You cannot see its equations. But you can knock at the door.

::: figure fig:osc-one-push {fig=p4-14-one-push-tells width=1}
The same experiment with two models. After the push the left one swings on with a new height, for ever. The right one is late once and then does what it did before. Only the moments of its peaks have moved.
:::

::: algorithm alg:osc-push-test (The test with one push)
1. Record ten rounds without a touch. Note the height and the period.
2. Disturb the mixture once, by a small amount and in one moment.
3. Record twenty more rounds.
4. If the height and the period come back to the old values, the swing is a limit cycle. If both stay changed, each start has its own loop.
5. Repeat with a push in the other direction and at another moment of the round.
:::

In a closed vessel this has a catch. The fuel falls, so the height and the period change anyway. Compare with a second vessel that nobody has pushed.

And what does the model leave out? Much of the shape. Zhabotinsky says plainly that the first version of the model is no quantitative one and that it gives the form of the swings poorly [@zhabotinsky2007]. It is a model of *why*. It is not a model of *how much*, and we compare none of its numbers with the record.

::: check chk:a-loop-that-all-ways-reach
1. @fig:osc-check-cycle shows two mixtures, each with two starts. Which of them has a limit cycle?
2. The brake is at 60. In the model it falls by a factor of e in each unit of time. How long until the helper can grow?
3. You make the slow step of a real mixture twice as fast and leave the fast ones as they are. What do you expect of the period?
:::

::: figure fig:osc-check-cycle {fig=p4-14-check-limit-cycle width=1}
For question 1. The signal against the time in two mixtures of a model, with two starts each.
:::
