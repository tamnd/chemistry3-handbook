---
title: A change at one temperature
---

Sixteen squares lose their agreement little by little. Carbon dioxide loses its line at one point. What lies between them is a number: how many squares there are.

## The same rule, a larger sheet {#sec:nei-larger-grids}

Let a program play the rule of @def:nei-die on 10,000 squares.

::: figure fig:nei-three-grids {fig=p6-13-three-grids-three-temperatures width=1}
A grid of 100 times 100 squares at $kT = 2.0$, 2.27 and $3.5\,\varepsilon_\mathrm{n}$. The first game began with all squares dark, the other two by chance. The random numbers have a fixed start.
:::

At 2.0 the sheet is dark with light islands, and its mean mark is 0.91. At 3.5 there is no more dark than light, only patches of a few squares. In the middle picture there are islands of all sizes: small ones, large ones, and islands in islands.

Now count how the mean mark depends on the size of the grid. For grids of up to 8 times 8 a program can do this in full, and for a sheet without end there is a formula, which comes below.

::: figure fig:nei-size-sharp {fig=p6-13-size-makes-it-sharp width=1}
The mean mark of grids with 2, 3, 4, 6 and 8 squares on a side, counted in full. The thick line is the formula for a sheet without end.
:::

Read @fig:nei-size-sharp on both sides. At 2.0 all grids from 4 on a side upwards have nearly the same mark, about 0.91. At 3.0 the mark falls with the size: 0.70, 0.60, 0.45 and 0.35 for 3, 4, 6 and 8 on a side. Without end it is zero. So a larger sheet keeps its agreement below, and loses it above. The slope between them gets steeper, and in the limit it becomes a corner at 2.269.

A number that is zero on one side of a change and not zero on the other side is called an **order parameter**. Here it is the mean mark of a sheet without end. It says two things at once: if there is agreement, and how much.

::: figure fig:nei-heat {fig=p6-13-heat-at-the-change width=1}
The heat capacity for each square, for sheets with 4, 8, 16 and 32 squares on a side. The highest points are 0.82, 1.19, 1.55 and 1.90 $k$.
:::

The heat tells the same story. Near 2.3 a little more warmth breaks many pairs, and the heat capacity has a peak. Each time the side is doubled, the peak grows by nearly the same step, between 0.35 and 0.38. So in a sheet without end it has no upper limit, but it grows slowly. A sharp corner needs endlessly many squares. In a drop of water there are $10^{21}$ molecules, and for each instrument this is enough.

## Nobody gives an order {#sec:nei-nobody}

What does a single square notice at the change? Take two temperatures a little below and a little above it, 2.20 and 2.34. A turn that costs 4 is done in 16 of 100 cases at the lower one, and in 18 of 100 at the upper one. A square follows the same rule on both sides, with nearly the same numbers. Yet a large sheet has the mark 0.785 on one side and zero on the other.

::: figure fig:nei-nobody-orders {fig=p6-13-nobody-gives-an-order width=1}
Two cut-outs from large grids at 2.0 and 3.5, and one square with its four neighbours in each. The rule at the square is the same. Only the sheet as a whole is another one.
:::

So do not look for the cause in the single square. No square has changed, and none gives an order. The change belongs to the crowd. This is the point of the chapter. The molecules of carbon dioxide are the same at 30 °C and at 32 °C, with the same form and the same pull.

## Why a sheet holds {#sec:nei-island}

A row breaks at each temperature. Why does a sheet not do so? Look at what it costs to turn a whole island.

::: figure fig:nei-island {fig=p6-13-island-in-a-sheet width=1}
Turned islands with 2, 4 and 6 squares on a side in a sheet, and turned pieces of 2, 4 and 6 squares in a row. In the sheet the edge gets longer. In the row it is always two breaks.
:::

In a row a turned piece has two ends. It costs $4\varepsilon_\mathrm{n}$, for ten squares as for a million. In a sheet the island has an edge all around. An island of 10 times 10 squares has 40 unequal pairs, and it costs $80\,\varepsilon_\mathrm{n}$. One of 100 times 100 costs 800. So in the cold large islands are rare, and most squares stay as they are.

But this is only half of the count. A long edge can take many forms, and each form is a way. When the edge gets one step longer, the factor falls by $\mathrm{e}^{-2K}$, and the number of forms grows by a factor between 2 and 3. In the cold the price wins. In the warm the forms win, islands of each size appear, and the agreement is gone. There must be one temperature between these two. Problem @exr:nei-island gives you a first guess of it.

## What is proved {#sec:nei-proved}

::: law law:nei-critical (The change of the flat sheet) {lean="none: cited, the proof is far beyond this book; our counts of finite sheets agree with it"}
In a flat square sheet without end the agreement ends at
$$ kT_\mathrm{c} = \frac{2\,\varepsilon_\mathrm{n}}{\ln(1+\sqrt2)} = 2.269\,\varepsilon_\mathrm{n}. $$ {#eq:nei-critical}
Below this temperature the mean mark is
$$ m = \left[1 - \frac{1}{(\sinh 2K)^4}\right]^{1/8}, $$ {#eq:nei-onsager}
and above it $m = 0$. Both are exact [@duminilcopin2022; @baxter2011].
:::

We cite this law and do not derive it. You can test it, though. At $kT = 2\varepsilon_\mathrm{n}$ it gives $m = 0.911$, and our large grid has 0.909. The place of the change can also be found by a clever trick with few lines (@exr:nei-partner). The trick needs an "if", and the full proof does not.

::: figure fig:nei-who-proved {fig=p6-13-who-proved-what width=1}
Who found what. The question is from 1920. The exact answer for the sheet took more than thirty years. For space there is no exact formula up to now. Dates from [@deoliveira2025; @acharyya2026].
:::

The power 1/8 is small. So the curve falls steeply at the end: at 2.20, 3 % below the change, the mark is still 0.785. In space, with six neighbours, the power is larger. No formula is known there, but long calculations give 0.3265, and only the last digit is in doubt [@pelissetto2002]. You will meet it again in a glass tube.

Now finish the prediction of the first page. The people in the square can agree. Below the change most of them wear the same colour, at any size of the crowd. But not *all* of them do. At 2.0 about 4 in 100 wear the other one.

::: check chk:nei-row-or-sheet
@fig:nei-check-row shows the mean mark of 16 squares in three cases: in a ring, in a sheet with joined edges, and free, with no price between neighbours.

1. Which curve belongs to which case?
2. Now take 64 squares in each case. Which of the three curves stays nearly where it is at $kT = 1.5\,\varepsilon_\mathrm{n}$?
:::

::: figure fig:nei-check-row {fig=p6-13-check-row-or-sheet width=0.9}
For @chk:nei-row-or-sheet. The mean mark of sixteen squares, counted in full.
:::
