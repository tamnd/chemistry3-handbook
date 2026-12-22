---
title: Thirty-one runs with silver
---

**A lab on paper.** You need the table below, a calculator and the file `data/P2/craig-1960/extract/runs.csv`, which opens in a spreadsheet. A program typed the numbers twice from pictures of the printed page, and the two typings agree. No person has compared them with the paper yet.

## The question

In @sec:cor-coulometer four people dissolved silver with a known current and found the Faraday constant to 2 parts in 100,000. Their table has 31 runs, but their final value is not the plain mean of the table. One group of runs came out a little different from the rest, the authors found a reason, and they corrected that group before they took the mean [@craig1960]. Were they right? Would you have left the group out, corrected it, or used it as it stood?

::: lab lab:cor-silver-1960 (The runs of 1956 to 1958) {kind=data data=craig-1960}

Do not repeat this experiment at home. Its cell holds perchloric acid, which burns the skin and can set other things on fire. All the work here is with numbers.

Each row is one run: the charge, the silver that the sheet lost to the current, and the grains of silver that fell off. The authors weighed the grains, and the lost mass does not count them.

| Run | Silver, last heated in | Charge, C | Silver dissolved, g | Grains, g |
| --- | --- | --- | --- | --- |
| 1 | mint, lot 1, hydrogen | 3664.4323 | 4.096763 | 0.020678 |
| 3 | mint, lot 1, hydrogen | 3664.1979 | 4.096574 | 0.767097 |
| 9 | mint, lot 2, vacuum | 3562.4159 | 3.982688 | 0.104516 |
| 17 | mint, lot 2, hydrogen | 3562.4233 | 3.982423 | 0.269498 |
| 18 | purified, vacuum | 3665.5447 | 4.098127 | 0.016516 |
| 24 | purified, vacuum | 3665.1505 | 4.097576 | 0.002229 |
| 29 | purified, hydrogen | 3665.4962 | 4.097935 | 0.000940 |

The file has all 31 runs. Its last column, `equivalent_mg_per_C`, is the silver for each coulomb after a small correction for the impurities of the metal.

**Your work.**

1. **One run by hand.** Compute $F = MQ/m$ for runs 9 and 24, with $M = \qty{107.8682}{g/mol}$ and all the digits.
2. **All runs.** In the spreadsheet compute $F$ from the last column for each run. Find the mean, the standard deviation and the standard error of the mean.
3. **A check on the paper.** The file has the time and the current too. Multiply them and compare with the printed charge. For which runs is the difference larger than 0.01 C?
4. **The grains.** What would $F$ be for run 3 if somebody had forgotten the grains and counted them as dissolved? Plot $F$ against the mass of the grains for all runs. Does the correction of the authors work?
5. **The five kinds.** Sort the runs by the kind of silver. Give the mean and the standard error of each kind. Then compare all runs with silver from hydrogen with all runs with silver from vacuum.
6. **Your choice.** Which runs would you use, and why? Write the reason down before you compute the mean of your choice.

:::

## Compare

Do your own work first.

- **By hand.** Run 9 gives 96,485.4 C/mol and run 24 gives 96,484.7 C/mol, before the correction for the impurities.
- **All runs.** The mean is 96,486.2 C/mol. The standard deviation is 1.8 and the standard error 0.3 C/mol.
- **The check.** Two runs stand out, 18 with 0.03 C and 27 with 0.05 C. That is up to 14 parts in a million, less than the scatter of the runs. The charges hold small corrections for the start of each run, and the table does not list them. So we do not know if these two are misprints.
- **The grains.** Without them run 3 would give 81,300 C/mol, a disaster. With them it gives 96,484. In the plot the points show no slope, up to run 3 with grains of a fifth of the dissolved mass. So the weighing of the grains worked.
- **The five kinds.** @fig:cor-data-five-kinds has them. The 15 runs with hydrogen have the mean 96,487.0 ± 0.5, and the 16 with vacuum 96,485.5 ± 0.4. The difference is 1.5 ± 0.6 C/mol, two and a half standard errors. Chance by itself makes such a difference in about one of 75 cases.
- **The choice.** The authors saw the difference too, and they had a reason for it. Silver that is heated in hydrogen keeps a trace of the gas. The hydrogen gives electrons as well, and one gram of it gives as many as 108 g of silver. So some electrons go through the wire for which no silver is missing, and $F$ comes out too high. They did not throw these runs away. They corrected them for the hydrogen and then took the mean of all 31, which is 96,485.6 C/mol. Their yardstick was the purified silver from vacuum, runs 18 to 26. It never met the gas, so it needed no correction, and the mean of these nine is 96,485.6 C/mol too.

::: figure fig:cor-data-five-kinds {fig=p2-12-data-five-kinds width=1}
The runs in five rows. Each circle is a run, and each bar is the mean of its row with its standard error. Computed from the data of [@craig1960] with 107.8682 g/mol for silver. The line is the value of today, which nobody knew in 1960.
:::

**Leave out, or correct?** Both are dangerous, because one can go on until the answer pleases. Three questions help.

- *Can the reason be tested in another way?* Here it can. The longer the silver had been in hydrogen, the higher $F$ came out, in each of the three kinds of silver. The authors followed this line back to zero hours. That is their correction, and with it the 15 runs gave the same $F$ as the nine, to 1 part in a million.
- *Does the reason hold for every run of its kind?* They corrected all 15, also those that looked good before.
- *Are the other runs printed?* They are, and so you can check them today. The paper even has nine more, which are not in the table of 31. Their silver had been in hydrogen for three days, and it held traces of palladium, a metal that takes up this gas. After a correction for the hydrogen they were still 8 parts in 100,000 away from the final value, more than four times the stated error. The authors gave them a page of their own.

The reason came after they had seen the numbers, and a careful reader keeps that in mind. So try other choices. The 16 runs from vacuum, with the silver of the mint too, give 96,485.5. All 31 give 96,486.2. Both lie within the ±1.6 C/mol that follows from the stated error. That is a good sign for an error bar: it is wide enough for the choices that somebody else could have made.

**Where does the 1.6 come from?** The 31 corrected runs have a standard error of 0.5 C/mol, less than a third of it. But a standard error covers the true value in only about two of three cases. The authors asked for 19 of 20, and that took about twice as much, 1.0 C/mol. Then they added 0.6 for known sources of error that all runs share. A repeat does not show these, however often one repeats.

## Change one thing

- Leave out runs 17 and 18, the highest and the lowest. How far does each of the means of step 5 move? Is "it lies far out" a reason of the kind that we asked for?
- The purified silver was used only in 1958 and the silver of the mint only before. So the kind of silver and the year changed together. Which other thing could have changed between the two years?
- Divide 96,485.6 C/mol by the charge of one electron, $\const[10]{e}$. Which number do you get?
