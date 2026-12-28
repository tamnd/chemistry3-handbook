---
title: Three in a hundred
---

**Not yet tested by a person.** The numbers below come from a count and from random numbers of a program. If you do the lab, tell us how long it took.

How seldom do two guests meet on one chair? You can count it, and you can see it. The lab costs two sheets of paper and about 30 minutes, by our own estimate. No beads are needed. In this lab a bead is a dot on paper, and random numbers say where it goes.

::: lab lab:mon-beads-in-boxes (Do two share a box?) {kind=home kit=kitchen materials="paper 2 piece"}

You need two sheets of paper, a pencil and a ruler. The dots are numbers that you write down. So nothing small lies on the table, and nothing is cut.

::: safety {}

- **Paper edges cut.** Lift the sheets at a corner, and do not run a finger along the edge.
- **The pencil:** put it down when you stand up. Do not carry it in the mouth. Keep it away from small children.
- **The floor:** a sheet on a smooth floor is slippery. Pick it up at once.
- **Eyes:** safety glasses are not needed here. Sit in good light.
- **Throw away:** the sheets go to the waste paper.
- **Help:** hold a small cut under running water and cover it. Call the emergency number at once in an emergency. Write the number here before you begin: ____________.

:::

1. Before you begin, write down two guesses. You throw three dots into 100 boxes, 50 times. In how many of the 50 throws do two dots share a box? Then you throw *ten* dots into 100 boxes, 15 times. In how many of these 15?
2. Draw a square of 15 cm on the first sheet, and divide it into 10 × 10 boxes. Write the digits 0 to 9 along the left side and along the upper side. Now each pair of digits is a box: 41 is in row 4 and column 1. @fig:mon-lab-grid shows it.
3. *Three dots.* The table after the last step has 150 random pairs. Go down a column. The lines 1, 2 and 3 are the first throw, the lines 4, 5 and 6 the second, and so on. Each column has five throws, so there are 50 in all. For the first five throws, find the boxes on the grid. After that you see it from the numbers.
4. Make a mark on the second sheet for each throw in which two dots have the same box.
5. *Ten dots.* Now take a whole line as one throw. Write the number of the line into its ten boxes on the grid. If you want to write the same number into a box a second time, two dots share it. Mark the line.
6. Do this for all 15 lines, and count the marked lines.

:::

| Line | | | | | | | | | | |
| ---: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 1 | 41 | 19 | 50 | 83 | 06 | 09 | 68 | 12 | 46 | 74 |
| 2 | 07 | 64 | 27 | 04 | 11 | 55 | 53 | 08 | 30 | 11 |
| 3 | 70 | 54 | 07 | 72 | 15 | 28 | 80 | 80 | 74 | 07 |
| 4 | 73 | 74 | 50 | 06 | 28 | 05 | 71 | 17 | 37 | 53 |
| 5 | 18 | 69 | 15 | 73 | 39 | 71 | 87 | 23 | 13 | 74 |
| 6 | 73 | 81 | 24 | 47 | 12 | 70 | 91 | 08 | 72 | 07 |
| 7 | 79 | 26 | 63 | 87 | 68 | 54 | 99 | 40 | 59 | 74 |
| 8 | 58 | 46 | 38 | 31 | 23 | 89 | 99 | 31 | 10 | 73 |
| 9 | 38 | 67 | 63 | 43 | 93 | 57 | 36 | 77 | 09 | 15 |
| 10 | 65 | 53 | 21 | 96 | 43 | 19 | 62 | 53 | 05 | 85 |
| 11 | 09 | 97 | 71 | 73 | 40 | 43 | 88 | 44 | 76 | 63 |
| 12 | 74 | 58 | 08 | 11 | 34 | 60 | 89 | 85 | 08 | 07 |
| 13 | 93 | 89 | 39 | 82 | 73 | 87 | 57 | 36 | 91 | 49 |
| 14 | 85 | 44 | 02 | 59 | 45 | 21 | 78 | 14 | 63 | 07 |
| 15 | 27 | 98 | 36 | 16 | 94 | 31 | 50 | 50 | 63 | 10 |

Table: Random boxes. A program made them with the fixed starting number 7.

::: figure fig:mon-lab-grid {fig=p6-04-lab-grid-of-beads width=1}
The grid of the lab with the first throw of three: the boxes 41, 07 and 70.
:::

## Now count it {#sec:mon-lab-count}

The first bead goes anywhere. The second one misses it in 99 of 100 cases. The third one misses both in 98 of 100. So the share of throws in which nobody shares is
$$ \frac{100\times99\times98}{100^3} = \qty{0.970}{}. $$
In 3.0 % of the throws two share a box. For 50 throws this means 1.5 on average. With ten beads the product has ten factors, from 100 down to 91. It is 0.628. So 37 % of the throws have a shared box, and of 15 throws you expect 5.6.

What does our table give? Four of the 50 throws, and 6 of the 15 lines. (Did you find them all? The throws are in the columns 1, 3, 7 and 9, and the lines are 2, 3, 8, 10, 12 and 15.) Six is what you expect. Four is more than 1.5. Is the table bad? Four or more come by chance about once in 16 times. We took the first table that the program made, and we did not look for a nicer one. *If we had, the table would no longer be random.*

## What it means for a gas {#sec:mon-lab-gas}

Look at the two results side by side. In both cases there are many more boxes than beads. But with ten beads somebody shares in every third throw. With $10^{22}$ atoms in $10^{29}$ states somebody *always* shares. Does the division by $N!$ then fail for each gas?

No, and the lab shows why. Do not ask if *somebody* shares. Ask which *part* of the beads does. In our 15 lines there are 150 beads, and 14 of them sit in a shared box: seven pairs. That is about a tenth, for one bead in ten boxes. With one bead in ten million boxes it is one part in ten million. A few atoms that share a state change the entropy as little as a few guests who share a chair change a full hall.

## Change one thing {#sec:mon-lab-change}

Use three digits in place of two for each bead, so that there are 1000 boxes. (Take a pair and the first digit of the next pair.) In how many throws of ten beads do two share now? First compute it, then try five lines. (4.4 % of the throws. So in five lines you will most likely see none.)
