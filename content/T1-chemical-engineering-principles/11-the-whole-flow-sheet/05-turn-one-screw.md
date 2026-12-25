---
title: Turn one screw
---

Now you can solve a plant with a loop, and this means that you can solve it twice. That is where it gets interesting. Change one number, go round again, and compare. The plant on your paper answers every question of the form "what if", and nothing breaks.

Try a guess first. Somebody closes the small valve of the purge halfway, so that 5 mol leave and not 10. How does the ammonia change? How does the recycle change? And which of the two changes more?

::: figure fig:wfs-plant-with-numbers {fig=t1-11-plant-with-numbers width=1}
The whole sheet for 100 mol of fresh gas: feed, loop, purge, product and heat. All that this chapter has calculated stands here in one place.
:::

## One valve {#sec:wfs-one-valve}

::: example ex:wfs-screw (Half the purge)
*The question.* In the plant of @fig:wfs-plant-with-numbers the purge goes from 10 to 5 mol. What follows?

*Round the whole.* The argon still has to leave, 1 mol. So the purge has 1 mol of argon and 4 mol of reactants. Used up: $99 - 4 = 95$ mol of reactants. Ammonia: 47.5 mol.

*Round the reactor.* 95 mol are a fifth of what enters: 475 mol. Behind the reactor 380 mol are left.

*At the split.* The purge has $1/5 = 20$ percent of argon, so stream 5 has it as well. The 380 mol are 80 percent of it: 475 mol. The recycle is $475 - 5 = 470$ mol.

*Heat.* At 25 °C 45.9 kJ leave for each mole of ammonia: $47.5 \times 45.9 = 2180$ kJ, and before it was 2066 kJ.

*Check with a round.* 470 mol come back, 376 mol of reactants and 94 mol of argon. Mix: 475 and 95. React: 380 and 95. The split sends 470/475 of it back: 376 and 94. It comes back as it went.

*Answer.* 2.5 mol more ammonia, and 80 mol more to pump.

*Look back.* The recycle grew by 21 percent, and the ammonia by 6 percent. The reactor gas has 16.7 percent of argon now, where it had 8.2.
:::

And how long does the plant need to feel it? Go round from the old recycle with the new purge, and look at the slope for the argon: it is now $470/475 = 0.989$. The argon needs more than 400 rounds until 1 percent of the error is left. So the good news comes early: more ammonia. The bad news comes late: more argon and more to pump. Whoever turns such a valve should not judge the result on the same day.

## Four screws side by side {#sec:wfs-four-screws}

One screw is a story. Four of them are a map. We turn each one by the same amount, a tenth of its value, and always only one.

::: figure fig:wfs-screw-and-answers {fig=t1-11-screw-and-answers width=1}
Each number of the plant is made one tenth larger, and the bars show what the ammonia, the recycle and the argon before the reactor do.
:::

| One tenth more of | Ammonia, percent | Recycle, percent | Argon before the reactor, percent |
| -------------------------- | --------: | --------: | -------------: |
| fresh gas | +10.0 | +10.0 | 0 |
| the share that reacts in one pass | +1.0 | $-9.4$ | +8.1 |
| the share that leaves at the split | $-0.9$ | $-2.0$ | $-7.6$ |
| argon in the fresh gas | $-0.1$ | +0.9 | +9.2 |

The numbers are changes of the value itself: the recycle goes from 390 to 353 mol in the second row, and that is 9.4 percent less.

What does the map say (@fig:wfs-screw-and-answers)? Look at the first row. More feed, more of everything. The composition does not change at all, since the plant has only got larger.

The second row is a surprise for many. A better catalyst lets a tenth more react in each pass. Does the plant make a tenth more ammonia? No, it makes one percent more. The loop had already given each molecule many chances, and nearly nothing was left to win. But the recycle gets smaller by a tenth, and with it the pump and the pipes. The better catalyst does not pay in ammonia. It pays in a smaller loop.

You see here what a loop does for the plant: it *protects* the product. The reactor may get worse by a tenth, and the ammonia hardly notices. The recycle takes the blow.

::: remark
**Small steps only.** These numbers belong to this plant and to small turns. If the share for one pass falls from 20 to 10 percent, the ammonia falls to 40.4 mol and the recycle climbs to 748 mol. Do not stretch a small answer into a large one. Go round again.
:::

## Which stream do you measure first? {#sec:wfs-measure-first}

No plant tells you its numbers. Somebody has to measure them, and each meter costs money and has an error. Where do you put the first one, and where the best one?

Ask the map. Suppose that you know each number only roughly.

| What you know, and how well | Ammonia then lies between, mol | Recycle then lies between, mol |
| ------------------------------- | --------------- | --------------- |
| fresh gas, to 1 percent | 44.6 and 45.5 | 386 and 394 |
| the share of one pass, to 10 percent | 44.4 and 45.5 | 353 and 434 |
| the share that leaves, to 10 percent | 44.6 and 45.4 | 382 and 399 |
| argon in the fresh gas, to 20 percent | 44.9 and 45.1 | 383 and 397 |

::: figure fig:wfs-what-to-measure-first {fig=t1-11-what-to-measure-first width=1}
Which meter helps with which question. The larger the disc, the more the answer depends on this number.
:::

If you want to know the ammonia, measure the fresh gas, and measure it well. One percent of error there does as much harm as ten percent in the reactor or at the split (@fig:wfs-what-to-measure-first). If you want to know how large the pump must be, the share of one pass is the number that counts.

And if you have no idea where to begin? Then begin at the large line, as always. The streams that cross it are few, and they tell you what the plant does. The recycle comes next, because it tells you *how* the plant does it.

::: example ex:wfs-who-did-it (43 in place of 45)
*The question.* One morning the plant makes 43.0 mol of ammonia, and yesterday it was 45.0. Four things may have changed: the feed, the share of one pass, the share that leaves at the split, or the argon in the fresh gas. Which one is it?

*Go round four times.* For each suspect find the value that gives 43.0 mol, and write down what else would be seen:

| If it was | The number must be | Recycle, mol | Purge, mol | Argon before the reactor, percent |
| ---------------- | ------------------ | --------: | --------: | ---------------: |
| the feed | 95.6 mol and not 100 | 373 | 9.6 | 8.2 |
| the share of one pass | 14.2 percent and not 20 | 546 | 14.0 | 6.2 |
| the share that leaves | 3.8 percent and not 2.5 | 356 | 14.0 | 5.8 |
| argon in the fresh gas | 5.4 percent and not 1 | 546 | 14.0 | 33.4 |

*Ask one meter.* The ammonia meter cannot tell the four apart, because all four give 43.0. The recycle meter can tell more: 373, 546 or 356 mol. When it shows 546, two suspects are left. Then take a sample of the gas before the reactor. With 6 percent of argon the reactor is tired, and with 33 percent the fresh gas is dirty.

*Answer.* You cannot say it from the ammonia. You need the recycle, and in one case the argon as well.

*Look back.* The rounds went *forwards* from a cause to what you would see. You used them *backwards*, from what you see to the cause. A doctor does the same, and so does the person who looks for the fault in a car.
:::

Two things to be honest about. First, we have let only one suspect act at a time. Two of them together could give any of these pictures. Second, a real plant loses gas at places that our sheet does not have, and no meter shows the exact number.

::: figure fig:wfs-check-screw {fig=t1-11-check-screw width=1}
Check question. Somebody has made one of the four numbers a tenth larger. Which one was it?
:::

::: check chk:wfs-screw
1. Answer the question of @fig:wfs-check-screw.
2. The fresh gas grows by a tenth, and the share of one pass gets a tenth smaller at the same time. What happens to the ammonia, roughly?
3. Your boss wants more ammonia from the same feed. The share of one pass is 20 percent, and the purge is 10 mol. Which of the two do you look at first?
4. Why does the composition of the gas before the reactor not change in the first row of the table?
:::
