---
title: The Heap
---

The driver with the bin has no equation. He has a scale. In the late 1980s a chemist took his side and weighed what whole factories throw away.

## Weigh what leaves {#sec:cta-weigh}

Roger Sheldon worked in industry, and he asked a simple question of one process after the other. How many kilograms of waste come with one kilogram of product? He published the answers in 1992 [@sheldon2018].

::: definition def:cta-e-factor (E factor) {lean="none: a definition, with nothing to prove"}
The **E factor** of a process is the mass of all waste divided by the mass of the product:
$$ E = \frac{m_\text{waste}}{m_\mathrm{P}}. $$ {#eq:cta-e-factor}
Waste is everything that goes in and does not end in the product. Beside each E stands what was counted: which solvent, which water.
:::

E has no unit, because it is kilograms over kilograms. A perfect process has E = 0. There is no upper end. And note the direction: with yield and atom economy we want a large number, with E a small one.

You do not need to look into the bin for it. With the mass balance (@eq:cta-in-out) the waste is what went in minus the product. For one step without solvent and without water,
$$ E = \frac{m_\text{in}}{m_\mathrm{P}} - 1 = \frac{1}{\mathrm{RME}} - 1. $$ {#eq:cta-e-and-rme}
The opening reaction has $E = 1/0.38 - 1 = 1.63$.

::: example ex:cta-e-from-list (E from a list)
One day in an invented plant. In: 120 kg of reagent A, 45 kg of reagent B, 6 kg of a salt for drying, 300 kg of solvent. Of the solvent 270 kg come back at the end. Out: 90 kg of product. Find E with the solvent that is lost and without water.

*The sum.* The lost solvent is $300 - 270 = 30$ kg. What went in and did not come back is $120 + 45 + 6 + 30 = 201$ kg. The waste is $201 - 90 = 111$ kg, and
$$ E = \frac{111}{90} = \qty{1.2}{}. $$

*Look back.* The drying salt stands in no equation. It never touches a bond, and an atom economy does not see it. But it must be bought, and it lies in the bin. E sees it, because E does not ask for a reason.
:::

::: figure fig:cta-heaps {fig=t3-03-heap-for-one-kilogram width=1}
What the number means. Beside each square of product lies its heap, all at one scale. At E = 0.1 you have to look for it. At E = 100 you have to look for the product.
:::

## A ladder of branches {#sec:cta-ladder-of-branches}

Then Sheldon put the factories in order, not by what they make, but by how much. He saw a ladder.

| Branch | Product in a year, tonnes | E |
| --- | ---: | ---: |
| Oil refining | 1 to 100 million | below 0.1 |
| Bulk chemicals | 10,000 to 1 million | below 1 to 5 |
| Fine chemicals | 100 to 10,000 | 5 to above 50 |
| Medicines | 10 to 1000 | 25 to above 100 |

: E factors by branch, from Table 1 of [@sheldon2018]. With the solvent that is lost, without water. Where the loss of solvent was not known, Sheldon took a tenth of the solvent used.

::: figure fig:cta-ladder-of-e {fig=t3-03-ladder-of-e width=1}
The same table on a log scale. Each line to the right is ten times more waste. The less a branch makes, the more it throws away for each kilogram.
:::

Take care with these numbers. They are ranges, and they are old: most of them come from an inventory of the late 1980s. And the tenth of the solvent was, in Sheldon's own words, probably too friendly. So the ladder is right as an order of size. It is not a table of today's firms.

::: example ex:cta-ladder (Which heap is larger?)
A refinery makes 10 million tonnes of fuel in a year with $E = 0.1$. A firm makes 100 tonnes of a medicine in a year with $E = 60$. Who throws away more?

A guess first. E is 600 times larger for the medicine. So?

*The sum.* The waste of a year is E times the product.
$$ 10^7\ \text{t} \times \qty{0.1}{} = \qty{1000000}{}\ \text{t}, \qquad 100\ \text{t} \times 60 = 6000\ \text{t}. $$

*Look back.* The small E makes the large heap, 170 times larger. E is waste for *one kilogram*. For the heap of a branch you must multiply by the kilograms. If you want to help a river, look at the heap. If you want to know who works badly, look at E.
:::

::: figure fig:cta-small-e {fig=t3-03-small-e-large-heap width=1}
The ladder with the tonnes beside it. Along a dashed line the waste of a year is the same. The dot is the refinery of the example, the square is the medicine.
:::

## Why medicines stand at the top {#sec:cta-why-medicines}

It would be easy to say that chemists of medicines are careless. They are not. Four reasons stand behind the number, and you can find them in any laboratory.

::: figure fig:cta-why-medicines {fig=t3-03-why-medicines-waste width=1}
Four reasons for a tall heap. Only one of them has to do with reactions.
:::

A medicine has a large molecule, and it takes many steps. Each step has its own heap, and we add them in @sec:cta-add-the-steps. It must be pure, and each cleaning takes solvent. It is made in small batches in a kettle that serves for many products, and the kettle is washed between them. And it must reach the patient soon. Once an office has permitted one way to make it, a change needs new papers and new tests. So a way that was good enough for the first gram often stays for the first tonne [@sheldon2018].

This is also good news. A tall heap with four reasons has four places where one can begin. Chapters 4, 5 and 6 take solvent, metals and energy.

::: figure fig:cta-check-ladder {fig=t3-03-check-read-the-ladder width=1}
Two plants on the map of tonnes and E, R as a dot and S as a square.
:::

::: check chk:cta-ladder (Check yourself)
1. To which branch would you count plant R of @fig:cta-check-ladder, and to which plant S? Use the table.
2. Which of the two makes more waste in a year, and how many times more?
3. Can E be smaller than zero? Can it be zero for a reaction with an atom economy of 90 percent, if one sells the by-product?
:::
