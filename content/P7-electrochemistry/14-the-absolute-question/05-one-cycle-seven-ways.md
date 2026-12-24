---
title: One cycle, seven ways
---

**A lab on paper.** There is no home lab in this chapter. An electron in empty space, a single ion and the skin of water cannot be seen in a kitchen. What you can do at home is what the authors of these papers did last: put the terms into a table and ask which one makes the trouble.

## The question {#sec:abs-the-lab-question}

Six computations and one set of measurements went around the same cycle. Which step makes them differ? And did the best one win for the right reason?

::: lab lab:abs-one-cycle (One cycle, seven ways) {kind=data data=proton-cycle materials=none}

All numbers are in electronvolts for one particle [@jinnouchi2025a]. The first column is the Gibbs energy that splits one molecule of $\ce{H2}$ into two atoms. The second is for the step from the atom to the proton. The third is for the way of the proton into the water, with the skin.

| Way | split $\ce{H2}$ | tear off the electron | into the water |
| ------------ | -------- | -------- | -------- |
| ML | 4.04 | 13.75 | −11.09 |
| RPBE + D3 | 4.04 | 13.75 | −11.12 |
| PBE0 | 3.99 | 13.64 | −11.15 |
| PBE0 + D3 | 3.99 | 13.64 | −11.21 |
| HSE06 | 3.99 | 13.63 | −11.15 |
| B3LYP | 4.25 | 13.67 | −11.02 |
| measured | 4.21 | 13.62 | −11.28 |

The names stand for ways to compute the energy of electrons. ML is a program that learned from one of these ways. You do not need to know more about them here; Volume P25 does. The error of the last column is between 0.05 and 0.09 eV for the computed rows and 0.02 eV for the measured one.

1. Compute $E_\mathrm{abs}$ for each row. How much of the first column do you need?
2. For each column find the largest and the smallest number. Which step makes the largest difference between the rows, *as it enters the sum*?
3. Take the first two steps from the measured row, for all rows. Compute $E_\mathrm{abs}$ again.
4. Which row is nearest to the measured value in step 1? Is it still so near after step 3?
5. Suppose that a row of yours has a logarithm to the base ten in the small term $RT\ln 2$. How large is the slip? How large must a term be before the same slip makes 0.1 eV?
:::

Do your own work first. The rest of the page has our results.

## Compare {#sec:abs-compare}

**The sums.** You need half of the first column, because the cycle splits half a molecule. This gives 4.68, 4.65, 4.49, 4.43, 4.48, 4.78 and 4.45 V, in the order of the table. The authors print 4.68, 4.65, 4.48, 4.42, 4.47, 4.77 and 4.44 V. Their numbers have more digits behind them, so a difference of 0.01 is no fault.

**The columns.** Half of the first column runs over 0.13 eV, the second column over 0.12 eV, and the third over 0.26 eV. The way into the water is the hard step. But the first two are not harmless.

::: figure fig:abs-data-one-cycle {fig=p7-14-data-one-cycle width=1}
The seven values of the lab. Filled marks: each row with its own numbers. Open marks: the first two steps taken from the measured row. The band is the measured value with its uncertainty. Computed from [@jinnouchi2025a].
:::

**With measured first steps.** Now the rows give 4.64, 4.61, 4.58, 4.52, 4.58, 4.71 and 4.45 V. All computed rows are too high, by 0.07 to 0.26 V. In other words, each program lets the water pull a little too weakly at the proton.

**The winner.** With its own numbers the row PBE0 + D3 is only 0.02 V from the measured value. With the measured first steps it is 0.07 V away. So a part of its good result comes from two errors that cancel: it splits hydrogen too cheaply, and its water pulls too weakly at the proton. The row is still the best of the six, and 0.07 V is inside its uncertainty of 0.09 V. But "it fits to 0.02 V" would be too much praise.

**The logarithm.** $RT\ln 2$ is 0.018 eV, and with the base ten it is 0.008 eV. The slip is 0.010 eV, and you would hardly see it. The base ten makes a term smaller by the factor 2.303, so it takes away 57 percent. For a slip of 0.1 eV the right term must be about 0.18 eV.

## Change one thing {#sec:abs-change-one-thing}

- Put −1104.5 kJ/mol into the measured row [@stroh2026]. Where does the point land in @fig:abs-data-one-cycle? Which thing did you leave out of the cycle?
- A program is wrong by 0.18 eV in the energy of $\ce{H2}$ and by 0.09 eV, with the same sign, in the energy of the proton in water. Why does the sum not notice it?
- Take the mean of the six computed values. Would you trust it more than the best single row? What would have to be true of their errors?
