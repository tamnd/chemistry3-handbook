---
title: Twenty guests and two dice
---

**Not yet tested by a person.** We planned this lab on paper, and a program played it. No person has thrown a die for it yet.

## The question {#sec:cuh-twenty-guests}

Room A is five times as full as room B. The exit of room B is fast. With an open door, through which exit do most of the twenty guests leave? And with a closed door? Write down two numbers first: with the open door ______ of 20 leave through B, and with the closed door ______ of 20.

::: lab lab:cuh-two-rooms (Two rooms and a door) {kind=activity kit=kitchen,models materials="dice 2 pieces, card-counter 20 pieces"}

One person needs about half an hour, and two people are quicker. You need two dice in two colours, red and white, 20 counters, paper and a pencil. An adult cuts the counters from thick card before the game, 2 cm wide.

::: safety {ghs=none}

No chemical, no heat and no flame is used, so there is no pictogram. Small parts are the one danger: a die or a counter in the mouth of a small child can block its breath.

- **Who is there:** no child under six and no animal is in the room, not even to look on.
- **The dice:** whole dice of 12 mm or more from face to face, without a magnet or a battery. Nothing goes into a mouth.
- **The cutting:** only an adult cuts the card, with scissors, before the game.
- **Eyes:** you need no safety glasses, because nothing splashes, flies or breaks. Roll the dice on the table and do not throw them through the air.
- **The floor:** clear it first. What falls is picked up at once, before anybody stands up.
- **Count:** two dice and 20 counters before you begin, and the same at the end. Then put them away in a closed box.
- **Help:** if somebody has swallowed a part, or perhaps has, or breathes badly, call the emergency number of your country at once. Do not make the person vomit. Write the number here before you start: ______

:::

::: figure fig:cuh-game-board {fig=o3-09-game-board width=1}
The board. The counters stand in the rooms at the start, and they end in the two fields outside.
:::

**Game 1, the door wide open.** Put 17 counters into room A and 3 into room B. That is the balance of this hall, as near as whole counters allow.

1. Throw both dice once *for each counter that is still inside*. Before the throw the counter has walked through the open door many times. So it does not matter in which room you see it.
2. The red die shows 6: the counter was in room B at this moment, and it leaves through B.
3. The red die shows 1 *and* the white die shows 1: it was in room A, and the slow guard let it out. It leaves through A.
4. With anything else it stays inside.
5. When all counters have had their throw, one round is over. Write the round into the table of @fig:cuh-paper-lab-sheet. Go on until the rooms are empty.

**Game 2, the door closed.** Put 17 and 3 into the rooms again. Now a counter must leave through the exit of its own room. Before you throw anything, say how this ends.

You need no dice for it. The three in B are out after the first round. The 17 in A need a long time, because the guard lets out only 1 of 30. But the end is certain: 3 through B and 17 through A.

:::

::: figure fig:cuh-paper-lab-sheet {fig=o3-09-paper-lab-sheet width=1}
The empty table for game 1. A round goes into one column.
:::

**If you have no dice,** take these pairs in the order of reading. The first digit is the red die and the second one the white die.

| Throws | Red and white |
| ------- | ---------------------------------------------- |
| 1 to 15 | 51 43 11 26 54 63 31 34 26 45 56 12 55 66 36 |
| 16 to 30 | 56 14 31 34 34 61 26 63 11 52 63 42 55 66 51 |
| 31 to 45 | 63 25 43 35 11 56 52 15 63 36 24 42 25 26 51 |
| 46 to 60 | 22 16 35 65 53 34 54 32 64 12 45 64 14 21 56 |
| 61 to 75 | 44 41 54 43 64 12 66 34 46 21 15 13 53 23 54 |
| 76 to 87 | 35 34 45 43 54 64 42 64 43 64 33 62 |

## What you see, what the molecules do, what the symbols say

**You see:** the counters go out through the room that was nearly empty all the time.

**The molecules:** each counter changes its room so often that nobody can say where it "lives". It leaves at a moment when it happens to be in B, because B has the fast exit.

**The symbols:** a counter inside is in B with the chance 1/6 and in A with 5/6. In B it leaves at once. In A it leaves with 1/30, because $5/6 \times 1/30 = 1/36$ is the chance of two ones. So the ratio outside is
$$ \frac{1/6 \times 1}{5/6 \times 1/30} = \frac{6/36}{1/36} = 6. $$
This is @eq:cuh-share-times-speed. Six to one are 17 of 20 counters.

## The analysis

| | Program, with the list | Yours |
| ----------------------------------- | --- | --- |
| Rounds until the rooms are empty | 12 | |
| Out through B, door open | 17 | |
| Out through A, door open | 3 | |
| Out through B in the first round | 2 of 3 | |
| Out through B, door closed | 3 | 3 |

1. Compare the last column with your two guesses.
2. Chance has a large hand here. In 4,000 games of our program, 9 of 10 ended with 15 to 19 counters outside B. If you find 13 or fewer, play again before you doubt the rule.
3. Compare the first round with the end. In a hall with a wide door both have the same ratio, but in one round there are too few counters to see it. How many games would you add up for it?

::: figure fig:cuh-game-results {fig=o3-09-game-results width=1}
How many of 20 counters leave through B, if the door lets a counter pass in a part of the rounds only. Computed, not played. Between the two games lies every number.
:::

**What you cannot see.** The game puts the rule in and gives the rule back. It shows what "share times speed" means, and it is no evidence that a molecule does it. For that you need the flask and the measurements of @sec:cuh-time-the-door.

## It did not work?

- *The last counter does not leave.* With one counter left, a round lets it out in 7 of 36 cases. Ten rounds in which nothing happens come about once in nine games.
- *You are unsure which die is which.* Say "red" aloud and read the red one first. Two equal dice do, if you throw them one after the other.
- *You moved the counters between the rooms.* It does no harm. The red die has already done it for you.

## Change one thing

- *A door that opens now and then.* Before each round throw one more die. With a 1 or a 2 the door is open in this round, and you play it as in game 1. With any other number it is shut. Then counters that still stand in B leave through B, and each counter in A gets its throw: a red 6 does not count and is thrown again, and two ones let it out. The computed mean is 13.5 of 20. Is it nearer to game 1 or to game 2?
- *A slower guard.* Let a counter leave through A only if you throw two ones twice in a row. What must the number outside B do?
- *Other shares.* Start game 1 with all 20 counters in room A. Does the end change? Why does the start matter in game 2 only?
