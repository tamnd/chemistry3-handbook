---
title: Sixty-four slips of paper
---

**Not yet tested by a person.** We planned this lab with a program that plays it. No person has done it on a table yet. If you do, tell us how long it took you.

## The question

A curve belongs to a crowd of molecules. But a single molecule knows nothing about a curve. It stays, or it changes, and chance decides. So can blind chance make the rise and the fall of B? And can you see the order of the two steps in it?

Write down your guess before you start. In which round will B be fullest, and how many slips are left in A then?

::: lab lab:req-slips (A chain of paper slips) {kind=home kit=kitchen materials=none}

You need one sheet of writing paper, a pen, a closed box that is about as large as a shoe box, and a table. Paper is all you use up. The lab takes about 45 minutes, and two people are faster than one.

::: safety {ghs=none}

There is no chemical in this lab.

- **Small children:** a slip of paper or the cap of the pen can stick in the throat of a small child. So do the lab where no child under six years is in the room, and nobody puts a slip or a cap into the mouth. If somebody cannot breathe, call the emergency number of your country at once. Write the number here before you start: ______
- **Edges:** fresh paper can cut the skin. So tear the slips along the folds and do not pull a sheet through your fingers.
- **Eyes:** safety glasses are not needed here, because nothing can splash or fly.
- **Throw away:** count the slips at the end. All 64 go into the waste paper, and none stays on the floor.

:::

**Make the slips.** Fold the sheet in half three times in one direction and open it again. Do the same in the other direction. Now it has $8 \times 8 = 64$ fields (@fig:req-slip-sheet). Mark each field with a dot on the same side of the sheet. Then tear it along the folds.

**Test them.** Shake all 64 slips in the closed box, tip them out on the table and count the dots that you see. Do this three times and add the three numbers. If the sum is between 80 and 112, the slips are fair enough. If not, press them flat under a heavy book and test them again.

::: figure fig:req-slip-sheet {fig=f1-07-slip-sheet width=1}
The sheet with its folds and its 64 dots, a slip with the dot up and one with the dot down, and the test. In three throws of 64 fair slips you see 96 dots on average, and 98 of 100 tests lie between 80 and 112.
:::

**The rules.** Put three sheets or plates on the table and call them A, B and C. All 64 slips start on A. One round goes like this (@fig:req-slip-rules):

1. Shake the slips of *B* and tip them out. Each one with its dot up goes to C. The others go back to B.
2. Shake the slips of *A* and tip them out. Each one with its dot up goes to B. The others go back to A.
3. Count A, B and C, and write the numbers down. Do they add up to 64?

B comes first in each round. Otherwise a slip could take both steps in one round.

::: figure fig:req-slip-rules {fig=f1-07-slip-rules width=1}
One round. First the slips of B are thrown, then those of A. A slip with the dot up moves one place to the right.
:::

**Game 1.** Play eight rounds with these rules.

**Game 2, a slow second step.** Now a slip leaves B only if it shows its dot twice. So throw the slips of B, take those with the dot up and throw them once more. Those that show the dot again go to C, and all others go back to B. The rule for A stays.

**Game 3, the other order.** Now A has the slow rule, with two throws, and B has the fast rule, with one. The table has three columns for each game.

| Round | 1: A | B | C | 2: A | B | C | 3: A | B | C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 64 | 0 | 0 | 64 | 0 | 0 | 64 | 0 | 0 |
| 1 | | | | | | | | | |
| 2 | | | | | | | | | |
| 3 | | | | | | | | | |
| 4 | | | | | | | | | |
| 5 | | | | | | | | | |
| 6 | | | | | | | | | |
| 7 | | | | | | | | | |
| 8 | | | | | | | | | |

Draw the three columns of each game as curves. Then compare the column B of games 2 and 3. Compare also the column C of these two games.

:::

## Compare

Play first. Then look here.

**What to expect in game 1.** On average half of A goes in each round, so A is 64, 32, 16, 8 and so on. B gets this half and loses half of what it had. From round 2 to round 3, for example, it goes from 32 to $32 - 16 + 8 = 24$. In the table A and B are the expected numbers, and the last line is one simulated game.

| Round | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 64 | 32 | 16 | 8 | 4 | 2 | 1 | 0.5 | 0.3 |
| B | 0 | 32 | 32 | 24 | 16 | 10 | 6 | 3.5 | 2 |
| B played | 0 | 30 | 37 | 28 | 20 | 10 | 5 | 4 | 2 |

@fig:req-slip-table shows this simulated game slip by slip.

::: figure fig:req-slip-table {fig=f1-07-slip-table width=1}
A simulated game 1, slip by slip. Each slip keeps its place in the square, and its colour says where it is. Look for one slip and follow it.
:::

In this game B is fullest after round 2. In general it is round 1 or round 2. We let a program play this game 20,000 times, and 98 of 100 games had their highest B there. About 16 to 32 slips are still in A at that time. In none of the games was A empty when B was fullest. When A is empty, B has nearly run dry as well.

**How far may you be off?** Each throw is chance. In more than two games out of three the number in B lies within 4 slips of the expected one (@fig:req-slip-curves). So 28 or 36 in round 1 is no mistake.

::: figure fig:req-slip-curves {fig=f1-07-slip-curves width=1}
The number of slips in B. The band holds the middle two thirds of 20,000 simulated games, the line is the expected number, and the points are one simulated game. Left: game 1. Right: game 2.
:::

**Game 2.** With the slow second step B fills up more and empties later. The expected numbers are 32, 40, 38, 33, 26, 21, 16 and 12.

**Game 3.** B gets 16, 20, 19, 16, 13, 10, 8 and 6 slips. This is half as many as in game 2, in each round. But the column C is the same in both games, 0, 8, 18, 28, 36, 42, 47 and 51 on average. A slip has to wait for one easy throw and one difficult throw, and for its arrival it does not matter which wait comes first. This is @der:req-swap with paper. Somebody who sees only C cannot tell the two games apart.

## From rounds to a formula

The slips have a formula of their own. After $n$ rounds of game 1, a slip in B has moved once, in one of the $n$ rounds, and has stayed where it was in all the others. Each history of this kind has the probability $(\tfrac12)^n$, and there are $n$ of them. So on average
$$ \text{slips in B} = 64\,n\left(\tfrac12\right)^n. $$ {#eq:req-slips}
Put in $n = 4$ and you get $64 \cdot 4/16 = 16$, as in the table. Compare this with @eq:req-equal, the chain with two equal constants: the number of rounds stands for $kt$, and $(\tfrac12)^n$ stands for $\mathrm{e}^{-kt}$.

One thing does not agree. The highest B is half of all slips, and for molecules it was 36.8 percent. The reason is the round. A slip that has come to B is safe until the next round, but a molecule can leave at any moment. Make the steps smaller, and the difference goes away. With a die, where only a six moves a slip, the highest B is 40 percent. With a chance of 1 in 100 it is 37.0 percent. The differential equation is the limit of a game with endlessly many rounds and an endlessly small chance in each of them.

## Change one thing

- Start with 16 slips and not with 64. The expected share in B stays the same. What happens to the scatter, as a share of all slips?
- Add the numbers of B from four games, round by round, and divide by four. How much closer do they come to the expected ones?
- Let a slip of B with its dot *down* go back to A. Then no slip stays on B for more than one round. Guess the column of A first, and then play.
