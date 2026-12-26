---
title: How much of each row?
---

Give each of the four atoms of ammonia three arrows, as in Chapter 5. These are twelve arrows, and their sums of the diagonal are 12 for $E$, 0 for a turn and 2 for a mirror. No row of the table begins with 12. So this set is a mixture, and it must fall apart. Into which rows, and how many of each?

## By looking {#sec:apt-looking}

Suppose that $\mathrm{A_1}$ is in the set $a$ times, $\mathrm{A_2}$ is in it $b$ times, and $\mathrm{E}$ is in it $e$ times. The characters of the parts add up, class by class:
$$ a + b + 2e = 12, \qquad a + b - e = 0, \qquad a - b = 2 . $$

Take the second line away from the first: $3e = 12$, so $e = 4$. Then $a + b = 4$ and $a - b = 2$, which gives $a = 3$ and $b = 1$. The set holds $3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$. Count the directions to be sure: $3 + 1 + 4 \times 2 = 12$. None is lost.

::: figure fig:apt-by-looking {fig=f7-07-by-looking-first width=1}
Taking apart by looking. Four times the row $\mathrm{E}$ comes off first, because it is the only one with a minus in the column of the turns. What is left is 4, 4, 2: four rows of signs, and one of them has a minus for the mirrors.
:::

This is honest work, and for a small table it is quick. You ask which single row can explain a number, take it away, and look at the rest. For the slip of paper from the opening it is hard: ten rows give ten equations with ten unknown numbers. We want a sum that finds *one* of the unknown numbers and does not care about the others.

## How often is the row of ones in it? {#sec:apt-ones}

Begin with the first row, because Chapter 6 has done nearly all the work for it. The mean over all moves keeps what no move changes and wipes out the rest. So look at the mean of the *matrices* of a set, and ask for its sum of the diagonal.

::: derivation der:apt-count-of-ones (The mean of the characters counts what stays)
Take a set of matrices $\mathsf{D}(R)$ for a group with $h$ moves, and call their mean $\mathsf{M} = \frac1h \sum_R \mathsf{D}(R)$.

**What does $\mathsf{M}$ do?** It carries each pattern $\mathbf{v}$ to its mean. By @der:chr-mean-is-fixed no move changes this mean. If no move changes $\mathbf{v}$ to begin with, all members of the mean are $\mathbf{v}$, and $\mathsf{M}\mathbf{v} = \mathbf{v}$.

**Choose good directions.** Take first all directions that no move changes. Let there be $n$ of them. $\mathsf{M}$ leaves each of these as it is, so each gives a 1 on the diagonal. Then fill up with other directions $\mathbf{w}$. $\mathsf{M}\mathbf{w}$ is a pattern that no move changes, so it is made of the first $n$ directions only and has no part along $\mathbf{w}$. Each of these gives a 0 on the diagonal.

**Add the diagonal.** It is $n$. The sum of the diagonal does not depend on the directions (@der:mtx-trace-stays). And the sum of the diagonal of a mean is the mean of the sums. So
$$ n = \frac1h \sum_R \chi(R) . $$ {#eq:apt-ones}

The number of patterns that no move changes is the mean of the characters.
:::

::: lean der:apt-count-of-ones
**A computer checked this.** Lean checked this for each finite group that acts on patterns with a finite number of directions. The number of independent patterns that no move changes is the sum of the characters of all moves, divided by $h$. The sum goes over the moves, and not over the classes.
:::

*This is proved, for each group with a finite number of moves.* Nothing in it was checked by example. Notice one thing more: $n$ counts directions, and a count is whole. For the twelve arrows of ammonia the mean is $(12 + 2 \cdot 0 + 3 \cdot 2)/6 = 3$. Three patterns stay as they are under all six moves, and you found $a = 3$ by looking.

::: figure fig:apt-weights {fig=f7-07-weights-of-the-classes width=1}
Six moves, one box for each. In a table the three mirrors share one column, and so its number must be taken three times.
:::

## A shadow on each row {#sec:apt-shadow}

For the other rows, turn back to the arrows of @sec:chr-right-angles. There you drew each row of ammonia as an arrow in a space with three axes, one for each class. The three rows stood at right angles to each other, and each was $\sqrt6$ long. The set 12, 0, 2 is an arrow in the same space. It is made of three pieces that lie along the rows: 3 times the first row, 1 times the second and 4 times the third.

::: figure fig:apt-shadow {fig=f7-07-shadow-on-each-row width=1 interactive=shadow-on-each-row}
The set 12, 0, 2 as an arrow. Its shadows on the three rows are 3, 1 and 4 rows long. Each shadow is found without the two others, because the rows stand at right angles.
:::

How do you find the piece along one line when you have the whole arrow? In F1 you did it with the scalar product, and it is the length of a shadow (@sec:vec-shadow). Multiply the set with row $i$, class by class, take the sizes of the classes into account, and add. The pieces along the other rows give nothing, because they stand at right angles. The piece along row $i$ gives $n_i$ times the squared length of the row, which is $n_i \cdot h$. Divide by $h$, and you have $n_i$.

::: proposition prop:apt-reduction (How often a row is in a set) {lean="none: it follows from the right angles, which are checked for the fifteen tables of this volume"}
The row $i$ with the characters $\chi_i(R)$ is contained in a set with the characters $\chi(R)$ exactly
$$ n_i = \frac1h \sum_R \chi(R)\,\chi_i(R) $$ {#eq:apt-reduction}
times. The sum goes over all $h$ moves. This is the **reduction formula**.
:::

Here is the proof in one line. If $\chi = n_1\chi_1 + n_2\chi_2 + \dots$, then $\sum_R \chi\,\chi_i = n_1 \sum_R \chi_1\chi_i + n_2\sum_R\chi_2\chi_i + \dots = n_i\,h$, because all sums but one are zero. *It leans on two things*: that each set is a sum of rows, which is shown at the end of this section, and that the rows stand at right angles, which you check for each table (@prop:chr-right-angles). For the row of ones, all $\chi_1(R)$ are 1, and the formula is @eq:apt-ones, which needs neither.

::: figure fig:apt-formula {fig=f7-07-formula-with-boxes width=1}
The formula as a sheet with boxes. One column for each class: its size, times the number of the set, times the number of the row. Then add the line and divide by $h$.
:::

::: example ex:apt-ammonia-twelve (Twelve arrows on ammonia)
*Write the sizes of the classes first.* They are 1, 2 and 3, and $h = 6$.

$$ \mathrm{A_1}: \ \tfrac16\,(1\cdot12\cdot1 + 2\cdot0\cdot1 + 3\cdot2\cdot1) = \tfrac16\,(12 + 0 + 6) = 3 $$
$$ \mathrm{A_2}: \ \tfrac16\,(1\cdot12\cdot1 + 2\cdot0\cdot1 + 3\cdot2\cdot(-1)) = \tfrac16\,(12 + 0 - 6) = 1 $$
$$ \mathrm{E}: \ \tfrac16\,(1\cdot12\cdot2 + 2\cdot0\cdot(-1) + 3\cdot2\cdot0) = \tfrac16\,(24 + 0 + 0) = 4 $$

*Put it together again.* $3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$ gives $3 + 1 + 8 = 12$ for $E$, $3 + 1 - 4 = 0$ for a turn and $3 - 1 + 0 = 2$ for a mirror. The list is back.
:::

Now the slip of paper. Its ten numbers belong to the classes $E$, $8C_3$, $6C_2'$, $6C_4$, $3C_2$, $i$, $8S_6$, $6\sigma_\mathrm{d}$, $6S_4$ and $3\sigma_\mathrm{h}$, in this order. For the first row all characters are 1:
$$ 15 + 8\cdot0 + 6\cdot1 + 6\cdot1 + 3\cdot(-1) + (-3) + 8\cdot0 + 6\cdot3 + 6\cdot(-1) + 3\cdot5 = 48 . $$
Divide by 48: the row $\mathrm{A_{1g}}$ is in it once. The nine other rows need the table of the octahedron, which you will build in @sec:apt-octahedron. The result of all ten sums is $\mathrm{A_{1g}} + \mathrm{E_g} + \mathrm{T_{2g}} + 2\mathrm{T_{1u}} + \mathrm{T_{2u}}$. That is $1 + 2 + 3 + 6 + 3 = 15$ directions in five kinds of rows.

::: figure fig:apt-proved {fig=f7-07-what-is-proved-here width=1}
What this chapter proves, what it checks and what it leans on.
:::

::: remark
Does the formula tell you *which* patterns belong to a row? No. It counts them. You know now that three patterns of the twelve arrows stay as they are, but you have not seen them. Chapter 10 has a second formula that draws them.
:::

## Why is each set a sum of rows? (optional) {#sec:apt-why-a-sum}

The formula takes for granted that the set falls apart into rows. Must it? You have seen it happen for three atoms (@ex:mtx-pattern-that-stays). The general reason is short, and you can leave it out if you trust it.

::: derivation der:apt-cut-until-done (Cut until nothing can be cut) {lean="none: the proof stands on the page"}
The moves turn and mirror, or they exchange equal atoms. In each case they keep lengths and right angles.

**One cut.** Take a set of patterns with the property that each move carries its patterns only into each other. If it cannot be cut, it is a row, and you are done. If it can, a smaller part of it is carried into itself. Let $\mathbf{w}$ stand at a right angle to all patterns of this part. A move $R$ keeps right angles, so $R\mathbf{w}$ stands at a right angle to all patterns $R\mathbf{u}$ of the part. But these are again *all* patterns of the part. So $R\mathbf{w}$ stands at a right angle to it, too. What stands at right angles to the part is carried into itself, and the set has fallen into two blocks.

**Again and again.** Do the same with each block. Every cut makes blocks with fewer directions. A block with one direction cannot be cut any further. So the cutting comes to an end, and each block that is left is a row.
:::

::: figure fig:apt-check-apart {fig=f7-07-check-take-apart width=0.85}
For the check: two sets of characters for ammonia.
:::

::: check chk:apt-apart
1. Take the two sets of @fig:apt-check-apart apart, first by looking and then with the formula.
2. Which patterns are counted by the mean of the characters?
3. A set of ammonia has the characters 7, 1, 3. Before you use the formula: how many directions has it? Can it consist of rows $\mathrm{E}$ only?
4. The piece of the set 12, 0, 2 along the row $\mathrm{E}$ was found without a word about $\mathrm{A_1}$ and $\mathrm{A_2}$. Which property of the table makes this possible?
:::
