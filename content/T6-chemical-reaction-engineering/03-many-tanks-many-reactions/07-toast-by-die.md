---
title: Toast by die, tanks by ruler
---

**Not yet tested by a person.** The answers of both labs were computed. If you do one of them, tell us how far you were from the numbers.

In the first lab sixty boxes on paper are your molecules, and a die decides who becomes toast and who becomes coal. In the second one a ruler does the work of three stirred tanks.

::: lab lab:sel-toast-by-die (Stop in time) {kind=activity materials="paper 1 piece, dice 5 pieces" kit=kitchen}

**The question.** Sixty slices, and one toaster. After which round do you have the most toast? I expect round ______ and ______ pieces.

::: safety
- *No child under six years and no animal* is in the room, because a die can be swallowed or block the breath. None of the dice goes into a mouth.
- *Use whole dice* that are 12 mm wide or more, with no loose part, no magnet and no battery in them. Count them before and after, and put them away.
- *Call the emergency number at once* when somebody chokes or cannot breathe. Write it here before you start: ______
:::

**Get ready.** Draw sixty boxes on the paper, twelve columns of five, as in @fig:sel-lab-toast-by-die. An empty box is *bread*. A ring in the box means *toast*. A box filled with pencil is *coal*. Now you can throw five dice at once, one for each box of a column. With one die it works too, and takes longer. In a class two of you can share the sheet.

**One round.** Take the *toast* first, and the *bread* second.

1. Throw for each box with a ring. A 6 makes it coal, so fill it. All others stay.
2. Throw for each box that was empty when the round began. A 1, 2 or 3 makes it toast, so draw a ring. All others stay.
3. Count the three kinds, and write the numbers down.

In the first round there is no toast, so you begin with step 2.

**Play eight rounds.** Then draw three curves: bread, toast and coal against the round.

**Now the tank.** Take a new sheet with sixty empty boxes, and play the same rounds. But before each round, from the second one on, rub out a third of the rings and a third of the filled boxes, to the nearest whole number. These boxes are bread again. This is a stirred tank: a third of the mixture leaves, and fresh bread comes in. The bread that leaves changes nothing on your sheet, because other bread takes its place. A slice stays for three rounds in the mean. Play eight rounds, and take the mean of the toast in rounds 4 to 8.
:::

::: figure fig:sel-lab-toast-by-die {fig=t6-03-lab-toast-by-die width=1}
The sheet after the second round of a game that a program played. The boxes stand in columns of five, so that five dice can be thrown at once.
:::

No dice in the house? Here is one game that a program played. The first three lines are the batch, and the last line is the toast in the tank.

| Round | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| bread | 34 | 22 | 10 | 5 | 2 | 2 | 1 | 1 |
| toast | 26 | 36 | 41 | 40 | 35 | 34 | 29 | 26 |
| coal | 0 | 2 | 9 | 15 | 23 | 24 | 30 | 33 |
| toast in the tank | 29 | 37 | 35 | 37 | 39 | 32 | 37 | 35 |

## What you should find {#sec:sel-toast-find}

Cover this part until you have your curves.

::: example ex:sel-toast-by-die (The hill of the die)
*What we know.* In each round half of the bread turns to toast, and a sixth of the toast turns to coal. What do we expect after each round?

*Round 1.* $60/2 = 30$ pieces of toast.

*Round 2.* Of the 30 a sixth is lost, so 25 stay. Half of the other 30 comes in, and this is 15. Together 40.

*And so on:*

| Round | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| toast, share | 0.50 | 0.67 | 0.68 | 0.63 | 0.56 | 0.48 | 0.41 | 0.34 |
| toast, pieces | 30 | 40 | 41 | 38 | 33 | 29 | 24 | 21 |

*Look back.* The best round is the third, and the second is nearly as good. In nine games of ten the top is in one of these two, as 20,000 games of a program show.
:::

*Your numbers will differ.* In nine games of ten there are between 35 and 47 pieces of toast after round 3. If you have less than 35, look at the order of the steps. When the bread is thrown first, fresh toast can burn in the same round.

*In the tank* the toast comes to rest near 35 pieces, although each slice stays for three rounds in the mean, and three is the best round of the batch. The program had 36 in the mean of its rounds 4 to 8. Some slices leave at once as bread, and others stay until they are coal (@fig:sel-toaster-with-a-tail). Only in 3 games of 100 does the tank beat the best round of the batch.

*Where is the coal?* Look at round 3 of your batch. The coal is there already. There is no round with only toast, and nobody can stop so exactly that no slice burns.

::: lab lab:sel-stairs-of-tanks (Three tanks with a ruler) {kind=activity materials=none}

You need a sheet with squares, a ruler and a pencil. Here is the rate of an invented reaction. It is not of first order, and so the formula of @sec:sel-a-factor does not help you. Its concentration $c$ is in mol/L and its rate $r$ in mol/L per minute.

| $c$ | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $r$ | 0 | 0.40 | 0.60 | 0.72 | 0.80 | 0.86 | 0.90 | 0.93 | 0.96 | 0.98 | 1.00 |

**Draw the curve,** with $c$ on the bottom axis and $r$ on the side axis.

**One tank.** Its balance is $r = (c_\mathrm{in} - c)/\tau$. On your sheet this is a straight line. It starts at $c_\mathrm{in}$ on the bottom axis and climbs to the left. With $\tau = 0.45$ minutes it reaches the height 1 at $c_\mathrm{in} - 0.45$. Where the line meets the curve, the tank is at work.

**The row.** The feed has 1 mol/L. Draw the line, and find the point. Go straight down to the axis. There you have the feed of the next tank. Draw the next line, with the same slope. Go on until only about 10 percent of A is left.

**Count.** How many tanks do you need?
:::

::: figure fig:sel-lab-two-tanks-on-paper {fig=t6-03-lab-two-tanks-on-paper width=1}
The first two tanks on paper. Each sloping line is the balance of one tank, and all of them have the same slope. The curve is computed from the invented rate of the lab.
:::

## Stairs, and what they say {#sec:sel-stairs-find}

*The points* are at 0.60, 0.28 and 0.10 mol/L. So three tanks bring you to 90 percent, and together they have a space time of 1.35 minutes. A pencil is right within 0.02.

*One tank for the same task* works at 0.1 mol/L, where the rate is 0.40. It needs $0.9/0.40 = 2.25$ minutes. A tube needs 1.13. So the row of three is much nearer to the tube than to the tank.

*It did not work?* If your steps get wider and wider, your lines lean to the right in place of the left. If your first point is at 0.33, your lines are only half as steep as they should be.

*Change one thing.* Twice the flow runs through the same three tanks. Now $\tau$ is half as long, and the lines are twice as steep. Draw the stairs again. The levels are 0.78, 0.58 and 0.40, and only 60 percent reacts.
