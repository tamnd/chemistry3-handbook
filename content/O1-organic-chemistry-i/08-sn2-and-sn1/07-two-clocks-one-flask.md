---
title: Two Clocks, One Flask
---

**A lab on paper.** You need graph paper, a calculator with ln, twenty coins, twenty small slips of paper and an evening. No person has tested this page yet. We computed the numbers under "Compare" with a program. The numbers of the two clocks are from the paper of 1935 [@hughes1935]. Nobody repeats that work here, and nobody should at home.

## The question

In @sec:sub-two-clocks you read what the two clocks say. Now close those pages and be the judge yourself. You get the raw numbers of the two groups. Does each act of exchange turn the molecule, or half of the acts, or none?

::: lab lab:sub-two-clocks (Two clocks, one flask) {kind=data data=hughes-1935}

::: safety

- **Coins never go into the mouth,** and they stay away from small children, who can choke on them. Count them at the start and at the end.
- **Somebody has swallowed a coin or chokes on one:** call the emergency number at once. Do not make the person throw up [@poisoncontrolfirstaid2026].

:::

**The first clock.** Five runs with radioactive iodide, all brought to 0.1377 mol/L of 2-iodooctane and 0.160 mol/L of iodide at 30.0 °C. The unit is $10^{-5}$ mol of exchanged iodine in each litre and each second. The authors give the mean as 3.00 ± 0.25.

| Run | 1 | 2 | 3 | 4 | 5 |
| ---------- | ------ | ------ | ------ | ------ | ------ |
| Rate | 3.04 | 3.15 | 2.43 | 3.06 | 3.32 |

**The second clock.** One flask at 29.85 °C, with 0.0764 mol/L of 2-iodooctane, all of one hand, and 0.182 mol/L of iodide. The iodide is not radioactive. The angle is the turn of the light.

| Time, s | 0 | 248 | 620 | 925 | 1553 | 2093 | 2721 | 3227 | 5360 |
| ------- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| Angle, ° | 1.48 | 1.32 | 1.11 | 0.99 | 0.72 | 0.57 | 0.42 | 0.34 | 0.12 |

**Your work.**

1. Compute the mean of the first clock. Which of the five runs is the odd one, and what would you do with it?
2. Divide the mean by the two amounts. This gives the constant $k_2$ of @eq:sub-second-order. Then compute for the flask of the *second* clock how many acts each molecule has in one second.
3. Take the logarithm ln of each angle and draw it against the time. Lay a ruler through the points. What is the slope? After how many seconds is half of the rotation gone?
4. **Coins that are turned.** Put twenty coins in a row, all heads up, and number the places from 1 to 20. Write the same numbers on slips and put them into a bag. Draw a slip, turn the coin at this place over, and put the slip back. Do this ten times. Then write down heads minus tails. Do five rounds and take the mean.
5. **Coins that are thrown.** Do the same again, but now throw the coin at this place and put it back as it falls. Do five rounds.
6. Before you count, write down what you expect. Ten acts on twenty coins are half an act for each coin. What do @eq:sub-turned and @eq:sub-half-turned say about the excess that is left of 20?
7. Divide your slope from step 3 by the acts for each second from step 2. Which rule does the flask of 1935 follow, that of the turned coins or that of the thrown ones?
8. Write two sentences, one about what the numbers show and one about what they do not show. Which ratio would tell you that half of the acts turn the molecule?

:::

## Compare

Do your own work first.

@fig:sub-lab-run-eight has the line that step 3 asks for.

- **The first clock.** The mean is 3.00. The run with 2.43 is the odd one. The authors kept it, and so should you, for you know no reason against it. It makes the error large, and an honest error is worth more than a pretty mean.
- **Acts for each second.** The constant is $3.00 \times 10^{-5}/(0.1377 \times 0.160) = 1.36 \times 10^{-3}$ L/(mol s). With 0.182 mol/L of iodide a molecule has $2.48 \times 10^{-4}$ acts in each second, so one act in a little more than an hour.
- **The line.** The logarithms are 0.39, 0.28, 0.10, −0.01, −0.33, −0.56, −0.87, −1.08 and −2.12. The best slope is $-4.67 \times 10^{-4}$ 1/s. With a ruler anything from 4.6 to 4.8 is good. Half of the rotation is gone after $0.693/(4.67 \times 10^{-4}) = 1480$ s, or 25 minutes.

::: figure fig:sub-lab-run-eight {fig=o1-08-lab-run-eight width=1}
The run of the second clock on your paper. The points are the angles of 1935. The two dashed lines are computed from the first clock only, for two of the three ideas.
:::

- **The coins.** The turned coins should leave an excess of 7 on average, and the thrown ones an excess of 12. The two rules give 37 % and 61 % of 20, so 7.4 and 12.1. With only twenty coins the steps are not small, and this makes the little difference. Your mean of five rounds can be off by 1.5, so your two means will overlap once in a while. Then do five rounds more.
- **The ratio.** $4.67/2.48 = 1.88$. The first clock has an error of 8 %, so this is 1.88 ± 0.16. The flask follows the turned coins, as @fig:sub-lab-run-eight shows. The paper compares means of several runs and brings all of them to 30.0 °C, and it comes to 1.92.

**What can you conclude?** Within the error, each act turns the molecule. A ratio of 1 would mean that half of the acts turn it, and 0 that none does. The numbers do not show *how* the partner comes, nor what the molecule looks like in the middle of the act. For this you need the model of @sec:sub-not-shown.

There is one more limit, and it is easy to miss. The rule needs every molecule to be hit with the same chance, as the slips in the bag are. In a clear liquid this is a good guess, but the ratio does not test it.

## Change one thing

Two more flasks of the second clock have less iodide. One has 0.102 mol/L at 29.6 °C, and its slope is $-2.79 \times 10^{-4}$ 1/s. The other has 0.106 mol/L at 29.5 °C, and its slope is $-2.90 \times 10^{-4}$ 1/s. Divide each slope by two and by the amount of iodide. Do you get the constant of the first clock again? (Both give $1.37 \times 10^{-3}$ L/(mol s).) So the answer does not hang on one flask.

::: misconception mis:sub-front-door
"The newcomer pushes the old group out from its own side." In many drawings the arrow of the nucleophile lands beside the leaving group, because there is room on the paper. @fig:sub-front-door shows what this drawing claims. If it were true, the hand would stay the same after each act, and the second clock would stand still for ever. It has lost half of the turn after 25 minutes. So draw the partner on the side away from the leaving group, and fold the three other bonds over, as in @sec:sub-turn.
:::

::: figure fig:sub-front-door {fig=o1-08-error-front-door width=1}
Two drawings of the same exchange, and what each of them says about the second clock.
:::
