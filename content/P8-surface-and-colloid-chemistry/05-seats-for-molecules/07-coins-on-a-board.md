---
title: Coins on a Board
---

**Not yet tested by a person.** We planned this game on paper and played it with a program. The numbers on this page come from a list of random digits and not from dice.

## The question {#sec:sts-lab-question}

You play the gas and the surface yourself, with 20 coins and two dice. The rules never change, and chance moves each coin. Does the number of coins on the board come to rest? And what happens to this number when twice as many coins come in each round?

Write down your forecast before you start. With two hits in each round about ______ of the 36 fields will be taken. With four hits it will be ______.

::: lab lab:sts-coins-on-a-board (Coins on a board) {kind=activity kit=kitchen adult=true materials="coin 20 pieces, dice 2 pieces, paper 3 pieces"}

You need 20 coins of one kind, no larger than a field, two dice in two colours, paper and a pencil. We think that the game takes an hour. Nobody has taken the time yet.

::: safety {ghs=none}

No chemical, no heat and no sharp tool is used, so there is no pictogram. The danger is small parts.

- **Small children:** a coin or a die that is swallowed can stick in the throat. No child under six and no animal is in the room, not even to look on. No coin and no die goes into a mouth.
- **Dice:** take whole dice of 12 mm or more from face to face, without a magnet or a battery.
- **Count:** count 20 coins and two dice before you start, after round 20, and before they go away. Pick up a piece from the floor at once.
- **Adult:** a reader under 14 plays with an adult beside.
- **Afterwards:** wash your hands with soap, because many people have touched the coins.
- **Throw away:** nothing. The coins go back into the purse and the dice into their box.
- **If something goes wrong:** if somebody has swallowed a coin or a die, or perhaps has, call the emergency number of your country at once. Do the same if somebody breathes badly after a piece was in the mouth. Do not wait for a sign, and do not make the person vomit [@poisoncontrolfirstaid2026]. Write the number here before you start: ______

:::

::: figure fig:sts-lab-board {fig=p8-05-lab-coins width=1}
The board after some rounds. The numbers at its side are the row, and the numbers below it are the column. Coins that are not on the board are gas.
:::

**Prepare.** Draw a board of six by six fields, each 3 cm wide. Write 1 to 6 below the columns and 1 to 6 beside the rows. Say which die is the column and which one is the row. Make a table with 40 lines for the rounds. All coins lie beside the board, as gas.

*One round* has three steps.

1. *Who wants to leave?* Throw one die for each coin on the board, field by field. A coin that gets a six is pushed to the edge of its field. It is still there.
2. *Who lands?* Throw both dice together. They name a field. If the field is empty, a coin from the gas lands on it. If it is taken, also by a coin at its edge, nothing happens. This was one hit. Do as many hits as the run says.
3. *Take away* the coins that were pushed to an edge. They are gas again. Count the coins on the board and write the number down.

If all 20 coins are on the board, a hit does nothing.

**Run A,** rounds 1 to 20: *two hits* in each round. The board is empty at the start.

**Run B,** rounds 21 to 40: *four hits* in each round. Go on with the board as it is. The pressure has doubled.

Draw the number of coins against the round. Then compute the mean of rounds 11 to 20 and of rounds 31 to 40.

**If you have no dice,** use these digits for run A, from left to right and line by line. Take one digit for each coin on the board, in the order of the rows from the bottom, and in one row from left to right. Then take two digits for each hit, first the column and then the row.

| Line | Digits |
| ---: | :------------------------------------------- |
| 1 | 2513144464 2141445164 3625131116 5146246152 |
| 2 | 4452326243 1456126631 6366545623 3545451426 |
| 3 | 4462356663 1465125434 6141365554 6225212552 |
| 4 | 4535343655 6146525524 1435525443 4315555345 |
| 5 | 1262552153 1611141323 1523312235 2636634634 |
| 6 | 4113434231 3652541214 2162465645 2665425614 |

:::

## What the law expects {#sec:sts-lab-expects}

Do your own game first, and then cover nothing any more.

In one round a full field gets empty with the chance 1/6. So $k_\mathrm{off} = 1/6$ per round. One hit finds a certain field with the chance 1/36, so with two hits $k_\mathrm{on}\,p = 2/36$. Then
$$ Kp = \frac{2/36}{1/6} = \frac{1}{3}, \qquad \theta = \frac{1/3}{1 + 1/3} = \frac{1}{4}, \qquad 36\times\tfrac14 = 9\ \text{coins}. $$
With four hits $Kp = 2/3$ and $\theta = 0.40$, or 14.4 coins. *Twice the pressure does not give twice the coins.*

We let a program play the whole game 20,000 times. This is what it found:

| | Run A | Run B |
| :--- | ---: | ---: |
| Hits in a round | 2 | 4 |
| Expected from the law | 9.0 | 14.4 |
| Mean of the last ten rounds, many games | 8.7 | 13.9 |
| Usual scatter of this mean in one game | 1.4 | 1.5 |
| The printed digits | 9.0 | |

The program is a little below the law, and there are two reasons. The board needs about eight rounds to fill, and the last ones of them are in the mean. And two hits of one round can find the same field.

## The analysis

1. **Is it at rest?** Look at rounds 11 to 20. How many coins came, and how many left? The number stands nearly still, and the coins do not. This is @fig:sts-same-share on your own table.
2. **How long did the start take?** Mark the round in which run A had two thirds of its final number for the first time. The law expects this after about $1/(1/6 + 2/36) = 4.5$ rounds.
3. **Did your forecast hold?** Compute the ratio of the two means. In 99 of 100 games run B has more coins than run A. In only 14 of 100 it has twice as many or more.
4. **From a count to a constant.** Compute $\theta/(1-\theta)$ for both runs from your means. The second number should be about twice the first one. This ratio, and not $\theta$, follows the pressure.

**What your data rule out.** "The board gets full if we only play long enough." It does not get beyond its share, although chance could do it in each round.

**An error that a repeat does not show.** If you take the coins away *before* the hits, more fields are empty when the hits come. Then the number is too high in each game, by about one coin in run B.

## It did not work?

These are the causes that we expect, as nobody has sent a result.

- **The number still climbs at round 20.** Chance does this sometimes. Play ten rounds more.
- **Run B has hardly more than run A.** Look at the rule for the edge: a coin that has just landed throws no die in the same round.
- **There are too few coins.** With 20 coins the gas is empty in some rounds of run B. Such a round breaks the law, because then the pressure is not what you think.

## Change one thing

- *Make it warm.* A coin leaves with a five or a six. With four hits the law gives $\theta$ = 0.25, as with two hits in the cold. A warm surface at twice the pressure is as full as a cold one.
- *Make the seats differ.* On twelve fields a coin leaves only when its die shows a six twice, one after the other. Which fields are full after 20 rounds?
- *Let neighbours like each other.* A coin with a neighbour at its side leaves with a six only if a second throw gives an even number. Does the board still look evenly filled?

The safety box holds for each of them.
