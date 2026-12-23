---
title: Why OH Has No Fixed Place
---

## Fifteen addresses {#sec:exh-addresses}

In Chapter 7 a $\ce{CH3}$ on oxygen stood near 3.8 in every tube. You could trust it within a tenth of a ppm. Let us try the same with OH. We took the measured curves of ten substances and looked for the hydrogens on oxygen. The records do not list them, so we read the places ourselves (@fig:exh-oh-wanders).

::: figure fig:exh-oh-wanders {fig=a2-09-oh-wanders width=1}
Where the hydrogens on oxygen stand. Each short bar is one OH of one substance, and a wide bar is a broad signal. For comparison, the last row has the $\ce{OCH3}$ groups of four of the same substances. Measured: records 520, 540, 582, 583, 585, 586, 592, 597, 602 and 612 of the BMRB [@bmrb2026]; the places of the OH are our reading of the curves.
:::

An OH on a $\ce{CH2}$ group stands near 1.7 in $\ce{CDCl3}$ and between 4.4 and 4.8 in DMSO. It is the same kind of group. An OH on a ring goes from 8.0 to 10.6 in one single solvent. If a table gave you one number for "OH", it would be useless. Books give a range from 1 to 5 for an alcohol, and this is an honest way to say that nobody knows. An encyclopedia says it without any number: such protons have no characteristic shift [@wikipediahnmr2026].

Why does this hydrogen wander so far, when the $\ce{OCH3}$ stands still? There are two reasons, and they work together.

## The place is a mean {#sec:exh-mean-place}

The first reason is the [[hydrogen-bond]]. You know from volume P1 that a hydrogen on oxygen holds on to a lone pair of another molecule. The neighbour's pair pushes the electrons of the O-H bond back. The proton stands in a thinner cloud, and Chapter 7 told you what follows: it moves to the left, by several ppm.

The second reason is speed. A molecule of an alcohol holds on to a neighbour for a short moment only. Then it lets go, and holds on to another one. This happens many million times in a second. The instrument needs a good part of a second to listen to one signal. So it cannot see the free OH and the bound OH apart. It hears the mean of both:

$$ \delta = p_\text{free}\,\delta_\text{free} + p_\text{bound}\,\delta_\text{bound}, \qquad p_\text{free} + p_\text{bound} = 1. $$ {#eq:exh-mean}

::: example ex:exh-mean-place (A place that belongs to nobody)
Say that the free OH of an alcohol stands at 0.8 ppm and the bound one at 5.0 ppm. In a thin solution 20 percent are bound, and in a thick one 70 percent. Where is the signal? (The numbers are invented for this page.)

*Thin.* $0.8 \times 0.8 + 0.2 \times 5.0 = 0.64 + 1.00 = 1.64$ ppm.

*Thick.* $0.3 \times 0.8 + 0.7 \times 5.0 = 0.24 + 3.50 = 3.74$ ppm.

*Look.* It is the same substance, the same solvent and the same instrument. Only the amount in the tube has changed, and the signal has moved by 2.1 ppm. At 1.64 there is not a single OH that "stands at 1.64". There are free ones and bound ones, and the place between them is a mean.
:::

::: figure fig:exh-chain {fig=a2-09-chain-of-oh width=1}
Many neighbours and few. In a thick solution most of the OH groups hold on to another one. In a thin one most are free. The dashed lines are hydrogen bonds. A drawing, not to scale.
:::

Now you can foretell the direction of each move.

- *More substance in the tube*: more hydrogen bonds, and the signal goes left.
- *A solvent that takes hydrogen bonds*, as DMSO: nearly every OH is bound to it, and the signal stands far to the left. There it hardly depends on the amount of substance.
- *A warmer tube*: the bonds open more often, and the signal goes right.
- *Water in the tube*: water has OH, too. If the swap between both is fast, they have one signal together, at the mean of all.

The last point has a witness. In record 540, a small alcohol in $\ce{CDCl3}$, the hill of the OH has an area of 1.6 instead of 1. Where do the other 0.6 hydrogens come from? The tube is not wrong, and the formula is not wrong either. A little water was in the solvent, and it hides in the same hill. We cannot prove this from the record. But it is the simplest reading, and no drop has been dropped to test it.

## A hill or a comb {#sec:exh-hill-or-comb}

@fig:exh-sharp puts two alcohols side by side. Both have the group $\ce{CH2-OH}$. In $\ce{CDCl3}$ the OH makes a broad hill, 32 Hz wide. In DMSO it makes a comb with three sharp teeth.

::: figure fig:exh-sharp {fig=a2-09-sharp-in-dmso width=1}
Two hydrogens on oxygen, drawn with the same width in hertz. Left: a broad hill at 1.85, (3-methylphenyl)methanol in $\ce{CDCl3}$, record 540. Right: three teeth at 4.42, 5.1 Hz apart, the alcohol group of 3-(4-hydroxy-3-methoxyphenyl)propan-1-ol in DMSO, record 585. Measured: BMRB, both by Francisca Jofre, Mark Anderson and John Markley, 500 MHz [@bmrb2026].
:::

What does the comb tell you? Three teeth mean two neighbours: the $\ce{CH2}$ next door. To feel its neighbours, the hydrogen must stay with them for some time. In a molecule that it leaves after a millisecond it learns nothing about the $\ce{CH2}$. So in DMSO this OH stays, for a tenth of a second and longer. The oxygen atom of DMSO holds it with a hydrogen bond, and there is little water, acid or base to help it over.

In $\ce{CDCl3}$ the OH had no time. It went from house to house, and the neighbours blurred.

There is a second witness for this. If the OH feels the $\ce{CH2}$, the $\ce{CH2}$ must feel the OH. In record 585 this is so: the $\ce{CH2}$ at 3.40 has four lines. It has the other $\ce{CH2}$ of the chain next door *and* the OH, three hydrogens in all. In heavy water it would lose one tooth. So a drop of heavy water changes even the signals that stay. Their combs become simpler, and that is often the better clue.

::: check chk:exh-wanders
1. An unknown in $\ce{CDCl3}$ has a broad signal at 3.1. A chemist takes half as much substance and measures again. The signal now stands at 2.4, and all others have stayed. What does this tell you, and was heavy water needed for it?
2. A friend reads, "OH at 5.3, so it is a phenol, because my table has 4 to 7 for phenols". What do you answer?
3. In a sheet in DMSO a comb with *two* teeth stands at 4.35, with the area 1, and it leaves with heavy water. How many hydrogens live next door to this OH? Which of these three can it be: ethanol, propan-1-ol, propan-2-ol?
:::

So never hang a verdict on the place of an OH. Hang it on what the OH *does*. It leaves with heavy water. It moves when the solution becomes thinner or warmer. It swells when water comes in. No hydrogen on carbon does any of this.

One word came back all the time in this section: *fast*. Fast for whom? Where is the border between "I see two" and "I see one"?
