---
title: Photons on a Spot
---

**Not yet tested by a person.** We planned this lab on paper, and a program has done the counting once. No class has done it.

## The question

@law:lgt-photon-noise says that $n$ photons scatter by $\sqrt n$. Can you see it on a sheet of paper with a pencil?

::: lab lab:lgt-photons-on-a-spot (Two hundred photons on a hundred squares) {kind=data data=P9/photons-on-a-spot materials=none}

*You need* squared paper, a pencil and half an hour. No lamp. The photons are numbers.

*Before you start.* You will throw 200 photons on 100 squares, two for each square on average. How many squares will stay empty? My guess: ______.

*The sheet.* Draw a frame of 10 by 10 squares, each 1 cm wide. Number the rows from 0 to 9 on the left side, and the columns from 0 to 9 along the top.

*The photons.* A program has thrown them by chance. Each pair of digits is one photon. The first digit is the row and the second one is the column. So 44 is a photon in row 4 and column 4.

| | | | |
| --- | --- | --- | --- |
| 44 23 23 22 18 | 34 06 29 04 21 | 47 62 45 37 89 | 65 65 15 94 78 |
| 92 77 82 43 28 | 54 57 49 46 29 | 78 39 33 52 16 | 76 06 03 27 74 |
| 26 45 35 82 93 | 73 90 99 05 99 | 52 43 28 13 21 | 69 88 07 51 80 |
| 24 16 44 99 17 | 85 00 55 27 88 | 87 33 40 68 22 | 46 34 69 35 39 |
| 46 35 60 56 71 | 10 90 43 77 86 | 50 48 62 20 15 | 23 44 96 40 52 |
| 15 77 99 60 58 | 42 05 28 20 32 | 17 51 54 30 33 | 87 39 69 08 01 |
| 92 85 86 42 84 | 41 50 02 01 84 | 15 62 94 01 14 | 66 76 42 27 40 |
| 80 84 45 33 56 | 27 64 27 98 73 | 67 30 90 78 22 | 10 92 41 79 80 |
| 36 08 02 49 20 | 86 43 70 91 35 | 88 09 75 39 08 | 63 80 15 27 52 |
| 53 49 14 22 29 | 10 82 98 07 56 | 99 79 86 17 84 | 56 13 56 91 76 |

: Two hundred photons, invented. The file `photons.csv` in `data/P9/photons-on-a-spot` has them too.

*What you do.*

1. Put a dot into the right square for each photon. Two people are quicker: one reads and one draws.
2. *Spots of 1 square.* How many squares have 0 dots, how many have 1, and so on? Fill in the tally.
3. *Spots of 4 squares.* Draw thicker lines around blocks of 2 by 2 squares. There are 25 of them. Count the dots in each block.
4. *Spots of 25 squares.* Divide the sheet into four quarters and count each.
5. For each size compute the scatter. Take the distance of each count from the mean, square it, take the mean of all squares, and take the root.

| Dots in a square | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| How many squares | | | | | | | |

| Squares in a spot | mean $n$ | scatter, counted | $\sqrt n$ | scatter as a share of the mean |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 2 | | 1.41 | |
| 4 | 8 | | 2.83 | |
| 25 | 50 | | 7.07 | |

:::

## Compare

Finish your own tables before you read on. The program found this:

| Dots in a square | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Squares on this sheet | 13 | 28 | 23 | 23 | 9 | 3 | 1 |
| Expected (@eq:cha-poisson) | 13.5 | 27.1 | 27.1 | 18.0 | 9.0 | 3.6 | 1.2 |

The four quarters have 52, 55, 45 and 48 dots.

| Squares in a spot | $\sqrt n$ | scatter on this sheet | share of the mean | scatter over 2,000 other sheets |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1.41 | 1.35 | 67 percent | 1.41 |
| 4 | 2.83 | 2.19 | 27 percent | 2.78 |
| 25 | 7.07 | 3.81 | 8 percent | 6.09 |

*Thirteen squares got nothing,* though there were two photons for each. If each square were a place on a chip that must have light, 13 of 100 places would fail.

*The larger spot is smoother.* It scatters more in dots, and less as a share. This is @eq:lgt-scatter.

*But look at the last row.* 3.81 is only half of 7.07. Is the law wrong? You had four quarters. The scatter of four numbers is itself a matter of luck. So the program threw 2,000 other sheets, and their scatter was 6.09. This is still a little less than 7.07, and that is no luck. We threw exactly 200 photons each time. If one quarter gets many, the others must get few, and this holds the numbers together. In a real beam nobody counts the photons out, and then the root of $n$ is right.

*What the sheet hides.* Real spots have no walls. The acid of @sec:lgt-acid walks from one to the next, and this makes the pattern smoother and less sharp at once.

## Change one thing

*Half the dose.* Use only the first 100 photons. How many squares stay empty? The law for rare events says 37. On our sheet it is ______.

*A rule for the line.* A square "turns dark" if it has at least one dot. Then try "at least two". Which rule leaves the fewer faults, if every square should turn dark? What would the second rule do to a square beside the line that should stay pale and gets some stray light?
