---
title: Nine Results and Two Controls
---

## One serum, nine numbers {#sec:qua-nine-question}

You have a pencil, squared paper and the report of NIST on a comparison of 2013. You touch no serum. The question is: *who measures badly, and who only has a method that leans?*

::: lab lab:qua-nine-laboratories (Nine laboratories) {kind=data data=rr38}

The table has the vitamin C in µmol/L for the two control samples and for the sample S38:4 [@duewer2014]. The controls hold 15.4 and 46.2.

| Laboratory | Low control | High control | S38:4 |
| --- | --- | --- | --- |
| MB | 13.9 | 45.4 | 57.0 |
| MC | 16.2 | 48.3 | 57.2 |
| MG | 15.1 | 46.6 | 57.8 |
| MH | 15.7 | 46.8 | 53.9 |
| MI | 14.6 | 58.8 | 73.3 |
| MJ | 23.8 | 53.4 | 62.2 |
| MN | 15.5 | 43.5 | 57.7 |
| NF | 15.3 | 43.7 | 53.6 |
| NM | 12.7 | 42.5 | 52.8 |

1. *Look.* Draw the nine results of S38:4 as points on one line. Mark the median. Compute the mean and the standard deviation, in µmol/L and in percent.
2. *Guess.* Look at the two controls. Which laboratory is shifted? Which one is tilted? Write the names down before you calculate.
3. *Calculate.* Find $a$ and $b$ of @eq:qua-shift-tilt for each laboratory.
4. *Mend.* Correct S38:4 for all nine. Compute the mean and the standard deviation again.
5. *Judge.* For how many laboratories did the correction bring the result closer to the median 57.2? For how many did it not?
6. *Stop.* The letter wanted the controls between 13.9 and 17.1 and between 41.5 and 50.7. Who should have stopped before the samples? How far do the others scatter, without any correction?

:::

## Compare {#sec:qua-nine-compare}

**Look.** The median is 57.2, the mean 58.4 and the standard deviation 6.3 µmol/L, or 10.8 percent.

**Guess.** MJ is shifted: both controls are too high, by 8.4 and by 7.2. MI is tilted: the low control is right and the high one is too high by 12.6.

**Calculate and mend.** These numbers come from the printed table. The report had more digits, so its values differ a little (@sec:qua-two-controls).

| Laboratory | $b$ | $a$ | Corrected |
| --- | --- | --- | --- |
| MB | 1.02 | −1.9 | 57.5 |
| MC | 1.04 | 0.2 | 54.7 |
| MG | 1.02 | −0.7 | 57.2 |
| MH | 1.01 | 0.2 | 53.2 |
| MI | 1.44 | −7.5 | 56.3 |
| MJ | 0.96 | 9.0 | 55.4 |
| MN | 0.91 | 1.5 | 61.8 |
| NF | 0.92 | 1.1 | 56.9 |
| NM | 0.97 | −2.2 | 56.8 |

The mean is 56.7 now, and the standard deviation 2.4 µmol/L, or 4.2 percent. (The report has 56.5, because it calculated with more digits than it prints.)

**Judge.** The correction helps five laboratories: MG, MI, MJ, NF and NM. It harms MC, MH, MB and MN. For MB the harm is a tenth of a unit. MI gains by far the most: it was 16.1 units away from the median, and now it is 0.9.

**Stop.** MI, MJ and NM. Without them, the six others have the mean 56.2 with a standard deviation of 1.9, or 3.4 percent. So the rule in the letter does as well as the correction, and it needs no formula.

One thing neither of the two can tell you: what was in the bottle. All nine could lean the same way, and then the median leans with them.

## Change one thing {#sec:qua-nine-change}

Do tasks 4 and 5 for another sample. S38:2 lies between the two controls. The nine found 21.7, 24.0, 23.5, 22.4, 26.2, 29.7, 23.3, 24.0 and 21.2, in the same order. Do you expect the correction to do better or worse here than for S38:4? Give your reason first.
