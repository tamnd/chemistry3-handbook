---
title: Find the Corner
---

**Not yet tested by a person.** This lab needs a pencil, a ruler and paper with steps of ten on both sides, or a spreadsheet. We have done the sums, and no class has.

In @ex:dlv-latex you saw four of ten points. Here are all of them. Two straight lines are hidden in them, and where they cross is the number that a waterworks wants to know.

::: lab lab:dlv-latex (Where do the two lines cross?) {kind=data data=latex-stability materials=none}

The balls are of latex with a plus charge, and the salt is table salt. $W$ is the stability ratio of @def:dlv-stability-ratio. You need about 40 minutes. The numbers are in `amidine.csv`, with `quantity` "stability ratio" and `salt` "NaCl" [@galli2020data].

| Salt in mol/L | $W$ | Salt in mol/L | $W$ |
| ---: | ---: | ---: | ---: |
| 0.050 | 21,500 | 0.18 | 2.47 |
| 0.070 | 3730 | 0.20 | 1.60 |
| 0.10 | 362 | 0.35 | 0.88 |
| 0.12 | 34.6 | 0.60 | 1.04 |
| 0.15 | 7.28 | 1.0 | 0.93 |

1. *Guess first.* Look only at the numbers. At which salt would you put the corner?
2. Draw the ten points. Both axes go in steps of ten: salt from 0.01 to 1 mol/L, $W$ from 0.1 to 100,000.
3. Lay a ruler through the points that fall, and draw the first line. Lay it through the points at the right that do not fall any more, and draw the second line.
4. Read the salt at which the two lines cross. This is your $c_\mathrm{c}$.
5. How steep is the first line? Say by how many steps of ten $W$ falls when the salt grows by one step of ten.
6. Two points at the bend are hard to place. Draw the first line once with them and once without them. How far does the corner move?
7. Turn three of the ratios into half times with @eq:dlv-half: 21,500, 362 and 1.60. Take $10^{16}$ balls in a cubic metre and $K = 1.23\times10^{-17}\ \mathrm{m^3/s}$.
8. One point in the table is below 1. Can grains clump faster than fast? Write down what you think.

:::

## What the ten points say {#sec:dlv-what-ten-points-say}

A straight line by the rule of the smallest squares through the six points up to 0.18 mol/L gives a slope of −7.4 and a corner at 0.20 mol/L. With the four points up to 0.12 mol/L the corner is at 0.21. So the bend moves it by five percent or so. The authors write that such a number is uncertain by 10 to 20 percent anyway [@galli2020].

The slope means: twice the salt, about 170 times faster. Try to find another thing in a kitchen that answers so sharply to a dose.

The three times are 4.0 days, 1.6 hours and 26 seconds. For real balls these are too short, since real fast clumping is somewhat slower than @eq:dlv-k says. The water between two balls must first get out of the way.

And the 0.88? $W$ compares with the *fastest* clumping that the authors measured, and this has an error like all the others. Ten percent up or down is noise.

We have kept one thing back. The same file holds a second kind of balls. They wait for you at the end of Chapter 12. Do not look yet.

::: check chk:dlv-corner (Check yourself)
1. Someone measures only at 0.35, 0.60 and 1.0 mol/L. What can he say about the corner?
2. Why does one draw this graph with steps of ten and not with even steps?
3. At which salt would the balls have a half time of about a day, by your first line?
:::
