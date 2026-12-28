---
title: Ten Windows
---

**Not yet tested by a person.** A program did the fits. Nobody has done this lab with a pencil and a clock.

The table of @sec:bet-move-the-ends had four windows for the silica. Somebody else chose them. *Which would you have chosen, and how much would your area differ from ours?*

::: lab lab:bet-ten-windows (Ten windows) {kind=data data=P8/nitrogen-on-silica materials=none}

Silica, nitrogen at 77 K [@pygaps2026]. The last column is $y = x/[n(1-x)]$ in g/mmol.

| $x$ | $n$, mmol/g | $y$ | $x$ | $n$, mmol/g | $y$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.0114 | 0.821 | 0.0141 | 0.1982 | 2.325 | 0.1064 |
| 0.0290 | 1.078 | 0.0277 | 0.2388 | 2.539 | 0.1236 |
| 0.0484 | 1.285 | 0.0396 | 0.2871 | 2.778 | 0.1450 |
| 0.0686 | 1.466 | 0.0502 | 0.3364 | 3.013 | 0.1683 |
| 0.0892 | 1.631 | 0.0600 | 0.3829 | 3.230 | 0.1921 |
| 0.1103 | 1.784 | 0.0695 | 0.4305 | 3.453 | 0.2189 |
| 0.1314 | 1.927 | 0.0785 | 0.4786 | 3.689 | 0.2489 |
| 0.1534 | 2.063 | 0.0878 | 0.5265 | 3.937 | 0.2824 |
| 0.1755 | 2.197 | 0.0969 | | | |

1. *Guess first.* Of ten windows, how many will give an area within 5 percent of 217 m²/g? I expect ______.
2. Draw $y$ against $x$ on squared paper, as large as the sheet allows.
3. Choose ten windows. Take short ones and long ones, some at the left and some at the right. Write them down *before* you compute any area.
4. For each window lay a ruler through its points. Read $y$ at two places on the line that are far apart. Compute the slope, the cut, $n_\mathrm{m}$, $C$ and the area. If you have a program for straight lines, use it. The figure @fig:bet-choose does the same.
5. Test the four rules of @law:bet-window-rules for each window.
6. Draw one bar for each window into a sheet like @fig:bet-lab-sheet. The windows that keep all rules get a full line.
7. Write one sentence: how far do the full bars lie apart, and how far do all of them?
:::

::: figure fig:bet-lab-sheet {fig=p8-06-lab-ten-windows width=1}
The sheet for your ten windows. The first one is drawn: from 0.05 to 0.30, and 217 m²/g.
:::

## The second solid {#sec:bet-lab-zeolite}

Now the same with the zeolite NaY. Here are nine of its points.

| $x$ | $n$, mmol/g | $y$, g/mmol |
| ---: | ---: | ---: |
| 0.00365 | 6.983 | 0.000525 |
| 0.0100 | 7.156 | 0.00142 |
| 0.0177 | 7.262 | 0.00248 |
| 0.0260 | 7.342 | 0.00364 |
| 0.0346 | 7.411 | 0.00484 |
| 0.0617 | 7.581 | 0.00867 |
| 0.1089 | 7.822 | 0.0156 |
| 0.2121 | 8.284 | 0.0325 |
| 0.3123 | 8.706 | 0.0522 |

Compute $n(1-x)$ for each point first. Where is the top? Then take one window on the left of the top and one on the right, and compare.

## What you should find {#sec:bet-ten-found}

Cover this part until your ten bars stand on the sheet.

*The silica.* Here are ten windows of ours, computed with all points of the file.

| Window | Points | $C$ | Area, m²/g | Rules |
| :--- | ---: | ---: | ---: | :--- |
| 0.05 to 0.20 | 7 | 21.1 | 216 | all kept |
| 0.05 to 0.25 | 8 | 20.6 | 217 | all kept |
| 0.05 to 0.30 | 9 | 20.8 | 217 | all kept |
| 0.05 to 0.35 | 10 | 21.7 | 214 | all kept |
| 0.10 to 0.30 | 7 | 19.9 | 218 | all kept |
| 0.02 to 0.25 | 10 | 25.4 | 209 | all kept |
| 0.06 to 0.16 | 5 | 22.8 | 211 | breaks rule 3 |
| 0.02 to 0.12 | 5 | 37.2 | 186 | breaks rule 3 |
| 0.05 to 0.50 | 13 | 31.5 | 201 | breaks rule 1 |
| 0.35 to 0.70 | 7 | $-5.8$ | 149 | breaks all four |

The six allowed windows lie between 209 and 218 m²/g, and the four others between 149 and 211. *The rules did their work, and one forbidden window was good all the same.* The window 0.06 to 0.16 ends just before $n_\mathrm{m}$. Its area is only 3 percent low. A rule that forbids it is strict, and not wrong.

With a ruler your areas will differ from ours by some percent. Your $C$ may differ by a third. That is the small cut again.

*The zeolite.* The product $n(1-x)$ goes 6.96, 7.08, 7.13, 7.15, 7.15, and from there down to 5.99. The top is near 0.035. The points on the left give $n_\mathrm{m} = 7.18$ mmol/g and 701 m²/g. The points on the right give a negative $C$ and an area near 580.

## It did not work? {#sec:bet-ten-not}

*All my areas are the same.* Then you chose ten windows that are nearly one. Take one that ends at 0.12.

*My cut is negative for the silica.* You have points after 0.35 in the window, or your ruler lies on the last points only.

*My area is a thousand times too large.* You multiplied millimoles by $N_\mathrm{A}$ as if they were moles. Use 97.6 m² for each millimole.

## Change one thing {#sec:bet-ten-change}

Leave out *one* point in the middle of the window 0.05 to 0.30 and fit again. Then leave out the first one instead. Which point has the most weight? Think of a plank on two feet, and of moving one of them.
