---
title: A brewer with few readings
---

William Gosset, whom you met in @sec:rep-wider-factor, worked for a brewery and wrote as "Student". His paper of 1908 is about experiments that cannot be repeated often. He names chemical and biological ones, and most of those on a farm [@student1908]. A field gives one harvest a year, whatever the statistician would like to have. @fig:two-few-samples has the five examples of his paper. The longest list has eleven entries, and the shortest has two.

::: figure fig:two-few-samples {fig=f3-08-few-samples width=0.95}
How few readings Student had. Each dot is one comparison of two treatments in an example of his paper. Data: [@student1908].
:::

He needed the chance of a gap from a list like that. A bell would be easy, but the bell is wrong here. You know the reason from Chapter 7: the $u$ comes from the same few readings as the gap, and it can be too small by luck.

## The ratio has its own curve {#sec:two-ratio-curve}

Look at $t$ in @eq:two-t once more. Two things in it are a matter of chance. The gap on top scatters, and the $u$ below scatters too. When a small $u$ meets a gap that is a little large, $t$ becomes huge. With thirty readings this hardly happens, because $u$ is then well known. With three it happens often.

@fig:two-student-and-bell shows how often. Take two groups with no real difference between them, and ask how often $t$ is beyond 2, on either side. For the bell it is 5 of 100 cases. If $s$ has three free distances behind it, it is 14 of 100. Beyond 3 the bell has 3 cases in a thousand, and with three free distances there are 58. So a gap of $3u$ from a handful of readings is no miracle.

::: figure fig:two-student-and-bell {fig=f3-08-student-and-bell width=0.85}
How often the ratio $t$ is beyond 2 and beyond 3, to either side, when there is no real difference. The numbers are cases in 1000. The bell is the limit for endless readings.
:::

## Count the free distances {#sec:two-free-distances}

The curve depends on one number, and it is not the number of readings itself. It is the number of distances that are free, as in @sec:sca-one-less. For one list of $N$ readings these are $N - 1$, because the distances from the mean add up to zero, and the last one follows from the others.

Two groups have two means, so each group loses one distance. Two groups of five have $4 + 4 = 8$ free distances (@fig:two-free-distances). We write $\nu$ for the degrees of freedom, and for two groups of the same kind
$$ \nu = (N_1 - 1) + (N_2 - 1) = N_1 + N_2 - 2. $$ {#eq:two-nu}

::: figure fig:two-free-distances {fig=f3-08-free-distances width=0.9}
Two groups of five results from the rod, in units of 0.001 percent, and their distances from the mean of the group. In each group four distances can be anything. The fifth, in the open box, has to bring the sum to zero. Data: [@youden1984, Table 6].
:::

## From t to a chance {#sec:two-t-to-chance}

::: law law:two-student (The chance of a ratio t) {evidence=xp:two-two-roads lean="none: a table of numbers for readings from a bell; the formula of the curve is not used"}
Take two groups of the same size from one bell, with readings that do not depend on each other. Then $\lvert t\rvert$ is at least as large as the number in the table with the chance $P$ at the head of the column. The row is the number of degrees of freedom $\nu$ from @eq:two-nu.

| $\nu$ | $P = 0.10$ | 0.05 | 0.02 | 0.01 | 0.002 |
| --- | --- | --- | --- | --- | --- |
| 2 | 2.92 | 4.30 | 6.96 | 9.92 | 22.33 |
| 3 | 2.35 | 3.18 | 4.54 | 5.84 | 10.21 |
| 4 | 2.13 | 2.78 | 3.75 | 4.60 | 7.17 |
| 5 | 2.02 | 2.57 | 3.36 | 4.03 | 5.89 |
| 6 | 1.94 | 2.45 | 3.14 | 3.71 | 5.21 |
| 7 | 1.89 | 2.36 | 3.00 | 3.50 | 4.79 |
| 8 | 1.86 | 2.31 | 2.90 | 3.36 | 4.50 |
| 9 | 1.83 | 2.26 | 2.82 | 3.25 | 4.30 |
| 10 | 1.81 | 2.23 | 2.76 | 3.17 | 4.14 |
| 18 | 1.73 | 2.10 | 2.55 | 2.88 | 3.61 |
| endless | 1.64 | 1.96 | 2.33 | 2.58 | 3.09 |
:::

Our own program computed this table, and it agrees with the one in the handbook of the US standards institute NIST [@nistttable]. In the same way, the $P$ of this table for $t = 3.250$ and nine degrees of freedom is 0.010 there and here. The handbook gives the chance on one side of the curve, so look there for half of your $P$.

To use the table, go to the row of your $\nu$ and find the two numbers on both sides of your $t$. The heads of their columns are the limits for $P$. If you have $t = 2.7$ and $\nu = 8$, your $P$ is between 0.05 and 0.02. For most purposes this is enough. A spreadsheet gives the number itself: the function `T.DIST.2T` with 2.7 and 8 has the answer 0.027.

@fig:two-map-of-p is the table as a map. The lines fall steeply on the left and are nearly flat on the right. On the left, one more reading does more for you than a larger gap.

::: figure fig:two-map-of-p {fig=f3-08-map-of-p width=1}
A map of $P$. Each line joins the values of $t$ that have the same $P$. The dots are the ten empty gaps of the rod. One of the ten lies just above the line for 0.05, as chance will have it. The arrow shows where the globe would be, far above the picture.
:::

## Two roads to one chance {#sec:two-two-roads}

We now have two ways to a $P$. One deals the cards and knows nothing of bells. The other uses a curve that belongs to the bell. If both are right, they must agree, and the rod lets us test it.

::: experiment xp:two-two-roads (The ten empty gaps by two roads)
Take the ten gaps from @xp:two-empty-gaps, made from the rod of Youden [@youden1984, Table 6]. Each has two groups of five, so $\nu = 8$. Compute $P$ once from $t$ and Student's curve. Then compute it again by going through the 252 ways to deal ten results into two hands of five.

One detail needs a decision. The results come in steps of 0.001 percent, so many deals have exactly the gap of the real one. The curve knows no steps. For this comparison we count such a tie as one half.

For the gap with $t = 2.39$ the curve gives 0.044 and the count gives 0.048. For $t = 1.01$ it is 0.34 and 0.35. In nine of the ten cases the two numbers are at most 0.06 apart. In one case they are not alike at all: 0.63 from the curve and 0.87 from the cards.
:::

@fig:two-two-roads has all ten. The odd one is worth a look. In its second group four results lie between 63 and 66, and the fifth is 82. No bell with the scatter of the other four would give such a number. So the one place where the roads part is the place where the readings do not look like a bell. Chapter 10 is about such readings.

::: figure fig:two-two-roads {fig=f3-08-two-roads width=0.75}
The chance $P$ of ten gaps, from Student's curve and by dealing. On the slanted line both are equal. The dot far from the line is the group with one result far away from the others. Data: [@youden1984, Table 6].
:::

And the globe? The curve gives a $P$ of about one in ten million. The cards gave one in 6435, and they cannot give less, since there are no more deals. Do not take the difference as news about nitrogen. The curve is computed for the outermost end of a bell, and nobody can know from eight fillings that the bell still holds out there. It is better to write "$P$ is below 0.001". The argument does not get stronger by more zeros.

::: check chk:a-brewer-with-few-readings
1. Two groups of four readings have $t = 2.6$. Between which two numbers of the table's head is $P$?
2. Why is $\nu$ for two groups of five equal to 8 and not 9?
3. A friend uses the bell for two groups of three readings and finds $t = 2.5$ "significant at 5 percent". What does the table say?
4. The count for two groups of three can never give a $P$ below 0.10. The curve can. What does the curve know that the cards do not?
:::

One thing in the law does not fit the globe. It says "from one bell", with one scatter for both groups. The fillings from compounds scatter ten times as much as the others, and there are eight of one and seven of the other. For such groups we need one more step.
