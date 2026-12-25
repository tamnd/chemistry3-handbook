---
title: The shells of water
---

In Section 3 a program counted four neighbours in water. Now you count them, from the measured numbers. And you find out what cold does to water that has not frozen.

::: lab lab:rdf-shells-of-water (Count the neighbours of a water molecule) {kind=data data=P6/water-oo-2019}

All the work is with numbers. They come from X-rays at the Advanced Photon Source [@benmorewater2019], for water at 293 K, and for water at 244 K, which was still liquid. Each shell is 0.01 nm thick. The numbers of $g(r)$ are means over the shell. "By chance" is $4\pi r^2\rho\,\mathrm{d}r$ with 33.4 molecules in 1 nm³. (At 244 K the density is 1 % lower. Leave this out.)

| shell, from nm | by chance | $g(r)$ at 293 K | $g(r)$ at 244 K |
| ---: | ----: | ----: | ----: |
| 0.24 | 0.25 | 0.10 | 0.05 |
| 0.25 | 0.27 | 0.54 | 0.54 |
| 0.26 | 0.29 | 1.55 | 1.87 |
| 0.27 | 0.32 | 2.40 | 3.02 |
| 0.28 | 0.34 | 2.47 | 2.90 |
| 0.29 | 0.37 | 1.94 | 1.89 |
| 0.30 | 0.39 | 1.39 | 1.07 |
| 0.31 | 0.42 | 1.09 | 0.75 |
| 0.32 | 0.44 | 0.95 | 0.66 |
| 0.33 | 0.47 | 0.88 | 0.63 |
| 0.34 | 0.50 | 0.85 | 0.64 |
| 0.35 | 0.53 | 0.86 | 0.68 |

Table: Twelve shells around an oxygen atom of water.

1. Look only at the two columns of $g(r)$. In which water is the first peak higher? Do you think that its molecules have more neighbours?
2. Multiply the columns, shell by shell, and add up from the top. Write the sum after each shell.
3. Which is the lowest shell of the warm water after the peak, and which of the cold water? How many neighbours are there up to its end?
4. Now stop both at the same distance, after the shell that begins at 0.32 nm. What do you get?
5. Add up only the last six shells, from 0.30 to 0.36 nm. These molecules stand between the first shell and the second. How does their number change?
6. Think of the box of ice in S2. How many molecules does it have in this gap?

:::

Finish your own work before you read on.

| | 293 K | 244 K |
| ------------------------------------- | ----: | ----: |
| height of the first peak | 2.5 | 3.0 |
| neighbours up to the end of its lowest shell | 5.2 | 4.7 |
| neighbours up to 0.33 nm | 4.4 | 4.4 |
| molecules from 0.30 to 0.36 nm | 2.7 | 2.0 |

Table: What comes out by hand.

**The trap of step 3.** The valley of the warm water is so flat that you can hardly say where it is. Its lowest shell ends at 0.35 nm, and up to there you have 5.2 neighbours. The lowest shell of the cold water ends at 0.34 nm, and there you have 4.7. Has the warm water more neighbours? You only stopped at two different places. *With one distance for both, the numbers are nearly the same.* The authors say it too: the first shell stays as it is when water is cooled.

**So what has changed?** The gap. In the cold fewer molecules stand between the shells, and the first peak gets sharper. The second one grows, as you see in @fig:rdf-check-soft-ring by its rings. The four neighbours of a molecule are there at both temperatures, but in the cold their directions are kept better. Ice has nobody in the gap.

## Leave one thing out {#sec:rdf-water-density}

We told you to leave out the change of the density. Was this allowed? It is 1.3 %. On 4.4 neighbours this is 0.06. The answer does not change with it. Say such a thing *before* you leave something out. After it, it is an excuse.
