---
title: How many years make a trend?
---

**A lab on paper.** You need the two tables below, a calculator and graph paper, or a spreadsheet. The numbers are measurements of real sea water.

## The question

Two people talk about the sea near Hawaii. One says: "From 2001 to 2004 the pH went up. So the sea is recovering." The other one says: "It falls, everybody knows that." Both have only a feeling. You have the record of the ships [@dore2025]. How many years do you need before you can say anything? And do the three columns, the gas, the pH and the saturation, tell one and the same story?

Before you start, write down your guess. To see the fall of the pH through the ups and downs, one needs about ______ years.

::: lab lab:sea-hawaii (The record of Station ALOHA) {kind=data data=hot-carbon}

Each number is the mean of all trips of that year. The table has every third year.

| Year | $p\ce{CO2}$, µatm | pH | $\Omega$ | Year | $p\ce{CO2}$, µatm | pH | $\Omega$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1989 | 331.6 | 8.107 | 3.77 | 2007 | 363.9 | 8.077 | 3.61 |
| 1992 | 332.8 | 8.107 | 3.78 | 2010 | 365.4 | 8.078 | 3.62 |
| 1995 | 334.9 | 8.104 | 3.71 | 2013 | 375.1 | 8.069 | 3.58 |
| 1998 | 347.8 | 8.094 | 3.64 | 2016 | 371.3 | 8.070 | 3.57 |
| 2001 | 353.7 | 8.087 | 3.65 | 2019 | 387.9 | 8.052 | 3.50 |
| 2004 | 348.8 | 8.091 | 3.71 | 2022 | 401.8 | 8.042 | 3.44 |

The second table sorts all 339 trips by the month. The third column says how far the pH lies from the falling line of @fig:sea-hot-ph, in thousandths.

| Month | Water, °C | pH less the line, in 0.001 | Month | Water, °C | pH less the line, in 0.001 |
| --- | --- | --- | --- | --- | --- |
| January | 24.0 | +13 | July | 25.8 | −10 |
| February | 23.5 | +14 | August | 26.2 | −13 |
| March | 23.6 | +14 | September | 26.7 | −17 |
| April | 23.7 | +12 | October | 26.3 | −10 |
| May | 24.4 | +1 | November | 25.7 | −1 |
| June | 25.4 | −5 | December | 24.8 | +4 |

**Your work.**

1. **Steps.** Go down the column of the pH and look at each step from one row to the next. How many of the 11 steps go up, and how many go down or stay?
2. **The line.** Plot the pH against the year. Fit a line, and give the slope with its standard error. If you do it by hand, count the years from 2005.5, the middle.
3. **Compare.** The people who made the record fitted the first twenty years and gave $-0.0019 \pm 0.0002$ for a year [@dore2009]. Do you agree with them?
4. **The gas.** Fit $p\ce{CO2}$ in the same way. The air at Mauna Loa grows by 2.09 ppm a year. Does the sea keep up?
5. **Do the columns fit together?** The rule of @sec:the-shell says that 1 percent more gas gives 0.6 percent less carbonate. Take the gas of 1989 and of 2022, and compute $\Omega$ of 2022 from $\Omega$ of 1989. Compare it with the table.
6. **Short records.** Take only three rows that follow each other, which is a record of six years, and look at the first and the last of them. Find the six years with the largest fall, and the six years with the smallest one. By which factor do they differ?
7. **The seasons.** Plot the third column of the second table against the temperature. Fit a line. How much does the pH change for one degree?

:::

## Compare

Do your own work first. The program of the figure and a second one found the numbers below.

**Steps.** Three steps go up, 2001 to 2004, 2007 to 2010 and 2013 to 2016. One stays, and seven go down. So the first person in our talk was right about her two numbers, and wrong about the sea.

**The line.** The slope of the 12 points is $-0.00188$, with a standard error of 0.00015. All 339 trips give $-0.00192$. The paper has $-0.0019 \pm 0.0002$, so all three agree. You used one year out of three. Your error is twice as large, and the answer is the same.

**The gas.** The slope is $1.99 \pm 0.15$ µatm. The air grows by 2.09 ppm, and that is about 2.03 µatm in moist air. The sea keeps up with the air, within the error.

**The columns.** The gas grew by the factor $401.8/331.6 = 1.21$. This is no small step, so take the percentage many times: the carbonate shrinks by the factor $1.21^{-0.62} = 0.89$. From 3.77 you get 3.35. The table says 3.44. The difference has the right sign. The water of 2022 was 0.35 °C warmer than that of 1989, and at the same gas pressure warm water holds more carbonate, because it holds less gas. This gives 0.04, half of what is missing. The rest is within the ups and downs of a single year, as you see in the column.

**Short records.** From 2016 to 2022 the pH fell by 0.028. From 1989 to 1995 it fell by 0.003, and from 1998 to 2004 by the same. That is nine times less, in the same sea. The second of these two pieces ends with the three years of our first speaker. @fig:sea-hawaii-windows does this step with every piece that one can cut out of the record.

::: figure fig:sea-hawaii-windows {fig=p2-13-hawaii-windows width=1}
Each dot is the slope of the pH in one piece of the record, computed from yearly means. On the left the pieces are two years long, on the right twenty. Dots above the thick line would say that the pH rises.
:::

Look at it from the left to the right. Pieces of two years are worth nothing: 16 of 34 say that the pH rises. With five years 3 of 31 still do. From six years on, no piece does. But the flattest piece of six years hardly falls at all, and nobody would build on it. @ex:sea-ph asked for more, a fall that is three times its error, and for that it wanted about eight years. The sea did not change its mind in between. The short records could not see.

**The seasons.** The slope is $-0.010$ for one degree. A closed bottle of this water would lose 0.015. The sea is no closed bottle, and @sec:sea-seasons told you what goes in and out.

**What is not independent?** The pH, the gas and the saturation in this table were not measured one by one. They were computed from the same two counts, and the two counts were measured. So step 5 tests the rule and the constants. It does not test the ships. For this one needs the dye, or the air.

## Change one thing

- Take every third year beginning with 1990. The numbers are in `data/P2/hot-carbon/extract/surface.csv`, one line for each trip. Does your slope move by more than its error?
- Somebody could choose the piece of the record that fits his opinion. How would you write a rule, before you look, that makes this impossible?
- The column `ph_measured` has the pH from the dye, for 244 trips. Fit it. The slope is a little smaller, and nobody has told you why. What would you check first?
