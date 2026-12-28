---
title: Where Does the Line Go?
---

A factory that buys everything ready-made has a clean yard. The dirt lies in the yards of others. So the second door is a question about a pencil line: which yards belong to this product?

## Cradle, gate and grave {#sec:lca-cradle}

You know the dotted line from the first pages of T1. Everything that crosses it is counted, and everything that stays outside is not (@def:pla-control-volume). There the line went round one vessel or one plant (@sec:pla-kettle). Now it goes round a *life*.

::: figure fig:lca-cradle-gate {fig=t3-10-cradle-gate-grave width=1}
One chain and three lines. The small one is the fence of one factory. The large ones follow the shirt, to the shop or to the bin.
:::

The three lines have names. *Gate to gate* is one factory. *Cradle to gate* begins in the ground or on the field and ends when the product leaves the shop or the factory. *Cradle to grave* goes on to the end of its life.

::: definition def:lca-system-boundary (System boundary) {lean="none: a definition, with nothing to prove"}
The **system boundary** of an account is the line that says which processes belong to it. What crosses the line from or to nature is counted. What lies outside is named, with a reason.
:::

For the shirt the first number is 3.35 kg, from the field to the shop, and the second is 4.26 kg, with fifty washes, fifty turns in the dryer and the landfill. A shop that prints the first number tells no lie. But next to a shirt that never needs a dryer, only the second line is fair.

And which line is the right one? The one that lets everything *differ* that differs. When two shirts are washed in the same way, the washing adds the same number to both. You may leave it out of a comparison, and you must say so. When one of them dries in half the time, you may not.

## A kilowatt hour with three lines {#sec:lca-kilowatt-hour}

Lines hide in small numbers too. How much carbon dioxide belongs to one kilowatt hour from your socket? The table of the government of the United Kingdom for 2025 has rows for three answers [@ukfactors2025].

| The line goes round | kg for 1 kWh at the socket |
| ------------------------------------------------ | ---: |
| the chimneys of the power stations | 0.177 |
| also what is lost on the way through the grid | 0.196 |
| also winning and bringing the fuel | 0.245 |

The third number is 39 percent larger than the first. All three stand in one table, in good order and with their names. But a firm that wants a small number will find the first row, and a reader who does not look for the line will believe it. In this chapter we take the first row, because most reports do so. Remember that all our sums for electricity are therefore a little too small.

## What one leaves out on purpose {#sec:lca-cut-off}

The washing machine was made of steel. The steel works has an office, the office has a coffee machine, and the coffee machine came on a lorry. Do you have to count this? If you do, you never finish. If you do not, you need a rule, and the rule has to stand on the page *before* the result.

A common rule is a cut by mass: whatever makes up less than one percent of all that goes in is left out.

::: figure fig:lca-cut-off {fig=t3-10-what-is-cut-off width=1}
Forty invented inputs in order of size, on a scale where each step up is ten times more. The cut at one percent leaves out 26 of them. Together they are 4.4 percent of the mass. One of them should have stayed.
:::

::: example ex:lca-the-small-one (The input that was too small to count)
A process takes in 100 kg of materials. They count 2 kg of carbon dioxide for each kilogram, so 200 kg. One small input is a cooling gas called HFC-134a. Only 20 g of it leak out, which is 0.02 percent of the mass. The cut at one percent leaves it out. Is this fair?

*The sum.* One kilogram of this gas warms the ground as much as 1300 kg of carbon dioxide, counted over a hundred years [@ukfactors2025]. So the leak counts $0.020 \times 1300 = 26$ kg.

*Its share.* $26/(200 + 26) = 12$ percent.

*Look back.* It is the smallest of the small by mass, and by climate it is one eighth of the whole. A cut by mass is only fair when all inputs are of the same kind. So a careful person cuts twice, by mass and by climate, and asks once more: is there something poisonous, rare or strong in the list?
:::

## Two products and one fence {#sec:lca-two-products}

One more line runs *inside* a plant. A saw mill makes 8 kg of boards and 2 kg of chips, and 10 kg of carbon dioxide belong to both together. (The numbers are invented.) How much belongs to the boards?

You can share by mass: the boards get 8.0 kg. You can share by money: when a kilogram of boards brings ten times as much as a kilogram of chips, the boards get 9.8 kg. Or you do not share at all. You make the unit larger, "8 kg of boards *and* 2 kg of chips", and add to the other product something that does the job of the chips.

No measurement tells you which one is right, because the carbon dioxide carries no name. It is the question of Chapter 3 about the salt with a price (@sec:cta-same-salt), with gas in place of salt. The third way avoids the quarrel, and it costs the most work.

## Four parts {#sec:lca-four-parts}

What we have done so far has a name and an order that people agreed on. A **life cycle assessment** is an account of the whole life of a product or a service, from the raw materials to the end, in four parts [@epalca2006; @rebitzer2004].

::: figure fig:lca-four-parts {fig=t3-10-four-parts width=1}
The four parts. The violet arrows go back. Nobody walks through this picture once from top to bottom.
:::

1. *Goal and line.* Who asks, and what for? What is the unit, and where does the line go?
2. *The table of flows.* What does each process take in, and what does it give out? This is Section 10.3.
3. *Impact.* What do the flows do to the climate, to the water and to the land? This is Section 10.4.
4. *Reading.* Which number decides? What is weak? Then you go back and mend it. This is Section 10.5.

Two international standards describe these parts, ISO 14040 and ISO 14044. They cost money, and we have not read them. We follow a report of the environment agency of the United States, which has the same four parts [@epalca2006]. This report also says what such an account cannot do. It does not tell you which product is the cheapest, and not which one works best.

::: figure fig:lca-check-inside {fig=t3-10-check-inside-or-outside width=1}
A bakery. The service is a thousand loaves at the door. Which of the six things belong inside the line?
:::

::: check chk:lca-inside (Check yourself)
1. Look at @fig:lca-check-inside. For each letter say inside or outside, and give a reason in one sentence.
2. For which letter do two careful people give different answers? What should they do?
3. A firm that sells electric cars prints: "no carbon dioxide on the road". Where does its line go? Which line would you ask for?
:::
