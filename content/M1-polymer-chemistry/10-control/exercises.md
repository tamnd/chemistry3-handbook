---
title: Problems
---

A unit of styrene has 104.15 g/mol. If the text says nothing else, leave the ends out. Constants with "Chapter 7" are those of @sec:rdc-numbers. All work here is on paper.

## First steps {#sec:ctl-first-steps}

::: exercise exr:ctl-order-a-length {level=1 kind=computation}
**A length to order.** Somebody wants chains of polystyrene with 25,000 g/mol from a living growth. How many monomers must there be for each chain? How heavy are the chains when 60 percent of the monomer is used up? A colleague takes Szwarc's kind of starter, where two starters make one chain with two living ends. What does he get with the same ratio of monomer and starter?
:::

::: exercise exr:ctl-two-flasks {level=1 kind=context views=true}
**Two flasks in bars.** Take ten chains of a living growth, and up to ten chains of a growth with short lives. In both the monomer is enough for ten chains with a mean of 20 units. Draw both samples as rows of beads or bars at 10, 50 and 100 percent conversion. Then sketch for each flask the two graphs of @rule:ctl-two-lines. For the second flask only the graph of the length is needed.
:::

::: exercise exr:ctl-two-widths {level=1 kind=computation}
**Short and long.** Compute Đ for living chains with 20 and with 500 units. How large is the spread in units, and how large in percent of the length? A gel column makes a peak of its own width, so that also a sample of chains that are all equal seems to have 1.02. For which of the two samples can you trust the measured Đ?
:::

::: exercise exr:ctl-draw-a-sleeper {level=1 kind=context views=true}
**Draw a sleeper.** Take a chain of polystyrene with four units and a nitroxide as its cap. Draw the end of it in three moments: asleep, awake, and asleep again with one unit more. Draw the atoms of the last unit and of the cap's O$-$N group. Mark each electron that has no partner. Then draw the whole chain in the same three moments as beads.
:::

## Two ideas at once {#sec:ctl-two-ideas}

::: exercise exr:ctl-second-hump {level=2 kind=data}
**A second hump.** @fig:ctl-problem-hump shows the curve of a gel column for a controlled growth with radicals. It shows the *mass* of the chains. The large peak lies at 10,000 g/mol and the small one at 20,000. The area of the small one is a tenth of the area of the large one. Where does the small peak come from? How many chains of a hundred are in it? How many of a hundred growing chains were lost in this way? What would the picture look like if the dead chains had handed over a hydrogen atom?
:::

::: figure fig:ctl-problem-hump {fig=m1-10-problem-second-hump width=1}
Mass against the logarithm of the chain mass. The curve is invented.
:::

::: exercise exr:ctl-bent-line {level=2 kind=data}
**A bent line.** @fig:ctl-problem-bent has both graphs of one growth. The points of the first graph follow a straight line up to 2 h, then they bend, and from there on they follow a straight line with half the slope. The second graph is straight all the time. What happened at 2 h? Which share of what was lost? How long must one wait for 90 percent conversion, and how long would it have taken without the accident?
:::

::: figure fig:ctl-problem-bent {fig=m1-10-problem-bent-line width=1}
The two graphs of one flask. The points are invented.
:::

::: exercise exr:ctl-share-of-the-dead {level=2 kind=computation}
**The share of the dead.** In a relay with sulfur there are 200 monomers and 0.2 starters for each molecule of the agent. Half of the starter has broken in the end, each broken one gave two radicals, and 0.64 of them started a chain. All of these radicals have ended by meeting another one, and 0.63 of the deaths handed over a hydrogen atom. How many dead chains are there for each agent? Which share of all chains is dead? How long is a chain in the mean at 90 percent conversion?
:::

::: exercise exr:ctl-two-blocks {level=2 kind=data}
**Before and after.** @fig:ctl-problem-blocks shows a first block and the sample after the second monomer. The main peak has moved from 20,000 to 60,000 g/mol. At 20,000 there is still a small hump, with 5 percent of the mass. How long is the second block in g/mol? What is the small hump? Which share of the *chains* does it hold? A friend says: "Only 5 percent went wrong." What do you say?
:::

::: figure fig:ctl-problem-blocks {fig=m1-10-problem-two-blocks width=1}
Mass against the logarithm of the chain mass, before and after the second monomer. The curves are invented.
:::

::: exercise exr:ctl-star {level=2 kind=context}
**A star on two scales.** A starter with four beginnings gives a star. There are 960 molecules of styrene for each starter, and all of them are used up. How heavy is the star, and how heavy is an arm? The gel column was calibrated with straight chains and gives 72,000 g/mol. A measurement with scattered light gives 100,000. Why do the two differ? Which one do you believe, and what does the difference tell you?
:::

::: exercise exr:ctl-half-the-ends {level=2 kind=computation}
**Half of them are lost.** In a living growth with 100 monomers for each chain half of the chains die at once, at 50 percent conversion. The rest grow until the monomer is gone. How long are the two sorts of chains in the end? What are the mean length and Đ? The first 50 percent took 1 h. How long does it take now from 50 to 75 percent? Would you have found the accident by the mean length?
:::

## Longer ones {#sec:ctl-longer-ones}

::: exercise exr:ctl-derive-the-width {level=3 kind=derivation}
**The width without a formula of chance.** Let $m$ be the mean length of living chains, and $s$ the mean of the squares of the lengths. In a short moment each chain gets a unit with the small chance $\varepsilon$, whatever its length is. Show that $m$ grows by $\varepsilon$ and $s$ by $\varepsilon(2m + 1)$. Conclude that $s = m^2 + m$, and find Đ. Where did you use that all chains have the same chance? What would happen if long chains had a larger chance than short ones?
:::

::: hint exr:ctl-derive-the-width
A chain with $x$ units has the square $x^2$ before and $(x + 1)^2$ after. How much more is that? Then divide the two growths, so that $\varepsilon$ is gone.
:::

::: exercise exr:ctl-water {level=3 kind=estimation}
**How pure is pure?** Each molecule of water ends one living chain. Think of 10 g of styrene that is to become chains of 100,000 g/mol. How many moles of chains are that? Which share of them does one milligram of water kill? (A drop has about 50 mg.) How much water may there be if one chain in a hundred may die? Write it as parts for a million parts of the monomer. Why is it easier to make short living chains than long ones?
:::

::: hint exr:ctl-water
Water has 18.0 g/mol. Compare moles of water with moles of chains, not masses.
:::

::: exercise exr:ctl-time-and-death {level=3 kind=derivation}
**Why a controlled radical still dies.** Let $S$ be the concentration of the controlled chains, $r$ the level of the awake ones, and $t$ the time. Treat $[\mathrm{M}]$ as constant. Dead chains appear with the rate $(1 + \lambda)k_\mathrm{t}r^2$. Show that for a fixed length $X_\mathrm{n}$ the share of dead chains times the time is fixed:
$$ D\,t = \frac{(1+\lambda)\,k_\mathrm{t}\,S\,X_\mathrm{n}^2}{(k_\mathrm{p}[\mathrm{M}])^2} . $$ {#eq:ctl-time-and-death}
Compute it for the flask of @ex:ctl-awake, with $(1+\lambda)k_\mathrm{t} = \qty{3.23e7}{L/(mol s)}$. How long does it take if 10 percent may die, and how long if only 1 percent may? What does the square of $X_\mathrm{n}$ mean for a person who wants long chains?
:::

::: hint exr:ctl-time-and-death
Each chain gets $X_\mathrm{n} = k_\mathrm{p}[\mathrm{M}]\,r\,t/S$ units. Solve for $r$ and put it into the number of the dead chains.
:::

::: exercise exr:ctl-sole-order {level=3 kind=context}
**An order for a sole.** You want chains that are hard at both ends and soft in the middle, and you have only ends with a pair of electrons. The hard blocks are polystyrene. (a) The soft monomer is butadiene, whose end is about as restless as that of styrene. Give two different orders, one with a starter for one end and one with a starter for two ends. In which step may no chain have died? (b) Now somebody wants a soft *methacrylate* in the middle, again between two blocks of polystyrene. Look at @fig:ctl-order. Which orders fail, and why? Think of one way that could still work.
:::

::: hint exr:ctl-sole-order
For (b) ask which end must start which monomer in each step. Two finished blocks can also be tied together.
:::

::: exercise exr:ctl-choose-a-cap {level=3 kind=context}
**Choose a cap.** Three makers ask you for a controlled growth with radicals. The first one makes a clear coat on a white cup. It must have no colour and no smell. The second one makes a layer inside an instrument in which a trace of metal does harm. The third one wants chains that grow out of the surface of a glass bead, and colour is no problem. Which of the three caps would you strike out for each of them, and what would you ask before you choose? Use @fig:ctl-three-caps.
:::

::: hint exr:ctl-choose-a-cap
Ask first what stays in the product. Then ask where the chain begins.
:::
