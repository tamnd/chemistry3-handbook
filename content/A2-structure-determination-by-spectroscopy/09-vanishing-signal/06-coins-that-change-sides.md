---
title: Coins That Change Sides
---

**Not yet tested by a person.** We planned this lab on paper and let a computer throw the coins. Nobody has done it at a kitchen table yet. The times are our guess.

Can you melt two heaps into one with nothing but coins and a pencil? In @sec:exh-slow-middle-fast a computer did it. Now you are the molecule *and* the camera.

*Your guess.* A molecule has two places, left and right. You look at it for eight moments and write down where it was. Then you count the moments on the right. You do this for twenty molecules. What is the most frequent count when the molecule hardly ever changes its place: 0 or 8, or 4? And when it can change at every moment? ______

::: lab lab:exh-two-heaps (Two heaps become one) {kind=home kit=kitchen adult=true materials="coin 4 pieces, paper 3 pieces"}

You need about 40 minutes for one person, and less for two. You need four coins, three sheets of paper and a pencil. Squared paper is best.

::: safety
- **Small children:** a coin that is swallowed can stick in the throat. No child under six is in the room, not even to look on. No coin goes into a mouth.
- **Count:** there are 4 coins. Count them before you start and after the last throw. Pick up a coin from the floor at once.
- **Who:** a reader under 14 does this with an adult beside.
- **How to throw:** shake the coins in your closed hands and let them drop on a cloth from a hand's height. Nobody throws a coin at anybody, so you need no safety glasses.
- **Afterwards:** wash your hands with soap. Many people have touched the coins.
- **Throw away:** nothing but the paper, which goes to the waste paper. The coins go back into the purse.
- **If something goes wrong:** if somebody had a coin in the mouth and cannot breathe, or breathes badly, call the emergency number of your country at once. Do the same if somebody has swallowed a coin, or perhaps has. Do not wait for a sign that something is wrong, and do not make the person vomit. Write the number here before you start: ______
:::

1. Draw three tables with 20 rows and 8 columns. Write *slow*, *middle* and *fast* above them.
2. Each row is one molecule. For the first column throw one coin: heads is R (right), tails is L (left).
3. For each next column, the molecule may change sides or stay. In the table *slow* throw four coins. Only if all four show heads, it changes sides. If not, write the same letter again.
4. In the table *middle* throw two coins. It changes sides if both show heads.
5. In the table *fast* throw one coin. It changes sides if it shows heads.
6. Count the letters R in each row. You get a number from 0 to 8.
7. For each table draw a row of boxes from 0 to 8, and put a cross for each molecule above its number.

:::

::: figure fig:exh-lab-setup {fig=a2-09-lab-coins-setup width=1}
The table with the first rows, the coins for the three speeds, and the row of boxes for the crosses. The first molecule was on the right in three of eight moments, so its cross stands above 3.
:::

## Compare {#sec:exh-two-heaps-compare}

We let a computer add up all possible throws. @fig:exh-lab-heaps shows what 20 molecules give on average.

::: figure fig:exh-lab-heaps {fig=a2-09-lab-heaps width=1}
How many of 20 molecules have the count 0 to 8, on average. Slow: two heaps at the ends. Middle: a flat hill. Fast: one heap in the middle. Computed.
:::

| Count of R | 0, 1, 2 | 3, 4, 5 | 6, 7, 8 |
| --- | --- | --- | --- |
| slow, a change in 1 of 16 | 8.4 | 3.2 | 8.4 |
| middle, a change in 1 of 4 | 5.6 | 8.9 | 5.6 |
| fast, a change in 1 of 2 | 2.9 | 14.2 | 2.9 |

Table: What 20 molecules give on average. {#tbl:exh-heaps}

With only 20 molecules your numbers will differ from these, and by three or four in a box of the table that is nothing special. If you want a smoother picture, put the crosses of several people together.

*Slow* molecules stay on one side during your whole look. Each one is a clear L or a clear R, and you see two heaps. *Fast* molecules have been on both sides, and nearly all have a count near 4. There is no molecule whose place is "4". The place 4 is the mean, just as the single sharp line in the middle of @fig:exh-five.

*Is this how the instrument works?* In one thing it is: what counts is the number of changes during the time of the look. In another thing it is not. The instrument does not count letters. It listens to waves, and waves that have got out of step can also wipe each other out. So the heaps have not the exact form of the lines, and you cannot find the number 2.22 with coins.

## Change one thing {#sec:exh-two-heaps-change}

Keep the four coins of *slow*, and look for a longer time: 24 columns in place of 8. Do the two heaps stay? The molecule is as slow as before, and only your exposure is longer. Which change of a real instrument is this like: a stronger magnet or a weaker one?
