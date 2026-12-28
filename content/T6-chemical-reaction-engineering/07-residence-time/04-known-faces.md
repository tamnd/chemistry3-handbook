---
title: Four faces to know
---

A birdwatcher does not measure each bird. She has seen a swallow often enough, and a glance at the tail is all she needs. Curves of vessels are like this. There are four that you should know by sight, and each of them comes from a simple story.

## The tank forgets {#sec:rtd-tank-forgets}

In an ideal tank the stirrer does not know who came first. A molecule that has been in for an hour stands beside one that came in just now, and both have the same chance to be at the outlet in the next second. How large is this chance? In a second the share $\dot V/V = 1/\tau$ of the content leaves. So for each molecule the chance is $1/\tau$ in each second, again and again, as if it had no past. It is the lottery in which the five molecules of @fig:tnk-way-of-five-molecules took part, and the die of @lab:tnk-a-die-for-a-vessel plays it too. Did you write down your longest story there? The throws of all stories in one picture make the curve that now follows: many short ones, and a few that do not want to end.

::: derivation der:rtd-tank-curve (The curve of the stirred tank) {lean="none: the washed-out tank of T1, divided by its area"}
1. A pulse makes the tank dark at once, with the concentration $c_0$. After that the feed is clear. This is a tank that is washed out, so $c = c_0\,\mathrm{e}^{-t/\tau}$ (@thm:tim-washout).
2. The area under this curve is $c_0\tau$. A block with the height $c_0$ and the width $\tau$ is just as large.
3. Divide by the area:
$$ E(t) = \frac{1}{\tau}\,\mathrm{e}^{-t/\tau} , \qquad F(t) = 1-\mathrm{e}^{-t/\tau} . $$ {#eq:rtd-tank}
4. The mean is $\tau$, as @prop:rtd-mean-is-space-time asks. The standard deviation is $\tau$ as well. This is why $\sigma^2/\bar t^{\,2}$ is 1 for a tank.
:::

The highest point of this curve is at the start. *The most common stay in a stirred tank is no stay at all.* This sounds mad, and still it is what happened in the pot under the tap: the outlet was darkest in the first second.

::: example ex:rtd-gone-after-one (Is the old water gone after one space time?)
*What we know.* A stirred tank. We want the share that has left after one, two and three space times.

*What we compute.* $F(\tau) = 1-\mathrm{e}^{-1} = 0.632$. After $2\tau$ it is 0.865, and after $3\tau$ it is 0.950.

*What is left?* After one space time 37 of a hundred molecules of the old water are still there. After three, five of them are. To get below one in a hundred you need $4.6\,\tau$.

*Look back.* As much new water as the tank can hold has run in after one $\tau$. If it had pushed the old water out in front of it, none of the old would be left. In the tank a part of the new water leaves in place of the old. The space time is the time for which the *pump* has moved one volume. It is not the time after which the vessel is fresh.
:::

## A row of tanks {#sec:rtd-row}

Send the outlet of one tank into the next. Now the shortest way is no longer free. A molecule that is lucky in the first tank must be lucky in the second one too, and it is rarely lucky many times. The same holds for bad luck. So the curve starts at zero, it makes a hill, and the hill gets narrower with each tank that you add.

| Tanks in the row, one $\tau$ for all | Out at $\tau/2$ | Out at $\tau$ | Out at $2\tau$ | Out at $3\tau$ |
| :-- | --: | --: | --: | --: |
| 1 | 39 % | 63 % | 86 % | 95 % |
| 2 | 26 % | 59 % | 91 % | 98.3 % |
| 3 | 19 % | 58 % | 94 % | 99.4 % |
| 5 | 11 % | 56 % | 97 % | 99.9 % |
| 10 | 3 % | 54 % | 99.5 % | 100 % |

Read the second column of numbers from top to bottom: 39, 26, 19, 11, 3. This is what a wall inside a tank is good for. It cuts off the early ones. The spread shrinks by a simple rule, $\sigma^2/\bar t^{\,2} = 1/N$ for $N$ equal tanks (@exr:rtd-two-in-a-row). Our invented pulse had 0.30. So it looks like a row of three tanks and a little. Chapter 8 makes a model of this.

## The tube remembers {#sec:rtd-tube}

In an ideal tube nobody overtakes. A pulse goes in as a thin slice, and it comes out as the same thin slice after the time $\tau$. The curve $E(t)$ is a needle at $\tau$, as thin and as high as you like, with the area 1. $F(t)$ is a stair: 0 before $\tau$ and 1 after it. The spread is zero. With each tank that you add to a row, the hill comes closer to this needle.

A long pipe with fast and wild flow comes close to it. The eddies mix the water across the pipe all the time, so each part of it is once in the middle and once at the edge, and the speeds even out.

## Slow water in a thin pipe {#sec:rtd-layered}

When the water in a pipe is slow, there are no eddies. It moves in smooth layers (@def:vsc-laminar). The layer at the wall sticks to it. The middle runs with twice the mean speed (@thm:vsc-pipe). A coloured slice does not stay a slice. It is drawn out into a long thin cap, with its tip in front and its edge still at the start (@fig:rtd-slow-pipe).

::: figure fig:rtd-slow-pipe {fig=t6-07-slow-pipe width=1}
A slice of colour in slow water. The tip has moved twice as far as the mean of the water. At the wall nothing has moved.
:::

So nothing comes out before $\tau/2$, because nothing is faster than the middle. Then the middle comes, all at once, and after it one ring after the other, slower and slower.

::: derivation der:rtd-layered-flow (The curve of a flow in layers) {lean="none: one substitution, with the speed profile of T2"}
1. A pipe has the length $L$ and the radius $R$. The layer at the distance $r$ from the middle has the speed $u = 2\bar u\,(1-r^2/R^2)$. Its time is $t = L/u$, and with $\tau = L/\bar u$ this is
$$ t = \frac{\tau}{2\,(1-r^2/R^2)} . $$
2. What has left before the time $t$ ran inside this $r$. The share of the *flow* inside $r$ is $\int_0^r u\,2\pi r\,\mathrm{d}r$ divided by $\pi R^2\bar u$. This gives $1-(1-r^2/R^2)^2$.
3. Put step 1 into it. $1-r^2/R^2$ is $\tau/(2t)$, so for $t\ge\tau/2$
$$ F(t) = 1-\frac{\tau^2}{4t^2} , \qquad E(t) = \frac{\mathrm{d}F}{\mathrm{d}t} = \frac{\tau^2}{2t^3} . $$ {#eq:rtd-layered}
Before $\tau/2$ both are zero.
4. *A test.* The mean is $\int_{\tau/2}^\infty t\,\tau^2/(2t^3)\,\mathrm{d}t = \frac{\tau^2}{2}\cdot\frac{2}{\tau} = \tau$. The rule holds.
:::

::: figure fig:rtd-layered-curve {fig=t6-07-layered-curve width=1}
The curve of the layered flow, with the tank and the tube beside it. It begins with its highest value, four times as high as the tank ever is.
:::

The story has a limit. It lets no molecule change its layer. In truth each one wanders sideways by diffusion (@sec:vsc-layers). In a pipe as thin as a hair a molecule has time to visit all the layers, and its speeds even out. Then the pipe is nearly a tube again. The layered curve is right for a pipe that is wide enough, or for a liquid that is thick enough, so that hardly anybody changes the layer on the way. Cold syrup in a pipe is an example. One look at step 3 also shows something odd: the squares of the times have no finite sum, because the layer at the wall never arrives. A real vessel has no such wall for ever.

## Where the most came out {#sec:rtd-most-at-one}

Now to the prediction. All three vessels have $\tau = \qty{60}{s}$, and you count at 59 seconds.

- *The tank:* $1-\mathrm{e}^{-59/60} = 0.63$. So 63 molecules are out.
- *The ideal tube:* none. They all come one second later.
- *The thin pipe:* $1-60^2/(4\times59^2) = 0.74$. So 74 molecules are out.

The thin pipe is the first. Many people choose the tank, since it lets some go at once. That is right for the first 30 seconds. Then the fast middle of the pipe arrives, and after 43 seconds the pipe is ahead. To let three quarters of the water leave before the mean, a tail must be long: the last quarter sticks near the wall and waits for so long that the mean is still 60 seconds.

::: figure fig:rtd-known-faces {fig=t6-07-known-faces width=1}
The four faces and two numbers for each. If you can draw this page from memory, you know the heart of this chapter.
:::

::: figure fig:rtd-check-name-the-face {fig=t6-07-check-name-the-face width=1}
For the first question below. Four curves have lost their names.
:::

::: check chk:known-faces
1. Give each curve in @fig:rtd-check-name-the-face its vessel: one tank, two tanks, thirty tanks, a slow flow in layers.
2. A molecule has been in a stirred tank for three space times. How long will it stay on average from now on? And a molecule in an ideal tube that has been in for half a space time?
3. Why can the curve of a real pipe with water never start before half of the space time, if the flow is in smooth layers?
:::
