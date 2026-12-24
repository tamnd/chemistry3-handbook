---
title: How big a purge?
---

You sit in the control room of the plant. In front of you is one small valve. It decides how much gas leaves the loop. Open it wide, and good gas goes out with the argon. Close it nearly, and the loop fills with argon. Where do you put it?

Take a guess first. The purge was 10 mol. If you halve it, do you save half of the gas that it carried away?

## One table, six plants {#sec:rec-six-plants}

We go through the nine lines of @ex:rec-loop six times. Only one number changes: how much argon the gas that leaves may have.

| Argon in the purge, percent | Purge, mol | Ammonia, mol | Recycle, mol | Used by the plant, percent | Argon before the reactor, percent |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 50 | 25.0 | 154 | 50.5 | 1.6 |
| 5 | 20 | 40.0 | 317 | 80.8 | 4.0 |
| 10 | 10 | 45.0 | 390 | 90.9 | 8.2 |
| 15 | 6.67 | 46.7 | 433 | 94.3 | 12.4 |
| 20 | 5.0 | 47.5 | 470 | 96.0 | 16.7 |
| 25 | 4.0 | 48.0 | 508 | 97.0 | 21.1 |

All rows are for 100 mol of fresh gas with 1.00 mol of argon, and for 20 percent in each pass.

::: figure fig:rec-four-curves-of-the-purge {fig=t1-05-four-curves-of-the-purge width=1 interactive=rec-purge-slider}
Four numbers of the plant against the size of the purge. To the left of about 5 mol two of the curves shoot up. In the moving version you turn the valve.
:::

Read the second and the third column from the top to the bottom. The first step, from 50 to 20 mol, brings 15 mol of ammonia. The last one, from 5 to 4 mol, brings half a mole. Now read the fourth column. The recycle grows in each step, and it does not get tired. From the third row to the last one you win 3 mol of ammonia, and 118 mol more must go round.

And your guess? With 10 mol of purge 9 mol of good gas leave, and with 5 mol only 4. So half the purge saves *more* than half of the good gas. The 1 mol of argon has to leave in both cases, and all that you save is good gas.

So there is no row that is best in everything. Small purge: little waste, a big loop, and much argon in the reactor. Large purge: a small loop, and much waste (@fig:rec-four-curves-of-the-purge). A balance cannot tell you which row to take. It gives you the table, and the table has the question in it: what is a mole of ammonia worth to you, and what does it cost to send a mole round? Chapter 12 puts prices to both.

One row can be thrown out at once. Below 1 mol the purge is smaller than the argon that comes in. Then it cannot work, even if nothing but argon left with it.

## What leaves with the argon {#sec:rec-price}

::: figure fig:rec-price-of-the-purge {fig=t1-05-price-of-the-purge width=1}
Ten moles of purge, one ring for each half mole. One mole is argon. The other nine could have been ammonia.
:::

What is the price of the purge of 10 mol? It has 1 mol of argon and 9 mol of nitrogen and hydrogen (@fig:rec-price-of-the-purge). These nine would give 4.5 mol of ammonia. With no argon at all the plant would make 49.5 mol. It makes 45.0. There is the difference.

And what would a cleaner feed be worth?

::: example ex:rec-purer-feed (Ten times less argon)
*The question.* A better gas plant delivers the fresh gas with 0.100 percent of argon in place of 1.00. The limit in the purge stays at 10 percent. What changes?

*Round the whole.* The argon that comes in is 0.100 mol. The purge is $0.100/0.10 = 1.00$ mol, ten times smaller. It carries 0.90 mol of reactants away. The feed has 99.9 mol, so 99.0 mol are used and give 49.5 mol of ammonia.

*Round the reactor.* $99.0/0.20 = 495$ mol of reactants enter, and 396 mol are left.

*At the split.* $396/0.90 = 440$ mol, and 439 of them go back.

*The plant* uses $99.0/99.9 = 99.1$ percent.

*Look back.* The purge got ten times smaller, but the recycle only grew from 390 to 439 mol. A clean feed gives you more ammonia *and* a reactor gas with the same argon. This is why a plant cares about one percent of a gas that does nothing.
:::

Does this go on? With no argon the purge would be zero, and the plant could close its loop. No feed is that clean.

## Something in the way of the good gas {#sec:rec-rescue}

::: figure fig:rec-rescue-from-the-purge {fig=t1-05-rescue-from-the-purge width=1}
A box in the purge. It parts the argon from the rest, and the good gas can go back.
:::

You can also ask in another way: must the good gas leave with the argon? The split is a branch in a pipe, and it cannot sort. But what if you put a box behind it that can? Then the purge gives its nitrogen and hydrogen back, and the argon goes out by itself (@fig:rec-rescue-from-the-purge). Such boxes exist. According to an article in Wikipedia ammonia plants take a part of their gas out and part the argon from it, and the argon is then a product that can be sold [@wikipediahaberprocess2026]. How the box works, and when it pays, is a matter for Volume T4.

You have seen this idea before. The mill in Zülpich did the same with its kidney. And look at the balance: the visitor still has to leave. You only choose what it takes along.

Now you have the steps for each loop with a visitor:

1. List what comes in. Strike out what reacts and what leaves with the product.
2. For the rest, ask how much of it the loop may bear.
3. Purge = what comes in, divided by its share in the purge.
4. Count what good things leave with it.
5. Look at the size of the recycle. If it frightens you, go back to step 2.

::: figure fig:rec-check-which-purge {fig=t1-05-check-which-purge width=1}
Check question. Two plants with the same feed stand on the curve of the recycle. Which of them would you rather own?
:::

::: check chk:rec-how-big
1. Plant A and plant B stand in @fig:rec-check-which-purge. Which one makes more ammonia, and which one needs the larger compressor?
2. The limit is 8 percent of argon in the purge. How large is the purge, and how much ammonia does the plant make from 100 mol of our feed?
3. Somebody halves the purge of a loop. What happens to the share of argon in it when the loop has come to rest?
4. The reactor gets a better catalyst and uses 25 percent in each pass. The limit of argon stays. Does the purge get smaller?
:::
