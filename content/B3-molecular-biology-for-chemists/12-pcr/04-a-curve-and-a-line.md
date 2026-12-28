---
title: A curve and a line
---

A dye that glows only in double strands makes the copies visible while they grow. After each cycle a detector writes down one number, the light. What comes out is a curve, and most of what people say about "the PCR value" is one point on it.

## Three parts of a curve {#sec:pcr-three-parts}

::: figure fig:pcr-parts {fig=b3-12-parts-of-a-curve width=1}
The light of one glass in forty cycles, twice the same numbers. On the left the plain scale, on the right the light above the ground on a log scale. Measured by Boggy and Woolf [@boggy2010], a glass with 5000 copies at the start.
:::

*Nothing to see.* For more than twenty cycles the curve is flat. The copies double all this time. They only are too few to shine through the light that the dye and the tube give anyway. This light is the *ground*.

*Growth.* Then the light climbs, and on the log scale it climbs along a straight piece. Only here can you measure the yield. The piece is short: some five cycles.

*Flat end.* Then the curve bends and stops. The height of the end says next to nothing about the beginning. In this set, a glass that began with 100,000 times as much ended with less than twice the light.

This is a trap for the eye. The plain scale seems to show that "nothing happens, and then it starts". Nothing starts. *The glass does the same thing in cycle 5 and in cycle 25, and in cycle 25 you can see it.*

## The point where it crosses {#sec:pcr-crossing-point}

How can one compare two glasses? Not at the end, for there all have become much alike. Draw a level line through the part where all of them grow. Then ask each glass: in which cycle do you cross it?

::: definition def:pcr-quantification-cycle (Quantification cycle) {lean="none: a definition, with nothing to prove"}
The **quantification cycle** $C_\mathrm{q}$ is the cycle in which the light of a glass, after the ground is taken away, crosses a chosen line. It is read between the cycles, so it has decimals. Many papers write $C_\mathrm{t}$ for it.
:::

A glass that begins with more crosses *earlier*. A small $C_\mathrm{q}$ means much. This is the first stumbling stone, and it helps to say it aloud once.

At the line each glass holds the same number of copies, $N_\mathrm{q}$. So put it into @eq:pcr-growth:
$$ N_\mathrm{q} = N_0\,(1 + y)^{C_\mathrm{q}} . $$ {#eq:pcr-at-the-line}
We want $N_0$, and we have $C_\mathrm{q}$. Two more numbers stand between them: the yield $y$, and $N_\mathrm{q}$, which depends on where somebody drew the line. *So a crossing point by itself is not an amount.*

## Cycles into a ratio {#sec:pcr-cycles-into-a-ratio}

With two glasses, one of the two unknown numbers goes out. Write @eq:pcr-at-the-line for glass A and glass B, with the same line and the same yield, and divide:
$$ \frac{N_{0,\mathrm{A}}}{N_{0,\mathrm{B}}} = (1 + y)^{\,C_\mathrm{q,B} - C_\mathrm{q,A}} . $$ {#eq:pcr-ratio}

Now to your prediction. One glass crosses three cycles before the other. With a yield of 1 it had $2^3 = 8$ times as much. That is the answer that most people learn. But with a yield of 0.9 it had $1.9^3 = 6.9$ times as much, and with 0.8 only 5.8 times. So "6" was not a bad guess, and "8" is right in the best case and never too small.

::: example ex:pcr-ten-times (Ten times as much)
How many cycles is a factor of ten? Put 10 for the ratio in @eq:pcr-ratio and take logarithms:
$$ \Delta C_\mathrm{q} = \frac{1}{\log_{10}(1 + y)} . $$
With $y = 1$ this is $1/0.301 = 3.3$ cycles, and with $y = 0.9$ it is $1/0.279 = 3.6$ cycles.
:::

How sure is such a ratio? The cycles stand in the exponent, so small errors there grow.

::: example ex:pcr-ratio-with-error (A ratio with its error)
Two glasses differ by $3.0 \pm 0.2$ cycles, and the yield is $0.93 \pm 0.03$. The best value is $1.93^{3.0} = 7.2$.

*The low end* is $1.90^{2.8} = 6.0$ and *the high end* is $1.96^{3.2} = 8.6$. So the honest sentence is "about seven times, between six and nine". Two tenths of a cycle look like nothing on the curve. They are one seventh of the result.
:::

::: figure fig:pcr-check-three {fig=b3-12-check-three-cycles width=1}
Three glasses with the same mixture and the same line. The curves are drawn for this page with a yield of 0.9.
:::

::: check chk:pcr-three-cycles
1. Which glass in @fig:pcr-check-three had the most at the beginning?
2. How many times more did it have than the middle one?
3. Somebody moves the line up. What happens to the three crossing points, and what to their differences?
4. Somebody reads the light in the last cycle and says: "All three had the same." What do you answer?
:::

## A ladder of known glasses {#sec:pcr-ladder}

How do you find the yield? One way is a ladder. Take glasses with a known start, each with ten times as much as the one before, and read their crossing points. From @eq:pcr-at-the-line they lie on a straight line,
$$ C_\mathrm{q} = a - \frac{\log_{10} N_0}{\log_{10}(1 + y)} . $$ {#eq:pcr-ladder}
The slope is $-3.32$ when each strand is copied, and steeper when some are missed.

::: figure fig:pcr-ladder {fig=b3-12-ladder-of-known-glasses width=1}
Twelve glasses, from 5000 to 500 million copies, two for each step. Crossing points of the authors [@boggy2010] with the best straight line.
:::

The slope in @fig:pcr-ladder is $-3.51$. So $\log_{10}(1 + y) = 1/3.51 = 0.285$, and the yield is 0.93. That looks fine. But there is a second way: take one curve and see by which factor it grows from cycle to cycle [@untergasser2021]. For the same twelve glasses this gives 1.84 in the mean and not 1.93. The single curves go from 1.65 to 2.10, and more than 2 is not even possible. Which way is right? You will meet this question in @lab:pcr-real-curves, and it has no quick answer.

One thing about ladders is worth knowing. You must believe that each step was a true tenfold step. A laboratory looked back at 69 ladders that a robot had made. The steps were between 8 and 9.9 fold, and not one ladder had the tenfold steps that were wanted [@ruijter2025]. The curves do not show it. They only give a wrong yield.

## Why the curve goes flat {#sec:pcr-flat-end}

Thirty cycles make $10^9$ out of one, and sixty would make $10^{18}$. After 154 cycles the copies would weigh as much as the Earth. So something must stop them, and three things do.

*The parts run short.* Each new strand takes a primer out of the water. When a glass begins with $10^{13}$ primers of each kind and 1000 patterns, they can last for 33 perfect cycles and no more.

*The copies find each other.* Early on a parted strand meets a primer first, for there are many millions of primers for each strand. Late there are as many copies as primers. Now a strand often meets its long partner, and the primer comes too late. This begins when the copies are only about one percent of the primers [@ruijter2025].

*The enzyme gets tired.* Even an enzyme of a hot spring loses a little in each wave.

::: figure fig:pcr-goes-flat {fig=b3-12-why-it-goes-flat width=1}
A model of one glass with 1000 patterns and $10^{13}$ primers of each kind. The share of the strands that a primer gets first falls when the copies are many. Invented numbers, computed for this page.
:::

So @eq:pcr-growth is a law with an end. It holds while everything is there in plenty. The flat part belongs to another story, and nobody should read an amount from it.

## Copies with mistakes {#sec:pcr-copies-with-mistakes}

The polymerase of the hot spring has no second look: it cannot take out a wrong letter that it has just written. The first measurement gave one error in about 9000 letters [@wikipediataqpolymerase2026]. Is this much?

::: example ex:pcr-true-copies (How many copies are without a fault?)
Take copies of 300 letters. The enzyme errs once in 9000 letters, so $e = 1/9000$. One new strand is without a new fault with the chance
$$ q = (1 - e)^{300} = \qty{0.967}{} . $$

*Do not write $q^{30}$ for thirty cycles.* After each cycle one half of the strands is old and did not go through the enzyme. Only the new half can have a new fault. So the faultless share is multiplied in each cycle by $(1 + q)/2$, and after thirty perfect cycles it is
$$ \left(\frac{1 + q}{2}\right)^{30} = \qty{0.61}{} . $$
A careful enzyme with one error in 100,000 letters gives 0.956.
:::

Four copies in ten have a fault somewhere. This sounds bad, but ask another question: how many copies are wrong *at one given letter*? A strand has gone through fifteen copyings in the mean. That is $15/9000$, one copy in 600. All the others have the right letter there. When you read the whole crowd at once, each letter wins its vote by 600 to 1. When you pick one single copy and read only this one, you can have bad luck. Chapter 13 needs this difference.
