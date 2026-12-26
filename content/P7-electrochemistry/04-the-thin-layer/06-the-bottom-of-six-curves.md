---
title: The bottom of six curves
---

**A lab on paper.** You need the table below and a spreadsheet or a calculator with roots. The numbers come from open data [@ojha2022data]. We took them out of the files of the authors with a program. No person has compared them with the files yet.

## The question

You have the current of a platinum crystal in six solutions. Where has the metal no charge? How does the capacitance at this place grow with the salt? And what does a theory lose when you know the area of the electrode only roughly?

::: lab lab:lay-dip-on-platinum (Where is the metal without charge?) {kind=data data=P7/platinum-dip materials=none}

The table has half of the difference between the current on the way up and on the way down, in nA. The speed is 10 mV/s. The face has 0.08 cm². All solutions have 0.1 mmol/L of perchloric acid. The first line says how much sodium perchlorate was added. The voltage is against the hydrogen electrode in the same acid.

| $E$, V | 0 | 0.1 mmol/L | 0.3 mmol/L | 0.5 mmol/L | 1 mmol/L | 5 mmol/L |
| --- | --- | --- | --- | --- | --- | --- |
| 0.46 | 71 | 75 | 87 | 90 | 88 | 82 |
| 0.48 | 60 | 65 | 79 | 88 | 90 | 93 |
| 0.50 | 52 | 56 | 70 | 83 | 90 | 103 |
| 0.52 | 45 | 50 | 64 | 78 | 90 | 109 |
| 0.53 | 43 | 48 | 63 | 77 | 90 | 111 |
| 0.54 | 42 | 49 | 64 | 78 | 91 | 112 |
| 0.56 | 45 | 55 | 67 | 81 | 94 | 109 |
| 0.58 | 54 | 65 | 73 | 82 | 92 | 108 |
| 0.60 | 71 | 86 | 92 | 90 | 96 | 121 |

**Your work.**

1. Draw the first, the third and the last column against $E$ in one graph.
2. Find the lowest place of each column, if it has one. In which columns do you see a dip?
3. Turn the row at 0.53 V into µF/cm². Show with units that 1 nA is 1.25 µF/cm² here.
4. Compute $\lambda_\mathrm{D} = \qty{0.304}{nm}/\sqrt{I_m}$ for each solution. Do not forget the acid. Then compute the capacitance of the cloud, $69.4/\lambda_\mathrm{D}$ in µF/cm² with $\lambda_\mathrm{D}$ in nm.
5. Draw $1/C_\mathrm{d}$ against $1/C_\text{cloud}$. Put a straight line through the points with a ruler, and find its slope.
6. Draw the line of the theory into the same graph, with $C_\text{hard} = 20\ \text{µF/cm}^2$.
7. Say that somebody measured the area wrongly, and it is 0.8 cm². Which of your results change?

:::

Do your own work first. The rest of the page has our results.

## Compare

::: figure fig:lay-data-six-curves {fig=p7-04-data-six-curves width=1}
The six columns as the files have them, on the way up and on the way down. The gap between the two ways is twice the filling current. Data: Ojha, Doblhoff-Dier and Koper, CC BY 4.0. We took one value for every 5 mV.
:::

**The place.** The first column is lowest at 0.54 V, and the next three at 0.53. The table has steps of 10 or 20 mV, so all of these are the same place within the reading. In the column with 1 mmol/L four values are equal, and there is no dip to speak of. In the last column the lowest value stands at the edge, and that is the foot of a hump and not a dip.

**The size.** You get 54, 60, 79, 96, 112 and 139 µF/cm². These are the numbers of the table in @sec:lay-and-the-size. In the first two places they differ by one, because here you begin with rounded currents.

**The slope.** The points give 0.03. With a ruler you may find 0.025 or 0.04. The line of the theory has the slope one. Its six points lie between 0.11 and 0.49. So they are far above your paper, unless you make the vertical axis thirty times longer.

**The height at the left end.** The line meets the left edge at 0.005. In the theory this is one over the capacitance of the hard layer, and that would be 200 µF/cm². It is the number for water that turns freely (@sec:lay-hard-layer). Do not be glad too soon. A line whose slope is wrong by a factor of thirty has no right to a meaning at its end.

**The wrong area.** With 0.8 cm² all six values are ten times smaller, and the first is 5.4. The slope is ten times larger, 0.33. The place of the dip stays. No area gives you a slope of one *and* a sensible hard layer: a slope of one needs 2.4 cm², and then the hard layer has 6.4 µF/cm².

**What a second way of counting says.** Plot the logarithm of $C_\mathrm{d}$ against the logarithm of the concentration. The cloud asks for the slope one half. The points give 0.26. This plot does not need the area at all. So a wrong area cannot be the whole story.

## If your numbers are strange

| What you see | What it probably is |
| --- | --- |
| all your values are 1000 times too large | nA and µA mixed up |
| the cloud in the acid without salt is infinite | you left out the ions of the acid |
| your slope is 30 and not 0.03 | the axes are swapped |
| the capacitance of the cloud falls with salt | you multiplied with $\lambda_\mathrm{D}$ and did not divide |

## Change one thing

- Take the row at 0.46 V. There the values hardly change with the salt. Which reaction would you suspect?
- The data set in the folder of this book also has the curves with lithium and with caesium. Do the same plot for them. The authors say that the slope does not depend on the salt. Do you find that, too?
- Take only the first three points. How much does the slope change? What does this tell you about the last digit?
