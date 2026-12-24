---
title: One sheet, three ladders
---

**Not yet tested by a person.** The numbers to compare with come from the formulas. If you do the lab, tell us what your ruler found and how long it took.

You have read that $q$ is a pile of bars. Now build five piles and take everything out of them with a ruler. The lab needs no calculator until the last step. It costs two sheets of paper and about 40 minutes, by our own estimate.

::: lab lab:prt-one-sheet-three-ladders (Five piles, three ladders) {kind=home kit=kitchen materials="paper 2 piece"}

You need two sheets of paper, a pencil and a ruler. Nothing is cut.

::: safety {}

- **Paper edges cut.** Lift the sheets at a corner, and do not run a finger along the edge.
- **The pencil:** put it down when you stand up. Do not carry it in the mouth.
- **The floor:** a sheet on a smooth floor is slippery. Pick it up at once.
- **Eyes:** safety glasses are not needed here. Sit in good light, and rest your eyes after each pile.
- **Throw away:** the sheets go to the waste paper.
- **Help:** hold a small cut under running water and cover it. Call the emergency number at once in an emergency. Write the number here before you begin: ____________.

:::

All three molecules have the same first step. The first has two states, the second has three states at 0, 1 and 2 steps, and the third has a ladder without an end. One pile is enough for all of them, because the first two are the beginning of the third.

1. Before you begin, write down a guess. When $kT$ is three steps, how many states are open on each of the three ladders?
2. Lay the first sheet upright. Draw a line across it near the lower edge. Mark five places on it for the five temperatures: $kT$ = 0.5, 1, 1.5, 2 and 3 steps.
3. Build a pile over each place. The first bar is always 5.0 cm. Put the next bars on top of it, with the lengths from the table after the last step. Make a short mark at the end of each bar. @fig:prt-lab-sheet shows how it looks.
4. Measure each pile three times: up to the second mark, up to the third, and up to the last one. To the last one add the rest of the table, for the steps that are too short to draw. Write the fifteen lengths into a table on the second sheet.
5. Divide each length by 5.0 cm. These are the fifteen sums $q$.
6. Read the shares. Which part of the whole pile is the first bar? For $kT$ = 1 and for $kT$ = 1.5 step find the energy of the two states and of the three states from the bars.
7. Now forget the bars and keep the sums. Find $\ln q$ for $kT$ = 1 and 1.5 step, and take the slope as in the next section.

:::

| $kT$ in steps | Bars of the steps 0, 1, 2, 3 and so on | Rest |
| ------------: | :------------------------------------------------------------- | -----: |
| 0.5 | 5.0, 0.7, 0.1 | 0.0 |
| 1 | 5.0, 1.8, 0.7, 0.2, 0.1 | 0.1 |
| 1.5 | 5.0, 2.6, 1.3, 0.7, 0.3, 0.2, 0.1 | 0.1 |
| 2 | 5.0, 3.0, 1.8, 1.1, 0.7, 0.4, 0.2, 0.2, 0.1 | 0.1 |
| 3 | 5.0, 3.6, 2.6, 1.8, 1.3, 0.9, 0.7, 0.5, 0.3, 0.2, 0.2, 0.1, 0.1 | 0.2 |

Table: The bars in centimetres. Each number is 5.0 cm multiplied by the Boltzmann factor of its step. The last column is the rest of the endless ladder.

::: figure fig:prt-lab-sheet {fig=p6-03-lab-three-ladders width=1}
The first sheet, drawn smaller. Five piles, and on each of them the marks of two states, of three states and of the endless ladder.
:::

## The slope {#sec:prt-lab-slope}

The energy is $kT^2$ times the slope of $\ln q$ (@eq:prt-energy-one). Between two temperatures it is handier to use $1/(kT)$. When $kT$ goes from $t_1$ to $t_2$, both in steps, then
$$ \text{mean energy} \approx \frac{\ln q_2 - \ln q_1}{1/t_1 - 1/t_2}, $$
because a small change of $1/T$ is $-1/T^2$ times the change of $T$. From 1 to 1.5 steps the number below the line is $1 - \tfrac23 = \tfrac13$. So you multiply the difference of the two logarithms by 3.

The result belongs to a temperature between the two. So there is a simple test. *It must lie between the two energies that you found from the shares.*

## Compare {#sec:prt-lab-compare}

| $kT$ in steps | 0.5 | 1 | 1.5 | 2 | 3 |
| ------------------------------ | -----: | -----: | -----: | -----: | -----: |
| $q$ of two states | 1.135 | 1.368 | 1.513 | 1.607 | 1.717 |
| $q$ of three states | 1.154 | 1.503 | 1.777 | 1.974 | 2.230 |
| $q$ of the ladder | 1.157 | 1.582 | 2.055 | 2.541 | 3.528 |
| Energy of two states, steps | 0.119 | 0.269 | 0.339 | 0.378 | 0.417 |
| Energy of three states, steps | 0.149 | 0.425 | 0.586 | 0.680 | 0.782 |
| Energy of the ladder, steps | 0.157 | 0.582 | 1.055 | 1.541 | 2.528 |

The slopes from 1 to 1.5 steps should give 0.30, 0.50 and 0.78 steps. Each lies between its two neighbours in the table.

How good can a ruler be? You read a pile to about half a millimetre, and that is 0.7 % of 7 cm. The slope lives from the *difference* of two piles, and there the half millimetres of both piles are about 10 % for two states and 3 % for the ladder. So do not be sad about 0.33 in place of 0.30. It is the same trouble as with the sums at 299 and 301 K in @ex:prt-three-ways-to-one-energy.

Look at your five piles once more. At $kT$ = 0.5 step the three marks lie nearly on one point. In the cold nobody asks what the ladder looks like further up. At $kT$ = 3 steps they are far apart: 1.7, 2.2 and 3.5 open states. A measurement in the heat can tell the three molecules from each other, and one in the cold cannot. Keep this in mind for the oxygen.

## Change one thing {#sec:prt-lab-change}

Give the second molecule *three* states on its first step in place of one, and no other. How long is its pile at $kT$ = 1 step? You can say it without a new bar. Then find the temperature at which both levels are equally full. (The pile has 10.5 cm. The levels are equally full when each upper state is open by a third, at $kT$ = 0.91 step.)
