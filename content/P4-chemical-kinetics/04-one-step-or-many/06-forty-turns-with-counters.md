---
title: Forty turns with counters
---

**Not yet tested by a person.** A program played the game ten thousand times, and the chances were computed too. No person has played it for this book yet.

## The question

In the game there are two rules. In the first an A and a B make a pair, and in the second a pair turns into a product. The product comes only from the second rule, and this rule knows nothing of A and B. Which law will the product follow? Write down a guess: does the number of new products in ten turns stay the same, or does it fall like the A, or faster than the A?

::: lab lab:ste-counters (Two rules and forty turns) {kind=activity kit=kitchen materials="coin 1 piece"}

This takes about 40 minutes. You need paper, a pencil and a coin. You also need a way to draw a number from 1 to 20: twenty small slips of paper in a bowl, or a phone that gives random numbers.

::: safety

- **Small parts:** a small child can choke on a coin or a counter. No child under six years is in the room while you play. Count the pieces and put them away afterwards. When somebody chokes or has swallowed a coin, call the emergency number.
- **Afterwards:** the paper goes into the waste paper.

:::

**The box.** Draw two rows of 20 squares, and number the squares in each row from 1 to 20. Put a counter on each square of the first row: these are the A. Put one on each square of the second row: these are the B. A counter is a bit of paper. Beside the rows leave a place for the pairs and one for the products.

**One turn.**

1. *Rule 1, the meeting.* Draw a number for row A, put the slip back, and draw a number for row B. If there is a counter on *both* squares, take both off. They become one pair. If one of the squares is empty, nothing happens.
2. *Rule 2, the change.* Throw the coin once for each pair on the table, also for a new one. Heads: the pair becomes a product. Tails: it stays a pair.
3. Write down how many A, pairs and products there are.

**Your work.**

4. Play 40 turns. Write the three numbers after each turn, in a table with four columns.
5. Draw the A, the pairs and the products against the turns, as in @fig:ste-counters-example.
6. How many products came in the first ten turns, and how many in the last ten?
7. Compute 1/A at the start and after 10, 20, 30 and 40 turns. Draw it against the turns. Is it a line?
8. Now change rule 2. In each turn throw the coin only twice, for *one* pair and not for each. Two heads: this pair becomes a product. All other pairs wait. Play again. What do the pairs do now, and what do the products do?

:::

::: figure fig:ste-counters {fig=p4-04-lab-counters width=1}
The box after some turns. A square is empty when its counter has gone into a pair. The two rules stand at the side.
:::

## Compare

Play first. These are our numbers.

::: figure fig:ste-counters-example {fig=p4-04-lab-counts-example width=1}
Left, one game that the program played, with invented luck. Right, the mean of all games, computed from the chances: the A, the pairs and the products. The dashed line is the law of two partners, $a = 1/(\tfrac{1}{20} + \tfrac{t}{400})$.
:::

- **The pairs.** There are few of them, mostly none or one. In nearly all games there are never more than three at once. They are hidden in the way that an intermediate is hidden: made often, and gone soon.
- **The products.** In the first ten turns come 6.4 on the average, and in the last ten 1.4. The A fall from 20 to 13, 10, 8 and 6.5.
- **The law.** In one turn the chance of a meeting is $\tfrac{a}{20} \times \tfrac{b}{20}$, and $a = b$. So the A fall at $a^2/400$ per turn, and 1/A grows by 1/400 in each turn: from 0.050 to 0.075, 0.100, 0.125 and 0.150. The mean of the games follows this closely, and at the end it is a little lower: 6.5 A and not 6.7. Most of this comes from the turn. It is a whole step in time, and it counts with the A of its beginning, although some of them go during the turn. The rest is luck: games with many A lose more than games with few A save, because $a^2$ grows faster than $a$. The products follow the A with a small delay. They have the law of rule 1, although rule 2 makes them.
- **Your own game.** It will jump. After 40 turns the A have a standard deviation of 1.3, so 5 or 8 left is nothing special. Two games together are better than one.
- **The changed rule.** Now rule 2 is slow. The pairs pile up, to 5 on the average in the middle of the game. The products come at 2.5 in ten turns, from the first ten to the last, as if the A did not matter. With the same two rules on paper, the law is another one.

**What the game rules out.** That you can read the law from the rule that makes the product. In the first game rule 2 is as it is, one pair and one coin, and the product follows two partners.

**What it cannot tell.** The game has no way back and no temperature, and 20 counters are not a mole. Chapter 6 takes the slow rule and the fast rule apart and says when the hidden substance stays small.

::: note {for=teachers}
Four pairs of pupils can put their tables together. Then the mean is smooth enough to see the line of 1/A. Let one group play the changed rule without telling the others, and ask the class to find out from the tables which group it was.
:::
