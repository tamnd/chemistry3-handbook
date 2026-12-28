---
title: When All Trays Are Full
---

In a canteen there is food enough, the cook is awake, and people stand in line. Yet nothing moves. All the trays lie dirty on the tables, and nobody brings them back.

## A small stock that goes round {#sec:fer-small-stock}

A cell has little NAD⁺. It is no food and no fuel. It is a tray that goes round (@fig:fer-round). Step 6 of glycolysis loads it with two electrons, and it becomes NADH. Then somebody has to unload it, and it can go back to step 6.

::: figure fig:fer-round {fig=b2-06-trays-come-round width=1}
The trays go round. Above, step 6 loads two of them for each glucose. Below, a last step takes the electrons off again. What the last step makes from them is the subject of this chapter.
:::

One glucose loads two trays, so the trays must be emptied as fast as they are loaded. If the last step is missing, glycolysis goes on for a while with the stock of empty trays. How long is "a while"?

::: example ex:fer-tray-stock (How long do the trays last?)
A muscle, invented for this page, holds 0.5 mmol of empty NAD⁺ in each kilogram. In hard work it sends 1 mmol of glucose per kilogram through glycolysis in each second. *No tray is emptied any more. When does glycolysis stop?*

*Solution.* Each glucose loads two trays, so 2 mmol of trays per kilogram are loaded in a second. The stock lasts for
$$ t = \frac{\qty{0.5}{}\ \text{mmol/kg}}{2\ \text{mmol/(kg s)}} = \qty{0.25}{s}. $$

*Check.* In this time only $0.25 \times 1 = 0.25$ mmol of glucose per kilogram has gone through. It has loaded $2 \times 0.25 = 0.5$ mmol of trays, and this is the whole stock.
:::

A quarter of a second! A step up the stairs takes longer. The numbers of this muscle are invented, but the point does not depend on them. The stock is small, and the stream through it is large.

In truth the path would slow down before the last empty tray is gone. Step 6 stands close to its rest, as you know from @ex:gly-step-six. In a red blood cell there are about a thousand empty trays for each loaded one, and below about 600 the step stands still. Take the other numbers of that cell, and load one tray in ten: the step already points backwards. So a cell needs more than *some* empty trays. It needs nearly all of them empty, all the time.

::: figure fig:fer-run-out {fig=b2-06-trays-run-out interactive=trays-run-out width=1}
The model of @ex:fer-tray-stock. Each line is one muscle. A part of the loaded trays is emptied again, from none at all to 90 percent. The more of them come back, the longer the stock lasts. Only with all of them does the line stay level. A computed model with invented numbers.
:::

Look at the line for 90 percent in @fig:fer-run-out. Nine trays out of ten come back, and still the path stops, after 2.5 s. *Nearly* balanced is not balanced.

## Somebody must take the electrons {#sec:fer-somebody}

Where can the electrons go? In a cell with oxygen they go to the mitochondrion and at the end to O₂, and Chapter 10 follows them. A yeast cell inside a ball of dough has no oxygen. A red blood cell has no mitochondria. A muscle in a sprint makes NADH faster than its mitochondria take it. All three have the same need, and none of them can wait.

The cell must find a taker in its own water. It has to be a substance that is there in any amount, and it must be made at the same speed as the full trays. There is one: the pyruvate that glycolysis has made. Two pyruvate come from each glucose, and so do two full trays. *What glycolysis has left over fits together two and two.*

::: definition def:fer-redox-balance (Redox balance) {lean="none: a definition of a word, with nothing to prove"}
A path is in **redox balance** if it empties as many carriers of electrons as it loads. Then it can go on for as long as it gets food, and no carrier appears in its net equation.
:::

Look back at @eq:gly-net with this word in mind. NAD⁺ stands on the left and NADH on the right, so glycolysis by itself is not in balance. No cell can live on @eq:gly-net and nothing else.

There is a law in this, and it is a strict one. You find it if you count electrons as you count atoms. Chapter 4 gave you the number that a molecule can give on its way to CO₂: 24 for glucose, 10 for pyruvate, 12 for lactate, 12 for ethanol and 0 for CO₂.

::: law law:fer-books-close (A fermentation keeps its electrons) {evidence=lab:fer-four-cups lean="none: a statement about cells that take no electrons from outside and give none away"}
In a fermentation that is in redox balance, the products that come from the sugar hold as many electrons as the sugar did. For glucose this number is 24.
:::

*Why?* The electrons leave the sugar on trays. In balance each tray gives them back to a piece of the same sugar. None of them goes to oxygen, and none comes from elsewhere. So the products must have them all. The law holds only for what comes out of the sugar. If a cell also builds itself from the sugar, then the new cell material belongs to the products, and it must be counted.

This law is a sharp tool. A friend tells you that he knows a microbe that turns sugar into nothing but CO₂ without any taker from outside. You need no laboratory to answer. CO₂ holds no electrons. Where did the 24 go?

::: check chk:fer-full-trays
@fig:fer-check-trays shows four cells with their trays. None of them has oxygen.

1. Which cell can go on? In which order do the others stop?
2. In cell C somebody pours in more glucose. Does this help?
3. Cell D has lost the enzyme of the last step. Name two things that pile up.
4. What would a cell lose if it got rid of its full trays and threw NADH out through the wall?
:::

::: figure fig:fer-check-trays {fig=b2-06-check-full-trays width=1}
For @chk:fer-full-trays. Each cell with its stock of ten trays and with what goes in and out in a second. All four are invented.
:::
