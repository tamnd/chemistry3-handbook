---
title: A Scale with a Pencil
---

You need a pencil, a ruler and paper. A pH meter with its buffers is not a thing of a kitchen, so we give you the readings. They are a model: we have made them up, with a stick that is a little old. **Not yet tested by a person.**

## Two buffers and three cups {#sec:sen-pencil}

::: lab lab:sen-two-buffers (A scale with a pencil) {kind=activity materials=none}

All cups have 25 °C. Each reading is uncertain by 1 mV.

| In the cup | pH | Reading in mV |
| --- | ---: | ---: |
| buffer | 7.00 | 3.1 |
| buffer | 4.00 | 175.9 |
| rain water | ? | see step 2 |
| lemonade | ? | 227.7 |
| baking soda in water | ? | −71.8 |

After the lemonade the stick was rinsed and put into the rain water. Somebody wrote down a number every ten seconds.

| Seconds | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| mV | 227.7 | 131.1 | 99.3 | 88.8 | 85.4 | 84.3 | 83.9 | 83.8 | 83.7 |

1. **Predict.** How many seconds after the change do you trust the reading of the rain water? Write a number down.
2. **Wait.** Draw the nine readings against the time, as in @fig:sen-lab-readings-in-time. Use the rule of @sec:sen-wait: two readings with ten seconds between them differ by less than 0.5 mV. Which reading do you take?
3. **The scale.** Draw both buffers into a graph like @fig:sen-lab-two-buffers, and draw the line. Find the slope from the numbers. How many percent of 59.16 mV is it?
4. **The cups.** Read all three pH values from your line. Then compute them. How far is your pencil from your calculator?
5. **The error.** Find the place $t$ of each cup between the buffers, and use @eq:sen-width.
6. **Who lies outside?** Mark each cup that is not between the two buffers. Which buffer would you buy for it?
7. **Too early.** What pH would you have written for the rain after 10 s? By which factor is the amount of acid wrong?

:::

::: figure fig:sen-lab-readings-in-time {fig=a3-11-lab-readings-in-time width=1}
The rain water after the lemonade (model). The first two points are drawn, and the others are for you.
:::

::: figure fig:sen-lab-two-buffers {fig=a3-11-lab-two-buffers width=1}
The empty graph for the scale. Copy it on paper with squares, or draw into the page.
:::

## Compare {#sec:sen-pencil-compare}

*Wait.* The steps are 96.6, 31.8, 10.5, 3.4, 1.1, 0.4, 0.1 and 0.1 mV. The rule is met for the first time between 50 and 60 s. So take 83.9 or a later one. We take the last one, 83.7.

*The scale.* The slope is $(175.9 - 3.1)/3.00 = 57.6$ mV for one unit of pH, 97.4 percent of the perfect one. The stick is not new, and it is good.

| Cup | pH | $t$ | $u(\text{pH})$ | Between the buffers? |
| --- | ---: | ---: | ---: | --- |
| rain water | 5.60 | 0.47 | 0.02 | yes |
| lemonade | 3.10 | 1.30 | 0.03 | no, below 4 |
| baking soda in water | 8.30 | −0.43 | 0.03 | no, above 7 |

A pencil line on squared paper gives the pH to about 0.05. Here the pencil is the largest error, and not the stick.

*Outside.* The error of the two outer cups is still small in @eq:sen-width. But this sum believes that the line is straight, and nobody has tested this below 4 and above 7. For the lemonade a buffer below 3 would help, and for the baking soda one with pH 10.

*Too early.* After 10 s the reading is 131.1 mV, and this is pH 4.78. The rain seems to have $10^{0.82} = 6.6$ times too much acid. It is the acid of the lemonade.

What can you *not* learn here? The readings follow our law, because we made them with it. Real readings jump and drift, and a real stick in rain water is slow, because this water has few ions.

## Change one thing {#sec:sen-pencil-change}

The rinsing was bad, and a drop of lemonade came into the rain water. Which readings change: the first ones, the last ones or both? How can you tell a slow stick from a dirty cup? Write down what you would do next, before you read on.

(A slow stick comes to the right value in the end. A dirty cup stands still at a wrong one. Pour a fresh cup of the same rain and read again.)
