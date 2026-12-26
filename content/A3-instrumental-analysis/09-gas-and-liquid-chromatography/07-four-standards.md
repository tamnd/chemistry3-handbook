---
title: Four Standards from an Open File
---

In Aachen a group ran four solutions of one furan through a liquid column, and in 2023 they put all files on an open server [@fischer2023]. In F5 the same files are read with a program. Here you need a pencil, and your question is another one: *how good is a line through four points?*

::: lab lab:clm-four-standards (Four standards) {kind=data data=F5/liquid-chromatogram}

We have read these numbers from the files. The base is a straight line from 4.7 to 5.2 minutes. The files name no unit for the signal, so it is counted in units of the detector.

| Concentration (mg/mL) | Time (min) | Height | $w_{1/2}$ (min) | Tail | Area |
| ------------------ | ------------ | ------------ | ------------ | ------------ | ------------ |
| 0.10 | 4.928 | 117,340 | 0.0907 | 1.46 | 11,700 |
| 0.25 | 4.928 | 290,731 | 0.0909 | 1.21 | 29,176 |
| 0.50 | 4.928 | 602,133 | 0.0893 | 1.31 | 59,524 |
| 1.00 | 4.928 | 1,314,180 | 0.0839 | 1.22 | 124,375 |

The tail is the right part of the width divided by the left part, both at a tenth of the height. For a hill without a tail it is 1.

::: figure fig:clm-four {fig=a3-09-data-lab-four-peaks width=1}
The four peaks from the open files, drawn one above the other on their base lines.
:::

1. *Guess.* Look at @fig:clm-four. Which number should be the same in all four rows, which one should grow with the concentration, and which one may do as it likes?
2. *Plates.* Compute $N$ for each row. The readings are 0.011 minutes apart. Is the last value news?
3. *Height or area?* Divide the area by the concentration in each row, and then the height. Which quotient is steadier?
4. *A line.* The best straight line through the four areas is $125{,}607\,c - 1{,}899$, and the points scatter around it by 1,330. An unknown solution gives the area 45,000. What is its concentration?
5. *The giant.* The solvent makes a peak in front that is about 3,820,500 units high in each file. Why can you not use it to compare how much was injected?
6. *What is missing?* Each solution was injected once. Which error can this table not show you?

:::

## Compare {#sec:clm-four-compare}

**The guess.** The time should be the same, and it is, to the last digit. The area should grow with the concentration. The tail may do as it likes, as long as the substance does not overload the column.

**Plates.** From top to bottom $N$ is 16,350, 16,280, 16,870 and 19,110. The first three agree. The last one is 13 percent above the third, because its width is smaller by half a reading. So it is on the border between chance and news. We do not know a reason, and the files name none.

**Height or area.** Area divided by concentration gives 117.0, 116.7, 119.0 and 124.4 thousand. Height divided by concentration gives 1173, 1163, 1204 and 1314 thousand. Between the smallest and the largest value lie 7 percent for the areas and 13 percent for the heights. So the area wins, as @sec:clm-area said. But it does not win by as much as one hopes. The last value is high in both rows, and a straight line through zero does not describe it well. We tell you so because the numbers do.

**The line.** $c = (45{,}000 + 1{,}899)/125{,}607 = 0.373$ mg/mL. With the rule for a line from A1 (@sec:cal-runner) the uncertainty is 0.012 mg/mL, about 3 percent. With only four points and two numbers taken out of them, this uncertainty is itself known badly.

**The giant.** It has a flat roof. All that is written there is the top of the scale (@ex:clm-top-of-the-scale).

**What is missing.** The error from one injection to the next. If the pump of the sampler took 5 percent too much for one solution, the point lies too high, and nobody can tell. Two injections of each solution would show it, and an internal standard would repair it (@sec:clm-friend).
