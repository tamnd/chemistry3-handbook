---
title: Another seat
---

You add more and more substrate, and the enzyme stays slow. Nothing helps. This is no failure of the experiment. It is the result: whatever slows this enzyme does not sit where the substrate sits.

## Slower hands {#sec:inh-slower-hands}

Suppose that the protein has a second place, away from the pocket, and that a brake fits there. The pocket is free. Substrate comes in and goes out as before. But a protein is not a stone. You saw in Chapter 6 how a small molecule between the chains of haemoglobin changes the grip of four pockets that are far away (@sec:hbn-more-guests). In an enzyme such a guest can push one side chain out of its place by the width of an atom, and that can be enough to stop the work in the pocket.

Take the simplest case. The brake sits down equally well whether the pocket is full or empty, and an enzyme with the brake does no work at all. Then the brake takes the same share of the enzymes at any amount of substrate. Of the pockets that are full, only the share $1/(1 + [\mathrm{I}]/K_\mathrm{I})$ belongs to enzymes without a brake. The rate is
$$ r = \frac{r_\mathrm{max}}{1 + [\mathrm{I}]/K_\mathrm{I}}\cdot\frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:inh-other-seat}

This time $K_\mathrm{M}$ stays and the *highest rate* goes down (@fig:inh-slower-hands). It is as if somebody had taken away a part of the enzyme. More substrate cannot repair that.

::: figure fig:inh-slower-hands {fig=b1-09-slower-hands width=0.97}
A brake on another seat, in amounts of 0, 1 and 3 times its $K_\mathrm{I}$. The heights go down to a half and to a quarter. The dots mark half of each height, and all three stand above the same amount of substrate.
:::

Go back to the bottom row of @fig:inh-same-or-other and compare the two boxes. The number of brakes on the enzymes is the same at little and at much substrate. The guests fill the pockets, and six of the twelve do nothing with them.

::: example ex:inh-two-kinds (One table for both)
The substrate is at $K_\mathrm{M}$. The inhibitor is at 0, 1, 2 and 5 times its $K_\mathrm{I}$. What share of the highest rate is left, for each kind of brake?

*Solution.* On the same seat the share is $1/(2 + x)$ with $x = [\mathrm{I}]/K_\mathrm{I}$. On another seat it is $\tfrac12 \cdot 1/(1 + x)$.

| $[\mathrm{I}]/K_\mathrm{I}$ | 0 | 1 | 2 | 5 |
| ---------------------- | --- | --- | --- | --- |
| same seat | 0.50 | 0.33 | 0.25 | 0.14 |
| another seat | 0.50 | 0.25 | 0.17 | 0.083 |

*Check.* Now take ten times as much substrate, with $x = 2$. The same seat gives $10/(10 + 3) = 0.77$, and another seat gives $0.909/3 = 0.30$. At $K_\mathrm{M}$ the two shares were 0.25 and 0.17, which is hard to tell apart with a ruler. In the crowd they are far apart.
:::

So if you have only a few tubes, spend them at *both* ends, one with little substrate and one with a flood of it. The middle tells you least about the kind of the brake.

## Where the other seat is, and two names {#sec:inh-two-names}

A brake that sits down with and without the substrate is only one case. Another brake might fit only when the substrate is already in, because the substrate closes a gap or opens one (@fig:inh-other-place).

::: figure fig:inh-other-place {fig=b1-09-where-the-other-seat-is width=0.97}
A protein with two places. *a* The brake sits in the second place, whether the pocket is full or empty. Books call this *noncompetitive*. *b* The brake fits only beside a substrate. Books call this *uncompetitive*. Then both numbers of the law go down together.
:::

The two names sound alike and mean different things. Students mix them up, and when they are asked about a brake, many can say which constant changes and few can say what the molecules do [@rodriguez2019a]. So do not learn the names first. Draw the enzyme, put the brake where it goes, and count. In real enzymes a brake often sits more firmly in one of the two states than in the other. Then the case lies between the pictures, and @exr:inh-general has the law for it.

What is a second seat good for? A brake on the seat of the substrate must resemble the substrate. A brake on another seat may have any shape. So a cell can slow an enzyme with a molecule that has nothing to do with its substrate. This is how the *last* product of a long path can slow the *first* step, and you will meet it in Chapter 14 of this volume.

::: figure fig:inh-check-excess {fig=b1-09-check-excess width=0.97}
For the check below. The rate with a brake as a share of the rate without it, at the same amount of substrate (invented).
:::

::: check chk:another-seat
1. @fig:inh-check-excess shows two brakes in a way that is new to you. Which line belongs to a brake on the same seat? Why does it rise?
2. The level line lies at 0.40. What is $[\mathrm{I}]/K_\mathrm{I}$ for this brake?
3. A brake halves the rate at every amount of substrate. A friend says: "Half of the enzyme has lost its pocket." Is this a good picture?
4. You may measure two rates and no more. The enzyme has $K_\mathrm{M}$ = 1 mmol/L. Which two amounts of substrate do you take to find the kind of a brake?
:::
