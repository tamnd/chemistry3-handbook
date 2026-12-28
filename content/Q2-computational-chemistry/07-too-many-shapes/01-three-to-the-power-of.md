---
title: Three to the power of
---

You have a chain with some bonds that turn. How many shapes can it have? You can answer this with a pencil, before any program starts. The number tells you what kind of search you need.

## Three choices for each bond {#sec:cnf-three-choices}

Look along the middle bond of butane. The far end can stand in three valleys: opposite to the near end, to its left or to its right (@sec:trn-butane). We write **a** for anti, **+** for the gauche shape that turns to the right and **−** for the one that turns to the left.

Pentane has two such bonds in its middle. For each choice at the first bond there are three at the second. This gives $3 \times 3 = 9$. With every further bond the number is multiplied by three again.

::: figure fig:cnf-tree {fig=q2-07-tree-of-choices width=1}
A tree of choices. Each bond that turns makes three branches from each branch. With five bonds the tree has 243 ends.
:::

::: law law:cnf-count (How many shapes at most) {lean="none: a product of equal factors"}
A chain with $n$ single bonds that turn, each with three valleys, has at most
$$ N = 3^n $$ {#eq:cnf-count}
shapes. Equal ends and mirror images make the number of *different* shapes smaller. Parts that bump can remove some shapes altogether.
:::

Which bonds count? A bond that ends in a $\ce{CH3}$ group turns too, but its three hydrogen atoms are alike. Turn it by 120 degrees, and you have the same molecule in the same shape. So propane, with two bonds that turn, has one shape. In an unbranched alkane with $N_\mathrm C$ carbon atoms $N_\mathrm C - 3$ bonds count. A double bond does not turn, and a bond in a ring turns only together with its neighbours.

::: example ex:cnf-count (Count before you start)
*How many choices have octane and a chain with 13 carbon atoms? A program needs one minute for each shape. How long do the two searches take?*

*Octane.* It has 8 carbon atoms, and so $n = 5$ and $3^5 = 243$. This takes four hours.

*The longer chain.* It has $n = 10$ and $3^{10} = 59\,049$. This takes 41 days.

*Read it.* Five carbon atoms more have multiplied the work by 243. With a faster computer you win a factor of ten, and that is only two bonds more. A full search is a tool for short chains.
:::

A flat group has other valleys. In alanine, $\ce{CH3CH(NH2)COOH}$, three bonds count. The bond between the nitrogen and the middle carbon has three valleys. The bond between the middle carbon and the flat $\ce{COOH}$ group has no fixed number: we try six angles. And the bond between carbon and the $\ce{OH}$ has two valleys, because the hydrogen atom lies in the plane of the group or near it. This makes $3 \times 6 \times 2 = 36$ starts. They are starts and not shapes: many of them run into the same valley.

## Which ones are equal? {#sec:cnf-equal}

Take pentane and read its two bonds from the left: a+. Your friend sits on the other side of the table and reads +a. It is the same molecule in the same shape. Now hold a+ in front of a mirror. You see a−. This is another shape, but all its distances are the same, and so is its energy.

::: figure fig:cnf-equals {fig=q2-07-count-with-equals width=1}
The nine choices of pentane, sorted. The two ends of the chain are alike, so some choices are the same shape. Mirror images have the same energy.
:::

So a list of energies has only four different lines for the nine choices of pentane: aa, a+, ++ and +−. But you must keep the number of choices behind each line. It is 1, 4, 2 and 2. This number is called the *weight by count*, and we write $g$ for it. In @sec:cnf-shares it goes into the shares. If you throw it away, all shares are wrong.

There is one trap with mirrors. Butane has no hand: its left and its right gauche shape turn into each other by a turn of one bond. Alanine has a hand. Its middle carbon carries four different groups, and no turn of a bond makes the other hand out of it. The mirror image of a shape of L-alanine is a shape of D-alanine. That is another substance, and it does not count.

## When two parts bump {#sec:cnf-bump}

The choice +− of pentane looks harmless on paper. Build it, and the two ends of the chain meet. With the angles of the model the end carbon atoms are 2.50 Å apart. This is as near as two carbon atoms that are bound to the same neighbour.

::: figure fig:cnf-bump {fig=q2-07-bump-takes-one-out width=1}
Two shapes of pentane from the model with fixed angles. In ++ the ends are 3.53 Å apart. In +− they are 2.50 Å apart, and their hydrogen atoms would touch. Computed from bonds of 1.53 Å and angles of 109.5°.
:::

The real molecule makes room. It turns one bond much further, and pays for it. So the shape does not vanish in pentane, but it lies high, and it is not where the simple list says. In longer chains whole families of choices go this way. Hexane has 27 choices, and 10 of them have a + next to a −. Octane has 243, and 144 of them have at least one such pair.

This is good news and bad news. Good, because most of the ends of the tree are high in energy, and one can leave them out. Bad, because +− was in the list with an angle at which there is no valley. Only an optimizer finds where the shape went.

::: check chk:cnf-count
1. For each molecule in @fig:cnf-check-count give the number of bonds that count and the number of choices.
2. Hexane has the choices a+a and +aa. Are they the same shape?
3. Someone finds nine valleys for butane. What do you suspect?
:::

::: figure fig:cnf-check-count {fig=q2-07-check-count-the-shapes width=1}
For question 1 of @chk:cnf-count. Three molecules.
:::
