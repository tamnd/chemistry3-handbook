---
title: Three Boxes
---

## A level that stands still {#sec:fre-lab}

**Not yet tested by a person.** An AI agent wrote this lab, and nobody has done it yet. If you do it, tell us what you found and where the text was unclear.

*Can a level stand still while everything moves?* You will play a cell with small squares of paper. First the cell is closed, and then it is open. The rules of the game are the same both times. Only the borders are different.

:::: lab lab:fre-flow-and-rest (Three boxes, closed and open) {kind=home kit=kitchen materials=none}

You need 60 squares of paper, about as large as a thumbnail, a sheet of paper, scissors and a pencil. An adult cuts the squares. A child cuts only beside an adult. The lab takes half an hour. Read the rules for all labs of this volume first (@sec:b2-rules).

::: safety

- **Small pieces.** Paper squares can get into a small mouth. No child under six and no animal is in the room. Count the 60 squares before the lab and again after it.
- **Scissors are sharp.** Cut on a table and away from the fingers.
- **Nothing is eaten or heated,** so you need no safety glasses.
- **Throw away:** the squares and the sheet go into the paper bin, or into an envelope for the next time.
- **If somebody has swallowed a square and coughs or breathes badly,** call the emergency number of your country at once (@sec:b2-first-aid).

:::

1. **Draw** three large boxes on the sheet, and write A, B and C on them (@fig:fre-lab-boxes). Put 30 squares into A. The other 30 stay beside the sheet.
2. **The rules of a round.** Count A and B first. Then move, all at once: half of A goes to B, a quarter of B goes back to A, and half of B goes on to C. Round to the nearest whole number, and a half goes up. From C nothing comes back.
3. **Guess.** Where will the squares be after 15 rounds? Write it down.
4. **Closed.** Play 12 rounds and write down A, B and C after each of them.
5. **Guess again.** Now the sheet gets a supply and an exit. Which level will be highest? Will any level stand still?
6. **Open.** Begin again with 30 squares in A, and B and C empty. The rules stay the same. But at the end of each round six new squares come to A, and what has reached C leaves the sheet and goes back to your store. Play 12 rounds and write down A, B, and how many left.
7. **Draw** both runs, with the rounds from left to right and the levels upward.

::::

::: figure fig:fre-lab-boxes {fig=b2-02-lab-three-boxes width=1}
The sheet for the lab. The numbers at the arrows are the rules of a round. The dashed arrows are open only in the second run.
:::

## What we found

We have not done this lab. The numbers in the table come from a computation with exactly these rules.

| Round | A closed | B closed | C closed | A open | B open | leaves |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 30 | 0 | 0 | 30 | 0 | 0 |
| 1 | 15 | 15 | 0 | 21 | 15 | 0 |
| 2 | 11 | 11 | 8 | 20 | 14 | 8 |
| 3 | 8 | 8 | 14 | 20 | 13 | 7 |
| 4 | 6 | 6 | 18 | 19 | 13 | 7 |
| 6 | 3 | 4 | 23 | 18 | 12 | 7 |
| 8 | 2 | 1 | 27 | 18 | 12 | 6 |
| 10 | 0 | 1 | 29 | 18 | 12 | 6 |
| 12 | 0 | 0 | 30 | 18 | 12 | 6 |

::: figure fig:fre-lab-time {fig=b2-02-lab-boxes-in-time width=1}
Both runs of the lab, computed with the rules of the text. Left: the closed sheet comes to rest with everything in C. Right: the open sheet keeps 18 in A and 12 in B, and six squares pass in each round.
:::

Look at round 8 of the open sheet and at all the rounds after it. A has 18, and B has 12. If somebody comes in and sees only the counts, he will say that nothing happens. But in each round 9 squares go from A to B, 3 go back, 6 leave and 6 come. No square stays for long.

Also look at the ratio of B to A. In the open sheet it stands at $12/18 = 0.67$. If there were no box C and no supply, half of A and a quarter of B would be equal at rest, and the ratio would be 2. The exit keeps B three times lower than its place of rest. It is a pull, made of paper.

## What your result rules out

- A level that stands still is a sign of rest. In the second run it is a sign of equal flows.
- The levels are fixed by the rules only. The same rules gave two different ends, and the borders have made the difference.

## What it does not say

- It says nothing about energy. Paper has no $\Delta G$, and the squares move because you move them.
- Real molecules do not wait for a round, and they do not know of rounding. With few squares the rounding changes the end by a square or so.
- The numbers of the rules are invented. No enzyme has them.
