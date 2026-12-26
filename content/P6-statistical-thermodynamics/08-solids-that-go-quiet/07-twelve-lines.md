---
title: Twelve lines of 1907
---

Now you do what the author did. All the work is with numbers, and nothing gets hot or cold.

::: lab lab:qui-webers-diamond (Twelve lines about diamond) {kind=data data=P6/diamond-weber-1907}

You need squared paper, a pencil and a calculator. The heats were *measured* by Weber. We turned the calories of the page into joules [@einstein1907]. The last column is the printed one, without a change.

| $T$ in K | $C$ in J/(K mol) | $T/\theta$, as printed | $T$ in K | $C$ in J/(K mol) | $T/\theta$, as printed |
| -----: | -----: | -----: | -----: | -----: | -----: |
| 222.4 | 3.19 | 0.1679 | 413.0 | 11.13 | 0.3117 |
| 262.4 | 4.79 | 0.1980 | 479.2 | 13.72 | 0.3615 |
| 283.7 | 5.67 | 0.2141 | 520.0 | 15.19 | 0.3924 |
| 306.4 | 6.62 | 0.2312 | 879.7 | 22.13 | 9.6638 |
| 331.3 | 7.69 | 0.2500 | 1079.7 | 22.54 | 0.8147 |
| 358.5 | 8.86 | 0.2705 | 1258.0 | 23.04 | 0.9493 |

1. *Find the misprint.* Divide each temperature by the last number of its line. Eleven lines agree. What should stand in the twelfth one?
2. *Draw.* Mark the twelve heats on squared paper, from 0 to 1300 K and from 0 to 26 J/(K mol).
3. *Three curves.* Compute the heats for steps of 900, 1300 and 1800 K at 200, 400, 600, 900 and 1200 K with the table of @sec:qui-all-tones or with @eq:qui-einstein. Draw the three curves. Which one is best? Guess a better number by eye.
4. *A colour.* Turn your number into a wavelength: $\lambda = 14{,}388/\theta_\mathrm{E}$ in µm, with $\theta_\mathrm{E}$ in K.
5. *Each point by itself.* Ask each point for its own step. Take the first, the fifth, the ninth and the tenth line. Divide $C$ by 24.94, look for this number in the row "one step" of the table, and read $T/\theta$ between two columns.
6. Do the same with the row "all tones" for the first, the third and the fifth line.

:::

Finish your own work before you read on. @fig:qui-two-models has the points and the curves.

## What a program found {#sec:qui-data-found}

No person has tried this lab. A program did the steps with the exact curves, so your numbers from the table will differ a little.

**The misprint.** The quotient is 1325 K in eleven lines, and 91 K in the line of 879.7 K. With 1325 K the last number would be 0.6638. Somebody set a 9 for a 0. The page is more than a hundred years old, and a reader with a pencil can still correct it. The data set keeps the 9, because it must show what is printed.

**The number.** The curve with 1300 K is the best of the three. The best step of all is 1296 K, and it means 11.1 µm.

**Each point by itself.**

| $T$ in K | one step says $\theta_\mathrm{E}$ | all tones say $\theta_\mathrm{D}$ |
| -----: | -----: | -----: |
| 222.4 | 1215 | 1834 |
| 262.4 | 1261 | 1831 |
| 283.7 | 1283 | 1836 |
| 306.4 | 1302 | 1839 |
| 331.3 | 1317 | 1838 |
| 358.5 | 1328 | 1833 |
| 413.0 | 1336 | 1815 |
| 479.2 | 1321 | 1769 |
| 520.0 | 1300 | 1729 |
| 879.7 | 1060 | 1378 |
| 1079.7 | 1197 | 1554 |
| 1258.0 | 1232 | 1598 |

Table: The number that each single heat asks for, in K.

Look at the first six lines. For one step the number climbs from 1215 to 1328 K. If the model were true, it would stay. For all tones it stays between 1831 and 1839 K. So the points of Weber *did* know which model is better, five years before anybody wrote it down. It was hidden, because everybody looks at the hot points too.

Now the hot lines. There both numbers fall down. Is the model wrong at 880 K? Look at the curve first. It is flat there. If you change this heat by 5 %, the number for one step moves by 210 K. At 222 K the same 5 % move it by 18 K. *A point on a flat curve has no say about the step.* So trust the cold lines for the number, and the hot ones only for the limit $3R$.

::: check chk:qui-hot-points
Somebody measures the heat of diamond at 1500 K within 1 % and wants to improve $\theta_\mathrm{D}$. What do you tell him? Where should he measure?
:::
