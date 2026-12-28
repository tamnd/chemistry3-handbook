---
title: Thick Solutions
---

## Honey or water {#sec:gnt-honey}

Put a spoon of sugar into a glass of water and stir. You feel no difference. Now think of a sauce. The cook had a spoon of starch in it, and it became thick in the heat. Both are made of sugar rings. In the sugar they swim in pairs, and in the starch thousands of them hang together.

A thread in a liquid that flows is a nuisance. Its front end is pulled by a fast layer and its rear end by a slow one. It turns, it drags the liquid along, and it does this in a space that is far larger than the thread itself. So a pinch of long chains can thicken a litre.

::: figure fig:gnt-honey {fig=m1-02-honey-or-water width=1}
Two solutions run down a glass plate, the same mass of small molecules on the left and of long chains on the right. The mark shows how far each has come in the same time. Drawn.
:::

Staudinger made a tool of this. The time that a liquid needs to run through a narrow glass tube can be taken with a stopwatch, and it needs no wall, no reaction and no patience of days. He needed a number that belongs to the *chain* and not to the strength of the solution.

## A number for one chain {#sec:gnt-viscosity-number}

Let $\eta_0$ be the viscosity of the pure solvent and $\eta$ that of the solution. The share by which the solution is thicker is $(\eta - \eta_0)/\eta_0$. With twice as much polymer it is about twice as large, so divide by the mass $\rho$ of polymer in a volume. That is nearly it. But chains that touch hinder each other, and the quotient creeps up with $\rho$. So follow it back to a solution in which each chain is by itself (@fig:gnt-viscosity-number).

::: definition def:gnt-limiting-viscosity (Limiting viscosity number) {lean="none: a definition of a limit; whether the limit exists is a matter of measurement"}
The **limiting viscosity number** is
$$ [\eta] = \lim_{\rho \to 0} \frac{\eta - \eta_0}{\eta_0\,\rho} . $$ {#eq:gnt-eta}
It has the unit of a volume divided by a mass, and we give it in mL/g. The square brackets belong to the sign. Many books call it the *intrinsic viscosity*.
:::

::: figure fig:gnt-viscosity-number {fig=m1-02-viscosity-number width=1}
How the limit is found: four solutions, and a line back to zero. The sample is invented.
:::

What does such a number feel like? The longest sample of the lecture has $[\eta] = \qty{521}{mL/g}$. One gram in a litre makes the solution $0.521$ thicker, by half. If the same gram were rolled up into small hard balls, a law of Einstein would hold, $[\eta] = 2.5\,V$, where $V$ is the volume of one gram [@wikipediaintrinsicviscosity2026]. For a stuff with 1.3 g/mL this is 1.9 mL/g, and one gram in a litre would thicken it by two parts in a thousand. The chain does 270 times as much. It cannot be a little hard ball. It must reach far out into the liquid.

## Eight samples and a line {#sec:gnt-eight-samples}

Now the bridge. For the short samples of the opening the length was known by two methods. Staudinger measured their viscosity numbers too, and he found that each unit adds the same amount. Then he took longer samples, with 79 to 780 units. Their length was known from the osmotic pressure only. If they are chains of the same kind, just longer, the same rule must hold. If they are clumps, why should it?

::: figure fig:gnt-eight-samples {fig=m1-02-staudingers-eight-samples width=1}
Eight samples of cellulose acetate: the viscosity number against the number of units. The line goes through zero. One point lies low. Measured, from Table 6 of the lecture [@staudinger1953, page 406].
:::

It holds. With ten times as many units the number is about ten times as large. The rule does not hold to the last digit: the short samples give about 0.60 mL/g for each unit and the long ones about 0.65. One of the eight points lies off the line, and you will take care of it yourself in @sec:gnt-staudingers-table. Leave it out for now.

::: law law:gnt-staudinger (The law of Staudinger) {evidence=lab:gnt-staudingers-table lean="none: an empirical rule, a line through measured points"}
For chains of the same kind in the same solvent the limiting viscosity number grows with the number of units. For some stiff chains, such as those of cellulose acetate, it grows in proportion:
$$ [\eta] = K_\mathrm{m}\,x . $$ {#eq:gnt-staudinger}
For most chains it grows more slowly, with a power of the molar mass:
$$ [\eta] = K M^{a} . $$ {#eq:gnt-power}
The constants $K_\mathrm{m}$, $K$ and $a$ belong to one polymer in one solvent at one temperature. They must be measured.
:::

::: example ex:gnt-line-of-1953 (Two points give the slope)
Take the shortest and the longest of the eight samples. They have 79 units with 52.8 mL/g and 780 units with 521 mL/g. What is the power $a$?

The number of units grows by $780/79 = 9.87$, the viscosity number by $521/52.8 = 9.87$. The two factors are equal, so
$$ a = \frac{\log \qty{9.87}{}}{\log \qty{9.87}{}} = \qty{1.00}{} . $$

And the constant is $K_\mathrm{m} = \qty{521}{mL/g}/780 = \qty{0.67}{mL/g}$ for each unit.

*Check:* a line through all seven good points has the slope 1.01 (@fig:gnt-log-log). It would be a wonder if two points gave the same as seven to the last digit.
:::

::: figure fig:gnt-log-log {fig=m1-02-log-log-of-1953 width=1}
The same samples on two logarithmic axes. The slope of the line through the seven full points is 1.01. The open point is left out. Measured, from the same table.
:::

Now look at what this line is, and at what it is not. It is no law that somebody has derived from the motion of threads in a liquid. It is a line through points. It tells you the length of a new sample from a stopwatch, *if* the sample is of the same kind and *if* somebody has first measured other samples in another way. The viscosity does not count anything. It has been taught to count by the osmotic pressure.

## Rod or coil? {#sec:gnt-rod-or-coil}

Staudinger was right about the chain. About its shape he was right only in part. Take the simplest case. A thin rod of double length sweeps through a disc of four times the area. For stiff rods the power $a$ would even be 2. For a flexible chain that crumples up into a loose coil, $a$ lies between 0.5 and 0.8 [@wikipediamarkhouwink2026]. Cellulose, with its stiff rings, lies between the two, and so its 1.0 is an accident of its kind and no law of nature.

::: figure fig:gnt-rod-or-coil {fig=m1-02-rod-or-coil width=1}
What happens to the space that a molecule sweeps when it gets twice as long. A rod sweeps much more, a coil a little more. Drawn, with the powers from the text.
:::

By 1953 Staudinger said this himself. The simple proportion holds for some substances, "especially polysaccharides", and for others there is a more complicated relation. In solution the thread is "convolute", more so in a poor solvent than in a good one [@staudinger1953, pages 411-412]. It is good to read that a man can win a long fight and still correct his line.

How a coil fills its space is a question for Volume M4. For us one warning is enough. A viscosity number becomes a molar mass only with the constants of the right polymer in the right solvent.

::: check chk:gnt-read-the-line
@fig:gnt-check-line is a line like that of @fig:gnt-eight-samples.

1. A cellulose acetate in the same solvent has 200 mL/g. How many units has it? What is its molar mass?
2. Somebody has used the line for a sample of rubber in petrol. What do you tell him?
:::

::: figure fig:gnt-check-line {fig=m1-02-check-read-the-line width=1}
For @chk:gnt-read-the-line. The line is $[\eta] = \qty{0.66}{mL/g} \times x$. Computed.
:::
