---
title: After a meal
---

An example person eats bread. Starch is cut to glucose in the gut, and the glucose goes into the blood. Within an hour many spoons arrive. What happens to them?

## A level between two flows {#sec:bdy-level}

::: figure fig:bdy-day-of-the-blood {fig=b2-14-day-of-the-blood width=1}
The glucose of one volunteer from midnight to midnight, measured every five minutes in the fluid between the cells. One curve from open data [@hall2018]. The study does not say when this person ate.
:::

@fig:bdy-day-of-the-blood has a flat part and some hills. A level tells you nothing about how much flows. Water in a bath can stand still with the tap closed, and also with the tap and the drain wide open.

::: example ex:bdy-spoon (How long does the spoon last?)
An example person has 5 L of blood with 5 mmol/L of glucose, and the brain uses 120 g a day. How long would the glucose of the blood last?

*Estimate.* A few grams, and 5 g an hour: about one hour.

*Solution.* $5\ \mathrm{L} \times 5\ \mathrm{mmol/L} = 25$ mmol, and $0.025 \times 180.2 = 4.5$ g. In an hour the brain uses $120/24 = 5.0$ g. So $4.5/5.0 = 0.90$ h, or 54 minutes.

*Check.* Eight hours of sleep need $8 \times 5.0 = 40$ g, nine times the spoon. The other organs also take some. So the liver must give at least 40 g in this night.
:::

The rule behind it is one for all stores:
$$ t = \frac{\text{store}}{\text{rate of use}}. $$ {#eq:bdy-store}
It holds as long as the rate stays the same and nothing comes in.

And the flat part of the curve has a rule as well.

::: law law:bdy-balance (The balance of blood glucose) {lean="none: a balance of what is measured" evidence=lab:bdy-curves-of-a-day}
When the level of glucose in the blood stays the same for some hours, as much glucose comes into the blood as leaves it. When the level rises, more comes in than leaves.
:::

It is the conservation of matter, and nothing more. But see how sharp it is. In @fig:bdy-day-of-the-blood the mean of the first hour is 4.46 mmol/L, and that of the sixth hour is 4.25. In 5 L of blood this is a loss of 1 mmol, or 0.2 g. In the same five hours the brain of our example person takes 25 g. So what came in was equal to what went out, to about one part in a hundred. No cook who fills a pot by eye could do it.

## Insulin brings the doors {#sec:bdy-doors}

When glucose rises, certain cells in the pancreas notice it, and they let *insulin* go into the blood. Insulin is a small protein: 51 amino acids in two chains [@wikipediainsulin2026]. It burns nothing and builds nothing. It is a message.

A muscle cell has a protein on its outside that insulin fits, the *insulin receptor*. When insulin sits down on it, something changes on the *inside* of the wall, and one enzyme calls the next one, as in @sec:trf-stages.

::: figure fig:bdy-insulin-lock {fig=b2-14-insulin-and-its-lock interactive=insulin-and-its-lock width=1}
Insulin on two pieces of its receptor. Each line follows a chain from amino acid to amino acid. The two chains of insulin are in colour, and the pieces of the receptor are grey. Other proteins of the crystal are left out. Drawn from the entry 4OGA [@pdb4oga].
:::

What does the call reach? Glucose cannot go through the oil of a cell wall. It needs a door. The door of muscle and fat cells is a protein with the name GLUT4. When there is little insulin, most of these doors are not in the wall at all. They sit inside, in small bubbles of membrane. The call sends the bubbles to the wall. They melt into it, and now the doors stand where they are of use [@wikipediaglut42026].

::: figure fig:bdy-doors {fig=b2-14-doors-come-up width=1}
The wall of a muscle cell. Left, little insulin: the doors for glucose are in bubbles inside. Right, insulin sits on its receptor: the bubbles have joined the wall, and glucose comes in. Not to scale; the numbers of the doors are invented.
:::

Note what insulin does *not* do. It does not push glucose through the door. The glucose runs in by itself, from much to little, and the first step of glycolysis catches it.

Brain and red blood cells have other doors, which are always in the wall. So they get their glucose with or without the message. After a meal everybody may eat. When the message is gone, the doors of muscle and fat go in again, and the brain keeps its place at the table.

The message does more than open doors. It closes the supply.

::: definition def:bdy-insulin-action (The action of insulin) {lean="none: a definition of a word for several effects"}
The **action of insulin** is what the cells do when insulin sits on their receptors: muscle and fat cells bring more doors for glucose into their walls, liver and muscle build glycogen, the liver gives less glucose to the blood, and fat tissue lets go of less fatty acid.
:::

All four go in the same direction: glucose leaves the blood, and stores fill up. A second messenger, *glucagon*, comes from neighbouring cells in the pancreas when glucose is low, and it tells the liver the opposite [@wikipediainsulin2026].

## Into the tree {#sec:bdy-tree}

In the cell the glucose becomes glucose 6-phosphate and is tied to glycogen. In Chapter 13 you saw the switch: a phosphate comes off two enzymes, the one that builds wakes up, and the one that cuts goes to sleep (@sec:trf-one-acid). Insulin turns this switch.

Why is glycogen a tree and not one long thread? The enzymes work at the *ends* of the chains. A thread has one such end. A tree has many.

::: figure fig:bdy-branches {fig=b2-14-branch-by-branch width=1}
A tree of glucose units with four tiers. Each chain carries two new ones. The enzymes work only at the outer ends, marked in colour. A thread with the same number of units has one such end.
:::

A usual model of a grain has chains of 13 units, two new chains on each old one, and 12 tiers [@liuglycogen2021]. Then there are $1 + 2 + 4 + \dots + 2^{11} = 4095$ chains with 53 000 units, and 2048 of the chains are at the outside. So 2048 enzymes can work on one grain at once. This is why the store can take in a meal in an hour and pay out for a sprint in a second.

When the trees of the liver are full, the liver can turn the rest into fat, and fat tissue keeps it [@wikipediainsulin2026]. That road goes in one direction only. From acetyl groups there is no way back to sugar (@sec:ket-count-carbon).

::: figure fig:bdy-after-a-meal {fig=b2-14-after-a-meal-map width=1}
The map some time after a meal. The wide streets are open: from sugar to glycogen, through glycolysis to the acetyl group, and from fatty acids to the store of fat.
:::

::: check chk:bdy-after-a-meal
@fig:bdy-check-meal shows a muscle cell and a liver cell in two states, with arrows for the glucose.

1. Which state is the hour after a meal? Name two signs.
2. In which state would a red blood cell get more glucose through its doors?
3. The level in the blood stands still for some minutes at the top of a hill. What is true for the two flows then?
:::

::: figure fig:bdy-check-meal {fig=b2-14-check-after-a-meal width=1}
For @chk:bdy-after-a-meal. Two cells in two states.
:::
