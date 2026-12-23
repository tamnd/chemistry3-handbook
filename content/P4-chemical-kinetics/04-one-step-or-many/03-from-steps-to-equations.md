---
title: From steps to equations
---

In F1, Chapter 3, you kept a table for a school kitchen: a column for each dish, a row for each ingredient, and in each box how much of it the dish needs. The same table works for steps. One column is one step. One row is one substance. In the box stands how many of this substance one event makes, with a minus sign for what it uses.

Take a short list that you will meet again in Chapter 6. A changes into I and back, and now and then a B takes the I away:
$$ (1)\;\; \mathrm{A} \longrightarrow \mathrm{I}, \qquad (-1)\;\; \mathrm{I} \longrightarrow \mathrm{A}, \qquad (2)\;\; \mathrm{I} + \mathrm{B} \longrightarrow \mathrm{P}. $$
The way back is a step of its own here, with the number $-1$.

::: figure fig:ste-table {fig=p4-04-table-of-steps width=1}
The table of the list. A box holds the number that one event makes, and it is negative when the event uses the substance up. An empty box is a zero. Above each column stands the rate of the step.
:::

## Read a row, get an equation {#sec:ste-read-a-row}

Each column has a rate, and you know how to write it, because it is a step (@law:ste-rate-of-a-step): $r_1 = k_1[\mathrm{A}]$, $r_{-1} = k_{-1}[\mathrm{I}]$ and $r_2 = k_2[\mathrm{I}][\mathrm{B}]$. Now go along the row of I. Step 1 makes one, step $-1$ uses one, step 2 uses one:
$$ \frac{\mathrm{d}[\mathrm{I}]}{\mathrm{d}t} = r_1 - r_{-1} - r_2 = k_1[\mathrm{A}] - k_{-1}[\mathrm{I}] - k_2[\mathrm{I}][\mathrm{B}]. $$

::: figure fig:ste-column-to-equation {fig=p4-04-from-column-to-equation width=1}
How one row becomes one equation. Each number of the row is multiplied by the rate at the head of its column, and the products are added.
:::

There is nothing else to it. No step is forgotten, because each has its column. No sign is guessed, because it stands in the box.

::: law law:ste-equations-from-steps (Rate equations of a list of steps) {evidence=lab:ste-counters lean="none: a count of what each event makes and uses, for a mixture of constant volume"}
In a mixture of constant volume let step $j$ have the rate $r_j$, and let one event of it make $\nu_{ij}$ particles of the substance $i$, where $\nu_{ij}$ is negative when the event uses them. Then for each substance
$$ \frac{\mathrm{d}c_i}{\mathrm{d}t} = \sum_j \nu_{ij}\, r_j. $$ {#eq:ste-equations-from-steps}
:::

In P2 you divided one slope by one number and had *the* rate of the reaction. With several steps this no longer works. A substance has a slope, a step has a rate, and "the rate of the reaction" is a clear word only when the hidden substances stay few (Chapter 6).

::: example ex:ste-five-steps (Hydrogen and bromine, five steps)
Chapter 10 needs this list. A bromine molecule opens into two atoms (1). An atom of bromine takes an H from $\ce{H2}$ (2), and the hydrogen atom takes a Br from $\ce{Br2}$ (3). A hydrogen atom can also attack the product (−2). Two bromine atoms join again (−1). Write the rate equation of HBr and of H.

First the table. The five columns are the steps, in the order of the text.

| | $\ce{Br2 -> 2Br}$ | $\ce{Br + H2 -> HBr + H}$ | $\ce{H + Br2 -> HBr + Br}$ | $\ce{H + HBr -> H2 + Br}$ | $\ce{2Br -> Br2}$ |
| ------ | ------ | ------ | ------ | ------ | ------ |
| rate | $k_1[\ce{Br2}]$ | $k_2[\ce{Br}][\ce{H2}]$ | $k_3[\ce{H}][\ce{Br2}]$ | $k_{-2}[\ce{H}][\ce{HBr}]$ | $k_{-1}[\ce{Br}]^2$ |
| $\ce{H2}$ | 0 | −1 | 0 | +1 | 0 |
| $\ce{Br2}$ | −1 | 0 | −1 | 0 | +1 |
| HBr | 0 | +1 | +1 | −1 | 0 |
| H | 0 | +1 | −1 | −1 | 0 |
| Br | +2 | −1 | +1 | +1 | −2 |

Then the rows:
$$ \frac{\mathrm{d}[\ce{HBr}]}{\mathrm{d}t} = k_2[\ce{Br}][\ce{H2}] + k_3[\ce{H}][\ce{Br2}] - k_{-2}[\ce{H}][\ce{HBr}], $$
$$ \frac{\mathrm{d}[\ce{H}]}{\mathrm{d}t} = k_2[\ce{Br}][\ce{H2}] - k_3[\ce{H}][\ce{Br2}] - k_{-2}[\ce{H}][\ce{HBr}]. $$
They differ in one sign, that of $k_3$: this step makes one and uses the other. In the row of Br stand the numbers 2 and −2, because one event of step 1 makes two atoms.
:::

You can solve such equations with a computer in small steps of time (F5), and F1 has the method: slope times time, again and again. In the moving figure you put a list together, and the table and the curves grow with it.

::: figure fig:ste-build {fig=p4-04-build-a-mechanism width=1 interactive=build-a-mechanism}
A list that you build. Switch four steps on and off. The table gets a column for each step, and the curves are computed from the equations of its rows. The constants are invented.
:::

## Sums that no step can change {#sec:ste-sums-that-stay}

Before you trust a set of equations, test it. The best test costs two minutes. Atoms do not vanish, so some sums of the rows must be zero in *every* column.

Count hydrogen atoms in the table of @ex:ste-five-steps: twice the row of $\ce{H2}$, plus the row of HBr, plus the row of H. The columns give $0$, $-2+1+1 = 0$, $1-1 = 0$, $2-1-1 = 0$ and $0$. So $2[\ce{H2}] + [\ce{HBr}] + [\ce{H}]$ stays constant during the whole reaction, whatever the constants are. The same is true for bromine: $2[\ce{Br2}] + [\ce{HBr}] + [\ce{Br}]$.

::: figure fig:ste-stays-constant {fig=p4-04-what-stays-constant width=1}
Two sums of rows from the table of hydrogen and bromine. Each of them is zero in every column, so no step can change the sum. One counts the hydrogen atoms, the other the bromine atoms.
:::

Are there more? Five substances have five rows. If three of the columns are independent, the changes of the whole mixture have three directions, and $5 - 3 = 2$ sums are left that never change. Here columns 1, 2 and 3 are independent, and the two others are the first two with the opposite sign. So there are two sums and no third one.

::: figure fig:ste-check-one-row {fig=p4-04-check-one-row width=1}
For the check questions 1 and 2. The table of a list with a helper E. One row is missing.
:::

In a list with a catalyst one of the sums counts the helper. It is somewhere all the time, free or bound, so *free plus bound* is constant. This sum carries half of Chapter 11.

::: check chk:from-steps-to-equations
1. Fill in the missing row of @fig:ste-check-one-row.
2. Write the rate equation of E for this list. Which sum with E in it never changes?
3. A pupil writes for $\ce{2A -> P}$ the equation $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k[\mathrm{A}]^2$, with $k$ as in @law:ste-rate-of-a-step. What is missing, and where do you see it in the table?
4. In a table for real substances one column gives +1 when you add up the oxygen atoms. What do you know at once?
:::

Each way back had a column of its own until now, with a constant of its own. But the two directions of one step are not strangers. Does one of them know the other?
