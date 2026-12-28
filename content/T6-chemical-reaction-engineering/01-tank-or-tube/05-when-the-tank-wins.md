---
title: When the tank wins
---

A yeast dough does nothing for an hour, and then it grows faster and faster. The more yeast there is, the more yeast is made. Would you let such a reaction begin in clean flour and water again and again, or would you keep some old dough and throw the new flour into it?

## A reaction that makes its own helper {#sec:tnk-valley}

Bakers have kept old dough for thousands of years. It is a stirred tank with a spoon for a stirrer. What they feel in their hands is the condition of @prop:tnk-tube-needs-less, and here it fails.

Take a reaction in which the product helps: A meets a B and becomes a second B. Its rate is $r = k\,c_\mathrm{A}c_\mathrm{B}$. At the start there is much A and hardly any B, so it is slow. At the end there is much B and hardly any A, so it is slow again. In between it runs. You know this as *autocatalysis* (@def:osc-autocatalysis).

What does $1/r$ look like then? It begins high, falls, and climbs again. The curve has a valley.

::: figure fig:tnk-valley-in-the-curve {fig=t6-01-valley-in-the-curve width=1}
The curve of an invented reaction that makes its own helper. One percent of the feed is B already. To reach half conversion, the block of the tank has the area 2.0. Only the tube must also climb the hill over it, and this brings the tube to 4.6. The top of the hill is far outside the picture, at 100.
:::

The tube has to take each slice through the slow start. Every slice comes in with hardly any helper and must wait until it has made some. The tank never starts. It has been in the middle of the reaction since yesterday, and each fresh drop falls into a mixture that is full of helpers. The same mixing that we called a waste is the best thing that can happen here.

::: example ex:tnk-its-own-helper (Which vessel for a reaction that helps itself?)
*What we know.* A and B together have the concentration $C$, and 99 percent of the feed is A. The numbers are areas under the curve of @fig:tnk-valley-in-the-curve, in units of $1/(kC)$.

| Conversion | One tank | One tube |
| --: | --: | --: |
| 0.1 | 1.02 | 2.49 |
| 0.5 | 1.98 | 4.62 |
| 0.8 | 4.99 | 5.99 |
| 0.9 | 9.99 | 6.80 |

*For half conversion* the tube must be 2.3 times as large as the tank.

*For 90 percent* the tube is the smaller one. The two are equal at 84 percent.

*Look back.* A sentence like "a tube is better than a tank" has no meaning without a rate and a conversion. Here the tank wins the first part of the way and the tube the last one. This asks for a trick.
:::

## First a tank, then a tube {#sec:tnk-first-tank-then-tube}

Why choose? Let the tank do what the tank does best, and send its outlet into a tube.

::: figure fig:tnk-tank-then-tube {fig=t6-01-tank-then-tube width=1}
A tank brings the stream to the bottom of the valley in one step. From there the curve goes up, and this is the land of the tube. The hill at the left is in neither area.
:::

The tank works at one point of the curve. So put this point where the reaction is fastest, at the bottom of the valley. In our example this is at a conversion of 0.495, where A and B are equal. The tank needs 1.96. The tube takes over at 0.495 and goes on to 0.9 with 2.21. Together they need 4.17, less than half of one tank and about six tenths of one tube.

::: derivation der:tnk-best-cut (Why the cut belongs at the bottom of the valley) {lean="none: a comparison of areas"}
Move the cut a little to the right of the bottom. The tube loses a thin strip with the height of the curve there. But the whole block of the tank gets higher, over its full width, and it gets the strip as well. So the sum grows.

Move it a little to the left. The block gets narrower by a strip, and the tube gets this strip back at nearly the same height. But the block also gets higher, because the curve goes up to the left. The sum grows again. At the bottom neither move helps.
:::

::: figure fig:tnk-place-the-cut {fig=t6-01-place-the-cut width=1 interactive=tnk-place-the-cut}
Both vessels together, for 90 percent at the end, against the place of the cut. The curve is flat in the middle, so the tank does not have to hit the best point.
:::

The flat floor of @fig:tnk-place-the-cut is good news. A plant never knows its rate to the last digit. Any cut between 0.3 and 0.65 costs at most 6 percent more than the best one. Look for such flat places in every calculation. They tell you where you can stop calculating.

There is a second trick, and it needs only a pump. Take some of the product and lead it back to the inlet of the tube. Then the fresh feed meets its helpers at the door. Such a *recycle* is in Volume T1 (@sec:rec-way-back), and it turns a tube step by step into a tank. The more you lead back, the better all of it is mixed.

## A reactant that is in its own way {#sec:tnk-in-its-own-way}

A valley can also come from the other side. Some reactions run on the surface of a catalyst, where A must lie beside another substance. A little A is good. With much A the whole surface is full of it, and the partner finds no place. Then less A means more speed.

::: figure fig:tnk-slowed-by-itself {fig=t6-01-slowed-by-itself width=1}
A reactant that is in its own way. Left: on its way from the feed the mixture gets faster, until a fifth of the A is left. Right: the same reaction as a curve of $c_0/r$. Up to 80 percent the curve falls, and the tank is the smaller vessel.
:::

In this invented example the rate is $r = kc/(1+Kc)^2$, with $Kc_0 = 5$. A tank to 80 percent needs 16.0, a tube 21.6, in units of $1/k$. A tank works in the thin mixture of its outlet, and here thin is fast. If you go on to 95 percent, the tube is better again, and a tank with a tube behind it beats both.

How would you find such a thing if nobody told you? You would see that a thinner feed reacts better. If an operator says "it runs best when we give it a bit less", take a pencil and draw $1/r$.

::: check chk:when-the-tank-wins
1. In @fig:tnk-tank-then-tube, what happens to the block of the tank if the feed has 10 percent of B and not 1?
2. A tube runs a reaction that makes its own helper, and there is no B at all in the feed. What does it do? And a tank that was started with some B?
3. For which conversions would you use only one tank in the example with the helper?
:::
