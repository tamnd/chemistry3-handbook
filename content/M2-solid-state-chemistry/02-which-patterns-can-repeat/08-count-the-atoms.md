---
title: Data lab, count the atoms
---

Six records from the drawer. Each has a symbol and a short list. You say how many atoms are in the cell, and then you put the cell on a scale made of paper.

::: lab lab:rpt-count-the-atoms (From the list to the cell) {kind=data data=M2/six-records}
**Question.** Does the symbol make the right number of atoms from the list? And which of the six records has a cell that is not quite full?

**The data.** All six are entries of the Crystallography Open Database: salt [@cod9003308], rutile [@cod9004141], quartz [@cod1526860], sucrose [@cod3500015], aspirin [@cod2104857] and an iron oxide [@cod9009767]. The last column but one has the number of moves that hold the place fast.

| Record | Group | Moves $N$ | Volume, 10⁶ pm³ |
| ------------ | ------------ | -----: | --------: |
| salt | $Fm\bar 3m$ | 192 | 179.4 |
| rutile | $P4_2/mnm$ | 16 | 62.42 |
| quartz | $P3_121$ | 6 | 112.35 |
| sucrose | $P2_1$ | 2 | 722.8 |
| aspirin | $P2_1/c$ | 4 | 858.6 |
| iron oxide | $Fm\bar 3m$ | 192 | 79.86 |

| Record | Line of the list | Holders $h$ | Share that is filled |
| ------------ | ---------------------------- | -----: | -----: |
| salt | Na | 48 | 1 |
| | Cl | 48 | 1 |
| rutile | Ti | 8 | 1 |
| | O | 4 | 1 |
| quartz | Si | 2 | 1 |
| | O | 1 | 1 |
| sucrose | 45 lines, $\mathrm{C_{12}H_{22}O_{11}}$ | 1 | 1 |
| aspirin | 21 lines, $\mathrm{C_9H_8O_4}$ | 1 | 1 |
| iron oxide | Fe, first place | 48 | 0.87 |
| | Fe, second place | 24 | 0.0275 |
| | O | 48 | 1 |

**Safety.** This is work with a table and a pencil.

**Do this.**

1. For each line compute the copies $N/h$ (@eq:rpt-multiplicity).
2. Multiply by the filled share and add up. How many atoms of each element has the cell?
3. How many formula units are that?
4. Compute the density with the volume. Molar masses in g/mol: H 1.008, C 12.011, O 15.999, Na 22.990, Si 28.085, Cl 35.45, Ti 47.867, Fe 55.845.
5. Look at the iron oxide. Write its formula with as many decimals as you trust.
6. Suppose that somebody had filled each place of the iron oxide with FeO, without holes. Which density would come out?

**What you write down.** A table with six rows: atoms, formula units, density. And one sentence on the last record.
:::

## What we found {#sec:rpt-lab-count}

Cover this part until your table stands. A program of ours read the six files, used each move that they print, and threw away the copies that fell on each other. It found the same numbers as the rule $N/h$.

| Record | Atoms | $Z_\mathrm{f}$ | Density, g/cm³ |
| ------------ | -----------------: | ---: | -----: |
| salt | 4 + 4 = 8 | 4 | 2.164 |
| rutile | 2 + 4 = 6 | 2 | 4.249 |
| quartz | 3 + 6 = 9 | 3 | 2.664 |
| sucrose | 90 | 2 | 1.573 |
| aspirin | 84 | 4 | 1.394 |
| iron oxide | 3.70 + 4 = 7.70 | 4 | 5.627 |

*Step 5.* The first place has 4 copies, filled to 0.87, and that is 3.48 iron atoms. The second has 8 copies, filled to 0.0275, and that is 0.22. Together 3.70 for 4 oxygen atoms: $\mathrm{Fe_{0.925}O}$.

What does it mean that a place is filled to 0.87? No atom is cut. In 87 of 100 cells an iron atom sits there, and in 13 it is missing. The record tells the mean over all cells. The symbol $Fm\bar 3m$ belongs to this mean too. A single cell with one hole has hardly any symmetry.

*Step 6.* Without holes there would be 4 FeO in the cell, and the density would be $4\times 71.844/(79.86\times 0.6022) = 5.98$ g/cm³. The difference of six percent is large enough to find with a balance. Chapter 9 does this and asks what the holes are good for.

One more look at the table. Quartz comes out at 2.664, and a handbook of minerals gives 2.65 for pure quartz that was weighed [@handbookquartz]. That is half a percent less. Can you think of a reason? The edges in this record are a little shorter than in others. The record names no temperature. We do not know more, and we leave the question here.
