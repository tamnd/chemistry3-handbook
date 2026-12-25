---
title: Sixteen squares and a die, on your table
---

A program counted 65,536 ways to get one number, 0.856. You can get near to it with paper, a die and an hour of patience. Your squares follow the same rule as the molecules of this chapter, and you will see nobody give an order.

**Not yet tested by a person.** A program has played the lab, step by step as below.

::: lab lab:nei-sixteen-squares-and-a-die (A grid at the temperature of a die) {kind=home kit=kitchen materials="paper 2 pieces, dice 1 piece"}

You need two sheets of paper, a pencil, a ruler, scissors with round ends, and one die. Without a die take the printed list below.

::: safety {}

- **The die and the squares are small parts.** Do the lab where no child under six years and no animal is in the room. A small child or a dog puts a die or a square of paper into the mouth.
- **Scissors cut fingers too.** Cut at a table, sitting, and keep the other hand behind the blades. A child cuts only beside an adult. Put the scissors away before the first throw.
- **The floor:** throw from a hand's width above the table. Pick up the die and each square that falls down at once, so that nobody steps on it.
- **Eyes:** safety glasses are not needed here, because nothing can splash or fly.
- **Count at the end:** one die and 16 squares. The die goes back into its box. The paper goes into the waste bin or to the waste paper.
- **Help:** call the emergency number at once when somebody has swallowed something, chokes or cannot breathe, or bleeds and it does not stop. Write the number here before you begin: ____________.

:::

*Get ready.* Draw a grid of four rows and four columns with places of 2.5 cm, as in @fig:nei-lab-sheet. Number the places from 1 to 16, row by row. Cut 16 squares of 2 cm and make one side of each dark with the pencil. Lay one on each place, dark side up.

1. *Guess.* How many of the 16 squares will be dark after ten rounds? And how often will all 16 agree?
2. *One square.* Begin with place 1. Count how many of its four neighbours agree with it. The edges are joined: the left neighbour of place 1 is place 4, and the one above it is place 13.
3. *Decide.* With 0, 1 or 2 that agree, turn the square, without a die. With 3, throw once, and turn it if you get a six. With 4, throw once. After a six throw again, and turn it if this is a six, too. In all other cases leave it.
4. *One round.* Do the same with place 2, 3, and so on to 16. That is one round. The neighbours count as they lie at that moment.
5. *Warm up.* Play five rounds and write nothing down. They make the grid forget how you laid it.
6. *Play.* Play ten more rounds. After each one write down how many squares are dark.
7. *Compute.* For each round take the larger number, dark or light. Take away 8 and divide by 8. This is the mark without its sign. Find the mean of the ten marks. In how many rounds did all 16 agree?

:::

::: figure fig:nei-lab-sheet {fig=p6-13-lab-sheet-grid width=1}
The sheet of the lab. Left: the 16 places. The small numbers outside the grid are the neighbours over the joined edges. Right: what to do for each number of neighbours that agree.
:::

| Round | Two throws for each place, 1 to 16 |
| ----: | :------------------------------------------------ |
| 1 | 33 66 26 26 22 66 22 15 26 31 42 65 13 21 34 64 |
| 2 | 23 32 45 54 63 46 36 13 56 36 45 56 24 66 45 23 |
| 3 | 22 53 33 43 53 42 54 52 52 26 32 14 66 44 16 41 |
| 4 | 22 46 46 32 64 63 32 66 35 66 26 52 64 25 15 65 |
| 5 | 13 56 53 23 22 65 12 21 46 55 56 14 36 15 12 31 |
| 6 | 43 35 56 14 53 11 33 24 55 54 26 23 14 56 26 23 |
| 7 | 46 23 45 23 25 34 26 34 13 44 11 15 16 32 44 54 |
| 8 | 31 35 42 21 13 22 33 54 31 32 13 44 55 41 35 32 |
| 9 | 13 25 62 12 62 14 31 33 21 62 62 54 25 45 15 11 |
| 10 | 52 53 54 32 53 31 31 12 61 15 63 13 64 25 66 63 |
| 11 | 11 13 44 44 32 24 31 51 53 33 22 34 24 43 24 55 |
| 12 | 42 46 42 15 14 52 21 15 23 14 55 61 26 66 64 15 |
| 13 | 16 23 52 61 65 43 24 15 12 35 51 54 36 25 15 64 |
| 14 | 25 61 13 24 32 63 62 63 51 36 22 62 51 15 62 56 |
| 15 | 51 43 45 54 55 41 45 33 46 12 63 45 14 43 16 44 |

Table: Throws for 15 rounds, made by a program with the fixed starting number 13. The first pair belongs to place 1. If you need one throw only, take the first digit of the pair, and leave the second one out.

## What comes out {#sec:nei-lab-result}

Play your own game before you read on.

*The printed list.* After the 15 rounds these numbers of squares are dark: 14, 14, 15, 14, 14 in the warm-up, and then 16, 16, 16, 16, 14, 16, 14, 16, 16, 16. The ten marks have the mean 0.95, and all squares agree in 8 of 10 rounds. If you play the list and get other numbers, look for the first round that differs.

*The full count.* It says 0.856 for the mean mark, and all agree in 51 % of the time. So the printed game is too high, and that is no mistake.

*How far may you be off?* We let a program find this out without any throw, by following the shares of all ways from round to round. Of a hundred evenings with ten notes each, ninety end with a mean mark between 0.65 and 0.98, and with "all agree" in 2 to 8 rounds of 10. That is a wide range. Ten notes are not like ten new grids, because each round begins where the last one ended. Three evenings, or three friends, bring the scatter down to about 0.06.

*What to look for.* You did most of your throws for nothing, because nearly each square sits among its like. Then a square turns against all four, and now its neighbours need one six and no longer two. Sometimes the fault closes at once, and sometimes it grows to an island. With good luck you see all 16 go over to light. The rule has no word for "together". Still they hold together.
