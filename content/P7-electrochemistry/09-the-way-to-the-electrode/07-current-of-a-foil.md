---
title: The current of a foil
---

**A data lab.** You need the table below and a calculator, or the file and a spreadsheet. The liquid of this measurement is a strong base, and hydrogen comes out of the metal. Read about it and compute with it; do not build it.

## The question

@sec:way-power looked at one foil and one direction. Would you have found the same without the book? And what does a foil do that is only half as thick?

::: lab lab:way-when-the-law-comes-late (When the law comes late) {kind=data data=P7/palladium-step materials=none}

Two foils of palladium were filled with hydrogen, and then the voltage jumped so far that it came out again. Here is the size of the current in milliamperes [@guardi2025].

| time, s | 55 µm, out | 55 µm, in |
| --- | --- | --- |
| 0.5 | | 2.20 |
| 0.6 | 8.79 | |
| 1.0 | 7.39 | |
| 1.1 | | 1.79 |
| 2.0 | 5.45 | |
| 2.1 | | 1.51 |
| 5.0 | 3.54 | |
| 5.1 | | 1.19 |
| 10 | 2.57 | 0.975 |
| 20 | 1.84 | 0.787 |
| 50 | 0.907 | 0.581 |
| 100 | 0.351 | 0.446 |
| 200 | 0.101 | 0.329 |
| 500 | 0.0166 | 0.214 |

And the thinner foil, 25 µm, on the way out:

| time, s | 0.6 | 1 | 2 | 5 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| current, mA | 5.28 | 4.54 | 3.64 | 2.59 | 1.72 | 0.865 | 0.211 | 0.0461 |

**Your work.**

1. **Predict.** The thin foil has 25/55 of the thickness. When will its back side be felt, compared with the thick one: 2.2 times earlier, or 4.8 times?
2. Draw all three rows on paper with powers of ten on both axes. Draw a line with the slope −0.5 beside them.
3. Compute the power of the time (@eq:way-power) for each pair of neighbours in each row.
4. In which range is the power between −0.45 and −0.55? How many times longer is the end of this range than its start?
5. Compute $I\sqrt t$ for the thick foil on the way out. From its flat part and $Q = \qty{166}{mC}$ find $D$ as in @ex:way-foil-of-55.
6. Between which times does the power pass through −1, for the thick foil and for the thin one? Compare with your prediction.
7. Look at the row "in". A friend says: "At the end it is −0.47, so the walk decides at last." Answer him with a number.

:::

Do your own work first. The rest of the page has our results.

## Compare

**The powers.**

| from | 0.6 | 1 | 2 | 5 | 10 | 20 | 50 | 100 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| to | 1 | 2 | 5 | 10 | 20 | 50 | 100 | 200 | 500 |
| 55 µm, out | −0.34 | −0.44 | −0.47 | −0.46 | −0.48 | −0.77 | −1.38 | −1.80 | −1.96 |
| 25 µm, out | −0.30 | −0.32 | −0.37 | −0.59 | −0.99 | −1.53 | −2.20 | | |
| 55 µm, in | −0.26 | −0.26 | −0.27 | −0.29 | −0.31 | −0.33 | −0.38 | −0.44 | −0.47 |

The first two times of the row "in" are 0.5 and 1.1 s. Your numbers can differ by 0.01 or 0.02, since the table is rounded.

**The range of the root.** For the thick foil it goes from 2 to 20 s, one factor of ten. This is about the least that one should ask for. The thin foil has *no* such range. Its start is not over when its end begins.

**The coefficient.** $I\sqrt t$ is 6.8, 7.4, 7.7, 7.9, 8.1 and 8.2 up to 20 s, and then 6.4. With 8.1 we get $D = \qty{2.3e-11}{m^2/s}$. With 7.7 it would be 2.0. So the choice of the range is worth more than ten percent, and all digits after the first are weak.

**Thin and thick.** The power passes −1 at about 43 s in the thick foil and at about 14 s in the thin one. This is a factor of 3. A pure walk goes with the square of the thickness and wants 4.8. A surface that hands out the atoms at a steady ease wants only 2.2: half the store is empty in half the time. The foils lie between the two. This is consistent with a walk that has a second wait at its door. It does not prove it, because the two foils were not filled to the same degree.

**The way in.** $L^2/D$ is about 130 s for the thick foil. A walk into it would have ended by 200 s, and its current would fall much faster than any root. The friend has the right slope at the wrong time (@rem:way-right-slope).

## How sure can we be?

- The file has a row each 0.2 s, and the moment of the jump lies somewhere between two rows. At 0.6 s this can change the first power by several hundredths. After 5 s it does not matter.
- Between 6 and 10 percent of the charge that went in did not come out. A part of it falls into the first 0.2 s, for which there is no row. A part may have made gas, or it may have gone to oxygen from the air.
- The folder has more runs: two for the thick foil and three for the thin one. In the second run of the thick foil the power between 2 and 20 s is −0.41 to −0.45. A run that nobody chose is the better judge. We show the first one, as the authors do, and we tell you so.
- We read the file with a program. No person has compared our table with it yet.

## Change one thing

- Take the second run of the thick foil from the folder, and do steps 3 to 5 with it. How far does $D$ move?
- Shift all times of the thick foil by −0.2 s, and then by +0.2 s. Which powers feel it?
- Plot the charge that has come out against the root of the time. Is its straight part longer than that of the current?

**Our answer to the first one.** $I\sqrt t$ climbs from 8.3 at 2 s to 9.8 at 20 s, and 202 mC came out. This gives $D$ between 1.6 and 2.2 × 10⁻¹¹ m²/s. The range of the root is worse here, and so is the number.
