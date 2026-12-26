---
title: Row times row
---

In Chapter 6 you multiplied a row by a row of signs and got another row. You can multiply any two rows, number by number. What does the result mean, and what is in it?

## Two things at once {#sec:apt-two-things}

Take two things that sit in one molecule, each with its own row. The electron cloud of one kind may stand beside an arrow of another kind, or two vibrations may run at the same time. Describe them by numbers: $f_1, f_2, \dots$ for the first thing and $g_1, g_2, \dots$ for the second. Then form all products $f_1g_1$, $f_1g_2$ and so on. They are a set of their own, because a move carries products into products.

What is the character of this set? Suppose that a move makes $f_1$ into $D_{11}f_1 + \dots$ and $g_1$ into $D'_{11}g_1 + \dots$. Then $f_1g_1$ becomes $D_{11}D'_{11}f_1g_1 + \dots$, and this product stands on the diagonal. Add over all pairs: $(D_{11} + D_{22} + \dots)(D'_{11} + D'_{22} + \dots)$. The sum of the diagonal of the products is the product of the sums.

::: definition def:apt-row-times-row (Row times row) {lean="none: a definition, with the reason in the text before it"}
The product of two rows is the set whose character for each move is $\chi(R)\,\chi'(R)$, the product of the two characters. Books call it the **direct product** and write $\mathrm{E}\times\mathrm{E}$ or $\mathrm{E}\otimes\mathrm{E}$.
:::

::: figure fig:apt-row-row {fig=f7-07-row-times-row width=1}
Two rows of ammonia, multiplied column by column. The sizes of the classes play no part here. They come in later, when you take the product apart.
:::

The product of two rows is a set and not always a row. $\mathrm{E}\times\mathrm{E}$ has the characters 4, 1, 0. No row begins with 4.

::: example ex:apt-e-times-e (What is in $\mathrm{E}\times\mathrm{E}$?)
*The formula.* $\mathrm{A_1}$: $(4 + 2\cdot1 + 0)/6 = 1$. $\mathrm{A_2}$: $(4 + 2 - 0)/6 = 1$. $\mathrm{E}$: $(8 - 2 + 0)/6 = 1$. So $\mathrm{E}\times\mathrm{E} = \mathrm{A_1} + \mathrm{A_2} + \mathrm{E}$.

*Which products are these?* Take two arrows across the axis, $(x_1, y_1)$ and $(x_2, y_2)$. Four products can be made: $x_1x_2$, $x_1y_2$, $y_1x_2$ and $y_1y_2$.

- $x_1x_2 + y_1y_2$ is the scalar product of the two arrows. It is made of lengths and an angle, and no move changes these. This is $\mathrm{A_1}$.
- $x_1y_2 - y_1x_2$ tells how far you must turn from the first arrow to the second one, and in which sense. A mirror reverses the sense. This is $\mathrm{A_2}$, the row of the wheel.
- Two are left, $x_1x_2 - y_1y_2$ and $x_1y_2 + y_1x_2$. They are the pair $\mathrm{E}$.

*If the two arrows are the same one*, then $x_1y_2 - y_1x_2 = 0$, and $\mathrm{A_2}$ disappears. What remains are $x^2 + y^2$ and the pair $x^2 - y^2$, $2xy$. You find them in the last column of the printed table (@fig:chr-printed).
:::

::: figure fig:apt-products {fig=f7-07-table-of-products width=0.85}
All products of the rows of ammonia. The table is the same on both sides of the diagonal, because the order of two factors never counts.
:::

## Even and odd {#sec:apt-even-odd}

If a molecule has a centre, one part of the product needs no work. A g row has the same numbers for a move and for this move after the inversion, a u row has the opposite ones. So the signs of the centre multiply like plus and minus:
$$ \mathrm{g}\times\mathrm{g} = \mathrm{g}, \qquad \mathrm{g}\times\mathrm{u} = \mathrm{u}, \qquad \mathrm{u}\times\mathrm{u} = \mathrm{g} . $$

::: figure fig:apt-even-odd {fig=f7-07-even-times-odd width=1}
An even pattern, an odd pattern, and their product. Field by field, plus times minus is minus. The product changes its sign through the centre, so it is odd.
:::

## When is the first row in it? {#sec:apt-first-row}

Look at @fig:apt-products once more. The first row $\mathrm{A_1}$ appears three times, and each time on the diagonal. Is this an accident?

Ask the mean. The number of times that the first row is in $\mathrm{row}_i \times \mathrm{row}_j$ is the mean of its characters, $\frac1h\sum_R \chi_i(R)\chi_j(R)$. But this sum is the one of the right angles (@prop:chr-right-angles). It is $h$ for a row with itself, and zero for two different rows.

::: proposition prop:apt-only-with-itself (The first row needs twice the same) {lean="none: it is the rule of the right angles, read in another way"}
The product of two rows contains the first row of the table exactly once if the two rows are the same, and not at all if they are different.
:::

*It holds wherever the right angles hold*: for each table of this volume we checked them, and for ammonia you did it by hand.

::: figure fig:apt-only-itself {fig=f7-07-first-row-only-with-itself width=0.85}
How often the first row is in a product, for the ten rows of the octahedron. It is there once on the diagonal, and nowhere else.
:::

The rule sounds like a small remark about tables. It is the reason for most of the zeros in chemistry. Chapter 9 multiplies two states of a molecule and a push of light, and asks if the first row is in the product. If it is not, the light passes and nothing happens.

::: figure fig:apt-check-product {fig=f7-07-check-product width=0.85}
For the check: a product of two rows of ammonia, with empty boxes.
:::

::: check chk:apt-product
1. Fill the boxes in @fig:apt-check-product. Which row is it?
2. In water, what is $\mathrm{B_1}\times\mathrm{B_2}$? And $\mathrm{B_1}\times\mathrm{B_1}$?
3. A molecule has a centre. Can the first row be in the product of a g row and a u row? Give a reason without any table.
4. How many directions has $\mathrm{E}\times\mathrm{E}\times\mathrm{E}$ in ammonia? How often is $\mathrm{A_1}$ in it?
:::
