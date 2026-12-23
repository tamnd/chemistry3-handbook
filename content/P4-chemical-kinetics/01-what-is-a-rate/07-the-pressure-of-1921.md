---
title: The pressure of 1921
---

**A lab on paper.** You need the table below and a calculator, or a spreadsheet. A program typed the numbers from pictures of the printed pages. A second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

A gauge showed Farrington Daniels and Elmer Johnston the *total* pressure in their bulb [@daniels1921]. How do you get from this one number to the amount of $\ce{N2O5}$? What does it cost if you forget one kind of molecule? And which of your numbers did nobody ever read from a gauge?

::: lab lab:rat-pressure-with-a-pair (A gauge that counts pairs as one) {kind=data data=daniels-johnston-1921}

Do not make this substance. It is a strong oxidizer, and the brown gas that comes out of it damages the lungs. All the work here is with numbers.

**Run 26, at 55 °C.** After a long time the gauge stood at $P_\infty = 673.7$ mmHg. The authors plotted their readings, drew a curve through them, and took the pressures of this table from the curve (page 56). The start is missing here, and this is no slip. Some of the gas had reacted before anybody could read a pressure. The authors say that the start "could not be observed experimentally" (page 59), and they computed it from the end.

| Time, min | $P$, mmHg | Time, min | $P$, mmHg |
| --- | --- | --- | --- |
| 3 | 424.5 | 12 | 572.2 |
| 4 | 449.0 | 14 | 589.4 |
| 5 | 471.5 | 16 | 604.0 |
| 6 | 491.8 | 18 | 616.3 |
| 7 | 509.0 | 22 | 634.0 |
| 8 | 524.8 | 26 | 646.0 |
| 9 | 539.8 | 30 | 654.5 |
| 10 | 551.3 | 38 | 664.2 |

**Your work.**

1. **The start without pairs.** Say that all $\ce{NO2}$ is single. How much $\ce{N2O5}$ must there have been, if the gauge ends at 673.7 mmHg?
2. **The quick way.** Take the signal as it is. Plot $\ln(P_\infty - P)$ against the time for the twelve points from 3 to 18 minutes, and read $k$ from the slope. Do it again with the first 8 points and with all 16.
3. **The start with pairs.** The authors took the balance of the pairs from older work of others. In our way of writing it is $K = p(\ce{NO2})^2/p(\ce{N2O4}) = 813$ mmHg at 55 °C. Find the start $p_0$ from $K$ and $P_\infty$, with the first formula below.
4. **Take the pairs out.** For each reading compute how much $\ce{N2O5}$ has reacted, with the second formula. Plot $\ln$ of what is left and read $k$ again, for the same choices of points.
5. **The other table.** The authors print what has reacted at each time. For 3, 6, 9, 12, 22 and 38 minutes they have 72.9, 135.2, 182.8, 217.8, 285.7 and 320.0 mmHg. How far are you from them?
6. **Another $K$.** Is this $K$ believable? A table has $\Delta_\mathrm{f}G^\circ$ = 51.31 and 97.89 kJ/mol for $\ce{NO2}$ and $\ce{N2O4}$ at 25 °C, and $\Delta_\mathrm{f}H^\circ$ = 33.18 and 9.16 kJ/mol [@wagman1968]. Compute $K$ at 25 °C, carry it to 55 °C, and compare. Then do steps 3 and 4 once more with your new $K$. What happens to $k$?

:::

## The formulas that you need {#sec:rat-pair-formula}

Let $x$ be the pressure of $\ce{N2O5}$ that has gone, and let $\Delta = P - p_0$ be what the gauge has gained. The singles have the pressure $m$ and the pairs $d$.

Each $\ce{N2O5}$ gave two nitrogen atoms to the brown gas, so $m + 2d = 2x$. The gauge lost $x$ and gained $\tfrac{1}{2}x$ of oxygen, $m$ and $d$. Together $\Delta = m + d - \tfrac{1}{2}x$. Solve the two for $m$ and $d$:
$$ m = 2\Delta - x, \qquad d = \tfrac{3}{2}x - \Delta. $$
*The start.* At the end all is gone, so $x = p_0$ and $\Delta = P_\infty - p_0$. Then $m = 2P_\infty - 3p_0$ and $d = \tfrac{5}{2}p_0 - P_\infty$. The balance says $m^2 = Kd$, and this is a quadratic equation for $p_0$. Of its two solutions the smaller one is right, because the larger one makes $m$ negative:
$$ p_0 = \frac{b - \sqrt{b^2 - 36c}}{18}, \qquad b = 12P_\infty + \tfrac{5}{2}K, \quad c = 4P_\infty^2 + KP_\infty. $$ {#eq:rat-start-from-the-end}

*Any other time.* Now $p_0$ is known, and $m^2 = Kd$ is a quadratic equation for $x$. Again the smaller solution is right:
$$ x = \frac{B - \sqrt{B^2 - 4C}}{2}, \qquad B = 4\Delta + \tfrac{3}{2}K, \quad C = 4\Delta^2 + K\Delta. $$ {#eq:rat-take-out-the-pairs}

Try them. With $K = 813$ and $P_\infty = 673.7$ mmHg you have $b = 10{,}116.9$ and $c = 2{,}363{,}205$, and $p_0 = 331.1$ mmHg. At 12 minutes $\Delta = 572.2 - 331.1 = 241.1$, so $B = 2183.9$ and $C = 428{,}531$, and $x = 218.0$ mmHg.

## Compare

Do your own work first. These are our numbers.

- **The start without pairs:** $673.7/2.5 = 269.5$ mmHg.
- **The quick way:** it gives 0.0973 per minute for the twelve points, 0.102 for the first 8, and 0.0935 for all 16. The number depends on the points that you choose. A right line would not do that so strongly. This is the best warning that the raw signal gives you.
- **The start with pairs:** 331.1 mmHg. The authors read 331.3 from a large drawn curve. The end then holds 354 mmHg of singles and 154 of pairs.
- **With the pairs taken out:** the twelve points give 0.0917, all 16 give 0.0908 and the first 8 give 0.0931 per minute. So another choice of points moves the number by 3 percent at the most, and before it was 9. The authors have 0.0909 for this run. It is the mean of the constants between one reading and the next. The last points hang on the start: with 331.3 in place of 331.1 mmHg, all 16 points give 0.0899.
- **The other table.** You agree within 0.6 mmHg everywhere, except at 9 minutes. There you have 183.9 and the paper has 182.8. The printed pressure at this time does not fit its own neighbours, and 539.0 in place of 539.8 mmHg would. It is a misprint, and a calculation found it after a hundred years (P2, @lab:fas-n2o5).
- **Another $K$.** At 25 °C the step $\ce{N2O4 -> 2NO2}$ costs 4.73 kJ/mol of Gibbs energy and 57.20 kJ/mol of heat [@wagman1968]. This gives $K = 0.148$ bar at 25 °C. Carried to 55 °C with the constant heat, it is 1.22 bar or 917 mmHg. That is 13 percent more than 813. With 917 the start moves to 327.5 mmHg, and the twelve points give $k$ = 0.0917 per minute, the same as before.

Did you expect this? The start and the readings go through the same $K$, and its error nearly drops out. But try to mend only half. Take 917 for the readings and keep the old start of 331.1, and the twelve points give 0.0863. That is 6 percent too low, and you did it with the better $K$. The 331.1 looks like a measured number, and it has the old $K$ in it.

::: pitfall pit:rat-computed-start (A start that nobody measured)
Compute $K$ from $p_0 = 331.3$ and $P_\infty = 673.7$ mmHg. You get 809, very near to 813, and it looks like a fine test of the pairs. It is a circle. The authors put their $K$ in to get the start, and you only take it out again. Before you test a number with a table, ask which numbers of the table were read and which were computed.
:::

**What the data rule out.** That the raw pressure is a simple sum: no. If all $\ce{NO2}$ were single, all choices of points would give one constant, and they give 0.102, 0.0973 and 0.0935.

**What they cannot tell.** The size of $K$. With any $K$ from 700 to 1100 mmHg the twelve points give the same $k$ within half a percent, and the line is nearly as straight. For $K$ you need something from outside. The authors had it: with weighed amounts of $\ce{N2O5}$ the pressure at the end was what they had computed (page 57).
