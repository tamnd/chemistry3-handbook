---
title: What makes a group
---

Somebody gives you a list of moves and says: "These are the moves of a molecule, all of them." You do not see the molecule. Can you find out that the list is wrong?

Suppose the list is $E$, $\sigma_1$, $\sigma_2$. You do $\sigma_1$, and the molecule covers itself. You do $\sigma_2$, and it covers itself again. But both together are a turn by one third (@prop:kal-two-mirrors). So the molecule covers itself after a turn that is not on the list. The list has a hole. No molecule can have just these three moves.

## Four things that are always true {#sec:mtb-four-rules}

The list of *all* moves of a thing has no holes. Four sentences hold for it, and each of them follows from what a move is.

*It is closed.* If the thing covers itself after $R$ and again after $Q$, then it covers itself after both. So $QR$ is on the list.

*It has a move that does nothing.* $E$ is on each list, as you know from the pencil and the cup.

*Each move has a way back.* If a move carries the thing to itself, then the same motion, run backward, does so too. The way back of $R$ is written $R^{-1}$, and $R^{-1}R = E$. For a turn by one third it is the turn by two thirds. For a mirror it is the same mirror once more.

*Brackets do not matter.* Take three moves: first $R$, then $Q$, then $P$. You may put the first two together into one step and write $P(QR)$. You may put the last two together and write $(PQ)R$. In both cases the thing goes through the same three moves in the same order. The bracket only says where you take a breath.

::: figure fig:mtb-four-rules {fig=f7-04-four-rules-of-a-group width=1}
The four sentences in pictures: no product leaves the list, one move does nothing, each move has a way back, and the bracket only says where you take a breath.
:::

::: definition def:mtb-group (A group) {lean="none: a definition, with nothing to prove"}
A **mathematical group** is a set of moves for which these four sentences are true: the set is closed, it has a move that does nothing, each move in it has its way back in it, and brackets do not matter. The number of moves in it is the *order* of the group.
:::

The word is older than its use for molecules, and it is wider. The things in a group need not be moves. They can be numbers, or ways to shuffle cards. All that counts is that you can put two together and get a third, and that the four sentences hold. Volume math3:A3 takes this road. We stay with things that you can do.

So the moves of every molecule are a group. This is the reason why Chapter 2 needs only so few names for so many molecules: most lists that one could write down are no groups, and no molecule has them.

::: figure fig:mtb-three-sets {fig=f7-04-three-sets-one-is-none width=1}
Three small sets with their tables. The first two stay inside their list. In the third one two boxes hold moves that are not on the list, so this set is no group.
:::

::: example ex:mtb-four-sets (Four sets, tested)
| Set | Is it closed? | Has each move its way back? | A group? |
| ------------ | ------------------------ | ------------------------ | ------ |
| $E$, $C_2$ | yes, $C_2C_2 = E$ | yes, $C_2$ is its own | yes |
| $E$, $C_3$, $C_3^2$ | yes | yes, $C_3$ and $C_3^2$ are a pair | yes |
| $E$, $\sigma_1$, $\sigma_2$ | no, $\sigma_1\sigma_2 = C_3$ | yes, each is its own | no |
| $E$, $C_3$ | no, $C_3C_3 = C_3^2$ | no, $C_3^2$ is missing | no |

*One line is enough.* A set that breaks one of the sentences is no group, and you need not look at the others. The third line shows that a way back for each move is not enough.
:::

## The way back of two moves {#sec:mtb-way-back}

You put on a sock and then a shoe. To undo it, you take off the shoe first and then the sock. With moves it is the same. The way back of "first $R$, then $Q$" is "first the way back of $Q$, then the way back of $R$":

$$ (QR)^{-1} = R^{-1}Q^{-1} . $$

Check it by doing all four in a row: $R^{-1}Q^{-1}QR$. In the middle stands $Q^{-1}Q$, which is nothing. Then $R^{-1}R$ is left, and this is nothing too. We moved the brackets here, which is allowed. We did not exchange two neighbours.

::: figure fig:mtb-way-back {fig=f7-04-way-back-pairs width=0.85}
Each move of ammonia with its way back. The two turns are a pair. "Do nothing" and the three mirrors are their own way back.
:::

::: misconception mis:mtb-brackets (Brackets do not matter, so the order does not matter)
**What some say:** "$P(QR) = (PQ)R$ means that I may do the moves in any order."

**What is true:** The letters stand in the same order on both sides. Only the bracket has moved. With $\sigma_1C_3 = \sigma_2$ and $C_3\sigma_1 = \sigma_3$ you have two moves whose order counts (@sec:mtb-first-box), and still brackets do not matter for them.

**How often is this seen?** In a German study, 143 students who will teach mathematics at primary schools had two weeks on groups and then a test. About one half of them said with confidence that the bracket rule is there so that you can neglect the order [@veith2022].

**A test for yourself.** Say it in words. "Socks and shoes, then the coat" and "socks, then shoes and the coat" are the same morning. "Shoes, then socks" is another one.
:::

## Each move once {#sec:mtb-each-once}

Look at any row of the table of ammonia, and then at any column. Each of the six moves stands there exactly once. It is like a puzzle with numbers from a newspaper. Is this an accident?

::: proposition prop:mtb-each-once (Each move once) {lean="none: a statement on the table of a group, shown in the lines that follow"}
In the table of a group each move stands exactly once in each row and exactly once in each column.
:::

Take the row of $Q$, and suppose that two boxes in it are equal: $QR = QS$. Now do the way back of $Q$ after both. On the left $Q^{-1}QR$ is $R$, and on the right you get $S$. So $R$ and $S$ were the same move, and the two boxes were the same box. No move can stand twice in the row. The row has as many boxes as there are moves, so there is no room for one to be missing. For a column, do the way back *before* both.

::: figure fig:mtb-each-once {fig=f7-04-each-once-in-a-row width=0.85}
A table with a mistake. In one row a move stands twice, and in the same row another one is missing. The two columns say which of the two boxes is wrong.
:::

Two lines, and you have a tool. When you fill a table by hand, look for a move that stands twice. The row says that there is a mistake, and the column says where. You will need this in the lab, because it is easy to turn a card the wrong way once in thirty-six boxes.

The rule also fills boxes for you. If five boxes of a row are full, the sixth is known.

::: pitfall pit:mtb-latin (The puzzle is not enough)
Is every square in which each sign stands once in each row and column the table of a group? No. The rule finds many mistakes, but not all. With five signs one can fill squares that pass this test and break the bracket rule. If you have done the moves on a real thing, the bracket rule comes with them. If you made up the table on paper, you must test it. (Even a table from a real card can pass and be wrong. @lab:mtb-triangle-table shows two slips of the hand that this rule does not see.)
:::

::: figure fig:mtb-is-it {fig=f7-04-check-is-it-a-group width=0.85}
For the check: steps on a line of whole numbers, put together by adding.
:::

::: check chk:mtb-group
1. Look at @fig:mtb-is-it. The things are the whole numbers, also the negative ones, and "put together" means add. Is it a group? What is the move that does nothing? And if you take only the odd numbers?
2. A molecule has $S_4$ among its moves. Which other moves must it have at least?
3. What is the way back of $C_3\,\sigma_1$? Find it in two ways.
4. A list has $E$ and two different mirrors that stand at 90° to each other. Which move is missing? Is the list then closed?
:::
