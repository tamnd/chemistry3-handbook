---
title: Between two lines
---

**A lab on paper.** You need a pencil, a ruler, a pocket calculator and about 45 minutes. The time is our guess, because no person has done this lab yet. Nobody cuts a thread of glass or carbon. Other people have made and pulled the parts for you.

## The question {#sec:ply-lines-question}

A measured modulus lies somewhere between two limits. Can you say from its place how the threads lie, before you read it in the table?

::: lab lab:ply-between-two-lines (Between two lines) {kind=data data=M3/turned-fibre materials=none}

**Where the numbers come from.** The six pairs with the epoxy resin are from a table of the encyclopedia [@wikipediacompositematerial2026]. They are typical values, all from one maker of parts. The fibres are ours, computed backwards: we took the value along the threads of the first three rows. The resin has 3.0 GPa, which we chose. For step 7 you need the bar at 45 degrees of [@chamis1978] in @fig:ply-turn. It has 13 GPa.

| Part | Share of threads | Fibre / GPa | Pull this way / GPa | Pull across to it / GPa |
| --- | ---: | ---: | ---: | ---: |
| K1, carbon | 0.60 | 223 | 135 | 10 |
| G1, glass | 0.60 | 65 | 40 | 8 |
| A1, aramid | 0.60 | 123 | 75 | 6 |
| K2, carbon | 0.50 | 223 | 70 | 70 |
| G2, glass | 0.50 | 65 | 25 | 25 |
| A2, aramid | 0.50 | 123 | 30 | 30 |

**Your work.**

1. **Compute.** For each part find both limits with @eq:ply-along and @eq:ply-across. Write them beside the table. K1 has 135 and 7.35.
2. **Draw.** Take a sheet with the modulus on one side, from 1 to 200 GPa, with powers of ten. Draw an upright bar for each part from its lower to its upper limit.
3. **Place.** Put both measured values into each bar as dots.
4. **Read.** Which three parts have all threads in one direction? How do you see it?
5. **Guess.** In the other three, the value is the same for both directions. How may the threads lie? For each one compute the mean of the two limits, and compare.
6. **Look for the odd one.** One value lies *below* its lower limit. Which one? Think of a thread that is not equally stiff in all directions.
7. **Turn.** The same table has the three cloths once more, pulled at 45 degrees to the threads. The carbon cloth then has 17 GPa and the glass cloth 12.3. Why does the carbon cloth lose so much more? Compare it with the bar in @fig:ply-turn, too.
:::

::: figure fig:ply-lab-paper {fig=m3-12-lab-between-paper width=1}
Your sheet. The first bar is drawn already. The scale has powers of ten.
:::

## Compare {#sec:ply-lines-compare}

Do your own work first.

*Steps 1 to 3.*

| Part | Upper limit | Lower limit | Measured |
| --- | ---: | ---: | --- |
| K1 | 135 | 7.35 | 135 and 10 |
| G1 | 40 | 7.01 | 40 and 8 |
| A1 | 75 | 7.24 | 75 and 6 |
| K2 | 113 | 5.92 | 70 |
| G2 | 34 | 5.73 | 25 |
| A2 | 63 | 5.86 | 30 |

That the first three hit the upper limit is no wonder and no proof, for we took the fibre from there. The proof is in the other column. It was not used, and it comes out near the lower limit three times.

*Step 4.* K1, G1 and A1. One of their dots lies at the upper end of the bar and the other one at the lower end.

*Step 5.* The three are cloths. Half of the threads run one way and half the other way. The mean of the limits is 59 for K2, 20 for G2 and 34 for A2. The values are 70, 25 and 30. For such a rough idea this is close. The mean is right here for a reason: half of the threads carry along the pull, and the other half lie across it.

*Step 6.* It is A1 with 6 against 7.24. The threads of aramid are long molecules that all lie along the thread. Along them you pull at strong bonds, and across them at weak ones. So the thread is stiff in one direction only. For the lower limit we had given it the same 123 GPa in both. The same holds for carbon.

*Step 7.* At 45 degrees no thread lies in the way of the pull. The resin decides, and it is the same in both cloths. So both come down to a similar value, and the one that stood higher falls deeper. The bar with 13 GPa had all its threads slanted the same way, in another resin, and it lies in the same region.

## What these numbers cannot do {#sec:ply-lines-limits}

*They are typical values.* The table gives no error and no number of tests. A value of 70 can be 65 with another weaver.

*A place is not a proof.* A value in the middle of the bar can come from a cloth, from short threads in all directions, or from long ones with a poor face. To tell them apart you need a second direction of the pull, or a microscope.

*They are about the modulus.* None of the bars says when a part breaks.
