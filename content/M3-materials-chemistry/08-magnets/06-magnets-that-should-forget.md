---
title: Magnets that should forget
---

So far iron was the loser. Now the job changes, and the loser wins. Between a power station and your socket stand many transformers, and in each of them iron turns its magnetization round a hundred times in a second. A material that remembers would be a disaster here.

## A job for iron {#sec:dom-job-for-iron}

A transformer has two coils on one core. The first coil makes a field that goes up and down with the current. The core multiplies it, since its moments follow and add their own flux. The second coil feels the change and gives a current of another voltage.

What does this job ask? A large $M_\mathrm{s}$, so that a small core carries much flux. A coercivity near zero, so that each turn costs little. That is iron in both points. Most cores are made of a steel with about three percent of silicon. Its coercivity is 0.03 to 0.07 kA/m [@wikipediacoercivity2026], ten thousand times less than in a good permanent magnet.

The same job in other clothes stands in each charger, in the small coils of a phone, and in the head that writes on the disc of a computer. The head must turn in an instant. The disc below it must remember for years. So one device needs a soft and a hard magnet side by side, a hair apart and less.

## What a turn costs {#sec:dom-what-a-turn-costs}

One walk round the loop turns its area into heat. Fifty walks in a second turn fifty areas into heat, all day and all night.

::: example ex:dom-loss (Two cores at the socket)
*Question.* A core of 10 kg has a loop with 100 J/m³ and works at 50 Hz. How much heat does it give? What would a core of a hard magnet give?

*The soft core.* The steel has 7650 kg/m³ [@wikipediaelectricalsteel2026]. So the core has $10/7650 = \qty{1.31e-3}{m^3}$, and
$$ P = 100 \times \qty{1.31e-3}{} \times 50 = \qty{6.5}{} \ \text{W}. $$

*A hard core.* Take a loop like a rectangle with 1.2 T and 900 kA/m to both sides. Its area is $4 \times 1.2 \times 900{,}000 = \qty{4.3e6}{J/m^3}$, or 43,000 times more.

*Look back.* The soft core gets warm. In the hard one a single round would heat each cubic centimetre by 4.3 J, enough for one degree and a bit. At 50 rounds in a second the thought ends by itself. All numbers except the density are chosen by us.
:::

::: figure fig:dom-loss-in-a-core {fig=m3-08-loss-in-a-core width=1}
Heat of a core of 10 kg against the area of its loop, for 50 and for 60 rounds in a second. The mark is our example.
:::

## Thin sheets {#sec:dom-thin-sheets}

There is a second heat that no loop shows. A field that changes drives currents, not only in the second coil. It drives them in the core too, since iron is a metal. These currents run in circles inside the iron and warm it. They are called eddy currents.

You can cut their way. Look at a core from above. In a thick block the circles are wide. Cut the block into thin sheets with a coat that does not conduct, and each circle must fit into one sheet. The heat of a thin sheet falls with the square of its thickness [@wikipediaeddycurrent2026]. Half the thickness gives a quarter of the heat.

::: figure fig:dom-thin-sheets {fig=m3-08-thin-sheets width=1}
A block and the same iron in sheets, seen along the field. The currents run in circles. In the sheets each circle is narrow, and little heat is left.
:::

The silicon in the steel does the same in another way. It makes the resistivity about five times as large as in pure iron [@wikipediaelectricalsteel2026], so the currents are weaker. It takes away a little of $M_\mathrm{s}$, and the trade is worth it. It is a good example of a property that is bought with another one.

In a small charger the field turns not fifty times in a second but a hundred thousand times and more. No sheet is thin enough for this with ease. Here the ferrites come back, this time soft ones with a cubic cell, cousins of magnetite. They are oxides and hardly conduct. Their $M_\mathrm{s}$ is small, but at so many rounds a core can be small as well.

So the family of ferrites has members at both ends. The hard one has a cell with one long axis, the soft one a cube. The atoms are nearly the same. The crystal decides what they are good for.

## Who gets which job {#sec:dom-who-gets-which-job}

Hold the two lists beside each other, and the choice is easy.

| | remembers: hard | forgets: soft |
| --- | --- | --- |
| Coercivity | above 100 kA/m | below 1 kA/m |
| Loop | wide | narrow |
| Cell | one easy axis | cube, many equal directions |
| Grains and faults | small grains, walls held | large grains, few faults |
| Jobs | speaker, motor, lock of a door | transformer, coil, head that writes |

The same fault that is a gift in the left column is a defect in the right one. That is why "good quality" says nothing about a magnet before you know its job.

::: check chk:magnets-that-should-forget
1. The core of a transformer hums and gets warm. Name two sources of its heat, and one cure for each.
2. An electromagnet on a crane lifts a car from a heap of scrap and lets it fall into a press. Which of the two kinds of iron does its core need, and what happens with the other?
3. The same core runs at 60 Hz in place of 50 Hz, with the same loop. What happens to the heat of the loop?
:::
