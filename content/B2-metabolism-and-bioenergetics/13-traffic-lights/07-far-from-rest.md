---
title: Far from rest
---

**A lab on paper.** You need a calculator, or a table on a computer, and about 40 minutes. No person has done this lab yet.

## The question {#sec:trf-lab-question}

Somebody gives you the amounts of all substances of glycolysis in a red blood cell, but not which enzymes are gates. Can you find the places where a gate could stand from the numbers?

::: lab lab:trf-far-from-rest (Ten steps on one scale) {kind=data data=B2/red-cell-steps materials=none}

The amounts in mmol/L are from a page on glycolysis [@wikipediaglycolysis2026]:

| Substance | mmol/L | Substance | mmol/L |
| --- | --- | --- | --- |
| glucose | 5.0 | 3-phosphoglycerate | 0.12 |
| glucose 6-phosphate | 0.083 | 2-phosphoglycerate | 0.03 |
| fructose 6-phosphate | 0.014 | phosphoenolpyruvate | 0.023 |
| fructose 1,6-bisphosphate | 0.031 | pyruvate | 0.051 |
| dihydroxyacetone phosphate | 0.14 | ATP | 1.85 |
| glyceraldehyde 3-phosphate | 0.019 | ADP | 0.14 |
| 1,3-bisphosphoglycerate | 0.001 | phosphate | 1.0 |

For NAD⁺ and NADH take the ratio 1000. The standard values in kJ/mol are for steps 1 to 10: −16.7, +1.67, −14.2, +23.9, +7.56, +6.30, −18.9, +4.4, +1.8, −31.7.

1. *Guess first.* Which steps are far from rest? Write down their numbers.
2. Compute $K' = e^{-\Delta G^{\circ\prime}/RT}$ for each step, with $RT = 2.579$ kJ/mol.
3. Compute $Q$ for each step. Put the amounts in mol/L. This matters for step 4, where one molecule becomes two, and for step 6, which takes a phosphate. Leave water out.
4. Compute $Q/K'$ and its logarithm to the base ten.
5. Put ten dots on the scale of @fig:trf-datalab-scale.
6. Mark each step whose $Q/K'$ is below 1/100.
:::

::: figure fig:trf-datalab-scale {fig=b2-13-data-ten-steps-from-rest width=1}
The scale for step 5. One line of the grid is a factor of ten. Copy it, or draw into the book.
:::

A test for step 4: step 2 has 0.32, and step 3 has 0.00068.

## The analysis {#sec:trf-lab-analysis}

7. Which of the marked steps does the way up walk round?
8. Some steps have a $Q/K'$ above 1. Why can this not be true in a cell in which glycolysis runs? How large is the largest one?
9. Somebody says: "The amount of glyceraldehyde 3-phosphate is wrong. It is 0.0074 and not 0.019." What does this do to steps 5 and 6?
10. Write three sentences: what the scale shows, what you had to assume, and what the scale does not say.

## What we found {#sec:trf-lab-found}

Do your own work first. This is ours.

| Step | $K'$ | $Q$ | $Q/K'$ | Logarithm |
| --- | --- | --- | --- | --- |
| 1 | 650 | 0.0013 | $1.9 \times 10^{-6}$ | −5.7 |
| 2 | 0.52 | 0.17 | 0.32 | −0.5 |
| 3 | 246 | 0.17 | $6.8 \times 10^{-4}$ | −3.2 |
| 4 | $9.4 \times 10^{-5}$ | $8.6 \times 10^{-5}$ | 0.91 | 0.0 |
| 5 | 0.053 | 0.14 | 2.5 | +0.4 |
| 6 | 0.087 | 0.053 | 0.61 | −0.2 |
| 7 | 1520 | 1590 | 1.04 | 0.0 |
| 8 | 0.18 | 0.25 | 1.4 | +0.1 |
| 9 | 0.50 | 0.77 | 1.5 | +0.2 |
| 10 | $2.2 \times 10^{5}$ | 29 | $1.3 \times 10^{-4}$ | −3.9 |

*The marked steps* are 1, 3 and 10. The way up walks round exactly these three. This is no accident. A step that is far from rest cannot be turned round by a small shift of the amounts.

*Above 1* stand steps 5, 7, 8 and 9. Then these steps would run backwards, and the road would be cut. So something in the table is wrong. The largest value is that of step 5.

*One new number does not repair it.* With 0.0074 mmol/L step 5 comes to 0.99, but step 6 goes up to 1.6. Multiply $Q/K'$ of steps 5 to 9. The amounts in the middle cancel, and 3.4 is left. So the doubt lies in the amounts at the two ends of this piece, in ATP, ADP, phosphate or the ratio of NAD⁺, or in the constants. A factor of 3.4 is 3.2 kJ/mol. For amounts from many laboratories, and constants for 25 °C, this is no large error.

*What the scale does not say:* which of the three steps holds the control. For this one must change an enzyme and look at the flux (@sec:trf-measured).
