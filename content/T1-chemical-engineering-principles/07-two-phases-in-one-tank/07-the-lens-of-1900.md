---
title: The lens of 1900
---

Until now the lens was a computed one. Here you draw one from measurements, and you find out how much a small error in the pressure can do.

**Not yet tested by a person.** We have done the sums, but no reader has gone through the page for us yet.

## Two liquids that are almost twins {#sec:fls-data-lens}

**The question.** Does the straight line also give the *vapour*? And if the pressures fit to a percent, do you know the split to a percent, too? Your guess: ______

::: lab lab:fls-lens-of-1900 (Draw a lens from a table) {kind=data data=zawidzki-1900}

You read, draw and calculate. It takes about 60 minutes. Nobody repeats these measurements at home, because both pairs of liquids are harmful.

In 1900 Jan von Zawidzki kept a liquid mixture at a fixed temperature and measured the pressure at which it boiled. He let a little of the vapour turn into liquid and found its mixture from the way it bends light [@zawidzki1900]. These are eleven rows of nineteen for dibromopropane (A) and dibromoethane (B) at 85.05 °C. The whole table is in the data of this book, under the name `zawidzki-1900`, as `table-30`.

| $x_\mathrm{A}$, percent | $y_\mathrm{A}$, percent | $p$, mmHg |
| ---: | ---: | ---: |
| 0 | | 172.6 |
| 14.75 | 12.09 | 165.0 |
| 22.21 | 18.22 | 161.6 |
| 29.16 | 23.50 | 158.7 |
| 41.80 | 34.51 | 153.4 |
| 52.63 | 45.28 | 149.6 |
| 62.03 | 55.35 | 143.3 |
| 72.03 | 65.86 | 140.5 |
| 80.05 | 74.94 | 136.8 |
| 91.48 | 89.50 | 130.9 |
| 100 | | 127.2 |

**Part 1. Draw it.**

1. Take the pressure upward, from 125 to 175 mmHg, and the share of A to the right. Draw one point for the liquid and one for the vapour of each row.
2. Which liquid leaves more easily, A or B? On which side of the liquid points do the vapour points lie?

**Part 2. Test the line.**

3. Compute the pressure of the straight line for the row with 52.63 percent. How far is the measured one from it?
4. Compute $y_\mathrm{A}$ for the same row from @eq:fls-k-line, and compare it with the measured share.

**Part 3. Split a feed.**

5. A feed with 50 percent of A comes into a tank with 85.05 °C and 149.6 mmHg. Use the row of the *table* for the two layers. Which share of the feed is vapour?
6. Do it again with the two layers that the *line* gives for 149.6 mmHg.
7. The author gives 0.2 mmHg as the error of one pressure. Do number 6 once more for 149.2 and for 150.0 mmHg. What do you notice?

:::

::: figure fig:fls-data-lens-of-1900 {fig=t1-07-data-lens-of-1900 width=1}
The drawing of Part 1. Full circles are the liquid, open circles the vapour. The lines are the straight line and the curve that follows from it. Cover this picture until yours is done.
:::

## What we found {#sec:fls-data-answers}

*Part 1.* B leaves more easily, because its pure pressure is higher. The vapour has less of A than the liquid, so its points lie to the left. It is the lens of the third section, turned round, and thin.

*Part 2.* The line has $0.5263 \times 127.2 + 0.4737 \times 172.6 = 148.7$ mmHg, and 149.6 was measured: 0.9 mmHg, or 0.6 percent. For the vapour we find $0.5263 \times 127.2/148.7 = 45.0$ percent, and 45.3 was measured. So the line gives the vapour, too.

*Part 3.* From the table: $(0.500 - 0.526)/(0.453 - 0.526) = 0.36$. From the line: the liquid has 50.7 percent and the vapour 43.1, so the share is 0.09. One says a third is vapour, and the other says almost nothing is.

*Number 7.* At 149.2 mmHg the line gives 0.20. At 150.0 mmHg it gives a number below zero, and this means that the first bubble has not come yet. Less than one mmHg decides between "no vapour" and "a fifth".

Why is the split so nervous, when the shares are so calm? The lens is thin. From the first bubble to the last drop there are only 3.4 mmHg for this feed. In this short stretch the vapour has to go from nothing to everything. For propane and butane it was almost 2 bar.

> **Alike molecules are easy to compute and hard to part.** The line is good for them, and for the same reason the two layers are almost the same. In a real tank with such a feed nobody sets the pressure and hopes for the split. One sets the heat that comes in, and lets the pressure settle.

## The other pair {#sec:fls-other-pair}

And if somebody uses the straight line for a pair that is *not* alike? Take carbon disulfide and acetone, 35 percent to 65, in a tank at 35.17 °C and 505 mmHg. The pure pressures are 512.3 and 343.8 mmHg.

*The line says* that the first bubble comes at 403 mmHg. At 505 mmHg the pressure is far above it, so all is liquid.

*The table of 1900 says* that at 505.2 mmHg a liquid with 12.1 percent stands under a vapour with 37.9. So the share of the vapour is $(0.350 - 0.121)/(0.379 - 0.121) = 0.89$. Almost all is vapour.

The same tank, the same feed, and one of the two is wrong from top to bottom. No sum has a mistake in it. The *line* was the mistake, and only the measurement knows it. This is why the last two keys of @fig:fls-locks-of-the-split come from experiments.
