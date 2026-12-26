---
title: Groups in a group
---

Cover everything in the table of ammonia except the upper left block, the one with $E$, $C_3$ and $C_3^2$. What you see is again the full table of a group. You need nothing outside of it. Somebody who can only turn, and who never heard of mirrors, lives in these nine boxes and misses nothing.

## Small groups {#sec:mtb-subgroups}

::: definition def:mtb-subgroup (A subgroup) {lean="none: a definition, with nothing to prove"}
A **subgroup** is a part of a group that is a group by itself: with two moves it has their product, it has $E$, and with each move it has its way back.
:::

You need not test the brackets again. They do not matter in the large group, so they do not matter in a part of it. In a group with a finite number of moves you need not even test the way back. Repeat a move, and before $E$ comes up you pass its way back. So the only work is to see whether the part is closed.

To find all subgroups of a small group, begin with one move and repeat it. This gives a subgroup each time. Then take two moves together, and see what they make. Go on with three, until nothing new comes.

::: example ex:mtb-count-of-subgroups (The six subgroups of ammonia)
*From nothing:* only $E$. It is the smallest group, and each group has it.

*From one move:* $\sigma_1$ gives $E$, $\sigma_1$. The same with $\sigma_2$ and $\sigma_3$. The turn $C_3$ gives $E$, $C_3$, $C_3^2$, and $C_3^2$ gives the same three.

*From two moves:* take $\sigma_1$ and $\sigma_2$. Together they make $C_3$, then $C_3^2$, and then $\sigma_3$. You have all six. A mirror and a turn also make all six.

So there are $1 + 3 + 1 + 1 = 6$ subgroups, with one, two, three and six moves. The whole group counts as well.

A program of ours did the same with larger groups. With the names of Chapter 2, the moves of water have 5 subgroups, those of allene 10, those of boron trifluoride 16 and those of methane 30.
:::

::: figure fig:mtb-subgroups {fig=f7-04-subgroups-of-ammonia width=0.85}
The six subgroups of the moves of ammonia. A line goes from a small group up to a larger one that contains it.
:::

These small groups are not a game with lists. Replace one hydrogen atom of ammonia by a chlorine atom. Then only those moves are left that keep the place of this atom: $E$ and the mirror through it. Any change of a molecule that leaves some of its moves leaves a subgroup. When a molecule bends, when a neighbour comes from one side, when you switch on a field, you walk down in a tree like the one of @fig:mtb-subgroups. Chapter 7 goes this way.

## Why there is none with four {#sec:mtb-lagrange}

The orders 1, 2, 3 and 6 came up. Is there no subgroup with four moves or with five? You could try all choices of four moves, and there are only ten with $E$ among them. But look at the numbers again: 1, 2, 3 and 6 are just the numbers that divide 6. Here is why this must be so, for each group.

::: figure fig:mtb-rows {fig=f7-04-rows-of-equal-length width=1}
All six moves of ammonia, laid out in rows. The first row is the small group. Each new row begins with a move that is not yet there.
:::

::: derivation der:mtb-lagrange (The order of a subgroup divides the order of the group)
Let the group have $h$ moves and the subgroup $g$ moves.

*Lay out the first row.* It holds the $g$ moves of the subgroup, $E$ first.

*Begin a new row.* If a move $Q$ of the group is not yet on the table, do it after each move of the first row. This gives $Q$, and then $Q$ after the second one, and so on: again $g$ moves.

*No move stands twice in the new row.* If $QR = QS$, then the way back of $Q$ gives $R = S$. This is the argument of @prop:mtb-each-once.

*No move of the new row stands in an old one.* Suppose that $QR$ were equal to $PS$, where $R$ and $S$ belong to the subgroup and $P$ began the older row. Do the way back of $R$ first on both sides: $Q = PSR^{-1}$. The move $SR^{-1}$ belongs to the subgroup. So $Q$ would already stand in the row of $P$. But we chose $Q$ because it was not yet there.

*Go on until nothing is left.* At the end all $h$ moves lie in full rows of the length $g$, and none of them twice. If there are $m$ rows, then
$$ h = m\,g . $$
:::

::: lean der:mtb-lagrange
**A computer checked this.** Lean checked this for every finite group, and not only for the moves of a molecule. Each row has as many moves as the subgroup. Two rows that have one move in common are the same row. The order of the group is a whole number times the order of the subgroup. That the moves of your molecule form a group went in as it is.
:::

The step that carries the weight is the word *full*. It is not forbidden by a law of nature that four things are among six. But as soon as four of them are closed, they pull a second row of four with them, and there is no room for it.

You get a present with it. The repeats of one move are a subgroup, and their number is the order of the move. *So the order of each move divides the order of the group.* A molecule with 24 moves can have a turn of the order 3, 4 or 6. It can have none of the order 5. And if somebody says that a molecule has exactly five moves, then it has a move of the order 5, because no other number but 1 divides 5.

## The tree of methane {#sec:mtb-tree-methane}

::: figure fig:mtb-tree-methane {fig=f7-04-tree-of-methane width=1}
The 30 subgroups of the 24 moves of methane are of eleven kinds. The large sign is the name from Chapter 2. The small number tells how many subgroups of this kind there are.
:::

Each number of moves in @fig:mtb-tree-methane divides 24. Go up along one path: from one move to 2, to 4, to 8 and to 24. Or: 1, 3, 12, 24.

Now read the statement backward. The number 12 divides 24, and there is a subgroup of 12: the turns of methane, without its mirrors. It is natural to think that each divisor has its subgroup. It is not true. Look at these twelve turns as a group of their own. The number 6 divides 12. But no six of these turns are closed: our program found every subgroup of the twelve, and they have 1, 2, 3, 4 and 12 moves. So the rule says "no" with certainty, and it never says "yes".

::: figure fig:mtb-five-check {fig=f7-04-check-can-it-have-five width=0.85}
For the check: twelve moves, and an attempt to lay them in rows of five.
:::

::: check chk:mtb-subgroup
1. A group has 12 moves. Can a subgroup have five? What happens in @fig:mtb-five-check?
2. Find the five subgroups of the four moves of water: $E$, $C_2$ and two mirrors at 90°.
3. A group has seven moves. Which orders can its moves have? Can it have a mirror?
4. A molecule has a $C_5$ and a mirror. What is the smallest number of moves that it can have?
:::
