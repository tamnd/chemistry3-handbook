---
title: More molecules, less time
---

A crowd walks down a corridor. Suddenly every second person opens a coat, and a child steps out. The corridor is as wide as before, and the crowd does not want to stand closer. What must it do?

## A gas that pushes itself out {#sec:tnk-gas-pushes}

It must walk faster. The same happens in a tube with a gas, when one molecule becomes two at a constant pressure. At one pressure and one temperature each litre of gas has the same number of molecules, whatever they are. So twice the molecules need twice the litres. The tube has no more litres to give, and the gas runs out more quickly.

::: figure fig:tnk-gas-that-pushes {fig=t6-01-gas-that-pushes width=1}
Four slices of a gas in which A becomes two B. Each slice began with eight A. The molecules keep their distance, so the slice gets longer, and the arrow of its speed gets longer with it.
:::

This costs twice. The gas has *less time* in the tube, because it moves faster. And each litre holds *fewer A*, because the A have been thinned out by the new B. For a liquid none of this matters, because it hardly changes its volume. For a gas it must be in the calculation.

## Correct the time {#sec:tnk-gas-correct}

Let $\varepsilon_V$ be the share by which the volume grows if all of A has reacted. When A becomes 2 B and nothing else is there, it is $\varepsilon_V = 1$. When half of the feed is a gas that does not react, it is $0.5$. When the gas gets fewer molecules, $\varepsilon_V$ is negative. Then at the conversion $X$ the volume flow is $\dot V(1+\varepsilon_V X)$, and
$$ c = c_0\,\frac{1-X}{1+\varepsilon_V X} . $$ {#eq:tnk-gas-concentration}

The two equations @eq:tnk-tank and @eq:tnk-tube stay as they are. They count molecules, and $c_0X$ is still the number of A that have reacted, for each litre of the feed. Only the rate must be taken in the thinned gas. For first order this gives
$$ k\tau_\text{tube} = (1+\varepsilon_V)\ln\frac{1}{1-X} - \varepsilon_V X , \qquad k\tau_\text{tank} = \frac{X(1+\varepsilon_V X)}{1-X} . $$ {#eq:tnk-gas-time}

::: example ex:tnk-a-gas-that-grows (How much does the growth cost?)
*What we know.* A gas A becomes 2 B at one pressure and one temperature, first order. It should reach 60 percent.

*The tube.* With $\varepsilon_V = 1$ it needs $2\ln(1/0.4) - 0.6 = 1.23$ chances. A stream that keeps its volume would need $\ln(1/0.4) = 0.92$. The tube must be a third larger.

*The tank.* It needs $0.6\times1.6/0.4 = 2.4$, in place of $0.6/0.4 = 1.5$. It must be 60 percent larger.

*Look back.* The tank suffers more. All of its volume holds the thin gas of the outlet. In the tube the first slices are still full of A.
:::

::: figure fig:tnk-gas-time {fig=t6-01-gas-time width=1}
The conversion with the growth of the gas and without it. If you forget it, you promise 86 percent for two chances, and the tube brings 75.
:::

Now you see also why the space time is not the time that the gas stays. In the example of the tube the space time for $k = \qty{1}{s^{-1}}$ is 1.23 s. But the gas moves faster and faster, and it is out after 0.92 s. A slice is a batch that travels, and this is the time in which 60 percent of the A of a batch react. With first order each molecule has its own chance per second, and it does not matter how thin the gas is. The volume and the pump give the space time. The molecules have their own clock. In the book of Davis and Davis there is a worked case with the same lesson: nearly 30 seconds and not 19, for one gas in one tube [@davis2003].

::: pitfall pit:tnk-gas-half (The growth goes into the rate, not on top)
It is tempting to compute the liquid and then to multiply by $1+\varepsilon_V X$. For the tank and first order this happens to be right. For the tube it is wrong: 0.92 times 1.6 is 1.47 and not 1.23, because most of the tube holds a gas that has grown only a little.
:::

A gas can also shrink. When three molecules become two, the stream gets slower and richer, and the vessel may be smaller. Many great reactions of industry are of this kind. They get a present from their own chemistry, and Volume T4 shows some of them.

## Which one, then? {#sec:tnk-which-one}

::: figure fig:tnk-map-of-choice {fig=t6-01-map-of-choice width=1}
What you know about a reaction, and what to try first. The last two rows have nothing to do with areas, and in real life they often decide.
:::

The first three rows of @fig:tnk-map-of-choice are the curve of $1/r$ in three shapes. The last two are a warning. A workshop that makes ten products takes a batch, because one pot can make all ten, one after the other. A pot also waits: between two runs it is emptied, washed and filled, and in this time it makes nothing. A thick mud would block a tube. And a reaction that gives much heat is easier to keep in a stirred tank, because the feed is thinned at once and the heat comes slowly. That is the same fall at the door, seen by somebody who is afraid of a hot spot. Chapter 4 tells this side of the story.

::: check chk:more-molecules-less-time
1. The gas has 80 percent of nitrogen that does not react and 20 percent of A that becomes 2 B. How large is $\varepsilon_V$?
2. The same number of A goes in, and the pressure in the tube is twice as high. What happens to the volume flow and to the space time?
3. Which row of @fig:tnk-map-of-choice would you ask first for a medicine of which the world needs 100 kg in a year?
:::
