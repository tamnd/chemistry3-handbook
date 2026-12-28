---
title: Your Turn as Number 62
---

**Not yet tested by a person.** A program did the fits. Nobody has done this lab with a pencil and a clock.

Sixty-one laboratories got a file. Here it is. *You are number 62.*

::: lab lab:bet-your-turn-as-number-62 (Your turn as number 62) {kind=data data=P8/betsi-isotherms materials=none}

The solid is MCM-41, a silica with pores that are all alike. The table has 20 of the points of the study, nitrogen at 77 K [@osterrieth2022].

| $x$ | $n$, mmol/g | $y$, g/mmol | $x$ | $n$, mmol/g | $y$, g/mmol |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.0098 | 6.33 | 0.0016 | 0.1917 | 11.70 | 0.0203 |
| 0.0130 | 6.57 | 0.0020 | 0.2226 | 12.26 | 0.0234 |
| 0.0170 | 6.87 | 0.0025 | 0.2529 | 12.84 | 0.0264 |
| 0.0300 | 7.71 | 0.0040 | 0.2840 | 13.54 | 0.0293 |
| 0.0397 | 8.20 | 0.0050 | 0.3051 | 14.29 | 0.0307 |
| 0.0560 | 8.79 | 0.0067 | 0.3160 | 14.90 | 0.0310 |
| 0.0713 | 9.23 | 0.0083 | 0.3339 | 17.52 | 0.0286 |
| 0.1049 | 10.04 | 0.0117 | 0.3440 | 18.77 | 0.0279 |
| 0.1297 | 10.56 | 0.0141 | 0.3730 | 20.47 | 0.0291 |
| 0.1600 | 11.13 | 0.0171 | 0.4276 | 22.03 | 0.0339 |

1. Draw $n$ against $x$ and look at the curve. Where is the knee? Which part would you leave out before you know any rule?
2. Choose your window. Write it down with one sentence of reason.
3. Compute the slope, the cut, $n_\mathrm{m}$, $C$ and the area.
4. Test the four rules.
5. Write your result as @sec:bet-write-it-down asks for, in one line with six companions.
6. *Only now* ask others for theirs. If nobody is there to ask, do it again tomorrow with another window that also keeps the rules.
7. How large is the distance between the highest and the lowest result? Divide it by the mean.
:::

::: figure fig:bet-lab-jump {fig=p8-06-lab-mcm41 width=1}
Look at this picture after step 2. The curve of MCM-41 with its jump.
:::

## What you should find {#sec:bet-lab62-found}

Cover this part until your line is written.

| Window | Points | $C$ | $R^2$ | Area, m²/g | Rules |
| :--- | ---: | ---: | ---: | ---: | :--- |
| 0.05 to 0.20 | 6 | 83 | 0.9999 | 969 | all kept |
| 0.05 to 0.30 | 9 | 80 | 0.9999 | 972 | all kept |
| 0.03 to 0.15 | 5 | 93 | 0.9999 | 959 | all kept |
| 0.01 to 0.05 | 5 | 195 | 0.9988 | 857 | breaks rule 3 |
| 0.05 to 0.35 | 13 | 26 | 0.95 | 1119 | all kept |

*Most windows agree.* Those that end before the jump and start near 0.05 give 960 to 975 m²/g. The mean of the 61 laboratories is 994, and the program of the study gives 1001 [@osterrieth2022]. If your number is between 940 and 1010, you are in good company.

*Now the last line.* The window from 0.05 to 0.35 runs over the jump. All pores have the same width, so near $x = 0.33$ they fill at almost the same pressure. The gas that goes in there makes no layer. It fills a room. Yet this window keeps all four rules, because $n(1-x)$ grows faster than ever. The area is 15 percent higher than for the window that ends at 0.30.

Who would stop it? The line does. $R^2$ falls to 0.95, and in the drawing the points lie on a hook. A person sees it at once. The four rules do not look at the picture.

*So the order of work is this:* look at the curve, say what happens in each part, choose the window for a reason, and only then compute.

*And the spread of 1186?* We do not know which windows the laboratories took. The study gives the results, and it does not say how each one came about in the file that we used. A window over the jump can explain a result that is too high by a sixth. It cannot explain a factor of two.

## It did not work? {#sec:bet-lab62-not}

*My points make a hook at the right end.* That is the jump. End the window at 0.30.

*I got 940.* A ruler can do that. Read your cut again. It is about 0.0012 g/mmol, and one square on the paper may be more than that.

## Change one thing {#sec:bet-lab62-change}

Give the table to a friend and say only "compute the BET area". Do not tell about the rules. Then do the same with another friend, and tell about them. Two people are no study. But you can see for yourself which question each of them asks you first.
