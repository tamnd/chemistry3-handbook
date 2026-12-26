---
title: The Line that Bends
---

Here are ten standards of a substance that glows. Your work is to find the place where the straight line ends. All you need is a pencil, a sheet of squared paper and something that computes.

**Write down a guess.** The first and the last of these standards differ by a factor of 50 in their concentration. By which factor do their glows differ: 50, more, or less?

::: lab lab:glw-line-that-bends (Where does the straight line end?) {kind=activity materials=none}

**Not yet tested by a person.** We computed the numbers and what should come out. You work only with numbers and paper: no lamp, no substance and no glass is needed.

This is a *model*. A computer has taken the rule of @eq:glw-full for a cell of 1 cm and has added a scatter of 0.4 %. The absorbance was "measured" for three of the ten.

| Standard | Concentration, mg/L | Glow | Absorbance |
| --: | --: | --: | --: |
| 1 | 0.2 | 19.8 | |
| 2 | 0.5 | 49.3 | |
| 3 | 1.0 | 98.4 | |
| 4 | 1.5 | 144.4 | |
| 5 | 2.0 | 192.4 | 0.033 |
| 6 | 3.0 | 280.8 | |
| 7 | 4.0 | 372.5 | |
| 8 | 5.0 | 455.3 | 0.083 |
| 9 | 7.0 | 617.2 | |
| 10 | 10.0 | 828.9 | 0.167 |

Table: Ten standards, a model. The blank gave zero.

1. **Draw the ten points.** Put the concentration on the flat axis and the glow on the upright one. Do you see a bend?
2. **Find the line of the small ones.** Add the glows of the standards 1 to 3 and divide by the sum of their concentrations. This is the slope of a line through zero.
3. **Compute what is missing.** For each standard: slope times concentration, minus the glow. Then divide by slope times concentration. Write it in percent into @fig:glw-lab-sheet.
4. **Find the limit.** Look for the place where more than 5 % is missing. Between which two standards does it lie?
5. **Ask the absorbance.** @eq:glw-short says that $1.15\,A$ is missing. Compute it for the three standards that have an absorbance.
6. **Now a sample.** Somebody has diluted a drink by 10 and reads a glow of 575. Which concentration does your line give? Which one do the standards 8 and 9 give, when you go straight from one to the other? How far should the drink be diluted in all?

:::

::: figure fig:glw-lab-sheet {fig=a3-05-lab-sheet-of-glow width=1}
The sheet for step 3. Your ten points go in here. The broken line is the limit of 5 %.
:::

## Work it out {#sec:glw-lab-line}

Finish your own work before you read on.

**The bend.** The glows differ by a factor of 42, and not 50. In the drawing one hardly sees it. The last point lies low, and the eye makes a peace with it.

**The slope.** $(19.8 + 49.3 + 98.4)/(0.2 + 0.5 + 1.0) = 167.5/1.7 = 98.5$ for one mg/L.

**What is missing,** in percent of the line:

| Concentration | 0.2 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 | 5.0 | 7.0 | 10.0 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| missing, % | −0.5 | −0.1 | 0.1 | 2.3 | 2.3 | 5.0 | 5.5 | 7.6 | 10.5 | 15.8 |

Table: What the ten standards lack against the line of the first three.

At first there is only scatter. From 1.5 mg/L on, all have the same sign, and it grows. The 5 % lie near 3 mg/L, at standard 6. *What is left shows in one row what the drawing hides.*

**The absorbance** foretells 3.8 %, 9.5 % and 19 %. That is more than you found, for two reasons. The formula has only the first term, and at 0.167 it says a little too much. And your line itself has bent: the standard of 1 mg/L already lacks 1.9 %, so your slope is about 1.5 % too small.

**The sample.** The line gives $575/98.5 = 5.8$ mg/L, so 58 in the drink. Between the standards 8 and 9 you find $5 + 2 \times (575 - 455.3)/(617.2 - 455.3) = 6.5$ mg/L, so 65 in the drink. The line was 10 % too low.

To come under 3 mg/L the drink needs a dilution by more than 22 in all. Take 25 or 30. The computer that made the numbers used 65. Diluted by 30 it would give a glow of 208, and the line says $208/98.5 \times 30 = 63$. That is better, and still 3 % too low. *A dilution makes the error small. It does not make it zero.*

## Change one thing {#sec:glw-lab-line-change}

Take the line through *all* ten points instead, with the origin in it. Now what is missing? You find that the small standards seem to have too much glow, and the large ones too little. Which of the two pictures would you show to somebody who wants to know where the line ends?
