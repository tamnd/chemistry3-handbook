---
title: Ten Numbers from a Red Cell
---

## Fifteen amounts and ten steps {#sec:gly-numbers-question}

In @sec:the-stairs we showed you a column of numbers. Here you make this column yourself. Then you do what every reader of a table should do: you ask which of its numbers can be believed.

Guess first. Four values come out above zero. Is one wrong amount enough to explain all four?

::: lab lab:gly-ten-steps (Ten steps in a red blood cell) {kind=data data=red-cell-steps}

**The data.** The amounts are from human red blood cells, in mmol/L [@wikipediaglycolysis2026]. The standard values are in the table of @sec:gly-add-the-steps, for pH 7. One more substance stands in the source, 2,3-bisphosphoglycerate with 4.0 mmol/L. None of the ten steps uses it up or leaves it behind.

| Substance | mmol/L | Substance | mmol/L |
| ------------------------ | ---- | ------------------------ | ---- |
| glucose | 5.0 | 3-phosphoglycerate | 0.12 |
| glucose 6-phosphate | 0.083 | 2-phosphoglycerate | 0.030 |
| fructose 6-phosphate | 0.014 | phosphoenolpyruvate | 0.023 |
| fructose 1,6-bisphosphate | 0.031 | pyruvate | 0.051 |
| dihydroxyacetone phosphate | 0.14 | ATP | 1.85 |
| glyceraldehyde 3-phosphate | 0.019 | ADP | 0.14 |
| 1,3-bisphosphoglycerate | 0.001 | phosphate | 1.0 |

You need a spreadsheet, or a calculator with the key ln.

1. *The quotient.* For each step write what comes out above and what goes in below. Put in all amounts as mol/L. Leave out water, H⁺, NAD⁺ and NADH for now.
2. *The value.* Compute $\Delta G = \Delta G'^\circ + RT\ln Q$ at 310.15 K, where $RT$ is 2.579 kJ/mol.
3. *The trays.* Step 6 comes out far above zero. How large must the ratio of NAD⁺ to NADH be, so that it is just zero? Then compute it with a ratio of 1000.
4. *The sum.* Steps 6 to 10 count twice. Add the column.
5. *The plus signs.* For each value above zero, by which factor is the quotient too large? Use $\mathrm{e}^{\Delta G/RT}$.
6. *The suspects.* Take the four steps with a plus sign. Write down which amounts stand in more than one of them. Try to repair all four signs with as few changes as you can, and say how large each change is.

**Your sentence.** Finish it for a friend: "The path runs although four numbers say that it cannot, because \_\_\_\_."

:::

## Compare {#sec:gly-numbers-compare}

Do your own work first.

| Step | $Q$ | $\Delta G$, kJ/mol | Quotient too large by |
| ---- | ------------ | ---- | ---- |
| 1 | 0.00126 | −33.9 | |
| 2 | 0.169 | −2.9 | |
| 3 | 0.168 | −18.8 | |
| 4 | 0.0000858 mol/L | −0.2 | |
| 5 | 0.136 | +2.4 | 2.5 |
| 6, without the trays | 52.6 L/mol | +16.5 | |
| 6, with 1000 to 1 | | −1.3 | |
| 7 | 1586 | +0.1 | 1.04 |
| 8 | 0.25 | +0.8 | 1.4 |
| 9 | 0.767 | +1.1 | 1.5 |
| 10 | 29.3 | −23.0 | |

Table: The ten steps at 37 °C, for one run of each step.

- *The trays.* The ratio must be larger than about 600. With fewer empty trays step 6 runs backwards.
- *The sum* for one glucose is −98.0 kJ/mol.
- *One wrong amount is not enough.* Step 5 contains only the ketone and the aldehyde, and steps 8 and 9 contain neither of them. So you have to change at least two amounts. One way: less aldehyde, 0.007 in place of 0.019 mmol/L, repairs step 5. And 0.010 in place of 0.023 for phosphoenolpyruvate, with 0.021 in place of 0.030 for 2-phosphoglycerate, repairs steps 8 and 9. Step 7 needs only a little more of the substance with one digit.
- *Do not stop there.* Less aldehyde is bad for step 6, because the aldehyde stands *below* in its quotient. With 0.007 mmol/L step 6 goes from −1.3 to +1.3 kJ/mol. Then the trays must be emptier than 1000 to 1, or there is less product than 0.001. A repair in one place pulls at the next one.

So the four plus signs do not say which amount is wrong. They say how wide the doubts are. An honest table would have given a doubt for each number, and this one gives none.

## Another ruler {#sec:gly-another-ruler}

The amounts are one half of the column, and the standard values are the other half. Take the values of the database [@beber2022] in place of those of the table, and leave the amounts as they are.

| Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Standard, database | −16.9 | 2.2 | −23.8 | 29.3 | 8.0 | 3.1 | −19.5 | 4.0 | −6.8 | −26.8 |
| Its doubt, ± | 2.0 | 1.4 | 13.5 | 13.6 | 1.8 | 2.2 | 2.3 | 1.7 | 2.8 | 2.0 |
| In the red cell | −34.1 | −2.4 | −28.4 | +5.2 | +2.9 | −4.5 | −0.5 | +0.4 | −7.5 | −18.1 |

Table: The ten steps with standard values from a database, in kJ/mol.

Now steps 7 and 9 have lost their plus sign, and step 4 has got one. But the doubt of step 4 is larger than its value. The sum for one glucose is −117 kJ/mol. *What has not changed?* The three gates are the same: steps 1, 3 and 10.

## Your points {#sec:gly-numbers-points}

Give yourself points, twenty in all.

| Part | Points | Read again |
| ---------------------------------------- | ------ | ------------ |
| ten quotients, with the unit for steps 4 and 6 | 5 | @ex:gly-the-cut |
| ten values with their signs | 5 | @ex:gly-step-one |
| the ratio for step 6 | 3 | @ex:gly-step-six |
| the sum, with "twice" in the right places | 3 | @ex:gly-whole |
| the suspects, and your sentence | 4 | @sec:gly-cannot-be-right |

## What it does not say

- It does not say how fast the path is. A step with −33.9 kJ/mol can be slow.
- It is no test of a person. The table is a mean of old measurements in tubes, and nobody should compare himself with it.
