---
title: Built from ideal pieces
---

A child has a box with six kinds of wooden blocks and builds a castle with them. It is not a real castle, but you see where the gate is. An engineer has a box like that too. In it lie a tank, a tube, a short path, a dead corner, a side room and a loop.

## The box {#sec:mdl-the-box}

::: figure fig:mdl-pieces {fig=t6-08-pieces width=1}
Six ideal pieces. Under each stands what it does to a sharp pulse.
:::

Each piece leaves its own trace in the curve. With the pieces you build a vessel in your head that has the measured curve. Reports call this a *compartment model*. A review of the subject uses seven such pieces and shows how people combine them [@rodriguesrtd2021].

| You see in the curve | Piece | What it could be in steel |
| :-- | :-- | :-- |
| nothing at first, then a sharp start | a tube in front or behind | a long pipe between the vessel and the probe |
| a fall like an exponential | a stirred tank | the part that the stirrer reaches |
| a peak at once | a short path | inlet and outlet close together |
| a mean that is too short | a dead corner | sand on the floor, a pocket behind a plate |
| a long thin tail | a side room that exchanges slowly | a space under a plate, a layer of foam or slime |
| several hills at equal distances | a loop | a pump that sends water round |

The table is a list of suspects and no proof. A long tail can be a side room. It can also be a probe that is slow to clean itself.

## What the pieces do together {#sec:mdl-pieces-together}

For a first-order reaction two rules are enough.

- *One behind the other: multiply what is left.* If the first piece leaves 0.6 of the A and the second one leaves 0.4 of what it gets, then $0.6\times0.4 = 0.24$ is left.
- *Side by side: take the mean of what is left, weighted with the streams.* If a tenth of the stream leaves 1.0 and nine tenths leave 0.3, then $0.1\times1.0 + 0.9\times0.3 = 0.37$ is left.

Take a stirred tank that has both faults of @sec:rtd-two-faults. The share $\beta$ of the stream runs past, and the share $\delta$ of the volume is dead. The tank in the middle gets the stream $1-\beta$ and has the volume $1-\delta$. So the two rules give
$$ 1-X = \beta + \frac{1-\beta}{1+k\tau\,\dfrac{1-\delta}{1-\beta}} . $$ {#eq:mdl-two-faults}

::: example ex:mdl-dead-fifth (One number, two faults)
*What we know.* A tank with $k\tau = 2$. If it were ideal, 0.667 of A would react. The analysis at the outlet finds 0.615. Something is wrong with the vessel. What?

*First suspect.* A fifth of the volume is dead. Then $k\tau$ is $2\times0.8 = 1.6$ for the part that is left, and $X = 1.6/2.6 = 0.615$. That fits!

*Second suspect.* One ninth of the stream runs past. Eight ninths have the whole tank, so they stay longer, with $2\times9/8 = 2.25$ chances. Of them $2.25/3.25 = 0.692$ reacts. The mean with the ninth that runs past is $8/9\times0.692 = 0.615$. That fits too!

*Look back.* The conversion is one number, and there are two unknowns. No analysis at the outlet can tell the two faults apart, with however many digits. A pulse can (@fig:mdl-two-faults-one-number). One curve falls faster, the other begins with a needle. And it matters: the first owner has to clean his tank, the second has to move a pipe.
:::

::: figure fig:mdl-two-faults-one-number {fig=t6-08-two-faults-one-number width=1}
A dead fifth and a short path for one ninth of the stream. The conversion is the same for $k\tau = 2$, and the curves are not.
:::

What happens if the owner does not care and only makes the reaction faster? Put $k\tau = 10$ into @eq:mdl-two-faults. The tank with the dead fifth now gives 0.889, and the one with the short path 0.816. What runs past does not react, however fast the reaction is. So a short path sets a ceiling, and a dead corner does not. An industrial reactor for a polymer was found in this way to send about 6 percent of its feed past [@rodriguesrtd2021]. Such a vessel can never turn more than 94 percent of the feed, whatever anybody does with the catalyst.

::: figure fig:mdl-pieces-to-curve {fig=t6-08-pieces-to-curve width=1 interactive=mdl-pieces-to-curve}
A tank with a dead part and a short path, and what reacts in it. Look for other pairs that give 0.615.
:::

## How many pieces may you take? {#sec:mdl-how-many-pieces}

With enough pieces you can draw each curve that there is, also one with a mistake of the probe in it. A model with six numbers that meets forty points has shown little. So keep three rules.

1. Begin with one piece, and add a second one only when the curve calls for it.
2. Give each piece a place. If you cannot say where in the vessel the dead corner lies, it is a wish.
3. Let the model say something that you did not use to build it, and test that. The curve at another flow, or the conversion of a slow reaction, will do.

Two models that fit equally well do not say the same thing about the steel. This is the main lesson of the box.

::: check chk:built-from-pieces
1. A tube with 0.5 chances stands in front of a tank with 1.5 chances. How much of the A reacts, for first order? Does the order of the two matter?
2. The curve of a vessel has three hills, at 2, 4 and 6 minutes, each lower than the one before. Which piece do you look for?
3. A vessel gives 0.90 with $k\tau = 20$. An ideal tank would give 0.952. Somebody proposes a better catalyst. A tracer pulse shows a needle at the start. What do you say?
:::
