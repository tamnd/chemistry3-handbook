---
title: The atom table
---

A camping stove burns propane, $\ce{C3H8}$, with the oxygen of the air. If the flame gets enough air, two substances come out: carbon dioxide and water. How many molecules of oxygen does one molecule of propane need?

Try it the way you know. One propane has three carbon atoms, and each $\ce{CO2}$ takes one of them. So there are three $\ce{CO2}$. One propane has eight hydrogen atoms, and each water takes two. So there are four $\ce{H2O}$. What about the oxygen? Somebody says four molecules. Let us count with @fig:bal-oxygen-excess.

::: figure fig:bal-oxygen-excess {fig=f1-03-oxygen-excess width=1}
The oxygen atoms have a white dot. With four $\ce{O2}$ there are 8 going in and 10 coming out. With five there are 10 and 10.
:::

The three $\ce{CO2}$ hold $3 \cdot 2 = 6$ oxygen atoms, and the four $\ce{H2O}$ hold $4 \cdot 1 = 4$. Ten come out. With four $\ce{O2}$ only eight go in. Two atoms would come from nowhere. With five $\ce{O2}$ ten go in, and nothing is left over:

::: reaction rxn:bal-propane (The propane flame)
$$
\ce{C3H8 + 5O2 -> 3CO2 + 4H2O}
$$
:::

@fig:bal-propane-three-views shows this reaction in the three ways of this book. At the right of the symbols there is a new thing: a column of four numbers, two of them with a minus.

::: figure fig:bal-propane-three-views {fig=f1-03-propane-three-views width=1}
The propane flame in three views. (a) The stove. (b) One propane and five oxygen molecules become three carbon dioxide and four water. (c) The equation, and under it the same numbers with their signs.
:::

## A minus for what goes in {#sec:bal-signs}

An equation has two sides, and you count each one. There is a way to count only once. Give each substance one number. Count what goes in with a minus and what comes out with a plus. For the flame:

| $\ce{C3H8}$ | $\ce{O2}$ | $\ce{CO2}$ | $\ce{H2O}$ |
| --- | --- | --- | --- |
| $-1$ | $-5$ | $+3$ | $+4$ |

Such a number is a stoichiometric number, with the symbol $\nu$, the Greek letter nu (say "new"). Volume P2 uses the same numbers in @sec:balancing-is-linear. What do they mean? They say how the count of each molecule changes when the reaction runs once. One propane fewer, five oxygens fewer, three carbon dioxides more, four waters more (@fig:bal-one-change).

::: figure fig:bal-one-change {fig=f1-03-one-change width=0.85}
What one run of the reaction does to the count of each molecule. Down is used up, up is made.
:::

Now "as many oxygen atoms go in as come out" gets shorter. All the changes together must add up to zero:

$$ 2 \cdot (-5) + 2 \cdot 3 + 1 \cdot 4 = -10 + 6 + 4 = 0. $$

With four $\ce{O2}$ the sum is $-8 + 6 + 4 = 2$. It is not zero, and it tells you more than "wrong". It says two oxygen atoms too many on the right. We call this number the excess of oxygen.

## One table for the reaction {#sec:bal-table}

Where do the numbers 2, 2 and 1 in that sum come from? They are the oxygen atoms in $\ce{O2}$, in $\ce{CO2}$ and in $\ce{H2O}$, read from the formulas. They do not depend on the reaction or on our guess. So write them down once, for all the elements, in a table.

::: figure fig:bal-atom-table {fig=f1-03-atom-table width=1}
The atom table of the propane flame. The blue column is one molecule of propane: 3 C, 8 H and no O. The red row is one element: it says where oxygen can be.
:::

::: definition def:bal-atom-matrix (Atom matrix) {lean="none: a planned statement that is not checked yet"}
The **atom matrix** $A$ of a reaction has one row for each element and one column for each substance. The number in the row of an element and the column of a substance is how many atoms of the element are in one particle of the substance. If ions take part, one more row holds the charge of each particle.
:::

Matrix is the word of mathematics for a table of numbers in rows and columns. Some chemists say composition matrix, as volume P2 does in @sec:eqp-composition-matrix. It is the same table.

Read @fig:bal-atom-table in both directions. A column is a molecule. Go down the first one, and you read 3, 8, 0: this is $\ce{C3H8}$ with other marks. @fig:bal-column does it for all four substances. A row is a law. Go along the last one, and you read what the conservation of oxygen has to look at. Chemistry is in the columns, and bookkeeping is in the rows.

::: figure fig:bal-column {fig=f1-03-column-is-a-molecule width=1}
Each molecule is taken apart and its atoms are sorted. The counts below it are its column of the table. Nothing in a column depends on the reaction.
:::

## Table times column {#sec:bal-machine}

Now put the table and the column of numbers beside each other. We let them work together with one simple rule. Take one row. Walk along it from the left, and at the same time walk down the column. Multiply each pair, and add the products. For the row of oxygen and the guess with four $\ce{O2}$:

$$ 0 \cdot (-1) + 2 \cdot (-4) + 2 \cdot 3 + 1 \cdot 4 = 2. $$

That is the excess of oxygen again. Do the same with the row of carbon: $3 \cdot (-1) + 0 \cdot (-4) + 1 \cdot 3 + 0 \cdot 4 = 0$. And with the row of hydrogen: $8 \cdot (-1) + 0 \cdot (-4) + 0 \cdot 3 + 2 \cdot 4 = 0$. Three rows give three numbers. They are the excess of C, of H and of O.

::: figure fig:bal-machine {fig=f1-03-machine width=1}
The table works like a machine. A column of numbers goes in, and the excess of each element comes out. Left: the guess with four $\ce{O2}$. Right: five.
:::

The rule has a name, the [product of a matrix and a column]{.idx}, and it is written $A\nu$, with no sign between the two letters. In @fig:bal-machine you see it with two guesses. What we want is now easy to say. No atom appears and none vanishes (@law:eqp-conservation), so each excess must be zero:

$$ A\nu = 0. $$ {#eq:bal-kernel}

The zero on the right is a column of zeros, one for each row. Do not let the short line frighten you. It says in four signs: for each element, multiply along the row, add, and get zero. Balancing an equation means to find the columns $\nu$ that do this.

::: check chk:bal-machine
Take the ammonia reaction with the columns $\ce{N2}$, $\ce{H2}$, $\ce{NH3}$. Write its atom table. Then try the column $(-1, -2, 2)$. What is the excess of each element?
:::

## Twice, half and backwards {#sec:bal-multiples}

If $(-1, -5, 3, 4)$ is balanced, what about $(-2, -10, 6, 8)$? Each product in each sum is twice as large. So the sum is twice zero, and that is zero. The same goes for a half: $(-\tfrac12, -\tfrac52, \tfrac32, 2)$ is balanced. Half a molecule of propane does not exist, but half a mole does, and an equation may be read in moles. For ten bottles of propane, or for a billion molecules, the sums are zero too.

Multiply by $-1$ and you get $(1, 5, -3, -4)$. All signs have turned. This is the reaction backwards: carbon dioxide and water go in, propane and oxygen come out. The atoms do not object. A flame has never done this, and $A\nu = 0$ knows nothing about it. The table counts atoms. It does not say in which direction a reaction goes, or if it goes at all.

::: pitfall pit:bal-formula (Hands off the formulas)
<!-- chb:allow Q002 the guess of the text, two oxygen atoms short -->
The oxygen in $\ce{C3H8 + 4O2 -> 3CO2 + 4H2O}$ is wrong by two atoms. It is tempting to repair it with $\ce{O3}$ or with $\ce{H2O2}$ somewhere. But then you have not balanced the flame. You have written about ozone, or about hydrogen peroxide, and these are other substances. You may change the numbers $\nu$. The numbers in the table belong to nature.
:::

## A row for the charge {#sec:bal-charge-row}

When a chemist puts a piece of aluminium into a solution with copper ions, copper metal grows on it. Aluminium goes into the water as $\ce{Al^3+}$. The columns are $\ce{Al}$, $\ce{Cu^2+}$, $\ce{Al^3+}$ and $\ce{Cu}$. Count the atoms first:

| | $\ce{Al}$ | $\ce{Cu^2+}$ | $\ce{Al^3+}$ | $\ce{Cu}$ |
| --- | --- | --- | --- | --- |
| Al | 1 | 0 | 1 | 0 |
| Cu | 0 | 1 | 0 | 1 |

The column $(-1, -1, 1, 1)$ gives zero in both rows. One aluminium goes in and one comes out, and the same with copper. Is it balanced? Look at the left side of @fig:bal-charge-row.

::: figure fig:bal-charge-row {fig=f1-03-charge-row width=1}
Two attempts with the same four particles. Left: one of each. Two plus charges go in and three come out. Right: two aluminium and three copper. Six go in and six come out.
:::

Two positive charges go in, and three come out. No reaction can do that. Charge is conserved, as atoms are. So the table needs one more row, and it is built like the others: the charge of one particle of each substance.

| | $\ce{Al}$ | $\ce{Cu^2+}$ | $\ce{Al^3+}$ | $\ce{Cu}$ |
| --- | --- | --- | --- | --- |
| Al | 1 | 0 | 1 | 0 |
| Cu | 0 | 1 | 0 | 1 |
| charge | 0 | 2 | 3 | 0 |

For the column $(-1, -1, 1, 1)$ the new row gives $2 \cdot (-1) + 3 \cdot 1 = 1$. That is one charge too many. For $(-2, -3, 2, 3)$ it gives $2 \cdot (-3) + 3 \cdot 2 = 0$, and the two rows of atoms are still zero. So this is the equation:

$$ \ce{2Al + 3Cu^2+ -> 2Al^3+ + 3Cu}. $$

A negative ion has a negative number in the row of the charge: $-1$ for $\ce{Cl-}$, $-2$ for $\ce{SO4^2-}$. If all the particles are neutral, the whole row is zero, and you may leave it out.

We can now test any guess with a table. What we cannot do yet is find the answer with no guess at all. This is the next section.
