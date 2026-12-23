---
title: The iodide of 1899
---

**A lab on paper.** You need the table of this section and a calculator, or a spreadsheet. A program typed the numbers from pictures of the printed pages, and a second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

Is each step balanced by its own way back? Max Bodenstein measured the three numbers that you need for an answer, each by itself: the way forward, the way back, and the balance [@bodenstein1899]. How well do they fit? And when they do not fit well, whose fault is it?

::: lab lab:ste-the-iodide-of-1899 (One constant, found in two ways) {kind=data data=hydrogen-iodide-1899}

Do not repeat this experiment. Hot closed glass with hydrogen in it can burst, and hydrogen iodide and iodine attack the eyes and the lungs. All the work here is with numbers.

**The numbers.** The first constant is for the way forward, from hydrogen and iodine. The second one is for the way back. Both count how fast HI changes. The unit of concentration is that of a gas at 0 °C and 1 atm (1/22.414 mol/L), and the unit of time is the minute. The last column is the part of the HI that is split at the balance, $\alpha$.

| $t$, °C | $T$, K | $k$ forward | $k$ back | $\alpha$ |
| --- | --- | --- | --- | --- |
| 508 | 781 | 3.58 | 0.1059 | 0.2408 |
| 443 | 716 | 0.375 | 0.00670 | 0.2198 |
| 427 | 700 | 0.172 | 0.00310 | 0.2157 |
| 410 | 683 | 0.0659 | 0.00137 | 0.2100 |
| 393 | 666 | 0.0379 | 0.000588 | 0.2058 |
| 374 | 647 | 0.0140 | 0.000230 | 0.2010 |
| 356 | 629 | 0.00676 | 0.0000809 | 0.1946 |
| 302 | 575 | 0.000353 | 0.00000326 | 0.1815 |
| 283 | 556 | 0.000119 | 0.000000942 | 0.1787 |

**Your work.**

1. **The balance.** Show that $K = 4(1 - \alpha)^2/\alpha^2$ for $\ce{H2 + I2 <=> 2HI}$, and compute it for each row.
2. **The second way.** Multiply the constant of the way back with $K$. This is the forward constant that detailed balance demands.
3. **The ratio.** Divide the result of step 2 by the measured forward constant. Draw the nine ratios against the temperature. What would you see if all were perfect?
4. **A trend?** Take the mean of the ratios from 781 to 629 K, and of the two at 575 and 556 K. Is the difference larger than the scatter?
5. **The slope.** Draw $\ln k$ of the way forward against $1/T$, and get the barrier from the slope.
6. **A furnace that is wrong.** At 575 K the ratio is too small. By how many kelvin must one of the two baths be off to explain this by itself? A constant with the slope $E$ changes by the part $E/(RT^2)$ for each kelvin.

:::

::: figure fig:ste-data-lab {fig=p4-04-data-lab-1899 width=1}
For the comparison, after your own work. Left, the forward constant found in two ways. Right, the ratio of the two. The dashed line at 1 is detailed balance.
:::

## Compare

Do your own work first. These are our numbers.

- **The balance.** Of 1 mol HI the part $1 - \alpha$ is left, and $\alpha/2$ of each element is there. So $K = (1-\alpha)^2/(\alpha/2)^2$. The nine values are 39.8, 50.4, 52.9, 56.6, 59.6, 63.2, 68.5, 81.3 and 84.5.
- **The second way** gives 4.21, 0.338, 0.164, 0.0776, 0.0350, 0.0145, 0.00554, 0.000265 and 0.0000796.
- **The ratio** is 1.18, 0.90, 0.95, 1.18, 0.92, 1.04, 0.82, 0.75 and 0.67.
- **The trend.** The first seven have the mean 1.00 with a standard deviation of 0.14. The two cold ones have the mean 0.71. That is two standard deviations below, twice. It is more than one likes to call chance.
- **The slope.** The constant changes by more than four powers of ten along this line, and the line is straight. Bodenstein has a tenth temperature, 599 K, with 0.00146. All ten points give $165.5 \pm 2.2$ kJ/mol. With your nine points you get 165.7.
- **The furnace.** At 575 K the slope of 165.5 kJ/mol means 6.0 percent for each kelvin. The ratio 0.75 needs 29 percent on a logarithmic scale, so the baths would have to differ by nearly 5 K.

What did Bodenstein say? He saw it. He writes that the agreement is within the error down to about 356 °C, and that below it the numbers differ by up to 35 percent. He blames errors of the temperature and the high concentration of iodine in these bulbs. He concludes that the relation between the balance and the two constants is confirmed as well as so difficult an experiment allows [@bodenstein1899, pages 311 and 312].

::: pitfall pit:ste-printed-mean (A printed mean can hide a slip)
The paper prints all 45 runs of the way forward, with the amounts at the start and at the end. We put each run through the rate law. In 37 runs the printed amounts and the printed constant fit together. In 8 they do not, by more than 5 percent. Four of these are at the low temperatures, and with them put right the mean at 599 K is 0.00120 in place of 0.00146. The slope changes by less than 1 kJ/mol. We do not know if the slip is in the amounts, in the calculation or in the print. When a paper prints its runs, you can ask. When it prints only the mean, you cannot.
:::

**What the data rule out.** That forward and back are two free constants. Both change by a factor of more than 30,000 over this range, and their ratio follows $K$ within 33 percent all the way.

**What they cannot tell.** If the drift at the cold end is chemistry or furnace. And they are silent about the steps. If the reaction goes through iodine atoms, the same ratio comes out, because each step of that list is balanced too (@sec:what-a-law-cannot-say).
