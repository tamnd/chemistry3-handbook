---
title: How many answers
---

The table of the propane flame has four columns and three rows, and one number stays free. The violet flask has seven columns and five rows. If each row fixes one number, two numbers stay free. Is it as easy as that? Almost. Here is a table where the count goes wrong.

## Rows that say something new {#sec:bal-new-rows}

In a lime kiln limestone, $\ce{CaCO3}$, gets so hot that carbon dioxide leaves it, and quicklime, $\ce{CaO}$, stays behind. Three substances, three elements:

| | $\ce{CaCO3}$ | $\ce{CaO}$ | $\ce{CO2}$ |
| --- | --- | --- | --- |
| Ca | 1 | 1 | 0 |
| C | 1 | 0 | 1 |
| O | 3 | 1 | 2 |

Three columns, three rows. By the quick count nothing is free, and so nothing could happen. But lime kilns have worked since antiquity. What is wrong?

Do the steps. Take $R_1$ away from $R_2$, and it becomes $0, -1, 1$. Take $3R_1$ away from $R_3$, and it becomes $0, -2, 2$. Now look at the last two rows. The third is twice the second. Take $2R_2$ away from it, and nothing is left: $0, 0, 0$.

The row of oxygen was not wrong. It had nothing new to say. In these three substances the oxygen sits with the calcium, one atom for each, or with the carbon, two atoms for each. So the row of oxygen is the row of calcium plus twice the row of carbon: $1 + 2 = 3$, $1 + 0 = 1$, $0 + 2 = 2$. If the calcium and the carbon are balanced, the oxygen is balanced as well.

So do not count the rows of the first table. Count the rows that are left at the end of the steps, when the rows of zeros are gone. This number is called the [rank]{.idx} of the table.

::: derivation der:bal-rank (Free numbers = substances minus rank) {lean="none: a planned statement that is not checked yet"}
Take any atom table with $n$ columns, one for each substance. Do the steps until they end. Let $r$ rows be left that are not all zeros.

Each of these rows begins with a 1, and in the column of this 1 all other rows have a zero. So the $r$ ones stand in $r$ different columns. We call these columns fixed and the other $n - r$ columns free.

Choose any numbers for the free columns. Each of the $r$ rows then has one unknown left, the one at its own 1, and the row says what it is. So each choice gives exactly one answer, and each answer comes from one choice. The number of free choices is
$$ \text{free numbers} = n - r. $$ {#eq:bal-free}
One thing we have not shown. You may do the steps in another order, or write the substances in another order. Do you always get the same $r$? Yes, and volume math3:A1 has the proof.
:::

::: figure fig:bal-rank-count {fig=f1-03-rank-count width=1}
Substances minus rows with something new. Each box is one substance. The blue ones are fixed by a row, the green ones are free.
:::

@fig:bal-rank-count puts five tables side by side. Read the green boxes.

**None is free.** Ethanol and oxygen give carbon dioxide, and somebody has forgotten the water. Now the row of hydrogen has only the ethanol in it, and it says that there is none. The one answer is $0, 0, 0$: nothing happens. This is no failure of the method. It is a message, and a useful one. A substance is missing in your list, or a formula is wrong.

**One is free.** This is the common case, and the propane flame belongs to it. There is one ratio, and one equation with smallest whole numbers.

**Two or more are free.** Then the table has answers that are not multiples of each other. No care and no skill will bring them down to one.

## The violet flask {#sec:bal-violet}

Now the seven substances of the opening. @fig:bal-pivots has their table and what is left of it after the steps. All five rows have a 1 of their own. The rank is 5, and $7 - 5 = 2$. Two numbers are free.

::: figure fig:bal-pivots {fig=f1-03-pivots width=1}
The seven substances of the violet flask. Left: the atom table. Right: the same table after all the steps. Five columns have a single 1 (blue). The columns of $\ce{O2}$ and $\ce{H2O}$ are free (green).
:::

So how many different balanced equations are there? More than you can count. The four of @fig:bal-four-equations are four of them, and here is one from further out: with 101 molecules of hydrogen peroxide you get 53 of oxygen and 104 of water, and it balances. That is the answer to the question in the opening, and nobody had to try a single equation to find it. The table has said it.

For most people this is a surprise, and it should be. At school each equation that you balance has one answer, because somebody has chosen the examples. For a computer that gets seven substances out of a real flask, two free numbers are nothing special.

## Reactions that are not each other's sum {#sec:bal-independent}

What does it mean in the flask that two numbers are free? Let us look at a smaller case that runs in industry every day.

::: example ex:bal-reforming (Hydrogen from natural gas)
Much of the hydrogen for fertilizer is made from methane and steam, hot and over a catalyst. A chemist finds five gases in the pipe: $\ce{CH4}$, $\ce{H2O}$, $\ce{CO}$, $\ce{CO2}$ and $\ce{H2}$. How many numbers are free?

| | $\ce{CH4}$ | $\ce{H2O}$ | $\ce{CO}$ | $\ce{CO2}$ | $\ce{H2}$ |
| --- | --- | --- | --- | --- | --- |
| C | 1 | 0 | 1 | 1 | 0 |
| H | 4 | 2 | 0 | 0 | 2 |
| O | 0 | 1 | 1 | 2 | 0 |

Take $4R_1$ from the row of H and halve what is left: $0, 1, -2, -2, 1$. Take this from the row of O: $0, 0, 3, 4, -1$. Three rows are left, and none is zero. The rank is 3, and $5 - 3 = 2$.

Two free numbers, so look for two equations. Leave out $\ce{CO2}$, and there is one:
$$ \ce{CH4 + H2O -> CO + 3H2}. $$
Leave out the methane, and there is another one:
$$ \ce{CO + H2O -> CO2 + H2}. $$
Now add the two, number by number. The $\ce{CO}$ made in the first is used up in the second:
$$ (-1, -1, 1, 0, 3) + (0, -1, -1, 1, 1) = (-1, -2, 0, 1, 4), \qquad \ce{CH4 + 2H2O -> CO2 + 4H2}. $$
This third equation is right, and it brings nothing new. It is the first plus the second (@fig:bal-reforming-set).
:::

::: figure fig:bal-reforming-set {fig=f1-03-reforming-set width=1}
Three equations for five gases. Go along two sides of the triangle, or go straight: it is the same change. Two of the three are enough to build the third.
:::

::: definition def:bal-independent (Independent reactions) {lean="none: a planned statement that is not checked yet"}
Reactions are **independent reactions** if none of them can be made from the others by multiplying them with numbers and adding them up. The largest number of independent reactions between $n$ substances is $n - r$, where $r$ is the rank of the atom table.
:::

Which two do you take? That is your choice, as you may choose the axes of a graph. Take the first and the third, and the second is their difference. But you need two. If you know how much $\ce{CO}$ and how much $\ce{CO2}$ came out for each methane, you know everything about the pipe. If you know only one of them, you do not.

::: pitfall pit:bal-count-elements (Substances minus elements)
The short rule "substances minus elements" is often right, and in the lime kiln it is wrong. It gives $3 - 3 = 0$, and the true number is $3 - 2 = 1$. The rule fails each time that some atoms always travel together. Do the steps, and count the rows that are left. And if ions take part, do not forget the row of the charge.
:::

::: check chk:bal-coal
Charcoal burns with too little air. The gases are oxygen, carbon monoxide and carbon dioxide, and the fourth substance is carbon. How many numbers are free? Write down a set of independent reactions. (Carbon monoxide has no smell, and it kills. So charcoal must never burn in a house or in a tent.)
:::
