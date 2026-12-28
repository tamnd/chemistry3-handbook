---
title: The price decides
---

At the top of the hill you have the most B. Is this the best place to stop? We asked how much B we get out of *one pass*. There is a better question: how much A must we *buy* for one mole of B, and what do we throw away?

## Stop early and send A back {#sec:sel-stop-early}

At 92 percent conversion only 8 of 100 molecules of A are left. It is hardly worth the trouble to fish them out. They go with the waste. But what if you stop at 50 percent? Then little B is spoiled so far. Half of A is still there, and it is too good to throw away. So take B out, and send A back to the door.

::: figure fig:sel-two-plants {fig=t6-03-two-plants width=1}
Two plants for one mole of B. The first stops at the top of the hill and throws the rest away. The second stops at half conversion, takes B and C out, and sends A back. The numbers are moles, for $k_2/k_1 = 0.1$. Not to scale.
:::

::: example ex:sel-stop-early (Was it the right question?)
*What we know.* The pair of @ex:sel-stop-at-the-top, with $k_2/k_1 = 0.1$, in a tube. Compare a stop at the top, $X = 0.92$, with a stop at $X = 0.50$. In the second plant all A that is left goes back.

*How much of the used A is B?* At the top it is 0.84. For $X = 0.5$ the tube has $k_1\tau = \ln 2 = 0.693$. By @eq:req-chain B is 0.481, and so $S = 0.481/0.5 = 0.962$.

*Per mole of B:*

| | stop at the top | stop at half, A goes back |
| --- | ---: | ---: |
| fresh A bought | 1.29 | 1.04 |
| C made | 0.19 | 0.04 |
| A thrown away | 0.10 | 0 |
| A sent back | 0 | 1.04 |
| A through the tube | 1.29 | 2.08 |
| size of the tube, in units of $1/k_1$ | 3.3 | 1.4 |

*Look back.* The second plant throws away 0.04 mol for each mole of B, and the first one 0.29. That is seven times less. And its tube is smaller, although more runs through it, for it does not work with thin A at the end.
:::

::: figure fig:sel-thrown-away {fig=t6-03-thrown-away width=1}
What the two plants of @ex:sel-stop-early throw away for one mole of B. In the second one only C is left.
:::

So why does not every plant do this? Because the second plant has one more box, and we have drawn it as if it cost nothing. *Taking B out of a mixture costs energy*, and all that runs through the tube must run through this box: 2.08 mol for each mole of B in place of 1.29. Volume T2 tells what separations cost.

## Where to stop then? {#sec:sel-where-to-stop}

Let us give the box a price. We measure it by the price of A: to part one mole of the outlet costs the share $q$ of what one mole of A costs. For a mole of B we buy $1/S$ mol of A, and we send $1/(XS)$ mol through the box. So one mole of B costs
$$ \frac{1}{S}\left(1 + \frac{q}{X}\right) $$ {#eq:sel-price}
in units of the price of A. A small $X$ makes the first factor good and the second one bad. In between is a best stop.

| Price of the box, $q$ | 0.01 | 0.05 | 0.1 | 0.2 | 0.5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| best conversion | 0.34 | 0.56 | 0.66 | 0.75 | 0.83 |
| cost of a mole of B | 1.05 | 1.14 | 1.23 | 1.38 | 1.79 |

If the box is cheap, stop early. If it is dear, go on. But look at the last column. Even when the box costs half as much as A itself, you stop at 83 percent and not at the 92 of the hill. *With a way back, the top of the hill is never the best stop.* It was the answer to a question that knew only one pass.

These are invented prices, and a real sum has more lines: the heat, the vessel, the work of people. One line is easy to forget. C must go somewhere. Someone has to burn it, clean it or store it, and this is why less C is worth more than the price of the A in it. Volume T1 has the whole sum of a plant (Chapter 12 there).

## Three questions, in this order {#sec:sel-three-questions}

When you choose a vessel for more than one reaction, ask in this order.

1. *What are the orders?* For roads side by side they tell you if the level of A should be high or low.
2. *What is the ratio?* For steps in a row $k_2/k_1$ tells you how high the hill is and where you stand on it.
3. *What is the price?* It tells you how far from the top you should stop, and whether a way back pays.

The size of the vessel comes after these three. In Chapter 1 it came first, because there was only one reaction.

::: check chk:sel-price
1. In @fig:sel-two-plants the second plant needs less volume and buys less A. What does it need more of?
2. The box gets ten times cheaper, because somebody finds a better membrane. In which direction does the best conversion move?
3. Somebody finds a buyer for C. Which of the numbers in @ex:sel-stop-early now needs a new look?
:::
