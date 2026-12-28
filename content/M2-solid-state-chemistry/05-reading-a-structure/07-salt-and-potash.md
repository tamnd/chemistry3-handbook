---
title: Two Lists From 1953
---

**Not yet tested by a person.** This lab needs a pencil, a calculator and about 50 minutes. The numbers were measured by others and stand in open tables. Potash is an old word for potassium salts, and here it means potassium chloride.

## The question {#sec:pdr-lab-question}

Two lists of lines lie before you. Can you find the two cells from them, without looking at any structure? And can you say from the strengths which ions sit in the boxes?

::: lab lab:pdr-salt-and-potash (Two lists, two cells) {kind=data data=powder-lines}

**The lists.** Distances in pm and strengths, where the strongest line has 100 [@swanson1953; @swanson1953a]. The rays were those of copper, and the temperatures were 26 °C and 25 °C.

| Salt, $d$ | strength | Potassium chloride, $d$ | strength |
| --: | --: | --: | --: |
| 325.8 | 13 | 314.6 | 100 |
| 282.1 | 100 | 222.4 | 59 |
| 199.4 | 55 | 181.6 | 23 |
| 170.1 | 2 | 157.3 | 8 |
| 162.8 | 15 | 140.7 | 20 |
| 141.0 | 6 | 128.4 | 13 |
| 129.4 | 1 | 111.26 | 2 |
| 126.1 | 11 | 104.90 | 6 |

**Find the row.**

1. For each line compute $1{,}000{,}000/d^2$. This number goes like $\sin^2\theta$, so it goes like $h^2+k^2+l^2$.
2. Divide each column by its first number. Which small number makes all of them whole? Write the row of $N$ for both solids.
3. Name the lattice that each row seems to have. For potassium chloride there are two answers. Which two?
4. Give every line of salt its numbers $hkl$. Mark the lines with odd numbers.

**Find the edge.**

5. Compute $a = d\sqrt{N}$ for each line of salt. Take the mean of the last four. How far is the first one from it?
6. Do the same for potassium chloride, once with each of your two answers of step 3.
7. The density of potassium chloride is about 1.99 g/cm³ [@cod9003112], and one formula unit has 74.55 g/mol. How many units are in the box of each answer? Which answer goes out? One pm³ is $10^{-30}\ \mathrm{cm^3}$.

**Find the ions.**

8. For each of five lines the table gives the number of copies times the factor of the angle, worked out by us.

| Line of salt | 111 | 200 | 220 | 311 | 222 |
| --- | --: | --: | --: | --: | --: |
| copies × factor | 263 | 144 | 130 | 177 | 53 |

Count electrons, take $F = 4 \times 28$ for an even line and $4 \times 8$ for an odd one, and compute the five strengths. Put the strongest at 100.

9. Compare with the list. Where is your number too large? Do the odd lines come out weak?

:::

## Compare {#sec:pdr-lab-compare}

Write your own numbers first. These are ours.

| Salt: $10^6/d^2$ | $N$ | line | edge in pm | Potash: $10^6/d^2$ | divided by the first |
| --: | --: | --- | --: | --: | --: |
| 9.42 | 3 | 111, odd | 564.3 | 10.10 | 1.00 |
| 12.57 | 4 | 200 | 564.2 | 20.22 | 2.00 |
| 25.15 | 8 | 220 | 564.0 | 30.32 | 3.00 |
| 34.56 | 11 | 311, odd | 564.2 | 40.41 | 4.00 |
| 37.73 | 12 | 222 | 564.0 | 50.51 | 5.00 |
| 50.30 | 16 | 400 | 564.0 | 60.66 | 6.00 |
| 59.72 | 19 | 331, odd | 564.0 | 80.78 | 8.00 |
| 62.89 | 20 | 420 | 563.9 | 90.88 | 8.99 |

- *Salt* has the row 3, 4, 8, 11, 12, 16, 19, 20. It is face-centred. The mean of the last four edges is 564.0 pm, and the first line is 0.3 pm away.
- *Potassium chloride* has the row 1, 2, 3, 4, 5, 6, 8, 9. The 7 is missing, so this is the row of a *simple* cube with the edge 314.6 pm. Or all numbers are four times as large, 4, 8, 12, 16, 20, 24, 32, 36, and the cube is face-centred with 629.2 pm and no odd line.
- *The density decides.* The large box holds 4.0 units and the small one 0.5. Half a unit in a box that repeats is impossible. So the odd lines are silent, and the reason is in the ions.
- *The strengths.* The count gives 15, 100, 90, 10 and 37 for 111, 200, 220, 311 and 222. The list has 13, 100, 55, 2 and 15.

| You see | It may be |
| -------------------------------- | ------------------------------------------ |
| the ratios of salt are 1, 1.33, 2.67 | right so far; multiply by 3 |
| the row of salt ends in 6.34 and 6.68 | the same; times 3 they are 19 and 20 |
| 220 comes out far too strong | that is no slip; the electrons of an ion are spread out (@sec:pdr-against-measurement) |

What does this lab show, and what not? It shows that two lists of numbers give a lattice, an edge and a good guess about the ions. It does not show that the structure is the only one possible. Somebody who had never heard of salt would have to try other arrangements and see them fail.

## Change one thing {#sec:pdr-lab-change}

Suppose the first line of salt was overlooked, because it is weak. Divide the list by its second number, 12.57. Which row do you get now, and at which line do you notice that something is wrong? For control: the third number is 2.75.
