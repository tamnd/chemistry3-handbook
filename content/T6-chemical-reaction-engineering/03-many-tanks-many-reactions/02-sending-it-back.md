---
title: Sending it back
---

A row of tanks makes a tank more like a tube. A pump can do the opposite. Take the stream at the end of a tube, split it, and send a part of it back to the inlet. This is a *recycle* (@def:rec-recycle), and the pipe that carries it is a loop.

::: figure fig:sel-loop {fig=t6-03-loop width=1}
A tube with a loop. For each litre that leaves, $R_\mathrm{b}$ litres go back. The numbers are for $R_\mathrm{b} = 1$ and two chances. The fresh feed is thinned at the door, as in a tank. Not to scale.
:::

We count the loop by its [recycle ratio]{.idx} $R_\mathrm{b}$. It says how many litres go back for each litre that leaves for good. With $R_\mathrm{b} = 0$ there is no loop. With $R_\mathrm{b} = 3$ the tube carries four litres, and three of them have been there before.

## What the loop does to the tube {#sec:sel-loop-does}

Two things happen at once. The feed meets old, poor liquid at the door, so the tube starts at a lower level of A. And the tube carries more flow, so each litre has less time on its way through. A litre can come round again, but it does so together with fresh feed.

::: derivation der:sel-loop (A tube with a loop, first order) {lean="none: one balance at the mixing point and the formula of the tube"}
Write $s$ for the share of A that is left at the outlet, and call the feed 1.

*At the door* one litre of feed meets $R_\mathrm{b}$ litres of outlet. The mixture has the share
$$ s_\mathrm{in} = \frac{1 + R_\mathrm{b}\,s}{1 + R_\mathrm{b}}. $$ {#eq:sel-door}

*In the tube* the flow is $1 + R_\mathrm{b}$ times as large, so one passage has $k\tau/(1 + R_\mathrm{b})$ chances. Here $\tau$ is the volume divided by the *fresh* feed, as always. By @eq:tnk-tube-first
$$ s = s_\mathrm{in}\,\mathrm{e}^{-k\tau/(1 + R_\mathrm{b})}. $$

*Put the first into the second,* and solve for $s = 1 - X$:
$$ 1 - X = \frac{1}{(1 + R_\mathrm{b})\,\mathrm{e}^{k\tau/(1 + R_\mathrm{b})} - R_\mathrm{b}}. $$ {#eq:sel-loop}
:::

::: example ex:sel-loop (A loop of one, three and ten)
*What we know.* First order, $k\tau = 2$, and a loop with $R_\mathrm{b} = 1$. What is the conversion?

*One passage* has $2/2 = 1$ chance, and $\mathrm{e}^1 = 2.718$. So $1 - X = 1/(2 \times 2.718 - 1) = 0.225$, and $X = 0.775$.

*At the door* the share of A is $(1 + 0.225)/2 = 0.61$. The feed has lost more than a third of its richness before it has reacted at all.

| $R_\mathrm{b}$ | 0 | 1 | 3 | 10 | 100 | tank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $X$ | 0.865 | 0.775 | 0.722 | 0.687 | 0.669 | 0.667 |

*Look back.* The row ends at the tank, as it must. A liquid that runs round a hundred times before it leaves is mixed, and no stirrer is needed.
:::

::: pitfall pit:sel-two-flows (Which flow is in the space time?)
In a loop the pipe carries more than the plant receives. Here $\tau$ is the volume divided by the *fresh* feed. If you divide by the flow *inside* the tube, you get the time of one passage, which is $\tau/(1 + R_\mathrm{b})$. Say which one you mean, or the next reader will be wrong by a factor.
:::

::: figure fig:sel-loop-to-tank {fig=t6-03-loop-to-tank width=1}
The conversion of a tube with a loop, for two chances. The more goes back, the closer it comes to a tank. The squares are the values of @ex:sel-loop.
:::

So for a reaction that gets slower as A gets less, *a loop of unseparated outlet costs conversion*. It never brings any. It is easy to expect the opposite: what has not reacted gets a second chance, so more must react. But the second chance is not free. It takes the place of fresh feed in the same tube.

## When a loop pays {#sec:sel-loop-pays}

Then why do people build them? There are three good reasons.

*The reaction makes its own helper.* A tube without a loop starves at its door, because the feed brings no helper (@sec:tnk-valley). A loop brings some. In the example of Chapter 1, with 1 percent of helper in the feed and 90 percent at the end, the tube needs 6.8 units. With a loop of 0.4 it needs 4.5. With a loop of 5 it needs 6.6, for then it is on its way to a tank, which needs 10. So there is a best loop, and it is a small one. A tank with a tube behind it is a little better still, with 4.2.

*The heat must go.* If the feed is thinned with liquid that has reacted already, less heat is made in each metre, and the fast flow carries it to the wall. Chapter 4 uses this.

*The passage must be small and the flow large.* In a laboratory such a loop gives the rate at one concentration, as a tank does. Chapter 2 needed exactly this for grains (@sec:rfd-thin-bed).

### Two loops that look the same

In this section the *whole* outlet goes round, with all its B. In a plant for ammonia the product is taken out first, and only what has not reacted goes back (@sec:rec-way-back). That is another machine. The A in such a loop is as good as fresh A, and nothing old thins the feed. Section 3.6 comes back to it.

::: figure fig:sel-check-loop {fig=t6-03-check-loop width=1}
Check question. The share of A along the tube, for a loop of 0, of 3 and of 30. All three tubes have two chances. Which curve belongs to which loop?
:::

::: check chk:sel-loop
1. Answer the question of @fig:sel-check-loop. What tells you the loop, the start of the curve or its slope?
2. A tube with a loop of 1 reaches 77.5 percent. A row of how many equal tanks does about the same? Use the table in @ex:sel-one-two-many.
3. A plant sends half of its outlet back "so that the rest of A can react as well". What do you ask first?
:::
