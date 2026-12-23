---
title: A matrix is a machine
---

Glucose has two forms in water, and chemists call them α and β. They differ in the place of one OH group. A molecule of the one form turns into the other and back, again and again, without help. Somebody dissolves glucose that is all in the α form, at 25 °C. What is in the glass a quarter of an hour later?

The measured rates [@hudson1917; @hudson1917a] give the answer, rounded to whole molecules. Of 100 α molecules, 80 are still α after 15 minutes and 20 are β. If you start with 100 β molecules instead, 11 of them are α after the same time and 89 are β. @fig:eig-two-flasks shows both.

::: figure fig:eig-two-flasks {fig=f1-09-two-flasks width=1}
A quarter of an hour in two glasses. Full circles are α, open circles are β. The two results stand side by side in a table, one column for each start.
:::

Now fill a third glass with 100 α and 50 β. You do not need a new measurement for it. The molecules are far apart, and none of them knows what else is in the glass. So the 100 α do what they did in the first glass, and the 50 β do half of what the 100 did in the second. Add the two:
$$ 100 \begin{pmatrix} \qty{0.80}{} \\ \qty{0.20}{} \end{pmatrix} + 50 \begin{pmatrix} \qty{0.11}{} \\ \qty{0.89}{} \end{pmatrix} = \begin{pmatrix} 80 + \qty{5.5}{} \\ 20 + \qty{44.5}{} \end{pmatrix} = \begin{pmatrix} \qty{85.5}{} \\ \qty{64.5}{} \end{pmatrix}. $$
There are 150 molecules at the start and 150 at the end. A half of a molecule should not worry you: read the numbers as millimoles, or as a mean over many glasses.

Two experiments were enough for *every* mixture. This is what makes a table of numbers strong.

## The columns say where the unit arrows go {#sec:eig-columns}

Write a mixture as an arrow. Its first component is the amount of α and its second the amount of β. Pure α is an arrow to the right, and pure β is an arrow up. The quarter of an hour takes one arrow and returns another one, as in @fig:eig-machine.

::: figure fig:eig-machine {fig=f1-09-machine width=1}
The mixture (100, 50) goes in and (85.5, 64.5) comes out. The step to the right turns into a multiple of the first column, and the step up into a multiple of the second.
:::

::: definition def:eig-matrix (A matrix and an arrow)
A [matrix]{.idx} is a table of numbers in rows and columns. It works on an arrow with as many components as the matrix has columns. For two components,
$$ \mathsf{M}\mathbf{v} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = x\begin{pmatrix} a \\ c \end{pmatrix} + y\begin{pmatrix} b \\ d \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}. $$ {#eq:eig-matrix-arrow}
:::

The last form is the rule of @sec:bal-machine: walk along a row and down the column, multiply, and add. The form before it says more. *The first column is the place where the unit arrow (1, 0) lands, and the second column is the place where (0, 1) lands.* To test it, put $x = 1$ and $y = 0$ into the equation. We print a matrix as a capital without serifs, $\mathsf{M}$, and an arrow in bold, $\mathbf{v}$. By hand you may write both as you like, if you know which is which.

For the glucose, one quarter of an hour is
$$ \mathsf{M} = \begin{pmatrix} \qty{0.80}{} & \qty{0.11}{} \\ \qty{0.20}{} & \qty{0.89}{} \end{pmatrix}. $$ {#eq:eig-sugar}
Read a column downwards and you follow one form: what becomes of α. Read a row across and you collect one form: where the α at the end comes from. Each column has the sum 1, because no glucose is lost.

The table of a turn in Chapter 8 is a matrix as well. Its two columns are the new places of the two unit arrows, and this is how you wrote it down. So the same rule turns molecules and ages a solution. What do the two have in common? @fig:eig-unit-square shows it on a whole sheet of squared paper.

::: figure fig:eig-unit-square {fig=f1-09-unit-square width=1}
Squared paper before and after the matrix of @eq:eig-sugar. All squares have become the same slanted shape. Straight lines are still straight, and the zero has not moved.
:::

A place on the paper is so many steps to the right and so many steps up. After the machine it is the same number of *new* steps. So all squares change alike. A matrix can turn the paper, stretch it, slant it, mirror it or press it flat. It cannot bend a line, and it cannot move the zero. Double the arrow that goes in, and the arrow that comes out is doubled.

::: pitfall pit:eig-linear (Not every change is a matrix)
A matrix fits when each molecule acts for itself. Suppose that two molecules must meet before they react, as in @sec:req-second. Twice the amount then gives more than twice the change, and no table of fixed numbers can describe the quarter of an hour. Test it with one question: does a doubled start give a doubled result?
:::

## Two machines in a row {#sec:eig-product}

After the first quarter of an hour comes a second one. Pure α has become (0.80, 0.20). Put this into the machine again:
$$ \qty{0.80}{} \begin{pmatrix} \qty{0.80}{} \\ \qty{0.20}{} \end{pmatrix} + \qty{0.20}{} \begin{pmatrix} \qty{0.11}{} \\ \qty{0.89}{} \end{pmatrix} = \begin{pmatrix} \qty{0.662}{} \\ \qty{0.338}{} \end{pmatrix}. $$
Do the same with pure β, which has become (0.11, 0.89), and you get (0.186, 0.814). These two results are the columns of a new matrix. It does in one step what the old one did in two (@fig:eig-table-times-table).

::: definition def:eig-product (The product of two matrices)
The [product]{.idx} $\mathsf{N}\mathsf{M}$ is the matrix that does first $\mathsf{M}$ and then $\mathsf{N}$. Each column of $\mathsf{M}$ goes through the machine $\mathsf{N}$, and the results are the columns of the product.
:::

::: figure fig:eig-table-times-table {fig=f1-09-table-times-table width=1}
The matrix of 15 minutes times itself is the matrix of 30 minutes. A row of the left table meets a column of the right one, and each meeting gives one number.
:::

With numbers it is again row on column. For the number in the first row and the second column, take the first row of the left matrix and the second column of the right one.

Look at one product in it, $0.11 \times 0.20 = 0.022$. It has a meaning. It is the share of α molecules that became β in the first quarter and came back in the second. The sum $0.80 \times 0.80 + 0.11 \times 0.20$ counts the two ways to be α after half an hour: to stay twice, or to go and return. The rule row on column adds up all the ways through the middle.

Now the matrix of an hour costs one more multiplication, and that of two hours another one: 15 minutes, 30, 60, 120. After four hours the two columns are (0.357, 0.643) and (0.354, 0.646), nearly the same. Hardly anybody can tell any more what you started with. We look at this in the next section.

## The order counts {#sec:eig-order}

With numbers, 3 times 5 is 5 times 3. With machines this is not so. Suppose that you have an enzyme that destroys β and does not touch α. You use it until half of the β is gone, so quickly that nothing else happens in this time. This step has a matrix too. Pure α goes to (1, 0), and pure β goes to (0, 0.5):
$$ \mathsf{E} = \begin{pmatrix} 1 & 0 \\ 0 & \qty{0.5}{} \end{pmatrix}. $$

Take a glass of pure α, 100 parts. If you wait 15 minutes and then use the enzyme, you have (80, 20) and then (80, 10). If you use the enzyme first, it finds no β at all. Then you wait, and the end is (80, 20). @fig:eig-order-counts has both ways.

::: figure fig:eig-order-counts {fig=f1-09-order-counts width=1}
The same two steps in two orders, from the same start. The amount of α goes to the right, from 60 on, and the amount of β goes up.
:::

::: example ex:eig-order (Both products)
*Wait, then take.* The columns of $\mathsf{M}$ go through $\mathsf{E}$. It leaves the first component and halves the second:
$$ \mathsf{E}\mathsf{M} = \begin{pmatrix} \qty{0.80}{} & \qty{0.11}{} \\ \qty{0.10}{} & \qty{0.445}{} \end{pmatrix}. $$
*Take, then wait.* The columns of $\mathsf{E}$ go through $\mathsf{M}$. The first one, (1, 0), gives the first column of $\mathsf{M}$. The second one, (0, 0.5), gives half of the second column:
$$ \mathsf{M}\mathsf{E} = \begin{pmatrix} \qty{0.80}{} & \qty{0.055}{} \\ \qty{0.20}{} & \qty{0.445}{} \end{pmatrix}. $$
The two tables differ in two places. So $\mathsf{E}\mathsf{M}$ and $\mathsf{M}\mathsf{E}$ are different machines.
:::

Every cook knows this. Peel the egg and then boil it, or boil it and then peel it. A matrix product keeps the order in its spelling, and it is read from the right: in $\mathsf{E}\mathsf{M}\mathbf{v}$ the matrix next to the arrow works first.

::: check chk:eig-machine
1. A matrix has the rows (2, 0) and (0, 1). Where do the two unit arrows go? What happens to a square?
2. Use @eq:eig-sugar for a glass with 200 α and 100 β. What is in it after 15 minutes? Can you get the answer from @fig:eig-machine without a new calculation?
3. The table of a turn by 90° has the columns (0, 1) and (−1, 0). Multiply it by itself. Which turn is the result?
4. The mirror that changes the sign of the second component has the columns (1, 0) and (0, −1). Do the turn of question 3 and this mirror give the same in both orders? Follow the arrow (1, 0).
5. The columns of @eq:eig-sugar have the sum 1. What would a column with the sum 0.9 tell you?
:::

Give the machine the arrow (100, 0), and the direction of the result is another one. The same goes for (0, 100) and for (100, 50). Somewhere between them there should be a mixture that stays what it is. How do you find it without trying? And is it the only arrow that keeps its direction?
