---
title: Data lab, read a loop
---

Three loops have lost their names. Each of them belongs to one of three parts: the magnet of a speaker, the seal of a fridge door, the core of a transformer. You count squares and give the names back.

::: lab lab:dom-read-a-loop (Three loops without a name) {kind=data data=M3/loops-model}
**Question.** What are the three numbers of each loop, and which part does it belong to?

**The data.** The loops in @fig:dom-lab-loop-p, @fig:dom-lab-loop-q and @fig:dom-lab-loop-r are models. We chose their numbers and drew them with one formula, and nobody measured them. The height is $\mu_0M$ in tesla. Look at the scales before you begin.

::: figure fig:dom-lab-loop-p {fig=m3-08-lab-loop-p width=1}
Loop P. Its scale is in ampere for each metre. Invented numbers.
:::

::: figure fig:dom-lab-loop-q {fig=m3-08-lab-loop-q width=1}
Loop Q. Its scale is in kiloampere for each metre. Invented numbers.
:::

::: figure fig:dom-lab-loop-r {fig=m3-08-lab-loop-r width=1}
Loop R. It has the same size on the paper as P and Q, but one square is not worth the same. Invented numbers.
:::

**Guess first.** Which loop costs the most heat for one round? Which one the least? Write down by what factor they differ.

1. Read the remanence of each loop: the height where the upper curve crosses the line $H=0$.
2. Read the coercivity: the width where the curve crosses the line $\mu_0M=0$.
3. What is one square worth in J/m³? Multiply its width in A/m by its height in tesla.
4. Count the squares inside each loop. Count the upper half and double it. A square that is cut counts as a half. Compute the heat of one round.
5. Compute the largest energy product that each remanence allows, with @eq:dom-limit. Which loops are wide enough to reach it?
6. Give each loop its part. For each choice name the number that decided.

| Loop | $B_\mathrm{r}$ in T | $H_\mathrm{c}$ in kA/m | one square in J/m³ | squares | heat of a round in J/m³ | part |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| P | | | | | | |
| Q | | | | | | |
| R | | | | | | |
:::

## Compare {#sec:dom-loops-compare}

| Loop | $B_\mathrm{r}$ in T | $H_\mathrm{c}$ in kA/m | one square in J/m³ | squares | heat of a round in J/m³ | part |
| :-- | --: | --: | --: | --: | --: | :-- |
| P | 0.79 | 0.015 | 5 | 20 | 102 | core of a transformer |
| Q | 1.25 | 900 | 100,000 | 45 | 4,500,000 | magnet of a speaker |
| R | 0.42 | 240 | 20,000 | 20 | 403,000 | seal of a fridge |

*The trap.* On the paper P and R have nearly the same area, 20 squares each. In truth one round of R costs four thousand times as much as one of P. A loop without its scale says nothing.

*The count.* A count by hand is good to one or two squares, so to five or ten percent. For these loops there is also an exact way. Their formula makes the area exactly $4J_\mathrm{s}H_\mathrm{c}$, where $J_\mathrm{s}$ is the height that the curve comes near to. For Q this is $4 \times 1.25 \times 900{,}000 = 4.5$ MJ/m³. Our program added up thin strips, too, and got the same to three digits.

*The box.* Q allows 311 kJ/m³ and needs 497 kA/m for it, and it has 900. R allows 35 kJ/m³ and needs 167 kA/m, and it has 240. Both reach their box. P would need more than 300 kA/m and has 0.015.

*The parts.* The heat decides for P: it is the only loop that a core can walk round fifty times in a second. The energy product decides for Q, because a speaker has little room. For the seal nothing has to be small. There the price decides, and no loop shows a price. R would also do for a large speaker.

*What a loop cannot tell.* It was drawn at one temperature. Whether the magnet stands a hot day or a wet one is not on the paper.
