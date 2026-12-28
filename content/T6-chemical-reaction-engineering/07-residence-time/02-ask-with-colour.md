---
title: Ask the water with colour
---

You stand at the outlet pipe of a tank. Clear water comes out, litre after litre, and one litre looks like the next. Some of it came into the tank a minute ago, and some of it yesterday. You would like to stop a molecule and ask it: when did you come in?

Water does not answer. But you can send in a friend whom you will know again.

## One drop, or a new feed {#sec:rtd-pulse-and-step}

::: definition def:rtd-tracer-experiment (Tracer experiment) {lean="none: a definition"}
In a **tracer experiment** something that can be measured goes into the inlet of a vessel at a known time, and its concentration in the outlet is measured from then on. The thing that is added is the **tracer**. It moves as the liquid moves, it does not react, and it does not stick to the wall.
:::

A tracer can be a dye, a little salt or a gas that nothing touches. It takes the same way as the water in which it swims, so its time is the time of the water. There are two good ways to add it (@fig:rtd-pulse-and-step).

::: figure fig:rtd-pulse-and-step {fig=t6-07-pulse-and-step width=1}
Two ways to ask a vessel. With a pulse, all the tracer goes in at one moment. With a step, the feed has tracer in it from one moment on, and it stays like this.
:::

*A pulse.* All the tracer goes in at once, within a time that is short beside the space time. After that the feed is clear again. All marked molecules have started their clocks together. What comes out in the third minute has stayed for three minutes.

*A step.* From one moment on the feed has a colour, and it keeps it. Then the outlet gets darker step by step, until it is as dark as the feed. What is dark in the outlet after three minutes has stayed for *at most* three minutes.

The pulse needs little tracer and shows the crowd at a glance. The step needs more, but you know from the feed how dark the outlet will be at the end. You can also do the step backwards: first a coloured feed for a long time, and then a clear one. The pot under the tap was a tank that got its pulse at the start.

## From colour to E {#sec:rtd-colour-to-e}

A pump sends 2 L of water in a minute through a small tank. At time zero 80 g of salt, dissolved in a cup of water, go in at once. Each minute somebody measures how much salt is in a litre of the outlet. The numbers are invented, so that they can be reckoned by hand.

| $t$, min | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $c$, g/L | 0 | 6 | 10 | 8 | 6 | 4 | 3 | 2 | 1 | 0 |

The curve of $c$ has the right form already. But it depends on how much salt you took. With 160 g each number would be twice as large, and the tank would still be the same tank. We want a curve of the tank and not of the cup. So we divide by the area under the curve.

The area is found with strips one minute wide. Each strip has the mean of its two heights. When the first and the last number are zero, this comes to the plain sum of all the numbers: $6+10+8+6+4+3+2+1 = 40$. So the area is 40 g min/L. Divide each number by it, and the area of the new curve is 1 (@fig:rtd-colour-to-e).

::: figure fig:rtd-colour-to-e {fig=t6-07-colour-to-e width=1}
The same curve twice. On the left it counts salt. On the right each height is divided by the area, and the new curve counts shares of a crowd. Its unit is one over a minute.
:::

::: definition def:rtd-distribution (Residence time distribution) {lean="none: a definition of a density with the area one"}
The **residence time distribution** $E(t)$ of a vessel is the curve for which the area between two times is the share of the molecules that stay for a time between them. The whole area under it is 1. From a pulse it is
$$ E(t) = \frac{c(t)}{\displaystyle\int_0^\infty c\,\mathrm{d}t} . $$ {#eq:rtd-e}
:::

The largest value of our curve is $10/40 = 0.25$ per minute. This does *not* say that a quarter of the salt comes out at two minutes. At a single moment nothing comes out, because a moment has no width. It says: near two minutes a quarter of all the salt comes out *in each minute*. A share is always an area, a height times a width.

::: figure fig:rtd-pulse-runs {fig=t6-07-pulse-runs width=1 interactive=rtd-pulse-runs}
One pulse through three vessels with the same space time. The shaded part has left after half of this time. The tube is ideal and has no crowd: all molecules leave together.
:::

## Did all of it come out? {#sec:rtd-found}

The area has a second use. In each minute 2 L leave, and a litre carries $c$ grams. So the salt that came out is the flow times the area:
$$ m_\text{found} = \dot V\int_0^\infty c\,\mathrm{d}t = \qty{2}{L/min}\times\qty{40}{g.min/L} = \qty{80}{g} . $$ {#eq:rtd-found}

Eighty grams went in, and eighty came out. This is the balance of the salt, and it is the first thing to look at after each test. A curve from which half of the salt is missing can look lovely. It is still the curve of something else: the salt sank to the floor, or the flow meter lied, or the record stopped too early. We shall meet such a curve that was really measured (@sec:rtd-sheffield).

::: pitfall pit:rtd-divide-by-what (Divide by the salt that came out, or by the salt that went in?)
@eq:rtd-e divides by the area that you *measured*. So each $E(t)$ gets the area 1, also when half of the salt is lost. The division hides the loss. Compute @eq:rtd-found first, and write the share that was found beside the curve.
:::

## Count the ones who have left {#sec:rtd-f}

Often the question is not "how many leave near two minutes" but "how many have left by then". For this you add up the area from the left. The sum has a sign of its own:
$$ F(t) = \int_0^t E\,\mathrm{d}t . $$ {#eq:rtd-f}
$F(t)$ is the share of the molecules whose residence time is shorter than $t$. It starts at 0, it never falls, and it ends at 1.

::: example ex:rtd-from-e-to-f (Add the strips)
*What we know.* The ten numbers of $E(t)$, in $\mathrm{min^{-1}}$. A strip from one minute to the next has the mean of its two heights.

| $t$, min | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $E(t)$ | 0 | 0.150 | 0.250 | 0.200 | 0.150 | 0.100 | 0.075 | 0.050 | 0.025 | 0 |
| $F(t)$ | 0 | 0.075 | 0.275 | 0.500 | 0.675 | 0.800 | 0.888 | 0.950 | 0.988 | 1 |

*One step.* From two to three minutes the strip is $(0.250+0.200)/2 = 0.225$. So $F$ goes from 0.275 to 0.500.

*Read it.* Half of the salt has left after three minutes. After seven minutes 95 percent have left, and a twentieth is still on its way.

*Look back.* The steepest part of $F(t)$ lies where $E(t)$ is highest, between one and three minutes. This must be so, because $E(t)$ is the slope of $F(t)$.
:::

::: figure fig:rtd-e-and-f {fig=t6-07-e-and-f width=1}
Both curves of the invented pulse. What is an area on the left is a height on the right. The pale area above $F(t)$ is the mean time, and the next section shows why.
:::

A step gives $F(t)$ straight away, without any adding. If the feed has the concentration $c_0$ from time zero on, then $F(t) = c(t)/c_0$ in the outlet: what is dark there came in after the change, so its stay is shorter than $t$. The curve $E(t)$ is then the slope of a measured curve, and slopes of measured curves tremble. So take a pulse if you want $E(t)$, and a step if you want $F(t)$ [@davis2003].

::: figure fig:rtd-check-read-f {fig=t6-07-check-read-f width=1}
For the second question below. A curve $F(t)$ to read.
:::

::: check chk:ask-with-colour
1. In our test somebody uses 40 g of salt in place of 80 g. What happens to $c(t)$, to the area, to $E(t)$ and to $F(t)$?
2. Read from @fig:rtd-check-read-f: which share has left after 10 minutes? Which share leaves between 10 and 20 minutes? After what time has half of it left?
3. A dye sticks to the wall of the vessel and comes off again slowly. How does this change the curve? Would you still believe it?
:::
