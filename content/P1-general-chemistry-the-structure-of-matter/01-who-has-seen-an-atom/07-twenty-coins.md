---
title: Twenty coins
---

**Not yet tested by a person.** We planned this lab on paper and with a small program. Nobody has thrown these coins for the book yet, so every reading that we print here is simulated.

## The question {#sec:ato-lab-walk-question}

In @sec:grains-that-never-rest a grain was pushed about by hits from all sides, and a coin stood for the hits. The derivation said that the mean square of the distance is equal to the number of steps. Do you believe it? A proof is good, and a table full of your own coins is better.

Write your prediction before you start. After 4 coins I will be about ______ steps from the start, after 16 coins about ______ steps, because ______.

::: lab lab:ato-random-walk (A grain made of coins) {kind=home kit=kitchen materials="coin 20 pieces"}

You need 20 coins of one kind, a table, paper and a pencil. The lab takes about 30 minutes. You can do it without help.

::: safety {}

- **A coin can stick in the throat of a small child.** So do the lab where no child under six years is in the room, and nobody puts a coin into the mouth. If somebody has swallowed a coin, call the emergency number of your country at once. Write the number here before you start: ______
- **Hands:** many people have touched the coins. Wash your hands at the end, and do not eat at the table.
- **Eyes:** safety glasses are not needed here, because nothing can splash or fly.
- **Throw away:** nothing goes into the bin or the sink. Count the coins at the end. All 20 must be there again, because a small child finds the one on the floor. Then they go back to the purse.

:::

1. Take all 20 coins between your hands, shake them well, and put them on the table.
2. Push them into one row *without choosing*. Take the coin that is nearest, then the next one. If you first take all heads, you have made the result yourself.
3. Start at place 0 and read the row from left to right. A head is one step to the right, so you add 1. A tail is one step to the left, so you take 1 away. @fig:ato-lab-sheet shows a row.
4. Write down your place after 4, 9, 16 and 20 coins.
5. Do this 20 times.
6. Square every place. For each of the four columns take the mean of the 20 squares, and also the mean of the 20 places.

::: figure fig:ato-lab-sheet {fig=p1-01-lab-sheet width=1}
The first simulated row, H for a head and T for a tail. The line below follows the place. The four numbers in circles are the ones that go into the table.
:::

There is a check against slips. After an even number of coins the place is even, and after nine coins it is odd. From 16 coins to 20 it can change by 4 at most.

| Round | After 4, simulated | After 9 | After 16 | After 20 | Yours, 4 | 9 | 16 | 20 |
| ------------ | ------------ | --------- | --------- | --------- | --------- | ------ | ------ | ------ |
| 1 | 4 | 3 | 6 | 6 | | | | |
| 2 | 0 | 3 | 6 | 8 | | | | |
| 3 | $-2$ | $-3$ | $-2$ | 2 | | | | |
| 4 | 0 | $-3$ | $-4$ | $-4$ | | | | |
| 5 | 2 | 1 | 2 | 2 | | | | |
| 6 to 20 | | | | | | | | |
| Mean place | 0.2 | $-0.7$ | $-1.0$ | $-0.8$ | | | | |
| Mean square | 4.0 | 7.0 | 17.2 | 24.0 | | | | |

:::

## Compare {#sec:ato-lab-walk-compare}

The law says 4, 9, 16 and 20. The simulated run has 4.0, 7.0, 17.2 and 24.0. Is that good or bad? You can only say so when you know how far a mean of 20 rounds strays by chance.

We let a program do the whole lab many thousand times. In two labs out of three the mean square falls into the shaded band of @fig:ato-lab-walk-results. It reaches about 30 percent to each side. After 16 coins the band goes from 11 to 21. So 24.0 at 20 coins is no fault, and your numbers may look worse than ours.

::: figure fig:ato-lab-walk-results {fig=p1-01-lab-walk-results width=1}
The mean square of the place after 4, 9, 16 and 20 coins. **Simulated.** The line is the law. Large dots are the run of the table, and small dots are four other runs of 20 rounds. Two runs out of three fall into the shaded band.
:::

One thing hardly ever fails. The mean square after 16 coins is larger than after 4 coins, and by a good deal. If the walker went away like a car, it would be 16 times as large, not 4 times. Which of the two do your coins choose?

Do you want a sharper answer without more throws? Your rows hold more than you have used. Cut each row of 20 into five pieces of 4 coins. Each piece is a walk of its own that begins at 0, as in @fig:ato-one-row-five-walks. Now you have 100 walks of 4 steps instead of 20, and the mean square of them strays by only 12 percent. In our run it is 4.4. We did the same with the track of Perrin's grain.

::: figure fig:ato-one-row-five-walks {fig=p1-01-one-row-five-walks width=1}
The first simulated row, cut into five walks of four coins. Each walk starts again at 0. The five squares are 16, 0, 0, 4 and 0, with the mean 4. That one row comes so close to the law is luck.
:::

## Fewer coins, larger steps {#sec:ato-lab-walk-pairs}

Now comes the part that matters for atoms. Take only ten of the coins, and let each count for two steps. A row of ten still has 20 steps in all. Guess first: does the walker get as far as before?

Throw 20 rounds and take the mean of the squares. The law for ten steps gives 10. Each step is twice as long, so each square is four times as large, and the mean square is $4 \times 10 = 40$. With 20 single coins it was 20. The walk has as many steps as before, and yet the mean square is twice as large.

So the walker tells you how large the portions are. Think of rain on a tin roof. Fine drizzle makes an even hiss, and heavy drops make a clatter, although the same amount of water comes down. If water were smooth, with no portions at all, the pushes on a grain would cancel completely and it would stand still. It does not stand still. From the size of its dance you can work back to the size of the portions. Perrin did this with his grains, and you do it yourself in @sec:what-could-be-wrong.

You have reached the goal when you can say two things about your own table. How does the mean square grow with the number of coins? And by how much may a result of 20 rounds stray?

## What you see, what is inside, what the symbols say {#sec:ato-lab-walk-three}

**You see:** a row of coins, and a place that goes up and down. No single row shows a law.

**Inside:** in the water around a grain each hit is a molecule. A real grain gets far more hits than you have coins, and it is free to go in all directions.

**The symbols:** the mean of $x^2$ is equal to the number of steps, as in @eq:ato-mean-square.

In one point your coins are simpler than the grain. All your steps are equally long and come one after the other. The grain is hit hard and softly, from many sides at once. The law stays the same, because in its derivation only one thing counts: the next step does not know the steps before it.

## It did not work?

No reader has sent a result yet. These are the causes that we expect.

- **The mean square is far too small in all columns.** The row was made by choosing. If you try to look fair, you put head, tail, head, tail, and such a walker never gets away. Look at the table while your fingers take the coins.
- **The mean square is far too large.** Look for one round with a place of 12 or more and add up its row again. One wrong place can carry the whole column, because it is squared.
- **The mean place is far from 0.** Up to about 2 steps after 20 coins can still be chance. If it is more, shake longer. Coins that lie flat between the hands do not turn over.
- **Rounds look alike.** The same coins came up the same way. Shake until you have counted to ten.

## Change one thing

- Let a head count two steps to the right and a tail one step to the left. Now the walker drifts. Which grows faster with the number of coins, the drift or the spread?
- Take two rows at once. One tells the steps to the left and right, the other the steps forward and back. This is a walk on a plane, like the one of Perrin's grain. What is the mean square of the distance after 16 steps, and which theorem do you need?
- Put your table together with those of four classmates. How much does the mean of 100 rounds stray?
