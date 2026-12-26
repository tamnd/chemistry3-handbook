---
title: The acid of 1970
---

**A lab on paper.** You need the table below, a calculator and graph paper, or a spreadsheet. A program took the numbers out of the report and tested them against the equation that the report prints. No person has compared them with the paper yet.

## The question

Up to which concentration may you trust the line of the square root? A law with no end marked on it is half a law. Here you find the end yourself, and you decide what "trust" means.

::: lab lab:mob-hcl-of-1970 (Where does the line end?) {kind=data data=hamer-dewane-1970}

These are nine rows for hydrochloric acid at 25 °C [@hamer1970, page 24]. The report has them from a smooth curve through the measurements of many laboratories.

| $c$, mol/L | $\Lambda$, $10^{-4}$ S m²/mol |
| --- | --- |
| 0.0001 | 424.5 |
| 0.0005 | 422.6 |
| 0.001 | 421.2 |
| 0.005 | 415.7 |
| 0.01 | 411.9 |
| 0.05 | 398.9 |
| 0.1 | 391.1 |
| 0.5 | 360.7 |
| 1.0 | 332.2 |

**Your work.**

1. Make a new column with $\sqrt{c}$.
2. Draw $\Lambda$ against $\sqrt{c}$. Leave room at the left edge.
3. Lay a line through the first three points, with a ruler or by the method of least squares. Write down its height at $c = 0$ and its slope.
4. Compute for each row what the line says, and subtract the value of the table. Write the differences into a column.
5. Decide which difference you still accept. Give a reason for your number, and mark the last row that passes.
6. Do step 3 again with all nine points. How far does the height at $c = 0$ move?

:::

Do your own work first. @fig:mob-data-residuals-1970 and the next lines have our results.

## Compare

Our line through three points is $\Lambda = 426.0 - 152.7\sqrt{c}$, with $\Lambda$ in $10^{-4}$ S m²/mol and $c$ in mol/L. The next table has the differences.

| $c$, mol/L | the line says | the table says | difference |
| --- | --- | --- | --- |
| 0.005 | 415.2 | 415.7 | −0.5 |
| 0.01 | 410.8 | 411.9 | −1.1 |
| 0.05 | 391.9 | 398.9 | −7.0 |
| 0.1 | 377.7 | 391.1 | −13.4 |
| 0.5 | 318.1 | 360.7 | −42.6 |
| 1.0 | 273.3 | 332.2 | −58.9 |

::: figure fig:mob-data-residuals-1970 {fig=p7-01-data-residuals-1970 width=1}
What the line of the first three points says, minus the value of the table. The grey band is half a percent of $\Lambda$. The points leave it between 0.01 and 0.05 mol/L. Data from Table 11 of [@hamer1970], a work of the United States government.
:::

**Where is the end?** With half a percent as the limit, 0.01 mol/L passes and 0.05 does not. With a tenth of a percent the end comes before 0.005. Each answer is right for its purpose. If you want $\Lambda^\circ$, be strict. If you want to know how a dirty river conducts, be generous.

**What the theory adds.** Lars Onsager's theory of the ion cloud says that the slope for this acid must be 158.6, and the report uses it [@hamer1970, Table 12]. Our three points gave 152.7. So even they were a bit past the pure law. Chapter 3 has the reason for the root.

**The differences all have one sign.** Errors of a measurement would jump up and down. These go one way and grow, so they are not errors. The line has left out something. At higher concentrations the ions have less trouble with each other than the root says.

**All nine points.** The line becomes $422.7 - 90.7\sqrt{c}$. Its height is wrong by 3.3, although each point had a voice. The points far out are the many and the loud ones. So choose the range of a law before you fit it.

## Change one thing

- Draw $\Lambda$ against $c$ and not against $\sqrt{c}$. Try to find $\Lambda^\circ$ with a ruler. What goes wrong?
- Suppose that the first value is 424.6 and not 424.5. How far does your height at $c = 0$ move? This tells you how much the last digit of the thinnest solution is worth.
- The table of the report goes on to 6.5 mol/L. The file in the folder of this book has all rows. Look for the concentration at which $\kappa$ is largest.
