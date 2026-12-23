---
title: Your own line
---

*A lab on paper.* You need this page, squared paper, a pencil and a calculator, and about half an hour. No person has done the lab yet. The numbers under "Compare" were computed.

At the start of the chapter you drew a curve. Now you find out what it is worth. You will not need an integral. Eleven heights and one sum do the work.

## The question

How near to the lowest level does a curve come that a person draws by feeling? And is it true that nobody gets below the line?

::: lab lab:gue-your-own-line (Your own line) {kind=activity materials=none}

1. *Draw.* The box is 10 squares wide. Draw any curve from the left wall to the right wall. It is zero at both walls, has no jumps and does not start straight up. You may use @fig:gue-lab-grid.
2. *Read.* Write down the height $y$ at each of the 11 lines, from line 0 to line 10. The first and the last height are 0. Any unit will do.
3. *Steps.* Write the difference $d$ from each height to the next. There are 10 steps. Test them: with their signs they add up to zero.
4. *Two sums.* Add the squares of the ten steps, $\sum d^2$. Add the squares of the heights, $\sum y^2$.
5. *The quick energy.* In units of the lowest level it is
$$ \frac{E}{E_1} \approx \frac{100\,\sum d^2}{\pi^2\,\sum y^2}. $$ {#eq:gue-lab-quick}
6. *The strict energy.* Join your points by straight pieces. For *this* curve the energy has no error at all, if you take
$$ \frac{E}{E_1} = \frac{100\,\sum d^2}{\pi^2\left(\sum y^2 - \tfrac16\sum d^2\right)}. $$ {#eq:gue-lab-strict}
7. *Try to win.* Change one or two heights and compute again. If you are a class, write all results on one line on the board. Who comes nearest to 1?

:::

::: figure fig:gue-lab-grid {fig=q1-07-lab-eleven-points width=1}
The grid with 11 lines and one curve, drawn by hand. The heights are read at the lines and joined by straight pieces.
:::

@fig:gue-lab-table has the sums for this curve.

::: figure fig:gue-lab-table {fig=q1-07-lab-energy-table width=1}
The table of the lab for the curve of @fig:gue-lab-grid. The ten steps have the sum zero, their squares add up to 28, and the squares of the heights to 253.
:::

## Why there are two formulas

Between two lines your curve is a straight piece, so its slope is ten times the step. Ten pieces, each a tenth of the box wide, make $\int\phi'^2\,\mathrm{d}x = 10\sum d^2$. This part is right in both formulas.

The area under the square of the height is the difficult one. The quick formula takes ten strips with the heights at the lines, $\tfrac1{10}\sum y^2$. But the square of a straight piece hangs a little below these strips. The exact area of one piece from $y_1$ to $y_2$ is a tenth of $\tfrac13(y_1^2 + y_1y_2 + y_2^2)$, and this is $\tfrac12(y_1^2 + y_2^2) - \tfrac16d^2$. Added up it gives @eq:gue-lab-strict.

## Compare

| Curve | Heights | Quick | Strict |
| --- | --- | --- | --- |
| tent | 0 1 2 3 4 5 4 3 2 1 0 | 1.192 | 1.216 |
| parabola | 0 9 16 21 24 25 24 21 16 9 0 | 1.003 | 1.020 |
| the hand of @fig:gue-lab-grid | 0 1 3 5 7 8 7 6 4 2 0 | 1.121 | 1.142 |
| two hills | 0 4 7 7 5 4 5 7 7 4 0 | 2.068 | 2.141 |
| points on the right curve | $\sin(\pi x/L)$ | 0.992 | 1.008 |

- *The tent* comes out right with the strict formula, 1.216 as in @sec:gue-cost-of-a-curve. A tent is made of straight pieces, so nothing is lost.
- *Look at the last row.* The quick formula gives 0.992. Somebody has beaten the principle! He has not. The quick energy belongs to no curve, because its two areas come from two different curves. With the strict formula the same points give 1.008, and nobody gets below that with 11 points.
- *If your result is below 0.99* with the quick formula or below 1 with the strict one, then there is a slip in a sum. You know this for certain, and you did not have to look for it.
- *If your curve is steep somewhere,* find the step that costs most. It is the largest $d^2$ in your list. Make this step smaller and the energy falls.

## Change one thing

- *A recipe that needs no eye.* Replace each inner height by a quarter of its left neighbour, a half of itself and a quarter of its right neighbour. For the curve of the figure the strict energy goes 1.142, 1.082, 1.059, 1.043. Do three rounds with yours. Why can the energy only fall? (Quick waves average away faster than slow ones, so their shares shrink.)
- *Another state.* Draw a curve that changes its sign in the middle, with the right half as the exact opposite of the left one. What is the lowest value that you can reach now? (Four, by @sec:gue-higher-levels.)
- *The step.* Raise the floor of the right half by $2E_1$, as in @sec:gue-mixture. Add twice the share of $\sum y^2$ that lies on the right, and count the middle line half. Which way must you shift your curve?
