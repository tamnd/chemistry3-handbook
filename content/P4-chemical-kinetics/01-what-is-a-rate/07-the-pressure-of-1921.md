---
title: The pressure of 1921
---

**A lab on paper.** You need the table below and a calculator, or a spreadsheet. A program typed the numbers from pictures of the printed pages. A second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

A gauge showed Farrington Daniels and Elmer Johnston the *total* pressure in their bulb [@daniels1921]. How do you get from this one number to the amount of $\ce{N2O5}$, and what does it cost if you forget one kind of molecule?

::: lab lab:rat-pressure-with-a-pair (A gauge that counts pairs as one) {kind=data data=daniels-johnston-1921}

Do not make this substance. It is a strong oxidizer, and the brown gas that comes out of it damages the lungs. All the work here is with numbers.

**Run 26, at 55 °C.** At the start the bulb held $p_0 = 331.3$ mmHg of $\ce{N2O5}$ and nothing else. After a long time the gauge stood at 673.7 mmHg.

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

1. **Count without pairs.** Say that all $\ce{NO2}$ is single. What should the gauge show when everything has reacted? Compare with 673.7 mmHg.
2. **The quick way.** Take the signal as it is. Plot $\ln(P_\infty - P)$ against the time for the twelve points from 3 to 22 minutes, and read $k$ from the slope. Do it again with the first 8 points and with all 16.
3. **Count at the end.** At the end all $\ce{N2O5}$ is gone. The oxygen is easy. The nitrogen atoms are in singles and in pairs. Find the pressure of the pairs and of the singles, and from them $K = p(\ce{NO2})^2/p(\ce{N2O4})$ in mmHg.
4. **Take the pairs out.** For each reading compute how much $\ce{N2O5}$ has reacted, with the formula below. Plot $\ln$ of what is left and read $k$ again, for the same choices of points.
5. **The other table.** The authors print what has reacted at each time. For 3, 6, 9, 12, 22 and 38 minutes they have 72.9, 135.2, 182.8, 217.8, 285.7 and 320.0 mmHg. How far are you from them?
6. **A test from outside.** Is your $K$ believable? A table has $\Delta_\mathrm{f}G^\circ$ = 51.31 and 97.89 kJ/mol for $\ce{NO2}$ and $\ce{N2O4}$ at 25 °C, and $\Delta_\mathrm{f}H^\circ$ = 33.18 and 9.16 kJ/mol [@wagman1968]. Compute $K$ at 25 °C, carry it to 55 °C, and compare.

:::

## The formula that you need {#sec:rat-pair-formula}

Let $x$ be the pressure of $\ce{N2O5}$ that has gone, and let $\Delta = P - p_0$ be what the gauge has gained. The singles have the pressure $m$ and the pairs $d$.

Each $\ce{N2O5}$ gave two nitrogen atoms to the brown gas, so $m + 2d = 2x$. The gauge lost $x$ and gained $\tfrac{1}{2}x$ of oxygen, $m$ and $d$. Together $\Delta = m + d - \tfrac{1}{2}x$. Solve the two for $m$ and $d$:
$$ m = 2\Delta - x, \qquad d = \tfrac{3}{2}x - \Delta. $$
The balance says $m^2 = Kd$, and this is a quadratic equation for $x$. Of its two solutions the smaller one is right:
$$ x = \frac{B - \sqrt{B^2 - 4C}}{2}, \qquad B = 4\Delta + \tfrac{3}{2}K, \quad C = 4\Delta^2 + K\Delta. $$ {#eq:rat-take-out-the-pairs}

Try it at 12 minutes, with $K = 809$ mmHg. There $\Delta = 240.9$, so $B = 2177$ and $C = 427{,}019$, and $x = 218.0$ mmHg.

## Compare

Do your own work first. These are our numbers.

- **Without pairs:** the end would be at $2.5 \times 331.3 = 828$ mmHg. The gauge stopped 155 mmHg below.
- **The quick way:** it gives 0.0973 per minute for the twelve points, 0.102 for the first 8, and 0.0935 for all 16. The number depends on the points that you choose. A right line would not do that so strongly. This is the best warning that the raw signal gives you.
- **At the end:** oxygen has 165.65 mmHg. For the brown gas 508.05 are left, and it holds 662.6 mmHg worth of nitrogen atoms. So there are 154.55 of pairs and 353.5 of singles, and $K = 809$ mmHg.
- **With the pairs taken out:** the twelve points give 0.0916 and all 16 give 0.0906 per minute. The authors have 0.0909. The first 8 points give 0.0930. So another choice of points moves the number by 3 percent at the most, and before it was 9.
- **The other table.** You agree within 0.5 mmHg everywhere, except at 9 minutes. There you have 183.8 and the paper has 182.8. The printed pressure at this time does not fit its own neighbours, and 539.0 in place of 539.8 mmHg would. It is a misprint, and a calculation found it after a hundred years (P2, @lab:fas-n2o5).
- **From outside.** At 25 °C the step $\ce{N2O4 -> 2NO2}$ costs 4.73 kJ/mol of Gibbs energy and 57.20 kJ/mol of heat [@wagman1968]. This gives $K = 0.148$ bar at 25 °C. Carried to 55 °C with the constant heat, it is 1.22 bar or 917 mmHg. Your 809 is 12 percent lower.

Is 12 percent bad? Look at what it does. With 917 in place of 809, the twelve points give 0.0860. So the constant that you find for $\ce{N2O5}$ leans on a constant of another reaction, and an error of 12 percent in one makes 6 percent in the other. The two values of $K$ need not agree fully. Yours takes in all that was a little wrong at the end of the run, and the table was carried over 30 degrees.

**What the data rule out.** All $\ce{NO2}$ single: no. The end is 155 mmHg too low for it, and the gauge was read to a tenth of a millimetre.

**What they cannot rule out.** Your $K$ and your $k$ come from the same end point. If the last pressure is wrong, both are, and nothing in this run would tell you. A second run with another start would.
