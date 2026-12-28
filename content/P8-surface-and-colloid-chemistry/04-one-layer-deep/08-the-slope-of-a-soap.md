---
title: The slope of a soap
---

**A lab on paper.** You need the table below, or the file `data/E1/sds-cmc`, and a calculator or a spreadsheet. The values are from a table of a national institute, which has judged and collected the measurements of others [@mukerjee1971].

## The question {#sec:lyr-which-window}

How much room does one molecule of sodium dodecyl sulfate have at the surface of water? @ex:lyr-gibbs gives 0.49 nm². But somebody had to choose the points for the line. **How much does the result depend on this choice?**

Write down a guess first. If two people choose their points on their own, their areas will differ by about ______ percent.

::: lab lab:lyr-slope-of-sds (The slope of a soap) {kind=data data=E1/sds-cmc materials=none}

| $c$, mmol/L | $\gamma$, mN/m | $c$, mmol/L | $\gamma$, mN/m | $c$, mmol/L | $\gamma$, mN/m |
| -------- | -------- | -------- | -------- | -------- | -------- |
| 4.91 | 48.8 | 7.50 | 41.5 | 9.85 | 39.6 |
| 4.91 | 48.7 | 7.77 | 40.8 | 11.6 | 39.3 |
| 5.74 | 46.2 | 8.08 | 40.3 | 14.1 | 39.0 |
| 6.37 | 44.4 | 8.40 | 40.0 | 18.1 | 38.9 |
| 7.05 | 42.9 | 8.63 | 40.0 | 27.3 | 38.4 |
| 7.22 | 42.3 | 9.01 | 39.8 | 48.1 | 37.5 |
| 7.42 | 41.7 | | | 75.8 | 36.8 |

Table: Tension of sodium dodecyl sulfate in water at 25 °C [@mukerjee1971]. These are 20 of the 30 values. The other ten lie between 12 and 41 mmol/L.

**Your work.**

1. Plot $\gamma$ against $\ln c$. Mark the points that you would use for a straight line, and write down why you stop where you stop.
2. Find the slope, first with a ruler and then with a line of least squares.
3. Compute the surface excess and the area for each molecule with @eq:lyr-gibbs and $m=2$.
4. Add the next point beyond your window, then the next three, and then all up to 10 mmol/L. How does the area change?
5. Now take only the points above 8.3 mmol/L. Which area comes out? Can it be true?
6. Give your area with an error. Say what the error holds and what it leaves out.
7. Draw your line to the left until it meets 72 mN/m, the tension of clean water. At which concentration does this happen? What must the true curve do before that?

:::

Do your own work first. The rest of the page has our results.

## Compare {#sec:lyr-compare-the-slope}

| Window, mmol/L | Points | Slope, mN/m | Area with $m=2$, nm² |
| ---------------- | -------- | ---------------- | ---------------- |
| below 6.5 | 4 | −16.6 ± 0.3 | 0.50 |
| below 7.6 | 8 | −16.9 ± 0.3 | 0.49 |
| below 8.1 | 10 | −17.1 ± 0.2 | 0.48 |
| below 8.5 | 11 | −16.8 ± 0.3 | 0.49 |
| 6 to 7.6 | 5 | −17.7 ± 1.2 | 0.46 |
| below 10 | 14 | −14.8 ± 0.8 | 0.56 |
| above 8.3 | 20 | −1.3 ± 0.04 | 6.2 |

Table: Our lines through all 30 values. The error is the standard error of the slope.

**The window hardly matters, as long as it ends at the kink.** From 6.5 to 8.5 mmol/L as the upper end, the area stays between 0.48 and 0.50. With three points more it jumps to 0.56. Look at the points around that line: they lie off it by up to 1.6 mN/m, while they lie within 0.3 of the good line. *A plot of what is left over shows a wrong window better than $R^2$ does.*

**The window above the kink gives nonsense.** An area of 6 nm² for each molecule would be a flat gas with a film pressure of 0.7 mN/m. The measured film pressure there is 32. So @eq:lyr-gibbs cannot be used in this way there. It asks for the concentration of the single molecules, and above the kink new soap goes somewhere else. Chapter 8 tells where (@sec:mcl-below).

**The error.** The eight points give 0.49 nm² with a standard error of 0.01. The choice of the window adds about 0.02. Our answer is $0.49\pm0.02\ \text{nm}^2$. This leaves out what is wrong with the formula itself. Ions in water feel each other, and so $\ln c$ is not quite what the chemical potential follows. With the usual correction for a dilute salt, the same eight points give 0.47 nm². The factor 2 is a much larger decision: without it the result is half as large.

**To the left.** The line meets 72 mN/m at 1.2 mmol/L. Below that it would say that soap water pulls harder than water. So the true curve must bend and come in flat from above. It gets less steep there, and this means a smaller crowd. The surface is not full any more. The table has no value below 4.9 mmol/L, and so it does not show the bend.

## If your numbers are strange

| What you see | What it may be |
| ------------------------------ | ---------------------------------------- |
| an area of 0.21 nm² | you took the slope for one decade, −38.9 mN/m, and not for $\ln c$ |
| an area of 0.24 nm² | the factor 2 is missing |
| an area of 490 or 0.00049 nm² | mN/m has not become N/m |
| the points lie on a curve and not on a line | the axis is $c$ and not $\ln c$ |

## Change one thing

A friend has measured only two solutions, the first one with 4.91 and 48.75, the second one with 7.50 and 41.5. Which area does he find? (You should get 0.48 nm².) So two points were enough. Why would you still not trust them?
