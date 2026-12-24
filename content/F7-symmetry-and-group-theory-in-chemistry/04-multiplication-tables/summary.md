---
title: Summary
---

You asked for one move that shows all four sides of a mattress. The answer was in a table with sixteen boxes. @fig:mtb-summary has the table of ammonia with everything that this chapter found in it.

::: figure fig:mtb-summary {fig=f7-04-summary-six-moves-one-table width=1}
One table, three classes, six subgroups. In the middle the thirty-six boxes, on the left the classes, on the right the subgroups.
:::

1. *Two moves make one.* $QR$ means first $R$, then $Q$ (@def:mtb-product). Read the result from the card. The places stay on the table, and the letters travel.
2. *All moves of a thing are a group* (@def:mtb-group). The set is closed, it has a move that does nothing, each move has its way back, and brackets do not matter. So each move stands once in each row and in each column of the table (@prop:mtb-each-once).
3. *Whether the order counts is a question for each pair.* In ammonia it does not count in 18 of 36 boxes (@sec:mtb-order-counts).
4. *A subgroup is a group inside a group,* and its order divides the order of the whole (@der:mtb-lagrange). The same holds for the order of a move. The mattress has no move of the order 4.
5. *A class holds the moves that look alike from different sides* (@def:mtb-class). Ammonia has three: $E$, two turns, three mirrors. The size of a class divides the order of the group too (@der:mtb-class-size). A class is no subgroup.

You have now taken six moves apart without one number except those that count. In Chapter 5 each move becomes a square of numbers. The tables will come out the same, and the classes will show themselves in one single number.

## Formulas

| Formula | What it is good for | When it fails |
| ---------------- | ------------------------ | ------------------------ |
| $QR$: first $R$, then $Q$ | reading and writing each table | in books with the other custom |
| $(QR)^{-1} = R^{-1}Q^{-1}$ | the way back of two moves | never |
| $h = m\,g$ | showing that a subgroup of the order $g$ cannot exist | it never shows that one does exist |
| $QRQ^{-1}$ | the move $R$ seen from another side | as a test for one class, when $Q$ is no move of the molecule |
| size of a class $= h/n$ | the size from the moves that change places with one of it | never |

## Signs

| Sign | Meaning | Where |
| ------------ | -------------------------------------- | ------------ |
| $QR$ | the product: the move that does the same as $R$ and then $Q$ | @sec:mtb-places |
| $R^{-1}$ | the way back of $R$ | @sec:mtb-four-rules |
| $\sigma_1$, $\sigma_2$, $\sigma_3$ | the mirrors through the places 1, 2, 3 | @sec:mtb-places |
| $h$, $g$ | the number of moves in a group and in its subgroup | @sec:mtb-lagrange |
| $n$ | the number of moves that change places with $R$ | @sec:mtb-class-size |
| $2C_3$, $3\sigma_\mathrm{v}$ | a class with two turns, a class with three upright mirrors | @sec:mtb-classes |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Which move is done first in $\sigma_1C_3$, and to what does the 1 belong? (@sec:mtb-places)
2. A list of moves has two mirrors at 60° and $E$. Why is this list wrong? (@sec:mtb-four-rules)
3. In a row of a table one move stands twice. How do you find the wrong box? (@sec:mtb-each-once)
4. Why has a mattress no best move, and why has a square card one? (@sec:mtb-mattress)
5. Why can a group of 12 not have a subgroup of 5? (@sec:mtb-lagrange)
6. Why are the mirrors of ammonia in one class, and the mirrors of water in two? (@sec:mtb-walk-round)
