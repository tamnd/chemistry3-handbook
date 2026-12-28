---
title: The Traffic Light
---

On the wall of many laboratories hangs a sheet with names of liquids. Some names stand on green paper, some on yellow, some on red. You are in a hurry, you look for your liquid, and you see its colour. That takes three seconds. Somebody else worked on this sheet for a year. What did they ask, and did they ask it for *you*?

## A list with an author {#sec:svt-list-with-an-author}

::: definition def:svt-solvent-guide (Solvent guide) {lean="none: a definition, with nothing to prove"}
A **solvent guide** is a list of liquids in which each one gets marks for some hazards and burdens. The marks are put together to one field or one number. A guide always has an author, a year and a use for which it was made.
:::

A maker of medicines published the first guide of this kind in 1999, with 35 liquids. Others followed, and each firm made its own. In 2014 a common project laid the guides beside each other and made one list of them [@welton2015]. That list has six fields. The best is "recommended", and the worst is "highly hazardous".

::: figure fig:svt-one-guide {fig=t3-04-one-guide width=1}
Ten of our twelve liquids in the fields of the common list of 2014. Two of them stand on no field, because the list does not have them.
:::

This figure has no green and no red. We print the *words* of the fields, because the words can be asked. Recommended by whom? Hazardous for whom, and when? A colour does not answer.

Did you see where water stands? It shares its field with ethanol and 1-butanol. So "recommended" does not mean "no hazard". Ethanol catches fire easily, and it stands there all the same, because a plant knows how to keep a flame away from it. It is much harder to take back what a liquid has done to a nerve.

## One mark from four {#sec:svt-one-mark}

How does one get from a pile of facts to one field? Most guides first give marks for a few large questions. In the table that we used for the map there are four of them, each from 1 (bad) to 10 (good): waste, health, fire and reaction, water and air. Then the four become one:
$$ G = \sqrt[4]{W \times H \times S \times E}. $$ {#eq:svt-one-mark}

Here $W$, $H$, $S$ and $E$ are the four marks in this order. (This $E$ is a mark, and not the E factor.) Why a product, and not the average that you know from school?

::: example ex:svt-one-mark (A ten and a three)
Sulfolane is a heavy, oily liquid. It hardly burns. In the table of 2021 it has the marks 5.2 for waste, 3.2 for health, 10.0 for fire and 6.0 for water and air [@larsen2021]. What is its mark, and what would the average say?

*The product.* $G = \sqrt[4]{5.2 \times 3.2 \times 10.0 \times 6.0} = \sqrt[4]{998} = 5.6$.

*The average.* $(5.2 + 3.2 + 10.0 + 6.0)/4 = 6.1$.

*Look back.* The product pulls the mark down when one of the four is low. That is wanted: a perfect mark for fire should not hide a poor one for health. But it is hidden a little still. Whoever reads only 5.6 does not learn that the trouble is health.
:::

Now a second look at water. Its mark is 7.3, and butyl acetate has 7.5. Is water worse than a liquid that burns? Ask the four marks. Water has 9.5 for health and 8.9 for fire, but only 3.7 for waste. Dirty water cannot be burned for heat, and to get something out of it one must boil it. The table was written for people who have to do something with the *used* liquid. For them this is a fair mark.

## Two guides, one liquid {#sec:svt-two-guides}

::: figure fig:svt-two-guides {fig=t3-04-two-guides-differ width=1}
Four liquids in two guides. Left the field of the common list of 2014, right the marks of the table of 2021, with the lowest one drawn dark.
:::

Take sulfolane again. The common list of 2014 puts it in its best field. The table of 2021 gives it 3.2 for health, and among its labels stands "may harm an unborn child". Did one of them make a mistake? Not at all. The two asked at different times and in different ways. The first compared what firms had decided *until then*. The second counted from the labels that stood in its source *when it was made*. Labels change when somebody finds something out.

Or look at acetone and toluene. The table gives both nearly the same mark, 5.9 and 6.0. In the list they are a whole field apart. The table finds acetone poor for waste, because it mixes with water in any ratio. It finds toluene poor for water and air. One number cannot tell these two stories. The four marks can.

> **Read a guide from its foot.** Who wrote it, when, and for which use? Only then look at the colour.

## The same liquid at three tables {#sec:svt-three-tables}

The paint in a tin at home also has a solvent. It has one job there: to keep the paint wet until it is on the wall. Then all of it goes into the air of the room, and nobody brings it back. In a paint factory the same liquid can go round in a closed loop.

A group that made guides for paints saw this and wrote *two* lists. The list for the factory has a mark for "can it be brought back". The list for paint at home leaves this mark out, and it looks harder at the air of a room [@kemp2026]. The liquid is the same. The question is another one.

::: figure fig:svt-who-wrote-it {fig=t3-04-check-who-wrote-it width=1}
An invented liquid with four invented marks, and three people who want to use it.
:::

The same group also warns of its own colours. To press everything into one overall red, yellow or green can work against its own aim, because the best liquid depends on the case [@kemp2026]. And a review of the field says something that may surprise you in a book on green chemistry. The idea that a liquid *is* green, by itself, is "somewhat naive, even irrelevant" [@welton2015]. A liquid stands in a bottle and does nothing. Only a process has a heap, a heat and a danger.

::: check chk:svt-guide (Check yourself)
1. In @fig:svt-who-wrote-it, which mark matters most for each of the three people, and which one hardly at all? Who may use this liquid with a quiet mind?
2. A liquid has the marks 9, 9, 9 and 1. Compute the mark $G$ and the average. Which of the two would you print on the wall?
3. A seller says: "Our cleaner is in the best field of the guide." Which three questions do you ask?
:::
