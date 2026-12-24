---
title: The missing step
---

**A lab on paper.** You need a pencil, a ruler, a calculator and one sheet of squared paper. A program read the numbers from the pages of the NIST Chemistry WebBook, and nothing was typed by hand. No person has done this lab yet.

## The question

You have read that 150 kJ/mol are missing in benzene. Do not believe it. Here are the measured heats with their errors, and a second set of numbers that comes from fire and not from hydrogen. Do both sets tell the same story? And does an old mistake in the first set change it?

::: lab lab:bnz-missing-step (Draw the stairs and find the gap) {kind=data data=heats-of-hydrogenation-steps}

All the work here is with numbers. Do not prepare any of these mixtures.

*Table 1. Heat that comes out with hydrogen, as gases at 82 °C, all from the paper of 1936* [@linstrom2026]. The first column of numbers is what the authors printed, and the second is what was made of it in 1970, after a correction.

| Ring | Printed in 1936 (kJ/mol) | Corrected (kJ/mol) | Error (kJ/mol) |
|:--|--:|--:|--:|
| cyclohexene | 119.6 | 118.6 | 0.4 |
| cyclohexa-1,3-diene | 231.7 | 229.6 | 0.4 |
| benzene | 208.4 | 205.3 | 0.6 |

*Table 2. Enthalpies of formation of the gases at 25 °C, most of them from burning the substance* [@linstrom2026].

| Substance | $\Delta_\mathrm{f}H°$ (kJ/mol) | Error (kJ/mol) |
|:--|--:|--:|
| benzene | 82.9 | 0.9 |
| cyclohexa-1,3-diene | 104.58 | 0.63 |
| cyclohexene | −4.32 | 0.98 |
| cyclohexane | −123.1 | 0.8 |
| naphthalene | 150 | 10 |
| *trans*-decalin | −182.2 | 2.3 |

**Your work.**

1. **Before you compute.** In Table 1 the diene gives nearly twice the heat of cyclohexene. Is it a little more than twice, or a little less? What does this tell you about two double bonds that are neighbours?
2. **The stairs.** Draw the floor (cyclohexane) as a line at the bottom. Let 1 cm be 25 kJ/mol. Draw the three rings of Table 1, corrected values, as steps above the floor. Add a dashed step where three separate double bonds would be. You can use @fig:bnz-lab-stairs as a frame.
3. **The gap.** Compute the gap of benzene with cyclohexene as the ruler. Then find its error: multiply the error of the ruler by three, square it, add the square of the other error, and take the root.
4. **The other set.** Compute the heats of the three steps from Table 2, and the gap once more. Do the two gaps agree within their errors?
5. **Another ruler.** Take the diene of Table 1 as the ruler, 1.5 times its heat. What is the gap now? Write beside each of your gaps the name of its ruler.
6. **One by one.** From Table 2 find $\Delta H$ for each single step: benzene to the diene, the diene to cyclohexene, cyclohexene to cyclohexane. Which of the three does not fit to the others?
7. **An old mistake.** Compute the gap from the *printed* values of 1936. It is nearly the same as in step 3, although each number changed. Why? Look at the three differences between the two columns, and at how many molecules of hydrogen each ring takes.
8. **Two rings.** From Table 2 find the heat for naphthalene with five molecules of hydrogen, and its gap. Is it twice the gap of benzene?

**What you should see.** In step 6 one of the three signs is different from the others.
:::

::: figure fig:bnz-lab-stairs {fig=o2-09-lab-stairs-to-draw width=1}
The empty stairs for step 2. The floor is cyclohexane, and one mark on the side is 25 kJ/mol.
:::

## If your numbers do not fit

A gap near 32 means that you subtracted 205.3 from *two* times 118.6. If the gap in step 4 is negative, you have lost a sign: cyclohexane has a negative enthalpy of formation, and minus a minus is plus. If your drawing does not fit on the sheet, check the scale. The dashed step is at 14.2 cm.

## The answers to the steps

Stop here if your own answers are not on paper yet.

*Step 1.* Twice 118.6 is 237.2, so the diene gives a little less than twice. It starts lower than two separate double bonds. Neighbours help each other a little, by 7.6 kJ/mol.

*Step 2.* The steps are at 4.7 cm, 9.2 cm and 8.2 cm, and the dashed one is at 14.2 cm.

*Step 3.* The gap is $355.8 - 205.3 = 150.5$. The error is $\sqrt{(3 \times 0.42)^2 + 0.63^2} = 1.4$. So it is $150.5 \pm 1.4$ kJ/mol. (With the rounded errors of the table you get 1.3.)

*Step 4.* The heats are 118.8 for cyclohexene, 227.7 for the diene and 206.0 for benzene. The gap is 150.3 kJ/mol. Its error is about 3.5, larger than the one of 1936, because the ruler comes from two numbers and is taken three times. The two gaps differ by 0.2 and agree well within their errors. The heats of 1936 were measured at 82 °C and the others belong to 25 °C. This changes each heat by a small amount only.

*Step 5.* The gap is $344.4 - 205.3 = 139.1$ kJ/mol, with the diene as the ruler. It is smaller because the diene has the help between neighbours in it already.

*Step 6.* The steps are +21.7, −108.9 and −118.8 kJ/mol. The first one goes up. It is the step that opens the ring of electrons.

*Step 7.* The gap from the printed values is $3 \times 119.6 - 208.4 = 150.4$ kJ/mol. The differences between the columns are 1.0, 2.1 and 3.1. That is about 1.0 for each molecule of hydrogen. The old numbers were too large by the same amount for each molecule of hydrogen, and in the gap the ruler takes three molecules and benzene takes three. The mistake cancels. A comparison can be better than the numbers that it is made of.

*Step 8.* The heat is $150 + 182.2 = 332.2$ kJ/mol, and five times 118.78 is 593.9. The gap is 262 kJ/mol, with an error of 11 or 12. Twice the gap of benzene is 301. So it is less than twice, and the difference is more than three times the error.
