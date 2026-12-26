---
title: The side road
---

The shower is too hot. You do not run into the cellar to change the boiler. You let a little cold water in, past the boiler, and it meets the hot water in front of your hand. What have you done? You have built a side road.

## Past the box {#sec:rec-past-the-box}

::: definition def:rec-bypass (Bypass) {lean="none: a definition of a word, with nothing to prove"}
A **bypass** is a part of a stream that is led past a box and is mixed with what comes out of the box.
:::

::: figure fig:rec-side-road {fig=t1-05-side-road width=1}
A cold coil dries air, and a part of the air goes past it. Behind the coil both parts meet. The numbers are grams of water for each kilogram of dry air.
:::

Why would anybody send something past a box that was built for it? Because most boxes have one thing that they do well. A cold coil dries the air as far as its cold allows. It does not stop half way because you ask it to. If you need air that is half dry, let the coil do its whole work on a part of the air, and mix in the rest (@fig:rec-side-road).

It is also quick. A valve in a side road acts in a second. A coil, a boiler or a reactor needs minutes until it has found its new rest.

You have solved such a plant already. In the juice plant of Chapter 3, 124 of 1000 kg went past the evaporator, and they brought the smell of fresh fruit with them. There we started with the line round the whole. Now we can do it faster.

## The lever {#sec:rec-lever}

::: example ex:rec-air-side-road (How much air goes past the coil?)
*The question.* On a warm, damp day a room gets air with 18.8 g of water for each kilogram of dry air. The cold coil leaves 7.6 g in it. The room should have 12.0 g. What share of the air goes past the coil? The numbers are ours.

*Basis:* 1 kg of dry air. Dry air passes both roads and does not change, so we count with it. The share $b$ goes past the coil.

*Water at the mixing point:*
$$ \qty{18.8}{}\,b + \qty{7.6}{}\,(1 - b) = \qty{12.0}{} . $$

*Solve it:*
$$ b = \frac{\qty{12.0}{} - \qty{7.6}{}}{\qty{18.8}{} - \qty{7.6}{}} = \frac{\qty{4.4}{}}{\qty{11.2}{}} = \qty{0.393}{} . $$

*Check with the line round the whole,* which we have not used. The coil takes $18.8 - 7.6 = 11.2$ g from each kilogram that it sees, and it sees 0.607 kg. That is 6.8 g. In the whole, $18.8 - 12.0 = 6.8$ g have gone. It agrees.
:::

So 39 percent of the air goes past. Does the fraction look familiar? The upper part is the way from the dry air to your target. The lower part is the way from the dry air to the damp air.

::: figure fig:rec-side-road-as-a-lever {fig=t1-05-side-road-as-a-lever width=1}
The same sum as a seesaw. The damp air sits at one end and the dry air at the other, and the target is where the beam rests. The heavier side has the shorter arm.
:::

Think of a seesaw in a playground (@fig:rec-side-road-as-a-lever). A light child sits far out, a heavy one close to the middle, and the beam is level. Here the two children are the two streams. The target lies closer to the dry air, so there is more dry air. This rule works each time two streams mix, whatever you count: sugar, salt, argon. For warm and cold water it works with the temperature, as long as both are the same liquid and no heat gets lost.

It also tells you what is *not* possible. The mixture always lies between the two ends. If the room should have 6 g, no side road in the world helps you. You need a colder coil.

## Back, past, away {#sec:rec-three-roads}

::: figure fig:rec-three-roads-compared {fig=t1-05-three-roads-compared width=1}
Three branches that look alike. The recycle goes back, the bypass goes past, the purge goes away.
:::

At a branch in a pipe you cannot see what it is good for. Follow the arrow to its end (@fig:rec-three-roads-compared). Does it come back to a point *before* the box? Then it is a recycle, and you ask what piles up. Does it meet the stream *behind* the box? Then it is a bypass. Nothing piles up in it, because nothing goes round. You ask for the lever. Does it leave and never return? Then it is a purge, and you ask what leaves with it.

One stream can have two of these names. If the purge of one plant goes as feed to the next one, it depends on where you drew your line.

::: figure fig:rec-check-lever {fig=t1-05-check-lever width=1}
Check question. Well water is too salty. A fine filter takes nearly all of the salt out, and a part of the water goes past it. How much?
:::

::: check chk:rec-side-road
1. Read the numbers in @fig:rec-check-lever. What share of the water goes past the filter?
2. A quarter of the feed goes past a reactor that uses 20 percent of what it sees. What share of the whole feed is used?
3. In @ex:rec-air-side-road the target is 9 g. Does more air go past the coil then, or less? Answer without a sum, and then compute it.
4. Why is there no danger that argon piles up in a bypass?
:::
