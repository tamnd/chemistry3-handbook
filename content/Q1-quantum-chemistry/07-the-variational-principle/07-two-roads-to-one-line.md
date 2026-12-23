---
title: Two roads to one line
---

**A lab on paper.** You need the two tables of this page, squared paper and a calculator with logarithms. No person has done it yet. A program made the numbers, and a second program computed them again.

## The question

You have seen two series of better and better energies, bells for hydrogen and sines for the box with a step. Both come down to a line that they never cross. Do they come down in the same way? And can you say, from the numbers you have, how many functions you would need for a given error?

::: lab lab:gue-bells-for-hydrogen (Two roads to one line) {kind=data data=Q1/trial-energies}

| Bells | $E$ of hydrogen, $E_\mathrm{h}$ | Sines | $E$ of the box with the step, $E_1$ |
| --- | --- | --- | --- |
| 1 | −0.424413 | 1 | 2.000000 |
| 2 | −0.485813 | 2 | 1.776484 |
| 3 | −0.496979 | 3 | 1.774422 |
| 4 | −0.499278 | 4 | 1.767814 |
| 5 | −0.499810 | 5 | 1.767738 |
| 6 | −0.499946 | 6 | 1.766536 |
| | | 8 | 1.766156 |
| | | 10 | 1.766005 |

The right values are −0.5 $E_\mathrm{h}$ and 1.765821 $E_1$.

**Your work.**

1. **Test the principle.** Is there a number in the table below the right value? Is there a step up?
2. **Errors.** Subtract the right value from each energy. Give the errors of hydrogen in eV too.
3. **First graph.** Draw the logarithm of the error against the number of functions, both series on one sheet.
4. **Second graph.** Draw the logarithm of the error of the box against the *logarithm* of the number of sines. Use only 2, 4, 6, 8 and 10. Find the slope.
5. **Pairs.** In the series of the box, compare the gain from 2 to 3 with the gain from 3 to 4. Do the same for 4 to 5 and 5 to 6. What do you notice, and what does @ex:gue-zero-elements say about it?
6. **Forecast.** How many bells do you need for an error below 1 kJ/mol, which is 0.0104 eV? How many sines for an error below 0.0001 $E_1$?

:::

## Compare

Do your own work first.

- **The principle** holds in all 14 rows, and there is no step up.
- **Errors.** The bells miss by 2.057, 0.386, 0.082, 0.020, 0.0052 and 0.0015 eV. The sines miss by 0.2342, 0.0107, 0.0086, 0.00199, 0.00192, 0.00071, 0.00033 and 0.00018 $E_1$.
- **First graph** (@fig:gue-two-roads). The bells lie nearly on a straight line, so each new bell divides the error by nearly the same number. The number shrinks slowly, from 5.3 to 3.5. The line of the sines bends and gets flat.
- **Second graph.** Now the sines are nearly straight. The slope is about −2.5. If you go on with a program, it comes near −3. So twice as many sines divide the error by 6 to 8.
- **Pairs.** From 2 to 3 the gain is 0.002, and from 3 to 4 it is 0.0066. From 4 to 5 it is 0.0001, and from 5 to 6 it is 0.0012. The state 1 couples through this step only with the even states. The odd ones can help only through an even one, and that brings little.
- **Forecast.** Five bells are enough, with 0.0052 eV. For the sines the graph asks for about 13, and a program needs 14.

::: figure fig:gue-two-roads {fig=q1-07-two-roads width=1}
The errors of both series on logarithmic scales. Left: against the number of functions. Right: the sines once more, against the logarithm of the number. The dashed line has the slope −3.
:::

**What makes a road fast?** The bells were tuned, each width anew for each row. The sines were taken as they come. But that is not the whole reason. The step in the floor puts a sudden change into the *bend* of the right function. Smooth sines can copy such a place only slowly. In hydrogen the tip is the difficult place, and the bells spend one narrow bell after the other on it. If you want fast help, choose blocks that have the difficult place already in them.

## What the numbers do not say

You used the right value to find the errors. For a molecule nobody has it. Then you see only the steps from row to row. Cover the last line of the box, and look at rows 4 and 5. The energy moved by 0.0001, and somebody could say "it stands still, we are done". The error at this place is still 0.0019, twenty-five times the step. How would you protect yourself?
