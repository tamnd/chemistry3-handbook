---
title: Forty Squares of Paper
---

A large pool answers late. You have seen it as a formula in @sec:fol-pools. Here you do it with your hands: forty squares of paper, four of them with a dot, and three boxes on a sheet. You draw without looking, as chance does it in a cell.

::: lab lab:fol-bells-in-a-chain (Four dots go through three boxes) {kind=home kit=kitchen materials="paper 3 pieces"}

::: safety {}

- **Eyes:** safety glasses are not needed here, for nothing can splash or fly.
- **Only paper and a pencil.** No beans, beads, sweets or coins take the place of the squares.
- **Tear, do not cut.** You fold the sheet and tear it along the folds. A child does this with an adult. An edge of paper can cut a finger: rinse it with clean water and put a plaster on it.
- **Small child, animal:** no child under six and no animal is in the room, for one can choke on a piece of paper. Nobody puts a square into the mouth.
- **Count:** forty squares before, and forty after. When one is missing, look for it first.
- **If something goes wrong:** call the emergency number of your country, and call it at once when somebody chokes or cannot breathe. Write it here before you start: ______.
- **Throw away:** the paper goes into the bin for waste paper.

:::

**Not yet tested by a person.** We planned it on paper, and a program played it 20,000 times.

**You need.** Three sheets of paper and a pencil. It takes about half an hour, and it is nicer with a second person who writes.

1. Fold one sheet so that it shows eight rows and five columns, and tear it along the folds. That gives forty squares.
2. Draw a dot on one side of *four* of them. These are the marked atoms.
3. Draw three boxes beside each other on the second sheet. Write 4, 12 and 4 above them.
4. Lay squares without a dot into the boxes: four, twelve and four. The other twenty are the supply. Put the four with the dot on the top of it, with all dots down.
5. *One turn.* Shut your eyes and take two squares out of *each* box. Those from the third box go away, to a place of their own. Those from the second go into the third, and those from the first go into the second. Then two squares from the top of the supply go into the first box. Mix each box with the dots down.
6. Look under the squares after each turn. Write down how many dots are in each box.
7. Play ten turns. Then the supply is empty.
8. Draw the three rows of numbers against the turn on the third sheet.

*Questions.*

- *(a)* After which turn does each box have the most dots?
- *(b)* Divide the dots by the size of the box. Which box ever has the largest marked share?
- *(c)* How many turns does a square stay in each box, on the mean?
- *(d)* All four dots went in during the first two turns. When have all of them come out?
- *(e)* What would change with 4, 4 and 12?

:::

## Compare {#sec:fol-squares-compare}

A game with four dots is full of chance, and yours will not look like ours. The mean of all games does not depend on luck, and here it is.

| Turn | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| first box, 4 | 2.0 | 3.0 | 1.5 | 0.8 | 0.4 | 0.2 | 0.1 | 0.0 | 0.0 | 0.0 |
| second box, 12 | 0.0 | 1.0 | 2.3 | 2.7 | 2.6 | 2.4 | 2.1 | 1.8 | 1.5 | 1.3 |
| third box, 4 | 0.0 | 0.0 | 0.2 | 0.5 | 0.7 | 0.8 | 0.8 | 0.7 | 0.7 | 0.6 |

: Mean number of dots in each box after each turn, computed in `data/P10/pools-model`.

*(a)* The first box after turn 2, the second after turn 4, the third after turn 6 or 7. In a single game the second box has its top mostly in turn 3 or 4. *(b)* The first one, $3.0/4 = 75$ percent. The second never gets above $2.7/12 = 22$ percent on the mean, and the third not above 20. The dots drown in the large box. *(c)* Size divided by stream: $4/2 = 2$ turns, $12/2 = 6$ turns and again 2 turns. This is $t_\mathrm{p}$ of @eq:fol-pool. *(d)* Mostly not in ten turns. On the mean 2.1 of the 4 are out after the tenth turn. *(e)* The second box would be quick and the third one late. But the dots that *leave* the last box come out at the same times on the mean: for the whole chain the order of the boxes does not matter.

The third box has a small pool, and still it answers late. It cannot be earlier than the box before it. So a late answer has two possible reasons, and a tracer by itself does not say which: *I am large*, or *I stand behind something large*.

## Where paper is not like a cell {#sec:fol-squares-wrong}

- In each turn exactly two squares go. In a cell chance decides that too.
- You have forty atoms, and a cell has billions. With so many the curve is smooth.
- The dots never go off. A real mark does, and the counts are corrected for it (@sec:fol-exchange-or-growth).
