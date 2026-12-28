---
title: Measured and added
---

**A lab on paper.** You need a pencil and a pocket calculator.

## The question {#sec:dhm-added-question}

You have a rule with ten steps, and there are helices that somebody has measured. Two ideas compete. The first says: count the hydrogen bonds, and each one is worth the same. The second says: add the steps. Which one comes closer? I expect that the better idea misses by about ______ kJ/mol.

::: lab lab:dhm-steps-and-measured (Measured and added) {kind=data data=B3/short-helices}

These eight short helices come from a table in an open article [@yushin2023]. Only one strand is printed, from 5′ to 3′. The other one is its right partner. All values are for 37 °C and were changed from kcal to kJ.

| Helix | Letters | Hydrogen bonds | Measured $\Delta G^\circ$, kJ/mol |
| --- | ---: | ---: | ---: |
| CACAG | 5 | 13 | −15.1 |
| AGCCG | 5 | 14 | −23.0 |
| AGTTGC | 6 | 15 | −23.9 |
| GCCTGC | 6 | 17 | −27.2 |
| AATTGGAC | 8 | 19 | −28.9 |
| CAAATAAAG | 9 | 20 | −27.2 |
| GCACCGAC | 8 | 22 | −42.7 |
| ACATTATTATTACA | 14 | 30 | −46.4 |

**Your work.**

1. **Count one yourself.** Check the 19 hydrogen bonds of AATTGGAC.
2. **The first idea.** Divide the measured value by the number of bonds, for each line. If the idea were right, all eight numbers would be equal. Are they?
3. **A pair of lines.** Find two helices with the same measured value. How many bonds do they have?
4. **The second idea.** Add the steps for CACAG, GCCTGC, CAAATAAAG and GCACCGAC. Take the table of @sec:dna-sum, or read @fig:dhm-ten-steps. Then add 4.05 kJ/mol for each end with G or C, and 4.31 for each end with A or T.
5. **The misses.** Write "added minus measured" for the four lines. What is the largest miss?
6. **A fair judge.** The article gives an error of about 8 percent for a measured Gibbs energy. How much is this for −27.2 kJ/mol? Is your largest miss a failure of the rule?
:::

## Compare {#sec:dhm-added-compare}

::: figure fig:dhm-data {fig=b3-02-data-measured-and-added width=1}
Fifteen helices of the table, all those with two different strands. Left the measured values against the number of hydrogen bonds, with the best line through zero. Right the measured values against the sum over the steps, with the line where both are equal. The minus signs are left out. Data: Yushin and others 2023, CC BY 4.0; changed to kJ/mol, and the sums added.
:::

*Step 1.* AATTGGAC has five pairs of A with T and three of G with C: $5 \times 2 + 3 \times 3 = 19$.

*Step 2.* From the first line to the last one: 1.2, 1.6, 1.6, 1.6, 1.5, 1.4, 1.9 and 1.5 kJ/mol. The smallest and the largest differ by a factor of 1.7.

*Step 3.* GCCTGC and CAAATAAAG both have −27.2 kJ/mol, with 17 and with 20 bonds. The one with *fewer* bonds and fewer letters is just as firm.

*Step 4.* CACAG: $-6.12 - 6.09 - 6.12 - 5.40 = -23.73$, and with two ends −15.6. In the same way GCCTGC gives −29.8, CAAATAAAG −26.6 and GCACCGAC −41.8 kJ/mol.

*Step 5.* The misses are −0.6, −2.6, +0.6 and +0.9 kJ/mol. The largest one is that of GCCTGC.

*Step 6.* Eight percent of 27.2 is 2.2 kJ/mol. A miss of 2.6 is only a little more. So nobody can say from this line that the rule is wrong.

For all fifteen helices the typical miss is 1.3 kJ/mol with the steps and 5.6 with the bonds. *A sum over neighbours beats a count of bonds by a factor of four.* And still the picture on the left is not a cloud without form. More bonds go with more strength, because more bonds also mean more plates.

## What these numbers cannot do {#sec:dhm-added-limits}

They do not tell you *why* a step is worth what it is. A table of steps is a good description, and the reasons are those of @sec:dhm-one-cut. The article does not say in how much salt the helices were measured. We took the table for 1 mol/L, and the good agreement speaks for much salt. And eight or fifteen short helices are a small sample. The rule itself rests on 108.
