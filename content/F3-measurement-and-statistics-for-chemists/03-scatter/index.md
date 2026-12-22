---
title: Scatter
---

::: figure fig:sca-opening {fig=f3-03-opening width=1}
One rod, five of its bars, 100 results. Each dot is one analysis, and its height is the magnesium that it found. The lone dot over bar 50 is at 0.082 percent. The rod is a drawing, not to scale. The results are those of [@youden1984, Table 6].
:::

An ingot of an alloy with a little magnesium in it was drawn into a rod, about 100 m long and 4.5 cm thick. Laboratories keep pieces of such a metal to test their instruments. So somebody has to know what is in it, and the label needs one number: how much magnesium?

The rod was cut into 100 bars, and five of them were taken by lot. A flat piece from each bar got ten marked spots. A chemist analysed each spot, all 50 of them, and then did all 50 again. William Youden printed the 100 results in a small book for schools [@youden1984, pages 42 and 43]. He speaks of a magnesium alloy and does not name the main metal, but with less than 1 g of magnesium in a kilogram most of it was something else. These are the first ten, from the ten spots of bar 1, in percent:

| Spot | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Found | 0.076 | 0.071 | 0.070 | 0.067 | 0.071 | 0.065 | 0.067 | 0.071 | 0.066 | 0.068 |

The other 90 are no calmer, as you see in @fig:sca-opening. The lowest result of all is 0.062 percent, and the highest is 0.082. You have a label to write. Which number do you take?

1. The one that comes most often. A true value should turn up again and again.
2. The one in the middle.
3. None of them. If the results differ, the chemist worked badly, and somebody better should do it once and do it well.

Count before you vote for the first answer. Three results come most often, 0.067, 0.068 and 0.069, and each of them comes 15 times.

Maybe the metal is at fault, and there is more magnesium at one spot than at another. The second round tests this idea. At the first spot of bar 1 the chemist found 0.076 percent in the first round and 0.067 in the second. This is no exception. Take one result from each round. If both are from the same spot, they differ by 0.0035 percent on the average, and if they are from two different spots, by 0.0035 percent too. The spot hardly matters. What scatters is the measurement.

So there is no right one among the 100. In this chapter you learn what to do instead. The 100 results together say something that not one of them says, and they also say how far to trust it.

## Goals

After this chapter you can:

- draw a histogram, choose its bins, and say what they hide;
- compute the mean and the standard deviation of five readings by hand and of a hundred with a sheet;
- say how many readings to expect within one and within two standard deviations;
- derive why a mean scatters less than a single reading, and plan how many readings you need;
- say how well you know a standard deviation from a few readings;
- show with real coins where more readings do not help.

## Are you ready?

1. What is the mean of 4, 7, 7 and 10? Volume math3:S13, Chapter 3, has the mean of a list.
2. Between which two whole numbers does $\sqrt{18}$ lie? Squares and their roots are in math3:S12, Chapter 7.
3. You toss a coin twice. Write down all that can happen. How likely are two heads? Trees and tables for two tosses are in math3:S13, Chapter 9.
4. A metal has 0.068 percent of magnesium by mass. How many grams of magnesium are in \qty{1}{kg}?

The answers are 7; between 4 and 5; four cases, HH, HT, TH and TT, so 1 in 4; \qty{0.68}{g}.

## Predict

Four people have the same coin and the same scale. Each of them weighs the coin 25 times and takes the mean of the 25 readings. So there are 100 single readings and four means. The single readings scatter. By how much do the four means differ: as much as single readings do, half as much, a fifth as much, or not at all? Write your answer down, with a reason. @sec:the-mean-of-many works it out.
