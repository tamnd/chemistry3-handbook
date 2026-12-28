---
title: Count the pairs
---

**Not yet tested by a person.** The counts come from our own run. Nobody has worked through this lab for the book yet.

## The question

Is there a liquid in the box? You have no picture and no thermometer, only distances. Somebody shows you 54 numbers. Can you see from them that the balls are not anywhere?

::: lab lab:spr-is-it-argon (Is it argon?) {kind=data data=Q2/argon-108}

Parts 1 and 2 take half an hour, and you can stop there. Part 3 takes another half hour.

**Part 1. One ball at one moment.** These are the distances in pm from one ball to all others within 850 pm, ten picoseconds after the start of the quiet run:

| | | | | | | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 703 | 785 | 630 | 380 | 389 | 806 | 760 | 679 | 408 |
| 809 | 635 | 583 | 783 | 629 | 736 | 844 | 469 | 833 |
| 839 | 726 | 722 | 796 | 670 | 636 | 821 | 552 | 557 |
| 717 | 569 | 563 | 767 | 835 | 760 | 380 | 570 | 537 |
| 823 | 620 | 698 | 741 | 386 | 374 | 741 | 719 | 587 |
| 612 | 441 | 363 | 758 | 727 | 475 | 813 | 810 | 791 |

1. Make shells of 50 pm: 300 to 350, 350 to 400, and so on up to 850. Put a stroke for each distance.
2. A shell from $a$ to $b$ has the room $\tfrac43\pi(b^3-a^3)$, and there are 21.25 balls in 1 nm³. How many would chance put into the shell from 350 to 400 pm? And into the one from 500 to 550?
3. How many balls are nearer than 520 pm?

**Part 2. All balls, many moments.** Now the mean number of pairs in the whole box, over 201 moments of the quiet run:

| shell in pm | pairs, seed 1 | pairs, seed 2 | chance |
| --- | ---: | ---: | ---: |
| 300 to 350 | 23.5 | 26.0 | 76.3 |
| 350 to 400 | 283.1 | 285.4 | |
| 400 to 450 | 211.1 | 198.8 | 130.4 |
| 450 to 500 | 117.3 | 118.8 | 162.8 |
| 500 to 550 | 104.2 | 109.7 | |
| 550 to 600 | 147.4 | 153.0 | 238.5 |
| 600 to 650 | 266.0 | 267.6 | 281.8 |
| 650 to 700 | 404.8 | 402.0 | 328.7 |
| 700 to 750 | 496.0 | 489.4 | 379.1 |
| 750 to 800 | 486.5 | 476.5 | 433.2 |
| 800 to 850 | 423.6 | 426.0 | 490.9 |

4. Fill the two gaps. Each of the 108 balls has its own surroundings, and each pair is seen from both ends. So multiply the numbers of point 2 by $108/2$.
5. Divide pairs by chance, for one of the seeds. Draw the ratio as steps on squared paper.
6. Draw the measured liquid into the same graph. These are the means of the same shells: 0.57, 2.67, 1.40, 0.71, 0.58, 0.72, 1.00, 1.24, 1.23, 1.04, 0.86 [@sullivan2025].

**Part 3. Judge.**

7. How large is the difference between the seeds, and how large is it between the box and the liquid? Which of them is a fault of the model?
8. Write two sentences. One begins with "The run shows that", and one with "The run does not show that".

*If you have Go,* run `go run ./Q2/cmd/09-first-run 7 10 quiet` in the folder `examples`, with a number of your own in place of 7. It takes less than a minute. Compare your shells with the ones of Section 6.

:::

## What we found

*Part 1.* The strokes are 0, 6, 2, 2, 1, 7, 6, 3, 9, 8 and 10. Chance gives $21.25\times0.0885 = 1.9$ for the shell from 350 to 400 pm, and there are 6. From 500 to 550 pm chance gives 3.7, and there is only one. So there is a first shell and a gap after it. Ten balls are nearer than 520 pm. At this same moment the balls of the box have between 9 and 15 such neighbours, with a mean of 12.5.

One ball shows the shells, but no curve. A count of 6 can as well be 4 or 8 for the next ball.

*Part 2.* The gaps are 101.5 and 198.9.

| shell in pm | 300 | 350 | 400 | 450 | 500 | 550 | 600 | 650 | 700 | 750 | 800 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| seed 1 | 0.31 | 2.79 | 1.62 | 0.72 | 0.52 | 0.62 | 0.94 | 1.23 | 1.31 | 1.12 | 0.86 |
| seed 2 | 0.34 | 2.81 | 1.53 | 0.73 | 0.55 | 0.64 | 0.95 | 1.22 | 1.29 | 1.10 | 0.87 |
| measured | 0.57 | 2.67 | 1.40 | 0.71 | 0.58 | 0.72 | 1.00 | 1.24 | 1.23 | 1.04 | 0.86 |

Table: Pairs divided by chance. Each column has the lower end of its shell.

*Part 3.* The two seeds differ by 0.09 at most, and mostly by 0.03 or less. Box and liquid differ by up to 0.26, in the first shell. There the liquid has more pairs than both runs. A difference that is much larger than the one between the seeds cannot be chance. The balls of the model are too large.

**What the result rules out.** "In a liquid the atoms are anywhere." Six against 1.9, for a single ball.

**What it does not say.** It does not say that the pair curve is right. The first shell tells you that it is not quite right. And it does not say anything about a box at another temperature, for we have looked at one only.
