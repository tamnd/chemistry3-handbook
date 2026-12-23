---
title: When the Pattern Lies
---

A pattern never lies on purpose. But the bars on the paper are not always *one* pattern. Four things can spoil them, and each has a sign by which you notice it.

## Lost hydrogens {#sec:twp-peel}

Look at chloromethane again, now with all its small bars from 47 to 53. M+1 at 51 has 2.97 percent. The rule of the last section turns that into 2.7 carbon atoms. The molecule has one! Who put the rest there?

The ions that lost hydrogen atoms did. $\ce{CH2Cl^+}$ has the mass 49 with ³⁵Cl. With ³⁷Cl it has 51, and there it sits on top of the peak that you wanted to read (@fig:twp-lost).

::: figure fig:twp-lost {fig=a2-03-lost-hydrogens width=1}
Chloromethane from 47 to 52, on a scale that lets you see the small bars. Each bar is split into the ions that make it. The tall bars at 50 and 52 are cut. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__CH3CL of MassBank, CC BY; we drew the bars again from the list. The split is computed.
:::

You can peel such a cluster from the left, one layer after the other. At the left end nothing is on top of anything.

::: example ex:twp-peel (Peel the cluster of chloromethane)
The record says, in percent of the tallest: 47 (7.15), 48 (3.38), 49 (8.03), 50 (100), 51 (2.97), 52 (33.10) [@empaei2025]. A chlorine atom brings $0.320$ of each layer two units higher, and a carbon atom brings $0.0108$ one unit higher.

1. At 47 there is only $\ce{CCl^+}$ with ³⁵Cl. It brings $0.320 \times 7.15 = 2.29$ to 49.
2. So $\ce{CH2Cl^+}$ with ³⁵Cl has $8.03 - 2.29 = 5.74$ at 49. It brings $0.320 \times 5.74 = 1.84$ to 51.
3. The molecular ion with ¹³C and ³⁵Cl adds nearly $0.0108 \times 99 = 1.07$ at 51.
4. Together this is 2.91, and measured is 2.97.

The bar is explained within 0.06 points, and one carbon atom is enough. The even bars go the same way: $\ce{CHCl^{.+}}$ at 48 brings 1.08 to 50, so the molecular ion has 98.9 there. At 52 the sum is 31.6, and the record has 33.1. That is 1.5 points too much, and we do not know why.
:::

The sign that warns you: *there are peaks at M−1, M−2 or M−3, and the ion has a chlorine or bromine atom.* Then M+1 is a sum, and the number of carbon atoms that you read is too large. Without a halogen atom the same peaks do little harm, because their heavy versions are rare. The bar at 95 of bromomethane is of this kind. Nearly all of it is $\ce{CH2Br^+}$ with ⁸¹Br, which has lost one hydrogen atom.

## Overlap {#sec:twp-overlap}

Two different ions can stand one or two units apart, each with its own pattern. Or two different *substances* can be in the sample. In both cases the heights add. The sign: no number of halogen atoms fits the whole group, but the left end and the right end fit two different answers. Peeling helps here too, and in the problems you will do it with an old solvent.

With a good instrument the decimals can part the two. You know this from Chapter 2: two ions with the same whole number seldom have the same mass.

## A full detector {#sec:twp-full}

A detector counts, and it can count only so fast. If too many ions arrive at once, it misses some, and it misses them in the *tallest* peak first. The top of that peak is cut off.

::: figure fig:twp-full {fig=a2-03-full-detector width=1}
One chlorine atom, 100 to 32. On the left the detector follows. On the right it stops at half of the true height, and the ratio on the paper is 100 to 64. This is the first step of *two* chlorine atoms. What is missing? Invented for this page.
:::

What saves you in @fig:twp-full is the third peak. Two chlorine atoms must also have M+4 with 10 percent. If it is not there, the story of two chlorine atoms has a hole. The sign is a tall peak that is too small for *all* its neighbours at the same time. People who run the instrument then send in less of the substance. If the ratio changes with the amount, it was the detector and not the molecule.

## A weak peak {#sec:twp-weak}

The detector counts single ions, and counting has a scatter. F1 found the rule: a count of $N$ rare events is uncertain by about $\sqrt{N}$ (@eq:cha-root).

Take an ion with six carbon atoms, and let 1000 ions arrive at M. At M+1 you expect 65. The scatter is $\sqrt{65} = 8$, so you will find something between 57 and 73 in two of three cases. In carbon atoms this is $6.0 \pm 0.8$. If only 100 ions arrive at M, you expect 6.5 with a scatter of 2.5, and you read $6 \pm 2.4$ carbon atoms. This is no longer an answer. The sign: the peak is hardly taller than the grass around it.

A halogen is more patient. With 100 ions at M, one chlorine atom puts $32 \pm 6$ beside it and one bromine atom $97 \pm 10$. Nobody confuses these two.

## How sure is a pattern? {#sec:twp-how-sure}

Write down what a pattern *excludes*, and not what it "shows".

| You see | You may write | You may not write |
| --- | --- | --- |
| 100 : 32, no M+4 | fits with one Cl; Br is excluded | "it is chloromethane" |
| 100 : 97, no M+4 | fits with one Br; three Cl are excluded | "the bottle is pure" |
| M+1 = 10.8 percent, M−1 is empty | about ten C, nine to eleven | "ten C" |
| M+2 = 4.5 percent, M+1 = 6 percent | fits with one S | "one S and nothing else" |
| no M+2 at all | no Cl, no Br | "no halogen" |

Do you see why the last line is right? Fluorine and iodine have one stable isotope. They leave no mark in a pattern, and only the mass finds them.

::: check chk:twp-lies
1. An ion has 100 at M, 64 at M+2, and nothing at M+4. Give two stories.
2. An ion has one chlorine atom. M−1 has 40 percent of M, and M+1 has 22 percent. May you read twenty carbon atoms from it?
3. In a weak spectrum, 12 ions are counted at M and 3 at M+2. Does this fit with one chlorine atom? Does it fit with no halogen?
:::
