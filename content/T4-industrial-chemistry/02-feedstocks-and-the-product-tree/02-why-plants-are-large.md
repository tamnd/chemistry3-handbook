---
title: Why plants are large
---

A bakery serves one part of a town. Why does no town have its own small plant for ethene? The reason is in the walls.

## A vessel and its skin {#sec:fed-vessel-and-skin}

You need to store some liquid. You can buy eight small tanks, or one tank that is twice as wide and twice as high (@fig:fed-vessel-and-skin). Both hold the same.

::: figure fig:fed-vessel-and-skin {fig=t4-02-a-vessel-and-its-skin width=1}
Eight small tanks and a large one with the same volume. The bars below show the area of all the walls. The large tank needs half as much.
:::

You pay for the steel and not for the room inside. If each side is doubled, the volume grows to $2^3 = 8$ times. The wall grows to $2^2 = 4$ times. So the large tank holds as much as the eight small ones, with half of the wall. Volume T1 looked at this in its own words (@sec:cos-wall-and-volume).

For many parts of a plant the wall is not even the whole story. A large pump needs one motor, one switch and one person who looks after it. So does a small pump.

## The rule of six-tenths {#sec:fed-six-tenths}

People who build plants have compared their bills for a long time. In December 1947 Roger Williams of the firm DuPont published what came out: the cost grows about as the size to the power 0.6 [@wikipediaeconomiesofscale2026]. Volume T1 has the rule as @rem:cos-size, with a warning. It is a rule of thumb. It comes from bills and not from a law of nature.

What we want here is the cost that *each tonne* has to bear. Divide the cost by the size, and the power changes from 0.6 to $0.6 - 1 = -0.4$:

$$ \frac{\text{cost for each tonne}_2}{\text{cost for each tonne}_1} = \left(\frac{\text{size}_2}{\text{size}_1}\right)^{-\qty{0.4}{}}. $$ {#eq:fed-cost-each-tonne}

The minus sign says it all: more size, less cost for a tonne.

::: figure fig:fed-cost-against-size {fig=t4-02-cost-against-size width=1 interactive=fed-cost-against-size}
Left: the cost of the whole plant against its size. The dashed line would be a cost that grows in step. Right: the capital cost that one tonne bears, with the small plant as 100 percent.
:::

::: example ex:fed-twice-as-large (Twice as large, and ten times)
*The question.* A plant for 100,000 t a year costs 100 million dollars, an invented price. What does a plant for 200,000 t cost, and one for 1,000,000 t? How much capital does each tonne of yearly output bear?

*The plan.* Use the power 0.6 for the plant. Then divide by the tonnes.

*Twice the size.* $2^{0.6} = 1.52$, so the plant costs 152 million dollars. For each tonne a year this is 760 dollars. The small plant needed 1000 dollars.

*Ten times the size.* $10^{0.6} = 3.98$, so 398 million dollars. For each tonne a year it is 398 dollars.

*The answer.* The tonne bears 76 percent at twice the size, and 40 percent at ten times the size.

*Look back.* @eq:fed-cost-each-tonne gives the same in one step: $2^{-0.4} = 0.76$ and $10^{-0.4} = 0.40$. The first doubling saves 24 dollars of 100. The tenfold step saves 60. So each further doubling saves fewer dollars than the one before, although it always takes off the same 24 percent.
:::

This is about the *capital* cost only. The raw material of a tonne costs about the same in a large plant as in a small one. If the feedstock is most of the bill, a larger plant helps little.

## What stops the growth? {#sec:fed-what-stops}

If larger is always cheaper, why is there not one plant for the whole earth? Four things stand in the way (@fig:fed-what-stops).

::: figure fig:fed-what-stops {fig=t4-02-what-stops-the-growth width=1}
Four limits: a part that does not fit through the road, a part that no crane can lift, a heap that nobody buys, and a stop that stops everybody.
:::

*The road and the crane.* A column or a reactor is made in a workshop and carried to its place. It has to go under bridges and around corners, and a crane has to lift it. From some size on you have to build two of them side by side. Two equal machines cost twice as much as one, and there the rule ends (@sec:cos-rule-ends).

*The buyer.* The tonnes have to find somebody. A gas such as ethene is hard to send far, so its buyers sit at the end of a pipe. A plant that runs half empty pays for the whole wall and sells half the tonnes.

*The risk.* If one plant feeds a whole region and it stops, everything behind it stops too. And a large plant holds a large amount of what it makes. If that burns or poisons, the size counts against you. Chapter 14 is about this.

So the best size is where the next doubling would save less than the longer roads and the larger risk would cost. For many plants that is a large size. It is not an endless one.

::: check chk:why-plants-are-large
1. A tank is made three times as wide and three times as high. How do its volume and its wall grow?
2. A plant is built at *half* the size of its neighbour. How much more capital does each of its tonnes bear? Use the power 0.6.
3. A firm builds two equal plants side by side instead of one of twice the size. Which power fits their cost?
4. For a product, 95 percent of the cost of a tonne is the feedstock. Will the largest plant win by much?
:::
