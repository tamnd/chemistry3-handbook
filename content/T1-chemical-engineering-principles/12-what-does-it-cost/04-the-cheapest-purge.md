---
title: The cheapest purge
---

How often do you go shopping for bread? If you go every day, you walk a lot. If you go once in two weeks, half of the bread gets mouldy and lands in the bin. The way costs time, and the bin costs bread. One gets smaller when the other one grows. So the best number of days is somewhere in the middle, and each family finds it without a formula.

A plant has many such middles. We take one that you know.

## The loop again {#sec:cos-loop-again}

In Chapter 5 fresh gas went into a loop: 99 mol of nitrogen and hydrogen, and 1 mol of argon. The argon has only one way out, the purge, and good gas leaves with it. You had a table with many rows. A small purge wastes little gas, but the loop gets large, and a machine must push all of it round. A large purge makes the loop small and wastes a lot. The balance closed in every row. It could not tell you which row to take.

Now it can, because each row gets a price. We need two of them:

- a price for one mole of *fresh gas*. We use it as our unit, so we call it 1.
- a price for *pumping* one mole once round the loop. We take 0.01, one percent of the price of the gas. It stands for the current and for all that must be larger when the loop is larger. This is our round number.

For 100 mol of fresh gas the account of Chapter 5 gives two numbers for each row: the good gas that is lost, and the recycle. The first costs 1 for each mole, the second 0.01.

| Argon in the purge, percent | Good gas lost, mol | Recycle, mol | Lost gas costs | Pumping costs | Sum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 19.0 | 317 | 19.0 | 3.2 | 22.2 |
| 10 | 9.0 | 390 | 9.0 | 3.9 | 12.9 |
| 15 | 5.7 | 433 | 5.7 | 4.3 | 10.0 |
| 20 | 4.0 | 470 | 4.0 | 4.7 | 8.7 |
| 25 | 3.0 | 508 | 3.0 | 5.1 | 8.1 |
| 33 | 2.0 | 576 | 2.0 | 5.8 | 7.8 |
| 41 | 1.4 | 659 | 1.4 | 6.6 | 8.0 |
| 50 | 1.0 | 782 | 1.0 | 7.8 | 8.8 |

Go down the last column. It falls, it stands nearly still, and it rises again. The lowest number is near 33 percent (@fig:cos-two-costs-one-sum).

::: figure fig:cos-two-costs-one-sum {fig=t1-12-two-costs-one-sum width=1}
Two costs and their sum, for 100 mol of fresh gas. The unit is the price of one mole of fresh gas. The lost gas falls to the right, the pumping grows, and the sum has a lowest point.
:::

In Chapter 5 we took 10 percent. It was a good number to compute with, and it is a dear one to run with: 12.9 against 7.8. For our plant with its 1000 t in a day, and with a kilomole of fresh gas at 1.15 dollars, the difference is about 8.5 dollars for each tonne. That is nearly 3 million dollars in a year, for a valve that is open too wide.

## The last bit {#sec:cos-last-bit}

Look at the lowest row again. The lost gas costs 2.0 there, and the pumping 5.8. They are not equal. Many people expect that the best point is where the two curves cross. It is not, and you see it in the picture. What *is* equal there?

Take a small step to the right, from 25 to 33 percent. You save 0.97 of gas and pay 0.68 more for pumping. The step was worth it. Take the next one, from 33 to 41 percent. You save only 0.59 and pay 0.83. This step was one too many. Between them lies the place where one more small step saves as much as it costs. There you stop.

::: theorem thm:cos-best (The best point)
Two costs depend on the same choice. One of them grows with it and the other one falls, both without jumps and corners. If their sum has its lowest value at a point that is not at an end, then at this point the last bit that the one saves is as large as the last bit that the other one costs. The slopes of the two curves are equal in size and opposite in sign.
:::

::: lean thm:cos-best
**A computer checked this.** Lean checked that at a lowest point of the sum, with a slope for each curve, the two slopes are equal in size and opposite in sign. It did not check the other way round. Slopes that balance can also belong to a highest point.
:::

*Why it must be so.* Suppose that a small step to the right saves more than it costs. Then take it, and you are cheaper. So the place where you stood was not the best one. If it saves less than it costs, take a step to the left instead. Only where both are equal can no step help.

That is all. The rule does not ask how large the two costs *are*. It asks how they *change*. And it holds for more than a purge: how thick should the wool round a hot pipe be, how wide the pipe, how many stages should a tower have? Each time something is paid to save something else, and each time you ask for the last bit.

::: example ex:cos-best-purge (Dear gas, dear current)
*The question.* Pumping one mole costs 0.5, 1 or 2 percent of the price of one mole of gas. How much argon should the purge have in each case?

*The two costs.* We write $q$ for the moles of good gas that are lost, and $r$ for the price of pumping one mole divided by the price of one mole of gas. The balance of the loop gives a recycle of $391 - 5q + 396/q$ (@exr:cos-derive-best shows it). So the sum is
$$ c(q) = q + r\left(391 - 5q + \frac{396}{q}\right) . $$ {#eq:cos-purge-cost}

*The last bit.* When $q$ grows by a little, the lost gas grows by the same little. The pumping falls by $r\,(5 + 396/q^2)$ times this little. Put the two equal: $1 = r\,(5 + 396/q^2)$. So
$$ q = \sqrt{\frac{396\,r}{1 - 5r}} . $$

*The numbers.* The purge has $q$ moles of good gas and 1 mole of argon, so its share of argon is $1/(q+1)$.

| $r$ | $q$, mol | Argon in the purge, percent |
| ---: | ---: | ---: |
| 0.005 | 1.43 | 41 |
| 0.01 | 2.04 | 33 |
| 0.02 | 2.97 | 25 |

*The answer.* Dear gas means a small $r$, and it closes the purge. Dear current means a large $r$, and it opens the purge.

*Look back.* Only the *ratio* of the two prices stands in the formula. If both prices double, the plant pays twice as much, and the best purge stays where it was.
:::

In @fig:cos-best-purge-slider you can set the two prices yourself.

::: figure fig:cos-best-purge-slider {fig=t1-12-best-purge-slider width=1 interactive=cos-purge}
The sum of both costs, now in dollars for 100 kmol of fresh gas. Change the price of the gas and the price of pumping, and watch where the lowest point goes.
:::

## The flat valley {#sec:cos-flat-valley}

How exactly must the valve be set? Compute $c$ on both sides of the best point. Between 24 and 43 percent of argon the sum is never more than 5 percent above its lowest value (@fig:cos-flat-valley). So nobody has to look for the third digit. At the lowest point the two slopes cancel, and that is why the ground is flat there.

::: figure fig:cos-flat-valley {fig=t1-12-flat-valley width=1}
How much more you pay when the purge is not at its best point. The band shows where it is less than 5 percent. The left side is much steeper than the right one.
:::

This is good news, because our account has left things out. More argon in the loop leaves less room for the gas that should react, so a real reactor gets slower. We kept its 20 percent in each pass. The machine and the vessels must be built before anybody knows the price of gas in ten years. And many plants have found a way out of the whole question: they part the hydrogen from the purge and send it back, as in Chapter 5. When a valley is flat, you can choose the side on which the *other* things are easier. Here that is the side with less argon.

But the left side is steep. At 10 percent you pay 1.66 times the lowest sum.

## The second pan {#sec:cos-second-pan}

Now an old promise. In @sec:enf-second-pan a second pan boiled with the steam of the first one, and the fresh steam fell from 823 to 416 kg in an hour. A third and a fourth pan saved less and less. "Where one stops is a question of money", we said there. So put a price on it.

::: example ex:cos-second-pan (How many pans?)
*The question.* Steam costs 30 dollars for a tonne. One more pan costs 60,000 dollars, paid over ten years at 10 percent. These are our round numbers. From how many hours in a year does the second pan pay? And the third and the fourth?

*The pan in a year.* By @eq:cos-yearly-share it is 16.27 percent of 60,000, so 9760 dollars in each year.

*The steam in an hour.* The second pan saves $823 - 416 = 407$ kg, and this is worth $0.407 \times 30 = 12.2$ dollars.

*The hours.* $9760/12.2 = 800$ hours.

*The others.* The table of @sec:enf-second-pan has 280 kg for three pans and 210 kg for four.

| Pan | Steam saved in an hour, kg | Worth in an hour, dollars | Pays from, hours in a year |
| --- | ---: | ---: | ---: |
| second | 407 | 12.2 | 800 |
| third | 136 | 4.1 | 2390 |
| fourth | 70 | 2.1 | 4650 |

*The answer.* It depends on the clock. A small kitchen that boils syrup for 300 hours in a year stays with one pan. A sugar factory that works for 2000 hours in autumn and winter takes two. A plant that runs day and night, all year, takes four or more.

*Look back.* This is the best point again, in steps. You go on as long as the *next* pan saves more than it costs. What all pans together save does not count.
:::

::: figure fig:cos-second-pan-pays {fig=t1-12-second-pan-pays width=1}
What one more pan saves in a year, against the hours of work. The grey line is what a pan costs in a year. Where a line crosses it, this pan begins to pay.
:::

Did you notice what the balance did in this section? It did not change at all. The 407 kg are from Chapter 8 and the recycle is from Chapter 5. The money came last, and it only multiplied.

::: figure fig:cos-check-lowest {fig=t1-12-check-lowest width=1}
For question 1 below. The sum of both costs before a change, and after two different changes.
:::

::: check chk:cos-purge
1. In @fig:cos-check-lowest one price has doubled in A and the other one in B. Which is which? How do you see it?
2. The price of the gas and the price of pumping both rise by a half. What happens to the best purge, and what to the bill?
3. At the best point the lost gas costs 2.0 and the pumping 5.8. A friend says: "Then we should lose more gas, until both are 3.9." What do you answer?
4. A bakery runs 300 days in a year, 10 hours a day. Would you advise it to buy a second pan for its syrup, with the numbers of @ex:cos-second-pan? And a third?
:::
