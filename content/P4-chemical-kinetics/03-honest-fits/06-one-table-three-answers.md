---
title: One table, three answers
---

**A lab on paper.** You need the table below and a spreadsheet. A program typed the numbers from pictures of the printed pages. A second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

How much of the difference between the notes is statistics, and how much is chemistry? And what would *you* write under this table?

::: lab lab:hon-one-table-three-answers (One table, three answers) {kind=data data=daniels-johnston-1921}

Do not make this substance. It is a strong oxidizer, and the brown gas that comes out of it damages the lungs. All the work here is with numbers.

**Run 26, at 55 °C.** $P$ is the pressure in the bulb, and $x$ is the $\ce{N2O5}$ that has reacted, both in mmHg, as the paper prints them (page 63). At the end the gauge stood at 673.7, and the authors computed that $x$ ends at 331.3.

| Time, min | $P$ | $x$ | Time, min | $P$ | $x$ |
| --- | --- | --- | --- | --- | --- |
| 3 | 424.5 | 72.9 | 12 | 572.2 | 217.8 |
| 4 | 449.0 | 95.0 | 14 | 589.4 | 236.4 |
| 5 | 471.5 | 115.9 | 16 | 604.0 | 252.2 |
| 6 | 491.8 | 135.2 | 18 | 616.3 | 265.9 |
| 7 | 509.0 | 151.9 | 22 | 634.0 | 285.7 |
| 8 | 524.8 | 168.0 | 26 | 646.0 | 299.3 |
| 9 | 539.8 | 182.8 | 30 | 654.5 | 309.0 |
| 10 | 551.3 | 195.7 | 38 | 664.2 | 320.0 |

**Your work.**

1. **The plain line.** Compute $c = 331.3 - x$ and $\ln c$. Let the sheet draw the line of least squares through all 16 points. Write down $k$, and plot the residuals.
2. **Earned votes.** Give each point the weight $w = c^2$. Your sheet may have no button for this, so use the two sums under the lab. Write down $k$ again.
3. **The end as a question.** Repeat step 2 with the end 329, 330, 331, 332 and 333. For each end go back from the line to the curve, and add up the squares of the gaps, $Q$. Plot $Q$ against the end. Where is the lowest place?
4. **An interval.** Put a parabola through the three lowest points of step 3. How far can the end go until $Q$ has grown by one part in 13? Which values of $k$ belong to these ends?
5. **The mistake in the chemistry.** Do step 1 with the raw pressure: the line of $\ln(673.7 - P)$ for the 12 points from 3 to 18 minutes. Then do it for the same 12 points with $\ln c$. Write down the two constants and their $r^2$.
6. **Your report.** Write the six lines of @alg:hon-report for this one run. Decide on one $k$ and one ±, and say what is in it.

:::

## The sums for a weighted line {#sec:hon-weighted-line}

The points are $(t_i, y_i)$ with the weights $w_i$. First take the weighted means $\bar{t} = \sum w_i t_i/\sum w_i$ and $\bar{y} = \sum w_i y_i/\sum w_i$. Then the slope is
$$ B = \frac{\sum w_i\,(t_i-\bar{t})(y_i-\bar{y})}{\sum w_i\,(t_i-\bar{t})^2}, $$ {#eq:hon-weighted-slope}
and the line goes through $(\bar{t}, \bar{y})$. With equal weights this is the line that you know (@eq:fit-slope). In step 2 the weighted mean of the times is 6.6 minutes. With equal votes it is 14.25. The fit has moved its centre to the place where the information is.

::: figure fig:hon-lab-table-1921 {fig=p4-03-lab-table-1921 width=1}
What the table holds. The pressure is what the gauge gave, the reacted part was read from a second drawn curve, and the end was computed. Three columns with three histories.
:::

## Compare

Do your own work first. These are our numbers.

- **The plain line:** $k$ = 0.0900 ± 0.0003 per minute. The residuals begin with six plus signs, go on with nine minus signs, and end with one large plus.
- **Earned votes:** 0.0914 ± 0.0002.
- **The end as a question:** for the ends 329, 330, 331, 332 and 333 the sums $Q$ are 2.9, 1.5, 2.2, 4.9 and 9.4 mmHg², and $k$ is 0.0933, 0.0925, 0.0916, 0.0908 and 0.0899.
- **An interval:** the parabola has its lowest place at 330.2 mmHg with $Q$ = 1.50. It grows by one part in 13 when the end moves by 0.34 mmHg. The constant is 0.0923 there and moves by 0.0003.
- **The mistake in the chemistry:** the raw pressure gives 0.0973 and the same 12 points with the pairs taken out give 0.0914. The two $r^2$ are 0.9994 and 0.99995.

So the spread of the four notes has two parts. From 0.0900 to 0.0923 it is statistics: votes and an end. That is 2.5 percent. From 0.0914 to 0.0973 it is chemistry: 6.5 percent, and no fit in the world will find this for you. The residuals of note 4 give a hint, with a bow of three plus, six minus and three plus. But you must know about the pairs to understand it.

::: pitfall pit:hon-nine-minutes (The point at nine minutes)
In all fits that respect the early points, the largest residual is at 9 minutes, −0.8 mmHg. The gain in pressure that the paper prints for this time fits 539.0 and not 539.8. It is a misprint, or a slip of the authors (@sec:the-pressure-of-1921). Leaving the point out moves $k$ from 0.0914 to 0.0913. A good fit does not hang on one point, and a good reader finds the point anyway.
:::

**What the data rule out.** An order of zero or two, by a factor of forty in the residuals. A constant below 0.090 or above 0.094 per minute for this bulb, as long as the pairs are right.

**What they cannot tell.** The end, better than to about half a millimetre. And whether another bulb would give the same constant. For that you need another bulb.
