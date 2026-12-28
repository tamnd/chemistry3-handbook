---
title: What Did You Count?
---

One plant, one day, one product. Three honest people come out at the gate, and each one tells you its E. The numbers are 1.2, 2.6 and 27.6. Nobody lied.

## One day, four numbers {#sec:cta-one-day}

What did each of them count? This is the first question to ask when you hear an E. Here is the day.

::: example ex:cta-one-batch (One batch in four ways)
For one kilogram of product an invented plant takes 2.2 kg of reagents, 14 kg of solvent and 25 kg of water. At the end 90 percent of the solvent is boiled off, caught, and used again. Find E in four ways.

*Way 1, neither solvent nor water.* The waste is $2.2 - 1 = 1.2$ kg, and $E = 1.2$.

*Way 2, with the solvent that is lost.* A tenth of 14 kg does not come back, and this is 1.4 kg. So $E = 1.2 + 1.4 = 2.6$.

*Way 3, with the water too.* $E = 1.2 + 1.4 + 25 = 27.6$.

*Way 4, all solvent and all water, as if nothing came back.* $E = 1.2 + 14 + 25 = 40.2$.

*Look back.* Between the first and the last number lies a factor of more than 33. No reaction was changed, no gram was saved. Only the line was drawn in another place.
:::

::: figure fig:cta-four-numbers {fig=t3-03-one-day-four-numbers width=1}
The batch of the example, counted in four ways. The reagents are the small part at the left. Water is nearly everything, as soon as one counts it.
:::

Sheldon has names for the ends of this list. The *simple* E leaves out solvent and water. The *complete* E takes all of both and lets nothing come back. The truth of a real plant lies between them [@sheldon2018].

::: figure fig:cta-line-around {fig=t3-03-line-around-the-batch width=1}
The same box with three dotted lines. Whoever says E must say which line was meant.
:::

Why did anybody leave the water out? In many processes there is so much of it that it hides all the rest. If a plant saves one kilogram of 2.2 kg of reagents, the E of Way 3 falls from 27.6 to 26.6, and nobody will notice. But "leave it out" has a price as well. Dirty water must be cleaned, and Chapter 6 shows what it costs to boil it. So the good habit is to give *two* numbers, and to write the words beside them.

::: figure fig:cta-draw-line {fig=t3-03-cta-draw-your-own-line width=1 interactive=cta-draw-your-own-line}
Draw your own line. The three sliders are the solvent that comes back, and two switches: does the solvent count, does the water count? The book shows the batch with 90 percent back and with both switches on.
:::

## What fills the bin of a medicine {#sec:cta-fills-the-bin}

With this in mind, look into the bin of the top rung.

::: figure fig:cta-in-the-bin {fig=t3-03-what-is-in-the-bin width=1}
What a process for a medicine throws away, with solvent and water counted. More than four fifths never had a chance to become product.
:::

In a survey of the medicine firms, 58 percent of the waste was solvent, 28 percent was water and 8 percent were raw materials [@sheldon2018]. The rest is of many kinds. All the thinking about atoms of @sec:cta-share works on the 8 percent. This does not make it useless, because a shorter road with fewer steps also needs less solvent. But if you only ask for the atom economy, you do not even look at the big heap. Chapter 4 begins here.

## The other side of the coin {#sec:cta-pmi}

A group of medicine firms prefers to ask from the other side. It does not ask what goes into the bin. It asks what comes through the gate.

::: definition def:cta-pmi (Process mass intensity) {lean="none: a definition, with nothing to prove"}
The **process mass intensity** is the mass of everything that goes into a process, divided by the mass of the product:
$$ \mathrm{PMI} = \frac{m_\mathrm{all\ in}}{m_\mathrm{P}}. $$ {#eq:cta-pmi}
Reagents, solvents, water and helpers all count. If something is left out, one says so.
:::

You can see at once how the two belong together.

::: theorem thm:cta-pmi-is-e-plus-one (PMI is E plus one) {lean="none: the mass balance divided by the mass of the product"}
If E and PMI count the same things, then
$$ \mathrm{PMI} = E + 1. $$ {#eq:cta-pmi-e}
:::

*Why.* All that goes in is product or waste. Divide the mass balance $m_\mathrm{all\ in} = m_\mathrm{P} + m_\mathrm{waste}$ by $m_\mathrm{P}$. The first term gives 1, the second E.

The condition is the important half of the sentence. For the batch of the example, with all solvent and all water, PMI is $2.2 + 14 + 25 = 41.2$, and the E of Way 4 is 40.2. That fits. With all solvent but without water PMI is 16.2. If somebody takes this 16.2 and the E of Way 2, he finds $2.6 + 1 = 3.6$, and wonders. The two numbers have different words beside them, so nothing has to fit.

Which one should you use? They have the same information. E goes to zero when a process gets perfect, and so it lets you feel how far you are. PMI is easy to find, because a firm knows what it buys. Sheldon calls them two sides of the same coin [@sheldon2018].

::: figure fig:cta-check-counted {fig=t3-03-check-what-was-counted width=1}
Three sentences from invented reports. Each one lacks a few words.
:::

::: check chk:cta-counted (Check yourself)
1. Which words are missing in each sentence of @fig:cta-check-counted?
2. Report 1 and report 3 are about the same plant. Can both be right?
3. The plant of @ex:cta-one-batch brings back 95 percent of its solvent and not 90. Find the new E in the four ways. Which two do not change, and what does this tell you?
:::
