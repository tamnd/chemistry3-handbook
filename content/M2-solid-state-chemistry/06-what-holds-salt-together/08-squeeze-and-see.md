---
title: Squeeze and See
---

**Not yet tested by a person.** This lab needs a pencil, a calculator, squared paper and about 40 minutes. The numbers were measured by others and stand in an open table. Nobody presses anything here.

## The question {#sec:hld-squeeze-question}

A table says at which pressure salt has lost 5, 10, 15 % of its volume. Can you get from it the push between two ions, and the energy of the whole crystal?

::: lab lab:hld-squeeze (From a press to an exponent) {kind=data data=squeeze}

**The table.** Salt at 25 °C [@decker1972]. $V/V_0$ is the volume as a part of the volume at the start. The second row comes from X-rays: they measure the cell in a press. The third row comes from shock waves that run through a crystal.

| $V/V_0$ | 0.95 | 0.90 | 0.85 | 0.80 | 0.75 | 0.70 | 0.65 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| X-rays, GPa | 1.4 | 3.2 | 5.8 | 9.3 | 14.1 | 20.2 | 29.0 |
| shocks, GPa | 1.40 | 3.31 | 5.9 | 9.4 | 14.09 | 20.32 | 29.21 |

The last number of the X-rays lies beyond what had been measured.

**Look first.**

1. How far apart are the two rows, in percent, at each volume? Would you trust a claim that one of them is wrong?
2. Draw the pressure over the loss of volume, $1 - V/V_0$. Is it a straight line?

**Find the start.**

3. For each column of the X-rays divide the pressure by the loss. The first one is $1.4/0.05 = \qty{28}{GPa}$.
4. Draw these seven numbers over the loss. Lay a smooth line through the first four and carry it back to the loss zero. Read the value there. This is the bulk modulus $B$.
5. Draw the highest and the lowest line that still look honest to you. Write $B$ with a range.

**Go to the ions.**

6. One mole of salt fills 27.01 cm³, and its pull is 861.0 kJ/mol. Compute $n$ with @eq:hld-exponent, for your value and for both ends of your range.
7. Compute the energy $-861.0 \times (1-1/n)$ three times. How much does your doubt in $B$ matter?
8. Do the last step again with @eq:hld-length and @eq:hld-born-mayer-bottom.

:::

## Compare {#sec:hld-squeeze-compare}

Write your own numbers first. The quotients of step 3 are 28, 32, 39, 47, 56, 67 and 83 GPa. We read 24 GPa at zero, with 22 and 26 as the ends.

| $B$ in GPa | $n$ | energy with $n$ | energy with $\ell$ |
| --: | --: | --: | --: |
| 22 | 7.2 | −742 | −756 |
| 24 | 7.8 | −750 | −763 |
| 26 | 8.3 | −758 | −769 |

- *The two rows* agree to about 3 %. That is a good sign, because the two ways of measuring have little in common.
- *The start.* The authors give a compressibility at zero pressure that means 23.7 GPa. They used more data and a formula, and we used a pencil.
- *The energy hardly cares.* The two ends of our range are 18 % apart in $B$ and only 2 % apart in the energy. A rough push is good enough, since the push is a small part.

| You see | It may be |
| -------------------------- | ------------------------------------------------- |
| $B$ comes out near 28 | you took the first column and did not go back to zero |
| $n$ is near 70 | a slip with the units: 1 GPa · 1 cm³ is 1 kJ |
| a straight line of pressure over the loss | the scale of your drawing is too small |

What does this lab not show? That the push is a power or an exponential. Both forms take one number from the squeeze, and both give an energy that is not far off. To tell the forms apart you need the whole curve, up to high pressure.

## Change one thing {#sec:hld-squeeze-change}

At 4.2 K the bulk modulus of salt is 26.6 GPa and its nearest distance is 279.8 pm [@doll1997]. Before you compute: does $n$ become larger or smaller? Then use the volume 26.38 cm³/mol and the pull 867.8 kJ/mol.
