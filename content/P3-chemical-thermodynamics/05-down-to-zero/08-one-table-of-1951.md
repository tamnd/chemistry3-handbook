---
title: One Table of 1951
---

**A lab on paper.** You need a pencil and a pocket calculator, or a spreadsheet. The values are from the table of the paper of 1951 [@furukawa1951]. A program typed them two times from the scan. No person has compared them with the page or done the lab yet.

## The question

You have the heat capacity of benzoic acid at 14 temperatures. How much entropy does one mole of the *liquid* have at 410 K? Nobody can measure that in one piece, for there is a corner near zero, a long climb and a jump on the way.

Before you start, write down a guess. The part below 100 K will give about ______ percent of the whole.

::: lab lab:low-benzoic-1951 (From 0 to 410 K) {kind=data data=P3/benzoic-acid-1951 materials=none}

**What you know.** $C_p$ in J/(mol K) at 14 temperatures. The crystal melts at 395.52 K and takes 18,000 J/mol. The two lines at the end belong to the liquid.

| $T$, K | $C_p$ | $T$, K | $C_p$ | $T$, K | $C_p$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 1.923 | 80 | 55.85 | 300 | 147.66 |
| 20 | 11.00 | 100 | 63.93 | 350 | 170.84 |
| 30 | 21.92 | 150 | 82.90 | 395.52 | 192.74 |
| 40 | 31.68 | 200 | 102.89 | 395.52, liquid | 250.60 |
| 60 | 45.88 | 250 | 124.71 | 410, liquid | 259.86 |

**Your work.**

1. Start with the corner. Use the rule of one third for the way from 0 K to 10 K.
2. Divide each $C_p$ by its $T$. Keep four digits after the point.
3. For each step from one line to the next, take the mean of the two values and multiply it by the width of the step. This is the area of a strip with a slanted top.
4. Add up from the cold. Write down the sum at 100 K, at 200 K, at 300 K and at 395.52 K.
5. Add the jump.
6. Add the last strip, for the liquid up to 410 K.

:::

## Compare

| At | Your sum | Table of 1951 |
| --- | --- | --- |
| 10 K | 0.64 | 0.645 |
| 40 K | 18.4 | 18.71 |
| 100 K | 61.9 | 62.42 |
| 200 K | 118.4 | 118.46 |
| 300 K | 168.5 | 168.49 |
| 395.52 K, crystal | 215.2 | 215.19 |
| 395.52 K, liquid | 260.7 | 260.70 |
| 410 K, liquid | 269.9 | 269.87 |

Your sum is too low at 100 K, by 0.5, and right again at 200 K. Look at @fig:low-cp-over-t to see why. Near the peak the curve bends down, so it lies above the straight top of a strip. Further out it bends the other way, and there the strips are too large. The two errors cancel here. *That is luck, and a good worker does not count on it.* More strips in the cold are the honest cure.

The part below 100 K is 62 of 270, which is 23 percent. The jump of melting gives 17 percent at one single temperature.

## Change one thing

- Suppose that the three scientists had no colder bath than liquid nitrogen, 77 K. They would have to start there with the rule of one third. $C_p$ at 77 K is 54.45 J/(mol K). How much of the entropy would they lose? The table has 46.93 at 77 K.
- Suppose that they stopped at 20 K. How much would they lose then?

The answers: a third of 54.45 is 18.15, so 28.8 J/(mol K) would be missing, 17 percent of the value at 25 °C; and a third of 11.00 is 3.67, where the table has 4.47, so 0.8 J/(mol K) would be missing. The liquid hydrogen in @fig:low-opening is there for a reason.
