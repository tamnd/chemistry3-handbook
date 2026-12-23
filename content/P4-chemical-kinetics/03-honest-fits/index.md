---
title: Honest Fits
---

A sheet of paper lies on a table. It has 16 times on it and 16 pressures, and beside each pressure the part that has reacted. It is run 26 of Daniels and Johnston, one bulb of $\ce{N2O5}$ at 55 °C [@daniels1921]. Four people take a copy home, because each of them needs the rate constant. The next day four notes lie on the table.

::: figure fig:hon-opening {fig=p4-03-opening-four-notes width=1}
One sheet and four notes. All four people had the same 16 readings, and nobody made a mistake in arithmetic. The constants are computed for this chapter from the numbers of the paper [@daniels1921].
:::

The notes say 0.0900, 0.0914, 0.0923 and 0.0973 per minute. That is a spread of 8 percent. You could live with 8 percent. But look at what stands behind the ±. The first person is sure to 0.0003, the second to 0.0002, the third to 0.0003, and the fourth to 0.0007. If you believe these numbers, no two of the notes agree.

We checked the arithmetic, and it is right four times. So who is right about the constant?

In Chapter 1 you turned a signal into an amount, and in Chapter 2 you asked which law the amounts follow. This chapter asks how much you may believe of the number at the end. It has a sober message and a cheerful one. The number behind the ± is smaller than the truth in most reports. And with 16 old readings and some patience you can find out by how much, and why.

::: figure fig:hon-three-views {fig=p4-03-three-views-one-table width=1}
Three views of one run. What you see: a brown gas in a warm bulb and a gauge. What is there: fewer and fewer molecules of $\ce{N2O5}$, each with the same chance in the next minute. What you write: a curve with two numbers in it, and the gaps between the curve and the points.
:::

## Goals

After this chapter you can:

- say what a logarithm does to the error of a reading, and give each point the weight that it has earned;
- fit the curve itself, with a grid and a pencil or with a program, and say what the program does;
- read what is left over after a fit, and use it to judge a law;
- give an interval for the constant when nobody knows the end of the run;
- join several runs to one value, and write a report that another person can check.

## Are you ready?

1. A line goes through ten points. What is a residual, and which sum does the line of least squares make as small as it can be?
2. Two groups measured one length: 10.0 ± 0.1 cm and 10.6 ± 0.2 cm. Is the best value from both nearer to the first or to the second?
3. A quantity loses 9 percent of itself in each minute. Which plot turns its curve into a straight line?

The answers are these. In question 1 a residual is the reading minus the value on the line, and the sum is that of their squares (@eq:fit-sum-of-squares in F3, Chapter 9). In question 2 it is nearer to the first. The weights are $1/u^2$, so the first counts four times as much, and the mean is 10.12 cm (@def:man-weighted-mean). In question 3 it is the logarithm against the time (P2, Chapter 6). If question 1 was hard, read @sec:fit-what-to-write first. We use the same tools here, and we ask when they mislead us.

## Predict

Look at the last points of a decay. They are close to zero, and each of them has the same error in the signal as the first ones. Now you take logarithms and draw a line. Do the last points get too many votes in this fit, or too few? Write down your answer and one sentence with your reason. @sec:what-a-logarithm-does weighs them.
