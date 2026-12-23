---
title: Fourteen runs from 1921
---

**A lab on paper.** You need the tables below, a calculator and graph paper, or a spreadsheet. A program typed the numbers from pictures of the printed pages, and a second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

Dinitrogen pentoxide, $\mathrm{N_2O_5}$, falls apart in a warm closed vessel and the pressure rises: $\mathrm{N_2O_5} \rightarrow \mathrm{2\,NO_2} + \tfrac{1}{2}\,\mathrm{O_2}$. In 1921 Farrington Daniels and Elmer Johnston read this pressure at six temperatures [@daniels1921]. What is the order of the reaction, how large is its rate constant, and what is its activation energy? How sure can you be?

::: lab lab:fas-n2o5 (The rates of 1921) {kind=data data=daniels-johnston-1921}

Do not make this substance. It is a strong oxidizer, and the brown gas that comes out of it damages the lungs. All the work here is with numbers.

**Run 26, at 55 °C.** The table gives $c$, the pressure of $\mathrm{N_2O_5}$ that is left. At one temperature it is proportional to the concentration. These are not 16 readings of a gauge. The authors plotted their readings, drew a curve through them, and took the pressures from the curve (page 56). Nobody read the start either, because some of the gas had reacted before anybody could read a pressure. The authors computed it from the pressure at the end, and it came out as 331.3 mmHg (pages 58 and 59).

| Time, min | $c$, mmHg | Time, min | $c$, mmHg |
| --- | --- | --- | --- |
| 3 | 258.4 | 12 | 113.5 |
| 4 | 236.3 | 14 | 94.9 |
| 5 | 215.4 | 16 | 79.1 |
| 6 | 196.1 | 18 | 65.4 |
| 7 | 179.4 | 22 | 45.6 |
| 8 | 163.3 | 26 | 32.0 |
| 9 | 148.5 | 30 | 22.3 |
| 10 | 135.6 | 38 | 11.3 |

The paper prints what has reacted, and $c$ is 331.3 mmHg less that number. @fig:fas-table-of-1921 shows how to read its table.

::: figure fig:fas-table-of-1921 {fig=p2-06-table-of-1921 width=1}
A part of the table for run 26, typed again and not a photograph [@daniels1921, Table II]. Each $k$ comes from two rows, one after the other. The last row has the pressure at the end and the start that the authors computed from it. At 9 minutes the pressure and its rise do not agree; 539.0 mmHg would fit.
:::

**The 14 runs.** Each run has its pressure at the start, as the authors computed it, and their average rate constant.

| $\theta$, °C | Start, mmHg | 1000 $k$, 1/min |
| --- | --- | --- |
| 25 | 288.7; 268.7; 290.4 | 2.14; 2.01; 1.93 |
| 35 | 306.5; 56.0; 308.2 | 7.89; 8.83; 7.54 |
| 45 | 348.4; 94.8; 340.2 | 29.4; 29.3; 30.9 |
| 55 | 357.8; 331.3 | 89.2; 90.9 |
| 65 | 319.5; 696.0; 32.6 | 290; 293; 345 |

**The six temperatures.** These are the averages of the authors, changed to seconds. The value at 0 °C comes from one run with solid $\mathrm{N_2O_5}$ in the vessel.

| $\theta$, °C | 0 | 25 | 35 | 45 | 55 | 65 |
| --- | --- | --- | --- | --- | --- | --- |
| $k$, 1/s | \qty{7.867e-7}{} | \qty{3.383e-5}{} | \qty{1.347e-4}{} | \qty{4.983e-4}{} | \qty{1.500e-3}{} | \qty{4.867e-3}{} |

**Your work.**

1. **The order of one run.** Order one gives a straight line for $\ln c$ against the time, and order two gives one for $1/c$. Plot both for run 26. Which one is straight?
2. **The rate constant.** Fit a line to $\ln c$ and give $k$ with its standard error. Fit again with the first eleven points only, where at least a fifth is left. Do the two results agree within their errors?
3. **A small error at the start.** Add 1 mmHg to each $c$ and fit again. Then take 1 mmHg off. How far does $k$ move?
4. **The order between the runs.** With order one, $k$ does not depend on the pressure at the start. With order two, a constant from a line of $\ln c$ grows with it. What do the 14 runs say?
5. **The activation energy.** Plot $\ln k$ against $1/T$ for the six temperatures, with $T$ in kelvin. The slope is $-E_\mathrm{a}/R$. Give $E_\mathrm{a}$ with its standard error.
6. **A prediction.** Fit the line again without the point at 0 °C. Write down the $k$ that it gives at 0 °C before you look at the table.
7. **A misprint.** One table of the paper prints 0.00193, 0.00801 and 0.00214 per minute for the three runs at 25 °C, and their average as 0.00203. Which number is wrong?

:::

## The two formulas that you need

The line of step 5 is

$$ \ln k = \ln A - \frac{E_\mathrm{a}}{R}\,\frac{1}{T} $$ {#eq:fas-lab-line}

For a line through $n$ points $(x_i, y_i)$ with the slope $B$ and the residuals $d_i$, the standard error of the slope is

$$ u(B) = \sqrt{\frac{1}{n-2}\,\frac{\sum_i d_i^2}{\sum_i (x_i - \bar{x})^2}} $$ {#eq:fas-lab-slope-error}

A spreadsheet gives both with the function LINEST. This error holds the scatter about the line and nothing else.

## Compare

Do your own work first. The program `P2/arrhenius-1921` does the same steps, and it found the numbers below.

- **Order.** For run 26 the line of $\ln c$ misses 0.01 percent of the spread of the points, and the line of $1/c$ misses 16 percent. The second one bends. So this run rules out order two.
- **Rate constant.** All 16 points give 0.0900 ± 0.0003 per minute, and the first eleven give 0.0912 ± 0.0002. The two differ by more than their errors. The authors have 0.0909, the average of the intervals.
- **The start.** With 1 mmHg more or less, $k$ becomes 0.0881 or 0.0921. That is 2 percent, and the fit states 0.3 percent. Late in the run little is left, so a small error there counts for much. The authors read the pressure to about 1 mmHg, and their start is a computed number. It can be no better than the balance of the pairs that went into it (@sec:fas-gauge).
- **Between the runs.** From 33 to 696 mmHg the constant does not grow with the pressure (@fig:fas-fourteen-runs). The highest value belongs to the lowest pressure at 65 °C, and the authors left this run out of their average.
- **Activation energy.** The six points give 103.1 ± 0.5 kJ/mol. The authors have 24,700 cal/mol, which is 103.3 kJ/mol. The two agree.
- **Prediction.** The line of the five upper temperatures gives \qty{7.5e-7}{1/s} at 0 °C, uncertain by 8 percent. The paper has \qty{7.9e-7}{1/s}, which is 5 percent more. The line passed this test, 25 degrees below its last point.
- **Misprint.** The average of the three printed numbers is 0.00403. With 0.00201, as another table of the paper has it, the average is 0.00203.

::: figure fig:fas-fourteen-runs {fig=p2-06-fourteen-runs width=1}
The 14 runs of 1921 against the pressure of $\ce{N2O5}$ at the start [@daniels1921, Table II]. Above: each level line is the mean of one temperature. The dashed line shows how the constant at 35 °C would grow with order two. Below: the distance of each run from its mean.
:::

**Which uncertainty is honest?** The fit of one run states 0.3 percent. But its points come from a drawn curve, and the drawing has already taken out some of the scatter of the readings. The three runs at 35 °C differ by 16 percent from the lowest to the highest. A repeat shows errors that one run hides, as a wrong start or a small leak. So give the scatter between the runs, and say how many runs there were.

## Change one thing

- Leave out each temperature in turn. Which one moves $E_\mathrm{a}$ the most, and why?
- Do steps 1 to 3 for run 11, at 35 °C. Its points are in `data/P2/daniels-johnston-1921/extract/run-11.csv`. The two fits of step 2 then differ by more than 4 percent.
- The time was read to 1 or 2 seconds. At which temperature does this matter most?
