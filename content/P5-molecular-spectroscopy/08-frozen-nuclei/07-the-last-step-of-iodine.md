---
title: The Last Step of Iodine
---

**Not yet tested by a person.** The numbers of this lab come from a public table. A program did the sums, and no reader has done the lab for us yet.

## The question

How much energy breaks an iodine molecule? You will find it from nine numbers of a spectrum, a ruler and one subtraction. Nobody heats iodine: the vapour is harmful when somebody breathes it in, and the numbers are on the page.

::: lab lab:fcp-last-step-of-iodine (To the end of the ladder) {kind=data data=iodine-steps materials="none"}

You need squared paper, or a program that draws points, and a simple calculator. The work takes about 40 minutes. The table has nine bands of the row that begins in the lowest state. $v'$ is the number of shaking steps in the upper state. The spectrum was measured in 2004 [@saizlopez2004], and we read the tops of its bands from the open table [@kellerrudek2013]. The file `data/P5/iodine-steps` has all 33 bands.

| $v'$ | nm | cm⁻¹ | $v'$ | nm | cm⁻¹ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 18 | 564.9 | 17,702 | 38 | 521.1 | 19,190 |
| 22 | 553.5 | 18,067 | 42 | 515.9 | 19,384 |
| 26 | 543.6 | 18,396 | 46 | 511.5 | 19,550 |
| 30 | 534.9 | 18,695 | 50 | 507.9 | 19,689 |
| 34 | 527.4 | 18,961 | | | |

1. **Forecast.** The bands stop near 508 nm. Where will the ladder end? Write down a number in cm⁻¹ before you compute.
2. **The steps.** Take the difference of two neighbours in the table and divide it by four. This is the mean step between them. It belongs to the number in the middle: the first one to $v' = 20$.
3. Draw the eight steps against their numbers. Let the horizontal axis go from 0 to 80 and the vertical one from 0 to 140 cm⁻¹.
4. **The line.** Lay a straight line through the points and carry it on to the axis. Read the number where the step is zero.
5. **The rest.** The last measured level is $v' = 50$. Read the height of your line there. The triangle from 50 to the zero has the area: half of the height times the length. This is the energy that is still missing.
6. **The end.** Add it to the wavenumber of the last band.
7. **The bond.** At the end one of the two atoms is excited and keeps 7,603 cm⁻¹. Take it away, and multiply by 0.0119627 kJ/mol for each cm⁻¹.

:::

## Compare

Do your own work first. @fig:fcp-data-bands shows our drawing.

::: figure fig:fcp-data-bands {fig=p5-08-data-bands-of-iodine width=1}
The eight mean steps of the lab and the straight line through them. The small dots are the 32 single steps of the whole row. Measured [@saizlopez2004].
:::

| Number | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 |
| ------ | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Step, cm⁻¹ | 91.3 | 82.3 | 74.8 | 66.5 | 57.3 | 48.5 | 41.5 | 34.8 |

The best line goes down by 2.05 cm⁻¹ from one number to the next. It meets the axis at 64.4. At $v' = 50$ its height is 29.4 cm⁻¹, and the triangle has $\tfrac12 \times 14.4 \times 29.4 = 211$ cm⁻¹. So the end is at 19,900 cm⁻¹, or 502.5 nm. The bond needs $19{,}900 - 7{,}603 = 12{,}297$ cm⁻¹, which is 147 kJ/mol.

**What the numbers say.** The tables of heat give 148.8 kJ/mol [@janaf2026]. You are 1 percent away from them, with a spectrum and a ruler, and no molecule was broken to get the number. This is so good because the measured part is long. Only 211 of the 19,900 cm⁻¹ come from the straight line.

**What the numbers do not say.** They do not say that the line is right. The true ladder bends near its end and has more levels than yours. It ends 143 cm⁻¹ higher. A straight line is nearly always a guess that is too low or too high here, and only the next level could tell.

**If your numbers differ.** If your bond is near 238 kJ/mol, you have forgotten the excited atom. If your end is near 20,110 cm⁻¹, you have forgotten the one half of the triangle. If the points jump up and down, look at the differences again. An error of 10 cm⁻¹ in one band moves two points, one up and one down.

**Change one thing.** Use only the first three bands of the table. Where does the ladder end now? Ours ends at 19,740 cm⁻¹, and 1,340 of them are the triangle. Which of the two results would you trust more, and why?
