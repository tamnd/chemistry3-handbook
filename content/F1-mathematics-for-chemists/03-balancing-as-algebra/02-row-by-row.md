---
title: Row by row
---

The propane flame was easy, because carbon and hydrogen each sit in only one of the products. Start with them, and the oxygen comes last. Many reactions do not give you such a start. What do you do with seven substances, when each element is in three of them? You need steps that always work, in a fixed order, so that a computer could follow them. We show them with the flame, where you know the answer already. So you can watch the method and not the result.

## The rows are equations {#sec:bal-rows-are-equations}

Call the four unknown numbers $\nu_1$ for propane, $\nu_2$ for oxygen, $\nu_3$ for carbon dioxide and $\nu_4$ for water. Each row of the atom table is one equation for them:

$$ 3\nu_1 + \nu_3 = 0, \qquad 8\nu_1 + 2\nu_4 = 0, \qquad 2\nu_2 + 2\nu_3 + \nu_4 = 0. $$

First, what does one such equation do? Take one propane and three $\ce{CO2}$, so that the carbon is right. Then only the oxygen and the water are open. @fig:bal-two-lines has the number of oxygen molecules to the right and the number of water molecules upwards. The row of hydrogen says that there are four waters, and it does not care about the oxygen. That is the level line. The row of oxygen says that two times the oxygen molecules must be six plus the water, and that is a line that climbs. Each point of a line obeys one row. Only one point obeys both.

::: figure fig:bal-two-lines {fig=f1-03-two-lines width=0.95}
One propane and three $\ce{CO2}$ are fixed. On the blue line the hydrogen is balanced, on the red one the oxygen. Both are right at one point only: five $\ce{O2}$ and four $\ce{H2O}$.
:::

So each row takes away some freedom. To solve the table means to find what is left when all the rows have spoken.

## Three moves that change no answer {#sec:bal-three-moves}

We want to change the table until we can read the answer from it. But we must not lose an answer on the way, and we must not bring in a false one. Three moves are safe.

- Swap two rows. The order in which you write the equations does not matter.
- Multiply a row by a number that is not zero. If $3\nu_1 + \nu_3$ is zero, then a third of it is zero, and the other way round.
- Add to a row a multiple of another row. You add zero to zero.

Why does no false answer come in? Because each move has a way back. A swap goes back with the same swap. A row that was divided by 3 is multiplied by 3. If you took away 8 times the first row, you add 8 times the first row again. So the old table has the same answers as the new one: from each of them you can walk to the other (@fig:bal-way-back).

::: figure fig:bal-way-back {fig=f1-03-way-back width=1}
The three moves on the rows of carbon and hydrogen of the propane flame. Red: the move, and the rows that it changes. Green: the move that brings the old rows back.
:::

The aim is a table where the first columns have a single 1 and zeros elsewhere. Then each row says what one of the numbers is.

::: derivation der:bal-propane (The propane flame with no guessing)
Follow the steps in @fig:bal-row-steps. Write $R_1$, $R_2$, $R_3$ for the rows as they are at that moment.

From (a) to (b): divide $R_1$ by 3, so that it begins with a 1. It becomes $1, 0, \tfrac13, 0$.

From (b) to (c): make the 8 below it a zero. Take away 8 times $R_1$ from $R_2$. Go along the row, number by number:
$$ 8 - 8 \cdot 1 = 0, \qquad 0 - 8 \cdot 0 = 0, \qquad 0 - 8 \cdot \tfrac13 = -\tfrac83, \qquad 2 - 8 \cdot 0 = 2. $$

From (c) to (d): the second row has a zero in the second column, and the third has a 2 there. Swap them. Now each row begins further to the right than the one above.

From (d) to (e): divide $R_2$ by 2. It becomes $0, 1, 1, \tfrac12$. Divide $R_3$ by $-\tfrac83$, which is the same as multiplying by $-\tfrac38$. Its last number is $2 \cdot (-\tfrac38) = -\tfrac34$, so it becomes $0, 0, 1, -\tfrac34$.

From (e) to (f): two numbers above the last 1 are left. Take away $\tfrac13 R_3$ from $R_1$, and take away $R_3$ from $R_2$. In the last column this gives
$$ 0 - \tfrac13 \cdot (-\tfrac34) = \tfrac14, \qquad \tfrac12 - (-\tfrac34) = \tfrac54. $$

Now read the rows of (f) as equations:
$$ \nu_1 + \tfrac14 \nu_4 = 0, \qquad \nu_2 + \tfrac54 \nu_4 = 0, \qquad \nu_3 - \tfrac34 \nu_4 = 0. $$
No row says anything about $\nu_4$ on its own. It is free. Call it $t$, and each of the others follows:
$$ (\nu_1, \nu_2, \nu_3, \nu_4) = t \left(-\tfrac14,\ -\tfrac54,\ \tfrac34,\ 1\right). $$ {#eq:bal-propane-t}
The smallest $t$ that makes all four whole is 4, and it gives $(-1, -5, 3, 4)$.
:::

::: figure fig:bal-row-steps {fig=f1-03-row-steps width=1 interactive=row-by-row}
From the atom table to the answer. The red rows are the ones that the step has changed. In (f) each of the first three columns has a single 1, and the green column holds the answer with all signs turned.
:::

Nobody has guessed anything here. And we have found more than the equation. @eq:bal-propane-t holds every balanced equation that can be written with these four substances: choose a $t$, and you have one. There are no others, because no move has lost an answer.

::: lean der:bal-propane
**A computer checked this.** Lean checked @eq:bal-propane-t both ways. Each $t$ gives four numbers that balance the table of the flame, and any four numbers that balance it come from one $t$. If all four are whole, they are a whole multiple of $(-1, -5, 3, 4)$. The atom table went in as it is. That propane burns to carbon dioxide and water, and not to soot, is not a part of the proof.
:::

All these answers together are called the **kernel** of the table. The word is the same as in @sec:eqp-composition-matrix. For the flame the kernel is a straight line. In @fig:bal-ratio-line you see two of its four directions, the propane and the oxygen.

::: figure fig:bal-ratio-line {fig=f1-03-ratio-line width=0.95}
Every answer of the propane table lies on one line through zero: five $\ce{O2}$ for each $\ce{C3H8}$. The labels give all four numbers. The guess with four $\ce{O2}$ is not on it.
:::

A line through zero means one fixed ratio. That is what chemists mean when they say that a reaction has "its" equation. Which point of the line you write down is a matter of taste, and the taste is: whole numbers with no common divisor. So the "smallest whole numbers" choose one point of a line. They cannot choose between two lines. Remember this for the four equations of the opening.

## A second one, with nothing easy in it {#sec:bal-second}

To make nitric acid, a factory first burns ammonia on a hot net of platinum. The products are nitrogen monoxide and water:

$$ \nu_1\,\ce{NH3},\quad \nu_2\,\ce{O2},\quad \nu_3\,\ce{NO},\quad \nu_4\,\ce{H2O}. $$

Oxygen is in three of the four substances. If you try numbers, you will need some patience. Two and two and two and three looks good at first (@fig:bal-leftover-atoms). Nitrogen fits and hydrogen fits, and one oxygen atom has no partner. If you repair that one, something else gets out of step. With the table it is the same few steps as before.

::: figure fig:bal-leftover-atoms {fig=f1-03-leftover-atoms width=1 interactive=leftover-atoms}
What goes in and what comes out, atom by atom. (a) A guess that is nearly right. (b) The numbers that the example below finds.
:::

::: example ex:bal-ammonia-flame (Ammonia on hot platinum)
The rows are nitrogen, hydrogen and oxygen:

| | $\ce{NH3}$ | $\ce{O2}$ | $\ce{NO}$ | $\ce{H2O}$ |
| --- | --- | --- | --- | --- |
| N | 1 | 0 | 1 | 0 |
| H | 3 | 0 | 0 | 2 |
| O | 0 | 2 | 1 | 1 |

$R_1$ begins with a 1 already. Take away $3R_1$ from the row of H. It becomes $0, 0, -3, 2$. Swap it with the row of O:

| | $\nu_1$ | $\nu_2$ | $\nu_3$ | $\nu_4$ |
| --- | --- | --- | --- | --- |
| $R_1$ | 1 | 0 | 1 | 0 |
| $R_2$ | 0 | 2 | 1 | 1 |
| $R_3$ | 0 | 0 | −3 | 2 |

Divide $R_2$ by 2 and $R_3$ by $-3$. They become $0, 1, \tfrac12, \tfrac12$ and $0, 0, 1, -\tfrac23$. Then clean the third column: take away $R_3$ from $R_1$, and $\tfrac12 R_3$ from $R_2$. The last column is now
$$ 0 + \tfrac23 = \tfrac23, \qquad \tfrac12 + \tfrac12 \cdot \tfrac23 = \tfrac56, \qquad -\tfrac23. $$
So $\nu_1 = -\tfrac23 t$, $\nu_2 = -\tfrac56 t$, $\nu_3 = \tfrac23 t$ and $\nu_4 = t$. The divisors are 3 and 6, so $t = 6$ makes all of them whole:
$$ (\nu_1, \nu_2, \nu_3, \nu_4) = (-4, -5, 4, 6), \qquad \ce{4NH3 + 5O2 -> 4NO + 6H2O}. $$
Test it in the first table, not in the last one, because a slip on the way would be in the last one too. N: $-4 + 4 = 0$. H: $3 \cdot (-4) + 2 \cdot 6 = 0$. O: $2 \cdot (-5) + 4 + 6 = 0$.
:::

The test at the end takes ten seconds. Do it each time. The steps can go wrong in many ways, but a column that gives zero in the first table is right, however you have found it.

::: pitfall pit:bal-zero-row (Never multiply by zero)
Multiply a row by zero and it says $0 = 0$. That is true, and it is worthless: one condition is gone, and there is no way back. Then the table has too many answers. The same thing happens in a hidden way when you add $-1$ times a row to that row. It also happens when you use $R_1$ to change $R_2$ and, in the same breath, the old $R_2$ to change $R_1$. Make one step, write the new table, and then make the next.
:::

::: check chk:bal-steps
A friend solves the table of $\ce{H2}$, $\ce{O2}$ and $\ce{H2O}$. The row of hydrogen is $2, 0, 2$ and the row of oxygen is $0, 2, 1$. How many steps do you need, and what is the free number?
:::

Volume P2 does these steps for ethanol in @sec:eqp-row-reduction, with whole numbers all the way. That is how a program does it, so that nothing is rounded. With a pencil, fractions are shorter.

In both examples one number was free. Was that luck? Count again: four substances, three rows. And if there are seven substances and five rows, as in the violet flask?
