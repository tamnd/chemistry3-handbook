---
title: The other pair of 1900
---

**A lab on paper.** You need the table below and a calculator, or a spreadsheet. A program typed the numbers from pictures of the printed pages, and a second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

Chloroform and acetone obeyed two laws at the two ends of the table. One pair is one case. Is it the same for two liquids that hold each other *less* than they hold themselves? Zawidzki measured carbon disulfide and acetone at 35.17 °C, in the same apparatus. This time you get only what he read: the total pressure and two compositions. All the rest is your work.

::: lab lab:mix-zawidzki (Two laws at two ends) {kind=data data=zawidzki-1900}

Do not mix these liquids yourself. Carbon disulfide is a poison, and the vapour of both catches fire easily, so they belong in a laboratory. All the work here is with numbers.

A is carbon disulfide and B is acetone. The pure liquids have $p_\mathrm{A}^* = 512.3$ mmHg and $p_\mathrm{B}^* = 343.8$ mmHg [@zawidzki1900, Table 28].

| $x_\mathrm{A}$, liquid | $y_\mathrm{A}$, vapour | $p$, mmHg |
| --- | --- | --- |
| 0.0624 | 0.2506 | 441.7 |
| 0.1330 | 0.4012 | 514.8 |
| 0.1991 | 0.4834 | 562.5 |
| 0.2869 | 0.5452 | 602.9 |
| 0.4058 | 0.5986 | 634.1 |
| 0.4933 | 0.6242 | 646.0 |
| 0.6124 | 0.6529 | 653.9 |
| 0.7197 | 0.6836 | 654.6 |
| 0.8280 | 0.7207 | 645.1 |
| 0.9191 | 0.7989 | 614.1 |
| 0.9620 | 0.8723 | 574.2 |

These are eleven of his 35 mixtures.

**Your work.**

1. **The parts.** Compute $p_\mathrm{A} = y_\mathrm{A}\,p$ and $p_\mathrm{B} = p - p_\mathrm{A}$ for each row. Draw both and the total on the paper of @fig:mix-lab-zawidzki-page, where Raoult's lines are ready.
2. **Raoult at the crowded ends.** Compute $p_\mathrm{B}/(x_\mathrm{B}\,p_\mathrm{B}^*)$ for the first three rows and $p_\mathrm{A}/(x_\mathrm{A}\,p_\mathrm{A}^*)$ for the last three. If the law holds, these numbers go to 1.
3. **Henry at the rare ends.** Compute $p_\mathrm{A}/x_\mathrm{A}$ for the first three rows and $p_\mathrm{B}/x_\mathrm{B}$ for the last three. Go on to zero with a line through the two rarest. How sure is each constant?
4. **All coefficients.** Compute $\gamma_\mathrm{A}$ and $\gamma_\mathrm{B}$ for each row, counted from the pure liquids, and $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$.
5. **The test.** Draw $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$ against $x_\mathrm{A}$. Measure the two areas, by counting squares or with trapezoids. Are they equal?
6. **One number for the pair.** Compute $G_\mathrm{m}^\mathrm{E}/(x_\mathrm{A}x_\mathrm{B})$ for each row, from @eq:mix-excess. If the regular solution were right, all rows would give one $\Omega$.

Write down your five results before you read on.
:::

::: figure fig:mix-lab-zawidzki-page {fig=p3-10-lab-zawidzki-page width=1}
Paper for step 1. Raoult's lines need only the pressures of the two pure liquids. Your dots will not lie on them.
:::

## Compare

Do your own work first.

| $x_\mathrm{A}$ | $p_\mathrm{A}$, mmHg | $p_\mathrm{B}$, mmHg | $\gamma_\mathrm{A}$ | $\gamma_\mathrm{B}$ | $\ln(\gamma_\mathrm{A}/\gamma_\mathrm{B})$ | $G_\mathrm{m}^\mathrm{E}/(x_\mathrm{A}x_\mathrm{B})$, kJ/mol |
| --- | --- | --- | --- | --- | --- | --- |
| 0.0624 | 110.7 | 331.0 | 3.46 | 1.03 | 1.22 | 4.5 |
| 0.1330 | 206.5 | 308.3 | 3.03 | 1.03 | 1.08 | 3.9 |
| 0.1991 | 271.9 | 290.6 | 2.67 | 1.06 | 0.93 | 3.8 |
| 0.2869 | 328.7 | 274.2 | 2.24 | 1.12 | 0.69 | 3.9 |
| 0.4058 | 379.6 | 254.5 | 1.83 | 1.25 | 0.38 | 4.0 |
| 0.4933 | 403.2 | 242.8 | 1.60 | 1.39 | 0.14 | 4.1 |
| 0.6124 | 426.9 | 227.0 | 1.36 | 1.70 | −0.22 | 4.3 |
| 0.7197 | 447.5 | 207.1 | 1.21 | 2.15 | −0.57 | 4.5 |
| 0.8280 | 464.9 | 180.2 | 1.10 | 3.05 | −1.02 | 4.8 |
| 0.9191 | 490.6 | 123.5 | 1.04 | 4.44 | −1.45 | 5.5 |
| 0.9620 | 500.9 | 73.3 | 1.02 | 5.61 | −1.71 | 5.7 |

**Raoult.** The numbers of step 2 are the coefficients of the crowd. For acetone they are 1.06, 1.03 and 1.03, and for carbon disulfide 1.10, 1.04 and 1.02. They go to 1 at both ends. But the crowd must be 95 % and more before the law is good to 2 %. A dislike of this size reaches far.

**Henry.** The line through the two rarest rows gives 1970 mmHg for carbon disulfide in acetone and 2290 mmHg for acetone in carbon disulfide. Take the second and third row in place of the first and second, and you get 1930 and 1950. So the first constant is good to a few percent. The second one is not: the curve still bends there, and all we can say is "about 2300, perhaps 10 or 15 % off". Both are much larger than the pressures of the pure liquids. A rare molecule is about four times and almost seven times as eager to leave as at home, where its own kind holds it.

**The areas.** With trapezoids and straight ends we get 0.387 above the axis and 0.387 below it. The curve crosses the axis near $x_\mathrm{A} = 0.54$. The numbers of the paper pass, and with all 35 mixtures the result is 0.390 and 0.391.

**One $\Omega$?** Only roughly. The middle rows give about 4.0 kJ/mol, and the ends go up to 5.7. The arch of the regular solution is a fair sketch in the middle and too flat at the ends. The numbers at the ends are also the least sure ones, because there a small error of $x$ changes $\gamma$ of the rare substance most.

**What your data rule out.** The idea that Raoult's law is a rough law for all mixtures. Nearly half and half, the total is 646 mmHg, where the law gives 427. That is 219 mmHg, a thousand times the error of the gauge.

**What they cannot show.** Why carbon disulfide and acetone hold each other so little. You have pressures and no picture of a molecule. And the test of the areas does not see an error in the total pressure, as @sec:mix-can-it-lie explains.

## Change one thing

- Use only the first six rows and compute $\gamma_\mathrm{B}$ from $\gamma_\mathrm{A}$, step by step, as @exr:mix-two-paths does it for the other pair.
- Suppose that the refractometer reads each $y_\mathrm{A}$ too large by 0.005. Do the test of step 5 again. By how much do the areas differ now? This tells you how large an error the test can find.
- Do steps 1 to 4 with the table of chloroform and acetone in @sec:mix-eleven-rows, and compare with @fig:mix-gamma-of-both.
