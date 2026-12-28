---
title: Forty counters and a year of a plant
---

**Not yet tested by a person.** Both labs were planned at a desk. The first was played twenty thousand times by a computer, and no hand has done it yet. The second has an invented record. If you do one of them, tell us what you found, also when it was something else.

## Counters that multiply {#sec:fgt-lab-question}

A tank with cells is hard to believe. Can a small change of the flow make the difference between a full tank and an empty one? You can find out on a table. Each cell is a card counter with a cross on one side. It doubles when it falls with the cross up. There is food for twenty cells in each round, and no more.

Guess first. You carry off a third of the counters in each round. Will there be any left after ten rounds? And with a half?

::: lab lab:fgt-counters-washed-out (Forty counters and a flowing tank) {kind=activity materials="card-counter 40 pieces, paper 1 piece" kit=models,kitchen}

You need 40 card counters of thick card, 2 cm wide or more, with a cross drawn on one side. An adult cuts them before the lab. It takes about 40 minutes. Nothing is grown and nothing is mixed. No child under six years and no animal is in the room, because a small child can choke on a counter. Count the counters at the end, so that none is left on the floor.

::: figure fig:fgt-lab-counters-washed-out {fig=t6-13-lab-counters-washed-out width=1}
One round of the game. Toss, add one counter for each cross, count, and take the outflow away.
:::

1. Put 20 counters on the paper. This is the tank. The others are the store.
2. *Grow.* Toss the counters of the tank, but never more than 20 of them. For each cross that you see, add one counter from the store. The counters above 20 find no food, and they wait. If the store is ever empty, mark the missing ones on the paper.
3. *Flow.* Count all that are in the tank. Take a quarter of them out and put them into the store. If the number does not divide by four, round up. So of 30 counters 8 go out.
4. Write down how many are left. Do ten rounds.
5. Begin again with 20 counters, and take out a *third* in each round.
6. Begin a third time, and take out a *half*.

| round | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :--- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| a quarter goes | 20 | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
| a third goes | 20 | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
| a half goes | 20 | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |

Draw the three rows as three lines in one picture, with the round across.
:::

## What you should find {#sec:fgt-lab-find}

Cover this part until you have three lines.

A counter falls with the cross up in half of the tosses. So as long as there is food for all, 20 counters become 30, on average. That is a factor of 1.5 in each round.

- *A quarter goes.* Three quarters stay, and $1.5\times0.75 = 1.13$. That is more than one, so the crowd grows, until the food stops it. In most games there are 24 to 31 counters at the end.
- *A half goes.* $1.5\times0.5 = 0.75$. Each round takes a quarter of what was there. After 20 come about 15, 11, 8, 6 and 4. In two of three games the tank is empty after ten rounds.
- *A third goes.* $1.5\times\tfrac{2}{3} = 1$. This is the last flow, exactly at the edge. Here it is chance that decides. In most games there are 11 to 20 counters at the end, and the rounding pulls them slowly down.

So between "nearly full for ever" and "empty" lies a step from a quarter to a half. *The counters do not know the flow. They only double as they can.*

Look also at the *speed* of the end. In the half game the first round takes five counters, and the last ones go one at a time. A tank does not empty with a bang. Its cells become fewer by the same share in each hour. For the eye most of it happens long before the last cell is gone.

What is different in a real tank? There the number of cells is huge, so chance has no say. And the food does not stop at a sharp edge of twenty. It gets scarce little by little, as in @fig:fgt-growth-and-dilution.

## Change one thing {#sec:fgt-lab-change}

*The richer feed.* Let up to 30 counters be tossed in each round, and take a half out again. Predict first. Does the richer food save the tank?

It does not. More food helps only if food is what they lack. In the half game there is always enough for all, and still they go. *Against washout helps only faster growth, or less flow.*

*The one that came back.* When the tank of the half game is empty, go back to a quarter. Toss as long as you like.

## A year of a plant {#sec:fgt-year-question}

For the second lab you are the new engineer in a plant. The old one has left a table with fourteen rows, one every four weeks. The product is made in a tube with a catalyst, and the reaction is of first order. She has written on the margin: "Runs like a clock. Nothing to report until October." Everything in this record is invented.

| day | flow, % | temperature, K | conversion, % |
| --: | --: | --: | --: |
| 0 | 100 | 600 | 95.0 |
| 28 | 100 | 602 | 94.4 |
| 56 | 100 | 607 | 94.6 |
| 84 | 100 | 611 | 95.3 |
| 112 | 110 | 618 | 94.4 |
| 140 | 110 | 622 | 95.1 |
| 168 | 110 | 626 | 94.6 |
| 196 | 100 | 626 | 94.8 |
| 224 | 100 | 644 | 94.4 |
| 252 | 100 | 649 | 94.6 |
| 280 | 100 | 650 | 93.5 |
| 308 | 100 | 650 | 91.5 |
| 336 | 100 | 650 | 89.7 |
| 364 | 100 | 650 | 86.2 |

650 K is the highest temperature that the steel of the tubes allows. The barrier of the reaction is 80 kJ/mol.

Read it once more and predict. When did the trouble begin? Did anything special happen in this year?

::: lab lab:fgt-a-year-of-a-plant (Runs like a clock) {kind=activity materials="paper 1 piece" kit=kitchen}

You need a calculator or a spreadsheet, and squared paper. It takes an hour.

::: figure fig:fgt-lab-invented-plant {fig=t6-13-lab-invented-plant width=1}
What the old engineer saw: the conversion of the plant, and below it the temperature. The record is invented.
:::

1. *The chances.* For each row compute $-\ln(1 - X)$. This is $a\,k\tau$ on that day (@eq:fgt-conversion-of-the-day).
2. *The flow.* With more flow $\tau$ is shorter. Multiply by the flow, with 1.00 for 100 percent and 1.10 for 110 percent. Now all rows are for the same flow.
3. *The temperature.* Compute how much faster the reaction is than at 600 K:
$$ f = \exp\left[\frac{80\,000}{8.314}\left(\frac{1}{600} - \frac{1}{T}\right)\right] . $$
Divide by it. Now all rows are for the same temperature.
4. *The activity.* Divide by the value of day 0. What you have now is $a$.
5. Draw $\ln a$ against the day. If @eq:fgt-fading holds, the points lie on a straight line, and its slope is $-k_\mathrm{d}$.

Do the rows for the days 0, 112, 196, 224 and 364 by hand, also if a spreadsheet does the rest.

:::

## Compare {#sec:fgt-year-compare}

| day | $-\ln(1-X)$ | times flow | $f$ | $a$ | $\ln a$ |
| --: | --: | --: | --: | --: | --: |
| 0 | 3.00 | 3.00 | 1.00 | 1.00 | 0.00 |
| 112 | 2.88 | 3.17 | 1.60 | 0.66 | −0.41 |
| 196 | 2.96 | 2.96 | 1.95 | 0.51 | −0.68 |
| 224 | 2.88 | 2.88 | 2.99 | 0.32 | −1.13 |
| 364 | 1.98 | 1.98 | 3.43 | 0.19 | −1.65 |

*The death began on the first day.* The points lie on a straight line from the start, with a half-life of about 200 days. The even conversion was the work of the operators, who turned up the heat by about four degrees every month. By day 196 half of the activity was gone, and the sheet still said 94.8.

*Something happened between day 196 and day 224.* There the line has a step. Before and after it the slope is the same. At the step the activity fell from 0.51 to 0.32, that is to 0.63 of what it was, within four weeks. Fading would explain 0.91. A steady death does not make a step. *Something came with the feed.* The temperature shows it as well, if one knows where to look: 18 degrees in one month, after about four in each month before.

*And October?* On day 252 the plant reached its 650 K. From there on nothing was left to turn, and the conversion showed what the catalyst did. The sheet that "ran like a clock" had hidden it for eight months.

## Change one thing {#sec:fgt-year-change}

*Without the bad month.* Suppose that the step had not come. At 650 K the plant can hold 95 percent down to $a = 0.29$. When would this have been? With a half-life of 200 days it is day $200\times\ln(1/0.29)/\ln 2 = 357$. So the bad month cost about a hundred days.

*Another barrier.* Compute the table again with 100 kJ/mol instead of 80. The points still lie nearly on two lines, but the half-life comes out shorter. The record cannot tell you which barrier is right. You need a measurement for it, on fresh catalyst.

::: note {for=teachers}
Give the table to one half of the class without steps 1 to 5, and let them write one sentence for the owner of the plant. Read these sentences aloud before the other half shows its line. The talk about them is the lesson: which number should stand on the first page of a report?
:::
