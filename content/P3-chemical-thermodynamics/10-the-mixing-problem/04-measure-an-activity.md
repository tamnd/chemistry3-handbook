---
title: Measure an activity
---

Jan von Zawidzki put 100 to 120 cm³ of a mixture into a glass vessel in a bath of steady temperature. He lowered the pressure until the liquid boiled gently at that temperature, and read the pressure on a mercury gauge. A little of the vapour went through a cooled tube and became liquid again. Then he had two small samples, one of the liquid in the vessel and one of the vapour, and let light fall through each of them. A mixture bends light more or less strongly as its composition changes, so the bending gave him $x$ and $y$ (@fig:mix-measure-vapour). He did this for many pairs of liquids, and the report fills 75 pages [@zawidzki1900].

::: figure fig:mix-measure-vapour {fig=p3-10-measure-vapour width=1}
The idea of the measurement, not a picture of the apparatus. Three numbers come out: the total pressure $p$, the composition $x$ of the liquid, and the composition $y$ of the vapour.
:::

Three numbers are enough. The vapour is nearly ideal, so $p_\mathrm{A} = y_\mathrm{A}\,p$ and $p_\mathrm{B} = y_\mathrm{B}\,p$. No theory of liquids stands between them and an activity.

## Eleven rows {#sec:mix-eleven-rows}

Here is the table for chloroform and acetone at 35.17 °C. In the last two sections chloroform was B. From here on it is A. Each row is the mean of measurements that lie close together [@zawidzki1900, Table 39]. We left out five of the sixteen rows, and @fig:mix-table-of-1900 has the rest as bars. In the row 0.2680 the paper prints 0.2630, but its two runs have 0.2657 and 0.2704, and their mean is 0.2680. It is no slip of the printer: he computed his curve for this row with 0.2630 too. An error of 1900, found by one line of arithmetic. Each column is a mean of its own, so in two rows the parts miss the total by 0.1.

| $x_\mathrm{A}$ | $p_\mathrm{A}$, mmHg | $p_\mathrm{B}$, mmHg | $p$, mmHg |
| --- | --- | --- | --- |
| 0 | 0 | 344.5 | 344.5 |
| 0.0595 | 9.3 | 322.9 | 332.2 |
| 0.1217 | 20.1 | 299.7 | 319.9 |
| 0.1835 | 31.8 | 275.8 | 307.6 |
| 0.2680 | 50.4 | 240.6 | 291.0 |
| 0.3613 | 72.6 | 200.3 | 272.9 |
| 0.4240 | 89.4 | 173.7 | 263.1 |
| 0.4934 | 111.6 | 143.9 | 255.5 |
| 0.5812 | 139.9 | 108.5 | 248.4 |
| 0.6622 | 169.9 | 79.1 | 249.0 |
| 0.8022 | 224.3 | 37.9 | 262.2 |
| 0.9177 | 266.3 | 13.4 | 279.8 |
| 1 | 293.1 | 0 | 293.1 |

::: figure fig:mix-table-of-1900 {fig=p3-10-table-of-1900 width=1}
The eleven mixtures as bars. The lower part of each bar is chloroform and the upper part acetone. The step of the dots is what Raoult's law expects for the whole bar.
:::

::: example ex:mix-activity-of-both (The other half of the row)
In the row with $x_\mathrm{A} = 0.4934$ chloroform has $a_\mathrm{A} = 0.381$ and $\gamma_\mathrm{A} = 0.77$, counted from the pure liquid (@ex:mix-one-liquid-two-numbers). Now the acetone of the same row. Its part is $p_\mathrm{B} = \qty{143.9}{mmHg}$, and pure acetone has $p_\mathrm{B}^* = \qty{344.5}{mmHg}$. Then

$$ a_\mathrm{B} = \frac{p_\mathrm{B}}{p_\mathrm{B}^*} = \frac{\qty{143.9}{}}{\qty{344.5}{}} = \qty{0.418}{}, $$
$$ \gamma_\mathrm{B} = \frac{a_\mathrm{B}}{1 - x_\mathrm{A}} = \frac{\qty{0.418}{}}{\qty{0.5066}{}} = \qty{0.82}{}. $$

*In words.* Half of the molecules are acetone, and it pushes to get out like the 42 % of an ideal mixture. The unit of the pressure drops out, so a table in mmHg does not have to be changed.

*How sure?* Zawidzki gives ±0.2 mmHg for a pressure, which is 0.1 % of $p_\mathrm{B}$, and an error of about 0.0015 in a composition, which is 0.3 % of $x_\mathrm{B}$. So the second digit of $\gamma$ is safe and the third is not.
:::

@fig:mix-activity-from-vapour shows the same step as a drawing, and @fig:mix-gamma-of-both has the result for all rows. Each coefficient goes to 1 where its substance is nearly pure. That is Raoult's law at both ends. Where the substance is rare, the coefficient goes to a steady value that is not 1. That is Henry's law. For chloroform it is $148/293 = 0.50$.

::: figure fig:mix-activity-from-vapour {fig=p3-10-activity-from-vapour width=1 interactive=activity-from-vapour}
Read one row. The height of the dot divided by the height at the right edge is the activity. The height of the dot divided by the height of the line above it is the coefficient.
:::

::: figure fig:mix-gamma-of-both {fig=p3-10-gamma-of-both width=1}
Both coefficients for chloroform and acetone at 35.17 °C, counted from the pure liquids. All are below 1. The scatter near the ends, where one pressure is small, shows how good the measurement is.
:::

## Below one, above one {#sec:mix-below-above}

A coefficient below 1 says: the substance has less push to leave than its number of molecules would give. Something holds it. In our mixture the something has an address. The hydrogen atom of chloroform sits on a carbon atom with three chlorine atoms, which pull electrons away from it, so it carries a small plus charge. The oxygen atom of acetone has two free pairs and a small minus charge. The two meet as in @fig:mix-chloroform-holds-acetone, in a weak [[hydrogen-bond|hydrogen bond]]. Pure chloroform has no such oxygen, and pure acetone has no such hydrogen. Only the mixture can do it.

::: figure fig:mix-chloroform-holds-acetone {fig=p3-10-chloroform-holds-acetone width=0.8}
Why the pressure is low. A hydrogen bond from the C-H of chloroform to the oxygen of acetone. Neither of the pure liquids has one.
:::

The pressures do not prove this picture. They say only that the unlike neighbours hold harder. The hydrogen bond is an explanation that agrees with them.

The opposite happens too. Zawidzki mixed carbon disulfide with acetone at almost the same temperature, 35.17 °C. Carbon disulfide is a poison, and its vapour catches fire even on a hot surface. Pure, the two have 512.3 and 343.8 mmHg. Nearly half and half ($x = 0.4933$ of carbon disulfide) the pressure is 646.0 mmHg, more than either pure liquid has [@zawidzki1900, Table 28]. The coefficients are 1.60 and 1.39. A molecule of acetone in much carbon disulfide has lost the acetone neighbours to which its dipole held, and it leaves easily: with 96.9 % carbon disulfide its coefficient is 5.9. @fig:mix-raoult-and-real has the three mixtures of this chapter side by side.

::: figure fig:mix-raoult-and-real {fig=p3-10-raoult-and-real width=1 interactive=raoult-and-real}
Three mixtures from one paper [@zawidzki1900], each with Raoult's lines. Left: unlike neighbours hold harder, and the pressure is low. Middle: all hold alike. Right: unlike neighbours hold less, and the pressure is high.
:::

## Can the table lie? {#sec:mix-can-it-lie}

Nobody will repeat these measurements for you. Can you find out whether they are good? The law of Gibbs and Duhem gives a test for free, because the two coefficients are not independent.

::: derivation der:mix-area-test (The test with two areas)
We look for a sum over the whole table that must come out as zero.

*Step 1. The law for the activities.* At constant temperature $\mathrm{d}\mu = RT\,\mathrm{d}\ln a$, so $x_\mathrm{A}\,\mathrm{d}\ln a_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln a_\mathrm{B} = 0$. Put in $a = \gamma x$. The parts with $x$ cancel, because $x_\mathrm{A}\,\mathrm{d}\ln x_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln x_\mathrm{B} = \mathrm{d}x_\mathrm{A} + \mathrm{d}x_\mathrm{B} = 0$. So
$$ x_\mathrm{A}\,\mathrm{d}\ln\gamma_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln\gamma_\mathrm{B} = 0. $$ {#eq:mix-duhem-gamma}

*Step 2. Look at a function that is zero at both ends.* Take
$$ g = x_\mathrm{A}\ln\gamma_\mathrm{A} + x_\mathrm{B}\ln\gamma_\mathrm{B}. $$ {#eq:mix-g-reduced}
For pure A we have $\gamma_\mathrm{A} = 1$, so the first term is zero. In the second term $x_\mathrm{B} = 0$, and $\ln\gamma_\mathrm{B}$ stays finite, because Henry's law gives $\gamma_\mathrm{B}$ a steady value there. So $g = 0$. For pure B the same holds.

*Step 3. Take its slope.* By the product rule, with $\mathrm{d}x_\mathrm{B} = -\mathrm{d}x_\mathrm{A}$,
$$ \mathrm{d}g = (\ln\gamma_\mathrm{A} - \ln\gamma_\mathrm{B})\,\mathrm{d}x_\mathrm{A} + x_\mathrm{A}\,\mathrm{d}\ln\gamma_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln\gamma_\mathrm{B}. $$
The last two terms are zero by step 1.

*Step 4. Add up the slope from pure B to pure A.* The sum is the difference of $g$ between the ends, and that is zero:
$$ \int_0^1 \ln\frac{\gamma_\mathrm{A}}{\gamma_\mathrm{B}}\,\mathrm{d}x_\mathrm{A} = 0. $$ {#eq:mix-area}

So if you draw $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$ against $x_\mathrm{A}$, the area above the axis must be as large as the area below it. If it is not, the measurement has an error.
:::

::: lean der:mix-area-test
**A computer checked this.** Lean checked @eq:mix-area. It used @eq:mix-duhem-gamma between the ends. It also used that each activity coefficient is 1 for the pure substance, and that both logarithms go to a finite value at the ends without a jump. The proof goes in one direction only. When the areas differ, something is wrong. When they agree, two errors may still hide each other.
:::

@fig:mix-consistent-or-not has the drawing. For chloroform and acetone the areas are 0.20 below and 0.21 above. They differ by 2 % of their sum. For carbon disulfide and acetone they are 0.390 and 0.391. These areas belong to a smooth curve through the dots, carried on to both edges. Nobody measured the edges, and they add a doubt of about 0.01 to each area. For numbers read from a column of mercury in 1900, that is good work.

::: figure fig:mix-consistent-or-not {fig=p3-10-consistent-or-not width=1}
The test of Gibbs and Duhem. In each picture the area above the axis and the area below it must be equal. Dots from [@zawidzki1900].
:::

But know what this test sees. In the ratio $\gamma_\mathrm{A}/\gamma_\mathrm{B}$ the total pressure drops out:

$$ \frac{\gamma_\mathrm{A}}{\gamma_\mathrm{B}} = \frac{y_\mathrm{A}\,x_\mathrm{B}\,p_\mathrm{B}^*}{y_\mathrm{B}\,x_\mathrm{A}\,p_\mathrm{A}^*}. $$

If the gauge showed 5 % too much for all mixtures and for the pure liquids too, the areas would still agree. The test checks the compositions and the two pure liquids. A table that fails it is wrong. A table that passes is only not proved wrong. The sharper test takes one substance only, computes the other from it step by step, and compares row by row. @exr:mix-two-paths does this.

::: check chk:measure-an-activity
1. Compute both activities and both coefficients for the row $x_\mathrm{A} = 0.8022$ of the table. Which coefficient is nearer to 1, and why?
2. In @fig:mix-check-gamma, one of the three pictures breaks the law of Gibbs and Duhem at every point. Which one? Look at the slopes.
3. An activity coefficient of acetone is 5.9. Does this mean that there is more acetone in the glass than was put in?
:::

::: figure fig:mix-check-gamma {fig=p3-10-check-gamma width=0.8}
For the questions. Activity coefficients from three laboratories for three different mixtures, each counted from the pure liquids.
:::
