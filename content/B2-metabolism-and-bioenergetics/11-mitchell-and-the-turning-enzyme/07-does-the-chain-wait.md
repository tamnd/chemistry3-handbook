---
title: Does the Chain Wait for the Wheel?
---

If the wheel stands still, H⁺ cannot come back. Then the crowd outside grows until the pumps can no longer push against it. So a chain should *wait* when there is no ADP. Does it? Here are measured numbers.

::: lab lab:mtc-oxygen-to-atp (Does the chain wait for the wheel?) {kind=data data=B2/oxygen-and-atp}

Damien Roussel and Yann Voituron measured mitochondria from the liver of toads [@roussel2020]. A toad has no heating. Its liver is as warm as the day, and so they measured at three temperatures. The food was succinate, which comes in at Complex II. You need a pencil and nothing else.

All numbers are for one minute and one milligram of protein. Oxygen is counted in *atoms*. After the ± stands the standard error of the mean of five preparations.

| | 20 °C | 25 °C | 30 °C |
| --- | ---: | ---: | ---: |
| oxygen without ADP, nmol O | 3.9 ± 0.4 | 5.2 ± 0.7 | 7.0 ± 1.0 |
| oxygen with ADP, nmol O | 12.8 ± 1.7 | 16.5 ± 2.5 | 21.1 ± 2.7 |
| ATP made, nmol | 13.6 ± 1.9 | 16.4 ± 2.3 | 20.7 ± 3.3 |

1. *Guess.* Before you compute: with a wall without any hole, what should stand in the first row?
2. *The waiting.* How many times faster does the chain run when ADP comes?
3. *The simple ratio.* Divide the ATP by the oxygen of the second row. This is a P/O ratio at full work.
4. *The limit.* What is the largest ratio for succinate, with a ring of eight teeth? Which part of the H⁺ did not make ATP?
5. *A second way.* Subtract the first row from the second one. Divide the ATP by this *extra* oxygen.
6. *Which is right?* What do you assume about the leak when you subtract the whole first row? Is it as large at work as at rest?
7. *Warm and cold.* By which factor does each row grow from 20 to 30 °C? Which one grows the most?
8. *Careful!* Somebody says: "These numbers prove that H⁺ joins the two." Do they? What would the molecule X have done?

:::

::: figure fig:mtc-lab-toad {fig=b2-11-yield-of-toads width=1}
An empty graph for the table: ATP upwards, oxygen to the right. Put in two points for each temperature, one without ADP and one with it, and join them. The grey line is the limit for a closed wall.
:::

## Compare {#sec:mtc-toad-compare}

**The guess.** Zero, or nearly so. If no H⁺ comes back, the pumps get stuck. The first row is not zero, so H⁺ gets back beside the wheel. *That is the leak, in measured numbers.*

**The waiting.** 3.3, 3.2 and 3.0 times faster. The paper gives 3.14, 3.15 and 3.05. Why not the same? The authors took the quotient for each preparation and then the mean. You had only the means. The mean of quotients is not the quotient of means.

**The simple ratio.** 1.06, 0.99 and 0.98 ATP for one atom of oxygen.

**The limit.** $\ce{QH2}$ lifts six H⁺, and one ATP costs 3.67. That is 1.64. With 1.06 a share of $1 - 1.06/1.64 = 35$ percent of the H⁺ went another way. At 25 and at 30 °C it is 39 and 40 percent.

**The second way.** The extra oxygen is 8.9, 11.3 and 14.1. That gives 1.53, 1.45 and 1.47, near to the limit. The paper finds the same with more points, from the slope of a line: 1.53 ± 0.13, 1.47 ± 0.07 and 1.47 ± 0.11.

**Which is right?** The two answer different questions. The first one asks what the toad *gets*. The second one asks what the *wheel* does, if the leak were always as large as at rest. But at work the crowd outside is smaller, so less leaks. The second way subtracts too much, and the ratio of wheel and carriers without a leak lies a little lower than 1.5. Between the two numbers lies the answer, and not on either of them.

**Warm and cold.** Oxygen without ADP grows 1.8 times, with ADP 1.65 times, and the ATP 1.5 times. The leak grows the most. A warm toad pays more for the same ATP. Can you say so from the three slopes, too? No: 1.53 ± 0.13 and 1.47 ± 0.11 cannot be told apart.

**Careful.** No, they do not prove it. With a molecule X the chain would wait as well, namely for an empty X. The table shows that food and ATP are *coupled*, and that some of the coupling is lost. What joins them is not in the table. For that you need the four claims together, and above all the acid bath, where no chain ran.

Another group measured trout. With a mixture of three foods they found 1.37 ATP for one atom of oxygen in the liver, where the limits are 2.73 and 1.64 [@salin2016]. No animal reaches the limit, and none exceeds it. That is what a limit is for.

**What it shows and what it does not.** These mitochondria were outside the toad, with much food and much ADP. Inside a toad that sits in the grass the wheel works at some speed between the two rows. How much of its food goes into the leak there, nobody can read from this table.
