---
title: A logarithm in a fuel cell
---

**A lab on paper.** You need the table below, and a calculator or a spreadsheet. The numbers come from a stack of ten fuel cells that a research institute in Germany measured and gave to everybody [@fensterle2026]. We made this table with a program from the file of 220 megabytes.

## The question

A line on paper with powers of ten gives you two numbers. How many points may you use? You will see that the answer changes the result, and that a good fit can still tell you a wrong story.

::: lab lab:btv-logarithm-in-a-fuel-cell (A logarithm in a fuel cell) {kind=data data=P7/fuel-cell-curve materials=none}

The voltage is the mean of ten cells, and each value is the mean of the last 30 seconds of a step. The current first went down from the largest value to zero, and then up again. The cooling water had about 70 °C.

| $j$, A/cm² | $U$ on the way down, mV | $U$ on the way up, mV | mean, mV |
| --- | --- | --- | --- |
| 0.033 | 878 | 865 | 872 |
| 0.088 | 846 | 832 | 839 |
| 0.177 | 814 | 804 | 809 |
| 0.268 | 789 | 782 | 786 |
| 0.359 | 772 | 766 | 769 |
| 0.449 | 760 | 753 | 756 |
| 0.539 | 749 | 742 | 745 |
| 0.720 | 729 | 722 | 726 |
| 0.780 | 723 | 716 | 720 |
| 0.899 | 711 | 704 | 708 |
| 1.081 | 694 | 687 | 690 |
| 1.262 | 676 | 670 | 673 |
| 1.442 | 658 | 653 | 655 |
| 1.623 | 638 | 636 | 637 |
| 1.801 | 618 | 617 | 617 |

With no current the cells stood at 955 mV, and this value was still falling.

**Your work.**

1. Compute $\lg j$ for each row. Draw the mean of $U$ against it.
2. Take the first four rows and fit a straight line. Write down its slope $b$ in mV for a factor of ten. Then take five rows, six, and so on up to all fifteen. Draw $b$ against the number of rows.
3. For each step from one row to the next, compute the slope $s = -\Delta U/\Delta\lg j$ and the mean current. Draw $s$ against the mean current.
4. Choose the part where the points of step 3 lie around a straight line. Read $b$ at zero current, and find $R$ from the rise with @eq:btv-local-slope.
5. Do steps 3 and 4 again for the way down and for the way up. How much do the two results differ?
6. Compare your $b$ with $RT\ln10/F$ at 70 °C.

:::

Do your own work first. The rest of the page has our results.

## Compare

| rows in the fit | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $b$ of the line, mV | 93 | 99 | 103 | 106 | 110 | 112 | 116 | 125 | 144 |
| largest miss, mV | 4 | 5 | 6 | 7 | 9 | 10 | 12 | 19 | 37 |

::: figure fig:btv-data-two-ends {fig=p7-07-data-two-ends width=1}
The slope of each step against the mean current. Up to 0.9 A/cm² the points lie around the line, which meets the axis at 80 mV. Beyond it they rise faster than the line. Computed from [@fensterle2026].
:::

**No plateau.** The slope of the line grows with every row that you add, from 93 to 144 mV. If the curve had a straight part, the number would stand still for a while. It never does.

**A good-looking wrong number.** With ten rows the line gives 116 mV. The textbook value for one electron with $\alpha = 0.5$ at 25 °C is 118 mV. Do not be glad too early. At 70 °C that value would be 136 mV, and the miss of 12 mV is thirty times the scatter of the readings.

**Two numbers in place of one.** With the slopes of the first nine steps we get $b = 84$ mV and $R = 0.054$ ohm cm², with ten steps 80 mV and 0.058 ohm cm². A fit of all three numbers of @eq:btv-fuel-cell-curve to the first ten rows gives 82 mV and 0.058. It misses no row by more than 3 mV.

**Beyond one ampere.** There the slopes climb faster than any line. Another loss comes in: oxygen reaches the metal too slowly. This is a question for the next chapters, and @eq:btv-fuel-cell-curve does not know it.

**Down and up.** The fit gives 86 mV for the way down and 77 for the way up. The scatter of one reading is below half a millivolt, so the two ways differ by more than chance. The cell itself was not the same: its membrane and its platinum remember the last hour. Our number is therefore 82 ± 5 mV, and the ± does not come from the meter.

**The small loads are special.** At the four lowest loads the people at the test bench gave more air for each ampere than before. The table of the data set says so. Dry air takes water out of the membrane, and its resistance rises. We assumed one resistance for all rows. This is our weakest assumption.

## Change one thing

- Leave out the first row. What happens to $b$ and $R$ in step 4? A result that hangs on one row is a weak one.
- Use the voltage at rest as a fourth piece of knowledge. Go back along your line to 955 mV. Which current do you find there? Why does the meter not show it?
- The data set has the lowest and the highest of the ten cells, too. Which one would you take out of the stack first?
