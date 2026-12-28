---
title: Short cuts and dead corners
---

A tank as large as a house stands behind a factory. Its walls are of steel, and nobody has looked inside for eleven years. The product has been getting worse since spring. Has the stirrer lost a blade? Has sand filled the bottom? To find out one could stop the plant, empty the tank and send a trained person in with a lamp. Bad air in tanks has killed people, so nobody goes in before the air is measured (@sec:mbc-weigh-the-beer). A cupful of salt is cheaper, and nobody has to go in. (The tank is invented. The method is not.)

## The water that knows a way {#sec:rtd-short-cut}

Suppose that inlet and outlet lie too close together. Then a part of the stream runs straight across. It never meets the rest of the tank (@fig:rtd-short-cut). Engineers call this a *short cut*, or a short circuit.

::: figure fig:rtd-short-cut {fig=t6-07-short-cut width=1}
A tank with a short cut. One fifth of the stream is out at once. The other four fifths have the whole tank for themselves, and they stay longer than before.
:::

In the curve $E(t)$ a needle stands at the start. What does the mean do? Say that the share $\beta$ of the stream takes the short cut in no time. The rest, $1-\beta$, is a smaller stream for the same volume. Its own mean is therefore longer, $\tau/(1-\beta)$. Over all molecules we get
$$ \bar t = \beta\cdot 0 + (1-\beta)\cdot\frac{\tau}{1-\beta} = \tau . $$ {#eq:rtd-short-cut-mean}

The mean has not moved at all! What the fast ones save, the slow ones pay for. So anybody who looks only at the mean finds a healthy tank. The width tells the truth. A crowd in which one fifth leaves at once and the others wait longer is wider than the crowd of an ideal tank, and $\sigma^2/\bar t^{\,2}$ climbs above 1.

## The water that stands {#sec:rtd-dead}

The other fault is a place that the stream does not reach. Behind a pipe, under a plate, in a corner without a stirrer the water turns slowly round itself, or it lies under a layer of sand and does not move (@fig:rtd-dead-corner).

::: definition def:rtd-dead-zone (Dead zone)
A **dead zone** of a vessel is a part of its volume that exchanges so little with the stream that in the time of the process it counts as lost. In a corner it is also called a dead corner.
:::

::: figure fig:rtd-dead-corner {fig=t6-07-dead-corner width=1}
A tank with two dead corners. For the stream the tank has become smaller, and the curve falls faster.
:::

For the stream the tank is now smaller. If the share $\delta$ of the volume is dead, then only $V(1-\delta)$ takes part, and the mean of the test is $\tau(1-\delta)$. A tank with a dead quarter has a mean of $0.75\,\tau$. Here the mean is the witness and the shape of the curve is not. The curve is still a clean exponential, with a shorter time. If you did not know $\tau$, you would call this tank perfect.

The definition has the words *so little* in it, and they matter. No corner is dead for ever. A little dye creeps in, and hours later it creeps out again. If you wait long enough and your probe is good enough, all of it comes, and the mean is $\tau$ after all. Then the curve has a long, thin tail. In practice this tail lies below what the probe can see, or nobody waits for it. The mean that you *measure* is too short, and this is how a dead corner shows itself.

A dead corner can be worse than lost space. In a tank for milk or for drinking water it is a place where germs have time to grow. When a tank changes from one product to the next, the old product seeps out of the corner for days.

## Two faults, two places to look {#sec:rtd-two-faults}

Now let both come together. A share $\beta$ of the stream runs past, and a share $\delta$ of the volume stands still. The rest is stirred well. Then
$$ F(t) = \beta + (1-\beta)\left(1-\mathrm{e}^{-t/\tau'}\right) , \qquad \tau' = \tau\,\frac{1-\delta}{1-\beta} . $$ {#eq:rtd-two-faults}

::: figure fig:rtd-what-is-wrong {fig=t6-07-what-is-wrong width=1 interactive=rtd-what-is-wrong}
A tank with both faults. The height at the start is the short cut. The shaded area above the curve is the mean, and what is missing to 1 is the dead part.
:::

Look at $\tau'$, the time with which the curve falls. The dead part makes it shorter, the short cut makes it longer. With $\beta = 0.25$ and $\delta = 0.25$ the two cancel. The falling part of the curve looks like that of a healthy tank, though half of the story is wrong. So do not trust the slope by itself. The start gives the short cut, and the mean gives the dead part (@fig:rtd-what-is-wrong).

| What you see | What it may be | What to look at next |
| :-- | :-- | :-- |
| a peak or a step at the start | a short cut | how close inlet and outlet are |
| a mean shorter than $\tau$ | a dead zone, a record that is too short, a flow meter that shows too little | the share of the tracer that came out |
| two or more hills, evenly spaced | water that runs in a circle and passes the outlet again and again | the loop and its pump |
| a long thin tail | a corner that exchanges slowly, or tracer that sticks to the wall | a test with another tracer |
| too little tracer found | the record is too short, the flow or the zero is wrong, some of it was never mixed in | all of these, before you say anything about the vessel |

The last row is the first one to check. A curve with half of its tracer missing says little about the vessel.

## A record from Sheffield {#sec:rtd-sheffield}

It is time for a real one. At the University of Sheffield three people built a small stirred vessel for the lessons of their students. It holds a litre of water. The drawings, the program and the measured numbers of all tests are free for anybody [@bangert2026; @bangertdata2026]. For each test they poured 20 mL of salt water with 6.5 g of salt into the running vessel. A probe at the outlet read how well the water conducts.

::: figure fig:rtd-sheffield-one {fig=t6-07-sheffield-one width=1}
A real pulse in a stirred vessel of 973 mL, reckoned again from the free record [@bangertdata2026]. The clear water at the start is our zero.
:::

@fig:rtd-sheffield-one shows their test 1.1. The stirrer was small, 26 mm across, and made 100 turns a minute. Before you read on, look for what is wrong. The space time by the printed flow is 265 seconds. An ideal tank with all the salt starts at 6.7 g/L and falls gently.

The real curve jumps to 10 g/L within 20 seconds. This is more than the tank could show if the salt were mixed in. So for a moment the outlet saw salt that had not yet been spread through the vessel. After a minute only 2.4 g/L is left, and then a slow tail runs on for eight minutes. A peak and a tail: this is the picture of a short cut. The width agrees, $\sigma^2/\bar t^{\,2} = 1.25$ and more than 1.

But the mean is 112 seconds, 0.42 of the space time. And under the curve there is only 41 percent of the salt. Is half of the vessel dead? Not so fast. Where are the other 59 percent?

The three authors read the missing salt as a stream that ran past the vessel. There is something to be said against it. A stream that runs past the vessel still runs past the *probe*, and the salt in it is counted. They also write that their flow meter is probably wrong by a factor, which differs from unit to unit. Let us see how far this goes. The salt that was found is the flow multiplied by the area under the curve. The space time is the volume divided by the flow. If the true flow was larger than the printed one, then more salt was found, and the space time is shorter. With 0.53 L/min in place of the printed 0.22, all the salt is there, the space time is 110 seconds, and the mean fits it to two percent. One wrong number would explain both faults at once. We do not know that it was so. But before you blame a vessel, ask the meter.

::: example ex:rtd-found-again (Can the flow meter explain test 1.4 as well?)
*What we know.* The same vessel, 973 mL, now with 0.60 L/min by the meter. So $\tau = 0.973/0.60 = \qty{1.62}{min} = \qty{97.3}{s}$. The 6.5 g of salt were poured in. We take the first reading in clear water as zero and find an area of 310 g s/L and a mean of 91.6 s.

*The salt that was found.* The flow is 0.010 L/s. Multiplied by the area this is 3.10 g, and $3.10/6.5 = 0.48$. Half of the salt is missing.

*The mean.* $91.6/97.3 = 0.94$. This looks fine.

*Now try the meter.* To find all the salt, the flow would have to be 2.1 times as large. Then the space time would be 46 s, and the mean of 92 s would be twice as long as it can be. So a wrong flow cannot repair this test.

*What else?* The salt water was heavier than the water in the vessel, so a part of it may have sunk. But the outlet of this vessel lies at its base [@bangert2026]. Sunken salt comes out early there, and only what lies below the opening stays behind. This is a guess of ours, nobody looked. Or the probe did not show the true concentration.

*Look back.* With one number we would have been content: the mean was only six percent off. The second number shows that half of the salt is unaccounted for. *Give both numbers in each report, the share that was found and the mean.*
:::

There is one more trap in these files. The authors turn the reading of the probe into salt with a straight line. This line calls a reading zero that is a little *above* what the probe shows in clear water. In this way it cuts off the thin end of each tail. With their line test 1.4 has a mean of 72.6 seconds, with the clear water as zero it has 91.6. Nothing in the vessel has changed between these two numbers. In the data lab you can try it (@sec:rtd-data-lab).

None of this makes theirs a bad piece of work. They wrote down what they saw, they said that they doubted their meter, and they gave every number away. That is why we can find it out.

::: check chk:short-cuts-and-dead-corners
1. The mean of a test is equal to the space time, and all the tracer was found. Can the vessel still have a short cut? What would show it?
2. A step test gives $F = 0.15$ right after the start, and a mean of $0.8\,\tau$. How large are the short cut and the dead part in the model of @eq:rtd-two-faults?
3. A test finds 55 percent of the salt. Name three causes that have nothing to do with the vessel.
:::
