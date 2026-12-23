---
title: The Entropy of Pressed Water
---

**A lab on paper.** You find changes of entropy from volumes only. Then you open the last table and see how far you got. You need graph paper, a ruler and a calculator.

## Guess first

One mole of water is squeezed with 100 bar at a constant temperature. Does it lose more entropy at 10 °C or at 50 °C? By which factor? Write it down with a reason.

::: lab lab:gib-water-maxwell (An entropy from five slopes) {kind=data data=water-squeezed}

**The numbers.** The volume of one mole of liquid water, from the steam table of NIST [@nistfluid2026].

| $t$, °C | $V$ at 1 bar, cm³ | $V$ at 100 bar, cm³ |
| -----: | ------: | ------: |
| 5 | 18.0159 | 17.9296 |
| 15 | 18.0315 | 17.9493 |
| 25 | 18.0686 | 17.9889 |
| 35 | 18.1234 | 18.0449 |
| 45 | 18.1933 | 18.1150 |
| 55 | 18.2768 | 18.1979 |

**Your work.**

1. **Curves.** Draw both columns on @fig:gib-lab-water-paper and lay a smooth curve through each. Look at the slopes before you compute one: where are they largest, and are the two curves parallel?
2. **Slopes.** The slope at 10 °C is the difference between 15 °C and 5 °C, divided by 10 K. Compute it at 10, 20, 30, 40 and 50 °C, for both pressures. Then take the mean of the two pressures.
3. **Entropy.** Multiply by $-99$ bar (@eq:gib-maxwell-g). 1 bar times 1 cm³ is 0.1 J. Fill the page of @fig:gib-lab-water-table.
4. **Heat.** How much heat goes to the bath at 50 °C?
5. **One wrong slope.** Suppose that one volume was misread by 0.001 cm³. By how much does an entropy change?

:::

::: figure fig:gib-lab-water-paper {fig=p3-06-lab-water-paper width=1}
Paper for the first step. The two columns have the same scale and different starting points, so that you can compare the slopes.
:::

Stop here until your page is full.

::: figure fig:gib-lab-water-table {fig=p3-06-lab-water-table width=1}
A page for your numbers. The last column stays empty until you have read on.
:::

## Compare

The slopes at 1 bar are 0.00156, 0.00371, 0.00548, 0.00699 and 0.00835 cm³/K. At 100 bar they are 0.00197, 0.00396, 0.00560, 0.00701 and 0.00829 cm³/K. The table of NIST prints entropies too. It counts them from liquid water at 0.01 °C, so only differences in it have a meaning here:

| $t$, °C | $\Delta S$ from your slopes, J/K | $S$ at 1 bar, J/K | $S$ at 100 bar, J/K | $\Delta S$ of the table, J/K |
| -----: | ------: | ------: | ------: | ------: |
| 10 | −0.0175 | 2.7217 | 2.7039 | −0.0178 |
| 20 | −0.0380 | 5.3409 | 5.3027 | −0.0382 |
| 30 | −0.0548 | 7.8677 | 7.8128 | −0.0549 |
| 40 | −0.0693 | 10.3113 | 10.2419 | −0.0694 |
| 50 | −0.0824 | 12.6786 | 12.5962 | −0.0824 |

From 10 °C to 50 °C the loss grows by a factor of 4.7. At 50 °C the bath gets $323.15\times0.0824 = 26.6$ J. A volume that is wrong by 0.001 cm³ changes one slope by 0.0001 cm³/K. In the mean of two pressures half of this is left, and it makes 0.0005 J/K in the entropy. So an entropy from slopes asks for good volumes: five digits are not a luxury here.

## What this table cannot tell you {#sec:gib-lab-limits}

As in Chapter 4, the table comes from one equation, and this equation was built with the four relations inside. Your sums test whether the relation is right on paper, and whether you can use it. They are no new evidence that nature keeps to it. For that you need two separate experiments, a ruler and a thermometer on the same piece of matter. Joule had both (@ex:gib-joule-rubber).
