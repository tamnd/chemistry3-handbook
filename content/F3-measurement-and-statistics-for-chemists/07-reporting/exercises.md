---
title: Problems
---

Problems with one star use one idea of the chapter, and those with two stars join two. Three stars can take an evening, and each of these has a hint in the solutions. Where a problem says ± and does not tell you which kind, that is a part of the problem.

## First steps

::: exercise exr:rep-six-results {level=1 kind=computation}
A spreadsheet gives six values, each with its standard uncertainty. Write them as they should stand in a report. (a) 14.2368 g and 0.0312 g. (b) 0.0051842 mol and 0.0000147 mol. (c) 1536.7 kg/m³ and 28.3 kg/m³. (d) pH 7.0000 and 0.0243. (e) 352 841 J/mol and 4207 J/mol. (f) 0.99624 and 0.00968.
:::

::: exercise exr:rep-back-to-u {level=1 kind=computation}
Four papers lie on your desk. Find the standard uncertainty from each. (a) A pipette is marked "25 mL ± 0.10 mL". (b) A certificate says "0.4 mg/L, $k = 2$". (c) A report says "mean of 9 readings, standard deviation 0.6 °C", and you need the doubt of the mean. (d) A paper gives a range for 95 in 100 from 4.1 to 4.7 g, "from more than 200 readings".
:::

::: exercise exr:rep-name-the-bar {level=1 kind=data views=true}
@fig:rep-problem-name-the-bar has nine readings and below them three bars around the same mean. One is the standard deviation, one is the standard uncertainty of the mean, and one is the range for 95 in 100. Which is which? Then draw the three bars for 36 readings with the same scatter. Which of them stays as it is?
:::

::: figure fig:rep-problem-name-the-bar {fig=f3-07-problem-name-the-bar width=0.85}
For @exr:rep-name-the-bar. Nine readings and three bars without a name. The numbers are made up.
:::

::: exercise exr:rep-repair-table {level=1 kind=context}
Two people worked on one table, and @fig:rep-problem-repair-table is what they handed in. Which entries can you repair by yourself, because the number gives away its unit? Which ones can only the two authors repair? Write the questions that you would send them, and draw the head of the new table.
:::

::: figure fig:rep-problem-repair-table {fig=f3-07-problem-repair-table width=0.8}
For @exr:rep-repair-table. Four samples of water from one well, on four days. The table is invented.
:::

::: exercise exr:rep-sound-app {level=1 kind=estimation}
An app on a phone says: "Speed of sound in this room: 343.2174 m/s." It has computed this from a temperature that it took from the weather report, and the speed is proportional to the root of the temperature in kelvin. How well does the app know the temperature of your room? Estimate how many of the seven digits are honest.
:::

## Two ideas at once

::: exercise exr:rep-three-and-five {level=2 kind=computation}
Three titrations of the same water need 24.15, 24.30 and 24.20 mL. Give the mean with its range for 95 in 100. Then two more come in, 24.25 and 24.20 mL. Give the new range. How much of the gain comes from the factor, how much from the root of $N$, and what did the rest?
:::

::: exercise exr:rep-one-side {level=2 kind=derivation}
Readings that do not depend on each other are as likely too high as too low. How many do you need so that the smallest and the largest have the true middle between them in more than 99 of 100 cases? Now throw away the smallest and the largest. Show that the two that are now the outermost hold the true middle with the chance $1 - 2(1+N)/2^N$, and compute it for eight readings.
:::

::: exercise exr:rep-two-papers {level=2 kind=computation}
One paper finds 8.15 g of sugar in 100 g of a juice, "with a standard deviation of 0.42 from six analyses". Another one finds 8.61 ± 0.20 g, "standard uncertainty, from many analyses". Give the range for 95 in 100 of the first result. Then find the difference of the two and its standard uncertainty. Do the papers contradict each other?
:::

::: exercise exr:rep-eighty-two {level=2 kind=data}
A laboratory writes each result as "mean ± two standard uncertainties", and it always takes the same number of readings. A visitor looks through 100 old reports on samples whose true content became known later. 82 of the ranges hold it. Use @fig:rep-problem-cover-of-two-u to find the number of readings. How sure can the visitor be, if the 82 is itself a count with a scatter of $\sqrt{100 \times 0.82 \times 0.18}$?
:::

::: figure fig:rep-problem-cover-of-two-u {fig=f3-07-cover-of-two-u width=0.85}
For @exr:rep-eighty-two. How many of 100 ranges "mean ± two standard uncertainties" hold the true value, if each comes from $N$ readings. The dashed line is at 95.
:::

::: exercise exr:rep-rounded-burette {level=2 kind=data}
Two people titrate, and both round each reading to 0.1 mL before they write it down. The first one would have had 18.32, 18.36, 18.34, 18.33 and 18.35 mL, and the second one 18.31, 18.33, 18.34, 18.32 and 18.33 mL. Compute the mean and the standard uncertainty for both, from the written numbers and from the finer ones. What should the second person report?
:::

::: exercise exr:rep-draw-the-crowd {level=2 kind=data views=true}
In @fig:rep-problem-draw-the-crowd one chemist has drawn the range for 95 in 100 from four readings. The line is the true value. Fill the empty rows with ranges that ten others could get for the same sample with four readings each. What changes from row to row, and what never does? In how many of your ten rows should the range miss the line?
:::

::: figure fig:rep-problem-draw-the-crowd {fig=f3-07-problem-draw-the-crowd width=0.8}
For @exr:rep-draw-the-crowd. One range is drawn, and ten rows are empty.
:::

::: exercise exr:rep-newspaper {level=2 kind=context}
A laboratory writes: "The river has 1.24 ± 0.05 mg of nitrate nitrogen in a litre. The ± is one standard uncertainty." The newspaper writes: "The river has exactly 1.24 mg in a litre, more than the 1.20 of last year." The value of last year had the same uncertainty. Write two sentences that are as short as those of the newspaper, and true.
:::

## An evening's work

::: exercise exr:rep-letter {level=3 kind=context}
The law allows 50 mg/L of nitrate in drinking water, in this story. Your analysis gives 51 mg/L with a standard uncertainty of 2 mg/L (@fig:rep-problem-letter). The owner of the well asks: "Is my water allowed, yes or no?" Write a letter of at most six sentences. Then say what you would do next, how many more analyses it would take until a mean of 51 lies two standard uncertainties above the limit, and what those analyses can never find out.
:::

::: figure fig:rep-problem-letter {fig=f3-07-problem-letter width=0.85}
For @exr:rep-letter. What the analysis knows about the well, as a bell with its middle at 51 and the width 2 mg/L. The line is the limit.
:::

::: exercise exr:rep-below-one {level=3 kind=computation}
The half width of the range for 95 in 100 is $t_{95}\,s/\sqrt{N}$. From which number of readings on is it smaller than $s$ itself? And from which number on is it smaller than half of $s$? Begin with a guess for $t_{95}$ and improve it with the table of @law:rep-few-readings. The second answer lies between two columns, so draw $t_{95}$ against $N$ and read it there.
:::

::: exercise exr:rep-floor-of-the-factor {level=3 kind=derivation}
The factor $t_{95}$ falls with the number of readings and stops at 1.96, the factor of the bell. Say in words why it cannot fall to 1 or to 0. Then look at the formula of Student's curve. With $m = N - 1$ free distances its height is proportional to $(1 + t^2/m)^{-(m+1)/2}$. Show that for a large $m$ this becomes $e^{-t^2/2}$, the shape of the bell. Compare the two at $t = 2$ for $m = 3$ and for $m = 99$.
:::

::: exercise exr:rep-ten-wells {level=3 kind=data}
Ten wells of a village are tested for iron. The results are 0.12, −0.05, 0.31, 0.08, 0.22, −0.11, 0.17, 0.04, 0.26 and 0.06 mg/L (@fig:rep-problem-ten-wells). Each has a standard uncertainty of 0.10 mg/L. Compute the mean of all. Then do what four other offices do: write zero for the negative results; leave them out; write 0.1 for each result below 0.1; write 0.05 for each result below 0.1. For which offices can you foretell the direction of the error before you compute? Now look for a fifth rule that comes even closer to the honest mean for these ten numbers. Is that a reason to use it?
:::

::: figure fig:rep-problem-ten-wells {fig=f3-07-problem-ten-wells width=0.85}
For @exr:rep-ten-wells. The iron in ten wells, with bars of one standard uncertainty. The numbers are made up.
:::
