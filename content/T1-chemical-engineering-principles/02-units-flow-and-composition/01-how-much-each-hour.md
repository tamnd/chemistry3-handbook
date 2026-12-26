---
title: How much, and how much each hour
---

Start with the first slip. It counts.

::: example ex:ucf-tanker (Four million spoons)
*The question.* A tanker holds 20 tonnes of milk. How many teaspoons is that?

*What we use.* We count a litre of milk as one kilogram. It weighs a few percent more, but nobody needs that here. A teaspoon holds 5 mL. Both are our round numbers.

*The sum.* 20 tonnes are 20,000 kg, and so 20,000 L. One litre has 1000 mL, and
$$ \frac{\qty{1000}{mL}}{\qty{5}{mL}} = 200 $$
spoons. So the tanker holds $20{,}000 \times 200 = 4{,}000{,}000$ spoons.

*Look back.* There is no time in this answer. The tanker can stand at the gate for a minute or for a night, and it is four million spoons all the same.
:::

## The jug and the tap {#sec:ucf-jug-and-tap}

Now hold two things beside each other: a jug that is standing on the table, and a tap that is running. For the jug you ask *how much is in it*. For the tap this question has no answer. How much water is in a running tap? It depends on how long you wait. You have to ask *how much each minute*.

::: figure fig:ucf-look-here-first {fig=t1-02-look-here-first width=1}
Look here first. The jug has an amount, and one look is enough to read it. The tap has a flow, and you need a clock.
:::

A flow is an amount divided by a time. This is all, and it is enough for the whole volume.

::: definition def:ucf-mass-flow (Mass flow and volume flow) {lean="none: a definition, with nothing to prove"}
When the mass $m$ passes a place in the time $t$, the **mass flow** there is
$$ \dot m = \frac{m}{t} , $$ {#eq:ucf-mass-flow}
in kilograms per second or kilograms per hour. When the volume $V$ passes in the time $t$, the *volume flow* is $\dot V = V/t$.
:::

You say "m dot". The dot is a sign for "in each second" or "in each hour". A flow always belongs to a *place*: the end of the tap, the gate of a mill, an arrow on a flow sheet. The number at each arrow of a flow sheet is a flow.

Twelve numbers are sorted in @fig:ucf-amount-or-flow. Look at the units first. Under the tap each unit has a time in it, after the word "per" or behind the stroke. Under the jug there is none.

::: figure fig:ucf-amount-or-flow {fig=t1-02-amount-or-flow width=1}
Twelve numbers, sorted. On the left stand amounts, on the right flows. One of them hides its time.
:::

One of the twelve is a trap. "The town uses 9000 tonnes of water" has no time in its unit. In a newspaper the time is often left out, because everybody thinks they know it: a day, or was it a year? Without it, the sentence says nothing that you can use.

An amount and a flow cannot be added or compared. But a time turns one into the other. A flow multiplied by a time is an amount. An amount divided by a flow is a time. The second slip did just this.

## A flow with a jug and a clock {#sec:ucf-measure-a-flow}

::: example ex:ucf-tap (The tap and the tanker)
*The question.* You hold a jug under the kitchen tap. After 4.0 s it has 500 mL of water in it. What is the flow? How long would this tap need to fill the tanker?

*The volume flow.* 500 mL in 4.0 s are 125 mL in each second. A minute has 60 of them:
$$ \dot V = \qty{0.125}{L/s} \times \qty{60}{s/min} = \qty{7.5}{L/min} . $$

*The mass flow.* An hour has 3600 s, and a litre of cold water weighs 0.998 kg [@nistfluid2026]:
$$ \dot m = \qty{0.125}{L/s} \times \qty{3600}{s/h} \times \qty{0.998}{kg/L} = \qty{449}{kg/h} . $$

*The tanker.* It holds 20,000 L, and the tap gives 450 L in an hour:
$$ t = \frac{\qty{20000}{L}}{\qty{450}{L/h}} = \qty{44.4}{h} . $$
That is nearly two days.

*Look back.* The second slip is right as well. And the tap is not slow: 450 kg in an hour is the weight of a horse each hour, from one tap.
:::

What does the jug do while you wait? @fig:ucf-jug-and-clock draws it. The water in the jug rises by the same step in each second, so the points lie on a straight line. The steepness of this line is the flow. If you open the tap further, the line becomes steeper. If you close it, the line runs flat: the jug keeps its water, and the flow is zero.

::: figure fig:ucf-jug-and-clock {fig=t1-02-jug-and-clock width=1}
The water in the jug against the time. The amount is a height in this picture, and the flow is a steepness. Computed for a tap with 125 mL in each second, and for one that is half open.
:::

How sure is the number? Two things can be wrong. You read the jug to about 10 mL, and that is 2 percent of 500 mL. And you start and stop the clock with a finger that comes too early or too late, by perhaps 0.2 s. Of 4.0 s this is 5 percent. So the clock is the weak point, and the flow is known to about 5 percent: somewhere between 7.1 and 7.9 L in a minute.

There is a cheap way to do better. Hold the finger just as badly, but wait longer. If you fill a bucket for 40 s, the same 0.2 s are only half a percent. The lab of this chapter, @lab:ucf-tap, tries it out.

## From a drip to the Amazon {#sec:ucf-ladder}

A flow can be small and still be a large amount in the end. A tap that drips once in each second loses 86,400 drops in a day. If twenty drops make a millilitre, that is
$$ \frac{\qty{86400}{}}{20} \times \qty{1}{mL} = \qty{4320}{mL} , $$
about 4.3 L in a day and nearly 1600 L in a year. The environment agency of the United States gives a much larger number for such a tap, more than 3000 gallons a year [@epaleakweek2026]. That is more than 11,000 L. Its drop must have about a third of a millilitre, seven times as much as ours. That is too large for a drop at a tap, and the page does not say how it was counted. So do not take our number or theirs. Measure your own drip, as in @lab:ucf-tap.

::: figure fig:ucf-ladder-of-flows {fig=t1-02-ladder-of-flows width=1}
Five volume flows on one ruler. Each step to the right is ten times more. The drip and the tap are our round numbers. The pipeline is a mean of 2015, and the rivers are means over many years [@wikipediatransalaska2026; @wikipediariverdischarge2026].
:::

At the other end of the ladder in @fig:ucf-ladder-of-flows stands the Amazon, with 209,000 m³ in each second. Between it and the drip lie more than twelve powers of ten. One unit does not fit them all. For a drip you take litres per day, for a tap litres per minute, for a plant tonnes per hour or per day, for a river cubic metres per second. Change the unit until the number is one that you can say aloud.

::: figure fig:ucf-check-amount-or-flow {fig=t1-02-check-amount-or-flow width=1}
For question 1 below. Six sentences, as they could stand in a newspaper. They were written for this book.
:::

::: check chk:ucf-how-much-each-hour
1. For each sentence in @fig:ucf-check-amount-or-flow: is it an amount, a flow, or can you not tell? Repair the ones that you cannot tell.
2. A mill crushes 10,000 t of cane in a day. How much is that in one hour?
3. A tank holds 600 L. A tap gives 7.5 L in a minute. How long does it take to fill the tank?
4. You measure a flow for 4 s with an error of 0.2 s, and for 20 s with the same error. By how many percent can each flow be wrong?
:::
