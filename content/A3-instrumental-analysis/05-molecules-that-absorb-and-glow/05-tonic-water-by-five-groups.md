---
title: Tonic Water by Five Groups
---

How much quinine is in tonic water? Five groups of two or three students asked this, one group a week [@harcher2025]. They had two drinks. We call them A and B, for the names of the makers do not matter here. All five groups used the same instrument, the same recipe and the same two drinks. Did all get the same number?

## Twenty-five times thinner {#sec:glw-tonic}

You know why the drink cannot go into the cell as it is (@ex:glw-too-much). The groups made it 25 times thinner, with dilute sulfuric acid (@fig:glw-twenty-five).

::: figure fig:glw-twenty-five {fig=a3-05-twenty-five-times width=1}
From the bottle to the cell. One part of the drink becomes 25 parts. The strip under each vessel shows how much of the light is left along the way through a cell of 1 cm, computed.
:::

::: example ex:glw-twenty-five (Is 25 enough?)
A drink with 65 mg/L is made 25 times thinner. What is its absorbance in a cell of 1 cm? By how much does its glow fall short of the straight line?

*Think.* All is proportional: the concentration falls by 25, and so does the absorbance.

*Work.* $65/25 = 2.6$ mg/L. The absorbance is $1.08/25 = 0.043$. The cell takes $1 - 10^{-0.043} = 9.5$ % of the light. The line would say $2.303 \times 0.0433 = 9.97$ %. So the glow falls short by 4.8 %.

*Look back.* That is near the 5 % at which we wanted to stop. A dilution by 100 would leave 1.2 %. But the glow would be weaker too. A dilution is a deal: you pay with signal, and you buy straightness.
:::

The acid does two more things. Each cup has the same acid, so each quinine molecule is in the same state. And whatever else is in the drink, sugar, dye or chloride, is 25 times thinner as well. *A dilution weakens each partner with it.*

## A line that is not one {#sec:glw-bent-line}

::: experiment xp:glw-five-lines (Five lines of standards)
Does the glow of a little quinine grow with its concentration? Each of the five groups made five standards, from 0.2 to 5.0 mg/L, and read their glow at 450 nm with 350 nm going in [@harcher2025]. They laid a straight line through the points. All lines looked good, with $R^2$ above 0.99, as @law:glw-little says. But at the higher end they saw "a slight deviation".
:::

The groups thought of errors in making the standards, or of the instrument.

There is a third suspect, and you know it. *This is our own conclusion and not one of the paper.* A standard of 5 mg/L has an absorbance of 0.083. By @eq:glw-full its glow falls short by 9 %, even when nobody makes a mistake. @fig:glw-standards shows six standards that a computer has made without any error.

::: figure fig:glw-standards {fig=a3-05-curve-of-standards width=1}
Six standards without any error, computed for a cell of 1 cm that the detector sees as a whole. A model. Top: the points and the best straight line. Bottom: what is left when you take the line away. The arch shows the bend.
:::

The line has $R^2 = 0.9992$, and it is wrong. You know this trap from F3 (@sec:fit-perfect-line). Look at what is left: minus, plus, plus, plus, plus, minus. Points with chance errors do not stand in an arch (@sec:cal-shape-and-cause).

How bad is it? For a sample of 2.6 mg/L the line says 2.66, which is 2 % too much. That hardly hurts. For a sample of 0.1 mg/L it says 0.045, not even half. A bent line does the most harm at its small end, where nobody looks at the picture.

There are three ways out:

1. **Stop earlier.** Up to 1 mg/L the line falls short by less than 2 %, and a sample that is too strong is diluted once more.
2. **Fit the bend.** The curve $F = b_0 + b_1 c + b_2 c^2$ fits our six points within 0.02 % of the top one. It needs more standards, and it holds only between them.
3. **Compute it.** Measure the absorbance too, and correct the glow with @eq:glw-full. This is right only when the detector sees the whole cell.

The first is the best habit. It costs a pipette more.

## The way with known additions {#sec:glw-additions}

A partner that puts the glow out would not show in the standards, for they are made with clean acid. So the paper also used known additions, for drink A. Three or more cups have the same amount of drink and more and more quinine. The line is read backwards to the axis (@law:cal-additions-meet-the-axis).

::: figure fig:glw-additions {fig=a3-05-known-additions width=1}
Known additions to a drink that was made 25 times thinner. A model with simulated scatter, made so that the end agrees with the paper: 57 mg/L with an uncertainty of 26. The shaded field is where the line may meet the axis.
:::

They found 57 ± 26 mg/L. The curve had given 65 ± 4. Does this mean that a partner was at work? *It does not say so.* The two values lie 8 apart, and the uncertainty is 26. The second way has asked a good question and got an answer in a whisper. The reason is in @fig:glw-additions. The crossing lies outside of all points. A line that wobbles a little inside wobbles a lot outside. So known additions need several cups, repeats, and additions that are about as large as the sample or twice as large.

## Five numbers for one drink {#sec:glw-groups}

Here is what the five groups found with their curves, in mg/L, for the drink as it is in the bottle:

| Group | 1 | 2 | 3 | 4 | 5 | Mean | Standard deviation |
| --- | --: | --: | --: | --: | --: | --: | --: |
| A | 61.8 | 60.2 | 64.7 | 68.8 | 67.6 | 64.6 | 3.7 |
| B | 60.5 | 65.5 | 63.2 | 66.1 | 67.2 | 64.5 | 2.7 |

Table: Quinine in two drinks, by five groups [@harcher2025].

::: figure fig:glw-groups {fig=a3-05-five-groups-two-drinks width=1}
The ten results. The short lines are the means. The bars show how much one group's repeated readings of the glow scattered. The groups differ by much more.
:::

Each group read its glow more than once. These readings agree to about 1 % (@fig:glw-groups). But from group to group the results scatter by 4 to 6 %. *So the light is not to blame.* Repeating the reading a hundred times would have helped nobody. What differs between the groups is what each group did once: its standards, its dilution, its week.

Can we see it? Divide each reading by its concentration. This gives the glow for one mg/L, the slope of the group's own line:

| Group | 1 | 2 | 3 | 4 | 5 |
| --- | --: | --: | --: | --: | --: |
| from drink A | 37.5 | 36.3 | 36.3 | 34.6 | 35.1 |
| from drink B | 37.5 | 36.2 | 36.3 | 34.7 | 35.1 |

Table: Reading for one mg/L, computed from the table of the paper.

Both drinks give the same slope in the same week, as they must. From week to week the slope changes, by up to 8 %. A lamp grows older, somebody sets a slit, a standard comes out a little strong. If group 4 had saved time and used the line of group 1, all its results would be 8 % too low. *A glow has no scale of its own, so each day makes its own ruler.*

And which drink has more quinine? The means say 64.6 and 64.5. Do not answer yet. It is the question of the lab in @sec:glw-lab-groups.

::: check chk:glw-stop
1. @fig:glw-check-stop shows what is left after a line was laid through eight standards. How far may this line go?
2. A group finds 2.9 mg/L in the cell, after a dilution by 25. How much is in the bottle?
3. Somebody has a good instrument and wants a better result. Should he read each cup ten times, or make the dilution three times?
:::

::: figure fig:glw-check-stop {fig=a3-05-check-where-to-stop width=0.9}
For the first question. A model: the line was laid through the first four points.
:::
