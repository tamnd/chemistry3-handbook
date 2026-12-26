---
title: The Row That Does Not Fit
---

## Eight rows {#sec:gnt-staudingers-table}

Here is the table behind @fig:gnt-eight-samples, as it is printed in the lecture of 1953 [@staudinger1953, page 406]. It was measured, and nothing in it is simulated. One point lay off the line. You are going to find out which number in the row is to blame, with a pencil and with nothing else.

The question is: *one row does not fit. Which of its numbers would you look up in the notebook?*

You need paper and a calculator. You need no cellulose and no solvent. The liquid of the measurement is a poison and belongs into a laboratory.

::: lab lab:gnt-staudingers-table (Find the number that is wrong) {kind=data data=staudinger-1953}

The columns are the molar mass from the osmotic pressure, the number of units, the viscosity number, and the constant $K_\mathrm{m}$ as the author printed it. We have turned his units into ours: his 5.28 is 52.8 mL/g, and his 6.7 is 0.67 mL/g for each unit.

| $M$, g/mol | $x$ | $[\eta]$, mL/g | $K_\mathrm{m}$ as printed, mL/g |
| ---: | ---: | ---: | ---: |
| 22,800 | 79 | 52.8 | 0.67 |
| 36,000 | 125 | 83.5 | 0.67 |
| 41,700 | 145 | 66.5 | 0.66 |
| 49,000 | 170 | 98.5 | 0.58 |
| 81,000 | 280 | 180.5 | 0.64 |
| 93,000 | 325 | 214.5 | 0.66 |
| 106,000 | 370 | 245.0 | 0.66 |
| 225,000 | 780 | 521.0 | 0.67 |

1. *Draw.* Put the eight points on the axes of @fig:gnt-lab-axes, $[\eta]$ against $x$. Lay a ruler through zero and through most of the points.
2. *Compute.* Divide $[\eta]$ by $x$ in each row. Compare with the last column. In which row do your number and the printed one not agree?
3. *Three suspects.* In this row one of three numbers can be wrong: $x$, $[\eta]$ or the printed constant. Compute $M/x$ in all eight rows. Does this clear one of the suspects?
4. *The best guess.* Take the printed constant as right. What should $[\eta]$ be? Where does this point lie in your drawing?
5. *The other low row.* The row with 170 units is low too. Is this the same kind of trouble?
6. *Judge.* Write one sentence that begins with "I would look up".

:::

::: figure fig:gnt-lab-axes {fig=m1-02-datalab-empty-plot width=1}
Axes for step 1. The first and the last point are drawn for you.
:::

## Compare {#sec:gnt-table-compare}

**The row.** It is the row with 145 units. You get $66.5/145 = 0.46$, and the page says 0.66. In the other seven rows your quotient agrees with the printed one in the last digit.

**The suspects.** $M/x$ lies between 286 and 289 in every row, and in the row with 145 it is 288. The molar mass and the number of units fit together. They would be wrong only if both had been changed in step. So $x$ is cleared.

**The guess.** With 0.66 the viscosity number should be 96 mL/g. This point lies on the line (@fig:gnt-row). So it is likely that somebody had about 9.6 in the notebook and worked out the constant 6.6 from it, and that 6.65 came into the table afterwards.

::: figure fig:gnt-row {fig=m1-02-the-row-that-does-not-fit width=1}
The row with 145 units, as printed and as its own constant asks for. Seven points measured, the open one printed, and the diamond computed from the printed constant.
:::

A 9 that was read as a 6? It is tempting. Try it: 96.5 divided by 145 is 0.6655, which rounds to 0.67 and not to 0.66. So even this pretty story does not close. We do not know who made the slip, or when. It could have happened in the laboratory, in Stockholm, or when the lecture was translated and set again.

**The other low row.** With 170 units you get 0.58, and the page says 0.58. This row agrees *with itself*. It lies 12 percent below the others, and that is scatter, or a sample that was a little different. A slip is a number that contradicts its own row. A scatter is a number that contradicts only your line. The first you may ask about. The second you must keep.

**Judge.** We would write: "I would look up the viscosity number of the sample with 41,700 g/mol. I expect about 96, and I will not change the table before I have seen it."

**What stays open.** The slope of @fig:gnt-log-log is 1.01 without this row and 1.05 with it. We left the row out *after* we had seen that it does not fit. That is dangerous. We were allowed to do it because the row contradicts itself, and not because it spoils our line. If you leave out points only because they are ugly, every law comes true.

## Change one thing {#sec:gnt-table-change}

Suppose that the slip had been in the *number of units*. How would you have seen it? Let $x$ be printed as 415 in place of 145. Guess first: which of your quotients would have rung the bell?

Both. $[\eta]/x$ would be wrong, and $M/x$ would be 100 in place of 288. That is why it is good to have three numbers in a row where two would do. A table that repeats itself can be checked, and a table without a spare number has to be believed.
