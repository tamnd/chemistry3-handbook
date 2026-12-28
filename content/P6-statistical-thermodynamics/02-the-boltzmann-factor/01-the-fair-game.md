---
title: The fair game
---

Here are the rules once more, now for a table of ten players with the numbers 0 to 9. Draw a number: this player gives. Put the slip back and draw again: this player takes. If the giver has no square, nothing happens. If the same number comes twice, nothing happens either.

::: figure fig:bol-one-trade {fig=p6-02-one-trade width=1}
One draw of the game. Two slips are drawn, one for the giver and one for the taker. In the lower two cases nothing moves.
:::

Look for a cheat in @fig:bol-one-trade. You will not find one. The rule does not know who is rich, and it cannot help anybody. In @fig:bol-game-in-frames you can watch what this fair rule does.

::: figure fig:bol-game-in-frames {fig=p6-02-game-in-frames width=1 interactive=game-in-frames}
The game with ten players and 30 squares after 0, 10, 50 and 200 draws. The draws come from random numbers of a program.
:::

After ten draws one player has nothing. After 50 draws the piles range from 0 to 8. After 200 draws they range from 0 to 9, and it goes on like this. Something in the rule favours the uneven circles. What is it?

## Three players, ten ways {#sec:bol-three-players}

Make the game so small that you can write down everything. Three players share three squares. A *way* says how many squares each player has. The squares themselves have no names. Only the players are marked. @fig:bol-three-players has the whole list.

::: figure fig:bol-three-players {fig=p6-02-three-players-ten-ways width=1}
All ways in which three players can share three squares. Each row of three small piles is one way. The ways are sorted by what the first player has.
:::

::: example ex:bol-three-players (Three players and three squares)
Ask what the first player has, and count what is left for the other two.

- *Nothing.* The other two share three squares: 3 and 0, 2 and 1, 1 and 2, 0 and 3. That is 4 ways.
- *One.* The others share two squares: 3 ways.
- *Two.* The others share one: 2 ways.
- *All three.* The others have nothing, and there is 1 way.

The sum is $4 + 3 + 2 + 1 = 10$. So the first player has nothing in 40 % of the ways, and an even circle is one way of ten.

*Look back.* All three players are equal here. What you counted for the first one holds for each of them.
:::

There it is. The first player has nothing more often than anything else, and nobody took anything from this player on purpose. *What one player has, the others do not have, and then they have less to arrange.* You saw the same with five packets on five places in F1 (@sec:cha-five-packets).

For larger tables use the trick with dots and bars from there. Write $M$ squares and $N-1$ bars in a row, and you get
$$ W = \frac{(N+M-1)!}{M!\,(N-1)!} $$
ways. For three players and three squares this is $5!/(3!\,2!) = 10$. For ten players and 30 squares it is 211,915,132. The even circle is one of them.

## Why each way has the same chance {#sec:bol-doors}

One link is missing. We counted ways, but the game moves by draws. Does the game visit all ways equally often? Chapter 1 took this as an assumption for a gas (@law:thr-equal-ways). For the game we can *prove* it, and the proof is a look at doors.

Think of each way as a room. A draw that moves a square is a door to another room. @fig:bol-doors shows the house of three players. Two facts are enough.

- *Each door swings both ways.* If 4 gives to 7, the next draw may be "7 gives to 4", and you are back. Both draws have the same chance, 1 in 100.
- *So each room has as many doors in as doors out,* and all doors are used equally often.

::: figure fig:bol-doors {fig=p6-02-doors-between-ways width=1}
The ten ways of three players as rooms, and the draws that lead from one to the next as doors. Each door is used in both directions with the same chance.
:::

Now put many circles of players side by side, and let each of the ways be there equally often. After one draw some circles have left each room and others came in, and the numbers in and out are the same. Nothing changes. So "all ways equally often" is a state that stays, and any other state is mixed until it gets there. In @fig:bol-doors you can walk from each room to each other room, so no part of the house stays empty.

The rule is fair to the *ways*. It never promised to be fair to the players at each moment.

## Bars that fall {#sec:bol-bars}

::: example ex:bol-ten-players (Ten players)
In how many of the 211,915,132 ways does one chosen player have nothing? Then nine others share all 30 squares, which gives $38!/(30!\,8!) = 48{,}903{,}492$ ways. The share is
$$ \frac{\qty{48903492}{}}{\qty{211915132}{}} = \qty{0.231}{}, $$
and with ten players this means 2.31 players without a square, on average. The same count for one, two and more squares gives

| Squares in hand | 0 | 1 | 2 | 3 | 4 | 5 and more |
| ----------------------------- | ------ | ------ | ------ | ------ | ------ | ------ |
| 10 squares in the game | 4.74 | 2.63 | 1.39 | 0.70 | 0.33 | 0.22 |
| 20 squares in the game | 3.10 | 2.22 | 1.56 | 1.08 | 0.73 | 1.31 |
| 30 squares in the game | 2.31 | 1.82 | 1.43 | 1.11 | 0.86 | 2.48 |

*Look back.* Each row adds up to ten players, apart from the rounding. In each row the first number is the largest.
:::

So here is the answer to the question before this section. With two squares for each player, most players hold *none*. Not two, which is the mean.

::: figure fig:bol-bars {fig=p6-02-bars-of-the-game width=1}
The mean number of players with 0, 1, 2 and more squares, counted over all ways. Ten players share 10, 20 or 30 squares.
:::

Look at the steps between the bars in @fig:bol-bars. With 30 squares each bar has about 0.79 of the one before it: 0.789, 0.784, 0.778. With ten squares the bars fall faster, by 0.556, 0.529, 0.500. A poor table falls steeply and a rich table falls slowly. The factor is nearly the same from step to step, and it gets a little smaller because ten players are not many.

Where does the factor come from, seen by a player? To go *down* by one square, your number must be drawn first. That works whenever you have a square and somebody else takes. To go *up* by one, your number must be drawn second, and the giver must have something. If the giver is one of the empty players, the step up fails. So steps up are rarer than steps down, by just the share of the others who have something to give. With 30 squares, the nine others are not empty in 0.789 of all cases. That is the first factor.

## The people change and the shape stays {#sec:bol-shape-stays}

You might think that the poor stay poor. @fig:bol-shape-stays follows one player for 2000 draws. Then it asks how often this player had each number of squares, over a much longer time.

::: figure fig:bol-shape-stays {fig=p6-02-people-change-shape-stays width=1}
Left: the squares of one player during 2000 draws. Right, as bars: how often the same player had 0, 1, 2 and more squares in 200,000 draws. Right, as points: the count over all ways. A program drew the numbers.
:::

This player was rich, then empty, then richer still with 13 squares, and then empty again and again. There is no class of poor players. But the bars of this one player over a long time are the bars of the whole table at one moment. This is why a chemist can speak of "the molecules with much energy" as if they were a group. They are, but its members change all the time.

::: pitfall pit:bol-fair-share (Equal chance, equal share?)
"The rule is fair, so everybody should have the same." In this sentence two different things have one name. Equal *chances* for each draw are in the rule. Equal *shares* are a result, and a rare one: one way of 212 million. A person with nothing did not play badly.
:::

::: check chk:bol-next-bar
In @fig:bol-check-next-bar the first three bars of a large table are drawn, and the fourth is missing. How high must it be? And does this table have more or fewer squares for each player than one?
:::

::: figure fig:bol-check-next-bar {fig=p6-02-check-next-bar width=1}
A large table with 1000 players. Bars for 0, 1 and 2 squares. The bar for 3 squares is missing.
:::
